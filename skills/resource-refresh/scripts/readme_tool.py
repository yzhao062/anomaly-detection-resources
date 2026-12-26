#!/usr/bin/env python3
"""Check and edit README.rst and README_CN.rst together.

    python readme_tool.py check                  structure, citations, parity, anchors, render
    python readme_tool.py export                 print every cited row as JSON
    python readme_tool.py collect result-* ...   merge worker results, drop duplicates, print JSON
    python readme_tool.py verify candidates.json compare candidates with their paper pages
    python readme_tool.py apply changes.json     add, correct, or remove rows and replace links in both files

Run from the repository root. Only `check` uses a third-party package (docutils), and it
says so when the render step is skipped. File formats are described in ../SKILL.md.
"""

from __future__ import annotations

import argparse
import html
import io
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

FILES = ("README.rst", "README_CN.rst")
BORDER = re.compile(r"=+( +=+)+")
CITE = re.compile(r"\[#([\w-]+)\]_")
REF_DEF = re.compile(r"^\.\. \[#([\w-]+)\] ", re.M)
HEADING_RULE = re.compile(r"([-=^])\1{3,}")
MAX_REF_AUTHORS = 10
PARTICLES = {"van", "von", "der", "den", "de", "del", "della", "di", "da", "la", "le", "el", "al", "bin", "ter"}
STOPWORDS = {"a", "an", "the", "on", "in", "of", "for", "and", "to", "with", "towards", "toward", "is", "are"}

# Short venue names used in tables, spelled out in reference entries.
VENUE_NAMES = {
    "CSUR": "ACM Computing Surveys",
    "DMLR": "Journal of Data-centric Machine Learning Research",
    "IEEE IoTJ": "IEEE Internet of Things Journal",
    "IEEE TBD": "IEEE Transactions on Big Data",
    "IJCV": "International Journal of Computer Vision",
    "JAIR": "Journal of Artificial Intelligence Research",
    "JMLR": "Journal of Machine Learning Research",
    "Preprint": "arXiv preprint",
    "SIGKDD Explorations": "ACM SIGKDD Explorations Newsletter",
    "TIFS": "IEEE Transactions on Information Forensics and Security",
    "TIP": "IEEE Transactions on Image Processing",
    "TKDD": "ACM Transactions on Knowledge Discovery from Data",
    "TKDE": "IEEE Transactions on Knowledge and Data Engineering",
    "TMLR": "Transactions on Machine Learning Research",
    "TNNLS": "IEEE Transactions on Neural Networks and Learning Systems",
    "TOSEM": "ACM Transactions on Software Engineering and Methodology",
    "TPAMI": "IEEE Transactions on Pattern Analysis and Machine Intelligence",
    "TSE": "IEEE Transactions on Software Engineering",
    "VLDB": "Proceedings of the VLDB Endowment",
}


# ---------------------------------------------------------------- parsing

def read(name: str) -> str:
    return Path(name).read_text(encoding="utf-8-sig")


def write(name: str, text: str) -> None:
    Path(name).write_text(text, encoding="utf-8-sig")


def norm(title: str) -> str:
    title = unicodedata.normalize("NFKD", title).lower()
    return re.sub(r"[^a-z0-9]+", " ", title).strip()


def headings(lines: list[str]) -> list[tuple[int, str]]:
    found = []
    for i in range(1, len(lines)):
        title = lines[i - 1].strip()
        if HEADING_RULE.fullmatch(lines[i].strip()) and title and not re.fullmatch(r"[-=^ ]+", title):
            found.append((i - 1, title))
    return found


def section_number(title: str) -> str | None:
    m = re.match(r"(\d+(?:\.\d+)?)\.", title)
    return m.group(1) if m else None


def github_slug(title: str) -> str:
    return re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")


def spans(border: str) -> list[tuple[int, int]]:
    return [m.span() for m in re.finditer(r"=+", border)]


def split_row(line: str, cols: list[tuple[int, int]]) -> list[str]:
    cells = [line[a:b].strip() for a, b in cols[:-1]]
    return cells + [line[cols[-1][0]:].strip()]


