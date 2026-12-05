#!/usr/bin/env python3
"""Check the docs/ tree before publishing.

Run from the repository root:

    python3 tools/check_docs.py            # report errors and warnings
    python3 tools/check_docs.py --strict   # treat warnings as errors
    python3 tools/check_docs.py --json     # machine-readable report

It needs only the Python standard library. It checks things the site build does
not catch:

  * front matter (title, nav_order, parent) and the page hierarchy
  * every relative link, image and in-page anchor resolves
  * every citation points at an entry that exists in appendix/references.md
  * patterns that break the GitHub Pages (kramdown + Liquid) build or rendering:
    a vertical bar outside a table, doubled opening braces, single-dollar math
  * each content page has the sections the project's page template requires
  * the reading-order line at the foot of each page points at real pages

Exit status is 0 when there are no errors (and, with --strict, no warnings).
"""

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
REFERENCES = DOCS / "appendix" / "references.md"

STATUS_LABELS = {"Established", "Supported", "Contested", "Speculative", "Project inference"}

# Pages that follow the full content-page template (lede, In brief, Contents,
# closing section, claims table). Everything else is an index or an appendix page.
NON_CONTENT_NAMES = {"index.md"}
NON_CONTENT_PATHS = {
    "appendix/references.md",
    "appendix/glossary.md",
    "appendix/toy-models.md",
    "appendix/methodology.md",
    "appendix/objections.md",
    "appendix/status.md",
    "synthesis/open-questions.md",
    "explore/lab.md",
    "explore/trails.md",
    "explore/questions.md",
}
REQUIRED_SECTIONS = ["In brief", "Contents", "Where this leaves the question", "Claims and their status"]

# Pages allowed to contain external links in running text.
EXTERNAL_LINKS_ALLOWED = {"appendix/references.md", "appendix/methodology.md", "appendix/toy-models.md"}

BRITISH_SPELLINGS = [
    "anaesthe", "behaviour", "colour", "favour", "centre ", "analyse", "organis", "recognis",
    "characteris", "generalis", "emphasis" + "e ", "modell", "labell", "signall" + "ed", "travell",
    "neighbour", "programme ", "catalogue", "defence", "sceptic",
]

LINK_RE = re.compile(r'(?<!\!)\[([^\]\n]*)\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"\n]*")?\s*\)')
IMAGE_RE = re.compile(r'\!\[([^\]\n]*)\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"\n]*")?\s*\)')
HEADING_RE = re.compile(r'^(#{1,6})\s+(.*?)\s*#*\s*$')
EXPLICIT_ID_RE = re.compile(r'<a\s+(?:id|name)="([^"]+)"')
IAL_ID_RE = re.compile(r'\{:?\s*[^}]*#([A-Za-z][\w\-:.]*)[^}]*\}')
TABLE_SEPARATOR_RE = re.compile(r'^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$')
FOOTER_RE = re.compile(r'^(Previous: \[[^\]]+\]\([^)]+\))?( · )?(Next: \[[^\]]+\]\([^)]+\))?$')


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, path, line, message):
        self.items.append({"level": level, "file": path, "line": line, "message": message})

    def error(self, path, line, message):
        self.add("error", path, line, message)

    def warn(self, path, line, message):
        self.add("warning", path, line, message)

    def count(self, level):
        return sum(1 for item in self.items if item["level"] == level)


def rel(path):
    return path.relative_to(DOCS).as_posix()


def split_front_matter(text):
    """Return (front_matter_dict, body, number_of_front_matter_lines)."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text, 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            meta = {}
            unsafe = []
            for raw in lines[1:i]:
                match = re.match(r'^([A-Za-z_][\w\-]*):\s*(.*)$', raw)
                if match:
                    value = match.group(2).strip()
                    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                        value = value[1:-1]
                    elif ": " in value or " #" in value or value.endswith(":") or value[:1] in "&*!|>%@`{[\"'":
                        unsafe.append(match.group(1))
                    meta[match.group(1)] = value
            meta["_unsafe"] = unsafe
            return meta, "\n".join(lines[i + 1:]), i + 1
    return {}, text, 0


def mask_code(lines):
    """Return lines with fenced code blocks blanked and inline code spans replaced by spaces.

    Also returns the set of line indexes that lie inside fenced code blocks.
    """
    masked = []
    in_fence = False
    fence_marker = ""
    fenced = set()
    for index, line in enumerate(lines):
        stripped = line.lstrip()
        if in_fence:
            fenced.add(index)
            if stripped.startswith(fence_marker) and stripped.strip(fence_marker[0]).strip() == "":
                in_fence = False
            masked.append("")
            continue
        match = re.match(r'^(`{3,}|~{3,})', stripped)
        if match:
            in_fence = True
            fence_marker = match.group(1)
            fenced.add(index)
            masked.append("")
            continue
        masked.append(re.sub(r'(`+)(.+?)\1', lambda m: " " * len(m.group(0)), line))
    return masked, fenced


def heading_id(text, seen):
    """Reproduce kramdown's GitHub-style automatic heading ids."""
    custom = re.search(r'\{#([A-Za-z][\w\-:.]*)\}\s*$', text)
    if custom:
        return custom.group(1)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    result = text.lower()
    result = re.sub(r'[^\w\- \t]', '', result, flags=re.UNICODE)
    result = result.replace(" ", "-").replace("\t", "-")
    count = seen.get(result, -1) + 1
    seen[result] = count
    return result if count == 0 else "%s-%d" % (result, count)


