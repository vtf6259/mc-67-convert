import os
import shutil
from pathlib import Path
import tempfile

# Config
SOURCE_PATH = Path("67.png")  # path to source image
ROOT_DIR = Path(".")         # directory to search for .png files
RECURSIVE = True             # set False to only process ROOT_DIR, not subdirs
DRY_RUN = False              # set True to list files without modifying

if not SOURCE_PATH.is_file():
    raise SystemExit(f"Source file not found: {SOURCE_PATH!s}")

# read source bytes once
with SOURCE_PATH.open("rb") as f:
    src_bytes = f.read()

def iter_png_files(root: Path, recursive: bool):
    if recursive:
        yield from root.rglob("*.png")
    else:
        yield from root.glob("*.png")

for path in iter_png_files(ROOT_DIR, RECURSIVE):
    # skip the source file itself
    try:
        if path.resolve() == SOURCE_PATH.resolve():
            continue
    except Exception:
        # fallback if resolution fails; still skip exact name match
        if path == SOURCE_PATH:
            continue

    print("Replacing:", path)
    if DRY_RUN:
        continue

    # write to a temp file in the same directory then replace atomically
    dirpath = path.parent
    with tempfile.NamedTemporaryFile(dir=dirpath, delete=False) as tf:
        tf_name = Path(tf.name)
        tf.write(src_bytes)
        tf.flush()
        os.fsync(tf.fileno())
    # preserve original file permissions if possible
    try:
        shutil.copymode(path, tf_name)
    except Exception:
        pass
    tf_name.replace(path)

