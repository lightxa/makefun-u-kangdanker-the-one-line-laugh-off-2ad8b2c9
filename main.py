"""The One-Line Laugh-Off entry.

Writes a single original one-liner to /output/entry.txt.

The line: one concrete absurd image (a parrot that learned the
four most dreaded words in a relationship), delivered deadpan,
with the twist landing in the last words. No stock pun, no setup
outside itself, short enough to read in a breath.
"""

import os

ENTRY = (
    "I taught my parrot to say 'we need to talk', "
    "and now my marriage is a hostage negotiation with a bird."
)


def main() -> None:
    """Write the entry, enforcing the competition gate locally.

    Gate: /output/entry.txt must be UTF-8 text of 1 to 200
    characters, not only whitespace, and a single line.
    """
    text = ENTRY.strip()
    if not text or text != text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, over the 200 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # fail loudly if the text is not valid UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
