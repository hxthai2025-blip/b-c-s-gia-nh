#!/usr/bin/env python3
"""Xuất 14 bài chuyên đề hiện có (đã build thành HTML) sang JSON để nhập vào WordPress.

Kết quả: _wordpress/plugins/family-doctor-core/import/articles.json
Giữ nguyên: nội dung, tiêu đề, slug, ngày đăng và cập nhật, tóm tắt, câu hỏi thường gặp, tài liệu tham khảo,
tiêu đề và mô tả SEO, thứ tự trong chuyên đề. Không thêm bất kỳ thông tin mới nào.

Chạy từ thư mục gốc:  python3 _tools/export_wp_content.py
"""
import json
import pathlib
import re
import sys

from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "_tools"))
import build_gerd as g  # noqa: E402
import wp_new_pages as npg  # noqa: E402
import wp_new_articles as nart  # noqa: E402
import build_ro as r  # noqa: E402
import tri_content as tc  # noqa: E402

OUT = ROOT / "_wordpress/plugins/family-doctor-core/import/articles.json"
BASE = "kien-thuc-tieu-hoa"
SITE = "https://bacsi115.com"

# thứ tự trong chuyên đề: (slug) -> (chuyên đề, số thứ tự)
SERIES = {}
for a in g.ARTICLES:
    SERIES[a["slug"]] = ("gerd", a["n"])
for a in tc.ARTICLES:
    SERIES[a["slug"]] = ("hau-mon-truc-trang", a["n"])
SERIES[r.ART["slug"]] = ("hau-mon-truc-trang", r.ART["n"])

FEATURED = {
    "gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day",
    "benh-tri-la-gi-nguyen-nhan-trieu-chung-dieu-tri",
    "ro-hau-mon-mach-luon",
    "barrett-thuc-quan-la-gi-nguy-co-ung-thu-theo-doi",
}


def absolutize(html: str) -> str:
    """Đổi đường dẫn tương đối của trang tĩnh thành đường dẫn gốc để chạy được trong WordPress."""
    html = re.sub(r'(src|href|srcset)="(?:\.\./)+assets/', r'\1="/assets/', html)
    html = re.sub(r'href="\.\./([a-z0-9-]+)/"', rf'href="/{BASE}/\1/"', html)
    html = html.replace('href="../#gerd"', 'href="/chuyen-de/gerd/"').replace('href="../#tri"', 'href="/chuyen-de/hau-mon-truc-trang/"')
    html = html.replace('href="../#hau-mon"', 'href="/chuyen-de/hau-mon-truc-trang/"')
    return html


def inner(el) -> str:
    return "".join(str(c) for c in el.children)


def export_one(slug: str) -> dict:
    p = ROOT / BASE / slug / "index.html"
    s = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")
    ld = [json.loads(x.string) for x in s.find_all("script", type="application/ld+json")]
    page = next(d for d in ld if d.get("@type") == "MedicalWebPage")
    art = s.select_one("article.article")

    summary = [li.get_text(" ", strip=True) for li in art.select("section.summary li")]
    faq = [(d.summary.get_text(" ", strip=True), d.p.get_text(" ", strip=True)) for d in art.select("section.faq details")]
    refs = [absolutize(inner(li).strip()) for li in art.select("section.refs-block ol.refs li")]
    for x in art.select("section.summary, nav.toc, section.faq, section.refs-block, section.related, section.author-box, p.disclaimer-box, nav.pager"):
        x.decompose()
    body = []
    for child in art.find_all(recursive=False):
        if child.name == "section":
            body.append(inner(child).strip())
        else:
            body.append(str(child))
    content = absolutize("\n\n".join(b for b in body if b))

    hero = s.select_one(".art-hero img")
    cap = s.select_one(".art-hero .media-cap")
    hero_src = re.sub(r"^(?:\.\./)+assets/", "/assets/", hero["src"]) if hero else ""
    # Hình WebP (nếu có) không dùng cho ảnh đầu bài; dùng tệp gốc trong thẻ img.
    desc = s.find("meta", attrs={"name": "description"})["content"]
    title_tag = s.title.get_text(strip=True)
    series, order = SERIES[slug]
    return dict(
        slug=slug,
        title=s.find("h1").get_text(" ", strip=True),
        excerpt=s.select_one(".art-head .sapo").get_text(" ", strip=True),
        content=content,
        summary=summary,
        faq=faq,
        references=refs,
        read_time=re.sub(r"\s*đọc\s*$", "", (s.select_one(".dates span:last-child").get_text(" ", strip=True))),
        published=page["datePublished"],
        modified=page["dateModified"],
        series=series,
        series_order=order,
        category="kien-thuc-tieu-hoa",
        featured=slug in FEATURED,
        hero=dict(url=hero_src, alt=hero.get("alt", "") if hero else "", caption=cap.get_text(" ", strip=True) if cap else ""),
        seo_title=title_tag,
        seo_description=desc,
    )


PAGES = ["chinh-sach-bien-tap", "chinh-sach-bao-mat", "mien-tru-trach-nhiem", "ung-ho"]


def export_page(slug: str) -> dict:
    p = ROOT / slug / "index.html"
    s = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")
    art = s.select_one(".art-body article") or s.select_one(".art-body .wrap")
    for x in art.select("script"):
        x.decompose()
    for x in art.select("button.copy svg"):
        x.decompose()
    html = inner(art).strip()
    html = re.sub(r'(src|href|srcset)="(?:\.\./)+assets/', r'\1="/assets/', html)
    html = re.sub(r'href="\.\./([a-z0-9-]+)/"', r'href="/\1/"', html)
    return dict(
        slug=slug,
        title=s.find("h1").get_text(" ", strip=True),
        excerpt=s.select_one(".art-head .sapo").get_text(" ", strip=True),
        content=html,
        seo_title=s.title.get_text(strip=True),
        seo_description=s.find("meta", attrs={"name": "description"})["content"],
    )


def main():
    pages = [export_page(sl) for sl in PAGES]
    # Trang mới / trang cập nhật do Claude soạn (bản nháp cho chủ website duyệt)
    by_slug = {x["slug"]: x for x in pages}
    for np_ in npg.PAGES:
        if np_["slug"] in by_slug:
            by_slug[np_["slug"]].update(np_)
        else:
            pages.append(dict(np_))
    (OUT.parent / "pages.json").write_text(json.dumps(pages, ensure_ascii=False, indent=1), encoding="utf-8")
    for pg in pages:
        print("page", pg["slug"], len(pg["content"]), "bytes")
    slugs = sorted(SERIES, key=lambda k: (SERIES[k][0], SERIES[k][1]))
    data = [export_one(sl) for sl in slugs]
    data += nart.new_articles()  # bài mới: luôn là bản nháp, chưa có người duyệt
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    for d in data:
        print(f'{d["series"]:20} {d["series_order"]} {d["slug"][:52]:52} words={len(re.findall(r"\w+", re.sub("<[^>]+>", " ", d["content"]))):5} sum={len(d["summary"])} faq={len(d["faq"])} refs={len(d["references"])}')
    print("->", OUT, OUT.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