def table_line_indexes(masked):
    """Indexes of lines that belong to a Markdown pipe table."""
    inside = set()
    n = len(masked)
    i = 0
    while i < n:
        if "|" in masked[i] and i + 1 < n and TABLE_SEPARATOR_RE.match(masked[i + 1]) and "|" in masked[i + 1]:
            j = i
            while j < n and masked[j].strip() and "|" in masked[j]:
                inside.add(j)
                j += 1
            i = j
        else:
            i += 1
    return inside


def count_cells(line):
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    return len(re.split(r'(?<!\\)\|', stripped))


class Page:
    def __init__(self, path):
        self.path = path
        self.rel = rel(path)
        self.text = path.read_text(encoding="utf-8")
        self.meta, self.body, self.offset = split_front_matter(self.text)
        self.lines = self.body.split("\n")
        self.masked, self.fenced = mask_code(self.lines)
        self.headings = []  # (level, text, id, line number)
        self.anchors = set()
        seen = {}
        for index, line in enumerate(self.masked):
            match = HEADING_RE.match(line)
            if match and index not in self.fenced:
                level = len(match.group(1))
                text = match.group(2).strip()
                anchor = heading_id(text, seen)
                self.headings.append((level, re.sub(r'\s*\{#[^}]*\}\s*$', '', text), anchor, index))
                self.anchors.add(anchor)
            for found in EXPLICIT_ID_RE.findall(self.lines[index]):
                self.anchors.add(found)
            for found in IAL_ID_RE.findall(line):
                self.anchors.add(found)
        self.anchors.add("top")

    def line_no(self, index):
        return index + 1 + self.offset

    def word_count(self):
        text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', "\n".join(self.masked))
        return len(re.findall(r"[A-Za-z0-9À-ɏ][\w'’\-]*", text))


def is_content_page(page):
    if page.meta.get("status") == "incomplete":
        return False
    return page.path.name not in NON_CONTENT_NAMES and page.rel not in NON_CONTENT_PATHS


def check_front_matter(page, pages_by_rel, report):
    meta = page.meta
    if not meta:
        report.error(page.rel, 1, "missing front matter")
        return
    if meta.get("status") in ("incomplete", "unreviewed"):
        report.warn(page.rel, 1, "page is marked status: %s" % meta.get("status"))
        if "status.md" not in page.text:
            report.error(page.rel, 1, "a page marked status: %s must link to appendix/status.md" % meta.get("status"))
    for name in meta.get("_unsafe", []):
        report.error(page.rel, 1, "front matter value for %r must be wrapped in double quotes (it contains a colon, "
                     "a hash or a leading special character, which breaks the YAML)" % name)
    if not meta.get("title"):
        report.error(page.rel, 1, "front matter has no title")
    if "nav_order" not in meta and meta.get("nav_exclude") != "true":
        report.error(page.rel, 1, "front matter has no nav_order")
    description = meta.get("description", "")
    if not description:
        report.warn(page.rel, 1, "front matter has no description")
    elif len(description) > 160:
        report.warn(page.rel, 1, "description is %d characters (keep it to 160)" % len(description))
    folder = page.path.parent
    is_index = page.path.name == "index.md"
    if folder == DOCS or is_index:
        if meta.get("parent"):
            report.error(page.rel, 1, "top-level and section index pages must not set a parent")
    else:
        index_rel = rel(folder / "index.md")
        parent_page = pages_by_rel.get(index_rel)
        if parent_page is None:
            report.error(page.rel, 1, "no index.md in this folder to act as the parent page")
        elif meta.get("parent") != parent_page.meta.get("title"):
            report.error(page.rel, 1, "parent is %r but the section index is titled %r"
                         % (meta.get("parent"), parent_page.meta.get("title")))


