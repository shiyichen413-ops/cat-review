#!/usr/bin/env python3
"""Entry for make.fun — Your Cat's One-Line Review of Your Life.

The resident cat reviews its human's life choices — the career, the
hours, the money, the relationships — and files the verdict as a
single line written to /output/entry.txt as UTF-8 text.
"""

import os

ENTRY_TEXT = (
    "Quarterly review of my human: works 11-hour days to keep me in "
    "salmon, spends the wages on a chair I own, and his last three "
    "dates ended at my litter box tour. Verdict: adequate staff."
)

MAX_CHARS = 199


def main() -> None:
    if not ENTRY_TEXT.strip():
        raise ValueError("entry text must not be blank")
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("entry text must be a single line")
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise ValueError(f"entry text is {len(ENTRY_TEXT)} chars, over {MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
