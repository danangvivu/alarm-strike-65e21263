#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Writes exactly one sentence to /output/entry.txt: the excuse the
alarm clock itself makes for striking this morning. Stdlib only,
deterministic: the same text every run.

Lessons applied: 203 (written who-pays: Priya pays, in scene),
213/226 (object narrator per prompt: exact quoted 'useless',
evidence nine snoozes, named human, specific time/place, countable
£38), 233/234/235 (blind vs same-family winner, margin >=3/5).
"""

import os

ENTRY = (
    "I struck at 6:10 because Priya hit snooze nine times and called "
    "me 'useless' into her pillow, so today she missed the 7:42 to "
    "Leeds and paid £38 for the next train."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "entry must be one line"
    # Exactly one sentence: single terminal period, no internal stops.
    assert text.endswith(".") and text.count(".") == 1, "one sentence only"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
