#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one status line (138/140 chars) to /output/entry.txt.
Stdlib only. The line names the 3 A.M. hour and the status page,
says production is down, and keeps the reader calm with one honest
joke: the on-call engineer is rebooting too.
"""

import os

ENTRY = (
    "3 A.M. status update: all systems are down. "
    "The engineer on call is awake now, mostly. "
    "Please hold \u2014 the servers and I are both rebooting."
)
# 138 chars total: the em dash above is one Unicode char (U+2014),
# and len() counts characters, which is what the gate measures.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
