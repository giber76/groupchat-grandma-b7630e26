"""The One Reply That Ends Any Group-Chat Argument entry.

Fourteen words, deadpan referee voice. The screenshot raises the
stakes, then the penalty for replying next is the one punishment
every family chat fears: explaining the thread to Grandma at
Christmas. Anyone who types after this loses, so nobody does.
Revision pass: kept the line, tightened the checks below.
"""

import os

LINE = (
    "Screenshot taken. Whoever replies next is explaining "
    "this thread to Grandma at Christmas."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE.endswith("Christmas."), LINE
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
