#!/usr/bin/env python3
"""Quality checks C-1..C-4 of the MWB1 UI inventory corpus (PLAN design step 3, PD-4, PD-10).

Usage:
    python3 tools/check_corpus.py [--corpus DIR] [--repo MWB1] [--pin SHA]
    python3 tools/check_corpus.py --self-test

Defaults: corpus = the folder above tools/, repo = /home/lps/work/repos/mapping-workbench,
pin = 6cb1672c. Prints nothing and exits 0 when every check passes; otherwise one line per
failure, `C-n <file>: <what>`, and exits 1.

- C-1 index: page files under mapping_workbench/frontend/src/pages at the pin = source files
  cited in index.md + 2 (_app.js, _document.js) + the api/ route; each cited source exists;
  every status is `documented`, `partial (...)` or `todo (...)`; every linked page exists.
- C-2 elements: for each screen page with a default capture captures/<ID>.json:
  (a) exactly one line `Check: T interactive nodes = P page + S shell.` with T = P + S and
      T = len(elements); (b) S is 0 for SHELL-02..09, OTH-08..31 and API-01 (outside the app
      layout), else 28;
  (c) element ids `<ID>.Enn` (optional letter suffix; <ID> is any screen the index maps to the
      page), unique, and element rows >= distinct page nodes after removing the 28 app-layout
      shell nodes and grouping: an `input` whose centre lies inside a combobox or list-item node
      merges into it (hidden input, wrapped checkbox); the tabs of one strip (role tab, same y)
      are one node; the pagination controls of one table (aria "rows per page", "Go to … page",
      "page n", on one line, plus a select on that line) are one node; repeated row actions
      (same tag and text) are one node. Documented exception (ROW_COUNT_EXCEPTIONS): API-01,
      Swagger UI, one row per kind of control.
- C-3 links: every markdown link into img/, captures/, areas/ and every `img/...`,
  `captures/...`, `areas/...` code span (corpus-relative) resolves; every evidence path starting
  mapping_workbench/ exists at the pin (`git cat-file -e <pin>:<path>`, batched).
- C-4 ids: FIND ids in findings.md contiguous from 001 and ordered (PD-10); no placeholder ids
  `FIND-[A-Za-z]` (the format notation `FIND-nnn` is not a placeholder); REQ ids well-formed
  (`REQ-<AREA>-nnn`, AREA = file name), unique per area; every REQ row's trace (last cell) cites
  `<ID>.Enn` or `API-…`, or, for a requirement with no UI element or endpoint, a screen id
  `<ID>` or an evidence path `mapping_workbench/…`.
"""
import argparse
import collections
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PIN = "6cb1672c"
REPO = "/home/lps/work/repos/mapping-workbench"
PAGES = "mapping_workbench/frontend/src/pages/"
SHELL0 = re.compile(r"^(SHELL-0[2-9]|OTH-(0[89]|[12]\d|3[01])|API-01)$")  # pages outside the app layout
ROW_COUNT_EXCEPTIONS = {  # C-2(c) row count not checked; reason
    "API-01": "Swagger UI is documented one row per kind of control; operations, paths, tags and "
              "schemas each carry their own text, so (tag, text) grouping cannot merge them",
}
PAGER = re.compile(r"rows per page|^Go to (first|previous|next|last) page$|^Go to page \d+$|^page \d+$")
CHECK = re.compile(r"^Check: (\d+) interactive nodes = (\d+) page \+ (\d+) shell\.", re.M)
STATUS = re.compile(r"documented( \(.*\))?|partial \(.+\)|todo \(.+\)")
SCREEN = re.compile(r"[A-Z]+-\d{2}")
# The 28 nodes of the app layout (SHELL-01) as (tag, role, aria, href, text); region text is the
# project name, so it is ignored.
_A = "/app/"
SHELL = [("div", "region", "scrollable content", None, ""), ("button", None, "Language", None, ""),
         ("button", None, "Change time zone", None, "UTC +1"), ("button", None, None, None, ""),
         ("button", None, None, None, ""), ("button", None, None, None, ""), ("a", None, None, "/", ""),
         ("a", None, "Dashboard", "/", ""), ("iframe", "application", "JSD widget", None, "")]
