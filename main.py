"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (<=140 chars) to /output/entry.txt: one sentence of
context, then one sentence of direct speech said out loud in a room and
immediately regretted.
"""

import os

ENTRY = 'The priest asked if anyone objected. "I do\u2014 wait, no. Sorry. Wrong wedding."'


def main() -> None:
    # Gate mirror: the entry must be 1-140 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
