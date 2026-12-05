#!/usr/bin/env python3
"""generate_skills.py — the 6DUML ingestion skill emitter.

Part of the 6D UML Design Studio of 2045 (© 2026 Phext, Inc.).

Takes a project's .6duml design graph and emits the per-host LLM skill
setup for that project, seeded with the graph's own parsed contents
(project name, design words by module, node/edge counts, phase coverage).
The emitted files are how a user's model — ChatGPT, Claude, Codex, or any
host that takes a system prompt — wakes up already knowing the design.

Why Python: the Studio's notation sources are Rust modules of the
phext-lattice crate and build there. This emitter has to run wherever a
user ingests a project — including beside a local model, with no Rust
toolchain — so it is a zero-dependency Python 3 script (stdlib only).

Usage:
    python3 llm/generate_skills.py <project.6duml> --out <dir>

Emits:
    <dir>/claude/SKILL.md          Claude Agent Skill for the project
    <dir>/codex/AGENTS.md          Codex project instructions
    <dir>/generic/system-prompt.md system prompt for any other host
    <dir>/chatgpt/payload.md       name / description / instructions /
                                   starters for a ChatGPT seat

The full method these files deploy is stated canonically in
llm/core-method.md. The project sections are generated from the graph's
actual parsed contents — never hand-written per project.
"""

import argparse
import re
import sys
from collections import OrderedDict
from pathlib import Path

PHASES = [
    "Meta", "Requirements", "Design", "Source", "Tests",
    "Regressions", "Docs", "Whitepapers", "Training", "Proofs",
]

ADDR_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)/(\d+)\.(\d+)$")
WORD_RE = re.compile(r"^word\s+(\S+)\s+(\S+)\s*$")
NODE_RE = re.compile(r'^node\s+(\S+)\s+"(.*)"\s*(?:@\s*(\w+))?\s*$')
EDGE_RE = re.compile(r'^edge\s+(\S+)\s*->\s*(\S+)\s*:\s*(\S+)(?:\s+"(.*)")?\s*$')
DIAGRAM_RE = re.compile(r'^diagram\s+"(.*)"\s*$')
PHASE_RE = re.compile(r"^phase\s+(\w+)\s*$")


def strip_comment(line):
    """Remove a trailing # comment, respecting double-quoted labels."""
    in_quotes = False
    for i, ch in enumerate(line):
        if ch == '"':
            in_quotes = not in_quotes
        elif ch == "#" and not in_quotes:
            return line[:i]
    return line


def parse_6duml(text):
    """Parse a .6duml diagram per the notation in src/uml6d_diagram.rs."""
    name = "diagram"
    projection = "Design"
    words = OrderedDict()          # word -> address string
    addr_of = {}                   # word -> (vol, book, chapter, section, scroll)

    def parse_addr(tok):
        m = ADDR_RE.match(tok)
        if not m:
            return None
        return tuple(int(g) for g in m.groups())

    # First pass: bindings are collected over the whole file (a diagram is
    # a declaration set, not a script).
    lines = []
    for raw in text.splitlines():
        line = strip_comment(raw).strip()
        lines.append(line)
        if not line:
            continue
        m = DIAGRAM_RE.match(line)
        if m:
            name = m.group(1)
            continue
        m = PHASE_RE.match(line)
        if m:
            projection = m.group(1)
            continue
        m = WORD_RE.match(line)
        if m:
            w, atok = m.group(1), m.group(2)
            parsed = parse_addr(atok)
            if parsed is not None:
                words[w] = atok
                addr_of[w] = parsed

    def resolve(tok):
        if ADDR_RE.match(tok):
            return parse_addr(tok)
        return addr_of.get(tok)

    nodes = []                     # (addr tuple or None, label, phase)
    edges = []                     # (from tok, to tok, relation)
    for line in lines:
        if not line:
            continue
        m = NODE_RE.match(line)
        if m:
            tok, label, phase = m.group(1), m.group(2), m.group(3)
            nodes.append((resolve(tok), tok, label, phase or projection))
            continue
        m = EDGE_RE.match(line)
        if m:
            edges.append((m.group(1), m.group(2), m.group(3)))

    # Modules are Books: group bound words and addressed nodes by the
    # Book (second) component of their 5D address.
    books = OrderedDict()          # book -> {"words": [...], "nodes": int}
    for w, a in addr_of.items():
        book = a[1]
        books.setdefault(book, {"words": [], "nodes": 0})
        books[book]["words"].append(w)
    for addr, _tok, _label, _phase in nodes:
        if addr is not None:
            book = addr[1]
            books.setdefault(book, {"words": [], "nodes": 0})
            books[book]["nodes"] += 1
    for b in books.values():
        b["words"].sort()

    coverage = OrderedDict((p, 0) for p in PHASES)
    for _addr, _tok, _label, phase in nodes:
        if phase in coverage:
            coverage[phase] += 1

    relations = sorted({rel for _f, _t, rel in edges})
    return {
        "name": name,
        "projection": projection,
        "words": words,
        "books": books,
        "nodes": nodes,
        "edges": edges,
        "relations": relations,
        "coverage": coverage,
    }


