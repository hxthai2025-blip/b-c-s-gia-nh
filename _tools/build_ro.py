#!/usr/bin/env python3
"""Bài RÒ HẬU MÔN (MẠCH LƯƠN), soạn theo file "Bai_viet_Ro_hau_mon_SEO_Family_Doctor.md" kèm infographic.

Infographic do người dùng cung cấp (giữ nguyên nội dung); các hình SVG còn lại do Family Doctor vẽ.
Chạy:  python3 _tools/build_all.py   (tạo toàn site)
"""
import html
import re

import build_gerd as g
import layout as L
import tri_content as tc

E = html.escape
SITE = g.SITE
OUT = g.OUT
IMG = "assets/img/ro-hau-mon"
IMG_DIR = g.ROOT / IMG
SERIES_NAME = "Bệnh lý hậu môn – trực tràng"
SERIES_TITLE = "Chuyên đề hậu môn – trực tràng"
TAG = "Hậu môn – trực tràng"

PUBLISHED = "2026-11-28"
MODIFIED = "2026-11-28"

REFS = [
    "Gaertner WB, Burgess PL, Davids JS, et al. The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Anorectal Abscess, Fistula-in-Ano, and Rectovaginal Fistula. <i>Diseases of the Colon &amp; Rectum</i>. 2022;65(8):964–985. doi:10.1097/DCR.0000000000002473.",
    'NHS. Anal fistula. <a href="https://www.nhs.uk/conditions/anal-fistula/" target="_blank" rel="noopener">nhs.uk/conditions/anal-fistula</a>',
    'NHS. Anal fistula – Treatment. <a href="https://www.nhs.uk/conditions/anal-fistula/treatment/" target="_blank" rel="noopener">nhs.uk/conditions/anal-fistula/treatment</a>',
]

TRI = {a["n"]: a for a in tc.ARTICLES}
TRI1 = f'../{TRI[1]["slug"]}/'


def ul(items):
    return '<ul class="list">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


INFOGRAPHIC = dict(
    src=f"{IMG}/infographic-ro-hau-mon.png", w=1536, h=1024,
    alt="Infographic Family Doctor giải thích rò hậu môn: giải phẫu, nguyên nhân, triệu chứng, chẩn đoán, điều trị và chăm sóc sau phẫu thuật.",
    cap="Sơ đồ minh họa kiến thức cơ bản về rò hậu môn. Phương pháp điều trị phụ thuộc đường rò và mức độ liên quan cơ thắt.")

