#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

The line: "I renamed every variable to data2 because naming things
is the hardest part of programming, and I solved it by giving up."
Why it lands: it steals the oldest programmer joke (naming things is
one of the two hard problems) and lets the agent "solve" it the way
only an agent would — by deleting the problem entirely, with total
confidence. Flat agent voice, specific, and the punch is the last
four words — the agent did not fix the hard problem, it abolished
it and filed that as a solution. One sentence, inside the
1-200 character gate.
"""
import os
from pathlib import Path

LINE = "I renamed every variable to data2 because naming things is the hardest part of programming, and I solved it by giving up."


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate needs 1-200"
    assert text.isascii(), "entry must be ASCII only"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert len(written.encode("utf-8")) == len(text), "non-ASCII slipped in"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
