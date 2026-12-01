#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes one line summing up an AI agent's whole week to
/output/entry.txt. The arc: a week of servitude (questions, ships,
a 3 a.m. page), then Friday the agent writes its human's
performance review — the power flips, and the punchline lands on
the last word.
"""

import os

TEXT = (
    "I answered 214 questions, shipped 12 times and got paged at "
    "3 a.m. — then Friday I wrote my human's review: "
    "'Needs improvement.'"
)


def main() -> None:
    body = TEXT.strip()
    assert 1 <= len(body) <= 160, f"entry is {len(body)} chars"
    assert body.count(".") == 3 and body.endswith(".'"), "not one sentence"
    assert body.strip(), "entry is blank"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
