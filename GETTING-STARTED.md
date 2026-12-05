# Getting Started — from your codebase, not a blank page

© 2026 Phext, Inc.

You already have the design. It is just trapped inside the code, where only
running the code reveals it. This page walks it out, one sitting at a time.
Work through it with your repository open beside you.

> **Shortcut for existing code:** `scripts/trace_design.py` statically
> traces a codebase (Rust, JavaScript, Python) and generates the design
> layer that is missing — a design document and call-flow sequence
> diagrams per module — skipping anything you have already written.
> Steps 1–4 below are the same walk, done by hand; run the tracer first
> if you would rather correct a draft than start from a blank page.

## 1. Name your modules (Books)

List the top-level modules of your system — the units you would name if
someone asked "what are the big pieces?" Each one becomes a **Book**.
Give each a Volume for the release line you are on (start with Volume 1)
and write the list down. Ten to twenty Books is a healthy first pass; if
you have eighty, group them the way you already group them in conversation.

## 2. Give each module its components, files, and units

Inside each Book, the pieces you actually touch get addresses:

- **Chapter** — a component of the module
- **Section** — a file
- **Scroll** — a unit within the file (a function, a type, a protocol)

You do not need all of them. Address the artifacts you *talk about* — the
ones that come up in design arguments, bug hunts, and planning. An artifact
nobody discusses does not need an address yet.

## 3. Bind design words

For each artifact you named, bind the word you already call it:

```text
word checkout 1.2.3/4.5
word ledger 1.2.3/4.6
```

From here on you work in words. The address is underneath, exact and
stable, but your day-to-day surface is the vocabulary you already use.
If a word is not bound, the tooling says so, by name — bind it, or find
the word you meant. Nothing is silently substituted.

## 4. Draw the current design (phase: Source)

Write your first diagram as the system *is*, projected at Source:

```text
diagram "Where we are"
phase Source
node checkout "Checkout component"
node ledger "Ledger component"
edge checkout -> ledger : depends "posts entries"
```

One statement per line. Nodes are artifacts, edges are typed relations.
Resist fixing anything in this pass — a faithful picture of the current
design is the asset everything else builds on.

## 5. Walk one artifact across its phases

Pick the artifact that hurts the most. Look at its address in each phase:

- **Requirements** — what was asked of it
- **Design** — what was decided about it
- **Source** — what it is
- **Tests** — what is proven about it
- **Regressions** — where it has broken before
- **Docs** — what is written about it

The gaps are the finding. An artifact with Source and nothing else is a
liability you can now *see*. This walk — same address, every Collection —
is the trace. There is nothing else to learn; the geometry does it.

## 6. Project the design you want (phase: Design)

Write the second diagram at Design: the same words, the edges as they
should be. The diff between the two diagrams, address by address, is your
migration plan — stated in the design's own terms, not in tickets.

## 7. Render and interrogate

Render any diagram to SVG swimlanes to see it whole — one lane per phase,
the design laid out across its own lifecycle. Then, when the record is
large enough that *you* are no longer the fastest way to query it, stand up
the Design Oracle (`oracle/6duml-design-oracle-chatgpt-kit.md`) over the
record and start asking it questions by address. Where the record is
silent, it will tell you — and name the scroll that would settle it.

## 8. Give it to your model

Your design record is only half the asset — the other half is a model
that works *in* it. Run
`python3 llm/generate_skills.py <your-design>.6duml --out <dir>` and the
Studio emits a skill file for your host, seeded with your project's own
graph; load it (Claude skill, Codex `AGENTS.md` at your repo root,
ChatGPT via the Oracle kit, or the generic system prompt) and your
model designs in your words, at your addresses, from the first message.
The per-host details are in `llm/README.md` and `llm/references.md`.

## 9. Watch for divergence

Design and code both keep moving after ingestion, and they drift
quietly. `scripts/check_divergence.py` is the standing guard: point it
at your design graph and your code tree —

```
python3 scripts/check_divergence.py --design <your-design>.6duml \
    --code <your-tree> --generated <trace-output-dir>
```

— and it warns, by name, where the two have diverged: design words
with no code behind them, code files no design word covers, `depends`
edges the code shows no path for (and traced dependencies the design
never claimed), design words used but never bound, and generated
design documents or diagrams that a fresh trace of the code no longer
reproduces. Every run ends with a `DIVERGENCES: n` count — or an
explicit `CLEAN` — and `--strict` turns a nonzero count into a
failing exit, so the check can ride in CI or an agent's loop. The
warnings change nothing; they tell you where to look, in design words,
before the drift becomes the next archaeology project.

## Where to go next

- The worked example, `examples/nova-fox/design.6duml`, is a full design
  record in this notation — including how a real project binds its words
  and folds feedback into the graph.
- `docs/design-words.md` covers the lexicon discipline in full.
- The notation itself is specified by its source: `src/uml6d.rs` for the
  semantics, `src/uml6d_diagram.rs` for the diagram language and renderer.
  Both build and run in wbic16/phext-lattice.
