"""DEAD LETTERS — a one-line pitch for a game that does not exist yet."""

# One line, 118 characters, naming the game, its hook, and its twist.
from os import environ
from pathlib import Path

PITCH = "DEAD LETTERS: a detective game where you deliver mail to the dead, and every letter you open rewrites who killed them."

DESTINATION = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def run() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(PITCH + "\n", encoding="utf-8")
    print(PITCH)


run()
