#!/usr/bin/env python3
"""Entry for One Line 2027: The Bold Bitcoin and AI Call (u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f).

Writes one line (max 200 characters) for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """By 2027 the boldest call is boring: an AI agent manages the BTC dollar-cost average, and the biggest risk left is it haggles over fees."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