for _label, _over, _dev in [("Source & Target", "test-data-suites", "test-data-suites"),
                            ("Elements Definition", "fields-and-nodes/overview", "fields-and-nodes/develop"),
                            ("Conceptual Mappings", "conceptual-mapping-rules/overview",
                             "conceptual-mapping-rules/develop"),
                            ("Technical Mappings", "triple-map-fragments", "triple-map-fragments"),
                            ("Quality Control", "sparql-test-suites", "sparql-test-suites"),
                            ("Mapping Packages", "mapping-packages", "mapping-packages")]:
    SHELL += [("a", None, None, _A + _over, _label), ("button", None, None, None, _label),
              ("a", None, _label, _A + _dev, "")]
SHELL.append(("a", None, "Process Monitor", "/app/tasks", ""))
assert len(SHELL) == 28


def page_groups(elements, shell):
    """Distinct page nodes of a capture after the C-2(c) grouping."""
    left = collections.Counter(SHELL) if shell else collections.Counter()
    page = []
    for e in elements:
        if left[node_key(e)]:
            left[node_key(e)] -= 1
        else:
            page.append(e)

    def inside(e, o):  # centre of e in o's box: a switch's input sticks out of its list item
        cx, cy = e["x"] + e["w"] / 2, e["y"] + e["h"] / 2
        return o["x"] <= cx <= o["x"] + o["w"] and o["y"] <= cy <= o["y"] + o["h"]
    wrappers = [o for o in page if o["role"] == "combobox" or o["tag"] == "li"]
    groups, pagers = set(), []
    for e in page:
        if e["tag"] == "input" and any(inside(e, o) for o in wrappers):
            continue  # hidden input of a select, or checkbox in its list item
        if e["role"] == "tab":
            groups.add(("tab", e["y"]))
        elif PAGER.search(e["aria"] or ""):
            pagers.append(e["y"])
        elif e["role"] != "combobox":
            groups.add((e["tag"], e["text"]))
    # a rows-per-page select without the aria label is part of the pager on its line
    groups |= {(e["tag"], e["text"]) for e in page if e["role"] == "combobox"
               and not any(abs(e["y"] - y) <= 20 for y in pagers)}
    for i, y in enumerate(sorted(pagers)):  # one table's pager is one line (select sits ~5 px higher)
        if i == 0 or y - prev > 20:
            groups.add(("pager", y))
        prev = y
    return groups


def node_key(e):
    return e["tag"], e["role"], e["aria"], e["href"], "" if e["role"] == "region" else e["text"]


def table_rows(text):
    for line in text.splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s|:-]+$", line):
            yield [c.strip() for c in line.strip().strip("|").split("|")]


def md_files(corpus):
    for p in sorted(corpus.rglob("*.md")):
        yield p.relative_to(corpus).as_posix(), p.read_text(encoding="utf-8")


def git(repo, *args, stdin=None):
    return subprocess.run(["git", "-C", str(repo), *args], input=stdin, capture_output=True,
                          text=True, check=True).stdout


def index_rows(corpus):
    """(id, link or None, source cell, status cell) for each screen row of index.md."""
    for cells in table_rows((corpus / "index.md").read_text(encoding="utf-8")):
        m = SCREEN.match(cells[0].lstrip("["))
        if m and len(cells) >= 5:
            link = re.search(r"\]\(([^)]+)\)", cells[0])
            yield m.group(), link and link.group(1), cells[2], cells[-1]


def check_c1(corpus, repo, pin):
    out = []
    files = [f[len(PAGES):] for f in git(repo, "ls-tree", "-r", "--name-only", pin, PAGES).splitlines()
             if re.search(r"\.(js|jsx|ts|tsx)$", f)]  # pages/ also holds .scss files, not pages
    sources = []
    for sid, link, source, status in index_rows(corpus):
        sources += [s for s in re.findall(r"`([^`]+)`", source) if s.endswith(".js") and not s.startswith("../")]
        if not STATUS.fullmatch(status):
            out.append(f"C-1 index.md: {sid} status '{status}' is not documented, partial (…) or todo (…)")
        if link and not (corpus / link.split("#")[0]).exists():
            out.append(f"C-1 index.md: {sid} links to missing page {link}")
    for s in sources:
        hit = [f for f in files if f.endswith(s[1:])] if s.startswith("…") else [s] if s in files else []
        if not hit:
            out.append(f"C-1 index.md: source {s} is not a page file at {pin}")
    api = [f for f in files if f.startswith("api/")]
    if len(files) != len(sources) + 2 + len(api) or len(api) != 1:
        out.append(f"C-1 index.md: {len(files)} page files at {pin} != {len(sources)} index sources"
                   f" + 2 (_app.js, _document.js) + {len(api)} api route(s)")
    return out


