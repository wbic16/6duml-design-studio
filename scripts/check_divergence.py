#!/usr/bin/env python3
"""check-divergence — warn when a project's design and its code diverge.

Part of the 6D UML Design Studio of 2045 (© 2026 Phext, Inc.).

Compares a project's design graph (its `.6duml`) against its code, using
the same static model `scripts/trace_design.py` extracts, and emits
explicit DIVERGENCE warnings. Will's requirement, verbatim: "also
include warnings when the design and code have diverged."

WARNING CLASSES

0. DESIGN-INCONSISTENT — a word is used in a node/edge statement but
   never bound with `word <name> <address>`. The strict grammar
   (scripts/validate_6duml.py) rejects such a file outright; this
   checker parses leniently, like llm/generate_skills.py, and surfaces
   each unbound word as a warning instead of dying on the first one.
1. DESIGN-WITHOUT-CODE — a bound design word (a named design element)
   with no corresponding file or definition in the traced code.
2. CODE-WITHOUT-DESIGN — a traced code module, or a file inside a
   partly-designed module, with no corresponding design word.
3. FLOW-DIVERGENCE — a design `depends` edge between two design words
   that both correspond to code, where the traced code shows no
   import/call path in the claimed direction; and the reverse: a traced
   file dependency whose two files both correspond to design words but
   no design edge, of any relation, connects those words.
4. STALE-GENERATED — a trace-design-stamped artifact (in --generated)
   whose content no longer matches a fresh trace of its module,
   re-derived and compared modulo the generation date; or whose module
   the tracer no longer finds. Body-level drift inside a function whose
   name and call structure survive is NOT detected — that would need a
   source hash stamped at generation time, which trace-design does not
   yet stamp (specified, not built).

THE MAPPING RULE (stated in every report; the honesty of this tool is
the rule's honesty):

- Design elements are the graph's BOUND design words — its named
  artifacts — grouped by Book (the Book component of each word's 5D
  address). Raw-address nodes are design-record entries (feedback
  batches, rulings); they are counted, not name-checked against code.
- Code units are the traced tree's files and their top-level
  definitions, extracted by trace-design's static model under the
  --exclude globs given.
- A design word corresponds to code when, under normalization
  (lowercase, non-alphanumerics stripped; definition names also split
  into camelCase/snake subtokens; singular/plural unified by dropping
  a trailing 's'), the word equals a file stem, a definition name, or
  one of its subtokens — or the word and token are prefix-related with
  the shorter side at least 4 characters (`worldgeo` ~ file `world`).
  Correspondence is many-to-many: one word may live in several files,
  one file may host several words.
- Only `depends` edges assert a code-level dependency and are
  flow-checked. Other relations (traces, documents, refines, ...) are
  design-record relations, not flow claims.

Warnings are warnings: this tool writes only its report, never touches
the design or the code, and exits 0 unless --strict is passed (then a
nonzero divergence count exits 1). A clean run says so explicitly:
`CLEAN` — never silence. Exit 2 is usage/IO error.

Usage:
    python3 scripts/check_divergence.py --design <file.6duml> \
        --code <source-tree> [--out <dir>] [--exclude <glob>]... \
        [--generated <dir>] [--strict]

The report is printed and written to <out>/divergence-report.md
(default out: the current directory).
"""

import argparse
import datetime
import re
import sys
from collections import OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "llm"))

import trace_design as td          # noqa: E402  (the tracer's static model)
import generate_skills as gs       # noqa: E402  (the lenient graph parser)

TOOL = "check-divergence (scripts/check_divergence.py)"
DATE_RE = re.compile(r"\b20\d{2}-\d{2}-\d{2}\b")
FLOW_RELATIONS = {"depends"}


# ---------------------------------------------------------------- matching

def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def subtokens(name):
    parts = re.split(r"[_\-\s]+", name)
    out = []
    for p in parts:
        out += [t.lower() for t in
                re.findall(r"[A-Z]+(?![a-z])|[A-Z][a-z0-9]*|[a-z0-9]+", p)]
    return out


