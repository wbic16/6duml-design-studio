# bin — design document (generated)

> Statically derived from code on 2026-12-05 by trace-design (scripts/trace_design.py).
> **EXTRACTED** = names, imports, and calls taken from the code.
> **INFERRED** = prose written from that evidence — a hypothesis
> to correct, not a fact. Static tracing approximates runtime
> behavior: dynamic dispatch, macros, and indirect calls are not
> captured.

## Purpose [INFERRED]

The module `bin` of src (rust): 1 source file(s), 40 named definitions. Its entry points are main (uml6d_edit.rs) in bin/uml6d_edit.rs. This paragraph is inferred from file names, entry points, and call structure only; the module's author should replace it with the real intent.

## Files and key definitions [EXTRACTED]

### bin/uml6d_edit.rs

- `ApiStatus` (type, line 29)
- `ApiPosition` (type, line 37)
- `ApiScroll` (type, line 46)
- `ApiSentron` (type, line 53)
- `ApiAxon` (type, line 62)
- `ApiNav` (type, line 72)
- `ApiDensity` (type, line 81)
- `ApiUmlContext` (type, line 90)
- `ApiTraceEntry` (type, line 99)
- `ApiSearchHit` (type, line 109)
- `ApiZoomEntry` (type, line 116)
- `ApiZoom` (type, line 124)
- `ApiTree` (type, line 131)
- `ApiOk` (type, line 137)
- `PhextFile` (type, line 143)
- `AppState` (type, line 151)
- `new` (fn, line 161)
- `rebuild_overview` (fn, line 175)
- `position_json` (fn, line 180)
- `scroll_json` (fn, line 191)
- `sentron_json` (fn, line 198)
- `densities_json` (fn, line 237)
- `uml_context_json` (fn, line 251)
- `nav_json` (fn, line 281)
- `list_phexts` (fn, line 291)
- `open_phext` (fn, line 322)
- `tree_json` (fn, line 345)
- `zoom_z` (fn, line 354)
- `zoom_y` (fn, line 372)
- `zoom_x` (fn, line 394)
- … and 10 more definitions

## Dependencies [EXTRACTED]

- module `src`

## Dependents [EXTRACTED]

- module `src`

## Principal flows [EXTRACTED]

- **main (uml6d_edit.rs)**: get_flag → new → list_phexts → handle_request → parse_request → send → send_head → json_response → read_body → open_phext → nav_json → tree_json → parse_coordinate → rebuild_overview → zoom_z → zoom_y → zoom_x → position_json → sentron_json → scroll_json → densities_json → uml_context_json → name → from_coordinate … (truncated at the 24-step cap)

Sequence diagrams for these flows, in 6DUML diagram notation, are generated beside this document.
