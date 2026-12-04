# Provenance — sources carried from phext-lattice

© 2026 Phext, Inc.

The three Rust sources in this directory tree are carried **verbatim** from
[wbic16/phext-lattice](https://github.com/wbic16/phext-lattice), branch
`exo` — the repository where 6D UML was designed and built. The diagram
notation and renderer landed in PR #97 and the design-words lexicon work in
PR #98, both merged 2026-11-22.

| File | Git blob SHA (phext-lattice @ exo) |
|------|------------------------------------|
| `src/uml6d.rs` | `4cda93303aaeb6cdd9f064851a1d10a98d77be5b` |
| `src/uml6d_diagram.rs` | `4b94e144bc74c6fd328b11de6a4ecea69e41db3a` |
| `src/bin/uml6d_edit.rs` | `112037cb569c1ead5a883031da8b2bb8a9a77e90` |

Each copy was hash-verified against the remote tree at assembly time
(2026-12-04): the `git hash-object` of every file in this package matches
the blob SHA recorded for the same path in phext-lattice @ exo.

These files are modules of the phext-lattice crate — `uml6d.rs` depends on
`libphext` and the crate's lattice index, and `uml6d_edit` is one of its
binaries. They build and run in phext-lattice; they are carried here so the
Studio is a complete, readable statement of the notation, its renderer, and
its editor, in one place. Copyright in the originals and in this package is
held by Phext, Inc.
