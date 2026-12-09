"""The Funniest Lazy One-Liner — make.fun entry, Account 2.

Writes one fixed joke about laziness to the output file. The joke never
changes between runs: the same 153 characters every time, no randomness,
no network calls, only the standard library.
"""

import os

JOKE = (
    "My step counter filed a missing-person report: 0 steps, 11 hours "
    "horizontal, and one heroic trip to the fridge \u2014 a personal best "
    "I celebrated lying down."
)


def entry_text():
    """Return the joke exactly as it goes into the output file, unchanged."""
    return JOKE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
