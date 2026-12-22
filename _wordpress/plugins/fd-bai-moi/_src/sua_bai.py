#!/usr/bin/env python3
"""Sinh data/sua-bai.json: các chỗ sửa cho bài ĐÃ ĐĂNG (bác sĩ xem trước/sau rồi tự bấm áp dụng).

Chạy sau bai_viet.py. Mỗi chỗ sửa: (trường, nhãn, đoạn cũ, đoạn mới).
- Đoạn cũ là phần chữ bên trong thẻ, để vẫn khớp khi trình soạn thảo đổi cách bọc thẻ <p>.
- Trường fdc_references: đoạn cũ là phần đầu dòng, thay cả dòng; đoạn mới để trống = bỏ dòng.
Truyền đường dẫn articles.json bản cũ để kiểm tra: cũ + các chỗ sửa phải ra đúng bản mới.
"""
import json
import pathlib
import sys

DATA = pathlib.Path(__file__).resolve().parents[1] / "data"
NEW = {a["slug"]: a for a in json.loads((DATA / "articles.json").read_text(encoding="utf-8"))}
HA = "tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi"


def new_ref(slug, start):
    return next(r for r in NEW[slug]["references"] if start in r).replace("<p>", "").replace("</p>", "")


EDITS = [
    ("post_content", "Mở bài",
     "theo các hướng dẫn mới nhất: hướng dẫn của Hội Tim mạch Hoa Kỳ và Trường môn Tim mạch Hoa Kỳ (AHA/ACC) năm 2025 và của Hội Tim mạch châu Âu (ESC) năm 2024.",
     "theo hướng dẫn năm 2025 của Hội Tim mạch Hoa Kỳ và Trường môn Tim mạch Hoa Kỳ (AHA/ACC)."),
    ("post_content", "Mục 2", "Hai hướng dẫn lớn dùng ngưỡng hơi khác nhau:", "Theo AHA/ACC 2025:"),
    ("post_content", "Mục 2",
     "<b>AHA/ACC 2025 (Hoa Kỳ)</b>: chẩn đoán tăng huyết áp khi huyết áp từ <b>130/80 mmHg</b> trở lên.",
     "<b>Tăng huyết áp</b>: số trên từ <b>130</b> hoặc số dưới từ <b>80 mmHg</b> trở lên. Hai số thuộc hai mức khác nhau thì lấy mức cao hơn."),
    ("post_content", "Mục 2",
     "<b>ESC 2024 (châu Âu)</b>: chẩn đoán khi huyết áp phòng khám từ <b>140/90 mmHg</b> trở lên; mức 120–139/70–89 được gọi là “huyết áp tăng” và cần đánh giá thêm nguy cơ tim mạch.",
     "<b>Huyết áp tăng</b>: số trên 120–129 và số dưới thấp hơn 80. Mức này chưa phải tăng huyết áp, nhưng nên thay đổi lối sống để phòng bệnh."),
    ("post_content", "Mục 2", "Điểm chung: không chẩn đoán dựa trên một lần đo.", "Không chẩn đoán dựa trên một lần đo."),
    ("post_content", "Mục 3",
     "Theo ESC 2024, nếu trung bình các lần đo tại nhà từ <b>135/85 mmHg</b> trở lên thì được xem là tăng huyết áp.",
     "Theo AHA/ACC 2025, mốc 130/80 dùng cho cả số đo tại phòng khám và tại nhà. Nếu trung bình các lần đo tại nhà từ <b>130/80 mmHg</b> trở lên, hãy đi khám để được đánh giá."),
    ("post_content", "Mục 7",
     "<b>ESC 2024</b>: mục tiêu tâm thu <b>120–129 mmHg</b> nếu người bệnh dung nạp tốt; người rất cao tuổi, suy yếu hoặc dễ choáng khi đứng dậy cần mục tiêu cá thể hóa.",
     "<b>Mục tiêu riêng</b>: người suy yếu, có nhiều bệnh nặng, đang được chăm sóc dài ngày tại cơ sở y tế và phụ nữ mang thai cần bác sĩ đặt mức phù hợp, sau khi trao đổi cùng người bệnh và gia đình."),
    ("post_content", "Hình đo tại nhà (tải bản mới)", '/ha-do-tai-nha.svg"', '/ha-do-tai-nha.svg?v=2"'),
    ("fdc_hero_url", "Hình đầu bài (tải bản mới)", "/ha-phan-loai.svg", "/ha-phan-loai.svg?v=2"),
    ("fdc_summary", "Tóm tắt nhanh",
     "AHA/ACC 2025 chẩn đoán từ 130/80 mmHg; ESC 2024 từ 140/90 mmHg tại phòng khám.",
     "AHA/ACC 2025 chẩn đoán tăng huyết áp từ 130/80 mmHg, dùng cho cả số đo tại phòng khám và tại nhà."),
    ("post_excerpt", "Đoạn giới thiệu", "theo hướng dẫn AHA/ACC 2025 và ESC 2024.", "theo hướng dẫn AHA/ACC 2025."),
    ("fdc_seo_desc", "Mô tả trên Google", "theo AHA/ACC 2025 và ESC 2024,", "theo AHA/ACC 2025,"),
    ("rank_math_description", "Mô tả trên Google (Rank Math)", "theo AHA/ACC 2025 và ESC 2024,", "theo AHA/ACC 2025,"),
    ("fdc_references", "Tài liệu tham khảo (ESC 2024)", "McEvoy JW, McCarthy CP, Bruno RM", new_ref(HA, "Shimbo D")),
    ("fdc_references", "Tài liệu tham khảo (NICE)", "NICE. Hypertension in adults: diagnosis and management (NG136)", ""),
]

OUT = [{
    "id": "ha-aha-acc-2025", "slug": HA,
    "title": "Tăng huyết áp: chỉ dùng AHA/ACC 2025",
    "note": "Bỏ các mốc của ESC 2024 và NICE để bài thống nhất với công cụ Đọc chỉ số huyết áp.",
    "edits": [dict(zip(("field", "label", "old", "new"), e)) for e in EDITS],
}]
(DATA / "sua-bai.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")

if len(sys.argv) > 1:
    old = {a["slug"]: a for a in json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))}[HA]

    def fields(a):
        strip = lambda r: r.replace("<p>", "").replace("</p>", "")
        return {"post_content": a["content"], "post_excerpt": a["excerpt"], "fdc_summary": "\n".join(a["summary"]),
                "fdc_hero_url": a["hero"]["url"], "fdc_seo_desc": a["seo_description"], "rank_math_description": a["seo_description"],
                "fdc_references": "\n".join(map(strip, a["references"]))}
    f, want = fields(old), fields(NEW[HA])
    for fld, lab, o, n in EDITS:
        if fld == "fdc_references":
            ls = f[fld].split("\n")
            assert sum(x.startswith(o) for x in ls) == 1, (fld, o)
            f[fld] = "\n".join(y for y in (n if x.startswith(o) else x for x in ls) if y)
        else:
            assert f[fld].count(o) == 1, (fld, o)
            f[fld] = f[fld].replace(o, n)
    for k in want:
        assert f[k] == want[k], (k, "khác bản mới")
    same = [k for k in ("title", "faq", "seo_title", "category", "tags", "published") if k in old and old[k] != NEW[HA][k]]
    assert not same, same
    print("Kiểm tra: bản cũ +", len(EDITS), "chỗ sửa = bản mới")
