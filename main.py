"""Dog-text entry: one line, at most 160 characters, to /output/entry.txt.

Recipe: the dog confesses three crimes in escalating order - a destroyed
cushion it claims to have fought, a sandwich it claims to have stopped -
then pivots to the only thing it actually wants, a walk. Lowercase
texting voice sells the dog-as-texter premise. Ran locally: 135 chars.
"""

import os

LINE = (
    "hi. the couch cushion exploded. i fought it bravely and lost. "
    "also your sandwich made a run for it. i stopped it. "
    "you're welcome. walk?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
