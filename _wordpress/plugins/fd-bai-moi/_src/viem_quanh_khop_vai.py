"""Chuyển bài Markdown do biên tập gửi (_src/nguon/viem-quanh-khop-vai.md) sang dữ liệu nhập WordPress.

Cùng nguyên tắc với thoai_hoa_khop_goi.py: KHÔNG sửa nội dung y khoa, số liệu, khuyến cáo, tài liệu tham khảo.
Chỉ đổi cách trình bày:
- Bỏ H1 trong thân bài, bỏ mục lục viết tay (giao diện tự tạo).
- Hình 1 làm ảnh đầu bài; Hình 2, 3 giữ vị trí và chú thích gốc.
- "Thông tin dành cho người đọc", "Điểm cần nhớ", "Khuyến cáo" thành khung nổi bật.
- Mục "Câu hỏi thường gặp" vào ô Hỏi đáp (bỏ số thứ tự 10.1…10.6 ở đầu câu hỏi); "11. Kết luận" thành "10. Kết luận".
- Tài liệu tham khảo vào ô riêng; ghi chú trích dẫn [1], [2] trong bài thành liên kết nhảy tới ô đó.
- Từ "## Đề xuất liên kết nội bộ" trở đi là ghi chú nội bộ, không đăng.
- ẢNH: bản gốc có 3 ảnh nhưng "tu-van" thực chất là ảnh đầu gối (trùng ảnh bài Thoái hóa khớp gối), còn "chop-xoay" và "so-sanh" là ảnh ghép 2 hàng
  (ảnh bác sĩ tư vấn vai ở trên, giải phẫu vai ở dưới). Đã tách ảnh ghép: hàng trên của chop-xoay làm ảnh đầu bài,
  hàng dưới của chop-xoay là Hình 2, hàng dưới của so-sanh là Hình 3. Nội dung ảnh không bị vẽ lại, chỉ cắt.
- Thêm khung "Bài liên quan" trỏ tới bài Thoái hóa khớp gối (bài trụ cột theo bản gốc; URL đã tồn tại).
"""
import html
import pathlib
import re
import subprocess

import yaml

from thoai_hoa_khop_goi import box, slugify, strip_tags

SRC = pathlib.Path(__file__).resolve().parent / "nguon/viem-quanh-khop-vai.md"
IMG = {
    "bacsi115-viem-quanh-khop-vai-tu-van.webp": "viem-quanh-khop-vai-tu-van.webp",
    "bacsi115-viem-quanh-khop-vai-chop-xoay.webp": "viem-quanh-khop-vai-chop-xoay.webp",
    "bacsi115-viem-quanh-khop-vai-so-sanh.webp": "viem-quanh-khop-vai-so-sanh.webp",
}
PUBLISHED = "2026-12-17"
RELATED = ("/co-xuong-khop/thoai-hoa-khop-goi-nguyen-nhan-trieu-chung-chan-doan-dieu-tri/",
           "Thoái hóa khớp gối: Nguyên nhân, triệu chứng, chẩn đoán và phương pháp điều trị")


