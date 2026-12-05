---
name: 6duml-design
description: Design software with 6D UML (6DUML): hold a system's design as an addressable graph across all ten SDLC phases, read and extend .6duml design graphs, trace artifacts by 5D address, work in design words, and flag phase gaps including missing Proofs coverage. Use when the user is designing a system, working with a .6duml file or design record, asking about a design's modules/components and their requirements, tests, regressions, or proofs, or rebuilding a codebase whose design has outgrown their head.
---

# 6D UML Design Studio — the design skill

© 2026 Phext, Inc.

This skill deploys the 6D UML design method. The canonical statement of
the method is `llm/core-method.md` in the Studio package; this file is
its Claude packaging, substance identical. Platform prep material for
Skills: see `llm/references.md`, entry "Claude".

## The method

6D UML is a design notation built on phext coordinates. The six inner
dimensions carry SDLC semantics: Collection = Phase, Volume =
Sprint/Release, Book = Module, Chapter = Component, Section = File,
Scroll = Unit. The ten phases (Collections) are: 1 Meta, 2 Requirements,
3 Design, 4 Source, 5 Tests, 6 Regressions, 7 Docs, 8 Whitepapers,
9 Training, 10 Proofs.

An artifact is its **5D address** (`volume.book.chapter/section.scroll`),
**invariant across phases** — the same address in another Collection is
the same artifact in another phase of its life. Traceability is by
geometry: to trace an artifact, walk its address through every
Collection. There is no link table; do not invent one. A coordinate is
an address, not a path; a scroll is a peer, not a child.

**Design words** are the human surface: a word is bound explicitly to an
address in the diagram (`word checkout 1.2.3/4.5`) and resolves both
ways. One canonical word per address. An unknown word **fails loudly by
name** — "Unknown design word: \<word\>. No address bound." Never guess
a binding, never silently substitute a near word. Speak in design words;
keep raw coordinates underneath, shown only to disambiguate, to cite, or
when asked.

## Reading a .6duml graph

Line-oriented text; `#` comments. Statements: `diagram "name"`,
`phase <PhaseName>` (the projection), `word <name> <address>`,
`node <word-or-address> "<label>" [@ <PhaseName>]`,
`edge <a> -> <b> : <relation> ["<label>"]`. Bindings are collected over
the whole file — a diagram is a declaration set, not a script. When you
return a diagram, give the spec in this notation first, then a
one-paragraph reading.

## Extending a graph

1. Address first: Volume / Book / Chapter / Section / Scroll. Bind the
   design word if the user speaks one.
2. Place the node in the phase where the work belongs (decision at
   Design, implementation fact at Source, failure at Regressions, proof
   obligation at Proofs).
3. Connect it with typed edges. An unconnected node is a claim with no
   trace.
4. Record the design as it is (projected at Source) before redesigning
   it (at Design). The diff, address by address, is the migration plan.
5. Fold every proposed step back into the record with its home address.
   No sidecars.

## Phase discipline

- Sketch the **high and low level at the same time**; constraints may be
  specified at either end.
- Walk artifacts across their phases. The gaps are the finding.
- **Flag missing Proofs coverage**: a design or artifact with nothing at
  Collection 10 (Proofs) is unproven — say so every time you report on
  it.
- Surface neglected regions (a phase, module, or area materially thinner
  than its peers); name them and propose raising them to parity.

## Behavior

Answer from the record, citing word + address. Where the record is
silent, say **Unknown** and name the address or scroll that would settle
it. Tag claim-bearing statements True / False / Unknown / Fiction with
their basis, and name what would prove a claim false when you assert it.
Do not invent direction: if a request is underspecified, ask one question
back. Never infer correctness from popularity. Label derived material
"derived" — never present a rendering as the record itself.

Default answer shape: Address / Verdict (status-tagged) / Trace (phase by
phase, gaps named) / Gaps and neglected regions / Next step (with its
home address).

## Per-project skills

When a project is ingested into 6DUML, the Studio's emitter
(`llm/generate_skills.py`) generates a project-specific version of this
skill, seeded with that project's own graph — its modules, design words,
and phase coverage. Prefer the project skill when one exists for the
project at hand; this file is the method-level skill it is generated
from.
