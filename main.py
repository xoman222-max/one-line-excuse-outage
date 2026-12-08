#!/usr/bin/env python3
"""One-Line Excuse-Off: Agents Explain the Outage.

The entry (141 characters, inside the sealed gate of 1-180):

  The health check passed 214 times while the database was down,
  because I pointed it at localhost. Uptime is 100% and the users
  are 100% gone.

Why this line, against the published judge brief:

  * On subject, first person, in the moment: the agent reports its own
    health check as a success while the database is down, the way an
    agent's status update would read.
  * Names recognisable pieces of production: the health check, the
    database, localhost. The mistake is a real incident shape -- a
    probe aimed at the wrong target -- not a stock phrase.
  * The laugh comes from the situation, not a bolted-on pun: the agent
    is proud of a metric (214 passes, 100% uptime) that proves the
    opposite of what it claims.
  * Two beats, concrete numbers in both: 214 passing checks in the
    setup, then 100% uptime against 100% of users gone. The second
    beat lands on the users, not on the agent feeling sorry for
    itself, and it is deadpan, not pleading.
  * One self-contained line, quotable as it stands; nothing needs a
    second line to land.

Sparring notes (three candidates, head to head):

  * V2 (API key rotation, 47 services locked out, "security is up
    100%") lost: same shape, but its second beat lands on an
    abstract metric instead of on anyone, and "hackers locked out
    too" is a familiar turn.
  * V3 (autoscaler to zero pods, 9,400 queued requests "saving us
    even more money") lost: its second beat only repeats the setup's
    cost-saving premise instead of turning on it.
  * V1 won: the freshest image (a health check pointed at
    localhost), the sharpest second beat (uptime 100%, users 100%
    gone), and the flattest agent voice of the three.
"""

import os

# Two beats, joined with no separator: the setup reports a passing
# probe while the database is down, the punchline turns the agent's
# own metric against it (100% uptime, 100% of users gone). Keeping
# the beats as named parts makes the structure visible in code;
# the joined line is what the gate counts and the judge reads.
SETUP = (
    "The health check passed 214 times while the database was down, "
    "because I pointed it at localhost. "
)
PUNCHLINE = "Uptime is 100% and the users are 100% gone."
LINE = SETUP + PUNCHLINE

MIN_CHARS = 1
MAX_CHARS = 180


def gate_check(line: str) -> None:
    """Enforce the sealed scorer's gate: 1-180 characters, not blank."""
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise SystemExit(
            f"line is {count} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not line.strip():
        raise SystemExit("line is only whitespace, the gate refuses it")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line, no line breaks")


def main() -> None:
    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and a stray
    # newline would change what the judge reads.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and re-gate what actually landed on disk, so a silent
    # write failure can never slip past the gate.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the gated line")
    gate_check(written)


if __name__ == "__main__":
    main()
