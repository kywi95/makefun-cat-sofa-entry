#!/usr/bin/env python3
"""Copy the single entry image to the output folder. Stdlib only."""
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        src = Path.cwd() / "entry.png"
    data = src.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a valid PNG")
    for target in (Path("/output/entry.png"), Path.cwd() / "output" / "entry.png"):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)
            print(f"Wrote {target} ({len(data)} bytes)")
            return
        except OSError:
            continue
    raise OSError("Could not write entry.png to /output or ./output")


if __name__ == "__main__":
    main()
