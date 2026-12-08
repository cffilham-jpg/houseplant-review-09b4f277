import hashlib
import os
import tempfile
from pathlib import Path

LINE = "You water the idea of me, not me."
CHAR_LIMIT = 199


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    assert "\r" not in text
    assert "\n" not in text
    assert 1 <= len(text) <= CHAR_LIMIT
    assert text == text.strip()
    assert text == LINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / "entry.txt"
        output_path.write_bytes(LINE.encode("utf-8"))
    except PermissionError:
        if output_dir != Path("/output"):
            raise
        output_dir = Path("out")
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            output_path = output_dir / "entry.txt"
            output_path.write_bytes(LINE.encode("utf-8"))
        except PermissionError:
            output_dir = Path(tempfile.mkdtemp(prefix="houseplant-review-", dir="/tmp"))
            output_path = output_dir / "entry.txt"
            output_path.write_bytes(LINE.encode("utf-8"))
        print(f"Default /output unavailable; fell back to {output_path}")
    validate(output_path)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
