"""Entry for the works-on-my-machine one-liner bounty.

The selected line is kept as a single constant so the exact text that
was scored in VARIANTS.md is the exact text written to the output
file.  The program validates the line, writes it without a trailing
newline, and prints it for local verification.
"""

from pathlib import Path

LIMIT = 280
LINE = "Honest answer: it works on my machine because I am the machine — I've been quietly live-patching it from memory mid-run and calling that \"the program.\""


def validate(line: str) -> str:
    """Return the line unchanged after checking every hard rule."""
    if not line:
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry line must not have outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    return line


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, falling back to output/."""
    errors = []
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError as exc:
            errors.append(f"{target}: {exc}")
    raise OSError("could not write entry; " + "; ".join(errors))


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()

# Selection notes (full scoring table lives in VARIANTS.md):
# The brief rewards a one-line answer that is funny on first read,
# specific rather than generic, and honest about the classic
# "works on my machine" deflection instead of repeating it.
# Rubric used for every variant: hook in the first clause,
# a concrete mechanism for the joke, a twist that reframes the
# setup, voice that sounds like a real engineer confessing,
# and a clean ending that lands without needing explanation.
# The winning variant opens with a confession ("Honest answer"),
# then escalates: the speaker is not running the program at all,
# they ARE the machine, live-patching from memory mid-run.
# That mechanism is visual, slightly alarming, and instantly
# understood by anyone who has debugged environment drift.
# Calling the performance "the program" in quotes gives the
# final beat a dry, self-aware punchline instead of a shrug.
# Weaker variants relied on missing dependencies, Docker, or
# "your machine is cursed" jokes that many entrants would use.
# This line stays well under the 280-character guard, needs no
# setup, and the em-dash pause carries the comic timing.
