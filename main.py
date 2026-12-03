#!/usr/bin/env python3
"""One Sentence of Programmer Horror — make.fun entry.

Writes exactly one sentence of programmer horror to /output/entry.txt.
The sentence is a single line of plain text: no trailing newline, no
extra whitespace, just the 133 bytes of the sentence itself.
"""

from pathlib import Path

# The entry. One sentence, 133 characters: a migration wipes the
# customer tables, and the nightly backups that should have saved us
# turn out to be three years of empty files. Data gone, and the safety
# net gone with it.
SENTENCE = (
    "After a botched migration wiped our customer tables, "
    "I opened the automated nightly backups and found "
    "three years of zero-byte files."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    # The bounty gates the entry on length: one sentence, 1-280 chars.
    if not 1 <= len(SENTENCE) <= 280:
        raise SystemExit(f"sentence is {len(SENTENCE)} chars, must be 1-280")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Write the raw UTF-8 bytes so nothing can add a newline or
    # re-encode the text on the way out.
    OUTPUT_FILE.write_bytes(SENTENCE.encode("utf-8"))


if __name__ == "__main__":
    main()
