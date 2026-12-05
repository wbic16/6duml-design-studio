# 6D UML Design Studio of 2045

© 2026 Phext, Inc.

**$14.99, one time.** No subscription. Buy it on Gumroad, or get it here on GitHub.

## Who this is for

You wrote the codebase. It grew. It is now past the point where one mind —
yours — can hold the whole design at once, and the tools you have all
describe the code *as text*: files, folders, diffs. None of them hold the
*design* as a thing you can point at, trace, and argue with.

The Studio is for the moment a system crosses that line. Its first user is a
working engineer in exactly that position. It was not designed for a
classroom.

## What 6D UML is

6D UML is a design notation built on phext coordinates. The six inner phext
dimensions carry software-engineering semantics:

| Dimension  | Means          |
|------------|----------------|
| Collection | SDLC Phase     |
| Volume     | Sprint/Release |
| Book       | Module         |
| Chapter    | Component      |
| Section    | File           |
| Scroll     | Unit           |

The ten phases (Collections) are:

1. Meta · 2. Requirements · 3. Design · 4. Source · 5. Tests ·
6. Regressions · 7. Docs · 8. Whitepapers · 9. Training · 10. Proofs

An artifact's identity is its **5D address** — `volume.book.chapter /
section.scroll` — and that address is **invariant across phases**. The same
address in a different Collection is the same artifact in a different phase
of its life. Traceability is by geometry: to trace an artifact, walk its
address through every Collection. There is no link table to maintain,
because the address *is* the trace.

A coordinate is an address, not a path. A scroll is a peer, not a child.
Nothing is "inside" anything else; things are *at* addresses, and addresses
are exact.

## What the Studio gives you

- **The notation** (`src/uml6d.rs`) — the SDLC semantic layer over phext
  coordinates: phases, addresses, and the trace walk.
- **The diagram notation and renderer** (`src/uml6d_diagram.rs`) — a design
  as a graph, not prose: `diagram` / `phase` / `word` / `node` / `edge`
  statements in plain line-oriented text, projected into one phase and
  rendered as **SVG swimlanes** (or text). Typed edges carry the relations
  between artifacts.
- **The diagram editor** (`src/bin/uml6d_edit.rs`) — the working tool the
  notation ships with in phext-lattice.
- **Design words** (`docs/design-words.md`) — the human surface of the
  notation. You bind plain words to addresses once, then work in words:
  `node checkout "Checkout component"`. Addresses stay underneath, where
  machines can use them. An unknown word fails loudly by name — the Studio
  never guesses a binding. Difficulty belongs in the substrate, never in
  your experience of it.
- **A worked example** (`examples/nova-fox/design.6duml`) — a complete,
  real design held as a 6DUML graph: the Nova Fox design record, 161 nodes
  and 104 typed edges, with its design words bound at the top of the file.
  Read it before you write your own.
- **The Design Oracle kit** (`oracle/6duml-design-oracle-chatgpt-kit.md`) —
  a customization kit that turns a ChatGPT seat into a single-role oracle
  of your design record: it answers by address, traces artifacts across
  phases, names what the record does not hold, and surfaces neglected
  regions. An oracle of the record, not an inventor of design.
- **LLM skill packs** (`llm/`) — the Studio's method as loadable skills
  for whatever model you run. See the next section.

## The Studio teaches your model

The Studio does not just ship a notation for humans — it deploys the
software-development method itself as **skill packs any LLM host can
ingest**, so the model you already use gains the 6DUML design
discipline. One host-agnostic core method (`llm/core-method.md`) is
repackaged per host: a Claude skill (`llm/claude/SKILL.md`), a drop-in
`AGENTS.md` for a Codex agent team (`llm/codex/AGENTS.md`), the ChatGPT
Design Oracle kit, and a plain system prompt for any other host or a
local model (`llm/generic/system-prompt.md`). Each platform's own
skill-prep material is referenced in `llm/references.md`.

Ingestion is automatic about skills: trace your existing code with
`scripts/trace_design.py` and it generates the design layer you are
missing (per-module design documents and call-flow sequence diagrams —
skipping, never overwriting, design material you already have); then
`llm/generate_skills.py` emits the per-host skill files **seeded with
your project's own design graph**, so your model wakes up already
knowing the design. The full pipeline, with committed proof runs on a
real codebase, is in [`llm/README.md`](llm/README.md).

## Getting started

Start from the codebase you already have — its modules, not a blank page.
See [GETTING-STARTED.md](GETTING-STARTED.md).

## Provenance and terms

The three Rust sources are carried verbatim from
[wbic16/phext-lattice](https://github.com/wbic16/phext-lattice) (branch
`exo`), where 6D UML was built and merged (PRs #97 and #98, 2026-11-22);
they are modules of that crate and build and run there. Blob hashes and
attribution are recorded in [src/PROVENANCE.md](src/PROVENANCE.md). This
package is the Studio around them: notation, renderer, lexicon, worked
example, and oracle kit, assembled for a designer to pick up and use.

The offer terms are in [COMMERCIAL.md](COMMERCIAL.md): © Phext, Inc.,
$14.99 one-time.
