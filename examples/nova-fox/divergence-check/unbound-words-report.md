# check-divergence run report

- Design: /tmp/orig-design.6duml ("Nova Fox design": 39 bound words, 161 nodes, 104 edges)
- Code: /home/hatch/workspace/nova-fox/demo3 (6 source file(s) traced by trace-design's static model)
- Date: 2026-12-05
- Excludes: _built_module*, *_b64.js, assets/*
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

- Class 0 — Design-internal inconsistency (unbound words): 3 warning(s)
- Class 1 — Design without code: 32 warning(s)
- Class 2 — Code without design: 4 warning(s)
- Class 3 — Flow divergence: 0 warning(s)
- Class 4 — Stale generated artifacts: 0 warning(s)
- Design words with code, by Book: Book 1: 0/2, Book 2: 7/32, Book 3: 0/3, Book 7: 0/2
- Flow coverage: 29 `depends` edge(s): 2 checkable (2 co-located in one file, 0 with a traced path), 18 with a word that has no code, 8 with an addressed (unnamed) endpoint, 1 with an unbound endpoint. Reverse: 4 traced file dependenc(ies), 1 designed, 3 not checkable (a file with no design words).
- Note: Staleness (class 4) not checked: no --generated directory given.

## Class 0 — Design-internal inconsistency (unbound words)

- WARNING: DESIGN-INCONSISTENT: word 'historicvariants' is used (orig-design.6duml:192) but never bound — no `word historicvariants <address>` statement exists in orig-design.6duml. The strict grammar (scripts/validate_6duml.py) rejects this file; bind the word or remove its uses.
- WARNING: DESIGN-INCONSISTENT: word 'snapshots' is used (orig-design.6duml:257, orig-design.6duml:372, orig-design.6duml:373, orig-design.6duml:374) but never bound — no `word snapshots <address>` statement exists in orig-design.6duml. The strict grammar (scripts/validate_6duml.py) rejects this file; bind the word or remove its uses.
- WARNING: DESIGN-INCONSISTENT: word 'fullsnapshots' is used (orig-design.6duml:263, orig-design.6duml:374, orig-design.6duml:375) but never bound — no `word fullsnapshots <address>` statement exists in orig-design.6duml. The strict grammar (scripts/validate_6duml.py) rejects this file; bind the word or remove its uses.

## Class 1 — Design without code

- WARNING: DESIGN-WITHOUT-CODE: design word 'design' (Book 7, address 1.7.1/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'launch' (Book 7, address 1.7.1/1.2 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'feedback' (Book 1, address 1.1.1/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'grok' (Book 1, address 1.1.6/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'workshop' (Book 2, address 1.2.1/3.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'hall' (Book 2, address 1.2.1/4.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'combat' (Book 2, address 1.2.2/2.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'story' (Book 2, address 1.2.3/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'quests' (Book 2, address 1.2.3/2.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'heart' (Book 2, address 1.2.3/3.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'economy' (Book 2, address 1.2.4/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'identity' (Book 2, address 1.2.4/2.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'collectibles' (Book 2, address 1.2.4/3.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'xfactor' (Book 2, address 1.2.4/4.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'giveaway' (Book 2, address 1.2.4/5.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'dopamine' (Book 2, address 1.2.5/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'exosand' (Book 2, address 1.2.5/2.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'music' (Book 2, address 1.2.6/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'aria' (Book 2, address 1.2.6/2.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'solver' (Book 2, address 1.2.4/1.2 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'scale' (Book 2, address 1.2.4/1.3 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'fixtures' (Book 3, address 1.3.1/1.2 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'claims' (Book 3, address 1.3.1/1.3 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'devloop' (Book 3, address 1.3.1/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'greeter' (Book 2, address 1.2.9/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'atmosphere' (Book 2, address 1.2.11/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'telemetry' (Book 2, address 1.2.12/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'sandgrains' (Book 2, address 1.2.13/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'chemistry' (Book 2, address 1.2.15/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'laboratory' (Book 2, address 1.2.17/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'five' (Book 2, address 1.2.18/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).
- WARNING: DESIGN-WITHOUT-CODE: design word 'bossgen' (Book 2, address 1.2.22/1.1 in orig-design.6duml) has no corresponding file or definition in the traced code (/home/hatch/workspace/nova-fox/demo3, 6 file(s) traced).

## Class 2 — Code without design

- WARNING: CODE-WITHOUT-DESIGN: code file 'build3.py' (/home/hatch/workspace/nova-fox/demo3/build3.py, 1 definition(s)) corresponds to no design word in orig-design.6duml.
- WARNING: CODE-WITHOUT-DESIGN: code file 'cdp_test3.mjs' (/home/hatch/workspace/nova-fox/demo3/cdp_test3.mjs, 17 definition(s)) corresponds to no design word in orig-design.6duml.
- WARNING: CODE-WITHOUT-DESIGN: code file 'core.rs' (/home/hatch/workspace/nova-fox/demo3/core.rs, 8 definition(s)) corresponds to no design word in orig-design.6duml.
- WARNING: CODE-WITHOUT-DESIGN: code file 'test3.mjs' (/home/hatch/workspace/nova-fox/demo3/test3.mjs, 6 definition(s)) corresponds to no design word in orig-design.6duml.

## Class 3 — Flow divergence

- none

## Class 4 — Stale generated artifacts

- none

DIVERGENCES: 39
