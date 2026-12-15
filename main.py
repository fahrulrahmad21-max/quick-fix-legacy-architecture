"""Entry for make.fun bounty "Quick Fix, Three Days Later".

A status update that escalates: the quick fix took three days, a full
rewrite, and a rebrand of the bug itself.
"""

SETUP = "Status: the quick fix is done."
TURN = "It only took three days, a full rewrite,"
PUNCHLINE = "and renaming the bug 'legacy architecture' so nobody asks questions."

LINE = f"{SETUP} {TURN} {PUNCHLINE}"

MAX_CHARS = 280
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
