# AI stocks vs Bitcoin: one line, one year out. (revised)
# Entry: AI stocks benefit across scenarios, while Bitcoin depends on the good ones.
from pathlib import Path


def main():
    fragments = [
        "AI stocks win ",
        "the year: chips ",
        "get paid in every ",
        "scenario, Bitcoin ",
        "only in the good ",
        "ones — own the ",
        "toll booth, not ",
        "the traffic.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 180, len(text)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