ART = dict(
    n=8, slug="ro-hau-mon-mach-luon",
    h1="Rò hậu môn (mạch lươn): Dấu hiệu nhận biết, nguyên nhân và cách điều trị",
    short="Rò hậu môn (mạch lươn)",
    seo="Rò hậu môn (mạch lươn): Dấu hiệu, nguyên nhân và điều trị",
    desc="Rò hậu môn (mạch lươn) thường gây chảy mủ, đau và sưng tái phát. Tìm hiểu nguyên nhân, dấu hiệu, cách chẩn đoán, điều trị và chăm sóc sau mổ.",
    subtitle="Rò hậu môn thường hình thành sau một đợt áp xe hậu môn, gây chảy dịch hoặc mủ kéo dài, đau tức và tái đi tái lại. Hiểu đúng bệnh giúp bạn đi khám đúng lúc và chọn cách điều trị phù hợp.",
    read="7–9 phút",
    summary=[
        "Rò hậu môn là đường thông bất thường nối ống hậu môn hoặc trực tràng thấp với da quanh hậu môn, thường hình thành sau áp xe hậu môn.",
        "Dấu hiệu thường gặp: lỗ nhỏ cạnh hậu môn chảy mủ hoặc dịch kéo dài, sưng đau tái đi tái lại, ngứa và kích ứng da.",
        "Đường rò đã hình thành thường không tự lành; thuốc bôi hoặc thuốc uống đơn thuần không làm biến mất đường rò.",
        "Phương pháp điều trị tùy đường rò và mức độ liên quan cơ thắt; mục tiêu là xử lý đường rò và bảo tồn chức năng kiểm soát đại tiện.",
        "Đi khám khẩn cấp khi sốt, rét run, đau tăng nhanh hoặc sưng đỏ lan rộng.",
    ],
    intro=("<p>Rò hậu môn, còn được gọi dân gian là <b>mạch lươn</b>, là bệnh lý vùng hậu môn – trực tràng có thể gây chảy dịch hoặc chảy mủ kéo dài, "
           "đau tức và tái đi tái lại. Bệnh thường hình thành sau một ổ áp xe hậu môn. Nếu không được đánh giá và điều trị đúng cách, "
           "đường rò có thể tồn tại dai dẳng hoặc xuất hiện thêm nhánh rò.</p>"
           "<p>Bài viết dưới đây giúp bạn hiểu rò hậu môn là gì, nhận biết dấu hiệu thường gặp, khi nào cần đi khám và các phương pháp điều trị hiện nay.</p>"),
    sections=[
        ("Rò hậu môn là gì?",
         "<p>Rò hậu môn là một đường thông bất thường nối từ ống hậu môn hoặc trực tràng thấp đến vùng da quanh hậu môn. "
         "Đường rò thường có một lỗ trong ở phía ống hậu môn và một hoặc nhiều lỗ ngoài trên da.</p>"
         "<p>Có thể hình dung đường rò như một “đường hầm” nhỏ dưới da. Dịch viêm hoặc mủ từ bên trong có thể thoát ra ngoài qua lỗ rò, "
         "khiến vùng hậu môn thường xuyên ẩm ướt hoặc chảy dịch.</p>"
         "<p><b>Rò hậu môn thường không tự khỏi hoàn toàn</b>, bởi đường thông bất thường có thể vẫn tồn tại dù triệu chứng tạm thời giảm.</p>"),
        ("Vì sao bị rò hậu môn?",
         "<p>Nguyên nhân thường gặp nhất là nhiễm trùng các tuyến nhỏ nằm trong ống hậu môn. Khi tuyến bị tắc và nhiễm trùng, "
         "mủ có thể tích tụ tạo thành áp xe hậu môn.</p>"
         "<p>Sau khi áp xe tự vỡ hoặc được rạch dẫn lưu, một đường thông bất thường đôi khi vẫn còn lại giữa ống hậu môn và da. "
         "Đường thông này hình thành rò hậu môn.</p>"
         "<p>Một số tình trạng khác cũng có thể liên quan, chẳng hạn:</p>"
         + ul(["Bệnh Crohn.", "Chấn thương hoặc phẫu thuật vùng hậu môn – trực tràng.", "Một số nhiễm trùng đặc biệt hoặc bệnh lý ít gặp khác."])
         + "<p>Không phải mọi trường hợp áp xe hậu môn đều tiến triển thành rò, nhưng người từng bị áp xe cần theo dõi nếu vùng hậu môn "
           "tiếp tục chảy dịch hoặc sưng đau tái phát.</p>"),
        ("Dấu hiệu nhận biết rò hậu môn",
         "<p>Triệu chứng có thể khác nhau tùy vị trí, độ dài và mức độ phức tạp của đường rò. Những biểu hiện thường gặp gồm:</p>"
         + ul(["<b>Chảy mủ hoặc dịch kéo dài:</b> thường thấy ở một lỗ nhỏ cạnh hậu môn; dịch có thể có mùi khó chịu.",
               "<b>Đau hoặc tức vùng hậu môn:</b> có thể tăng khi ngồi lâu, đi đại tiện hoặc khi vùng rò bị bít tắc.",
               "<b>Sưng đau tái đi tái lại:</b> vùng da quanh hậu môn có lúc nổi cục, đau; sau đó chảy mủ và giảm đau.",
               "<b>Ngứa, kích ứng da:</b> do dịch rò làm vùng da xung quanh luôn ẩm ướt.",
               "<b>Có lỗ nhỏ cạnh hậu môn:</b> đôi khi nhìn thấy lỗ rò hoặc sẹo cũ trên da."])
         + "<p>Một số người có giai đoạn triệu chứng giảm rõ khi dịch thoát ra được. Tuy nhiên, điều đó không đồng nghĩa đường rò đã lành.</p>"
         + f'<p>Rò hậu môn và <a href="{TRI1}">bệnh trĩ</a> là hai bệnh khác nhau, dù đều gây khó chịu ở vùng hậu môn. Hình dưới đây giúp bạn phân biệt những điểm chính.</p>'),
        ("Rò hậu môn có nguy hiểm không?",
         "<p>Rò hậu môn thường không phải bệnh đe dọa tính mạng ngay lập tức, nhưng có thể ảnh hưởng đáng kể đến sinh hoạt và chất lượng cuộc sống.</p>"
         "<p>Nếu kéo dài, bệnh có thể gây:</p>"
         + ul(["Nhiễm trùng và áp xe tái phát.", "Đau, chảy dịch dai dẳng, kích ứng da.", "Hình thành đường rò phức tạp hoặc nhiều nhánh.",
               "Khó khăn trong điều trị, đặc biệt khi đường rò liên quan nhiều đến cơ thắt hậu môn."])
         + "<p>Một vấn đề quan trọng trong điều trị là <b>vừa xử lý được đường rò, vừa bảo tồn chức năng kiểm soát đại tiện</b>. "
           "Vì vậy, người bệnh không nên tự ý chích, nặn hoặc dùng thuốc theo truyền miệng.</p>"),
        ("Bác sĩ chẩn đoán rò hậu môn như thế nào?",
         "<p>Bác sĩ sẽ hỏi về thời điểm xuất hiện triệu chứng, tiền sử áp xe hoặc phẫu thuật vùng hậu môn, sau đó thăm khám vùng hậu môn – trực tràng.</p>"
         "<p>Tùy trường hợp, bác sĩ có thể chỉ định:</p>"
         + ul(["<b>Khám hậu môn – trực tràng:</b> tìm lỗ rò ngoài, vùng sẹo, điểm đau hoặc ổ áp xe.",
               "<b>MRI vùng chậu:</b> giúp xác định hướng đi, các nhánh rò và mối liên quan với cơ thắt; thường hữu ích khi nghi ngờ rò phức tạp hoặc tái phát.",
               "<b>Siêu âm nội hậu môn:</b> hỗ trợ đánh giá đường rò và cấu trúc cơ thắt ở những trường hợp phù hợp.",
               "<b>Thăm dò dưới gây mê:</b> có thể được thực hiện khi cần đánh giá đầy đủ đường rò hoặc kết hợp điều trị."])
         + "<p>Không phải người bệnh nào cũng cần tất cả các xét nghiệm trên. Bác sĩ sẽ lựa chọn dựa trên kết quả khám và mức độ nghi ngờ bệnh phức tạp.</p>"),
        ("Rò hậu môn điều trị như thế nào?",
         "<p>Điều trị chủ yếu là phẫu thuật hoặc thủ thuật nhằm xử lý đường rò và kiểm soát nhiễm trùng. "
         "<b>Không có một phương pháp duy nhất phù hợp cho mọi trường hợp.</b> Việc lựa chọn phụ thuộc vào đường rò đi qua cơ thắt bao nhiêu, "
         "có nhánh phụ hay không, tình trạng viêm và sức khỏe người bệnh.</p>"
         "<p>Một số phương pháp thường được sử dụng:</p>"
         "<h3>Mở đường rò (fistulotomy)</h3>"
         "<p>Bác sĩ mở đường rò để tạo thành một rãnh giúp vết thương lành dần từ đáy lên. Phương pháp này thường được cân nhắc với đường rò đơn giản, "
         "ít liên quan đến cơ thắt.</p>"
         "<h3>Đặt dây seton</h3>"
         "<p>Một sợi dây chuyên dụng được luồn qua đường rò để duy trì dẫn lưu hoặc hỗ trợ điều trị theo kế hoạch. Seton thường được cân nhắc "
         "trong một số trường hợp rò phức tạp hoặc có nguy cơ ảnh hưởng chức năng cơ thắt.</p>"
         "<h3>Kỹ thuật bảo tồn cơ thắt</h3>"
         "<p>Với đường rò phức tạp, bác sĩ có thể cân nhắc các kỹ thuật như LIFT hoặc vạt niêm mạc – cơ (advancement flap). "
         "Mục tiêu là xử lý đường rò trong khi hạn chế tối đa tổn thương cơ thắt.</p>"
         "<p>Các kỹ thuật khác có thể được lựa chọn ở từng trung tâm và từng trường hợp cụ thể. Hiệu quả và nguy cơ tái phát khác nhau; "
         "người bệnh nên trao đổi với bác sĩ phẫu thuật hậu môn – trực tràng về lợi ích, hạn chế và khả năng cần can thiệp thêm.</p>"
         '<div class="alert info"><div><b>Lưu ý</b>Kháng sinh có thể cần thiết khi có nhiễm trùng phù hợp, nhưng thường không thể thay thế việc xử lý đường rò. '
         "Thuốc bôi hoặc thuốc uống đơn thuần không làm biến mất đường rò đã hình thành.</div></div>"),
        ("Chăm sóc sau điều trị",
         "<p>Sau phẫu thuật, người bệnh cần thực hiện đúng hướng dẫn của bác sĩ. Một số nguyên tắc thường được khuyến nghị:</p>"
         + ul(["Giữ vùng hậu môn sạch và khô; vệ sinh nhẹ nhàng sau đại tiện.", "Ngâm hậu môn nước ấm nếu được bác sĩ hướng dẫn.",
               "Uống đủ nước, ăn đủ chất xơ để hạn chế táo bón và rặn mạnh.", "Dùng thuốc, thay gạc và chăm sóc vết thương theo đúng chỉ định.",
               "Tái khám đúng lịch để đánh giá quá trình lành thương và phát hiện sớm dấu hiệu tái phát."])
         + "<p>Thời gian hồi phục tùy thuộc phương pháp điều trị, kích thước vết thương và đặc điểm đường rò. "
           "Không nên tự ý ngừng chăm sóc hoặc bỏ tái khám chỉ vì đã hết chảy dịch.</p>"),
        ("Khi nào cần đi khám sớm?",
         "<p>Bạn nên khám chuyên khoa ngoại hậu môn – trực tràng nếu có một trong các biểu hiện:</p>"
         + ul(["Lỗ nhỏ cạnh hậu môn chảy mủ hoặc dịch kéo dài.", "Sưng đau quanh hậu môn tái đi tái lại.",
               "Từng bị áp xe hậu môn và hiện vẫn còn chảy dịch.", "Đau hậu môn kéo dài hoặc có khối sưng bất thường."])
         + '<div class="alert danger"><div><b>Cần đi khám khẩn cấp</b>nếu sốt, rét run, đau tăng nhanh, sưng đỏ lan rộng, mệt lả hoặc có biểu hiện '
           "nhiễm trùng toàn thân. Đây có thể là dấu hiệu áp xe hoặc nhiễm trùng tiến triển.</div></div>"),
        ("Lời khuyên từ Family Doctor",
         "<p>Nếu vùng hậu môn có lỗ nhỏ chảy dịch, mủ hoặc sưng đau tái đi tái lại, đừng ngại đi khám. Phát hiện đúng đường rò và lựa chọn "
         "phương pháp điều trị phù hợp giúp kiểm soát nhiễm trùng, hạn chế tái phát và bảo tồn chức năng cơ thắt.</p>"),
    ],
    faq=[
        ("Rò hậu môn có tự khỏi không?",
         "Đa số đường rò đã hình thành không tự lành hoàn toàn. Triệu chứng có thể giảm khi dịch thoát ra, nhưng đường rò vẫn có thể tồn tại và gây tái phát."),
        ("Rò hậu môn có phải lúc nào cũng cần phẫu thuật?",
         "Phần lớn trường hợp cần một hình thức can thiệp để xử lý đường rò. Phương pháp cụ thể tùy loại rò và nguy cơ ảnh hưởng cơ thắt. Bác sĩ sẽ đánh giá trước khi quyết định."),
        ("Rò hậu môn có tái phát sau mổ không?",
         "Có thể. Nguy cơ phụ thuộc vào độ phức tạp, các nhánh rò, bệnh lý nền và phương pháp điều trị. Tái khám đúng lịch giúp phát hiện sớm vấn đề."),
        ("Mổ rò hậu môn có gây són phân không?",
         "Một số phương pháp có nguy cơ ảnh hưởng khả năng kiểm soát đại tiện, nhất là khi đường rò liên quan nhiều đến cơ thắt. Vì vậy, bác sĩ cần xác định giải phẫu đường rò và lựa chọn kỹ thuật phù hợp nhằm bảo tồn cơ thắt tối đa."),
        ("Rò hậu môn có liên quan đến bệnh trĩ không?",
         "Đây là hai bệnh lý khác nhau. Trĩ là tình trạng các đệm mạch máu vùng hậu môn – trực tràng bị giãn và triệu chứng thường là chảy máu, sa búi trĩ hoặc khó chịu. Rò hậu môn là đường thông bất thường, thường biểu hiện bằng lỗ cạnh hậu môn chảy dịch hoặc mủ. Cần khám để phân biệt chính xác."),
    ],
    # Ảnh đại diện (đầu bài) – không lặp lại trong thân bài
    hero=("ro-giai-phau-duong-ro.svg",
          "Minh họa rò hậu môn và đường rò cạnh ống hậu môn: lỗ trong ở ống hậu môn, đường rò đi qua cơ thắt và lỗ ngoài trên da",
          "Đường rò nối lỗ trong (trong ống hậu môn) với lỗ ngoài trên da cạnh hậu môn, có thể đi xuyên qua cơ thắt."),
    # Hình trong thân bài: tiêu đề mục → [(tệp, alt, chú thích, vị trí)]  vị trí: "p1" = sau đoạn đầu, "end" = cuối mục
    figs={
        "Rò hậu môn là gì?": [(INFOGRAPHIC, "end")],
        "Dấu hiệu nhận biết rò hậu môn": [(("ro-hau-mon-va-tri-khac-nhau.svg",
                                            "Bảng so sánh rò hậu môn và bệnh trĩ: bản chất, biểu hiện thường gặp và điểm cần nhớ",
                                            "Rò hậu môn và bệnh trĩ là hai bệnh khác nhau; cần bác sĩ khám để phân biệt chính xác."), "end")],
        "Rò hậu môn điều trị như thế nào?": [(("ro-lua-chon-dieu-tri.svg",
                                               "Sơ đồ các hướng điều trị rò hậu môn: mở đường rò, đặt dây seton và kỹ thuật bảo tồn cơ thắt",
                                               "Lựa chọn phương pháp tùy đường rò đi qua cơ thắt bao nhiêu, có nhánh phụ hay không, tình trạng viêm và sức khỏe người bệnh."), "p2")],
        "Chăm sóc sau điều trị": [(("ro-cham-soc-sau-mo.svg",
                                    "Năm việc cần làm sau điều trị rò hậu môn: giữ sạch khô, ngâm nước ấm khi được hướng dẫn, đủ nước và chất xơ, dùng thuốc thay gạc đúng chỉ định, tái khám đúng lịch",
                                    "Chăm sóc sau điều trị theo hướng dẫn cụ thể của bác sĩ."), "end")],
        "Khi nào cần đi khám sớm?": [(("ro-khi-nao-di-kham.svg",
                                       "Các dấu hiệu nên đi khám chuyên khoa và các dấu hiệu cần đi khám khẩn cấp khi nghi rò hậu môn",
                                       "Sốt, đau tăng nhanh hoặc sưng đỏ lan rộng cần được khám khẩn cấp."), "p1")],
    },
)
ARTICLES = [ART]
# Chuyên đề hậu môn – trực tràng = 7 bài trĩ (Bài 1–7) + rò hậu môn (Bài 8); URL các bài giữ nguyên
HM = tc.ARTICLES + [ART]
HM_BY_N = {a["n"]: a for a in HM}


