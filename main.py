#!/usr/bin/env python3
"""Last Slice, One Line — writes the entry line to /output/entry.txt."""

import os

# Gate: entry.txt must be 1-140 characters UTF-8. This line is 119.
LINE = "They said 'save the last slice for later' — later came, opened the fridge, looked at me, and ordered a whole new pizza."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
