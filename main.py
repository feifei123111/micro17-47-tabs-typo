"""47 Tabs, One Typo — make.fun micro contest entry.

Writes the single entry line (<=200 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as fallback). Pure stdlib, deterministic.
"""

import os

ENTRY = "I didn't open 47 tabs — I opened one tab 47 times, because the first 46 didn't say what I wanted to hear."


def target_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} chars"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    path = target_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
