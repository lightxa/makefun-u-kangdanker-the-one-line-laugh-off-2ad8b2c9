"""One-line laugh-off entry: a parrot, a phrase, and a marriage held hostage.

The program has a single job. It takes one fixed joke line and writes it
to ``entry.txt`` inside the output folder the harness provides. Nothing
is fetched, nothing is random, and nothing changes between runs: the
same input line always produces the same file, byte for byte.
"""

import os
from pathlib import Path


# The joke itself, frozen exactly as entered. Do not edit the wording,
# the punctuation, or the spacing: the competition gate counts every
# character, and this line sits at 102 characters.
JOKE_LINE = (
    "I taught my parrot to say 'we need to talk', "
    "and now my marriage is a hostage negotiation with a bird."
)

# Competition gate for entry.txt: at least one character, at most two
# hundred. JOKE_LINE is 102 characters, comfortably inside the window.
GATE_LOWER = 1
GATE_UPPER = 200

DEFAULT_OUTPUT_FOLDER = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
OUTPUT_FILENAME = "entry.txt"


def _resolve_destination_folder() -> Path:
    """Pick where entry.txt goes.

    The harness may point us elsewhere through MAKEFUN_OUTPUT_DIR; when
    it does not, we fall back to the conventional /output folder.
    """
    chosen = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    if not chosen:
        chosen = DEFAULT_OUTPUT_FOLDER
    return Path(chosen)


def _check_gate(line: str) -> int:
    """Self-check the joke against the 1-200 character gate.

    Returns the measured length so the caller can report it, and
    raises ValueError if the line ever drifts outside the gate, picks
    up a control character, or carries stray surrounding whitespace
    that would silently change what the gate actually counts.
    """
    measured = len(line)
    if measured < GATE_LOWER or measured > GATE_UPPER:
        raise ValueError(
            f"entry is {measured} characters, "
            f"outside the {GATE_LOWER}-{GATE_UPPER} gate"
        )
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry contains a control character")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    return measured


def _render_payload(line: str) -> str:
    """Return the exact bytes to store.

    No trailing newline is added and nothing is reformatted, so the
    file holds precisely the joke line and nothing else. That keeps
    the output byte-identical on every run.
    """
    return line


def _prepare_folder(folder: Path) -> Path:
    """Create the output folder if needed and hand it back.

    Keeping folder creation apart from the write itself means a
    failure to create the folder is reported before any file is
    touched, and the write step below stays focused on one job.
    """
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def _persist(payload: str, folder: Path) -> Path:
    """Create the output folder if needed and write entry.txt."""
    _prepare_folder(folder)
    target = folder / OUTPUT_FILENAME
    target.write_text(payload, encoding="utf-8")
    return target


def _run() -> int:
    """Validate the joke, render it, write it, and report the result."""
    folder = _resolve_destination_folder()
    counted = _check_gate(JOKE_LINE)
    payload = _render_payload(JOKE_LINE)
    target = _persist(payload, folder)
    print(f"wrote {counted} characters to {target}")
    return 0


def main() -> int:
    """Program entry point, kept thin so the helpers do the work."""
    return _run()


if __name__ == "__main__":
    raise SystemExit(main())
