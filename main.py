"""Write one unrepentant cat excuse to entry.txt.

Joke construction: the cat offers no apology and no physics lecture.
Instead it treats the broken mug as the last holdout in a household
hierarchy it clearly believes it runs. The concrete object (your
favorite mug) sets up a domestic scene, and the final word -- flinch --
reframes the knock as discipline rather than an accident, which is
exactly how a cat who is not sorry would explain it.
"""

import os
from pathlib import Path

LINE = (
    "I pushed your favorite mug off because it was the only thing "
    "in this house that hadn't learned to flinch yet."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert LINE.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
