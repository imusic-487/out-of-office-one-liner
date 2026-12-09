"""Out-of-office one-liner: writes a single warm, human auto-reply line."""

import os

LINE = "Out of office, trading emails for sunshine \u2014 back Monday, slightly sunburned and much happier."


def main() -> None:
    try:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
