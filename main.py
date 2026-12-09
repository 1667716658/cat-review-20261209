"""Write the cat's one-line review of its human's life choices."""

import os
from pathlib import Path

ENTRY = (
    "Two stars: chose a job that pays in stress, a partner who steals my "
    "side of the bed, and a glowing rectangle over cans—yet this warm, "
    "badly trained human is still my favourite furniture."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199 or "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError(f"entry must be one trimmed line of 1-199 characters, got {len(ENTRY)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
