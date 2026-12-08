#!/usr/bin/env python3
"""Write the one-line growth hook to /output/entry.txt."""

import os

ENTRY = "You already build things for free — enter a make.fun bounty instead: free to join, scored in the open, winners paid in USDC."
OUTPUT_PATH = "/output/entry.txt"

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space. Fail loudly here rather than at grading.
assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, outside the 1-160 gate"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content mismatch"
    print(f"entry.txt written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
