"""One line of comedy about Wi-Fi passwords.

Reads the joke from joke.txt, checks it is a single line about Wi-Fi
passwords of 1-140 characters (the competition gate), and writes it to
/output/entry.txt.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(BASE, "joke.txt")
DEST = "/output/entry.txt"
LIMIT = 140


def read_joke():
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def validate(joke):
    problems = []
    if "\n" in joke:
        problems.append("must be one line")
    if not 1 <= len(joke) <= LIMIT:
        problems.append(f"is {len(joke)} chars, limit is {LIMIT}")
    if "wi-fi" not in joke.lower() and "wifi" not in joke.lower():
        problems.append("must be about Wi-Fi")
    if "password" not in joke.lower():
        problems.append("must mention the password")
    if joke.count("'") < 2:
        problems.append("should quote the password itself")
    return problems


def main():
    joke = read_joke()
    problems = validate(joke)
    if problems:
        sys.exit("joke " + "; ".join(problems))
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(joke)
    print(f"wrote {len(joke)} chars to {DEST}")


if __name__ == "__main__":
    main()
