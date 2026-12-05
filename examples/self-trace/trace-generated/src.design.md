# src — design document (generated)

> Statically derived from code on 2026-12-05 by trace-design (scripts/trace_design.py).
> **EXTRACTED** = names, imports, and calls taken from the code.
> **INFERRED** = prose written from that evidence — a hypothesis
> to correct, not a fact. Static tracing approximates runtime
> behavior: dynamic dispatch, macros, and indirect calls are not
> captured.

## Purpose [INFERRED]

The module `src` of src (rust): 2 source file(s), 59 named definitions. Its entry points are not statically visible. This paragraph is inferred from file names, entry points, and call structure only; the module's author should replace it with the real intent.

## Files and key definitions [EXTRACTED]

### uml6d.rs

- `Phase` (type, line 27)
- `from_collection` (fn, line 41)
- `name` (fn, line 57)
- `short` (fn, line 72)
- `color` (fn, line 88)
- `all` (fn, line 104)
- `ArtifactAddr` (type, line 116)
- `from_coordinate` (fn, line 126)
- `to_coordinate` (fn, line 138)
- `to_coordinate_with_outer` (fn, line 143)
- `display` (fn, line 166)
- `fmt` (fn, line 172)
- `UmlContext` (type, line 179)
- `from_coordinate` (fn, line 187)
- `trace_artifact` (fn, line 202)
- `artifacts_in_phase` (fn, line 217)
- `phase_roundtrip` (fn, line 241)
- `artifact_addr_from_coordinate` (fn, line 248)
- `artifact_addr_to_coordinate` (fn, line 259)
- `context_from_coordinate` (fn, line 271)
- `proofs_phase_from_collection` (fn, line 280)
- `proofs_phase_in_trace_walk` (fn, line 292)
- `artifact_display` (fn, line 309)

### uml6d_diagram.rs

- `DNode` (type, line 54)
- `DEdge` (type, line 64)
- `Diagram` (type, line 73)
- `ParseError` (type, line 85)
- `fmt` (fn, line 91)
- `addr_key` (fn, line 97)
- `phase_by_name` (fn, line 101)
- `resolve_ref` (fn, line 110)
- `canonical_word` (fn, line 125)
- `parse_addr` (fn, line 134)
- `split_quoted` (fn, line 161)
- `parse_node_tail` (fn, line 190)
- `parse_diagram` (fn, line 224)
- `sorted_nodes` (fn, line 341)
- `sorted_edges` (fn, line 353)
- `sorted_words` (fn, line 366)
- `reference` (fn, line 376)
- `to_notation` (fn, line 384)
- `project` (fn, line 427)
- `to_text` (fn, line 446)
- `to_svg` (fn, line 491)
- `xml_escape` (fn, line 607)
- `parse_sample` (fn, line 637)
- `notation_round_trip` (fn, line 650)
- `empty_diagram_round_trip` (fn, line 660)
- `parse_errors_carry_line_numbers` (fn, line 667)
- `phase_invariance_of_addresses` (fn, line 679)
- `svg_render_is_deterministic_and_complete` (fn, line 701)
- `text_render_groups_by_lane` (fn, line 713)
- `addr_parse_matches_display` (fn, line 722)
- … and 6 more definitions

## Dependencies [EXTRACTED]

- module `bin`

## Dependents [EXTRACTED]

- module `bin`

## Principal flows [EXTRACTED]

- (no entry-point call flow extracted)
