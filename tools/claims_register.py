#!/usr/bin/env python3
"""List the principal claims on every content page, by status label.

Every content page ends with a table headed "Claims and their status", and every claim in it carries
one of five labels: Established, Supported, Contested, Speculative or Project inference. This tool reads
those tables and reports them, so that a reviewer can start with the claims that most need checking
(Project inference marks the site's own reasoning; Contested and Speculative mark the weakest ground).

Run from the repository root:

  python3 tools/claims_register.py                              counts by page and label
  python3 tools/claims_register.py --status "Project inference"   list the claims with that label, by page
  python3 tools/claims_register.py --page physics/entanglement.md  list every claim on one page
  python3 tools/claims_register.py --json                      everything, as JSON

A row whose status cell names two labels (for example "Established for the physics; Project inference for
consciousness") is counted under both, and the "rows" column counts it once.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
LABELS = ["Established", "Supported", "Contested", "Speculative", "Project inference"]
SKIP_PARTS = {"_site", "vendor", ".bundle", ".jekyll-cache", "_includes"}

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
try:
    from reading_order import ORDER  # the canonical page order
except Exception:  # pragma: no cover - fall back to alphabetical order
    ORDER = []


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip())
    if cells and cells[0].strip() == "":
        cells = cells[1:]
    if cells and cells[-1].strip() == "":
        cells = cells[:-1]
    return [c.strip().replace("\\|", "|") for c in cells]


def read_page(path):
    text = path.read_text(encoding="utf-8")
    title = re.search(r"(?m)^title:\s*(.+)$", text)
    title = title.group(1).strip().strip('"') if title else path.stem
    lines = text.split("\n")
    start = next((i for i, ln in enumerate(lines) if re.match(r"^##\s+Claims and their status\s*$", ln)), None)
    if start is None:
        return title, []
    rows, seen_table = [], False
    for ln in lines[start + 1:]:
        if ln.startswith("|"):
            seen_table = True
            cells = split_row(ln)
            if len(cells) < 2 or re.fullmatch(r"[:\-\s|]+", ln.strip()) or cells[0].lower() == "claim":
                continue
            status = cells[1]
            found = [lab for lab in LABELS if re.search(r"\b%s\b" % re.escape(lab), status)]
            rows.append({"claim": cells[0], "status_cell": status, "statuses": found,
                         "basis": cells[2] if len(cells) > 2 else ""})
        elif seen_table:
            break
    return title, rows


def order_key(rel):
    paths = [p for p, _ in ORDER]
    return (paths.index(rel) if rel in paths else len(paths), rel)


def collect():
    pages = []
    for path in DOCS.rglob("*.md"):
        if SKIP_PARTS & set(path.relative_to(DOCS).parts):
            continue
        rel = str(path.relative_to(DOCS))
        title, rows = read_page(path)
        if rows:
            pages.append({"page": rel, "title": title, "claims": rows})
    pages.sort(key=lambda p: order_key(p["page"]))
    return pages


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--status", help="list the claims carrying this label (one of: %s)" % ", ".join(LABELS))
    ap.add_argument("--page", help="list every claim on this page, given as a path under docs/")
    ap.add_argument("--json", action="store_true", help="print everything as JSON")
    args = ap.parse_args()
    pages = collect()
    if args.status and args.status not in LABELS:
        ap.error("--status must be one of: %s" % ", ".join(LABELS))

    if args.json:
        print(json.dumps(pages, ensure_ascii=False, indent=1))
        return
    if args.page:
        pages = [p for p in pages if p["page"] == args.page]
        if not pages:
            sys.exit("no claims table found on %s" % args.page)
    if args.status or args.page:
        shown = 0
        for p in pages:
            rows = [r for r in p["claims"] if not args.status or args.status in r["statuses"]]
            if not rows:
                continue
            print("\n%s  (docs/%s)" % (p["title"], p["page"]))
            for r in rows:
                print("  - [%s] %s" % ("; ".join(r["statuses"]) or r["status_cell"], r["claim"]))
                shown += 1
        print("\n%d claims" % shown)
        return

    width = max(len(p["page"]) for p in pages)
    print("%-*s  rows  %s" % (width, "page", "  ".join("%-4s" % l[:4] for l in LABELS)))
    totals = {l: 0 for l in LABELS}
    rows_total = 0
    for p in pages:
        counts = {l: sum(1 for r in p["claims"] if l in r["statuses"]) for l in LABELS}
        for l in LABELS:
            totals[l] += counts[l]
        rows_total += len(p["claims"])
        print("%-*s  %4d  %s" % (width, p["page"], len(p["claims"]), "  ".join("%4d" % counts[l] for l in LABELS)))
    print("%-*s  %4d  %s" % (width, "TOTAL (%d pages)" % len(pages), rows_total, "  ".join("%4d" % totals[l] for l in LABELS)))
    print("\nColumns: Esta = Established, Supp = Supported, Cont = Contested, Spec = Speculative, Proj = Project inference.")


if __name__ == "__main__":
    main()
