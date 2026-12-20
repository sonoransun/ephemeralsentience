#!/usr/bin/env python3
"""List, check and strip the plain-words layer: every "In plain words" box and every technical-detail gist.

Run from the repository root:

    python3 tools/depth_register.py                       # counts by page
    python3 tools/depth_register.py --text                # the words themselves, page by page
    python3 tools/depth_register.py --page physics/entanglement.md
    python3 tools/depth_register.py --json                # everything, machine-readable
    python3 tools/depth_register.py --check-trace         # compare the layer with research/plain-layer/trace.json
    python3 tools/depth_register.py --strip DIR           # write docs/ without the layer into DIR

A page can be read at three depths. The first is text added on 19 December 2026, after the pages were reviewed:
a box "In plain words" under the title (a blockquote with class .plain) and, under the heading of each section
marked as technical detail, a one-line gist (a paragraph with class .es-gist). In the glossary, the hardest
entries open with a line in plain words (a paragraph with class .es-gloss). research/plan/DEPTH_BRIEF.md gives
the rules all three were written to.

This script collects that text so that a reviewer can read all of it in one place and compare each piece
with the page it sits on. --check-trace confirms that the trace file (which records, for every new sentence,
the exact words of the page it restates) still matches the pages: every quotation occurs on its page, and
the sentences traced are the sentences published. --strip removes the layer again, so that comparing the
result with a copy of docs/ from before the pass shows that no reviewed line was changed.

It needs only the Python standard library.
"""

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TRACE = ROOT / "research" / "plain-layer" / "trace.json"
SKIP = {"_site", "vendor", ".jekyll-cache", "_includes", "_layouts", "_sass", "node_modules"}

PLAIN_LABEL = "**In plain words**"
GIST_LABEL = "**Technical detail, in short:**"
GLOSS_LABEL = "**In plain words:**"
HEADING_RE = re.compile(r'^(#{1,6})\s+(.*?)\s*$')
IAL_RE = re.compile(r'^\{:\s*([^}]*)\}\s*$')


def words(text):
    return len(re.findall(r'\S+', text))


def squeeze(text):
    """Collapse runs of white space, so that a quotation can be matched whatever the line breaks."""
    return re.sub(r'\s+', ' ', text).strip()


def classes(line):
    match = IAL_RE.match(line)
    return match.group(1).split() if match else []


def layer_blocks(lines):
    """Find the layer in a page. Returns (plain, gists, spans): spans are the line ranges the layer occupies."""
    plain = None
    gists = []
    spans = []
    for index, line in enumerate(lines):
        found = classes(line)
        if ".plain" in found:
            start = index
            while start > 0 and lines[start - 1].startswith(">"):
                start -= 1
            block = [part[1:].strip() for part in lines[start:index]]
            body = [part for part in block if part and part != PLAIN_LABEL]
            plain = {"line": start + 1, "text": " ".join(body), "labeled": bool(block) and block[0] == PLAIN_LABEL}
            spans.append((start, index))
        if (".es-gist" in found or ".es-gloss" in found) and index > 0:
            gloss = ".es-gloss" in found
            label = GLOSS_LABEL if gloss else GIST_LABEL
            at = index - 1
            text = lines[at]
            head = at - 1
            while head >= 0 and not lines[head].strip():
                head -= 1
            heading = HEADING_RE.match(lines[head]) if head >= 0 else None
            level = len(heading.group(1)) if heading else 0
            end = index + 1
            while end < len(lines):
                other = HEADING_RE.match(lines[end])
                if other and level and len(other.group(1)) <= level:
                    break
                end += 1
            gists.append({
                "line": at + 1,
                "kind": "gloss" if gloss else "gist",
                "heading": heading.group(2) if heading else None,
                "level": level,
                "labeled": text.startswith(label),
                "gist": text[len(label):].strip() if text.startswith(label) else text.strip(),
                "words": words("\n".join(lines[index + 1:end])),
            })
            spans.append((at, index))
    return plain, gists, spans


def read_page(path):
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    title = ""
    match = re.search(r'^title:\s*"?(.*?)"?\s*$', text, re.M)
    if match:
        title = match.group(1)
    plain, gists, spans = layer_blocks(lines)
    return {"file": str(path.relative_to(DOCS)), "title": title, "words": words(text), "plain": plain,
            "details": gists, "_lines": lines, "_spans": spans}


