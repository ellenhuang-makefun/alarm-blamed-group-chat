"""Alarm clock excuse note: signed, ignored, blamed in the group chat.

Prints the entry and writes it to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

ENTRY_PARTS = [
    "Signed, the alarm he set for 6:45, ",
    "ignored at 6:54, ",
    "and blamed at 9:02 in the group chat.",
]
ENTRY = "".join(ENTRY_PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    path = write_entry(output_dir())
    assert os.path.getsize(path) == len(ENTRY.encode("utf-8"))
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
