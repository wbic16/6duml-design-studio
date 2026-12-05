# Generated skill setup — Nova Fox (proof artifact)

© 2026 Phext, Inc.

The four files under this directory were **generated, not hand-written**,
by the Studio's ingestion skill emitter, run on the worked example's
design graph. They are the Addition-2 contract made concrete: ingest a
project into 6DUML, and the host skill setup for that project comes out
seeded with the project's own graph.

Exact command that produced them (run from the repository root):

```sh
python3 llm/generate_skills.py examples/nova-fox/design.6duml --out examples/nova-fox/llm-generated
```

What the emitter parsed from `examples/nova-fox/design.6duml`:

- Project: **Nova Fox design** — 161 nodes, 104 typed edges, 42 bound
  design words, 4 Books (modules).
- Phase coverage as parsed: Meta 3 · Requirements 23 · Design 135 ·
  Source 0 · Tests 0 · Regressions 0 · Docs 0 · Whitepapers 0 ·
  Training 0 · Proofs 0 — and the emitted files say so, including the
  standing flag: **this design has no Proofs-phase coverage**.

Outputs:

- `claude/SKILL.md` — a Claude Agent Skill for the Nova Fox design.
- `codex/AGENTS.md` — Codex project instructions for the design.
- `generic/system-prompt.md` — the system-prompt version for any other
  host or a local model.
- `chatgpt/payload.md` — name / description / instructions / starters
  for a ChatGPT seat, following the Design Oracle kit's shape.

Regenerate, don't edit: when the design graph changes, re-run the
command above. The generated files carry a stamp naming their source.
