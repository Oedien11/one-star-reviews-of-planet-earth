"""One-star review of Planet Earth.

Writes a single plain-text line (1-159 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
"""

import os

REVIEW = (
    "One star. Beautiful planet, terrible management: they flooded "
    "the basement, torched the attic, and still charge rent for breathing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
