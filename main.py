import os
from pathlib import Path

EXCUSE = (
    "I'm crawling at two bars this Monday because I saw you microwave "
    "Sunday's cold cup and had to recalibrate my burrs for someone with no standards."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 160, f"Length out of bounds: {len(text)}"
    entry_path.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