def _variants(tok):
    v = {tok}
    if tok.endswith("s") and len(tok) > 1:
        v.add(tok[:-1])
    return v


def token_match(word, token):
    """Normalized word vs normalized token: equal (modulo plural 's'),
    or prefix-related with the shorter side at least 4 characters."""
    for wv in _variants(norm(word)):
        for tv in _variants(norm(token)):
            if not wv or not tv:
                continue
            if wv == tv:
                return True
            if min(len(wv), len(tv)) >= 4 and (wv.startswith(tv)
                                               or tv.startswith(wv)):
                return True
    return False


def word_matches_name(word, name):
    """A design word against a file stem or a definition name (the name
    itself, or any of its camelCase/snake subtokens)."""
    if token_match(word, name):
        return True
    return any(token_match(word, st) for st in subtokens(name))


# ---------------------------------------------------------------- design side

def unbound_refs(text, words):
    """Words used in node/edge statements but never bound. Returns
    {word: [line numbers]}. Mirrors generate_skills' lenient stance:
    collect them all instead of failing on the first."""
    refs = OrderedDict()
    for i, raw in enumerate(text.splitlines(), 1):
        line = gs.strip_comment(raw).strip()
        if not line:
            continue
        toks = line.split()
        cand = []
        if toks[0] == "node" and len(toks) >= 2:
            cand = [toks[1]]
        elif toks[0] == "edge" and len(toks) >= 4:
            cand = [toks[1], toks[3]]
        for tok in cand:
            if gs.ADDR_RE.match(tok):
                continue
            if tok not in words:
                refs.setdefault(tok, []).append(i)
    return refs


# ---------------------------------------------------------------- code model

def build_code_model(root, out_dir, excludes):
    """The tracer's static model, built exactly as trace_design.main
    builds it: files, definitions, resolved imports, module graph."""
    files = td.discover(root, out_dir, excludes)
    for sf in files:
        td.EXTRACTORS[sf.lang](sf, set())
    known = set()
    for sf in files:
        for (n, _k, _ln) in sf.defs:
            known.add(n)
    for sf in files:
        td.EXTRACTORS[sf.lang](sf, known)
    td.resolve_imports(files)

    def_home = {}
    for sf in files:
        for (n, _k, _ln) in sf.defs:
            def_home.setdefault(n, sf)
    files_by_name = {sf.rel: sf for sf in files}

    modules = {}
    for sf in files:
        modules.setdefault(td.module_of(sf), []).append(sf)
    module_names = {rel: (root.name if rel == "" else rel.replace("/", "-"))
                    for rel in modules}
    ordered_rels = sorted(modules, key=lambda r: (r != "", r))
    book_of = {rel: i + 1 for i, rel in enumerate(ordered_rels)}

    dep = {rel: set() for rel in modules}
    for sf in files:
        my = td.module_of(sf)
        targets = set(sf.import_files)
        for callees in sf.def_calls.values():
            for c in callees:
                home = def_home.get(c)
                if home is not None:
                    targets.add(home.rel)
        for t in targets:
            other = td.module_of(files_by_name[t])
            if other != my:
                dep[my].add(other)
    dependents = {rel: set() for rel in modules}
    for rel, ds in dep.items():
        for d in ds:
            dependents[d].add(rel)

    # File-level dependency graph (imports + cross-file calls).
    file_dep = {sf.rel: set() for sf in files}
    for sf in files:
        targets = set(sf.import_files)
        for callees in sf.def_calls.values():
            for c in callees:
                home = def_home.get(c)
                if home is not None:
                    targets.add(home.rel)
        file_dep[sf.rel] = {t for t in targets if t != sf.rel}

    return {
        "files": files, "def_home": def_home, "files_by_name": files_by_name,
        "modules": modules, "module_names": module_names,
        "ordered_rels": ordered_rels, "book_of": book_of,
        "dep": dep, "dependents": dependents, "file_dep": file_dep,
    }


