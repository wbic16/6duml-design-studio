# Skill-prep references — every major LLM host

© 2026 Phext, Inc.

Each entry names the platform's own skill/instruction mechanism, what
artifact it ingests, which Studio payload feeds it, and the platform's
own prep material. Links were checked on 2026-12-05; a link that could
not be verified against the platform's own pages is marked
**[unverified]** rather than dressed up.

## ChatGPT — Custom Instructions & the GPT builder

- **Mechanism:** Custom Instructions (account-wide) and custom GPTs built
  in the GPT builder: an Instructions field plus uploaded Knowledge
  files, per seat.
- **Ingests:** instruction text (pasted) + knowledge files (uploaded).
- **Studio payload:** `oracle/6duml-design-oracle-chatgpt-kit.md` (see
  `llm/chatgpt/README.md`); per project, the generated
  `<out>/chatgpt/payload.md`.
- **Prep material (OpenAI Help Center):**
  https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions
  — verified 2026-12-05.

## Claude — Agent Skills (SKILL.md) & project knowledge

- **Mechanism:** Agent Skills: a directory holding a `SKILL.md` with YAML
  frontmatter (`name`, `description`); Claude loads metadata at startup
  and the instructions when a request matches. Projects additionally
  take uploaded project knowledge.
- **Ingests:** a `SKILL.md` file (plus any bundled resources), placed in
  the skills directory or uploaded; project files as knowledge.
- **Studio payload:** `llm/claude/SKILL.md`; per project, the generated
  `<out>/claude/SKILL.md`.
- **Prep material (Anthropic, Claude Platform Docs):**
  https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
  — verified 2026-12-05.

## Codex — AGENTS.md

- **Mechanism:** Codex reads `AGENTS.md` files before doing any work: a
  global file in the Codex home (`~/.codex/AGENTS.md`), then project
  files from the repository root down to the working directory, nearer
  files taking precedence.
- **Ingests:** an `AGENTS.md` dropped at the repository root (nested
  overrides allowed per directory).
- **Studio payload:** `llm/codex/AGENTS.md`; per project, the generated
  `<out>/codex/AGENTS.md`.
- **Prep material (OpenAI Developers):**
  https://developers.openai.com/codex/guides/agents-md
  — verified 2026-12-05.

## Gemini — Gems (instructions + Knowledge)

- **Mechanism:** Gems: a named custom version of Gemini with its own
  instructions (persona / task / context / format) and optional uploaded
  Knowledge files.
- **Ingests:** instruction text in the Gem editor + files under
  Knowledge.
- **Studio payload:** no Gemini-specific adapter ships; paste
  `llm/generic/system-prompt.md` as the Gem's instructions and upload
  the project's `.6duml` graph under Knowledge. Per project, the
  generated `<out>/generic/system-prompt.md` is the seeded version.
- **Prep material (Google, Gemini Apps Help — "Tips for creating
  custom Gems"):**
  https://support.google.com/gemini/answer/15235603?hl=en
  — verified 2026-12-05.

## Grok — Custom Instructions & Projects

- **Mechanism:** Custom Instructions under Settings → Customize Grok
  (account-wide), and Projects with their own instructions and files.
- **Ingests:** instruction text in the settings surface; project files
  inside a Project.
- **Studio payload:** no Grok-specific adapter ships; use
  `llm/generic/system-prompt.md` as the instruction text (mind the
  surface's length limit, shown in the settings UI). Per project, the
  generated `<out>/generic/system-prompt.md` is the seeded version.
- **Prep material:** **[unverified]** — as of 2026-12-05, no official
  xAI prep page for the Customize surface could be located and checked;
  the mechanism above is as the product's own settings UI presents it.
  This entry will take the official link when one is published and
  verified.

## Local models — the system prompt itself

- **Mechanism:** whatever the runner exposes as the system prompt:
  llama.cpp's `llama-cli` takes `-sys "<prompt>"` (or `--system-prompt`)
  and `-f <file>` for a prompt file; OpenAI-compatible servers take a
  `system` message per request. There is no registry — the prompt file
  *is* the skill.
- **Ingests:** a plain-text system prompt, plus the design graph pasted
  or retrieved into context.
- **Studio payload:** `llm/generic/system-prompt.md`; per project, the
  generated `<out>/generic/system-prompt.md`. Example:
  `llama-cli -m <model.gguf> -sys "$(cat llm/generic/system-prompt.md)"`.
- **Prep material (ggml-org, llama.cpp — the project's own CLI docs,
  which specify `-sys` / `--system-prompt` and `-f`):**
  https://github.com/ggml-org/llama.cpp/tree/master/tools/cli
  — verified 2026-12-05.
