#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single deadpan one-star review of planet Earth, as filed by a
disappointed alien tourist, to the output path resolved by
pick_output_path(). Stdlib only; no third-party imports.
"""

import os
import sys

COMPLAINT = (
    "The locals call sitting motionless in a metal box for three hours "
    "a holiday, and they do it voluntarily, twice a day, for decades."
)

VERDICT = "One star; would not recommend."

MAX_CHARS = 250
MAX_SENTENCES = 2


def build_review() -> str:
    """Assemble the entry: one vivid complaint, then the review verdict."""
    return f"{COMPLAINT} {VERDICT}"


def pick_output_path() -> str:
    """Pick where entry.txt goes, in priority order.

    1. ENTRY_OUT (a file path, or a directory -> <dir>/entry.txt)
    2. MAKEFUN_OUTPUT_DIR (a directory -> <dir>/entry.txt)
    3. /output/entry.txt
    4. ./entry.txt in the current working directory (last resort)
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def check_entry(text: str) -> str:
    """Return the entry or raise ValueError if it cannot pass the gate.

    The gate wants UTF-8 text of 1 to 250 characters, at most two
    sentences, on a single line, so each rule is checked here rather
    than silently shipped.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry is empty or only whitespace")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} characters, over the {MAX_CHARS} limit"
        )
    sentences = [s for s in cleaned.split(".") if s.strip()]
    if len(sentences) > MAX_SENTENCES:
        raise ValueError(
            f"entry has {len(sentences)} sentences, over the "
            f"{MAX_SENTENCES} limit"
        )
    cleaned.encode("utf-8")  # raises if not valid UTF-8 text
    return cleaned


def main() -> int:
    try:
        text = check_entry(build_review())
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = pick_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