def page_text(page):
    """A page's text with Markdown links reduced to their words, for matching traced sentences."""
    return re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', "\n".join(page["_lines"]))


def stripped(page):
    """The page's text with the layer removed: each block, its class line, and the blank line that follows."""
    lines = page["_lines"]
    drop = set()
    for start, end in page["_spans"]:
        drop.update(range(start, end + 1))
        if end + 1 < len(lines) and not lines[end + 1].strip():
            drop.add(end + 1)
    return "\n".join(line for index, line in enumerate(lines) if index not in drop)


def check_trace(pages):
    """Every traced sentence is the published sentence, and every quotation occurs on the page it names.

    The trace holds, for each page with a plain-words layer: "box", the sentences of its box; "marks", the gists
    of its technical-detail sections; and for the glossary "glosses", the plain first lines, and "entries", the
    entries added with the layer. Each item lists its "sources": a "quote", "where" it is, and, when the words
    are on another page than the one the item sits on (a part page restates the pages of its part, a new
    glossary entry rests on the pages that use the word), that "page" as a path under docs/.
    """
    if not TRACE.exists():
        print("no trace file at %s" % TRACE.relative_to(ROOT), file=sys.stderr)
        return 2
    trace = json.loads(TRACE.read_text(encoding="utf-8"))
    by_file = {page["file"]: page for page in pages}
    texts = {}

    def text_of(name):
        """A page's text without its plain-words layer, so that the layer cannot be its own source."""
        if name not in texts:
            texts[name] = squeeze(stripped(by_file[name])) if name in by_file else None
        return texts[name]

    problems = []
    quotes = 0
    sentences = 0
    for name, entry in sorted(trace.items()):
        page = by_file.get(name)
        if page is None:
            problems.append("%s: traced, but there is no such page" % name)
            continue
        if page["plain"] is None and entry.get("box") and not entry.get("sentences"):
            problems.append("%s: the trace has a box and the page has none" % name)
        if page["plain"] is not None:
            traced = squeeze(" ".join(item["sentence"] for item in entry.get("box", [])))
            if traced != squeeze(page["plain"]["text"]):
                problems.append("%s: the box on the page is not the box that was traced" % name)
        lines = entry.get("marks", []) + entry.get("glosses", [])
        published = {squeeze(item["gist"]): item for item in page["details"]}
        traced = {squeeze(item.get("gist") or item.get("line") or "") for item in lines}
        for item in lines:
            if squeeze(item.get("gist") or item.get("line") or "") not in published:
                problems.append("%s: the line traced for %r is not the one on the page"
                                % (name, item.get("heading") or item.get("entry")))
        for item in page["details"]:
            if squeeze(item["gist"]) not in traced:
                problems.append("%s: the line under %r has no trace" % (name, item["heading"]))
        for item in entry.get("box", []) + lines:
            sentences += 1
            sources = list(item.get("sources", []))
            if item.get("stated_outside"):
                sources.append(item["stated_outside"])
            said = item.get("sentence") or item.get("gist") or item.get("line") or ""
            if not sources:
                problems.append("%s: no source recorded for: %s" % (name, said[:70]))
            for source in sources:
                quotes += 1
                where = source.get("page") or name
                whole = text_of(where)
                if whole is None:
                    problems.append("%s: a source names a page that does not exist: %s" % (name, where))
                elif squeeze(source["quote"]) not in whole:
                    problems.append("%s: quotation not found on %s: %s"
                                    % (name, "the page" if where == name else where, source["quote"][:90]))
        # A page written wholly in plain words (in-plain-words.md) is traced sentence by sentence: "sentences".
        body = squeeze(page_text(page))
        for item in entry.get("sentences", []):
            sentences += 1
            if squeeze(item["sentence"]) not in body:
                problems.append("%s: the traced sentence is not on the page: %s" % (name, item["sentence"][:70]))
            for source in item.get("sources", []):
                quotes += 1
                where = source.get("page") or name
                whole = text_of(where)
                if whole is None:
                    problems.append("%s: a source names a page that does not exist: %s" % (name, where))
                elif squeeze(source["quote"]) not in whole:
                    problems.append("%s: quotation not found on %s: %s" % (name, where, source["quote"][:80]))
        headings = {m.group(2) for m in (HEADING_RE.match(line) for line in page["_lines"]) if m}
        for item in entry.get("entries", []):
            sentences += 1
            if item["entry"] not in headings:
                problems.append("%s: the entry %r is traced and is not on the page" % (name, item["entry"]))
            for source in item.get("sources", []):
                quotes += 1
                where = source.get("page") or name
                whole = text_of(where)
                if whole is None:
                    problems.append("%s: a source names a page that does not exist: %s" % (name, where))
                elif squeeze(source["quote"]) not in whole:
                    problems.append("%s: quotation for the entry %r not found on %s: %s"
                                    % (name, item["entry"], where, source["quote"][:80]))
    for page in pages:
        if (page["plain"] or page["details"]) and page["file"] not in trace:
            problems.append("%s: has a plain-words layer and no trace" % page["file"])
    for problem in problems:
        print(problem)
    print("%d pages traced, %d new sentences, %d quotations checked, %d problems"
          % (len(trace), sentences, quotes, len(problems)))
    return 1 if problems else 0


