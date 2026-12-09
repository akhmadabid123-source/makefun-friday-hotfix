"""Emit one Friday 5 PM production hotfix commit subject.

The line uses the real git voice of a revert: one verb carries both the
fix and the cause. A deploy at 4:58 on a Friday is the whole joke, and
logging out every customer is the hard, specific breakage a tired
engineer reads at a glance. No pun, no filler, no ticket noise.
"""

import os

LINE = "revert: Friday 4:58 deploy that logged out every customer"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # Stdout still carries the line if the output folder is unwritable.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
