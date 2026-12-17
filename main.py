#!/usr/bin/env python3
"""Just One More Dependency

Writes one line (<= 200 chars) to /output/entry.txt: the excuse an AI
agent gives for needing just one more dependency.
"""
import os

TEXT = (
    "One more dependency won't hurt, said the AI agent, adding a "
    "package whose only job is apologizing for the other 300."
)
CAP = 200

# Revision guard: one unpadded line only, so the judge reads exactly
# the excuse and nothing around it.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
