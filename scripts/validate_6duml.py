#!/usr/bin/env python3
"""validate_6duml.py — check a .6duml diagram against the shipped grammar.

Part of the 6D UML Design Studio of 2045 (© 2026 Phext, Inc.).

This is a faithful re-implementation of the *parsing rules* of
src/uml6d_diagram.rs (wbic16/phext-lattice), written so a diagram can be
checked anywhere, without the Rust crate. It implements the same rules
the shipped parser enforces:

- one statement per line; a line whose first non-space character is `#`
  is a comment (there is no trailing-comment form);
- `diagram "<name>"` — a quoted name and nothing else;
- `phase <PhaseName>` — one of the ten phase names in src/uml6d.rs;
- `word <name> <address>` — bindings collected in a first pass over the
  whole file; a word contains no '.' or '/'; its target must be a raw
  5D address (volume.book.chapter/section.scroll); rebinding a word to a
  different address is an error;
- `node <addr-or-word> "<label>" [@ <PhaseName>]`;
- `edge <addr-or-word> -> <addr-or-word> : <relation> ["<label>"]` — the
  quoted label, if present, is the final element;
- a reference containing '.' or '/' is read as an address; anything else
  is a word, and an unbound word is an error naming the word;
- any other statement is an error.

It is a validator, not the renderer: it proves a file is valid input to
the shipped parser, by the parser's own rules. Rendering (SVG/text) is
the Rust renderer's job, in phext-lattice.

Usage:
    python3 scripts/validate_6duml.py <file.6duml> [<file.6duml> ...]

Exit status 0 if every file parses, 1 otherwise.
"""

import re
import sys
from pathlib import Path

PHASES = {
    "Meta", "Requirements", "Design", "Source", "Tests",
    "Regressions", "Docs", "Whitepapers", "Training", "Proofs",
}
ADDR_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)/(\d+)\.(\d+)$")


class ParseFailure(Exception):
    def __init__(self, line, message):
        self.line = line
        self.message = message


def parse_addr(tok, line):
    if not ADDR_RE.match(tok):
        raise ParseFailure(
            line, f"address '{tok}' must be volume.book.chapter/section.scroll")
    return tok


def split_quoted(rest, line):
    """Mirror split_quoted in uml6d_diagram.rs: the quoted string, if
    present, must be the final element of the statement tail."""
    s = rest.strip()
    start = s.find('"')
    if start == -1:
        return s.split(), None
    tail = s[start + 1:]
    end = tail.find('"')
    if end == -1:
        raise ParseFailure(line, "unterminated quoted string")
    quoted = tail[:end]
    after = tail[end + 1:].strip()
    if after:
        raise ParseFailure(line, f"unexpected text after quoted string: '{after}'")
    return s[:start].split(), quoted


def resolve_ref(tok, words, line):
    if "." in tok or "/" in tok:
        return parse_addr(tok, line)
    if tok in words:
        return words[tok]
    raise ParseFailure(
        line, f"unknown word '{tok}': no `word {tok} <address>` binding in this diagram")


def parse_node_tail(rest, words, line):
    parts = rest.strip().split(None, 1)
    if len(parts) < 2:
        raise ParseFailure(line, 'node form: node <addr-or-word> "<label>" [@ <PhaseName>]')
    addr = resolve_ref(parts[0], words, line)
    tail = parts[1].lstrip()
    if not tail.startswith('"'):
        raise ParseFailure(line, "node requires a quoted label")
    inner = tail[1:]
    end = inner.find('"')
    if end == -1:
        raise ParseFailure(line, "unterminated quoted string")
    after = inner[end + 1:].strip()
    if after:
        toks = after.split()
        if not (len(toks) == 2 and toks[0] == "@"):
            raise ParseFailure(line, 'node form: node <addr-or-word> "<label>" [@ <PhaseName>]')
        if toks[1] not in PHASES:
            raise ParseFailure(line, f"unknown phase '{toks[1]}'")
    return addr


def parse_diagram(text):
    lines = text.splitlines()
    # First pass: word bindings over the whole file.
    words = {}
    for i, raw in enumerate(lines):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("word "):
            toks = line[len("word "):].split()
            if len(toks) != 2:
                raise ParseFailure(i + 1, "word form: word <name> <address>")
            w, atok = toks
            if "." in w or "/" in w:
                raise ParseFailure(
                    i + 1, f"'{w}' cannot be a design word: words contain no '.' or '/'")
            if not ("." in atok and "/" in atok):
                raise ParseFailure(
                    i + 1, f"word '{w}' must be bound to a raw artifact address, not '{atok}'")
            addr = parse_addr(atok, i + 1)
            if w in words and words[w] != addr:
                raise ParseFailure(
                    i + 1, f"word '{w}' is already bound to {words[w]}; cannot rebind to {addr}")
            words[w] = addr
    # Second pass: statements.
    name = "diagram"
    phase = "Design"
    nodes = 0
    edges = 0
    for i, raw in enumerate(lines):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        ln = i + 1
        if line.startswith("diagram "):
            toks, quoted = split_quoted(line[len("diagram "):], ln)
            if toks:
                raise ParseFailure(ln, "diagram takes only a quoted name")
            if quoted is None:
                raise ParseFailure(ln, "diagram requires a quoted name")
            name = quoted
        elif line.startswith("phase "):
            p = line[len("phase "):].strip()
            if p not in PHASES:
                raise ParseFailure(ln, f"unknown phase '{p}'")
            phase = p
        elif line.startswith("word "):
            continue
        elif line.startswith("node "):
            parse_node_tail(line[len("node "):], words, ln)
            nodes += 1
        elif line.startswith("edge "):
            toks, _quoted = split_quoted(line[len("edge "):], ln)
            if len(toks) != 5 or toks[1] != "->" or toks[3] != ":":
                raise ParseFailure(
                    ln, 'edge form: edge <addr-or-word> -> <addr-or-word> : <relation> ["<label>"]')
            resolve_ref(toks[0], words, ln)
            resolve_ref(toks[2], words, ln)
            edges += 1
        else:
            raise ParseFailure(ln, f"unknown statement: '{line}'")
    return {"name": name, "phase": phase, "words": len(words),
            "nodes": nodes, "edges": edges}


def main(argv):
    if len(argv) < 2:
        print(__doc__.splitlines()[-4])
        return 2
    status = 0
    for path in argv[1:]:
        try:
            info = parse_diagram(Path(path).read_text(encoding="utf-8"))
        except ParseFailure as e:
            print(f"INVALID {path}: line {e.line}: {e.message}")
            status = 1
        except OSError as e:
            print(f"INVALID {path}: {e}")
            status = 1
        else:
            print(
                f"VALID   {path}: diagram \"{info['name']}\", phase {info['phase']}, "
                f"{info['words']} words, {info['nodes']} nodes, {info['edges']} edges")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv))
