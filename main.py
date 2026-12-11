"""The 3 A.M. Refactor Commit Message — entry program.

Writes one commit-message sentence (156 characters) to /output/entry.txt.
No network, no secrets, no files outside the repository.
"""
import os

LINE = (
    "refactor: gave all 214 variables honest names; the codebase now "
    "reads like a confession, and three functions turned out to be one "
    "function in a trench coat."
)


def get_line():
    # Cheerful, certain, slightly alarming: honest names turn the codebase
    # into a confession, and the twist is three functions were one all
    # along. No banned cliches (no session expired, no standup lie, no
    # tests, no deploy note, no apology). Gate: 1-160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
