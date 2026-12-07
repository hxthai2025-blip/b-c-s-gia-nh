#!/usr/bin/env python3
"""Bài mới (không thuộc 14 bài cũ) do chủ website cung cấp, chuyển từ Markdown sang bản ghi nhập WordPress.

Nguồn: _tools/content/<slug>.md  (gói bàn giao của chủ website, giữ nguyên chữ).
Mọi bài ở đây luôn là BẢN NHÁP (draft_only) và KHÔNG có người duyệt / ngày duyệt cho đến khi bác sĩ xác nhận.
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "_tools/content"


def inline(t: str) -> str:
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" rel="noopener nofollow" target="_blank">\1</a>', t)
    return t


def parse(slug: str, meta: dict) -> dict:
    lines = (SRC / f"{slug}.md").read_text(encoding="utf-8").splitlines()
    sections, cur = [], None  # (heading, [lines])
    summary = ""
    for ln in lines:
        if ln.startswith("# "):
            continue
        if ln.startswith("## "):
            cur = [ln[3:].strip(), []]
            sections.append(cur)
            continue
        if cur is None:
            if ln.startswith("> **Tóm tắt:**"):
                summary = ln.split("**Tóm tắt:**", 1)[1].strip()
            continue
        cur[1].append(ln)

    content, faq, refs = [], [], []
    for head, body in sections:
        if head.startswith("10. Câu hỏi thường gặp"):
            q = None
            for ln in body:
                if ln.startswith("### "):
                    q = [ln[4:].strip(), ""]
                    faq.append(q)
                elif ln.strip() and q is not None:
                    q[1] = (q[1] + " " + ln.strip()).strip()
            continue
        if head == "Tài liệu tham khảo":
            for ln in body:
                m = re.match(r"- (.+)", ln)
                if m:
                    refs.append(inline(m.group(1)))
            continue
        if head.startswith("Lời khuyên") or head.startswith("Tài liệu"):
            pass
        # Dòng cuối "Bài viết cung cấp..." là tuyên bố miễn trừ, theme đã tự hiển thị.
        out = [f"<h2>{inline(re.sub(r'^\d+\.\s*', '', head))}</h2>"]
        for ln in body:
            s = ln.strip()
            if not s or s.startswith("*Bài viết cung cấp"):
                continue
            m = re.match(r"!\[([^\]]*)\]\(assets/([^)]+)\)", s)
            if m:
                out.append(
                    f'<figure><img src="/assets/img/soi-tui-mat/{m.group(2)}" alt="{html.escape(m.group(1))}" loading="lazy" decoding="async">'
                    f"<figcaption>{html.escape(m.group(1))} (hình minh họa)</figcaption></figure>"
                )
            else:
                out.append(f"<p>{inline(s)}</p>")
        content.append("\n".join(out))

    hero_alt = re.search(r"!\[([^\]]*)\]\(assets/soi-tui-mat-giai-phau\.webp\)", "\n".join(lines)).group(1)
    return dict(
        slug=slug,
        title=meta["title"],
        excerpt=summary,
        content="\n\n".join(content),
        summary=[summary],
        faq=faq,
        references=refs,
        read_time="8–10 phút",
        published="2026-12-07",
        modified="2026-12-07",
        series="",
        series_order=0,
        category="gan-mat-tuy",
        featured=False,
        draft_only=True,
        hero=dict(url="/assets/img/soi-tui-mat/soi-tui-mat-giai-phau.webp", alt=hero_alt, caption=hero_alt + " (hình minh họa)"),
        seo_title=meta["seo_title"],
        seo_description=meta["seo_description"],
    )


T = "Sỏi túi mật: Nguyên nhân, dấu hiệu nhận biết, chẩn đoán và điều trị"
D = "Sỏi túi mật có nguy hiểm không? Tìm hiểu nguyên nhân, triệu chứng, cách chẩn đoán, điều trị, chế độ ăn và khi nào cần phẫu thuật."
ARTICLES = [
    dict(slug="soi-tui-mat-nguyen-nhan-trieu-chung-dieu-tri", title=T, seo_title=T, seo_description=D),
]


def new_articles():
    return [parse(a["slug"], a) for a in ARTICLES]


if __name__ == "__main__":
    for a in new_articles():
        print(a["slug"], len(a["content"]), "faq", len(a["faq"]), "refs", len(a["references"]))
