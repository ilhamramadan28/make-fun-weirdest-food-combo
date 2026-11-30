"""Defend Your Weirdest Food Combo in One Line.

Writes one defense line (under 200 chars) to /output/entry.txt.
The line defends hot sauce on vanilla ice cream: the cold tames the
burn, the heat makes the vanilla taste more like vanilla.
"""

import os

ENTRY = (
    "Hot sauce on vanilla ice cream is a plot twist in a bowl: "
    "the cold tames the burn, the heat makes the vanilla taste "
    "more like vanilla, and the second spoonful is already a convert."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 199 characters.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
