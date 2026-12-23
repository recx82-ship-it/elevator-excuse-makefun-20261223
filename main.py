"""Write this entry's one-line elevator excuse to /output/entry.txt."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    # Gate: exactly one line of 1-160 characters, not only whitespace.
    assert line and "\n" not in line, "entry must be a single non-empty line"
    assert len(line) <= 160, f"entry is {len(line)} characters, over the 160 limit"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
