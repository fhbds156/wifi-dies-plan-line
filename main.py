#!/usr/bin/env python3
"""Write the Wi-Fi-dies backup-plan one-liner to entry.txt.

The joke stacks three beats in one sentence: candles come out, the
household reverts to talking like it is 1997, and Dad restarts the
router with bomb-defusal gravity. Each clause escalates the outage
from inconvenience to primitive ritual to life-or-death operation,
and the punch lands on the final word.

Selection notes (candidate elimination summary):
- "Stare at the router blinking" lines were cut: the blinking-light
  stare is the first image every entrant reaches for, so it reads as
  stock rather than surprising.
- "Talk to my family like strangers" lines were cut: that premise is
  a well-worn meme and the payoff is a shrug, not a specific plan.
- Board-game and card-deck lines were cut: wholesome, but generic
  enough to fit any power cut and slower to land.
- Hotspot-tethering and neighbour's-password lines were cut: they
  are workarounds rather than a funny plan, and they flirt with the
  no-account-names limit.
- The chosen line keeps a concrete plan (candles, conversation, the
  router restart) and lets the last clause reframe a ten-second
  unplug-and-wait as a bomb defusal, which is the repeatable image.
"""

import os
from pathlib import Path

# Guard the harness output folder up front so the write below never
# fails on a missing directory.
os.makedirs("/output", exist_ok=True)

# The selected line, exactly as it will be scored. It is split across
# two literals only for source readability; the joined value is the
# single sentence checked against the gate below.
LINE = (
    "When the Wi-Fi dies, we light candles, talk like it's 1997, "
    "and watch Dad restart the router like he's defusing a bomb."
)


def check_gate(line: str) -> None:
    """Refuse to emit anything the sealed scorer would reject.

    Gate: UTF-8 text, 1 to 240 characters, exactly one line, not only
    whitespace. The trailing newline appended on write is not counted
    as part of the line.
    """
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-240")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    if line != line.strip():
        # Leading or trailing spaces would waste gate characters and
        # could be trimmed differently by the scorer; reject them so
        # the scored text is exactly the text validated here.
        raise ValueError("entry must not have leading or trailing space")
    # The brief asks for one sentence: require a single terminal period
    # and no other sentence-ending punctuation, so the emitted text can
    # never be read as two sentences by the judge.
    if not line.endswith(".") or sum(line.count(c) for c in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises if the text is not encodable


def main() -> int:
    """Validate the line, write entry.txt, and verify it by read-back."""
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")

    # The harness points MAKEFUN_OUTPUT_DIR at its output folder; fall
    # back to /output when run outside the harness. Only create the
    # directory if needed: never chmod it, since it may be owned by
    # the harness and changing its permissions could break collection.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry = output_dir / "entry.txt"
    entry.write_bytes(payload)

    # Best-effort readable permissions on the file itself. Some output
    # filesystems reject chmod, and that must not fail an otherwise
    # correct entry, so swallow OSError here.
    try:
        entry.chmod(0o644)
    except OSError:
        pass

    # Read the file back and compare bytes, so a truncated or altered
    # write is caught here rather than silently scored as a bad entry.
    if entry.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
