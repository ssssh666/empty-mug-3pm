"""One text: an empty mug at 3 PM begging for a refill."""

import os

LINE = "It's 3 PM and I'm still empty. You filled me at 9, abandoned me by 10, and now the spreadsheet is winning. Refill me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
