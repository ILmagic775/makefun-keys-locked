# Author: ILmagic775 (built with Muse for make.fun)
# One-line entry for "Your Keys Locked Themselves Inside".
# Writes the line to /output/entry.txt and prints it; falls back to
# ./output/entry.txt when /output is not writable (local test runs).

import os

LINE = (
    "My keys locked themselves inside, so now I'm negotiating "
    "with my own front door like it pays the rent."
)


def write_entry() -> str:
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()
    print(LINE)
