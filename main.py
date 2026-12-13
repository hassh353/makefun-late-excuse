#!/usr/bin/env python3
"""Write one funny excuse for being late to the required output file."""

import os

ENTRY = (
    "Sorry I'm late — a raccoon stole my apartment keys and would only "
    "return them after I negotiated a sandwich settlement."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
