"""One Image: Rain Starts the Second the Laundry Goes Out.

Copies the bundled entry.png (1024x1024) to entry.png in
$MAKEFUN_OUTPUT_DIR (falling back to /output), leaves it readable by
every user for the grader, then verifies the copy byte for byte.
"""

import hashlib
import os
import shutil
import stat
from pathlib import Path

HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    source = HERE / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    dest = output_dir / "entry.png"
    shutil.copyfile(source, dest)
    dest.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    assert digest(dest) == digest(source), "copied entry.png differs from source"
    header = dest.read_bytes()[:8]
    assert header == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert dest.stat().st_size <= 1024 * 1024, "entry.png exceeds 1 MiB"
    width = int.from_bytes(dest.read_bytes()[16:20], "big")
    height = int.from_bytes(dest.read_bytes()[20:24], "big")
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"
    print(f"entry.png {width}x{height} {dest.stat().st_size} bytes sha256 {digest(dest)}")


if __name__ == "__main__":
    main()
