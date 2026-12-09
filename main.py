"""Write one short office-life joke to /output/entry.txt."""

from pathlib import Path

# Revised: dropped the stock meeting/email line for a fresher, tighter twist.
ENTRY = (
    "Our quick sync now has a pre-read, a follow-up, and a meeting "
    "about why nobody read the pre-read."
)


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
