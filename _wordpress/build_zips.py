#!/usr/bin/env python3
"""Đóng gói theme, plugin và hình ảnh thành các tệp .zip để tải lên WordPress.

Chạy từ thư mục gốc:  python3 _wordpress/build_zips.py
Kết quả trong _wordpress/dist/:
  familydoctor-theme.zip       (Giao diện → Thêm mới → Tải lên)
  family-doctor-core.zip       (Plugin → Cài mới → Tải lên)
  assets-img.zip               (giải nén vào thư mục gốc của website: tạo /assets/img/...)
"""
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
WP = ROOT / "_wordpress"
DIST = WP / "dist"
DIST.mkdir(exist_ok=True)
SKIP = {".DS_Store", "Thumbs.db"}


def add_tree(z, src: pathlib.Path, arc_root: str):
    for f in sorted(src.rglob("*")):
        if f.is_file() and f.name not in SKIP and "__pycache__" not in f.parts:
            z.write(f, f"{arc_root}/{f.relative_to(src).as_posix()}")


def zip_dir(src, name, arc_root):
    out = DIST / name
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        add_tree(z, src, arc_root)
    print(f"{name}: {out.stat().st_size // 1024} KB")


zip_dir(WP / "themes/familydoctor", "familydoctor-theme.zip", "familydoctor")
zip_dir(WP / "plugins/family-doctor-core", "family-doctor-core.zip", "family-doctor-core")

out = DIST / "assets-img.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for f in sorted((ROOT / "assets/img").rglob("*")):
        if f.is_file() and f.name not in SKIP:
            z.write(f, f"assets/img/{f.relative_to(ROOT / 'assets/img').as_posix()}")
    for extra in ("assets/ung-ho-qr.png",):
        z.write(ROOT / extra, extra)
print(f"assets-img.zip: {out.stat().st_size // 1024} KB")