def check_headings(page, report):
    h1 = [h for h in page.headings if h[0] == 1]
    if len(h1) != 1:
        report.error(page.rel, 1, "expected exactly one level-1 heading, found %d" % len(h1))
    elif page.meta.get("title") and h1[0][1] != page.meta["title"] and page.path != DOCS / "index.md":
        report.warn(page.rel, page.line_no(h1[0][3]), "level-1 heading %r differs from the title %r"
                    % (h1[0][1], page.meta["title"]))
    seen = {}
    for level, text, anchor, index in page.headings:
        if text in seen:
            report.warn(page.rel, page.line_no(index), "duplicate heading %r" % text)
        seen[text] = True
    if is_content_page(page):
        titles = {h[1] for h in page.headings}
        for required in REQUIRED_SECTIONS:
            if required not in titles:
                report.error(page.rel, 1, "missing required section %r" % required)


def check_fragile_syntax(page, report):
    tables = table_line_indexes(page.masked)
    in_math = False
    for index, line in enumerate(page.lines):
        number = page.line_no(index)
        if "{{" in line or "{%" in line:
            report.error(page.rel, number, "doubled opening brace or brace-percent (Liquid would try to run it)")
        if index in page.fenced:
            continue
        masked = page.masked[index]
        if "|" in masked and index not in tables:
            report.error(page.rel, number, "vertical bar outside a table (kramdown may turn the paragraph into a table)")
        without_display = re.sub(r'\$\$.*?\$\$', '', masked)
        if masked.count("$$") % 2 == 1:
            in_math = not in_math
            continue
        if not in_math and re.search(r'(?<![\$\\])\$(?!\$)[^$\n]+?\$(?!\$)', without_display):
            report.warn(page.rel, number, "single-dollar math (use $$ ... $$; kramdown does not support single dollars)")
    # Table shape: every row should have as many cells as the header.
    ordered = sorted(tables)
    start = 0
    while start < len(ordered):
        end = start
        while end + 1 < len(ordered) and ordered[end + 1] == ordered[end] + 1:
            end += 1
        block = ordered[start:end + 1]
        header_cells = count_cells(page.masked[block[0]])
        if header_cells > 5:
            report.warn(page.rel, page.line_no(block[0]), "table has %d columns (keep it to 5)" % header_cells)
        for index in block[2:]:
            cells = count_cells(page.masked[index])
            if cells != header_cells:
                report.error(page.rel, page.line_no(index),
                             "table row has %d cells but the header has %d" % (cells, header_cells))
        start = end + 1


def resolve(page, target):
    """Split a link target into (path or None, anchor or None)."""
    if "#" in target:
        path_part, anchor = target.split("#", 1)
    else:
        path_part, anchor = target, None
    if not path_part:
        return page.path, anchor
    return (page.path.parent / path_part).resolve(), anchor


def check_links(page, pages_by_path, reference_keys, report):
    cited = set()
    for index, masked in enumerate(page.masked):
        if index in page.fenced:
            continue
        number = page.line_no(index)
        for match in IMAGE_RE.finditer(masked):
            target = match.group(2)
            if re.match(r'^[a-z][a-z0-9+.\-]*:', target):
                report.warn(page.rel, number, "image loaded from an external address: %s" % target)
                continue
            path, _ = resolve(page, target)
            if not path.exists():
                report.error(page.rel, number, "image not found: %s" % target)
            if not match.group(1).strip():
                report.warn(page.rel, number, "image has no alt text: %s" % target)
        for match in LINK_RE.finditer(masked):
            target = match.group(2)
            if re.match(r'^(https?|mailto):', target):
                if page.rel not in EXTERNAL_LINKS_ALLOWED:
                    report.warn(page.rel, number, "external link in running text: %s" % target)
                continue
            path, anchor = resolve(page, target)
            if path.suffix == ".md":
                other = pages_by_path.get(path)
                if other is None:
                    report.error(page.rel, number, "link to a page that does not exist: %s" % target)
                    continue
                if anchor is not None:
                    if other.path == REFERENCES:
                        cited.add(anchor)
                        if anchor not in reference_keys:
                            report.error(page.rel, number, "citation key not in the reference list: %s" % anchor)
                    elif anchor not in other.anchors:
                        report.error(page.rel, number, "anchor not found in %s: #%s" % (other.rel, anchor))
            elif path.suffix == ".html":
                report.error(page.rel, number, "link to a built .html file; link to the .md source instead: %s" % target)
            elif not path.exists():
                report.error(page.rel, number, "link target not found: %s" % target)
    return cited


def check_claims_table(page, report):
    if not is_content_page(page):
        return
    start = None
    for level, text, anchor, index in page.headings:
        if text == "Claims and their status":
            start = index
            break
    if start is None:
        return
    rows = 0
    for index in range(start + 1, len(page.lines)):
        line = page.lines[index]
        if HEADING_RE.match(line) or line.strip() == "---":
            break
        if "|" not in line or TABLE_SEPARATOR_RE.match(line):
            continue
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', line.strip().strip("|"))]
        if len(cells) < 3 or cells[0].lower() == "claim":
            continue
        rows += 1
        labels = re.findall(r'\*\*([^*]+)\*\*', cells[1])
        if not labels or any(label not in STATUS_LABELS for label in labels):
            report.error(page.rel, page.line_no(index),
                         "status must be one of the five bold labels, found: %s" % cells[1])
    if rows < 3:
        report.warn(page.rel, page.line_no(start), "claims table has only %d rows" % rows)


