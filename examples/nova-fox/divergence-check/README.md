# check-divergence proof — Nova Fox design vs demo3 code (2026-12-05)

These reports were produced by actually running the Studio's
divergence checker, `scripts/check_divergence.py`, against the worked
example — the Nova Fox design graph (`examples/nova-fox/design.6duml`)
and the Nova Fox demo3 code tree (`~/workspace/nova-fox/demo3`) — not
written by hand.

## The mapping rule (the honesty of the check is the rule's honesty)

The design graph is a *game design* graph and demo3 is one demo slice
of that game; they do not align 1:1, and the checker does not pretend
otherwise. Correspondence is by name, under the rule stated in full in
the tool and in every report:

- Design elements are the graph's **bound design words** (42 in the
  current graph), grouped by Book. Raw-address nodes are design-record
  entries (feedback batches, rulings) — counted, not name-checked.
- Code units are the traced tree's files and top-level definitions,
  extracted by trace-design's static model, with the same excludes the
  tracer proof used (`_built_module*`, `*_b64.js`, `assets/*` — the
  built bundle, the wasm data file, and vendored three.js).
- A word corresponds to code when, normalized (lowercase, punctuation
  stripped, definition names split into camelCase/snake subtokens,
  plural 's' dropped), it equals a file stem, a definition name, or a
  subtoken — or is prefix-related with the shorter side ≥ 4 characters
  (`worldgeo` ~ `world.js`). Many-to-many: `game3.js` alone hosts the
  code for portals, monsters, audiofeedback, atlas, and sky.
- Only `depends` edges make a code-flow claim and are flow-checked;
  `traces`/`documents`/`refines` are design-record relations.

Under that rule, the expected shape of the result is exactly what the
main report shows: the design describes a whole game, demo3 implements
a slice of it, so design-without-code warnings dominate. That volume
*is* the divergence, measured — not a defect of the check.

## The reports

### `divergence-report.md` — the main run

```
python3 scripts/check_divergence.py \
    --design examples/nova-fox/design.6duml \
    --code ~/workspace/nova-fox/demo3 \
    --exclude '_built_module*' --exclude '*_b64.js' --exclude 'assets/*' \
    --generated examples/nova-fox/trace-generated \
    --out examples/nova-fox/divergence-check
```

**DIVERGENCES: 39** (exit 0 — warnings are warnings; `--strict` would
exit 1).

- Class 0 (unbound words): 0 — the current graph binds all its words
  (see the third report for this class firing on the graph as
  originally carried).
- Class 1 (design without code): 35 of 42 words. Only 7 words have
  code in demo3, all in Book 2: worldgeo, worldgen, portals, monsters,
  audiofeedback, atlas, sky. Books 1, 3, and 7 have none — they are
  the feedback corpus, the registers, and the record's own meta-words,
  which no game code would implement.
- Class 2 (code without design): 4 files — `build3.py`,
  `cdp_test3.mjs`, `core.rs`, `test3.mjs` (build tooling, the CDP
  harness, the Rust core, and the test file correspond to no design
  word). `game3.js` and `world.js` are designed.
- Class 3 (flow): 0 warnings, with the coverage stated in the report:
  of 29 `depends` edges, 2 were checkable against code and both are
  co-located in one file (`worldgeo -> portals` and
  `worldgen -> sky` both live inside `game3.js`/`world.js`, so no
  cross-file path can refute them); 19 involve a word with no code,
  8 an addressed (unnamed) endpoint. Reverse: 4 traced file
  dependencies, 1 designed (`game3.js -> world.js`, via the
  worldgeo/worldgen design edges), 3 not checkable.
- Class 4 (staleness): 0 — the three committed trace-generated
  diagrams were re-derived from the current demo3 code and match
  modulo the generation date.

### `stale-demo-report.md` — class 4 firing (synthetic copy)

A copy of demo3 at `/tmp/stale/demo3` with one change — `heightAt`
renamed to `heightAtRemoved` in `world.js` — checked against the same
design and the committed trace-generated artifacts:

```
python3 scripts/check_divergence.py \
    --design examples/nova-fox/design.6duml \
    --code /tmp/stale/demo3 \
    --exclude '_built_module*' --exclude '*_b64.js' --exclude 'assets/*' \
    --generated examples/nova-fox/trace-generated \
    --out <dir>
```

**DIVERGENCES: 41** — the main run's 39 plus 2 STALE-GENERATED
warnings: both diagrams whose flows pass through `heightAt` no longer
match a fresh trace, each warning quoting the first differing line.

### `unbound-words-report.md` — class 0 firing (the graph as originally carried)

The design graph as committed in the Studio's initial package
(`git show 26d0945:examples/nova-fox/design.6duml`) — before the three
word bindings were added — against the same demo3 tree. **Class 0
fires 3 times**: `historicvariants` (used at line 192), `snapshots`
(257, 372–374), and `fullsnapshots` (263, 374–375) are used but never
bound; the strict grammar rejects that file outright, and the checker
names each word instead. The current graph (95759e3) binds all three,
so the main run's class 0 is clean.

### `fixture-report.md` — classes 0 and 3 firing (minimal fixture)

A three-file fixture built for this proof (`/tmp/fixture`: a design
with an unbound word `delta`, a `depends` edge `alpha -> beta` the
code does not implement, and a code dependency `gamma.js -> alpha.js`
the design does not hold), run with `--strict`:

- DESIGN-INCONSISTENT for `delta`;
- FLOW-DIVERGENCE: `alpha -> beta : depends` claimed, no traced path;
- FLOW-DIVERGENCE: `gamma.js -> alpha.js` traced, no design edge;
- exit code 1 under `--strict`.

A matching clean fixture (one word, one file, nothing dangling) was
also run: it prints `DIVERGENCES: 0` and the explicit line
`CLEAN: design and code agree under the mapping rule stated above.`,
exit 0. Zero warnings is a stated result, never silence.

© 2026 Phext, Inc.
