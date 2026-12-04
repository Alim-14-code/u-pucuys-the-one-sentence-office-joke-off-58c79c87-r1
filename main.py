"""Entry for The One-Sentence Office Joke-Off.

A tiny program: it drops one original office joke, a single sentence,
into /output/entry.txt for the pairwise comedy judge to read.
"""

import os

# The joke itself: open-plan "collaboration" teaches you a deskmate's
# divorce timeline, but never their last name.
ENTRY = "HR said our open-plan office 'fosters collaboration,' which is why I now know my deskmate's entire divorce timeline but not his last name."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote a {len(ENTRY)}-character office joke to /output/entry.txt")


if __name__ == "__main__":
    main()
