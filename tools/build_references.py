#!/usr/bin/env python3
"""Parse the research dossiers and build the site's reference list.

Usage:
  build_references.py index                 -> writes research/_generated/KEYS.md (every key, short citation, cluster, status) and research/_generated/refs.json
  build_references.py build --all           -> writes docs/appendix/references.md with every usable entry
  build_references.py build                 -> writes docs/appendix/references.md with only the entries the pages cite
  build_references.py audit                 -> reports cited keys that are missing or unusable, duplicate-key conflicts, and the second-check counts (changes nothing)
  build_references.py digest                -> writes research/_generated/digests/Cxx.digest.md, a compact version of each dossier
  build_references.py notes                 -> writes research/_generated/notes/Cxx.notes.md (summary and notes only)
  build_references.py collisions            -> lists keys that different dossiers use for different works

Standard library only. Run from the repository root, for example: python3 tools/build_references.py build
"""

import json
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
S = ROOT / "research"
RESEARCH = S / "dossiers"
GENERATED = S / "_generated"
DOCS = ROOT / "docs"
REFERENCES = DOCS / "appendix" / "references.md"

FIELDS = ("authors", "year", "title", "venue", "doi", "url", "type", "new", "status", "verified_via", "corrections", "context", "audit")
USABLE = {"VERIFIED", "CORRECTED"}

# The same work recorded under two keys: alias -> primary. One reference entry carries both anchors.
MERGE = {"kerskenscritiques": "warren2023", "gomezemilsson2023": "gomez2023",
         "atmanspacher2020": "atmanspacher2024", "lopezperez2022": "kerskensfollowups",
         "arias2026": "ariascarrion2026"}
# Research dossiers that were not independently audited, each with the words the reference list uses for its sources.
LATER = "added on 6 December 2026, after the audited build"
UNAUDITED = {
    "C25": "on the molecular mechanisms of anesthetics",
    "C30": LATER, "C31": LATER, "C32": LATER, "C33": LATER, "C34": LATER, "C35": LATER,
}
# Notes appended to particular entries.
NOTES = {
    "kerskensfollowups": "Published online 21 October 2022; issue dated February 2023.",
    "koch2024": "The quotation \"our proposal is unlikely to be true\", cited on this site, is from the author's website (christofkoch.com, about 2024).",
}

# Clusters that are the declared authority for keys listed in more than one cluster.
AUTHORITY = {
    "kerskens2022": "C27", "warren1998": "C27",
    "khan2024": "C28", "wiest2025": "C28", "craddock2017": "C28", "emerson2013": "C28",
    "sahu2013": "C28", "kalra2023": "C28", "babcock2024": "C28",
    "li2018": "C07", "franks2008": "C06", "hameroff2014": "C06",
}


def parse_dossier(path):
    cluster = path.stem
    entries = []
    current = None
    in_claims = False
    in_entries = False
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("## "):
            in_entries = line.strip().lower().startswith("## entries")
            if not in_entries:
                current = None
            in_claims = False
            continue
        heading = re.match(r'^###\s+([A-Za-z][\w\-]*)\s*$', line)
        if heading and in_entries:
            current = {"key": heading.group(1), "cluster": cluster, "claims": []}
            entries.append(current)
            in_claims = False
            continue
        if current is None:
            continue
        field = re.match(r'^-\s+([a-z_]+):\s*(.*)$', line)
        if field and not raw.startswith(" "):
            name, value = field.group(1), field.group(2).strip()
            if name == "claims":
                in_claims = True
                continue
            in_claims = False
            if name in FIELDS:
                if name == "audit" and current.get("audit"):
                    current["audit"] += " | " + value
                else:
                    current[name] = value
            continue
        claim = re.match(r'^\s+-\s+\[([A-Z_]+)\]\s*(.*)$', raw)
        if claim and in_claims:
            current["claims"].append({"tag": claim.group(1), "text": claim.group(2).strip()})
            continue
        if in_claims and current["claims"] and raw.startswith("    ") and raw.strip():
            current["claims"][-1]["text"] += " " + raw.strip()
    return entries


def status_of(entry):
    status = (entry.get("status") or "").strip().upper()
    match = re.match(r'^(VERIFIED|CORRECTED|UNVERIFIED|NOT_FOUND)', status)
    return match.group(1) if match else "UNKNOWN"