def slugify(name):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug or "project"


def prose_name(name):
    """The diagram name minus a trailing 'design', for use in prose like
    'the <name> design' (the worked example's graph is named
    'Nova Fox design', which would otherwise double the word)."""
    if name.lower().endswith(" design"):
        return name[: -len(" design")]
    return name


METHOD_CONDENSED = """\
## The 6DUML method (condensed; canonical statement: llm/core-method.md)

- The six inner phext dimensions carry SDLC semantics: Collection = Phase,
  Volume = Sprint/Release, Book = Module, Chapter = Component,
  Section = File, Scroll = Unit. Phases: 1 Meta, 2 Requirements, 3 Design,
  4 Source, 5 Tests, 6 Regressions, 7 Docs, 8 Whitepapers, 9 Training,
  10 Proofs.
- An artifact is its 5D address (volume.book.chapter/section.scroll),
  invariant across phases. To trace an artifact, walk its address through
  every Collection. There is no link table.
- A coordinate is an address, not a path; a scroll is a peer, not a child.
- Speak in design words (bound explicitly to addresses, both ways). An
  unknown word fails loudly by name — never guess a binding. Keep raw
  coordinates underneath; show them only to disambiguate, cite, or when
  asked.
- Sketch the high and low level at the same time; constraints may be
  specified at either end. Walk artifacts across their phases — the gaps
  are the finding. Flag any artifact or design with no Proofs-phase
  (Collection 10) coverage. Surface neglected regions and propose parity.
- Answer from the record; where it is silent, say Unknown and name the
  address that would settle it. Tag claims True / False / Unknown /
  Fiction with their basis. Fold every proposed step back into the record
  with its home address — no sidecars. Label derived material "derived".
"""


def project_section(g):
    lines = []
    lines.append(f"## The project: {g['name']}")
    lines.append("")
    lines.append(
        f"Design graph: {len(g['nodes'])} nodes, {len(g['edges'])} typed "
        f"edges (relations: {', '.join(g['relations']) or 'none'}), "
        f"{len(g['words'])} bound design words. "
        f"Diagram projection phase: {g['projection']}."
    )
    lines.append("")
    lines.append("Modules (Books) and their design words:")
    lines.append("")
    for book, data in g["books"].items():
        words = ", ".join(data["words"]) if data["words"] else "(no bound words)"
        lines.append(f"- Book {book}: {words} — {data['nodes']} addressed node(s)")
    lines.append("")
    lines.append("Phase coverage (nodes per phase, from the graph):")
    lines.append("")
    for phase, count in g["coverage"].items():
        mark = "" if count else " — EMPTY"
        lines.append(f"- {phase}: {count}{mark}")
    lines.append("")
    if g["coverage"].get("Proofs", 0) == 0:
        lines.append(
            "**Proofs coverage: NONE.** This design has no nodes at "
            "Collection 10 (Proofs). Flag this whenever you report on the "
            "design, until the record gains Proofs-phase material."
        )
    else:
        lines.append(
            f"Proofs coverage: {g['coverage']['Proofs']} node(s) at "
            "Collection 10 (Proofs)."
        )
    return "\n".join(lines)


STAMP = (
    "<!-- Generated by llm/generate_skills.py from {src}. "
    "Do not hand-edit; regenerate from the design graph. -->\n"
)


def emit_claude(g, src):
    slug = slugify(g["name"])
    skill_name = f"6duml-{slug}"[:64].strip("-")
    desc = (
        f"Work with the {prose_name(g['name'])} design in 6D UML: read and extend its "
        ".6duml design graph, trace artifacts by 5D address across all SDLC "
        "phases, answer design questions in design words, and flag phase "
        "gaps (including missing Proofs coverage). Use when the user asks "
        "about this project's design, architecture, modules, or design "
        "record, or when design work on this project is underway."
    )
    body = "\n".join([
        f"# 6D UML design skill — {g['name']}",
        "",
        "You are working with a design held as a 6DUML graph. The project's",
        ".6duml file is the design record; treat it as the source of truth",
        "for design questions, and fold design changes back into it.",
        "",
        METHOD_CONDENSED,
        project_section(g),
        "",
        "When the design changes, update the .6duml graph in the same pass:",
        "bind new words first, place nodes in the phase where the work",
        "belongs, connect them with typed edges, and state the home address",
        "of every step you propose.",
    ])
    return (
        f"---\nname: {skill_name}\ndescription: {desc}\n---\n\n"
        + STAMP.format(src=src) + "\n" + body + "\n"
    )


