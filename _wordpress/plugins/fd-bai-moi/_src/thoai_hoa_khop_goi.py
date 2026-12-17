"""Chuyển bài Markdown do biên tập gửi (_src/nguon/thoai-hoa-khop-goi.md) sang dữ liệu nhập WordPress.

Nguyên tắc: KHÔNG sửa nội dung y khoa, số liệu, khuyến cáo, tài liệu tham khảo.
Chỉ đổi cách trình bày:
- Bỏ H1 trong thân bài (tiêu đề bài đã là H1), bỏ mục lục viết tay (giao diện tự tạo mục lục).
- Hình 1 dùng làm ảnh đầu bài; Hình 2, 3 giữ đúng vị trí với chú thích gốc.
- Các đoạn "Thông tin dành cho người đọc", "Điểm cần nhớ", "Lưu ý", "Thông điệp" thành khung nổi bật.
- Danh sách dấu hiệu cần đến cơ sở y tế khẩn cấp thành khung cảnh báo đỏ.
- Bỏ mục "Dành cho bác sĩ trẻ" (yêu cầu 17/12/2026).
- Mục "Câu hỏi thường gặp" chuyển vào ô Hỏi đáp của giao diện (hiển thị cuối bài, có dữ liệu cấu trúc FAQ);
  vì vậy "11. Kết luận" đánh số lại thành "10. Kết luận".
- Tài liệu tham khảo chuyển vào ô Tài liệu tham khảo (DOI/URL thành liên kết).
- Phần "Thông tin SEO và triển khai website" và "Ghi chú bàn giao" là ghi chú nội bộ, không đăng.
- Thêm 1 đồ họa tóm tắt mục 6–8 (img/thkg-bac-dieu-tri.svg).
"""
import html
import pathlib
import re
import subprocess
import unicodedata

import yaml

SRC = pathlib.Path(__file__).resolve().parent / "nguon/thoai-hoa-khop-goi.md"
IMG = {
    "bacsi115-thoai-hoa-khop-goi-tu-van.webp": "thoai-hoa-khop-goi-tu-van.webp",
    "bacsi115-dau-va-ton-thuong-khop-goi.webp": "dau-va-ton-thuong-khop-goi.webp",
    "bacsi115-so-sanh-khop-goi-binh-thuong-thoai-hoa.webp": "so-sanh-khop-goi-binh-thuong-thoai-hoa.webp",
}
PUBLISHED = "2026-12-17"