def build():
    raw = SRC.read_text(encoding="utf-8")
    _, fm, body = raw.split("---\n", 2)
    meta = yaml.safe_load(fm)
    body = body.split("\n## Đề xuất liên kết nội bộ")[0]
    h = subprocess.run(["pandoc", "-f", "markdown", "-t", "html", "--wrap=none"],
                       input=body, capture_output=True, text=True, check=True).stdout

    h = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", h, flags=re.S)
    h = re.sub(r'<h2 id="mục-lục">.*?</ol>\s*', "", h, flags=re.S)
    h = re.sub(r"<hr\s*/?>\s*", "", h)

    hero = {}

    def fig(m):
        src, alt, cap = m.group(1).split("/")[-1], html.unescape(m.group(2)), m.group(3)
        name = IMG[src]
        if not hero:
            hero.update(url="{IMG}/" + name, alt=alt, caption=strip_tags(cap))
            return ""
        return (f'<figure><img src="{{IMG}}/{name}" alt="{html.escape(alt)}" loading="lazy" decoding="async" '
                f'width="1280" height="415"><figcaption>{cap}</figcaption></figure>')

    h, n = re.subn(r'<figure>\s*<img src="([^"]+)" alt="([^"]*)"\s*/?>\s*<figcaption[^>]*>.*?</figcaption>\s*</figure>\s*'
                   r"<p><em>(.*?)</em></p>", fig, h, flags=re.S)
    assert n == 3, n

    h = re.sub(r"<blockquote>\s*<p><strong>(Thông tin dành cho người đọc):</strong>\s*(.*?)</p>\s*</blockquote>",
               lambda m: box("info", m.group(1), m.group(2)), h, count=1, flags=re.S)
    h, n = re.subn(r"<blockquote>\s*<p><strong>(Khuyến cáo):</strong>\s*(.*?)</p>\s*</blockquote>",
                   lambda m: box("warn", m.group(1), m.group(2)), h, flags=re.S)
    assert n == 1
    h = re.sub(r"<p><strong>(Điểm cần nhớ):</strong>\s*(.*?)</p>", lambda m: box("info", m.group(1), m.group(2)), h, flags=re.S)
    assert "<blockquote" not in h

    # Hỏi đáp → ô FAQ (bỏ số thứ tự ở đầu câu hỏi).
    m = re.search(r'<h2 id="[^"]*">10\. Câu hỏi thường gặp</h2>(.*?)(?=<h2)', h, flags=re.S)
    faq = [(re.sub(r"^\d+\.\d+\.\s*", "", strip_tags(q)), strip_tags(a))
           for q, a in re.findall(r"<h3[^>]*>(.*?)</h3>\s*<p>(.*?)</p>", m.group(1), flags=re.S)]
    assert len(faq) == 6
    h = h.replace(m.group(0), "")
    h = h.replace(">11. Kết luận<", ">10. Kết luận<")

    m = re.search(r'<h2 id="[^"]*">Tài liệu tham khảo</h2>\s*<ol[^>]*>(.*?)</ol>', h, flags=re.S)
    refs = []
    for li in re.findall(r"<li>(.*?)</li>", m.group(1), flags=re.S):
        li = re.sub(r"(?<![\"/])(https?://[^\s<]+)", lambda x: f'<a href="{x.group(1)}" rel="noopener" target="_blank">{x.group(1)}</a>', li.strip())
        refs.append(f"<p>{li}</p>")
    assert len(refs) == 3
    h = h[: m.start()] + h[m.end():]

    # Ghi chú trích dẫn [n] → liên kết tới ô tài liệu tham khảo.
    h = re.sub(r"\[(\d)\]", r'<a href="#tai-lieu-tham-khao" class="cite">[\1]</a>', h)

    h = re.sub(r"<colgroup>.*?</colgroup>", "", h, flags=re.S)
    h = re.sub(r'\sstyle="[^"]*"', "", h)
    h = re.sub(r"(<table.*?</table>)", r'<div class="table-wrap">\1</div>', h, flags=re.S)
    h = h.replace("<ul>", '<ul class="list">')

    h = re.sub(r'<h([23]) id="[^"]*">(.*?)</h\1>', lambda m: f'<h{m.group(1)} id="{slugify(strip_tags(m.group(2)))}">{m.group(2)}</h{m.group(1)}>', h)
    h = re.sub(r"\n{2,}", "\n", h).strip()
    h += "\n" + box("info", "Bài liên quan", f'<a href="{RELATED[0]}">{RELATED[1]}</a>')
    assert "assets/" not in h

    art, seo = meta["article"], meta["seo"]
    return {
        "slug": meta["slug"], "title": art["h1"], "excerpt": art["excerpt"], "content": h,
        "summary": [], "faq": faq, "references": refs,
        "read_time": f'{meta["reading_time_minutes"]} phút',
        "published": PUBLISHED, "modified": PUBLISHED, "series": "", "series_order": 0,
        "category": "co-xuong-khop", "featured": False, "draft_only": True, "hero": hero,
        "seo_title": seo.get("title") or seo["og_title"], "seo_description": seo["meta_description"],
        "tags": art["tags"], "focus_keyword": seo["focus_keyword"],
        "og_title": seo["og_title"], "og_description": seo["og_description"],
    }