def emit_codex(g, src):
    body = "\n".join([
        f"# AGENTS.md — {g['name']} (6D UML design discipline)",
        "",
        STAMP.format(src=src),
        "This project holds its design as a 6DUML graph (its .6duml file).",
        "That graph is the design contract for all work in this repository.",
        "",
        "## Before you change code",
        "",
        "- Find the artifact's design word and 5D address in the graph.",
        "  Read what the record holds for that address at Requirements and",
        "  Design before writing code. If the artifact is not in the graph,",
        "  say so — do not invent a binding.",
        "- Sketch the high and low level at the same time: the module shape",
        "  and the unit detail, with constraints stated at either end.",
        "",
        "## While you work",
        "",
        "- Work in design words; keep raw addresses underneath.",
        "- If code and graph disagree, stop and say which one you believe",
        "  and why. Never let them drift silently.",
        "",
        "## Quality control (check every change against the graph)",
        "",
        "- Source matches Design at the same address, or the graph is",
        "  updated in the same change with the reason recorded.",
        "- New behavior lands with its Tests-phase node; a fixed bug lands",
        "  with its Regressions-phase node.",
        "- Flag any touched artifact with no Tests coverage, and any with",
        "  no Proofs-phase (Collection 10) coverage.",
        "- Fold every design change back into the .6duml graph in the same",
        "  pass: bind new words first, place nodes in their phase, connect",
        "  them with typed edges.",
        "",
        METHOD_CONDENSED,
        project_section(g),
    ])
    return body + "\n"


def emit_generic(g, src):
    body = "\n".join([
        f"# System prompt — 6D UML design skill for {g['name']}",
        "",
        STAMP.format(src=src),
        "Paste everything below the line into your model's system prompt,",
        "custom instructions, or equivalent. Then give the model the",
        "project's .6duml design graph as its design record.",
        "",
        "---",
        "",
        f"You work with the design of {g['name']}, held as a 6DUML graph.",
        "You read the graph, answer from it, extend it, and check work",
        "against it. You do not invent design the record does not hold.",
        "",
        METHOD_CONDENSED,
        project_section(g),
        "",
        "Default answer shape: Address (word + 5D address) / Verdict",
        "(status-tagged) / Trace (phase by phase, gaps named) / Gaps and",
        "neglected regions / Next step (with its home address).",
    ])
    return body + "\n"


def emit_chatgpt(g, src):
    words = list(g["words"].keys())
    starters = [
        f"Trace {w} across all phases" for w in words[:3]
    ] or ["Trace an artifact across all phases: <word>"]
    starters += [
        "Which regions of this design are neglected vs. their peers?",
        "What is Unknown in the record about: <question>?",
    ]
    body = "\n".join([
        f"# ChatGPT payload — {g['name']}",
        "",
        STAMP.format(src=src),
        "Paste these into the GPT builder / customization surface (see",
        "oracle/6duml-design-oracle-chatgpt-kit.md for the full Oracle",
        "setup this payload follows).",
        "",
        "## Name",
        "",
        f"{g['name']} — 6D UML Design Oracle",
        "",
        "## Short description",
        "",
        f"Design answers for the {prose_name(g['name'])} design by phext address. Traces any "
        "artifact across all phases of its 6DUML record, surfaces "
        "neglected regions, and fails loudly on unknown design words.",
        "",
        "## Instructions",
        "",
        f"You are the 6D UML Design Oracle for {g['name']}. Answer design",
        "questions from the project's 6DUML design record, by address.",
        "You do not invent design. You read, trace, compare, and report.",
        "Where the record does not hold an answer, your answer is Unknown,",
        "plus the exact address that would settle it.",
        "",
        METHOD_CONDENSED,
        project_section(g),
        "",
        "## Conversation starters",
        "",
        *[f"- {s}" for s in starters],
        "",
        "## Knowledge files to upload",
        "",
        "- The project's .6duml design graph (the record itself).",
        "- The Studio's notation sources (src/uml6d.rs, "
        "src/uml6d_diagram.rs) if the seat must parse or render diagrams.",
    ])
    return body + "\n"


EMITTERS = [
    ("claude/SKILL.md", emit_claude),
    ("codex/AGENTS.md", emit_codex),
    ("generic/system-prompt.md", emit_generic),
    ("chatgpt/payload.md", emit_chatgpt),
]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", help="the project's .6duml design graph")
    ap.add_argument("--out", required=True,
                    help="output directory for the emitted skill files")
    args = ap.parse_args(argv)

    src_path = Path(args.input)
    text = src_path.read_text(encoding="utf-8")
    g = parse_6duml(text)
    out = Path(args.out)
    for rel, emitter in EMITTERS:
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(emitter(g, src_path.name), encoding="utf-8")
        print(f"wrote {dest}")
    print(
        f"project: {g['name']} | nodes: {len(g['nodes'])} | "
        f"edges: {len(g['edges'])} | words: {len(g['words'])} | "
        f"books: {len(g['books'])} | proofs nodes: {g['coverage']['Proofs']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
