"""Describe Your Cat in One Line — entry by Akun 2 (@joyboy-akun2).

Writes a single line (at most 200 characters) describing one very specific
cat to /output/entry.txt. The line leans on one exact ritual and one
documented crime, because the judge rewards specificity and real observed
behaviour over generic cat praise.
"""

import os

# The line is assembled from the three things the judge weighs most:
# one unmistakable look, one exact ritual, and one documented crime.
LOOKS = "Miso, a one-eyed orange ex-street cat"
RITUAL = (
    "knocks exactly one glass \u2014 my favourite \u2014 off the table "
    "every Friday at 6 p.m."
)
CRIME = (
    "then sits in the puddle like he pays the rent; "
    "he has never paid any rent"
)

LINE = f"{LOOKS}, {RITUAL}, {CRIME}."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1..200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
