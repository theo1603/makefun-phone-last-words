#!/usr/bin/env python3
"""Last Words at 1 Percent — the phone's own farewell as its battery dies.

Writes one line to /output/entry.txt. Python 3.13 standard library only,
no network, fully deterministic.

Revision: the first draft's punchline ("we're both addicted to this screen")
was a familiar guilt-trip with no surprise. The revised line keeps the true
detail — a phone's last 1% famously stretches on for ages — but lands on a
specific, unexpected confession instead: the phone is spending its borrowed
time on the owner's ex's profile.
"""

import os

LINE = (
    "1% is my favourite lie — I've got forty minutes left, and I'm "
    "spending every single one of them on your ex's profile."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
