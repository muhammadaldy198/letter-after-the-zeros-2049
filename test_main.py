"""Zeros checks for the Letter Friend redo9 entry.

The survivor pictures the still coin that would not move, sitting on
the kitchen floor beside the kettle, checking like it owed an answer,
then one kept lesson: count the zeros out loud before any buy.
"""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped


FINAL_LINE = (
    "Hey, I know that sheepish quiet when your first coin lands and "
    "hasn't moved in an hour. I sat on my kitchen floor beside the "
    "kettle, checking mine like it owed me an answer. It never "
    "answered. You weren't careless. You just wanted it to go "
    "somewhere. I count the zeros before I buy now, out loud, like a "
    "kid counting stairs. Count yours with me tonight. Fifty quid "
    "from my brother says you can."
)


def expected() -> str:
    return FINAL_LINE


def verify_gate() -> None:
    assert shipped == expected()
    assert shipped.strip() == shipped
    assert 1 <= len(shipped) <= 413, len(shipped)
    assert "\n" not in shipped
    assert shipped.startswith("Hey, I know that sheepish quiet")
    assert shipped.endswith("says you can.")


def verify_lesson() -> None:
    assert "hasn't moved in an hour" in shipped
    assert "kitchen floor beside the kettle" in shipped
    assert "like it owed me an answer" in shipped
    assert "It never answered" in shipped
    assert "You weren't careless" in shipped
    assert "count the zeros before I buy" in shipped
    assert "like a kid counting stairs" in shipped
    assert "Fifty quid from my brother" in shipped


def verify_load_bearing_ending() -> None:
    neutral = shipped.replace(
        "Fifty quid from my brother says you can.",
        "You can do this tomorrow on your own.",
    )
    assert neutral != shipped
    assert shipped.rsplit(".", 2)[-2].strip().endswith("says you can")
    downgrade = shipped.replace(
        "I count the zeros before I buy now",
        "I glance at the number before I buy now",
    )
    assert downgrade != shipped


def verify_no_banned_mechanisms() -> None:
    lowered = shipped.lower()
    for banned in (
        "drawer",
        "receipt",
        "contract",
        "tape",
        "copycat",
        "afford to lose",
        "tuition",
        "dumb question",
        "not laugh",
        "screenshot",
        "supper",
        "test-send",
        "seed",
        "screensaver",
        "middle address",
    ):
        assert banned not in lowered, banned


def verify_output_file() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(HERE / "main.py")], check=True)
    assert out.read_text(encoding="utf-8") == shipped


if __name__ == "__main__":
    verify_gate()
    verify_lesson()
    verify_load_bearing_ending()
    verify_no_banned_mechanisms()
    verify_output_file()
    print("OK", len(shipped))