def main():
    parser = argparse.ArgumentParser(description="List, check and strip the plain-words layer of the site.")
    parser.add_argument("--text", action="store_true", help="print the text of every box and gist")
    parser.add_argument("--page", help="one page, as a path under docs/")
    parser.add_argument("--json", action="store_true", help="print everything as JSON")
    parser.add_argument("--check-trace", action="store_true", help="compare the layer with the trace file")
    parser.add_argument("--strip", metavar="DIR", help="write docs/ without the layer into DIR")
    args = parser.parse_args()

    files = sorted(p for p in DOCS.rglob("*.md") if not (set(p.relative_to(DOCS).parts) & SKIP))
    if args.page:
        files = [p for p in files if str(p.relative_to(DOCS)) == args.page]
        if not files:
            print("no such page under docs/: %s" % args.page, file=sys.stderr)
            return 2
    pages = [read_page(p) for p in files]
    with_layer = [p for p in pages if p["plain"] or p["details"]]

    if args.check_trace:
        return check_trace(pages)

    if args.strip:
        target = pathlib.Path(args.strip)
        for page in pages:
            out = target / page["file"]
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(stripped(page), encoding="utf-8")
        print("wrote %d pages without the plain-words layer to %s" % (len(pages), target))
        return 0

    if args.json:
        public = [{key: value for key, value in page.items() if not key.startswith("_")} for page in pages]
        print(json.dumps(public, indent=2, ensure_ascii=False))
        return 0

    if args.text or args.page:
        for page in with_layer:
            print("%s  (%s)" % (page["file"], page["title"]))
            if page["plain"]:
                print("  In plain words (%d words): %s" % (words(page["plain"]["text"]), page["plain"]["text"]))
            for section in page["details"]:
                if section["kind"] == "gloss":
                    print("  %s. In plain words: %s" % (section["heading"], section["gist"]))
                else:
                    print("  Technical detail, \"%s\" (%d words). In short: %s"
                          % (section["heading"], section["words"], section["gist"]))
            print()

    plain_count = sum(1 for p in pages if p["plain"])
    plain_words = sum(words(p["plain"]["text"]) for p in pages if p["plain"])
    marks = [s for p in pages for s in p["details"] if s["kind"] == "gist"]
    glosses = [s for p in pages for s in p["details"] if s["kind"] == "gloss"]
    detail_count = len(marks)
    gist_words = sum(words(s["gist"]) for s in marks)
    detail_words = sum(s["words"] for s in marks)
    if not (args.text or args.page):
        print("%-46s %6s %8s %9s" % ("page", "plain", "marked", "of words"))
        for page in with_layer:
            plain_len = words(page["plain"]["text"]) if page["plain"] else 0
            own = [s for s in page["details"] if s["kind"] == "gist"]
            share = sum(s["words"] for s in own)
            print("%-46s %6s %8d %8d%%" % (page["file"], plain_len or "-", len(own),
                                          round(100.0 * share / max(1, page["words"]))))
        print()
    print("%d pages; %d open in plain words (%d words); %d sections marked as technical detail (%d words), "
          "each with a gist (%d words in all); %d glossary entries open with a plain line (%d words)"
          % (len(pages), plain_count, plain_words, detail_count, detail_words, gist_words, len(glosses),
             sum(words(s["gist"]) for s in glosses)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
