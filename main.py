"""Proud Cat, Obvious Crime Scene - wordless picture entry.

Writes the finished illustration to /output/entry.png for the judge.
The image itself was generated and inspected in this build session;
this program is the delivery mechanism the harness runs.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
OUTPUT = Path("/output/entry.png")


MAX_BYTES = 1_048_576  # gate cap: 1 MiB, at most 1024x1024


def main() -> None:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry image too large: {len(data)} > {MAX_BYTES}")
    if data[:2] != b"\xff\xd8":  # JPEG magic; gate accepts PNG or JPEG
        raise SystemExit("entry image is not a JPEG")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