def check_c2(corpus):
    out = []
    pages_of = collections.defaultdict(set)  # page file -> screen ids the index maps to it
    for sid, link, _, _ in index_rows(corpus):
        if link:
            pages_of[link.split("#")[0]].add(sid)
    for rel, text in md_files(corpus):
        m = re.match(r"areas/[A-Z]+/([A-Z]+-\d{2})", rel)
        cap = m and corpus / "captures" / f"{m.group(1)}.json"
        if not cap or not cap.exists():
            continue
        sid = m.group(1)
        elements = json.loads(cap.read_text(encoding="utf-8"))["elements"]
        want_shell = 0 if SHELL0.match(sid) else 28
        checks = CHECK.findall(text)
        if len(checks) != 1:
            out.append(f"C-2 {rel}: {len(checks)} 'Check: T interactive nodes = P page + S shell.' lines, want 1")
        else:
            t, p, s = map(int, checks[0])
            if t != p + s:
                out.append(f"C-2 {rel}: Check total {t} != {p} page + {s} shell")
            if t != len(elements):
                out.append(f"C-2 {rel}: Check total {t} != {len(elements)} elements in {cap.name}")
            if s != want_shell:
                out.append(f"C-2 {rel}: Check shell {s}, want {want_shell}")
        ids = pages_of.get(rel, set()) | {sid}
        rows = [c[0] for c in table_rows(text) if re.search(r"\.E\d", c[0])]
        for bad in [r for r in rows if not re.fullmatch(r"([A-Z]+-\d{2})\.E\d{2}[a-z]?", r)
                    or r.split(".")[0] not in ids]:
            out.append(f"C-2 {rel}: malformed element id '{bad}'")
        for dup, n in collections.Counter(rows).items():
            if n > 1:
                out.append(f"C-2 {rel}: element id {dup} appears {n} times")
        distinct = len(page_groups(elements, want_shell))
        if len(rows) < distinct and sid not in ROW_COUNT_EXCEPTIONS:
            out.append(f"C-2 {rel}: {len(rows)} element rows < {distinct} distinct page nodes in {cap.name}")
    return out


EVIDENCE = re.compile(r"(?<![\w/.])mapping_workbench/[^\s`'\"|()<>,;]+")


def check_c3(corpus, repo, pin):
    out, evidence = [], {}
    for rel, text in md_files(corpus):
        base = (corpus / rel).parent
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            path = target.split("#")[0]
            if {"img", "captures", "areas"} & set(path.split("/")) and not (base / path).exists():
                out.append(f"C-3 {rel}: broken link {target}")
        for span in re.findall(r"`((?:img|captures|areas)/[^`\s]+)`", text):
            if not re.search(r"[<*…{]", span) and not (corpus / span).exists():
                out.append(f"C-3 {rel}: missing {span}")
        for raw in EVIDENCE.findall(text):
            path = re.split(r"[:@]", raw, maxsplit=1)[0].rstrip(".")
            if not re.search(r"[<*…{]", path) and "..." not in path.split("/"):
                evidence.setdefault(path, rel)
    if evidence:
        paths = sorted(evidence)
        res = git(repo, "cat-file", "--batch-check", stdin="".join(f"{pin}:{p}\n" for p in paths))
        for p, line in zip(paths, res.splitlines()):
            if line.endswith(" missing"):
                out.append(f"C-3 {evidence[p]}: evidence path {p} not at {pin}")
    return sorted(set(out), key=out.index)


def check_c4(corpus):
    out = []
    finds = [c[0] for c in table_rows((corpus / "findings.md").read_text(encoding="utf-8"))
             if re.fullmatch(r"FIND-\d+", c[0])]
    for n, fid in enumerate(finds, 1):
        if fid != f"FIND-{n:03d}":
            out.append(f"C-4 findings.md: row {n} is {fid}, want FIND-{n:03d}")
            break
    for rel, text in md_files(corpus):
        for ph in sorted(set(re.findall(r"FIND-[A-Za-z][\w-]*", text)) - {"FIND-nnn"}):
            out.append(f"C-4 {rel}: placeholder id {ph}")
    for req in sorted((corpus / "requirements").glob("*.md")):
        rel = req.relative_to(corpus).as_posix()
        seen = collections.Counter()
        for cells in table_rows(req.read_text(encoding="utf-8")):
            if not cells[0].startswith("REQ"):
                continue
            seen[cells[0]] += 1
            if not re.fullmatch(rf"REQ-{req.stem}-\d{{3}}", cells[0]):
                out.append(f"C-4 {rel}: malformed id {cells[0]}")
            if not re.search(r"[A-Z]+-\d{2}[a-z]?\.E\d|API-|\b[A-Z]+-\d{2}\b|mapping_workbench/", cells[-1]):
                out.append(f"C-4 {rel}: {cells[0]} cites no element, API or screen id or evidence path")
        out += [f"C-4 {rel}: {r} appears {n} times" for r, n in seen.items() if n > 1]
    return out