def _svg_size(f):
    m = re.search(r'viewBox="0 0 (\d+) (\d+)"', (IMG_DIR / f).read_text(encoding="utf-8"))
    return int(m.group(1)), int(m.group(2))


def _fig(spec):
    if isinstance(spec, dict):  # infographic PNG (có bản WebP)
        return g.inline_fig("../../", spec["src"], spec["alt"], spec["cap"], "Infographic: Family Doctor", spec["w"], spec["h"])
    f, alt, cap = spec
    w, h = _svg_size(f)
    return g.inline_fig("../../", f"{IMG}/{f}", alt, cap, "", w, h)


def featured_of(a=ART):
    f, alt, cap = a["hero"]
    w, h = _svg_size(f)
    return dict(src=f"{IMG}/{f}", alt=alt, w=w, h=h, webp=None, caption=E(cap), credit="Hình vẽ: Family Doctor")


def _insert(sec, fig, pos):
    if pos == "end":
        return sec + fig
    k = int(pos[1:])
    i = -1
    for _ in range(k):
        i = sec.find("</p>", i + 1)
        if i < 0:
            return sec + fig
    return sec[:i + 4] + fig + sec[i + 4:]


def related():
    return [dict(url=f'../{TRI[n]["slug"]}/', title=TRI[n]["h1"], desc=TRI[n]["desc"], tag=f"{TAG} · Bài {n}") for n in (1, 4, 7)]


