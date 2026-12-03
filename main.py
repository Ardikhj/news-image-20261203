import os
import shutil
import sys

MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as handle:
        magic = handle.read(8)
    if magic != PNG_MAGIC:
        sys.exit("entry.png is not a PNG file")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        sys.exit(f"entry.png is {size} bytes, over the 1 MiB limit")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    with open(dst, "rb") as handle:
        written_magic = handle.read(8)
    if written_magic != PNG_MAGIC or os.path.getsize(dst) != size:
        sys.exit("written entry.png failed verification")
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
