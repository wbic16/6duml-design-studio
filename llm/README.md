# LLM skill deployment — the Studio teaches your model

The 6D UML Design Studio of 2045 does not just ship a notation for
humans. It ships the software-development method itself as **loadable
skill packs**, so whichever LLM you run — ChatGPT, Claude, Codex,
Gemini, Grok, or a local model — gains the 6DUML design discipline:
reading a design graph, extending it at the right phase address, in
design words, with the phase discipline intact.

There is **one core method** and several thin host adapters. The method
lives in [`core-method.md`](core-method.md); each host folder repackages
it in that host's native loading format. If the packagings ever seem to
disagree, `core-method.md` wins.

## Pick your host

| Host | File | What you do with it |
| --- | --- | --- |
| Claude | [`claude/SKILL.md`](claude/SKILL.md) | Install it as a skill (or paste it into a project's knowledge). |
| Codex | [`codex/AGENTS.md`](codex/AGENTS.md) | Drop it at your repo root; your agent team works the design from it. |
| ChatGPT | [`chatgpt/`](chatgpt/README.md) | Follow the short README — it deploys the Design Oracle kit in `../oracle/`. |
| Anything else / local models | [`generic/system-prompt.md`](generic/system-prompt.md) | Use it as the system prompt, verbatim. |

Each platform's own skill-prep material — what mechanism it loads,
what artifact it ingests, and where the platform documents it — is in
[`references.md`](references.md). Every adapter points at its entry
there.

## The ingestion contract: skills are set up automatically

Ingesting a project into 6DUML is a pipeline, and skill setup is its
last step — not a separate chore:

1. **Ingest.** The project gets a design graph: its design in `.6duml`
   (start from the worked example in `../examples/`).
2. **Trace.** `../scripts/trace_design.py` statically walks the
   existing code and generates the design layer that is missing —
   per-module design documents and call-flow sequence diagrams in
   `.6duml` notation. Where a human design document or diagram already
   exists, it reports `SKIPPED-EXISTS` and touches nothing.
3. **Skills emitted automatically.** Run
   `python3 llm/generate_skills.py <project>.6duml --out <dir>` and the
   per-host skill files are generated **seeded with the project's own
   graph** — its words, modules, node and edge counts, and phase
   coverage — so your model wakes up already knowing the design,
   including a flag where the design has no Proofs-phase coverage. The
   generated skills also point the model at the design documents the
   tracer produced in step 2, so the design layer and the skill pack
   stay one connected whole.
4. **Load the file for your host** (one line each; details in
   [`references.md`](references.md)):
   - Claude: put the generated `claude/SKILL.md` in your skills folder.
   - Codex: copy the generated `codex/AGENTS.md` to your repo root.
   - ChatGPT: paste the generated `chatgpt/payload.md` per the Oracle
     kit's setup, alongside the kit itself.
   - Any other host or a local model: use the generated
     `generic/system-prompt.md` as the system prompt.
5. **Guard against divergence.** Ingestion is not the end of the
   contract — design and code keep moving, and the standing guard is
   `../scripts/check_divergence.py`: run it with `--design` and
   `--code` (and `--generated` pointing at the tracer's output) and it
   warns, by name, where the two have diverged — design words with no
   code, code files with no design word, `depends` edges the code
   shows no path for (and traced dependencies the design does not
   hold), unbound design words, and generated artifacts a fresh trace
   no longer reproduces. It ends with a `DIVERGENCES: n` line — or an
   explicit `CLEAN` when there are none — and `--strict` makes a
   nonzero count fail, so a CI job or an agent can gate on it.
   Warnings never modify anything; they name the place to look.

Proof that step 3 is real, not a mock-up: the generated pack for the
Studio's worked example is committed at
`../examples/nova-fox/llm-generated/`, with the exact command that
produced it recorded in its README. Proof for step 2 is at
`../examples/nova-fox/trace-generated/` (a real tree traced, one
human document correctly skipped) and `../examples/self-trace/`.
Proof for step 5 is at `../examples/nova-fox/divergence-check/` —
the worked example's design checked against its demo code: 39
divergences, each one named, with the mapping rule stated and the
coverage of every warning class shown.

## What is built, and what is only specified

- **Built:** the core method; the four host adapters above; the
  per-project generator (`generate_skills.py`) — run it and the files
  above appear, seeded with your graph; the code tracer
  (`../scripts/trace_design.py`) for Rust, JavaScript, and Python
  trees; a grammar validator for `.6duml` diagrams
  (`../scripts/validate_6duml.py`); and the divergence checker
  (`../scripts/check_divergence.py`) — design-vs-code warnings with a
  gateable `DIVERGENCES: n` summary, including staleness of generated
  artifacts by re-derivation.
- **Specified, not yet built:** automatic installation of the generated
  files into each host (today you copy one file — step 4 above);
  tracing for languages beyond Rust, JavaScript, and Python;
  incremental re-tracing that diffs against a previous run instead of
  regenerating; and body-level staleness detection inside a function
  whose name and call structure survive (that needs a source hash
  stamped at generation time, which trace-design does not yet stamp).
  None of these are required for the pipeline above to work end to
  end.
- **Verification honesty:** the packs in this folder are verified by
  construction and read-back against the Studio's own sources. They
  have not been loaded into each host product to test them; the
  generated example pack is real output of the shipped generator on the
  real worked example, and the traced examples are real output of the
  shipped tracer on real trees.

© 2026 Phext, Inc.
