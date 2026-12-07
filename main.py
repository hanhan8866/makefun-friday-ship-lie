"""The Friday Ship Lie-Off — the lie you tell yourself before Friday deploys.

The program below prints the entry line into /output/entry.txt after making
sure it still fits the bounty gate of at most 140 characters. No trailing
newline is added, so the file holds exactly the characters the judge counts.
"""

import os

FRIDAY_LIE = (
    "I called it 'just a quick Friday ship'; the rollback is still "
    "running on Monday morning."
)

lie_length = len(FRIDAY_LIE)
if lie_length == 0 or lie_length > 140:
    raise SystemExit(f"lie is {lie_length} characters; gate is 1-140")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(FRIDAY_LIE)