def tables(lines: list[str]) -> list[dict]:
    """Every simple table that has a Ref column, with its enclosing section number."""
    out, heads, i = [], headings(lines), 0
    while i < len(lines):
        if not BORDER.fullmatch(lines[i].strip()):
            i += 1
            continue
        cols = spans(lines[i])
        end = i + 3
        while end < len(lines) and not BORDER.fullmatch(lines[end].strip()):
            end += 1
        header = split_row(lines[i + 1], cols)
        above = [h for n, h in heads if n < i]
        if "Ref" in header:
            out.append(
                {
                    "start": i,
                    "end": end,
                    "header": header,
                    "rows": [split_row(x, cols) for x in lines[i + 3:end] if x.strip()],
                    "widths": [b - a for a, b in cols],
                    "section": section_number(above[-1]) if above else None,
                }
            )
        i = end + 1
    return out


def render_table(t: dict) -> list[str]:
    n = len(t["header"])
    widths = [
        max([t["widths"][c], len(t["header"][c])] + [len(r[c]) for r in t["rows"]]) if c < n - 1 else t["widths"][c]
        for c in range(n)
    ]

    def fmt(cells: list[str]) -> str:
        return "  ".join(cells[c].ljust(widths[c]) if c < n - 1 else cells[c] for c in range(n)).rstrip()

    border = "  ".join("=" * w for w in widths)
    return [border, fmt(t["header"]), border, *[fmt(r) for r in t["rows"]], border]


def arrange(t: dict) -> None:
    """Newest first, within each field where the table has one. Section 1.1 and key algorithms keep their order."""
    if t["section"] == "1.1" or "Abbreviation" in t["header"]:
        return
    fields = list(dict.fromkeys(r[0] for r in t["rows"])) if "Field" in t["header"] else []
    year = t["header"].index("Year")
    t["rows"].sort(key=lambda r: (fields.index(r[0]) if fields else 0, -int(r[year])))


def row_dict(t: dict, row: list[str]) -> dict:
    get = lambda name: row[t["header"].index(name)] if name in t["header"] else None
    title_col = "Paper Title" if "Paper Title" in t["header"] else "Tutorial Title"
    return {
        "section": t["section"],
        "title": get(title_col),
        "venue": get("Venue"),
        "year": get("Year"),
        "key": CITE.search(get("Ref")).group(1),
        "links": re.findall(r"<(https?://[^>]+)>", row[-1]),
    }


def references(text: str) -> dict[str, str]:
    blocks = re.split(r"^(?=\.\. \[#)", text, flags=re.M)[1:]
    return {REF_DEF.match(b).group(1): b.strip() for b in blocks}


# ---------------------------------------------------------------- check

def check() -> int:
    problems, notes, per_file = [], [], {}
    for name in FILES:
        text = read(name)
        lines = text.split("\n")
        rows = [(t["section"], r) for t in tables(lines) for r in t["rows"]]
        cited, defined = set(CITE.findall(text)), REF_DEF.findall(text)
        per_file[name] = (rows, references(text), set(re.findall(r"https?://[^\s<>`]+", text)))
        problems += [f"{name}: cited but not defined: {k}" for k in sorted(cited - set(defined))]
        problems += [f"{name}: defined but never cited: {k}" for k in sorted(set(defined) - cited)]
        problems += [f"{name}: defined twice: {k}" for k in sorted({k for k in defined if defined.count(k) > 1})]
        for t in tables(lines):
            keys = [row_dict(t, r)["key"] for r in t["rows"]]
            problems += [f"{name}: {t['section']} lists {k} twice" for k in sorted({k for k in keys if keys.count(k) > 1})]
            before = list(t["rows"])
            arrange(t)
            if t["rows"] != before:
                problems.append(f"{name}: {t['section']} is not newest first; `apply` with an empty changes file sorts it")
        by_key: dict[str, set] = {}
        for t in tables(lines):
            for r in t["rows"]:
                d = row_dict(t, r)
                by_key.setdefault(d["key"], set()).add((d["venue"], d["year"]))
        problems += [f"{name}: {k} has conflicting venue/year: {sorted(v)}" for k, v in sorted(by_key.items()) if len(v) > 1]
        slugs = {github_slug(h) for _, h in headings(lines)}
        for label, target in re.findall(r"`([^`<]+?) <#([^>]+)>`_", text):
            if target not in slugs:
                problems.append(f"{name}: link '{label}' points to missing anchor #{target}")
        problems += [f"{name}: {w}" for w in render_warnings(text, notes)]
    (r1, d1, u1), (r2, d2, u2) = (per_file[f] for f in FILES)
    if r1 != r2:
        problems.append("table rows differ between the two files")
    if d1 != d2:
        problems.append("reference entries differ between the two files")
    problems += [f"URL only in {FILES[0] if u in u1 else FILES[1]}: {u}" for u in sorted(u1 ^ u2)]
    for note in dict.fromkeys(notes):
        print("NOTE", note)
    for p in problems:
        print("PROBLEM", p)
    print(f"rows={len(r1)} references={len(d1)} urls={len(u1)} problems={len(problems)}")
    return 1 if problems else 0