def reachable(file_dep, sources, targets):
    """True if any target is reachable from any source following
    file_dep edges (sources themselves do not count)."""
    seen = set(sources)
    frontier = list(sources)
    while frontier:
        nxt = []
        for f in frontier:
            for t in file_dep.get(f, ()):
                if t in targets:
                    return True
                if t not in seen:
                    seen.add(t)
                    nxt.append(t)
        frontier = nxt
    return False


# ---------------------------------------------------------------- staleness

def regen_module_artifacts(model, root, rel, today):
    """Re-derive a module's trace-design artifacts in memory, exactly
    as trace_design.main generates them. Returns {filename: text}."""
    mfiles = sorted(model["modules"][rel], key=lambda s: s.rel)
    mname = model["module_names"][rel]
    slug = re.sub(r"[^A-Za-z0-9_-]", "-", mname).strip("-") or "module"
    flows = td.module_flows(mfiles, model["def_home"], model["files_by_name"])
    file_index = {}
    for i, sf in enumerate(mfiles, 1):
        file_index[sf.rel] = (i, sf.defs)
    out = {}
    out[f"{slug}.design.md"] = td.gen_design_doc(
        mname, mfiles, flows,
        sorted(model["module_names"][d] for d in model["dep"][rel]),
        sorted(model["module_names"][d] for d in model["dependents"][rel]),
        today, root.name)
    for i, (label, sf, synth, seq, trunc) in enumerate(flows, 1):
        entry_slug = re.sub(r"[^A-Za-z0-9_-]", "-",
                            Path(label.split("(")[0].strip()).name
                            or f"flow{i}").strip("-")
        out[f"{slug}.flow-{i}-{entry_slug}.6duml"] = td.gen_diagram(
            mname, model["book_of"][rel], label, sf, synth, seq,
            model["def_home"], file_index, today, trunc)
    return out


