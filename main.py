"""Entry for the make.fun bounty "One Line, Real Pain: Deploying on a Friday".

Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = (
    "We deployed on Friday so the bug could have the weekend to itself; "
    "by Monday it had a family and a mortgage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
