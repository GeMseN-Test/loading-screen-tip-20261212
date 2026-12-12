"""Write one loading screen tip for everyday adult life.

The tip is a single sentence of 23 words and 115 characters, inside the
25-word and 160-character limits, written to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Tip: Label leftovers with the date, so on day nine you can bin them "
    "like a scientist, not a coward who raised them."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