def first_difference(a, b):
    la, lb = a.splitlines(), b.splitlines()
    for i, (x, y) in enumerate(zip(la, lb)):
        if x != y:
            return (f"line {i + 1}: artifact has '{x[:100]}' — "
                    f"fresh trace has '{y[:100]}'")
    if len(la) != len(lb):
        return f"line count differs (artifact {len(la)}, fresh trace {len(lb)})"
    return "content differs"


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Warn when a project's design graph and its code have diverged.")
    ap.add_argument("--design", required=True, help="the project's .6duml design graph")
    ap.add_argument("--code", required=True, help="the project's source tree")
    ap.add_argument("--out", help="report directory (default: current directory)")
    ap.add_argument("--exclude", action="append", default=[],
                    help="glob of code files to exclude (repeatable)")
    ap.add_argument("--generated",
                    help="directory of trace-design output to staleness-check")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 when any divergence is found")
    args = ap.parse_args(argv)

    design_path = Path(args.design).resolve()
    root = Path(args.code).resolve()
    if not design_path.is_file():
        print(f"check-divergence: design file not found: {design_path}")
        return 2
    if not root.is_dir():
        print(f"check-divergence: code tree is not a directory: {root}")
        return 2
    out_dir = Path(args.out).resolve() if args.out else Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()

    design_text = design_path.read_text(encoding="utf-8", errors="replace")
    g = gs.parse_6duml(design_text)
    words = g["words"]                       # word -> address string
    addr_tuple = {}
    for w, a in words.items():
        m = gs.ADDR_RE.match(a)
        if m:
            addr_tuple[w] = tuple(int(x) for x in m.groups())
    addr_to_words = {}
    for w, a in words.items():
        addr_to_words.setdefault(a, []).append(w)

    def resolve_word(tok):
        if tok in words:
            return tok
        if gs.ADDR_RE.match(tok):
            ws = addr_to_words.get(tok)
            if ws:
                return ws[0]
        return None

    model = build_code_model(root, out_dir, args.exclude)
    files = model["files"]
    file_dep = model["file_dep"]

    # Correspondence, both directions.
    word_files = {w: set() for w in words}
    file_words = {sf.rel: set() for sf in files}
    for w in words:
        for sf in files:
            if word_matches_name(w, sf.path.stem):
                word_files[w].add(sf.rel)
                file_words[sf.rel].add(w)
                continue
            for (n, _k, _ln) in sf.defs:
                if word_matches_name(w, n):
                    word_files[w].add(sf.rel)
                    file_words[sf.rel].add(w)
                    break

    warnings = {0: [], 1: [], 2: [], 3: [], 4: []}
    notes = []

    # --- class 0: design-internal inconsistency (unbound words)
    unbound = unbound_refs(design_text, words)
    for w, lines in unbound.items():
        where = ", ".join(f"{design_path.name}:{ln}" for ln in lines[:6])
        if len(lines) > 6:
            where += f", +{len(lines) - 6} more"
        warnings[0].append(
            f"DESIGN-INCONSISTENT: word '{w}' is used ({where}) but never "
            f"bound — no `word {w} <address>` statement exists in "
            f"{design_path.name}. The strict grammar "
            f"(scripts/validate_6duml.py) rejects this file; bind the "
            f"word or remove its uses.")

    # --- class 1: design without code
    book_tally = {}
    for w in words:
        book = addr_tuple[w][1] if w in addr_tuple else "?"
        tally = book_tally.setdefault(book, [0, 0])
        tally[1] += 1
        if word_files[w]:
            tally[0] += 1
        else:
            warnings[1].append(
                f"DESIGN-WITHOUT-CODE: design word '{w}' (Book {book}, "
                f"address {words[w]} in {design_path.name}) has no "
                f"corresponding file or definition in the traced code "
                f"({root}, {len(files)} file(s) traced).")

    # --- class 2: code without design
    for rel in model["ordered_rels"]:
        mfiles = model["modules"][rel]
        mname = model["module_names"][rel]
        module_words = set()
        for sf in mfiles:
            module_words |= file_words[sf.rel]
        if not module_words and not any(
                word_matches_name(w, mname) for w in words):
            warnings[2].append(
                f"CODE-WITHOUT-DESIGN: code module '{mname}' "
                f"({root / rel if rel else root}, {len(mfiles)} file(s)) "
                f"corresponds to no design word in {design_path.name} — "
                f"no file or definition in it matches any bound word.")
            continue
        for sf in mfiles:
            if not file_words[sf.rel]:
                warnings[2].append(
                    f"CODE-WITHOUT-DESIGN: code file '{sf.rel}' "
                    f"({sf.path}, {len(sf.defs)} definition(s)) "
                    f"corresponds to no design word in {design_path.name}.")

    # --- class 3: flow divergence
    flow = {"depends_total": 0, "unbound": 0, "unnamed": 0, "unmatched": 0,
            "checkable": 0, "colocated": 0, "path_ok": 0,
            "rev_pairs": 0, "rev_designed": 0, "rev_skipped": 0}
    for (ftok, ttok, rel) in g["edges"]:
        if rel not in FLOW_RELATIONS:
            continue
        flow["depends_total"] += 1
        fw, tw = resolve_word(ftok), resolve_word(ttok)
        if fw is None or tw is None:
            if (not gs.ADDR_RE.match(ftok) and ftok not in words) or \
               (not gs.ADDR_RE.match(ttok) and ttok not in words):
                flow["unbound"] += 1
            else:
                flow["unnamed"] += 1
            continue
        if not word_files[fw] or not word_files[tw]:
            flow["unmatched"] += 1
            continue
        flow["checkable"] += 1
        srcs, tgts = word_files[fw], word_files[tw]
        if srcs & tgts:
            flow["colocated"] += 1
            continue
        if reachable(file_dep, srcs, tgts):
            flow["path_ok"] += 1
        elif reachable(file_dep, tgts, srcs):
            warnings[3].append(
                f"FLOW-DIVERGENCE: design edge '{fw} -> {tw} : {rel}' "
                f"({design_path.name}) claims {fw} depends on {tw}, but "
                f"the traced code shows a path only in the reverse "
                f"direction ({', '.join(sorted(tgts))} -> "
                f"{', '.join(sorted(srcs))}); no import/call path from "
                f"{', '.join(sorted(srcs))} to {', '.join(sorted(tgts))} "
                f"exists in {root}.")
        else:
            warnings[3].append(
                f"FLOW-DIVERGENCE: design edge '{fw} -> {tw} : {rel}' "
                f"({design_path.name}) claims {fw} depends on {tw}, but "
                f"the traced code shows no import/call path between "
                f"their code ({', '.join(sorted(srcs))} -> "
                f"{', '.join(sorted(tgts))}) in {root}.")
    # reverse: traced dependencies with no design edge
    design_pairs = set()
    for (ftok, ttok, _rel) in g["edges"]:
        fw, tw = resolve_word(ftok), resolve_word(ttok)
        if fw and tw:
            design_pairs.add((fw, tw))
            design_pairs.add((tw, fw))
    for sf in files:
        for tgt in sorted(file_dep[sf.rel]):
            flow["rev_pairs"] += 1
            if not file_words[sf.rel] or not file_words[tgt]:
                flow["rev_skipped"] += 1
                continue
            if any((a, b) in design_pairs
                   for a in file_words[sf.rel] for b in file_words[tgt]):
                flow["rev_designed"] += 1
            else:
                warnings[3].append(
                    f"FLOW-DIVERGENCE: traced code dependency "
                    f"'{sf.rel} -> {tgt}' ({root}) has no design edge "
                    f"between the words of {sf.rel} "
                    f"({', '.join(sorted(file_words[sf.rel]))}) and the "
                    f"words of {tgt} "
                    f"({', '.join(sorted(file_words[tgt]))}) in "
                    f"{design_path.name}.")

    # --- class 4: staleness of generated artifacts (re-derivation)
    stale_checked = 0
    if args.generated:
        gen_dir = Path(args.generated).resolve()
        if not gen_dir.is_dir():
            print(f"check-divergence: --generated is not a directory: {gen_dir}")
            return 2
        slug_to_rel = {}
        for rel in model["ordered_rels"]:
            mname = model["module_names"][rel]
            slug = re.sub(r"[^A-Za-z0-9_-]", "-", mname).strip("-") or "module"
            slug_to_rel[slug] = rel
        regen_cache = {}
        for p in sorted(gen_dir.iterdir()):
            if not p.is_file() or p.name == "trace-report.md":
                continue
            try:
                text = p.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if "Statically derived" not in text or "trace-design" not in text:
                continue  # not a trace-design artifact; not ours to judge
            stale_checked += 1
            if p.name.endswith(".design.md"):
                slug = p.name[: -len(".design.md")]
            elif ".flow-" in p.name:
                slug = p.name.split(".flow-")[0]
            else:
                warnings[4].append(
                    f"STALE-GENERATED: generated artifact '{p.name}' "
                    f"({p}) does not follow trace-design's naming, so "
                    f"its module cannot be determined for re-derivation.")
                continue
            rel = slug_to_rel.get(slug)
            if rel is None:
                warnings[4].append(
                    f"STALE-GENERATED: generated artifact '{p.name}' "
                    f"({p}) belongs to module '{slug}', which the "
                    f"tracer no longer finds in {root}.")
                continue
            if rel not in regen_cache:
                regen_cache[rel] = regen_module_artifacts(model, root, rel, today)
            fresh = regen_cache[rel].get(p.name)
            if fresh is None:
                warnings[4].append(
                    f"STALE-GENERATED: generated artifact '{p.name}' "
                    f"({p}) is no longer produced by a fresh trace of "
                    f"module '{model['module_names'][rel]}' in {root} — "
                    f"the flow or document it records is gone.")
            elif DATE_RE.sub("DATE", fresh) != DATE_RE.sub("DATE", text):
                warnings[4].append(
                    f"STALE-GENERATED: generated artifact '{p.name}' "
                    f"({p}) no longer matches a fresh trace of module "
                    f"'{model['module_names'][rel]}' in {root} — "
                    f"{first_difference(DATE_RE.sub('DATE', text), DATE_RE.sub('DATE', fresh))}. "
                    f"Regenerate with scripts/trace_design.py.")
    else:
        notes.append("Staleness (class 4) not checked: no --generated "
                     "directory given.")

    # --- report
    total = sum(len(v) for v in warnings.values())
    class_names = {
        0: "Design-internal inconsistency (unbound words)",
        1: "Design without code",
        2: "Code without design",
        3: "Flow divergence",
        4: "Stale generated artifacts",
    }
    report = [
        "# check-divergence run report",
        "",
        f"- Design: {design_path} (\"{g['name']}\": {len(words)} bound "
        f"words, {len(g['nodes'])} nodes, {len(g['edges'])} edges)",
        f"- Code: {root} ({len(files)} source file(s) traced by "
        f"trace-design's static model)",
        f"- Date: {today}",
        f"- Excludes: {', '.join(args.exclude) if args.exclude else '(none)'}",
        f"- Tool: {TOOL}",
        "",
        "## The mapping rule",
        "",
        "Design elements are the graph's bound design words, grouped by",
        "Book. A word corresponds to code when, under normalization",
        "(lowercase, punctuation stripped, definition names split into",
        "camelCase/snake subtokens, plural 's' dropped), it equals a",
        "file stem, a definition name, or one of its subtokens — or is",
        "prefix-related to one with the shorter side at least 4",
        "characters. Only `depends` design edges are flow-checked.",
        "Raw-address design nodes are record entries, counted but not",
        "name-checked. Correspondence is a name heuristic over a static",
        "model: a warning is a place to look, not a verdict.",
        "",
        "## Summary",
        "",
    ]
    for cls in range(5):
        report.append(f"- Class {cls} — {class_names[cls]}: "
                      f"{len(warnings[cls])} warning(s)")
    report += [
        f"- Design words with code, by Book: " + ", ".join(
            f"Book {b}: {t[0]}/{t[1]}" for b, t in sorted(
                book_tally.items(), key=lambda kv: str(kv[0]))),
        f"- Flow coverage: {flow['depends_total']} `depends` edge(s): "
        f"{flow['checkable']} checkable ({flow['colocated']} co-located "
        f"in one file, {flow['path_ok']} with a traced path), "
        f"{flow['unmatched']} with a word that has no code, "
        f"{flow['unnamed']} with an addressed (unnamed) endpoint, "
        f"{flow['unbound']} with an unbound endpoint. Reverse: "
        f"{flow['rev_pairs']} traced file dependenc(ies), "
        f"{flow['rev_designed']} designed, {flow['rev_skipped']} not "
        f"checkable (a file with no design words).",
    ]
    if args.generated:
        report.append(f"- Staleness coverage: {stale_checked} "
                      f"trace-design artifact(s) re-derived and compared.")
    for n in notes:
        report.append(f"- Note: {n}")
    report.append("")
    for cls in range(5):
        report.append(f"## Class {cls} — {class_names[cls]}")
        report.append("")
        if warnings[cls]:
            for w in warnings[cls]:
                report.append(f"- WARNING: {w}")
        else:
            report.append("- none")
        report.append("")
    if total:
        report.append(f"DIVERGENCES: {total}")
    else:
        report.append("DIVERGENCES: 0")
        report.append("CLEAN: design and code agree under the mapping "
                      "rule stated above.")
    text = "\n".join(report) + "\n"
    (out_dir / "divergence-report.md").write_text(text, encoding="utf-8")
    print(text)
    if args.strict and total:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
