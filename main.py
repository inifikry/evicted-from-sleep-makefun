"""One-line alarm clock review entry.

Writes the review to /output/entry.txt (107 characters, within the
1-140 character gate). The line was picked by a pairwise proxy-judge
tournament among 20 candidates.
"""

import os

LINE = (
    "It doesn't wake me up; it evicts me from sleep, "
    "then charges nine minutes' rent every time I crawl back in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
