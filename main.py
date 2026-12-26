"""Two Drops Left: The Passive-Aggressive Coffee Machine Note — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "Thanks to whoever left two drops: I've framed them as a tasting "
    "flight and will be charging admission at the machine."
)


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print("☕ " + LINE)


if __name__ == "__main__":
    main()
