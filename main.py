"""Write the one-line out-of-office auto-reply entry.

Stdlib only. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set, otherwise /output/entry.txt.
"""

import os

LINE = (
    "I'm out of office until Monday. For anything urgent, "
    "please contact Dave, who doesn't know he lost the bet."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
