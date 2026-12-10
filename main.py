#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one horror story for developers (one sentence, 1-200 characters)
to /output/entry.txt. The gate is enforced before writing: the story
must be non-blank, a single sentence, and 1-200 characters long.
"""

import os
import re

STORY = (
    "On Friday night I deployed the hotfix, the tests went green, and "
    "then the migration dropped the production users table, and the last "
    "backup was dated before the company even existed."
)


def validate(text):
    """Enforce the gate: 1-200 chars, non-blank, exactly one sentence."""
    if not text or not text.strip():
        raise ValueError("story must not be blank")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"story is {len(text)} chars, must be 1-200")
    # One sentence: exactly one terminal punctuation mark, at the end.
    if len(re.findall(r"[.!?]", text)) != 1 or not text.rstrip().endswith("."):
        raise ValueError("story must be exactly one sentence")
    return text


def main():
    story = validate(STORY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
