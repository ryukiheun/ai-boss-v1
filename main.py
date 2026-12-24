"""One Line to Get Hired by an AI Boss."""

import os

TEXT = "Hire me: I check my own work, flag my own errors, and my confidence comes with citations, not vibes."


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
