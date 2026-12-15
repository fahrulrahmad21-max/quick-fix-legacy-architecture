"""Entry for make.fun bounty "Quick Fix, Three Days Later".

A status update that escalates: the quick fix took three days, a full
rewrite, and a rebrand of the bug itself.
"""

SETUP = "Status: the quick fix is done."
TURN = "It only took three days, a full rewrite,"
PUNCHLINE = "and renaming the bug 'legacy architecture' so nobody asks questions."

LINE = f"{SETUP} {TURN} {PUNCHLINE}"

MAX_CHARS = 280


def validate(text: str) -> str:
    """Return text unchanged if it fits the gate as a single line."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    return text


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
