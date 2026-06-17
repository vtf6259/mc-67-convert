from PIL import Image
from pathlib import Path
import sys

BASE_NAME = "67transparent.png"  # overlay image (must be PNG with alpha)
ROOT = Path(".").resolve()

overlay_path = ROOT / BASE_NAME
if not overlay_path.exists():
    print(f"Overlay image not found: {overlay_path}", file=sys.stderr)
    sys.exit(1)

overlay = Image.open(overlay_path).convert("RGBA")
ow, oh = overlay.size

for src_path in ROOT.rglob("*.png"):
    if src_path.name == BASE_NAME:
        continue
    try:
        src = Image.open(src_path).convert("RGBA")
        canvas = src.copy()
        # crop overlay if larger than source
        if ow > canvas.width or oh > canvas.height:
            ov = overlay.crop((0, 0, min(ow, canvas.width), min(oh, canvas.height)))
        else:
            ov = overlay
        canvas.alpha_composite(ov, dest=(0, 0))
        canvas.save(src_path)
        print(f"Overwritten: {src_path}")
    except Exception as e:
        print(f"Failed: {src_path} -> {e}", file=sys.stderr)