def render_warnings(text: str, notes: list[str]) -> list[str]:
    try:
        import docutils.core
    except ImportError:
        notes.append("docutils is not installed, so the render check did not run")
        return []
    stream = io.StringIO()
    docutils.core.publish_string(
        text, writer_name="html", settings_overrides={"warning_stream": stream, "report_level": 2, "halt_level": 5}
    )
    return ["render: " + w[len("<string>:"):] for w in stream.getvalue().splitlines() if w.startswith("<string>:")]


# ---------------------------------------------------------------- collect

def collect(paths: list[str]) -> int:
    """Merge worker results: Markdown with one ```json array, or a .json array. Repeats go to stderr."""
    lines = read(FILES[0]).split("\n")
    listed = {norm(row_dict(t, r)["title"]) for t in tables(lines) for r in t["rows"]}
    merged: dict[str, dict] = {}
    for path in paths:
        text = Path(path).read_text(encoding="utf-8")
        block = re.search(r"```json\s*\n(.*?)\n```", text, re.S)
        if not block and not path.endswith(".json"):
            raise SystemExit(f"{path}: no json block")
        for item in json.loads(text if path.endswith(".json") else block.group(1)):
            title = norm(item["title"])
            if title in listed:
                print(f"already listed: {item['title']}", file=sys.stderr)
            elif title in merged:
                merged[title]["found_by"].append(Path(path).stem)
            else:
                merged[title] = {**item, "found_by": [Path(path).stem]}
    print(json.dumps(list(merged.values()), ensure_ascii=False, indent=1))
    return 0


# ---------------------------------------------------------------- verify

def fetch(url: str, tries: int = 4) -> tuple[int, str]:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; reading-list-checker/1.0)"}
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 500, 502, 503) or attempt == tries - 1:
                return exc.code, ""
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt == tries - 1:
                return 0, ""
        time.sleep(4 * (attempt + 1))
    return 0, ""


def surname(name: str) -> str:
    last = norm(name.split(",")[0]) if "," in name else norm(name)
    return last.split(" ")[-1] if last else ""


def page_record(url: str) -> dict:
    """Title, authors, and venue notes from the citation_* tags that paper pages carry."""
    url = re.sub(r"arxiv\.org/pdf/(\d{4}\.\d{4,5})(v\d+)?(\.pdf)?", r"arxiv.org/abs/\1", url)
    status, page = fetch(url)
    meta = [
        (n, html.unescape(" ".join(c.split())))
        for n, c in re.findall(r"<meta\s+(?:content=\"[^\"]*\"\s+)?name=\"?(citation_\w+)\"?\s+content=\"([^\"]*)\"", page)
        + [(n, c) for c, n in re.findall(r"<meta\s+content=\"([^\"]*)\"\s+name=\"?(citation_\w+)", page)]
    ]
    notes = [v for n, v in meta if n in ("citation_conference_title", "citation_journal_title")]
    for cls in ("comments", "jref"):
        notes += re.findall(rf'class="tablecell {cls}[^"]*">(.*?)</td>', page, re.S)
    return {
        "status": status,
        "title": next((v for n, v in meta if n == "citation_title"), None),
        "authors": [v for n, v in meta if n == "citation_author"],
        "note": html.unescape("; ".join(" ".join(re.sub(r"<[^>]+>", "", x).split()) for x in notes)),
    }


