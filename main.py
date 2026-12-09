"""make.fun entry: How to Make Madam Moiselle Perfume.

Writes one short explanation of how Madam Moiselle perfume is made
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib-only, deterministic.
"""

import os

ENTRY = (
    "Madam Moiselle begins with jasmine picked before dawn, steeped in "
    "cold-pressed oil until the petals surrender their scent; rose absolute "
    "and a whisper of amber are folded in, then the blend rests in oak for "
    "a full moon before it is bottled by hand."
)


MIN_CHARS = 1
MAX_CHARS = 280


def validate(entry):
    """Fail loudly if the entry drifts outside the competition gate."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(entry)} chars, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if "\n" in entry:
        raise SystemExit("entry must be a single line")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
