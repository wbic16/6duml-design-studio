# trace-design proof — Nova Fox demo3 (traced 2026-12-05)

These files were produced by actually running the Studio's tracer,
`scripts/trace_design.py`, on a real codebase — the Nova Fox demo3 game
tree — not written by hand. Regenerate them with:

```
python3 scripts/trace_design.py ~/workspace/nova-fox/demo3 \
    --out examples/nova-fox/trace-generated \
    --exclude '_built_module*' --exclude '*_b64.js' --exclude 'assets/*'
```

- Target: `~/workspace/nova-fox/demo3` — 6 source files traced
  (game3.js, world.js, test3.mjs, cdp_test3.mjs, core.rs, build3.py —
  JavaScript, Rust, and Python). Excluded by the globs above: the
  generated `_built_module3.mjs` bundle, the embedded-wasm data file
  `nova_core_b64.js`, and the vendored `assets/` tree (three.js).
- Result: **3 generated, 1 skipped.**
  - Design document: `SKIPPED-EXISTS` — the module already has a
    human-authored plan at `demo3/PLAN.md`, so trace-design generated
    nothing and overwrote nothing. That skip is the missing rule
    working as specified.
  - Three call-flow sequence diagrams (game3.js, world.js, and
    cdp_test3.mjs top-level flows), each statically derived and
    header-labelled as such.
- Validation: every generated `.6duml` passes
  `python3 scripts/validate_6duml.py` — a checker implementing the
  parsing rules of the shipped renderer (`src/uml6d_diagram.rs`). The
  Rust renderer itself is not built in this environment (the lattice
  sources compile only inside the phext-lattice crate); validation is
  by the shipped grammar, not by rendering.

A second proof — the Studio tracing its own carried lattice sources,
where design documents *were* missing and so were generated — is in
`examples/self-trace/`.