def load_all():
    by_key = {}
    conflicts = []
    for path in sorted(RESEARCH.glob("C[0-9][0-9].md")):
        for entry in parse_dossier(path):
            key = entry["key"]
            entry["status_norm"] = status_of(entry)
            if key not in by_key:
                by_key[key] = entry
                continue
            other = by_key[key]
            preferred = choose(other, entry)
            loser = entry if preferred is other else other
            if differs(preferred, loser):
                conflicts.append((key, preferred["cluster"], loser["cluster"], describe_difference(preferred, loser)))
            merged_claims = preferred["claims"] + [c for c in loser["claims"] if c not in preferred["claims"]]
            preferred = dict(preferred)
            preferred["claims"] = merged_claims
            preferred["also_in"] = sorted(set(other.get("also_in", []) + [loser["cluster"]]))
            by_key[key] = preferred
    return by_key, conflicts


def choose(a, b):
    key = a["key"]
    authority = AUTHORITY.get(key)
    if authority:
        if a["cluster"] == authority:
            return a
        if b["cluster"] == authority:
            return b
    rank = {"VERIFIED": 3, "CORRECTED": 3, "UNVERIFIED": 1, "NOT_FOUND": 0, "UNKNOWN": 0}
    score_a = (rank[a["status_norm"]], 1 if "ok" in (a.get("audit") or "") else 0, len(a["claims"]))
    score_b = (rank[b["status_norm"]], 1 if "ok" in (b.get("audit") or "") else 0, len(b["claims"]))
    return a if score_a >= score_b else b


def norm(text):
    return re.sub(r'[^a-z0-9]+', '', unicodedata.normalize("NFKD", (text or "")).encode("ascii", "ignore").decode().lower())


def differs(a, b):
    return any(norm(a.get(f)) != norm(b.get(f)) for f in ("year", "title", "doi")) or norm(a.get("venue"))[:20] != norm(b.get("venue"))[:20]


def describe_difference(a, b):
    parts = []
    for field in ("authors", "year", "title", "venue", "doi"):
        if norm(a.get(field)) != norm(b.get(field)):
            parts.append("%s: %r vs %r" % (field, a.get(field), b.get(field)))
    return "; ".join(parts)


def first_surname(entry):
    authors = entry.get("authors") or entry["key"]
    first = re.split(r'[;,]', authors)[0].strip()
    return first


def sort_key(entry):
    surname = unicodedata.normalize("NFKD", first_surname(entry)).encode("ascii", "ignore").decode().lower()
    surname = re.sub(r'^(von|van|de|der|den|di|du|le|la)\s+', '', surname)
    year = re.sub(r'\D', '', entry.get("year") or "") or "0000"
    return (surname, year[:4], entry["key"])


def short_citation(entry):
    authors = [a.strip() for a in (entry.get("authors") or "").split(";") if a.strip() and "et al" not in a.lower()]
    has_et_al = "et al" in (entry.get("authors") or "").lower()
    surnames = [a.split(",")[0].strip() for a in authors]
    year = (entry.get("year") or "n.d.").strip()
    if not surnames:
        who = entry["key"]
    elif len(surnames) == 1 and not has_et_al:
        who = surnames[0]
    elif len(surnames) == 2 and not has_et_al:
        who = "%s and %s" % (surnames[0], surnames[1])
    else:
        who = "%s et al." % surnames[0]
    return "%s %s" % (who, year)


def escape(text):
    text = (text or "").strip()
    text = text.replace("|", "&#124;").replace("{{", "{ {").replace("{%", "{ %")
    text = text.replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r'(?<!\\)\*', r'\\*', text)
    return text


