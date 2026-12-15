"""The 5 A.M. Alarm Clock Text-Off - one-line entry.

Writes one short line (1-140 chars, ending with a period) to
/output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "It's 5 a.m. Your coffee machine and I have talked, and we've "
    "decided you're the problem — get up."
)


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-140 characters, ending in a period."""
    assert 1 <= len(line) <= 140, len(line)
    assert line.strip() == line and "\n" not in line
    assert line.endswith(".")


def main() -> None:
    validate(LINE)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "."
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
