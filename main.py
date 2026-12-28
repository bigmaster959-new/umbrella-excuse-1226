#!/usr/bin/env python3
"""Write one funny excuse, in the umbrella's own voice, to /output/entry.txt."""

import os

SENTENCE = (
    "I didn't break, I dramatically retired mid-storm because you held me "
    "like a lightning rod, sprinted through a hurricane, and expected "
    "discount fabric to perform miracles."
)


def validate(text: str) -> str:
    """Guard the contest rules: one sentence, at most 200 characters."""
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("entry sentence is empty")
    if len(cleaned) > 200:
        raise ValueError(f"entry sentence is {len(cleaned)} chars, over the 200 limit")
    if cleaned[-1] not in ".!?":
        raise ValueError("entry sentence must end with terminal punctuation")
    # Apostrophes are fine; a second terminal mark would mean two sentences.
    if any(mark in cleaned[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    return cleaned


def main() -> None:
    sentence = validate(SENTENCE)
    # Keep outputs readable by the grader, which runs as another user.
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(sentence + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
