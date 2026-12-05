"""Your Job in 2027: The Sharpest Line.

Writes one line (a prediction about what AI does to a specific job by
2027) to /output/entry.txt. Python stdlib only, no network, deterministic.
"""

import os

LINE = (
    "By 2027 AI foots the trial balance and ticks every sample, "
    "leaving junior auditors to beg clients for the PBC list until 2am."
)


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only whitespace, in a single line. Fail loudly
    # instead of writing an entry the gate would refuse.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
