"""Giảm dung lượng ảnh chia sẻ (bảng 128 màu) sau khi chạy anh_chia_se.js."""
import pathlib
import sys
from PIL import Image

D = pathlib.Path(__file__).resolve().parents[1] / "themes/familydoctor/assets/og"
tong = 0
for f in sorted(D.glob(f"*{sys.argv[1] if len(sys.argv) > 1 else ''}*.png")):
    im = Image.open(f).convert("RGB")
    assert im.size == (1200, 630), f
    im.quantize(128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f, optimize=True)
    tong += f.stat().st_size
print(len(list(D.glob("*.png"))), "ảnh,", tong // 1024, "KB")
