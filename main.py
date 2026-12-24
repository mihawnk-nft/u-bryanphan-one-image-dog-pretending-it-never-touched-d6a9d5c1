"""One Image: Dog Pretending It Never Touched the Sofa Cushion.

Copies the bundled artwork (art.png, 1024x1024) to /output/entry.png.
Pure stdlib.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "art.png")
    # Guard: refuse to ship anything that is not a whole PNG under the 1 MiB cap.
    with open(src, "rb") as fh:
        data = fh.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "art.png is not a PNG"
    assert len(data) <= 1_048_576, "art.png exceeds 1 MiB gate cap"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
