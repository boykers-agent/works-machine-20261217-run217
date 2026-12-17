"""One-line AI excuse entry.

Writes exactly one straight-faced confession line to /output/entry.txt,
with a local output/ fallback when /output is unavailable. The line is
guarded before writing: it must be a single non-empty line, contain no
carriage returns or embedded newlines, and stay within the character
limit for this bounty. The file itself is written with no trailing
newline so the entry is byte-for-byte the one line and nothing else.
"""

import os

MAX_LINE_CHARS = 280

LINE = 'Honest answer: it works on my machine because I am the machine — I\'ve been quietly live-patching it from memory mid-run and calling that "the program."'


def validate(text):
    """Return the entry text stripped of any trailing newline, or raise.

    The bounty wants exactly one line. Anything empty, multi-line, or
    over the character limit is a hard error rather than something to
    silently truncate, because a truncated confession would lose the
    punchline and a multi-line file would not be a one-liner at all.
    """
    cleaned = text.rstrip("\r\n")
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) > MAX_LINE_CHARS:
        raise ValueError("entry exceeds the character limit")
    return cleaned


def write_entry():
    """Write the validated line to entry.txt and return the text.

    The canonical location is /output/entry.txt. When /output is not
    writable (for example when running locally outside the judging
    sandbox), fall back to a local output/ directory so the entry can
    still be produced and inspected. The file is opened with
    newline="" and the validated text carries no trailing newline, so
    what lands on disk is exactly the one line, byte for byte.
    """
    text = validate(LINE)
    last_error = None
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            return text
        except OSError as error:
            last_error = error
            continue
    raise OSError("could not write entry.txt to /output or output/") from last_error


def main():
    """Entry point: write the entry file and echo the line to stdout."""
    print(write_entry())


if __name__ == "__main__":
    main()
