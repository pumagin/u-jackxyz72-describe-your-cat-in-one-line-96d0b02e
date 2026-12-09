"""Describe Your Cat in One Line — entry program.

Writes exactly one line describing one specific cat to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR / ./out).
"""

import os
from pathlib import Path

ENTRY = (
    "My orange tabby Miso sleeps sixteen hours a day on my laptop, "
    "then at 3 a.m. shoves my water glass off the nightstand "
    "and sits there watching me mop it up."
)


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    repo_root = Path(__file__).resolve().parent
    if not raw:
        return repo_root / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return (repo_root / p).resolve()


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