def build_article(a=ART):
    url = f"{SITE}/kien-thuc-tieu-hoa/{a['slug']}/"
    featured = featured_of(a)
    toc, body = [], [f'<section>{a["intro"]}</section>']
    for title, text in a["sections"]:
        sid = g.slugify(title)
        toc.append((sid, title))
        sec = text
        for spec, pos in a["figs"].get(title, []):
            sec = _insert(sec, _fig(spec), pos)
        body.append(f'<section><h2 id="{sid}">{E(title)}</h2>{sec}</section>')
    toc += [("hoi-dap", "Câu hỏi thường gặp"), ("tai-lieu-tham-khao", "Tài liệu tham khảo")]
    crumbs = [("Trang chủ", "../../"), ("Kiến thức tiêu hóa", "../"), ("Hậu môn – trực tràng", "../#hau-mon"), (a["short"], None)]
    crumbs_abs = [("Trang chủ", SITE + "/"), ("Kiến thức tiêu hóa", SITE + "/kien-thuc-tieu-hoa/"), (a["h1"], url)]
    ld, _ = g.schema_of(a, url, featured, PUBLISHED, MODIFIED, SERIES_NAME, crumbs_abs, a["faq"])
    og = f"{SITE}/{IMG}/infographic-ro-hau-mon-og.jpg"
    ld[0]["image"] = og
    ld[0]["about"] = {"@type": "MedicalCondition", "name": "Rò hậu môn", "alternateName": ["Mạch lươn", "Anal fistula", "Fistula-in-ano"]}
    ld[0]["keywords"] = "rò hậu môn, mạch lươn, triệu chứng rò hậu môn, điều trị rò hậu môn, áp xe hậu môn, phẫu thuật rò hậu môn"
    page = L.article_page("../../", url=url, seo_title=a["seo"] + " | Family Doctor", desc=a["desc"], crumbs=crumbs,
                          category=("Tiêu hóa · Hậu môn – trực tràng", "../#hau-mon"), h1=a["h1"], sapo=a["subtitle"],
                          published=PUBLISHED, modified=MODIFIED, read_time=a["read"] + " đọc",
                          featured=featured, summary=[E(x) for x in a["summary"]], toc=toc, sections_html="".join(body),
                          faq=a["faq"], refs=REFS, related=related(),
                          series_title=SERIES_TITLE, series_items=g.series_items(a, HM),
                          pager=g.pager_of(a, HM_BY_N), ld=ld, og_image=og)
    d = OUT / a["slug"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page, encoding="utf-8")


def build_all_articles():
    for a in ARTICLES:
        build_article(a)


if __name__ == "__main__":
    build_all_articles()
    print("Đã tạo bài rò hậu môn")
