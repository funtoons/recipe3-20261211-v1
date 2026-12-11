"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one line (145 characters, within the 160-character gate)
to /output/entry.txt. Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "Sear 400g halved mushrooms untouched 5 min in a dry pan, add 30g "
    "butter + 4 thyme sprigs 2 min: they brown like steak, then taste "
    "richer than it."
)


def write_entry(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    try:
        write_entry("/output")
    except OSError:
        write_entry("output")


if __name__ == "__main__":
    main()
