#!/usr/bin/env python3
"""Just One More Dependency

Writes the entry text (<= 200 chars) to /output/entry.txt.
"""
import os

TEXT = "One more dependency won't hurt, said the AI agent, adding a package whose only job is apologizing for the other 300."
CAP = 200

# Revision guard: no padding, so the judge reads exactly the entry text.
assert TEXT.strip() == TEXT, "no padding around the text"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
