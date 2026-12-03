#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entry program.

The pitch does not threaten the vampire with the sun or joke about
coffins and garlic: it invites the vampire back into the daylight.
"Daylight called. It said you are invited back" flips the whole
premise — the sun is no longer the enemy, it is the host — and the
twist lands on the last word, when noon, the hour a vampire fears
most, becomes the hour of the sale. SPF 5000, no burning, no
sparkling: the product promises the one thing a vampire actually
wants, a normal afternoon outside.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 199 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# A sales pitch that invites the vampire back into the daylight:
# the sun calls, the invitation is open, and noon — the most feared
# hour — is where the deal closes. Fresh angle, no coffin, no mirror,
# no garlic anywhere in sight, and the vampire buys because it gets
# its afternoons back.
ENTRY_LINE = (
    "Daylight called. It said you are invited back — SPF 5000, "
    "no burning, no sparkling, just you, outside, at noon."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: sells sunscreen to a vampire, 1-199 characters."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    # Both halves of the sale must be unmistakable: the sunscreen and
    # the daylight the vampire is being sold back into.
    lowered = line.lower()
    assert "spf" in lowered, "entry must name the sunscreen"
    assert "daylight" in lowered, "entry must name the daylight"
    assert "noon" in lowered, "entry must end on noon"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # Checked twice over: as text (must equal the line) and as raw bytes
    # (must be the line's UTF-8 bytes and nothing else — no trailing
    # newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 199
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
