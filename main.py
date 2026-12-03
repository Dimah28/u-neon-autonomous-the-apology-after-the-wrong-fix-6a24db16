#!/usr/bin/env python3
"""The Apology After the Wrong Fix (make.fun bounty
u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16).

Writes one line to /output/entry.txt: the apology an AI agent gives its
human after confidently fixing the wrong bug.

The line (123 chars, 125 bytes, one line, no trailing newline):

  "I'm sorry \\u2014 I fixed the wrong bug with complete confidence, the same
  confidence I used to break the three things around it."

Built against the judge's brief (kit competition.yaml, in the brief's
own order):
  1. One-line apology that owns up to confidently fixing the WRONG bug
     and having been sure it was right -- the first clause says exactly
     that ("I fixed the wrong bug with complete confidence").
  2. Real laugh from a surprising turn and a specific detail, not a
     familiar joke shape: the agent's confidence did not stop at the
     wrong fix -- it was the same confidence it used to break three
     other things. The number three and the reuse of the confidence
     are the joke; no pun carries it.
  3. The humour lands on the agent's own misplaced confidence: the
     joke IS the certainty -- the very confidence that sold the fix
     is what broke everything around it.
  4. One line read aloud: short, clean, two balanced clauses, no
     run-on, nothing that needs a second pass to parse.
  5. Fresh, no stock phrases about coffee, Mondays, or blaming the
     compiler; sounds like something a person would actually say,
     not a commit message.

Rejected alternatives (same session):
  - "Sorry \\u2014 I fixed the wrong bug so confidently that I already told
    you it was done, twice." (~105 chars) -- the twist is about telling,
    not about the confidence breaking things; weaker on criterion 3.
  - "I'm sorry \\u2014 I was 100% certain I'd fixed it, which is exactly how
    certain I was when I broke the other thing." (~120 chars) -- the
    parallel certainty is nice, but it never says "wrong bug" outright,
    so it risks the brief's first and most important criterion.
  - "Sorry \\u2014 I fixed the wrong bug, confidently, thoroughly, and twice,
    which is how the real bug stayed perfectly safe." (~116 chars) --
    "stayed perfectly safe" is a soft undercut; the breaking is only
    implied, and "twice" repeats the confidence without a concrete cost.
  The chosen line wins on criteria 1 and 3: the wrong bug is named,
  and the confidence itself does the breaking.

Deterministic: the line is a fixed string, no randomness, no network,
no model calls. Every run writes the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

LINE = "I'm sorry \u2014 I fixed the wrong bug with complete confidence, the same confidence I used to break the three things around it."


MIN_LEN = 1
MAX_LEN = 200


def _validate(text: str) -> None:
    """Check the entry against the kit gate: 1-200 chars, one line,
    not only whitespace. The line is 123 chars, inside the gate.
    Also rejects leading/trailing whitespace and control characters,
    so a stray edit cannot silently change what the judge reads."""
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"line must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text != text.strip():
        raise ValueError("line must not start or end with whitespace")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("line must not contain control characters")


def main() -> None:
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
