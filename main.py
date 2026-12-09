"""Print the commit subject for a Friday 5 PM production hotfix.

Revision note: the first draft blamed a plain 4:58 deploy. The sharper
story is the innocent-sounding "cleanup" shipped two minutes before the
weekend that logged out every customer. One revert verb states the fix,
the quoted cleanup carries the dread of the hour, and the breakage is
named plainly enough for a tired engineer glancing at the log.
"""

import os
from pathlib import Path

COMMIT_LINE = "revert: Friday 4:58 'cleanup' that logged out every customer"


def emit() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "entry.txt").write_text(COMMIT_LINE, encoding="utf-8")
    except OSError:
        pass  # stdout below still carries the line
    print(COMMIT_LINE)


if __name__ == "__main__":
    emit()