def slugify(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def box(kind, title, body):
    return f'<div class="alert {kind}"><div><b>{title}</b>{body}</div></div>'


def build():
    raw = SRC.read_text(encoding="utf-8")
    _, fm, body = raw.split("---\n", 2)
    meta = yaml.safe_load(fm)
    # Bỏ phần ghi chú nội bộ (không đăng).
    body = body.split("\n## Thông tin SEO và triển khai website")[0]
    h = subprocess.run(["pandoc", "-f", "markdown", "-t", "html", "--wrap=none"],
                       input=body, capture_output=True, text=True, check=True).stdout

    h = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", h, flags=re.S)
    h = re.sub(r'<h2 id="mục-lục">.*?</ol>\s*', "", h, flags=re.S)
    h = re.sub(r"<hr\s*/?>\s*", "", h)

    # Hình: <figure>…</figure> + <p><em>Hình n…</em></p>
    hero = {}

    def fig(m):
        src, alt, cap = m.group(1).split("/")[-1], html.unescape(m.group(2)), m.group(3)
        name = IMG[src]
        if not hero:
            hero.update(url="{IMG}/" + name, alt=alt, caption=strip_tags(cap))
            return ""
        return (f'<figure><img src="{{IMG}}/{name}" alt="{html.escape(alt)}" loading="lazy" decoding="async" '
                f'width="1280" height="720"><figcaption>{cap}</figcaption></figure>')

    h, n = re.subn(r'<figure>\s*<img src="([^"]+)" alt="([^"]*)"\s*/?>\s*<figcaption[^>]*>.*?</figcaption>\s*</figure>\s*'
                   r"<p><em>(.*?)</em></p>", fig, h, flags=re.S)
    assert n == 3, n

    # Khung nổi bật (giữ nguyên chữ).
    h = re.sub(r"<blockquote>\s*<p><strong>(Thông tin dành cho người đọc):</strong>\s*(.*?)</p>\s*</blockquote>",
               lambda m: box("info", m.group(1), m.group(2)), h, flags=re.S)
    for label, kind in (("Điểm cần nhớ", "info"), ("Lưu ý", "warn"), ("Thông điệp quan trọng", "info"), ("Thông điệp", "info")):
        h = re.sub(rf"<p><strong>({label}):</strong>\s*(.*?)</p>", lambda m, k=kind: box(k, m.group(1), m.group(2)), h, flags=re.S)
    h, n = re.subn(r"<p>(Cần đến cơ sở y tế khẩn cấp nếu có một trong các dấu hiệu:)</p>\s*(<ul>.*?</ul>)",
                   lambda m: box("danger", m.group(1), m.group(2)), h, flags=re.S)
    assert n == 1

    # Hỏi đáp → ô FAQ.
    m = re.search(r'<h2 id="[^"]*">10\. Câu hỏi thường gặp</h2>(.*?)(?=<h2)', h, flags=re.S)
    faq = [(strip_tags(q), strip_tags(a)) for q, a in re.findall(r"<h3[^>]*>(.*?)</h3>\s*<p>(.*?)</p>", m.group(1), flags=re.S)]
    assert len(faq) == 5
    h = h.replace(m.group(0), "")
    h = h.replace(">11. Kết luận<", ">10. Kết luận<")

    # Tài liệu tham khảo → ô riêng.
    m = re.search(r'<h2 id="[^"]*">Tài liệu tham khảo</h2>\s*<ol[^>]*>(.*?)</ol>', h, flags=re.S)
    refs = []
    for li in re.findall(r"<li>(.*?)</li>", m.group(1), flags=re.S):
        li = re.sub(r"(?<![\"/])(https?://[^\s<]+?)(\.?)(?=\s|$|<)", r'<a href="\1" rel="noopener" target="_blank">\1</a>\2', li.strip())
        li = re.sub(r"doi:(10\.[^\s<]+?)\.?$", r'<a href="https://doi.org/\1" rel="noopener" target="_blank">doi:\1</a>.', li)
        refs.append(f"<p>{li}</p>")
    assert len(refs) == 5
    h = h[: m.start()] + h[m.end():]

    # Bỏ mục "Dành cho bác sĩ trẻ" (theo yêu cầu 17/12/2026: bài chỉ dành cho người đọc phổ thông).
    h, n = re.subn(r'<h2 id="[^"]*">Dành cho bác sĩ trẻ[^<]*</h2>\s*<ol[^>]*>.*?</ol>\s*', "", h, flags=re.S)
    assert n == 1

    # Bảng: khung cuộn ngang trên điện thoại, bỏ độ rộng cột cố định.
    h = re.sub(r"<colgroup>.*?</colgroup>", "", h, flags=re.S)
    h = re.sub(r'\s(style|class)="[^"]*"', lambda m: "" if m.group(1) == "style" else m.group(0), h)
    h = re.sub(r"(<table.*?</table>)", r'<div class="table-wrap">\1</div>', h, flags=re.S)
    h = re.sub(r'<ul>', '<ul class="list">', h)

    # Đồ họa tóm tắt, ngay sau đoạn mở đầu mục 6.
    h, n = re.subn(r'(<h2 id="[^"]*">6\. Các phương pháp điều trị hiện nay</h2>\s*<p>.*?</p>)',
                   r'\1<figure><img src="{IMG}/thkg-bac-dieu-tri.svg" alt="Các bậc điều trị thoái hóa khớp gối: nền tảng gồm hiểu bệnh, tập luyện, kiểm soát cân nặng; tiếp theo là thuốc, tiêm nội khớp ở một số trường hợp và phẫu thuật thay khớp khi cần" loading="lazy" decoding="async" width="760">'
                   r"<figcaption>Các bậc điều trị, tóm tắt từ mục 6–8 của bài. Đồ họa: Family Doctor</figcaption></figure>", h, flags=re.S)
    assert n == 1

    # id tiêu đề dạng không dấu.
    h = re.sub(r'<h([23]) id="[^"]*">(.*?)</h\1>', lambda m: f'<h{m.group(1)} id="{slugify(strip_tags(m.group(2)))}">{m.group(2)}</h{m.group(1)}>', h)
    h = re.sub(r"\n{2,}", "\n", h).strip()
    # Không còn đường dẫn assets/ hay liên kết nội bộ dự kiến.
    assert "assets/" not in h and "href=\"/" not in h

    art = meta["article"]
    seo = meta["seo"]
    return {
        "slug": meta["slug"],
        "title": art["h1"],
        "excerpt": art["excerpt"],
        "content": h,
        "summary": [],
        "faq": faq,
        "references": refs,
        "read_time": f'{meta["reading_time_minutes"]} phút',
        "published": PUBLISHED,
        "modified": PUBLISHED,
        "series": "",
        "series_order": 0,
        "category": "co-xuong-khop",
        "featured": False,
        "draft_only": True,
        "hero": hero,
        "seo_title": seo["title"],
        "seo_description": seo["meta_description"],
        # Dùng thêm sau khi nhập (fd-bai-moi.php).
        "tags": art["tags"],
        "focus_keyword": seo["focus_keyword"],
        "og_title": seo["og_title"],
        "og_description": seo["og_description"],
    }
