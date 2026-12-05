# check-divergence run report

- Design: /tmp/fixture/design.6duml ("Fixture design": 3 bound words, 4 nodes, 2 edges)
- Code: /tmp/fixture (3 source file(s) traced by trace-design's static model)
- Date: 2026-12-05
- Excludes: (none)
- Tool: check-divergence (scripts/check_divergence.py)

## The mapping rule

Design elements are the graph's bound design words, grouped by
Book. A word corresponds to code when, under normalization
(lowercase, punctuation stripped, definition names split into
camelCase/snake subtokens, plural 's' dropped), it equals a
file stem, a definition name, or one of its subtokens — or is
prefix-related to one with the shorter side at least 4
characters. Only `depends` design edges are flow-checked.
Raw-address design nodes are record entries, counted but not
name-checked. Correspondence is a name heuristic over a static
model: a warning is a place to look, not a verdict.

## Summary

- Class 0 — Design-internal inconsistency (unbound words): 1 warning(s)
- Class 1 — Design without code: 0 warning(s)
- Class 2 — Code without design: 0 warning(s)
- Class 3 — Flow divergence: 2 warning(s)
- Class 4 — Stale generated artifacts: 0 warning(s)
- Design words with code, by Book: Book 1: 3/3
- Flow coverage: 1 `depends` edge(s): 1 checkable (0 co-located in one file, 0 with a traced path), 0 with a word that has no code, 0 with an addressed (unnamed) endpoint, 0 with an unbound endpoint. Reverse: 1 traced file dependenc(ies), 0 designed, 0 not checkable (a file with no design words).
- Note: Staleness (class 4) not checked: no --generated directory given.

## Class 0 — Design-internal inconsistency (unbound words)

- WARNING: DESIGN-INCONSISTENT: word 'delta' is used (design.6duml:9, design.6duml:11) but never bound — no `word delta <address>` statement exists in design.6duml. The strict grammar (scripts/validate_6duml.py) rejects this file; bind the word or remove its uses.

## Class 1 — Design without code

- none

## Class 2 — Code without design

- none

## Class 3 — Flow divergence

- WARNING: FLOW-DIVERGENCE: design edge 'alpha -> beta : depends' (design.6duml) claims alpha depends on beta, but the traced code shows no import/call path between their code (alpha.js -> beta.js) in /tmp/fixture.
- WARNING: FLOW-DIVERGENCE: traced code dependency 'gamma.js -> alpha.js' (/tmp/fixture) has no design edge between the words of gamma.js (gamma) and the words of alpha.js (alpha) in design.6duml.

## Class 4 — Stale generated artifacts

- none

DIVERGENCES: 3
