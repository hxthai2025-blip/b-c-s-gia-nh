#!/usr/bin/env python3
"""Tạo bản phác thảo giao diện V2.0 (xanh navy) cho trang chủ và trang bài viết.

Dùng dữ liệu bài thật từ bộ build hiện tại (_tools/). Chỉ ghi vào _project/mockups/, không đụng tới trang thật.
Chạy từ thư mục gốc repo:  python3 _project/mockups/build_mockups.py
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "_tools"))
import build_all as B  # noqa: E402
import layout as L  # noqa: E402

E = html.escape
OUT = pathlib.Path(__file__).resolve().parent
A = "../../"  # từ _project/mockups/ về gốc repo
ic = L.ic

NAV = [("Trang chủ", "trang-chu.html"), ("Tra cứu bệnh lý", "#"), ("Triệu chứng", "#"), ("Sức khỏe gia đình", "#"),
       ("Kiến thức y khoa", f"{A}kien-thuc-tieu-hoa/"), ("Công cụ sức khỏe", "#"), ("Về Family Doctor", "#")]


def banner(page):
    return (f'<div class="mock-banner"><b>BẢN PHÁC THẢO V2.0</b> – {E(page)}. Dùng để duyệt bố cục và màu sắc; '
            'logo, ảnh và một số khối sẽ hoàn thiện khi làm theme WordPress.</div>')


def header(current):
    nav = "".join(f'<a href="{h}"{" class=\"cur\"" if t == current else ""}>{E(t)}</a>' for t, h in NAV)
    return f'''<div class="v2-top"><div class="wrap">
  <span class="em"><b>115</b>Cấp cứu ngay nếu khó thở, đau ngực, yếu liệt hoặc lơ mơ</span>
  <span>Hỏi bác sĩ qua Zalo: <a href="{L.ZALO}">0935 498 866</a></span>
</div></div>
<header class="v2-head"><div class="wrap">
  <a class="v2-logo" href="trang-chu.html"><span class="mk">{ic(A, "heart-pulse")}</span>Family Doctor</a>
  <nav class="v2-nav" aria-label="Điều hướng chính">{nav}</nav>
  <div class="v2-act">
    <button class="icon-btn" type="button" aria-label="Tìm kiếm">{ic(A, "search")}</button>
    <a class="btn sm" href="{L.ZALO}">{ic(A, "message")} Hỏi bác sĩ</a>
    <button class="menu" type="button">{ic(A, "menu")} Menu</button>
  </div>
</div></header>'''


def footer():
    return f'''<footer class="v2-foot"><div class="wrap">
  <div class="cols">
    <div><h4>Family Doctor</h4><p>Hiểu đúng bệnh. Chăm sóc đúng cách.</p><p style="margin-top:8px">Kiến thức sức khỏe tiếng Việt cho gia đình. Thông tin giáo dục sức khỏe, không thay thế khám bệnh.</p></div>
    <div><h4>Tra cứu</h4><ul><li><a href="#">Tra cứu bệnh lý</a></li><li><a href="#">Triệu chứng</a></li><li><a href="#">Công cụ sức khỏe</a></li></ul></div>
    <div><h4>Về chúng tôi</h4><ul><li><a href="#">Giới thiệu</a></li><li><a href="#">Đội ngũ chuyên môn</a></li><li><a href="#">Quy trình biên tập</a></li><li><a href="#">Chính sách kiểm duyệt y khoa</a></li><li><a href="#">Liên hệ</a></li></ul></div>
    <div><h4>Chính sách</h4><ul><li><a href="{A}chinh-sach-bao-mat/">Bảo mật</a></li><li><a href="{A}mien-tru-trach-nhiem/">Miễn trừ trách nhiệm</a></li><li><a href="#">Sử dụng nội dung</a></li><li><a href="{A}ung-ho/">Ủng hộ tác giả</a></li></ul></div>
  </div>
  <p class="em"><b>Lưu ý y khoa:</b> nội dung chỉ nhằm mục đích giáo dục sức khỏe, không thay thế khám, chẩn đoán và điều trị. Khi có dấu hiệu nguy hiểm, gọi <b>115</b>.</p>
  <p style="margin-top:8px">© 2026 Family Doctor · bacsi115.com</p>
</div></footer>'''


def head(title):
    return f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>{E(title)}</title>
<link rel="stylesheet" href="{A}assets/fonts/fonts.css"><link rel="stylesheet" href="{A}assets/style.css"><link rel="stylesheet" href="mockup.css">
</head><body>'''


def all_articles():
    out = []
    for s in B.SERIES:
        for a in s["arts"]:
            pub = "2026-11-28" if a.get("slug") == "ro-hau-mon-mach-luon" else s["updated"] if s["key"] == "gerd" else "2026-11-23"
            out.append((pub, s, a))
    return out


def art_card(s, a, pub):
    return (f'<a class="art-card" href="{A}kien-thuc-tieu-hoa/{a["slug"]}/">{B.thumb(A, s, a, "16/9")}<span class="txt">'
            f'<span class="tag-cat">{E(s["tag"])}</span><h3>{E(a["h1"])}</h3>'
            f'<span class="byline-mini"><span>{ic(A, "user")} {E(L.AUTHOR["name"])}</span><span>{ic(A, "calendar")} {L.fmt_date(pub)}</span></span></span></a>')


def home():
    arts = all_articles()
    by_slug = {a["slug"]: (s, a) for _, s, a in arts}
    cats = [("Tiêu hóa", "stomach", f"{sum(len(s['arts']) for s in B.SERIES)} bài", f"{A}kien-thuc-tieu-hoa/"),
            ("Gan mật tụy", "droplet", None, None), ("Tim mạch", "heart-pulse", None, None), ("Nội tiết", "flask", None, None),
            ("Hô hấp", "wind", None, None), ("Thần kinh", "brain", None, None), ("Cơ xương khớp", "bone", None, None),
            ("Sức khỏe gia đình", "users", None, None)]
    cat_html = "".join(
        (f'<a class="cat-card" href="{h}"><span class="ib">{ic(A, i)}</span><b>{E(n)}</b><small>{E(c)}</small></a>' if h else
         f'<div class="cat-card off" aria-disabled="true"><span class="ib">{ic(A, i)}</span><b>{E(n)}</b><small>Đang biên soạn</small></div>')
        for n, i, c, h in cats)
    conds = [("gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day", "Trào ngược dạ dày – thực quản (GERD)", "Ợ nóng, ợ chua, nóng rát sau xương ức"),
             ("benh-tri-la-gi-nguyen-nhan-trieu-chung-dieu-tri", "Bệnh trĩ", "Chảy máu đỏ tươi, sa búi trĩ, khó chịu hậu môn"),
             ("ro-hau-mon-mach-luon", "Rò hậu môn (mạch lươn)", "Lỗ cạnh hậu môn chảy dịch, sưng đau tái phát"),
             ("barrett-thuc-quan-la-gi-nguy-co-ung-thu-theo-doi", "Barrett thực quản", "Biến đổi niêm mạc do trào ngược kéo dài")]
    cond_html = "".join(
        f'<a class="cond-card" href="{A}kien-thuc-tieu-hoa/{sl}/">{B.thumb(A, by_slug[sl][0], by_slug[sl][1], "1/1")}<span><b>{E(n)}</b><span>{E(d)}</span></span></a>'
        for sl, n, d in conds)
    latest = sorted(arts, key=lambda x: (x[0], -x[2]["n"]), reverse=True)[:6]
    latest_html = "".join(art_card(s, a, p) for p, s, a in latest)
    topics = ""
    for s in B.SERIES:
        items = "".join(f"<li>{E(a['short'])}</li>" for a in s["arts"][:4])
        topics += (f'<a class="topic-card" href="{A}kien-thuc-tieu-hoa/#{s["key"]}"><span class="k">Chuyên đề · {len(s["arts"])} bài</span>'
                   f'<b>{E(s["name"])}</b><p>{E(s["desc"])}</p><ol>{items}</ol><em>Đọc chuyên đề →</em></a>')
    tools = [("gauge", "Tính chỉ số BMI", "Theo ngưỡng dành cho người châu Á."), ("activity", "Đọc chỉ số huyết áp", "Hiểu kết quả đo tại nhà."),
             ("file-text", "Nhật ký huyết áp", "Lưu trên máy của bạn, mang theo khi đi khám."), ("thermometer", "Tra cứu triệu chứng", "Gợi ý bài đọc, không chẩn đoán.")]
    tool_html = "".join(f'<a class="tool-card" href="#"><span class="ib">{ic(A, i)}</span><b>{E(t)}</b><span>{E(d)}</span><em>Dùng công cụ {ic(A, "arrow-right")}</em></a>' for i, t, d in tools)
    chips = "".join(f'<a class="chip" href="#">{E(q)}</a>' for q in ["Trào ngược dạ dày", "Bệnh trĩ", "Rò hậu môn", "Tăng huyết áp"])
    n_art = sum(len(s["arts"]) for s in B.SERIES)

    def sec(kicker, title, body, soft=False, more=None):
        m = f'<a class="link-more" href="{more[1]}">{E(more[0])} {ic(A, "arrow-right")}</a>' if more else ""
        return (f'<section class="v2-sec{" soft" if soft else ""}"><div class="wrap"><div class="section-head"><div><span class="kicker">{E(kicker)}</span>'
                f'<h2>{E(title)}</h2></div>{m}</div>{body}</div></section>')

    page = head("Trang chủ – Bản phác thảo V2.0 | Family Doctor") + banner("Trang chủ") + header("Trang chủ")
    page += f'''<main>
<section class="v2-hero"><div class="wrap"><div class="inner">
  <span class="brand">Family Doctor · bacsi115.com</span>
  <h1>Hiểu đúng bệnh. Chăm sóc đúng cách.</h1>
  <p class="sub">Kiến thức y khoa tiếng Việt dễ hiểu cho người bệnh và gia đình. Mỗi bài có tác giả, người duyệt chuyên môn và tài liệu tham khảo rõ ràng.</p>
  <form class="search" role="search" onsubmit="return false">{ic(A, "search")}<label class="sr-only" for="q">Tìm bệnh, triệu chứng</label>
    <input id="q" type="search" placeholder="Tìm bệnh, triệu chứng hoặc chủ đề, ví dụ: trào ngược dạ dày"><button class="btn" type="submit">Tìm kiếm</button></form>
  <div class="quick"><span>Hay tìm:</span>{chips}</div>
</div></div></section>
{sec("Chuyên khoa", "Tra cứu theo chuyên khoa", f'<div class="cat-grid">{cat_html}</div>')}
{sec("Bệnh lý nổi bật", "Bệnh lý được quan tâm", f'<div class="cond-grid">{cond_html}</div>', soft=True, more=("Tra cứu bệnh lý", "#"))}
{sec("Mới cập nhật", "Bài viết mới nhất", f'<div class="art-grid">{latest_html}</div>', more=("Tất cả bài viết", f"{A}kien-thuc-tieu-hoa/"))}
{sec("Đọc nhiều", "Bài viết được đọc nhiều", '<p class="pop-empty">Khối này lấy thứ tự từ dữ liệu GA4 và <b>chỉ hiện khi đã có đủ dữ liệu</b>. Không xếp hạng thủ công.</p>', soft=True)}
{sec("Chuyên đề", "Chuyên đề nổi bật", f'<div class="topic-grid">{topics}</div>')}
{sec("Công cụ sức khỏe", "Theo dõi sức khỏe tại nhà", f'<div class="tool-grid">{tool_html}</div>', soft=True)}
{sec("Đội ngũ chuyên môn", "Tác giả và duyệt chuyên môn", f"""<div class="team-card"><span class="avatar">{ic(A, "user", "lg")}</span><div>
  <h3>{E(L.AUTHOR["name"])}</h3><p class="muted">{E(L.AUTHOR["dept"])} · {E(L.AUTHOR["org"])}</p>
  <span class="role">Tác giả</span><span class="role">Duyệt chuyên môn</span>
  <p style="margin-top:10px">Tác giả {n_art} bài chuyên đề trong chuyên mục Tiêu hóa.</p>
  <p style="margin-top:12px"><a class="btn ghost sm" href="#">Xem hồ sơ bác sĩ</a></p></div></div>""")}
</main>'''
    page += footer() + "</body></html>\n"
    (OUT / "trang-chu.html").write_text(page, encoding="utf-8")


def article():
    src = (ROOT / "kien-thuc-tieu-hoa/ro-hau-mon-mach-luon/index.html").read_text(encoding="utf-8")
    src = src.replace('<link rel="stylesheet" href="../../assets/style.css">',
                      '<link rel="stylesheet" href="../../assets/style.css"><link rel="stylesheet" href="mockup.css">', 1)
    src = re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex, nofollow">', src, count=1)
    i, j = src.index('<div class="topbar">'), src.index("</header>") + len("</header>")
    src = src[:i] + banner("Trang bài viết (bài Rò hậu môn)") + header("Kiến thức y khoa") + src[j:]
    k = src.index('<div class="person">')
    k2 = src.index("</div></div>", k) + len("</div></div>")
    combined = (f'<div class="v2-reviewer"><span class="avatar">{ic(A, "badge-check")}</span><div>'
                f'<small>Tác giả và duyệt chuyên môn · {E(L.AUTHOR_AFFIL)}</small><b>{E(L.AUTHOR["name"])}</b>'
                f'<span class="pending">Ngày duyệt: hiển thị sau khi bác sĩ xác nhận</span></div></div>')
    src = src[:k] + combined + src[k2:]
    f1, f2 = src.index('<footer class="site-footer">'), src.index("</footer>") + len("</footer>")
    src = src[:f1] + footer() + src[f2:]
    (OUT / "bai-viet.html").write_text(src, encoding="utf-8")


if __name__ == "__main__":
    home()
    article()
    print("Đã tạo", OUT / "trang-chu.html", "và", OUT / "bai-viet.html")
