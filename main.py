"""Write a one-word Wi-Fi speed entry to /output/entry.txt.

Entry: Schrödinger — boss froze mid-sentence; am I fired or promoted?
Counts: total 62 characters (limit 180); note 8 words (limit 8);
note 48 characters (limit 100).
"""

from pathlib import Path

ENTRY = "Schrödinger — boss froze mid-sentence; am I fired or promoted?"
# total characters: 62; note words: 8; note characters: 48


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
