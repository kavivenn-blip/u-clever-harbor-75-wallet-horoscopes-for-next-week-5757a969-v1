"""Wallet Horoscopes for Next Week — V1.

Writes one line, at most 20 words, forecasting the week ahead for a
crypto wallet in horoscope form, to /output/entry.txt (UTF-8, no trailing
newline). Stdlib only; no network access at runtime.
"""

import os

LINE = (
    # 113 code points, 20 words — inside the gate (1-140 code points, <=20 words).
    "Sunday you swear off price checks; Monday your wallet files "
    "a missing-person report \u2014 and pays the search in gas."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Gate G1: mode keluaran harus 0644 terlepas dari umask harness.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
