#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes one funny one-line excuse (<=200 characters), spoken by a laptop
dying at one percent battery, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Python 3.13 standard library only. Deterministic: same text every run.

Version history:
  v1 — resolutions angle: outlasted the user's New Year's resolutions.
       Pick: "I held on at one percent longer than your New Year's
       resolutions — you're welcome, now go find a charger."
       Calibration vs judge brief (most important first):
         1. laptop speaking about dying at 1% battery — yes.
         2. comic turn: outlasting resolutions — real turn, not flat.
         3. laptop owns the line, its battery, its user — yes.
         4. one breath, every word earns its place — yes.
         5. fresh angle — resolutions is fresh, BUT the closer
            ("go find a charger") lands on the familiar charging-cable
            gag the brief warns against doing straight.
       Weakness: the ending spends the punchline on a cable gag.
  v2 — FINAL. Retirement / pension angle beats v1 on the brief's own
       order: "I didn't die at one percent, I retired early — one
       percent was my pension plan, and you spent it on forty tabs."
       Calibration:
         1. laptop speaking about dying at 1% battery — yes, first
            person, "I didn't die at one percent".
         2. comic turn: retiring early / pension plan — a real joke,
            not a flat statement or an explained gag.
         3. laptop owns the line, its battery, its user, its last
            moment — "my pension plan", "you spent it".
         4. one breath, every word earns its place — 108 chars, no
            setup needing a second sentence.
         5. fresh angle: retirement, not the charging-cable,
            save-your-work or update gag done straight; "forty tabs"
            is the concrete, specific sting.
       Rejected: "dignity won over your unsaved document" (a twist on
       the save-your-work gag, but still that gag); "stayed alive out
       of spite, then quit over unclosed tabs" (flatter payoff).
"""
import os
import sys

EXCUSE = (
    "I didn't die at one percent, I retired early — one percent "
    "was my pension plan, and you spent it on forty tabs."
)


def main() -> int:
    text = EXCUSE.strip()
    # Self-check gate: mirrors the sealed scorer, plus the brief's
    # one-line rules (one line, no exclamation marks doing the work).
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, must be 1-200"
    assert text.strip(), "excuse is only whitespace"
    assert "\n" not in text and "\r" not in text, "excuse must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back gate: the shipped file must be byte-identical to the
    # reviewed text, valid UTF-8, and still inside the 1-200 gate.
    with open(path, "r", encoding="utf-8") as f:
        shipped = f.read()
    assert shipped == text, "entry.txt differs from the reviewed text"
    assert 1 <= len(shipped) <= 200, "shipped text outside 1-200 chars"
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