def format_entry(entry):
    authors = escape(entry.get("authors") or "")
    authors = re.sub(r'\s*;\s*', "; ", authors).strip()
    if authors.endswith("."):
        authors = authors[:-1]
    if re.search(r'(^|[\s.\-])[A-Z]$', authors):
        authors += "."
    year = escape(entry.get("year") or "n.d.")
    title = escape(entry.get("title") or "").rstrip(".")
    venue = escape(entry.get("venue") or "").rstrip(".")
    kind = (entry.get("type") or "").strip().lower()
    if kind == "book" or kind == "thesis":
        body = "*%s*. %s." % (title, venue) if venue else "*%s*." % title
    else:
        body = "%s. %s." % (title, venue) if venue else "%s." % title
    doi = (entry.get("doi") or "").strip()
    url = (entry.get("url") or "").strip()
    link = ""
    if doi and doi.lower() not in ("none", "n/a", "-"):
        doi = re.sub(r'^https?://(dx\.)?doi\.org/', '', doi)
        import urllib.parse
        shown = doi.replace("_", "\\_").replace("<", "&lt;").replace(">", "&gt;")
        link = " [doi:%s](https://doi.org/%s)" % (shown, urllib.parse.quote(doi, safe="/:.-_~"))
    elif url.startswith("http"):
        link = " [Link](%s)" % url.split()[0]
    lead = "%s (%s). " % (authors, year) if authors else "(%s). " % year
    anchors = "".join('<a id="%s"></a>' % k for k in [entry["key"]] + list(entry.get("_aliases", [])))
    note = (" " + NOTES[entry["key"]]) if entry["key"] in NOTES else ""
    return '- %s%s%s%s%s' % (anchors, lead, body, link, note)


def cited_keys():
    cited = {}
    pattern = re.compile(r'\]\((?:\.\./)?(?:appendix/)?references\.md#([A-Za-z][\w\-]*)\)')
    for path in sorted(DOCS.rglob("*.md")):
        if path == REFERENCES or {"_site", "vendor", ".bundle", ".jekyll-cache"} & set(path.parts):
            continue
        for key in pattern.findall(path.read_text(encoding="utf-8")):
            cited.setdefault(key, set()).add(path.relative_to(DOCS).as_posix())
    return cited


def sections_of(path):
    """Split a dossier into its level-2 sections, keeping order. Returns [(heading, text)]."""
    out = []
    heading, buf = "_top", []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if raw.startswith("## "):
            out.append((heading, "\n".join(buf).strip()))
            heading, buf = raw[3:].strip(), []
        else:
            buf.append(raw)
    out.append((heading, "\n".join(buf).strip()))
    return out


def command_digest():
    """Write a compact version of each dossier for the page writers: summary, notes, and each entry's claims and context."""
    target = GENERATED / "digests"
    target.mkdir(parents=True, exist_ok=True)
    total_full = total_digest = 0
    for path in sorted(RESEARCH.glob("C[0-9][0-9].md")):
        entries = parse_dossier(path)
        parts = []
        for heading, body in sections_of(path):
            if heading == "_top":
                parts.append(body)
                parts.append("\nThis is the compact digest. The full dossier, with how each entry was verified, is %s." % path)
            elif heading.lower().startswith("entries"):
                parts.append("\n## Entries (compact)\n")
                parts.append("Each entry: key, short citation, status, title; then the claims the source supports, each with its tag; then context. "
                             "Cite only entries whose status is VERIFIED or CORRECTED. Write to the tag: CONFIRMED and CORRECTED claims may be stated; "
                             "PARTLY means only the narrower statement given; NOT_SUPPORTED and UNCHECKED claims must not be attributed to the source.\n")
                for entry in entries:
                    entry["status_norm"] = status_of(entry)
                    parts.append("### %s — %s — %s" % (entry["key"], short_citation(entry), entry["status_norm"]))
                    parts.append("%s. %s." % ((entry.get("title") or "").rstrip("."), (entry.get("venue") or "").rstrip(".")))
                    for claim in entry["claims"]:
                        parts.append("- [%s] %s" % (claim["tag"], claim["text"]))
                    if entry.get("context"):
                        parts.append("- context: %s" % entry["context"])
                    if entry.get("audit") and entry["audit"].strip().lower() != "ok":
                        parts.append("- audit: %s" % entry["audit"])
                    parts.append("")
            else:
                parts.append("\n## %s\n" % heading)
                parts.append(body)
        text = "\n".join(parts).strip() + "\n"
        (target / (path.stem + ".digest.md")).write_text(text, encoding="utf-8")
        total_full += path.stat().st_size
        total_digest += len(text.encode("utf-8"))
        print("%s: %6d -> %6d bytes, %d entries" % (path.stem, path.stat().st_size, len(text.encode("utf-8")), len(entries)))
    print("total: %d -> %d bytes" % (total_full, total_digest))


