# SPDX-License-Identifier: MIT
"""Write the Letter Friend redo9 entry to /output/entry.txt.

One short warm letter: the still coin that would not move, sitting on
the kitchen floor beside the kettle, then one kept lesson of counting
the zeros out loud before any buy.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Hey, I know that sheepish quiet when your first coin lands and hasn't moved in an hour. I sat on my kitchen floor beside the kettle, checking mine like it owed me an answer. It never answered. You weren't careless. You just wanted it to go somewhere. I count the zeros before I buy now, out loud, like a kid counting stairs. Count yours with me tonight. Fifty quid from my brother says you can."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
