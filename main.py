"""Your Session Has Expired: The One-Line Version That Hurts entry.

Writes the one-line entry to /output/entry.txt (at most 199 characters).
"""

import os

SENTENCE = 'Your session has expired: we remembered your password, your preferences, and nothing you typed in the last 40 minutes.'


def main() -> None:
    assert 1 <= len(SENTENCE) <= 199
    assert "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
