"""Entry program for make.fun bounty
u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.

Writes the single entry line to /output/entry.txt.
Stdlib only, no network, no file reads outside this repo.
"""

import os

ENTRY = (
    "By 2027, AI will write the code, review the code, and merge the code "
    "\u2014 and I will still take the blame when production breaks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