def check_footer(page, pages_by_path, report):
    if page.path == REFERENCES:
        return
    footer = None
    for index in range(len(page.lines) - 1, -1, -1):
        line = page.lines[index].strip()
        if line.startswith("Previous:") or line.startswith("Next:"):
            footer = (index, line)
            break
    if footer is None:
        report.warn(page.rel, len(page.lines) + page.offset, "no Previous/Next line at the foot of the page")
        return
    if not FOOTER_RE.match(footer[1]):
        report.warn(page.rel, page.line_no(footer[0]), "Previous/Next line is not in the standard form")


def check_style(page, report):
    process_words = re.compile(r'\b(dossier|subagent|the spine|this brief)\b', re.IGNORECASE)
    for index, masked in enumerate(page.masked):
        if index in page.fenced:
            continue
        number = page.line_no(index)
        lowered = masked.lower()
        if page.rel != "appendix/references.md":
            for word in BRITISH_SPELLINGS:
                if word in lowered and '"' not in masked and "“" not in masked and "*" not in masked:
                    report.warn(page.rel, number, "possible British spelling: %r" % word.strip())
                    break
        if page.rel not in ("appendix/methodology.md", "appendix/status.md") and process_words.search(masked):
            report.warn(page.rel, number, "mentions the drafting process")
        if re.search(r"(?<![\w'’])I(?![\w'’.])", masked) and page.rel != "appendix/references.md":
            if not re.search(r'[\"“]', masked):
                report.warn(page.rel, number, "first person singular")


def load_reference_keys():
    if not REFERENCES.exists():
        return set()
    return set(EXPLICIT_ID_RE.findall(REFERENCES.read_text(encoding="utf-8")))


def main():
    parser = argparse.ArgumentParser(description="Check the docs/ tree before publishing.")
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    parser.add_argument("--json", action="store_true", help="print a JSON report")
    parser.add_argument("--quiet-warnings", action="store_true", help="print errors only")
    args = parser.parse_args()

    if not DOCS.is_dir():
        print("docs/ directory not found at %s" % DOCS, file=sys.stderr)
        return 2

    skip_parts = {"_site", "vendor", ".jekyll-cache", "_includes", "_layouts", "_sass", "node_modules"}
    files = sorted(p for p in DOCS.rglob("*.md") if not (set(p.relative_to(DOCS).parts) & skip_parts))
    pages = [Page(p) for p in files]
    pages_by_path = {p.path.resolve(): p for p in pages}
    pages_by_rel = {p.rel: p for p in pages}
    reference_keys = load_reference_keys()

    report = Report()
    cited = {}
    titles = {}
    for page in pages:
        check_front_matter(page, pages_by_rel, report)
        check_headings(page, report)
        check_fragile_syntax(page, report)
        cited[page.rel] = check_links(page, pages_by_path, reference_keys, report)
        check_claims_table(page, report)
        check_footer(page, pages_by_path, report)
        check_style(page, report)
        title = page.meta.get("title")
        if title:
            if title in titles:
                report.error(page.rel, 1, "title %r is also used by %s" % (title, titles[title]))
            titles[title] = page.rel

    all_cited = set().union(*cited.values()) if cited else set()
    uncited = sorted(reference_keys - all_cited)
    for key in uncited:
        report.warn("appendix/references.md", 1, "reference is never cited: %s" % key)

    summary = {
        "pages": len(pages),
        "words": sum(p.word_count() for p in pages),
        "references": len(reference_keys),
        "citations_distinct": len(all_cited),
        "errors": report.count("error"),
        "warnings": report.count("warning"),
    }

    if args.json:
        print(json.dumps({
            "summary": summary,
            "items": report.items,
            "pages": [{"file": p.rel, "title": p.meta.get("title"), "words": p.word_count(),
                       "citations": sorted(cited[p.rel])} for p in pages],
        }, indent=2))
    else:
        by_file = {}
        for item in report.items:
            if args.quiet_warnings and item["level"] != "error":
                continue
            by_file.setdefault(item["file"], []).append(item)
        for name in sorted(by_file):
            print(name)
            for item in sorted(by_file[name], key=lambda entry: (entry["line"], entry["level"])):
                print("  %-7s line %-4d %s" % (item["level"], item["line"], item["message"]))
        print()
        print("%(pages)d pages, %(words)d words, %(references)d references (%(citations_distinct)d cited), "
              "%(errors)d errors, %(warnings)d warnings" % summary)

    failed = summary["errors"] > 0 or (args.strict and summary["warnings"] > 0)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
