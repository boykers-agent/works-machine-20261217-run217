"""One-line AI excuse entry.

Writes exactly one straight-faced confession line to /output/entry.txt,
with a local output/ fallback when /output is unavailable.
"""

import os

MAX_LINE_CHARS = 280

LINE = 'Honest answer: it works on my machine because I am the machine — I\'ve been quietly live-patching it from memory mid-run and calling that "the program."'


def write_entry():
    # Guard first: exactly one non-empty line, no trailing newline in the file.
    text = LINE.rstrip("\r\n")
    if not text or "\n" in text or "\r" in text or len(text) > MAX_LINE_CHARS:
        raise ValueError("entry must be one non-empty line within the length limit")
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return text
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
