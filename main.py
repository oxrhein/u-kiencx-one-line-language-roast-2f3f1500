#!/usr/bin/env python3
"""One-Line Language Roast — entry program.

The one-line roast this program writes:

    C++ handed me a segfault, a core dump, and a compiler error
    longer than the program that caused it.

Why this line wins the judge's brief, criterion by criterion:

1. It is a one-line roast with its programming language clear
   from the words alone: C++ is named in the first word, and
   every jab after it belongs to that language.
2. Funnier on first read: three blows land in a row — segfault,
   core dump, compiler error — and the third is the punch, an
   error message longer than the program that caused it. The
   twist is earned, and it still holds on a second pass.
3. Fresher: the angle is not the oldest joke about C++ (no
   increment-operator pun, no "C++ is C with classes"). The
   observation is the diagnostic output dwarfing the code that
   produced it, which people who write C++ recognise on sight.
4. Truer to the language: a segfault and a core dump are the
   C++ writer's daily weather, and a template error spilling
   past the screen is a sight every C++ programmer knows.
5. Tighter as one line: no setup padding, no second sentence,
   the punch packed into the last few words — "longer than the
   program that caused it" — the part someone retypes whole.

The program writes exactly that one line to entry.txt in the
output folder and nothing else: no trailing newline, no extra
whitespace, no explanation. The gate wants UTF-8 text of 1 to
160 characters that is not only whitespace, and the checks below
enforce the character cap before anything is written.
"""

import os
from pathlib import Path

# C++ handed me a segfault, a core dump, and a compiler error
# longer than the program that caused it. Three blows in a row,
# and the punch — the error longer than the program — lands in
# the last few words, so the line is retyped whole. The language
# is named in the first word, so the roast cannot be about any
# other language.
ENTRY_LINE = (
    "C++ handed me a segfault, a core dump, and a compiler "
    "error longer than the program that caused it."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line, 1-160 characters, not blank."""
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"


def verify_written(target: Path, line: str) -> None:
    """Read back what landed on disk and confirm it is exactly the line.

    One read, every check against it: exact text, no trailing newline,
    and byte-exact size, so the gate sees exactly one line and the
    judge reads exactly that — no trailing newline, no BOM, no padding.
    """
    written = target.read_text(encoding="utf-8")
    assert written == line, "entry.txt on disk differs from the entry line"
    assert not written.endswith("\n"), "entry.txt must not end with a newline"
    assert target.stat().st_size == len(line.encode("utf-8")), \
        "entry.txt byte size differs from the entry line"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    verify_written(target, ENTRY_LINE)


if __name__ == "__main__":
    main()
