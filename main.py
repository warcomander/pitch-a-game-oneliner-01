"""DEAD LETTERS — pitch a game in one line.

One line, 119 characters, pitching an original game idea to a publisher:
a detective game where you deliver mail to the dead, and every letter
you open rewrites who killed them. Names the game, shows the hook
(delivering mail to the dead), and the twist (each letter rewrites the murder).
"""

import os

LINE = "DEAD LETTERS: a detective game where you deliver mail to the dead — and every letter you open rewrites who killed them."
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
