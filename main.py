#!/usr/bin/env python3
"""The Printer Apology — make.fun bounty entry.

A small deterministic program that writes the entry line to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

The apology is written in the printer's own voice: it ate page 12
of the office's document — not out of malice, but because that page
was the only interesting one, and the printer has no self-control
around good writing. The grievance is a real printer truth (it eats
paper), the apology is genuine, and the punch lands in the last
clause, where the machine confesses to being a secret literary
critic. Written fresh for this bounty on 26 Nov 2026; no line from
any earlier entry is reused here.
"""

import os


def build_apology() -> str:
    """Assemble the printer's apology from its two clauses.

    The first clause states the offence — the printer ate page 12.
    The second clause supplies the punchline: that page was the only
    interesting one, and the printer cannot resist good writing.
    Splitting the sentence this way keeps the wording explicit and
    makes each half easy to check on its own.
    """
    offence = "Sorry I ate page 12. It was the only interesting one,"
    punchline = " and I have no self-control around good writing."
    return offence + punchline


def resolve_output_path() -> str:
    """Return the path of the file the entry line is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the apology to the output file, with no trailing newline.

    The gate requires 1 to 120 characters of UTF-8 text, so the
    apology is validated here before it is written: one line, no line
    breaks, and within the limit.
    """
    apology = build_apology()
    if "\n" in apology or "\r" in apology:
        raise ValueError("apology must be a single line with no line breaks")
    if not 1 <= len(apology) <= 120:
        raise ValueError("apology must be 1 to 120 characters")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(apology)


if __name__ == "__main__":
    main()
