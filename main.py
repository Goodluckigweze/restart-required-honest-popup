import os

LINE = (
    "I'll open tab 23 first, Alex: 'how to quit without notice,' full-screen "
    "at your 9:00 standup, unless all 40 unsaved tabs die in a restart right now."
)


def main():
    assert len(LINE) <= 199, len(LINE)
    assert len(LINE.encode("utf-8")) <= 199, len(LINE.encode("utf-8"))
    assert LINE.isascii()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
