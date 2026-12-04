# Design Words — the lexicon

© 2026 Phext, Inc.

Addresses are the machine truth of 6D UML: exact, stable, and — past a few
dozen artifacts — more than anyone should have to hold in their head while
trying to think about a design. Design words are the human surface laid
over them, so that the difficulty stays in the substrate where it belongs.

## How words work

A word is bound to an artifact's 5D address, explicitly, in the diagram
itself:

```text
word checkout 1.2.3/4.5
word ledger 1.2.3/4.6
```

Bindings are collected in a first pass over the whole diagram, so a word
may be bound after the statements that use it — a diagram is a declaration
set, not a script. Once bound, `node` and `edge` statements reference the
artifact by word:

```text
node checkout "Checkout component"
edge checkout -> ledger : depends "posts entries"
```

Emission is canonical: when the renderer writes a diagram back out, it
keeps the lexicon and speaks words wherever a word is bound, and raw
addresses only where none is. The binding resolves both ways — word to
address when you write, address to its canonical word when the record
answers you.

## The discipline

- **One canonical word per address.** If two words compete for an address,
  the lexicon keeps the canonical one and the diagram says what it means.
- **Unknown words fail loudly, by name.** Ask for a word with no binding
  and the answer is "unknown design word" — never a guess, never the
  nearest match. A silent substitution in a design record is a lie with
  good formatting.
- **Words are yours.** Bind the vocabulary you and your collaborators
  actually use in conversation. The lexicon is a record of how the design
  is *spoken about*, and it earns its keep precisely because it matches
  the room.
- **Addresses stay underneath.** Words are a surface, not a replacement.
  Every word resolves to the same invariant 5D address, so a design held
  in words loses none of the geometry: traces, projections, and renders
  work identically either way.

## In the worked example

`examples/nova-fox/design.6duml` opens with its word table — `design`,
`launch`, `feedback`, `worldgeo`, `portals`, `workshop`, `monsters`,
`combat`, `story`, `quests`, and the rest — each bound to the address of
the artifact the Nova Fox team means when they say it. The whole design
below that table is then written, and readable, in those words.
