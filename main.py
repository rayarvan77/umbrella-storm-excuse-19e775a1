"""The umbrella files its resignation, effective immediately, mid-storm."""

from pathlib import Path

EXCUSE = (
    "I handled a hundred drizzles fine, but you aimed me into a sideways "
    "gust, sprinted through an ankle-deep puddle to your meeting, and "
    "expected overtime from a part-time umbrella."
)


def check_excuse(text: str) -> str:
    """One sentence, under the cap, no sneaky second punchline."""
    assert 1 <= len(text) <= 200, "excuse must fit in 200 characters"
    assert text.endswith("."), "the umbrella ends with a full stop"
    assert text.count(".") == 1, "exactly one sentence, no appeals"
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check_excuse(EXCUSE), encoding="utf-8")


if __name__ == "__main__":
    main()
