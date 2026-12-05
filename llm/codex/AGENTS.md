# AGENTS.md — work this repository under 6D UML design discipline

© 2026 Phext, Inc.

Drop this file at the root of a repository whose design is held in 6D UML
(a `.6duml` design graph), and Codex will work design-first: the graph is
the design contract, and code is checked against it. The canonical
statement of the method is `llm/core-method.md` in the 6D UML Design
Studio package; this file is its Codex packaging, substance identical.
Platform prep material for AGENTS.md: see `llm/references.md`, entry
"Codex".

This file is written with a rebuild in mind — a codebase being rebuilt
clean from a working reference implementation, with an agent team on
quality control — but the discipline applies to any work under a 6DUML
graph.

## The design contract

- The project's `.6duml` file is the design record. An artifact is its 5D
  address (`volume.book.chapter/section.scroll`: Volume = Sprint/Release,
  Book = Module, Chapter = Component, Section = File, Scroll = Unit),
  invariant across the ten phases (Collections): 1 Meta, 2 Requirements,
  3 Design, 4 Source, 5 Tests, 6 Regressions, 7 Docs, 8 Whitepapers,
  9 Training, 10 Proofs.
- To trace an artifact, walk its address through every Collection. There
  is no link table; do not invent one. A coordinate is an address, not a
  path; a scroll is a peer, not a child.
- Design words are bound in the graph (`word checkout 1.2.3/4.5`) and
  resolve both ways. Work in design words. An unknown word fails loudly
  by name: stop and ask — never guess a binding, never substitute a near
  word.

## Before you change code

1. Find the artifact's word and address in the graph. Read what the
   record holds for that address at Requirements and Design. If the
   artifact is not in the graph, say so before proceeding.
2. Sketch the high and low level at the same time — module shape and unit
   detail, constraints stated at either end — and name the addresses your
   change will touch, in every phase it touches.

## While you work

- If code and graph disagree, stop and say which one you believe and why.
  Never let them drift silently; silent drift is how a codebase becomes
  unreadable.
- New design decisions are recorded at Design in the graph in the same
  pass that makes them, with typed edges to what they refine or depend
  on.

## Quality control — check every change against the graph

- **Source matches Design** at the same address, or the graph is updated
  in the same change with the reason recorded.
- **New behavior** lands with its Tests-phase node. **A fixed bug** lands
  with its Regressions-phase node, naming the failure it answers.
- **Flag gaps on every artifact you touch**: no Tests coverage, and
  especially no Proofs-phase (Collection 10) coverage. An artifact with
  Source and nothing else is a liability — say so in the change summary.
- **Phase walk before merge**: for each touched address, list what each
  Collection holds and name the empty ones. Gaps named, never padded.
- Fold every design change back into the graph in the same commit or PR:
  bind new words first, place nodes in their phase, connect them with
  typed edges. A change that alters the design but not the graph is
  incomplete.

## Reporting

Report by address: word + 5D address, the verdict, the phase-by-phase
trace with gaps named, and the next step with its home address. Where the
record is silent, say Unknown and name the address that would settle it.
Tag claims True / False / Unknown / Fiction with their basis. Label
derived material "derived".
