# Entry for "The Microwave's Best Excuse"
# (make.fun bounty u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
#
# Writes the microwave's one-line excuse — it stopped heating the food
# but kept spinning — to $MAKEFUN_OUTPUT_DIR/entry.txt, or
# /output/entry.txt when the variable is unset. Python 3.13, standard
# library only, no network, no input files.

import os
import sys

ENTRY = (
    "I spun the whole time, so I did my part \u2014 the heating element "
    "called in sick and nobody told me I had to cover its shift."
)


def main() -> int:
    if "--help" in sys.argv:
        print("Usage: python3 main.py [--help]")
        print(
            "Writes the microwave's one-line excuse to "
            "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
        )
        return 0

    # The brief's gate: the entry line must be 1-280 characters. Fail
    # loudly instead of silently writing an entry that cannot pass.
    if not 1 <= len(ENTRY) <= 280:
        print(
            f"error: entry line must be 1-280 characters, got {len(ENTRY)}",
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("error: entry line must not be only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
