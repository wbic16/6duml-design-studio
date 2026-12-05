# trace-design proof — the Studio traces its own sources (2026-12-05)

Produced by actually running the Studio's tracer,
`scripts/trace_design.py`, on the Studio's own carried lattice sources.
Regenerate from the repository root with:

```
python3 scripts/trace_design.py src --out examples/self-trace/trace-generated
```

- Target: the Studio's `src/` tree — 3 Rust source files
  (`uml6d.rs`, `uml6d_diagram.rs`, `bin/uml6d_edit.rs`), two modules
  (`src`, `bin`).
- Result: **3 generated, 0 skipped.**
  - `src.design.md` and `bin.design.md` — design documents generated
    because none existed; every statement is labelled EXTRACTED
    (names/imports/calls from the code) or INFERRED (prose).
  - `bin.flow-1-main.6duml` — the call-flow sequence from
    `uml6d_edit.rs`'s `main`, in 6DUML diagram notation.
  - The `src` library module produced no diagram: it has no entry
    point, and the report says so rather than inventing a flow.
- Validation: the generated diagram passes
  `python3 scripts/validate_6duml.py` (the shipped renderer's parsing
  rules; the Rust renderer is not built in this environment).

For a proof where the missing rule *skips* — a module whose human
design document already exists — see `examples/nova-fox/trace-generated/`.
