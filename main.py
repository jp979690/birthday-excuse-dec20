#!/usr/bin/env python3
"""One line: an excuse for forgetting a birthday, celebrated at 3 a.m."""
import os

TEXT = "I didn't forget your birthday; I celebrated it privately at 3 a.m. when I remembered, panicked, and wished you well to the ceiling."

assert len(TEXT) + 1 <= 200
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