def run(corpus, repo, pin):
    return check_c1(corpus, repo, pin) + check_c2(corpus) + check_c3(corpus, repo, pin) + check_c4(corpus)


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        repo, corpus = Path(tmp) / "repo", Path(tmp) / "corpus"
        pages = repo / PAGES
        for f in ["_app.js", "_document.js", "api/auth.js", "x/index.js", "x/[id]/edit.js"]:
            (pages / f).parent.mkdir(parents=True, exist_ok=True)
            (pages / f).write_text("x")
        git(repo, "init", "-q")
        git(repo, "add", ".")
        git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "f")
        pin = git(repo, "rev-parse", "HEAD").strip()
        files = {
            "index.md": "| id | route | source | reach | status |\n|---|---|---|---|---|\n"
                        "| [XX-01](areas/XX/XX-01-a.md) | / | `x/index.js` | menu | documented |\n"
                        "| [XX-02](areas/XX/XX-02-b.md) | / | `…/[id]/edit.js` | menu | partial (why) |\n",
            "areas/XX/XX-01-a.md": "# XX-01\n![i](../../img/XX-01.png) `img/XX-01.png`\n"
                                   f"`{PAGES}x/index.js:3@{pin}`\n\n"
                                   "Check: 30 interactive nodes = 2 page + 28 shell.\n\n"
                                   "| id | kind |\n|---|---|\n| XX-01.E01 | b |\n| XX-01.E02 | b |\n",
            "areas/XX/XX-02-b.md": "# XX-02\n",
            "img/XX-01.png": "",
            "findings.md": "| id | k |\n|---|---|\n| FIND-001 | a |\n| FIND-002 | b |\n",
            "requirements/XX.md": "| id | r | trace |\n|---|---|---|\n| REQ-XX-001 | r | XX-01.E01 |\n"
                                  "| REQ-XX-002 | r | API-X-01 |\n",
        }
        def node(tag, text, role=None, x=0, y=0, w=10, h=10):
            return {"tag": tag, "role": role, "aria": None, "href": None, "text": text, "x": x, "y": y, "w": w, "h": h}
        page = [node("button", "A"), node("a", "B")]
        shell = [dict(zip(["tag", "role", "aria", "href", "text"], k), x=0, y=0, w=1, h=1) for k in SHELL]
        # C-2(c) grouping: tabs of one strip, a select's hidden input, a checkbox in its list item,
        # repeated row actions are one node each; a second strip or a free input is not merged
        assert len(page_groups(shell + page, True)) == 2
        grouped = [node("button", "T1", "tab", y=5), node("button", "T2", "tab", y=5),
                   node("div", "CLASS", "combobox", 0, 100, 500, 57), node("input", "CLASS", None, 0, 136, 500, 21),
                   node("li", "All", "menuitem", 0, 200, 400, 54), node("input", "", None, 5, 206, 42, 42),
                   node("input", "on", None, -30, 210, 100, 38),  # switch input sticking out of its li
                   node("button", "", y=300), node("button", "", y=340)]
        assert len(page_groups(grouped, False)) == 4, page_groups(grouped, False)
        assert len(page_groups(grouped + [node("button", "T3", "tab", y=60), node("input", "", y=900)], False)) == 6
        pager = [dict(node("button", t, y=y), aria=a) for t, y, a in
                 [("25", 736, "rows per page"), ("", 741, "Go to first page"), ("1", 741, "page 1"),
                  ("2", 741, "Go to page 2"), ("", 741, "Go to last page")]]
        assert len(page_groups(grouped + pager, False)) == 5  # one table's pager = one node
        assert len(page_groups(grouped + pager + [node("div", "5", "combobox", 1337, 745)], False)) == 5
        second = [dict(p, y=p["y"] + 400) for p in pager]
        assert len(page_groups(grouped + pager + second, False)) == 6  # a second table's pager is another
        files["captures/XX-01.json"] = json.dumps({"elements": shell + page})
        for name, body in files.items():
            (corpus / name).parent.mkdir(parents=True, exist_ok=True)
            (corpus / name).write_text(body)
        assert run(corpus, repo, pin) == [], run(corpus, repo, pin)

        def broken(name, old, new, expect):
            p = corpus / name
            good = p.read_text()
            p.write_text(good.replace(old, new))
            got = run(corpus, repo, pin)
            p.write_text(good)
            assert any(g.startswith(expect) for g in got), (name, new, got)  # one defect may fail 2 checks

        broken("index.md", "partial (why)", "partial", "C-1 index.md: XX-02 status")
        broken("index.md", "XX-02-b.md", "XX-02-c.md", "C-1 index.md: XX-02 links to missing")
        broken("index.md", "`x/index.js`", "`x/other.js`", "C-1 index.md: source x/other.js")
        broken("index.md", "`x/index.js`", "`x/index.js`, `x/[id]/edit.js`", "C-1 index.md: 5 page files")
        broken("areas/XX/XX-01-a.md", "= 2 page", "= 3 page", "C-2 areas/XX/XX-01-a.md: Check total 30 != 3")
        broken("areas/XX/XX-01-a.md", "30 interactive", "31 interactive", "C-2 areas/XX/XX-01-a.md: Check total 31 != 30 el")
        broken("areas/XX/XX-01-a.md", "Check: ", "Check (phase 3): ", "C-2 areas/XX/XX-01-a.md: 0 'Check")
        broken("areas/XX/XX-01-a.md", "XX-01.E02", "XX-01.E01", "C-2 areas/XX/XX-01-a.md: element id XX-01.E01 appears")
        broken("areas/XX/XX-01-a.md", "XX-01.E02", "XX-0n.E02", "C-2 areas/XX/XX-01-a.md: malformed element id")
        broken("areas/XX/XX-01-a.md", "| XX-01.E02 | b |\n", "", "C-2 areas/XX/XX-01-a.md: 1 element rows < 2")
        broken("areas/XX/XX-01-a.md", "](../../img/XX-01.png)", "](../img/XX-01.png)", "C-3 areas/XX/XX-01-a.md: broken link")
        broken("areas/XX/XX-01-a.md", "`img/XX-01.png`", "`img/XX-09.png`", "C-3 areas/XX/XX-01-a.md: missing img/XX-09")
        broken("areas/XX/XX-01-a.md", "x/index.js:3", "x/gone.js:3", "C-3 areas/XX/XX-01-a.md: evidence path")
        broken("findings.md", "FIND-002", "FIND-003", "C-4 findings.md: row 2 is FIND-003")
        broken("findings.md", "| b |", "| see FIND-SPQ-a |", "C-4 findings.md: placeholder id FIND-SPQ-a")
        broken("requirements/XX.md", "REQ-XX-002", "REQ-XX-001", "C-4 requirements/XX.md: REQ-XX-001 appears 2")
        broken("requirements/XX.md", "REQ-XX-002", "REQ-YY-002", "C-4 requirements/XX.md: malformed id")
        broken("requirements/XX.md", "API-X-01", "nothing", "C-4 requirements/XX.md: REQ-XX-002 cites no")
        broken("requirements/XX.md", "| r | API-X-01", "| see XX-01 | `x.py:3`", "C-4 requirements/XX.md: REQ-XX-002 cites no")
        for ok in ["XX-01 default state", f"`{PAGES}x/index.js:3`"]:  # screen id or evidence path is enough
            p = corpus / "requirements/XX.md"
            good = p.read_text()
            p.write_text(good.replace("API-X-01", ok))
            assert run(corpus, repo, pin) == [], (ok, run(corpus, repo, pin))
            p.write_text(good)
        # shell is 0 for logged-out screens: the same page as SHELL-03 must state 0 shell
        (corpus / "captures/XX-01.json").rename(corpus / "captures/SHELL-03.json")
        (corpus / "areas/XX/XX-01-a.md").rename(corpus / "areas/XX/SHELL-03-a.md")
        assert any("Check shell 28, want 0" in f for f in run(corpus, repo, pin))
    print("self-test ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--corpus", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--repo", default=REPO)
    ap.add_argument("--pin", default=PIN)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    failures = run(args.corpus, args.repo, args.pin)
    print("\n".join(failures)) if failures else None
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
