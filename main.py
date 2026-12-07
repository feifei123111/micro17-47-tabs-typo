"""47 Tabs, One Typo — entry program for a make.fun micro contest.

Running this writes the single entry line into entry.txt under the
directory named by MAKEFUN_OUTPUT_DIR (default /output). It relies only
on the standard library and always produces the same bytes.
"""

import os

ENTRY = "I didn't open 47 tabs — I opened one tab 47 times, because the first 46 didn't say what I wanted to hear."
MAX_CHARS = 200


def output_file():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check_entry():
    assert len(ENTRY) <= MAX_CHARS, f"over the limit: {len(ENTRY)} chars"
    assert ENTRY.count("\n") == 0, "the entry is a single line"


def main():
    check_entry()
    dest = output_file()
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"entry written to {dest} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