def command_notes():
    """Write research/notes/Cxx.notes.md: everything in a dossier except the entries (summary, writer notes, recent changes, open problems, audit log)."""
    target = GENERATED / "notes"
    target.mkdir(parents=True, exist_ok=True)
    for path in sorted(RESEARCH.glob("C[0-9][0-9].md")):
        parts = []
        n_entries = len(parse_dossier(path))
        for heading, body in sections_of(path):
            if heading == "_top":
                parts.append(body)
                parts.append("\nThis file holds the dossier's summary and notes only. Its %d entries, with the exact claims each source supports, "
                             "are in %s (compact) and %s (full). Look an entry up by its key before you cite it." % (
                                 n_entries, GENERATED / "digests" / (path.stem + ".digest.md"), path))
            elif heading.lower().startswith("entries"):
                continue
            else:
                parts.append("\n## %s\n" % heading)
                parts.append(body)
        text = "\n".join(parts).strip() + "\n"
        (target / (path.stem + ".notes.md")).write_text(text, encoding="utf-8")
        print("%s notes: %6d bytes" % (path.stem, len(text.encode("utf-8"))))


def command_collisions():
    """List keys used in more than one dossier, split into the same work repeated and different works sharing a key."""
    import collections
    import difflib
    seen = collections.defaultdict(list)
    for path in sorted(RESEARCH.glob("C[0-9][0-9].md")):
        for entry in parse_dossier(path):
            seen[entry["key"]].append(entry)
    different, same = [], 0
    for key, entries in sorted(seen.items()):
        if len(entries) < 2:
            continue
        groups = []
        for entry in entries:
            for group in groups:
                ratio = difflib.SequenceMatcher(None, norm(group[0].get("title")), norm(entry.get("title"))).ratio()
                short, long_ = sorted([norm(group[0].get("title")), norm(entry.get("title"))], key=len)
                if ratio > 0.75 or (short and long_.startswith(short)) or (norm(group[0].get("doi")) and norm(group[0].get("doi")) == norm(entry.get("doi")) and norm(entry.get("doi")) != "none"):
                    group.append(entry)
                    break
            else:
                groups.append([entry])
        if len(groups) > 1:
            different.append((key, groups))
        else:
            same += 1
    print("keys in more than one dossier: %d (same work repeated: %d; different works sharing a key: %d)" % (same + len(different), same, len(different)))
    for key, groups in different:
        print("\nKEY %s" % key)
        for group in groups:
            first = group[0]
            print("  in %-28s %s (%s). %s. %s" % (",".join(e["cluster"] for e in group), first.get("authors", "")[:50], first.get("year", ""),
                                               (first.get("title") or "")[:90], (first.get("venue") or "")[:50]))
    return 1 if different else 0


