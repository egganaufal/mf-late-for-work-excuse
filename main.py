#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single late-to-work excuse to /output/entry.txt, the artifact
the house judge reads. The gate requires UTF-8 text of 1 to 120
characters, not only white space, so the line is written with no
trailing newline and its length is asserted before writing.
"""

from pathlib import Path

# The excuse: names the lateness up front, lands the twist on a smart
# lock that updated overnight and now only opens for the cat -- one
# concrete detail, a fresh angle (no traffic, alarm clock or flat tyre),
# and short enough to say straight-faced at the office door.
EXCUSE = "Sorry I'm late — my smart lock updated overnight and now it only opens for the cat."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def main() -> None:
    text = EXCUSE.strip()
    if not text:
        raise SystemExit("excuse is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"excuse is {len(text)} characters, over the {MAX_CHARS} cap")
    if not OUTPUT_PATH.parent.exists():
        # The grader's sandbox already provides /output; only create it
        # when it is missing, so a read-only parent never blocks the run.
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
