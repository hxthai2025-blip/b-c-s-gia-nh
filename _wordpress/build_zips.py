#!/usr/bin/env python3
"""Đóng gói theme, plugin và hình ảnh thành các tệp .zip để tải lên WordPress.

Chạy từ thư mục gốc:  python3 _wordpress/build_zips.py
Kết quả trong _wordpress/dist/:
  familydoctor-theme.zip       (Giao diện → Thêm mới → Tải lên)
  familydoctor-v4-theme.zip    (giao diện con: chỉ đổi trang chủ; cài sau theme gốc, xem trước trước khi bật)
  family-doctor-core.zip       (Plugin → Cài mới → Tải lên)
  fd-bodymap.zip               (plugin Bản đồ sức khỏe, Dấu hiệu nguy hiểm, Tra cứu triệu chứng)
  fd-bai-moi.zip               (gói bài mới: tăng huyết áp, đái tháo đường type 2, cúm mùa, thoái hóa khớp gối, viêm quanh khớp vai, …, chuyên đề ung thư đại tràng, ung thư dạ dày, khám sức khỏe và tầm soát)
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


# 1) gói hình: ghi vào dist và nhúng vào plugin (để plugin tự giải nén được bằng một nút)
img_zip = DIST / "assets-img.zip"
with zipfile.ZipFile(img_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for f in sorted((ROOT / "assets/img").rglob("*")):
        if f.is_file() and f.name not in SKIP:
            z.write(f, f"assets/img/{f.relative_to(ROOT / 'assets/img').as_posix()}")
    z.write(ROOT / "assets/ung-ho-qr.png", "assets/ung-ho-qr.png")
print(f"assets-img.zip: {img_zip.stat().st_size // 1024} KB")
embedded = WP / "plugins/family-doctor-core/import/assets-img.zip"
embedded.write_bytes(img_zip.read_bytes())

# 2) theme và plugin
zip_dir(WP / "themes/familydoctor", "familydoctor-theme.zip", "familydoctor")
zip_dir(WP / "themes/familydoctor-v4", "familydoctor-v4-theme.zip", "familydoctor-v4")
zip_dir(WP / "plugins/family-doctor-core", "family-doctor-core.zip", "family-doctor-core")
SKIP.add("trieu_chung.py")  # mã nguồn sinh dữ liệu, không cần trên máy chủ
zip_dir(WP / "plugins/fd-bodymap", "fd-bodymap.zip", "fd-bodymap")
SKIP.update({"hinh.py", "bai_viet.py", "thoai_hoa_khop_goi.py", "thoai-hoa-khop-goi.md", "viem_quanh_khop_vai.py", "viem-quanh-khop-vai.md", "bai_dot_2.py", "bai_dot_3.py", "bai_dot_4.py", "bai_dot_5.py", "bai_dot_6.py", "bai_dot_7.py", "bai_dot_8.py", "bai_dot_9.py"})
zip_dir(WP / "plugins/fd-bai-moi", "fd-bai-moi.zip", "fd-bai-moi")
zip_dir(WP / "plugins/fd-duyet-chuyen-mon", "fd-duyet-chuyen-mon.zip", "fd-duyet-chuyen-mon")

# Bản cập nhật nhẹ: không kèm gói hình (dùng khi hình đã được cài)
out = DIST / "family-doctor-core-nhe.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for f in sorted((WP / "plugins/family-doctor-core").rglob("*")):
        if f.is_file() and f.name not in SKIP and f.name != "assets-img.zip":
            z.write(f, f"family-doctor-core/{f.relative_to(WP / 'plugins/family-doctor-core').as_posix()}")
print(f"family-doctor-core-nhe.zip: {out.stat().st_size // 1024} KB")

# Bộ tệp gửi bác sĩ, đánh số theo thứ tự cài (WordPress nhận theo thư mục bên trong, tên tệp zip không ảnh hưởng).
# dist/dot-1/ (đã cài 22/12/2026), dist/ung-thu-dai-trang/ và dist/ung-thu-da-day/ (đã cài 23/12/2026) giữ nguyên, không tạo lại.
# Bộ kham-suc-khoe gồm cả hai chuyên đề ung thư, thay được các bộ trước.
BO = DIST / "kham-suc-khoe"
BO.mkdir(exist_ok=True)
for i, (src, name) in enumerate([
    ("familydoctor-theme.zip", "familydoctor-giao-dien"),
    ("fd-bodymap.zip", "fd-bodymap"),
    ("fd-bai-moi.zip", "fd-bai-moi"),
], 1):
    (BO / f"{i}-{name}.zip").write_bytes((DIST / src).read_bytes())
print("kham-suc-khoe:", ", ".join(sorted(p.name for p in BO.glob("*.zip"))))
