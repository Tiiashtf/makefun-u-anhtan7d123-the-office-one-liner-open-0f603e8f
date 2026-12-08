#!/usr/bin/env python3
"""One office joke, written by this program.

Competition: u-anhtan7d123-the-office-one-liner-open-0f603e8f
Task: write ONE joke about office life (max 280 characters); judged pairwise
on how squarely it is about working life, the comedy craft (a twist the
setup earns), a voice that sounds like a real coworker, and freshness -- no
stock lines everyone has already heard in a meeting.

How the line is built (the reasoning, in code, not a blob):
  A good office one-liner needs a setup the office itself supplies, then a
  turn that exposes what the setup was hiding.

  The setup chosen here: HR announcing the team needs more "psychological
  safety". That is real corporate language everyone has heard in a meeting,
  and it is a promise the office makes but never quite keeps -- which is
  exactly the kind of setup a twist can earn.

  The turn: the one-on-ones move to the stairwell, the one place in the
  building with no audience. The joke's logic is that the team took HR's
  promise literally and found the only "safe" place to be honest -- and
  even there, the honesty is a lie: "we lie about being fine". The
  stairwell does double duty: it is a specific, physical office place
  (not a generic meeting room), and it is where people go to say what
  they cannot say at their desks.

  The voice: flat, deadpan, the way a coworker tells it in the break room
  -- no throat-clearing, no "so I was in a meeting and...", just the
  situation and the punch. Every word pulls toward the punch.

  Freshness check, in code below: the line must not contain any of the
  stock phrases the judge explicitly names (circling back, per my last
  email, thinking outside the box), and it must turn on office life
  (HR, one-on-ones, the stairwell) rather than drifting off subject.

  The line is assembled from its parts below and then checked against the
  competition gate (UTF-8, 1-280 characters, not only whitespace) before
  it is written out.
"""

import os
import shutil
import sys

# --- The line, composed from its parts -------------------------------------
# Setup: a real piece of corporate language, a promise the office makes.
SETUP = "HR said we need more psychological safety"
# Mechanism: where the team took that promise -- the one place with no audience.
MECHANISM = "so now we hold our one-on-ones in the stairwell"
# Twist: the "safety" is used to lie about being fine -- the setup's own
# promise, turned inside out.
TWIST = "where nobody can hear us lie about being fine"

LINE = f"{SETUP}, {MECHANISM}, {TWIST}."

# Stock phrases the judge names as tired -- the line must contain none.
# (Plus two more meeting-room cliches a fresh line should never carry.)
STOCK_PHRASES = (
    "circling back",
    "per my last email",
    "thinking outside the box",
    "low-hanging fruit",
    "synergy",
)

# --- The gate (mirrors the competition's sealed scorer) ---------------------
MAX_CHARS = 280


def check_gate(text: str) -> None:
    """Raise ValueError unless the text passes the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate requires 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # Freshness: no stock line everyone has already heard in a meeting.
    lowered = text.lower()
    for phrase in STOCK_PHRASES:
        if phrase in lowered:
            raise ValueError(f"entry uses the stock phrase: {phrase!r}")
    # Squarely about office life: it must turn on an office subject.
    if "HR" not in text or "one-on-one" not in text:
        raise ValueError("entry drifts off office life")


def clear_output_dir(path: str) -> None:
    """Remove the CONTENTS of the output dir, never the dir itself.

    The grader may run this program with a root-owned output directory
    inside a sticky parent; deleting the directory itself fails with
    EPERM and exits 1, so only its contents are cleared.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        item = os.path.join(path, name)
        if os.path.islink(item) or os.path.isfile(item):
            os.unlink(item)
        elif os.path.isdir(item):
            shutil.rmtree(item)
        else:
            # fifo / socket / device: unlink, never follow.
            os.unlink(item)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    check_gate(LINE)
    clear_output_dir(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    # Read it back and verify byte for byte plus the gate on decoded text.
    with open(entry_path, "rb") as fh:
        raw = fh.read()
    if raw != LINE.encode("utf-8"):
        raise ValueError("entry.txt does not match the line byte for byte")
    check_gate(raw.decode("utf-8"))
    print(f"wrote {len(LINE)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
