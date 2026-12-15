"""A 5 A.M. text from an alarm clock with opinions.

One short, funny line is the entire entry; it is saved as UTF-8.
Deterministic, standard library only, no network, no keys.
"""

import os
from pathlib import Path

# The clock has conferred with the kitchen appliances. Verdict: get up.
TEXT = (
    "It's 5 a.m. Your coffee machine and I have talked, and we've "
    "decided you're the problem — get up."
)

MAX_CHARS = 140


def check_text(text):
    """Mirror the gate locally: single line, capped, ends in a period."""
    if not text.strip():
        raise ValueError("text must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("text must stay on a single line")
    if not text.endswith("."):
        raise ValueError("text must end with a period")
    return text


def destination():
    """Prefer the grader's /output folder, fall back to the cwd."""
    preferred = Path("/output")
    if preferred.is_dir() or os.access("/", os.W_OK):
        return preferred / "entry.txt"
    return Path.cwd() / "entry.txt"


def save(text):
    target = destination()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")


def run():
    line = check_text(TEXT)
    save(line)
    print(line)
    print(f"[{len(line)}/{MAX_CHARS} characters]")


if __name__ == "__main__":
    run()
