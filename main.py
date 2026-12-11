"""I Knew an Hour Ago: Restart in 47 Seconds.

Writes the one-line entry to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "I knew an hour ago. I waited until you clicked Join, board "
    "watching, 18-slide deck unsaved: restart in 47 seconds. "
    "Autosave already deleted."
)


def main() -> None:
    assert len(LINE) <= 199, f"line is {len(LINE)} characters, cap is 199"
    assert len(LINE.encode("utf-8")) <= 199, "line exceeds 199 bytes"
    assert LINE.isascii(), "line must be plain ASCII"
    assert "\n" not in LINE, "entry must be one line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="ascii")
    print(LINE)
    print(f"{len(LINE)} characters, {len(LINE.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
