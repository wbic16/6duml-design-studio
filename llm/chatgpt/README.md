# ChatGPT adapter — the Design Oracle kit is the payload

© 2026 Phext, Inc.

For ChatGPT, the Studio's skill payload already exists and lives in
exactly one place:

**[`oracle/6duml-design-oracle-chatgpt-kit.md`](../../oracle/6duml-design-oracle-chatgpt-kit.md)**

That kit is the single source of truth for the ChatGPT seat. This folder
deliberately holds **no copy** of it: two copies of an instruction set
are two instruction sets waiting to diverge. The kit embodies the same
core method stated canonically in [`llm/core-method.md`](../core-method.md),
packaged for ChatGPT's customization surfaces — name, short description,
profile fields, the core instructions to paste verbatim, the knowledge
files to upload, conversation starters, and the acceptance tests to run
before calling the seat live.

## Deploying it

1. Open the kit and follow its §2: set the name and description, then
   paste its §3 core instructions **verbatim** into the seat's
   Instructions / System Prompt field.
2. Upload the knowledge files listed in its §4 — the design record itself
   first. When the record changes, replace the file; never leave two
   versions live for the seat to average.
3. Run the kit's §6 acceptance tests (trace test, unknown-word test,
   nesting trap, neglected-region test, popularity trap, silence test)
   before relying on the seat.

## Per-project payloads

When a project is ingested into 6DUML, the Studio's emitter
(`llm/generate_skills.py`) generates a project-seeded ChatGPT payload —
name, description, instructions, and starters built from that project's
own graph — at `<out>/chatgpt/payload.md`. Use it the same way: it is the
project-specific form of the kit's §2–§3 fields. (Proof artifact:
`examples/nova-fox/llm-generated/chatgpt/payload.md`.)

Platform prep material for ChatGPT's customization surfaces: see
[`llm/references.md`](../references.md), entry "ChatGPT".
