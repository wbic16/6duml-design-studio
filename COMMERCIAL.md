# Commercial Terms — the offer

© 2026 Phext, Inc.

## The offer

The **6D UML Design Studio of 2045** is sold by Phext, Inc. for a
**one-time fee of $14.99 USD**. There is no subscription, no renewal, and
no per-seat metering: one purchase, one designer, the Studio is yours to
use in your work — including commercial work — for as long as you keep it.

Sales run through two channels:

- **Gumroad** — the product page is the receipt of purchase.
- **GitHub** — this repository, `wbic16/6duml-design-studio`.

## What the purchase covers

- The 6D UML notation and SDLC semantic layer (`src/uml6d.rs`).
- The diagram notation, parser, and SVG/text renderer
  (`src/uml6d_diagram.rs`) and the diagram editor (`src/bin/uml6d_edit.rs`).
- The design-words lexicon documentation (`docs/design-words.md`).
- The worked example (`examples/nova-fox/`) and the Design Oracle kit
  (`oracle/`).
- The LLM skill packs (`llm/`): the core method, the per-host adapters
  (Claude skill, Codex `AGENTS.md`, ChatGPT via the Oracle kit, generic
  system prompt), the platform references, and the per-project skill
  generator (`llm/generate_skills.py`) that emits host skill files
  seeded with your design graph.
- The ingestion tools (`scripts/`): the code tracer
  (`trace_design.py`) that generates missing design documents and
  sequence diagrams from an existing codebase, the `.6duml`
  grammar validator (`validate_6duml.py`), and the divergence
  checker (`check_divergence.py`) that warns when a project's
  design graph and its code have diverged.
- The guides in this repository (README, GETTING-STARTED).

The Rust sources are carried verbatim from wbic16/phext-lattice, where
they also live and build; provenance and hashes are recorded in
`src/PROVENANCE.md`. Copyright in the Studio package and its contents is
held by **Phext, Inc.** (The repository's `LICENSE` file stands exactly as
seeded; these commercial terms describe the offer, and do not amend it.)

## Scope of the offer

- Designs you *make with* the Studio are entirely yours; the Studio
  claims nothing over your design record.
- Redistribution of the Studio package itself — reposting the kit for
  others to take without purchasing — is not part of the offer.
- No warranty is expressed or implied beyond what the law requires of a
  one-time digital sale. The notation is a tool for holding a design; what
  you build with it is your engineering.

Questions about terms: Phext, Inc., via the GitHub repository.
