"""The Funniest Lazy One-Liner - make.fun entry (Account 2, finisher rewrite).

One joke line about laziness, at most 200 characters, written to
/output/entry.txt. Stdlib only, no network, deterministic: the same line
on every run.
"""

import os

LINE = (
    "My step counter filed a missing-person report: 0 steps, 11 hours "
    "horizontal, and one heroic trip to the fridge \u2014 a personal best "
    "I celebrated lying down."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
