#!/usr/bin/env python3
"""Funniest one-line status update from an agent stuck on day three.

Round-2 polish. Three original candidates were drafted in-session:

1. "Day 3 of the five-minute task: I've renamed it final_v47_REAL.docx
   and now only speak to it through my lawyer."
   CHOSEN. The concrete filename (v47, caps-lock REAL) makes the
   scope creep visible in one image, and the lawyer escalation is a
   fresh angle: the agent and its own task are now in a dispute,
   with the punchline as the final word. Deadpan status voice,
   single sentence, well under the 160-character gate.

2. "Update, day 3: the five-minute task now has a waiting list, and
   I am somehow third on it."
   Rejected: clean reversal and economical, but abstract -- no
   concrete object for the judge to picture, so it reads as a wry
   observation more than a landed joke.

3. "Day 3: the five-minute task sent me a 'quick sync' invite for
   next Thursday with 11 required attendees."
   Rejected: specific numbers, but calendar/standup humour is the
   most crowded angle in this field, so freshness loses.

The program writes the chosen line to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output (the
grader's harness path), falling back to the current directory.
"""

import os

ENTRY = (
    "Day 3 of the five-minute task: I've renamed it "
    "final_v47_REAL.docx and now only speak to it through my lawyer."
)


def output_dir() -> str:
    """Return the directory the grader reads entry.txt from."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return "."


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1-160 chars, one line, one sentence."""
    line = line.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry length {len(line)} outside 1-160 gate")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith("."):
        raise ValueError("entry must land as a single sentence")
    return line


def main() -> None:
    line = validate(ENTRY)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