def verify(path: str) -> int:
    items = json.loads(Path(path).read_text(encoding="utf-8"))
    with ThreadPoolExecutor(max_workers=6) as pool:
        records = list(pool.map(lambda c: page_record(c["paper_url"]), items))
        code = list(pool.map(lambda c: fetch(c["code_url"])[0] if c.get("code_url") else None, items))
    bad = 0
    for i, (c, r, k) in enumerate(zip(items, records, code)):
        flags = []
        if not r["title"]:
            flags.append(f"NO-METADATA HTTP {r['status']}; check the page by hand")
        else:
            if norm(r["title"]) != norm(c["title"]):
                flags.append(f"TITLE page has: {r['title']}")
            if [surname(x) for x in r["authors"]] != [surname(x) for x in c["authors"]]:
                flags.append(f"AUTHORS page has: {', '.join(r['authors'])}")
        if k is not None and k >= 400 or k == 0:
            flags.append(f"CODE HTTP {k}: {c['code_url']}")
        bad += bool(flags)
        print(f"{'CHECK' if flags else 'match'} [{i}] {c['title'][:90]}\n      claimed {c['venue']} {c['year']} | page says: {r['note'][:150]}")
        for f in flags:
            print("      ", f)
    print(f"candidates={len(items)} matched={len(items) - bad} to-check={bad}")
    return 1 if bad else 0


# ---------------------------------------------------------------- apply

def short_name(full: str) -> str:
    if "," in full:
        return full
    parts = full.split()
    cut = len(parts) - 1
    while cut > 1 and parts[cut - 1].lower() in PARTICLES:
        cut -= 1
    initials = "".join(f"{p[0]}." for p in re.split(r"[\s-]+", " ".join(parts[:cut])) if p)
    return f"{' '.join(parts[cut:])}, {initials}" if initials else full


def reference_text(item: dict) -> str:
    names = [short_name(a) for a in item["authors"]]
    if len(names) > MAX_REF_AUTHORS:
        who = ", ".join(names[:MAX_REF_AUTHORS]) + ", et al."
    elif len(names) > 1:
        who = ", ".join(names[:-1]) + " and " + names[-1]
    else:
        who = names[0]
    where = VENUE_NAMES.get(item["venue"], item["venue"])
    title = item["title"] if item["title"][-1] in "?!." else item["title"] + "."
    return f"{who}, {item['year']}. {title} *{where}*."


def make_key(item: dict, taken: set[str]) -> str:
    """FirstauthorYearWord, with further title words when that key is taken."""
    first = item["authors"][0].split(",")[0].split()[-1]
    first = re.sub(r"[^A-Za-z]", "", unicodedata.normalize("NFKD", first))
    words = [re.sub(r"[^A-Za-z0-9]", "", w) for w in re.split(r"[\s:]+", item["title"])]
    words = [w for w in words if w and w.lower() not in STOPWORDS]
    for n in range(1, len(words) + 1):
        key = f"{first}{item['year']}{''.join(words[:n])}"
        if key not in taken:
            return key
    raise SystemExit(f"no free key for {item['title']}; set \"key\"")


def materials(item: dict) -> str:
    paper = item.get("paper_url") or ""
    label = "PDF" if re.search(r"arxiv\.org|pdf", paper) else "HTML"
    links = item.get("links") or [[label, paper], ["Code", item.get("code_url")]]
    return ", ".join(f"`[{label}] <{url}>`_" for label, url in links if url)


def insert_reference(text: str, key: str, body: str) -> str:
    entry = f".. [#{key}] {body}"
    for m in REF_DEF.finditer(text):
        if m.group(1).lower() > key.lower():
            return text[:m.start()] + entry + "\n\n" + text[m.start():]
    return text.rstrip("\n") + "\n\n" + entry + "\n"


