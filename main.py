"""Lazy one-liner entry for make.fun.

The program holds a single joke about laziness and writes it, exactly
as written, to entry.txt inside the output directory the harness hands
it. Nothing is fetched, nothing is random, and nothing else is written,
so two runs on the same machine produce the same file byte for byte.
"""

import os
import sys

# The one-liner this entry submits. It is a joke about laziness: the
# speaker wants to level up their laziness, then gives up on the very
# stairs that would take them there.
JOKE = "I tried to take my laziness to the next level, but the stairs were too much effort."


def output_dir() -> str:
    """Pick where the entry file goes.

    The grader hands the program a directory through MAKEFUN_OUTPUT_DIR;
    when that is absent (a local dry run) the standard /output path is
    used, and a plain ./output folder is the last resort so the program
    still works on a plain laptop.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def check_line(line: str) -> None:
    """Guard the gate before the file is written.

    The competition only accepts a single line of 1 to 200 characters
    that is not just white space, so the program refuses to write
    anything that breaks that rule and says so on stderr instead.
    """
    stripped = line.strip()
    if not stripped:
        raise ValueError("the joke line is empty")
    if len(line) != len(stripped) or "\n" in line or "\r" in line:
        raise ValueError("the joke must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"the joke is {len(line)} characters, over the 200 limit")


def main() -> int:
    check_line(JOKE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
