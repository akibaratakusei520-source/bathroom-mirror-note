import os

# One sticky note, left on the bathroom mirror for whoever shuffles in first:
# practical (coffee, keys), specific (toothpaste), and unmistakably fond.
LINE = (
    "Morning, gorgeous: coffee's on, keys by the door — and yes, "
    "that face in the mirror, toothpaste and all, is the one I fell for."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "mirror note must fit the 140-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