def command_index():
    GENERATED.mkdir(parents=True, exist_ok=True)
    by_key, conflicts = load_all()
    lines = ["# Reference keys available to cite", "",
             "Generated from the dossiers. Cite only keys whose status is VERIFIED or CORRECTED.",
             "Columns: key, short citation, cluster (dossier file), status, title.", ""]
    for cluster in sorted({e["cluster"] for e in by_key.values()}):
        lines.append("## %s" % cluster)
        lines.append("")
        for entry in sorted((e for e in by_key.values() if e["cluster"] == cluster), key=sort_key):
            lines.append("- `%s` | %s | %s | %s | %s" % (entry["key"], short_citation(entry), entry["cluster"],
                                                           entry["status_norm"], (entry.get("title") or "")[:110]))
        lines.append("")
    (GENERATED / "KEYS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (GENERATED / "refs.json").write_text(json.dumps(by_key, indent=1, ensure_ascii=False), encoding="utf-8")
    counts = {}
    for entry in by_key.values():
        counts[entry["status_norm"]] = counts.get(entry["status_norm"], 0) + 1
    print("keys: %d  by status: %s" % (len(by_key), counts))
    print("duplicate keys with differing records: %d" % len(conflicts))
    for key, kept, dropped, detail in conflicts:
        print("  %s (kept %s, other %s): %s" % (key, kept, dropped, detail[:300]))


def command_build(include_all):
    by_key, _ = load_all()
    cited = cited_keys()
    if include_all:
        chosen = [e for e in by_key.values() if e["status_norm"] in USABLE]
    else:
        chosen = [by_key[k] for k in cited if k in by_key and by_key[k]["status_norm"] in USABLE]
    # merge works recorded under two keys into one entry that carries both anchors
    by = {e["key"]: dict(e) for e in chosen}
    for alias, primary in MERGE.items():
        wanted = include_all or alias in cited or primary in cited
        if not wanted:
            continue
        if primary not in by and primary in by_key and by_key[primary]["status_norm"] in USABLE:
            by[primary] = dict(by_key[primary])
        if primary in by:
            if include_all or alias in cited:
                by[primary].setdefault("_aliases", []).append(alias)
            by.pop(alias, None)
    chosen = sorted(by.values(), key=sort_key)
    once_by = {}
    for e in chosen:
        clusters = set([e["cluster"]] + list(e.get("also_in", [])))
        if clusters <= set(UNAUDITED):
            label = UNAUDITED[min(clusters)]
            once_by[label] = once_by.get(label, 0) + 1
    once = sum(once_by.values())
    if once:
        order = []
        for cluster in sorted(UNAUDITED):
            if UNAUDITED[cluster] in once_by and UNAUDITED[cluster] not in order:
                order.append(UNAUDITED[cluster])
        groups = ["%d %s %s" % (once_by[label], "source" if once_by[label] == 1 else "sources", label) for label in order]
        listed = groups[0] if len(groups) == 1 else ", ".join(groups[:-1]) + ", and " + groups[-1]
        second = ("All but %d were then checked a second time, independently. The %d exceptions were checked once: %s. "
                  % (once, once, listed))
    else:
        second = "Each was then checked a second time, independently. "
    out = ["---", "title: References", "parent: Appendix", "nav_order: 6",
           "description: \"Every source cited on this site, each checked against an authoritative record of the publication.\"",
           "---", "", "# References", "{: .no_toc }", "",
           "Every entry below was checked against an authoritative record (publisher, Crossref, arXiv, PubMed or a library catalog). "
           + second +
           "See the [methodology](methodology.md) for how, and for what that checking does and does not guarantee.", "",
           "%d sources." % len(chosen), ""]
    letter = None
    for entry in chosen:
        initial = sort_key(entry)[0][:1].upper() or "#"
        if not initial.isalpha():
            initial = "#"
        if initial != letter:
            letter = initial
            out += ["", "## %s" % letter, "{: .no_toc }", ""]
        out.append(format_entry(entry))
    out += ["", "---", "", "Previous: [Glossary](glossary.md)", ""]
    REFERENCES.parent.mkdir(parents=True, exist_ok=True)
    REFERENCES.write_text("\n".join(out), encoding="utf-8")
    print("wrote %s with %d entries (%s)" % (REFERENCES, len(chosen), "all usable" if include_all else "cited only"))


def command_audit():
    by_key, conflicts = load_all()
    cited = cited_keys()
    missing = sorted(k for k in cited if k not in by_key)
    unusable = sorted(k for k in cited if k in by_key and by_key[k]["status_norm"] not in USABLE)
    print("cited keys: %d   missing from dossiers: %d   cited but not verified: %d" % (len(cited), len(missing), len(unusable)))
    for key in missing:
        print("  MISSING   %s  <- %s" % (key, ", ".join(sorted(cited[key]))))
    for key in unusable:
        print("  UNUSABLE  %s (%s) <- %s" % (key, by_key[key]["status_norm"], ", ".join(sorted(cited[key]))))
    print("duplicate keys with differing records: %d" % len(conflicts))
    audited = [by_key[k] for k in cited if k in by_key and (by_key[k].get("audit") or "").strip()]
    not_reverified = re.compile(r"not re-(verified|read|fetched|checked|found)|could not be re-(verified|read|fetched|checked)"
                                r"|not independently re-(verified|read|fetched|checked)", re.IGNORECASE)
    print("audited cited keys: %d   audit notes recording a passage not re-verified: %d"
          % (len(audited), sum(1 for e in audited if not_reverified.search(e["audit"]))))
    unchecked = [e for k in cited if k in by_key for e in [by_key[k]] if any(c["tag"] == "UNCHECKED" for c in e["claims"])]
    print("cited keys with a claim tagged UNCHECKED (too little of the source could be read): %d" % len(unchecked))
    return 1 if (missing or unusable) else 0


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    if argv[1] == "index":
        command_index()
        return 0
    if argv[1] == "build":
        command_build("--all" in argv)
        return 0
    if argv[1] == "audit":
        return command_audit()
    if argv[1] == "digest":
        command_digest()
        return 0
    if argv[1] == "notes":
        command_notes()
        return 0
    if argv[1] == "collisions":
        return command_collisions()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
