import os
from pathlib import Path

EXCUSE = (
    "I'm crawling at two bars this Monday because I saw you microwave "
    "Sunday's cold cup and had to recalibrate my burrs for someone with no standards."
)


MAX_CHARS = 160


def validate_line(raw: str) -> str:
    """Normalize and enforce the single-line 1..160 char gate."""
    text = " ".join(raw.split())
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Output must be 1..{MAX_CHARS} chars, got {len(text)}")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    text = validate_line(EXCUSE)
    payload = text.encode("utf-8")
    entry_path.write_bytes(payload)


if __name__ == "__main__":
    main()