def apply(path: str) -> int:
    changes = json.loads(Path(path).read_text(encoding="utf-8"))
    output = {}
    for name in FILES:
        text = read(name)
        for change in changes.get("links", []):
            text, count = re.subn(re.escape(change["old"]) + r"(?=[>\s]|$)", lambda _: change["new"], text)
            if not count:
                raise SystemExit(f"{name}: link not found: {change['old']}")
        lines = text.split("\n")
        found = tables(lines)
        keys, new_refs = set(REF_DEF.findall(text)), {}
        for fix in changes.get("update", []):
            hits = 0
            for t in found:
                for r in t["rows"]:
                    if row_dict(t, r)["key"] == fix["key"]:
                        hits += 1
                        for col, field in (("Paper Title", "title"), ("Tutorial Title", "title"),
                                           ("Venue", "venue"), ("Year", "year")):
                            if fix.get(field) and col in t["header"]:
                                r[t["header"].index(col)] = str(fix[field])
                        if fix.get("links"):
                            r[-1] = materials(fix)
            if not hits:
                raise SystemExit(f"{name}: no row cites {fix['key']}")
        known = {norm(row_dict(t, r)["title"]): row_dict(t, r)["key"] for t in found for r in t["rows"]}
        for gone in changes.get("remove", []):
            hits = [t for t in found for r in t["rows"] if (t["section"], row_dict(t, r)["key"]) == (gone["section"], gone["key"])]
            if not hits:
                raise SystemExit(f"{name}: {gone['section']} does not list {gone['key']}")
            hits[0]["rows"] = [r for r in hits[0]["rows"] if row_dict(hits[0], r)["key"] != gone["key"]]
        for item in changes.get("add", []):
            target = [t for t in found if t["section"] == item["section"]]
            if len(target) != 1:
                raise SystemExit(f"{name}: section {item['section']} has {len(target)} citation tables")
            t = target[0]
            key = known.get(norm(item["title"]))
            if key is None:
                key = item.get("key") or make_key(item, keys)
                if key in keys:
                    raise SystemExit(f"{name}: key {key} is taken; set another \"key\" for {item['title']}")
                keys.add(key)
                known[norm(item["title"])] = key
                new_refs[key] = item.get("reference") or reference_text(item)
            if any(row_dict(t, r)["key"] == key for r in t["rows"]):
                raise SystemExit(f"{name}: {item['section']} already lists {item['title']}")
            values = {"Paper Title": item["title"], "Tutorial Title": item["title"], "Venue": item["venue"],
                      "Year": str(item["year"]), "Ref": f"[#{key}]_", "Materials": materials(item)}
            row = [values.get(h, item.get("label")) for h in t["header"]]
            if None in row:
                raise SystemExit(f"{item['title']}: set \"label\" for column {t['header'][row.index(None)]}")
            t["rows"].append(row)
        for t in reversed(found):
            arrange(t)
            lines[t["start"]:t["end"] + 1] = render_table(t)
        text = "\n".join(lines)
        for fix in changes.get("update", []):
            if fix.get("reference"):
                text = re.sub(rf"^\.\. \[#{re.escape(fix['key'])}\] .*$",
                              lambda _: f".. [#{fix['key']}] {fix['reference']}", text, flags=re.M)
        for key, body in new_refs.items():
            text = insert_reference(text, key, body)
        for key in {gone["key"] for gone in changes.get("remove", [])} - set(CITE.findall(text)):
            text = re.sub(rf"^\.\. \[#{re.escape(key)}\] .*\n\n?", "", text, flags=re.M)
        output[name] = text
    for name, text in output.items():
        write(name, text)
    print(" ".join(f"{k}={len(changes.get(k, []))}" for k in ("add", "update", "remove", "links")))
    return check()


def export() -> int:
    lines = read(FILES[0]).split("\n")
    print(json.dumps([row_dict(t, r) for t in tables(lines) for r in t["rows"]], ensure_ascii=False, indent=1))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check")
    sub.add_parser("export")
    sub.add_parser("collect").add_argument("files", nargs="+")
    sub.add_parser("verify").add_argument("file")
    sub.add_parser("apply").add_argument("file")
    args = parser.parse_args()
    if args.command == "check":
        return check()
    if args.command == "export":
        return export()
    if args.command == "collect":
        return collect(args.files)
    return verify(args.file) if args.command == "verify" else apply(args.file)


if __name__ == "__main__":
    sys.exit(main())
