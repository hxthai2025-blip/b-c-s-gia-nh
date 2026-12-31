#!/usr/bin/env python3
"""Sinh data/articles.json cho plugin fd-bai-moi (39 bài: 3 bài ưu tiên, 2 bài cơ xương khớp, Đợt 2, Đợt 3, chuyên đề Ung thư đại tràng, chuyên đề Ung thư dạ dày, chuyên đề Khám sức khỏe và tầm soát, chuyên đề Hậu môn nhân tạo).

Chạy: python3 _wordpress/plugins/fd-bai-moi/_src/bai_viet.py
{IMG} được plugin thay bằng đường dẫn thư mục img/ của plugin khi nhập.
Tài liệu tham khảo chỉ gồm nguồn đã kiểm tra (DOI qua Crossref, trang NICE).
"""
import json
import pathlib
import re

OUT = pathlib.Path(__file__).resolve().parents[1] / "data/articles.json"
DAY = "2026-12-16"


def fig(name, alt, cap):
    return (f'<figure><img src="{{IMG}}/{name}" alt="{alt}" loading="lazy" decoding="async" width="760">'
            f"<figcaption>{cap}</figcaption></figure>")


def ul(items):
    return '<ul class="list">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def box(kind, title, body):
    return f'<div class="alert {kind}"><div><b>{title}</b>{body}</div></div>'


def h2(i, slug, text):
    return f'<h2 id="{slug}">{i}. {text}</h2>'


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def read_time(html):
    n = len(re.sub(r"<[^>]+>", " ", html).split())
    m = max(4, round(n / 200))
    return f"{m}–{m + 2} phút"


GRAPHIC = "Đồ họa: Family Doctor, vẽ lại từ hướng dẫn được trích dẫn"

# ---------------------------------------------------------------- 1. Tăng huyết áp
HA = "".join([
    "<p>Tăng huyết áp thường không gây triệu chứng. Nhiều người chỉ biết mình bị bệnh khi đo huyết áp tình cờ, "
    "hoặc khi đã có biến chứng như đột quỵ hay nhồi máu cơ tim. Vì vậy tăng huyết áp được gọi là “kẻ giết người thầm lặng”.</p>"
    "<p>Bài viết tóm tắt cách nhận biết, đo và kiểm soát huyết áp theo các hướng dẫn mới nhất: "
    "hướng dẫn của Hội Tim mạch Hoa Kỳ và Trường môn Tim mạch Hoa Kỳ (AHA/ACC) năm 2025 "
    "và của Hội Tim mạch châu Âu (ESC) năm 2024.</p>",

    h2(1, "tang-huyet-ap-la-gi", "Tăng huyết áp là gì?"),
    "<p>Huyết áp là áp lực của dòng máu lên thành động mạch, gồm hai chỉ số: "
    "<b>tâm thu</b> (số trên, khi tim co bóp) và <b>tâm trương</b> (số dưới, khi tim nghỉ). "
    "Tăng huyết áp là khi áp lực này cao kéo dài, làm thành mạch và các cơ quan như tim, não, thận, mắt bị tổn thương dần.</p>",
    "<p>Hơn 90% trường hợp ở người lớn là tăng huyết áp <b>nguyên phát</b>, liên quan đến tuổi, di truyền và lối sống. "
    "Số còn lại là tăng huyết áp <b>thứ phát</b> do một bệnh khác gây ra.</p>",

    h2(2, "huyet-ap-bao-nhieu-la-cao", "Huyết áp bao nhiêu là cao?"),
    fig("ha-phan-loai.svg", "Bảng phân loại huyết áp người lớn theo AHA/ACC 2025: bình thường dưới 120/80, tăng 120–129, tăng huyết áp độ 1 từ 130/80, độ 2 từ 140/90, nặng trên 180/120",
        "Phân loại huyết áp đo tại phòng khám theo AHA/ACC 2025. " + GRAPHIC),
    "<p>Hai hướng dẫn lớn dùng ngưỡng hơi khác nhau:</p>",
    ul([
        "<b>AHA/ACC 2025 (Hoa Kỳ)</b>: chẩn đoán tăng huyết áp khi huyết áp từ <b>130/80 mmHg</b> trở lên.",
        "<b>ESC 2024 (châu Âu)</b>: chẩn đoán khi huyết áp phòng khám từ <b>140/90 mmHg</b> trở lên; "
        "mức 120–139/70–89 được gọi là “huyết áp tăng” và cần đánh giá thêm nguy cơ tim mạch.",
    ]),
    "<p>Điểm chung: không chẩn đoán dựa trên một lần đo. Bác sĩ cần nhiều lần đo ở các buổi khác nhau, "
    "và nên kiểm tra thêm bằng <b>đo tại nhà</b> hoặc <b>đo huyết áp 24 giờ</b>. Cách này giúp phát hiện "
    "“tăng huyết áp áo choàng trắng” (chỉ cao khi gặp bác sĩ) và “tăng huyết áp ẩn giấu” (bình thường ở phòng khám nhưng cao ở nhà).</p>",

    h2(3, "do-huyet-ap-tai-nha", "Đo huyết áp tại nhà đúng cách"),
    fig("ha-do-tai-nha.svg", "Năm bước đo huyết áp tại nhà: chuẩn bị, ngồi nghỉ 5 phút, tay đặt ngang tim, đo 2 lần cách 1 phút, đo sáng và tối trong 7 ngày",
        "Năm bước đo huyết áp tại nhà. " + GRAPHIC),
    "<p>Theo ESC 2024, nếu trung bình các lần đo tại nhà từ <b>135/85 mmHg</b> trở lên thì được xem là tăng huyết áp. "
    "Hãy mang sổ ghi hoặc ảnh chụp kết quả cho bác sĩ xem, kèm theo máy đo để bác sĩ kiểm tra độ chính xác khi cần.</p>",
    ul([
        "Chọn máy đo bắp tay tự động đã được kiểm định; vòng bít vừa cỡ tay (tay to cần vòng bít cỡ lớn).",
        "Lần khám đầu, nên đo cả hai tay. Nếu chênh lệch rõ, lần sau đo ở tay có số cao hơn.",
        "Không nên đo liên tục nhiều lần khi lo lắng: con số sẽ dao động và gây hoang mang thêm.",
    ]),

    h2(4, "ai-de-bi-tang-huyet-ap", "Ai dễ bị tăng huyết áp?"),
    ul([
        "Tuổi cao, gia đình có người bị tăng huyết áp.",
        "Ăn mặn: người Việt dùng nhiều nước mắm, bột canh, mì gói, đồ chế biến sẵn.",
        "Thừa cân, béo bụng, ít vận động.",
        "Uống nhiều rượu bia, hút thuốc lá.",
        "Ngủ ngáy to, ngưng thở khi ngủ.",
        "Đái tháo đường, bệnh thận mạn.",
        "Một số thuốc làm tăng huyết áp: thuốc giảm đau kháng viêm (NSAID), corticoid, thuốc tránh thai, "
        "thuốc chống nghẹt mũi chứa pseudoephedrine. Hãy kể cho bác sĩ mọi thuốc đang dùng, kể cả thuốc nam, thực phẩm chức năng.",
    ]),
    "<p>Bác sĩ sẽ tìm nguyên nhân thứ phát khi tăng huyết áp xuất hiện ở người trẻ, tăng đột ngột, "
    "rất khó kiểm soát dù đã dùng 3 loại thuốc, hoặc kèm kali máu thấp. Các nguyên nhân thường gặp gồm "
    "cường aldosterone nguyên phát, ngưng thở khi ngủ, bệnh thận và hẹp động mạch thận.</p>",

    h2(5, "bien-chung", "Biến chứng nếu không kiểm soát"),
    table(["Cơ quan", "Biến chứng"], [
        ["<b>Não</b>", "Đột quỵ (nhồi máu não, xuất huyết não), suy giảm trí nhớ"],
        ["<b>Tim</b>", "Dày thất trái, suy tim, nhồi máu cơ tim, rung nhĩ"],
        ["<b>Thận</b>", "Bệnh thận mạn, có thể tiến tới phải chạy thận"],
        ["<b>Mắt</b>", "Tổn thương võng mạc, giảm thị lực"],
        ["<b>Mạch máu</b>", "Phình, bóc tách động mạch chủ; bệnh động mạch chi dưới"],
    ]),
    "<p>Tin tốt là hạ huyết áp về mục tiêu giúp giảm rõ nguy cơ đột quỵ, suy tim và tử vong.</p>",

    h2(6, "xet-nghiem-ban-dau", "Khi khám, bác sĩ thường kiểm tra gì?"),
    ul([
        "Đo lại huyết áp đúng kỹ thuật, cân nặng, vòng eo.",
        "Xét nghiệm máu: đường huyết hoặc HbA1c, mỡ máu, chức năng thận (creatinin, eGFR), điện giải (natri, kali).",
        "Xét nghiệm nước tiểu, tìm albumin niệu (dấu hiệu sớm của tổn thương thận).",
        "Điện tâm đồ; siêu âm tim khi cần.",
        "Ước tính nguy cơ tim mạch 10 năm để quyết định thời điểm dùng thuốc.",
    ]),

    h2(7, "muc-tieu-huyet-ap", "Mục tiêu điều trị"),
    ul([
        "<b>AHA/ACC 2025</b>: mục tiêu dưới <b>130/80 mmHg</b> cho đa số người lớn, và khuyến khích hạ tâm thu về dưới 120 nếu dung nạp được.",
        "<b>ESC 2024</b>: mục tiêu tâm thu <b>120–129 mmHg</b> nếu người bệnh dung nạp tốt; "
        "người rất cao tuổi, suy yếu hoặc dễ choáng khi đứng dậy cần mục tiêu cá thể hóa.",
    ]),
    "<p>Hạ huyết áp từ từ, theo dõi tại nhà, và báo bác sĩ nếu chóng mặt khi đứng dậy.</p>",

    h2(8, "thay-doi-loi-song", "Thay đổi lối sống: nền tảng cho mọi người"),
    fig("ha-loi-song.svg", "Sáu thay đổi lối sống giúp hạ huyết áp: ăn nhạt, nhiều rau trái cây, vận động 150 phút mỗi tuần, giữ cân nặng, hạn chế rượu bia và bỏ thuốc lá, ngủ đủ",
        "Sáu thay đổi lối sống giúp hạ huyết áp. " + GRAPHIC),
    "<p>Ở người có huyết áp tăng nhẹ, thay đổi lối sống đôi khi đủ để đưa huyết áp về bình thường. "
    "Ở người đã uống thuốc, lối sống lành mạnh giúp giảm số thuốc cần dùng.</p>",
    ul([
        "<b>Giảm muối</b> xuống dưới 5 g mỗi ngày (khoảng 1 thìa cà phê), tính cả nước mắm, bột canh, nước chấm.",
        "<b>Tăng kali</b> từ rau, trái cây. Người bệnh thận hoặc đang dùng một số thuốc huyết áp cần hỏi bác sĩ trước, "
        "vì kali máu có thể tăng quá mức. Muối ăn thay thế có kali cũng cần hỏi trước.",
        "<b>Vận động</b> ít nhất 150 phút mỗi tuần ở mức vừa, như đi bộ nhanh, đạp xe, bơi.",
        "<b>Giảm cân</b> nếu thừa cân; vòng eo nên dưới 90 cm ở nam và dưới 80 cm ở nữ.",
        "<b>Hạn chế rượu bia</b>, tốt nhất là không uống; <b>bỏ thuốc lá</b>.",
        "<b>Ngủ đủ</b> và điều trị ngưng thở khi ngủ nếu có.",
    ]),

    h2(9, "thuoc-dieu-tri", "Thuốc điều trị tăng huyết áp"),
    "<p>Bác sĩ cân nhắc dùng thuốc dựa trên mức huyết áp và nguy cơ tim mạch. Theo AHA/ACC 2025, "
    "người bị tăng huyết áp độ 2 thường cần thuốc ngay; người độ 1 có bệnh tim mạch, đái tháo đường, bệnh thận mạn "
    "hoặc nguy cơ cao cũng nên dùng thuốc cùng với thay đổi lối sống.</p>",
    "<p>Các nhóm thuốc chính thường được dùng trước:</p>",
    ul([
        "<b>Ức chế men chuyển (ACEi)</b>, ví dụ perindopril, enalapril, hoặc <b>chẹn thụ thể angiotensin (ARB)</b>, ví dụ losartan, telmisartan.",
        "<b>Chẹn kênh canxi</b>, ví dụ amlodipin.",
        "<b>Lợi tiểu thiazide hoặc giống thiazide</b>, ví dụ indapamid, chlorthalidon.",
    ]),
    "<p>Nhiều người cần <b>2 loại thuốc</b> để đạt mục tiêu. Hướng dẫn mới khuyến khích dùng "
    "<b>viên phối hợp</b> (2 thuốc trong 1 viên) để dễ uống đều. Chẹn beta được dùng khi có chỉ định riêng "
    "như bệnh mạch vành, suy tim, rung nhĩ.</p>",
    box("warn", "Lưu ý khi dùng thuốc",
        ul([
            "Uống thuốc mỗi ngày, kể cả khi huyết áp đã về bình thường. Huyết áp tốt là nhờ thuốc, không phải đã khỏi bệnh.",
            "Không tự ngưng hoặc đổi liều. Nếu có tác dụng phụ, báo bác sĩ để đổi thuốc khác. "
            "Ví dụ: ho khan khi dùng ức chế men chuyển; phù mắt cá chân khi dùng amlodipin.",
            "Không dùng đồng thời ức chế men chuyển và chẹn thụ thể angiotensin.",
            "Hạn chế tự mua thuốc giảm đau kháng viêm (ibuprofen, diclofenac…) vì có thể làm tăng huyết áp và hại thận.",
            "Phụ nữ dự định mang thai cần báo bác sĩ, vì ức chế men chuyển và chẹn thụ thể angiotensin không dùng khi có thai.",
        ])),

    h2(10, "khi-nao-goi-115", "Khi nào cần đi cấp cứu?"),
    box("danger", "Gọi 115 hoặc đến cấp cứu ngay nếu huyết áp từ 180/120 mmHg trở lên kèm một trong các dấu hiệu:",
        ul([
            "Đau ngực, khó thở.",
            "Yếu, liệt hoặc tê một bên người; méo miệng; nói khó.",
            "Lú lẫn, đau đầu dữ dội đột ngột, co giật.",
            "Nhìn mờ đột ngột.",
        ])),
    "<p>Nếu huyết áp từ 180/120 trở lên nhưng <b>không có triệu chứng</b>: ngồi nghỉ 5 phút rồi đo lại. "
    "Nếu vẫn cao, liên hệ bác sĩ trong ngày. Không tự uống thêm nhiều thuốc hạ áp để hạ nhanh, vì hạ quá nhanh cũng có thể gây hại.</p>",
    "<p>Phụ nữ mang thai hoặc mới sinh có huyết áp từ 140/90 trở lên cần đi khám sớm; "
    "nếu kèm đau đầu, nhìn mờ, đau vùng thượng vị thì cần đi cấp cứu. "
    "Xem thêm các dấu hiệu nguy hiểm khác tại <a href=\"/dau-hieu-nguy-hiem/\">trang Dấu hiệu nguy hiểm</a>.</p>",
])

HA_FAQ = [
    ("Không có triệu chứng thì có cần uống thuốc huyết áp không?",
     "Có, nếu bác sĩ đã chỉ định. Tăng huyết áp thường không gây triệu chứng nhưng vẫn âm thầm làm tổn thương tim, não, thận. Mục đích của thuốc là phòng biến chứng, không phải để hết triệu chứng."),
    ("Huyết áp về bình thường rồi có ngưng thuốc được không?",
     "Không tự ngưng. Huyết áp bình thường thường là nhờ thuốc. Nếu đã giảm cân, ăn nhạt và vận động đều, bác sĩ có thể cân nhắc giảm thuốc dựa trên kết quả đo tại nhà."),
    ("Uống thuốc huyết áp lâu dài có hại thận không?",
     "Thuốc huyết áp không hại thận khi dùng đúng chỉ định và theo dõi xét nghiệm định kỳ. Huyết áp cao không kiểm soát mới là nguyên nhân hàng đầu gây bệnh thận mạn. Một số thuốc còn giúp bảo vệ thận."),
    ("Bao lâu nên đo huyết áp một lần?",
     "Người lớn khỏe mạnh nên đo ít nhất mỗi năm. Người đang điều trị nên đo tại nhà theo hướng dẫn của bác sĩ, thường là một tuần trước mỗi lần tái khám hoặc khi đổi thuốc."),
    ("Ăn tỏi, uống nước ép cần tây có chữa được tăng huyết áp không?",
     "Chưa có bằng chứng các thực phẩm riêng lẻ thay thế được thuốc. Chế độ ăn nhạt, nhiều rau trái cây và ít đồ chế biến sẵn mới có hiệu quả rõ."),
]

HA_REF = [
    "<p>Jones DW, Ferdinand KC, Taler SJ, et al. 2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention, Detection, Evaluation and Management of High Blood Pressure in Adults. Circulation. 2025. "
    '<a href="https://doi.org/10.1161/CIR.0000000000001356" rel="noopener" target="_blank">doi:10.1161/CIR.0000000000001356</a></p>',
    "<p>McEvoy JW, McCarthy CP, Bruno RM, et al. 2024 ESC Guidelines for the management of elevated blood pressure and hypertension. Eur Heart J. 2024. "
    '<a href="https://doi.org/10.1093/eurheartj/ehae178" rel="noopener" target="_blank">doi:10.1093/eurheartj/ehae178</a></p>',
    '<p>NICE. Hypertension in adults: diagnosis and management (NG136). <a href="https://www.nice.org.uk/guidance/ng136" rel="noopener" target="_blank">nice.org.uk/guidance/ng136</a></p>',
]

# ---------------------------------------------------------------- 2. Đái tháo đường type 2
DTD = "".join([
    "<p>Đái tháo đường type 2 (tiểu đường) là bệnh mạn tính phổ biến, thường diễn tiến âm thầm nhiều năm trước khi được phát hiện. "
    "Phát hiện sớm và kiểm soát tốt đường huyết, huyết áp, mỡ máu giúp phòng phần lớn biến chứng ở mắt, thận, thần kinh và tim mạch.</p>"
    "<p>Bài viết dựa trên Tiêu chuẩn chăm sóc bệnh đái tháo đường 2027 của Hiệp hội Đái tháo đường Hoa Kỳ (ADA), "
    "công bố tháng 12/2026, và hướng dẫn NG28 của NICE (Anh).</p>",

    h2(1, "dai-thao-duong-type-2-la-gi", "Đái tháo đường type 2 là gì?"),
    "<p>Insulin là hormone do tuyến tụy tiết ra, giúp đưa đường từ máu vào tế bào. Ở đái tháo đường type 2, "
    "cơ thể <b>đề kháng insulin</b> và tụy <b>tiết insulin không đủ</b>, khiến đường huyết tăng cao kéo dài.</p>"
    "<p>Bệnh liên quan chặt với thừa cân, béo bụng, ít vận động, tuổi tác và di truyền. "
    "Người châu Á dễ mắc bệnh ở mức cân nặng thấp hơn người phương Tây.</p>",

    h2(2, "dau-hieu", "Dấu hiệu thường gặp"),
    "<p>Nhiều người <b>không có triệu chứng</b> trong giai đoạn đầu. Khi đường huyết cao rõ, có thể gặp:</p>",
    ul([
        "Khát nhiều, uống nhiều, tiểu nhiều, tiểu đêm.",
        "Sụt cân không rõ lý do, mệt mỏi.",
        "Nhìn mờ.",
        "Vết thương lâu lành; hay bị nhiễm trùng da, nhiễm nấm sinh dục, nhiễm trùng tiểu.",
        "Tê, châm chích bàn chân.",
    ]),

    h2(3, "ai-nen-xet-nghiem", "Ai nên xét nghiệm tầm soát?"),
    "<p>Theo ADA 2027:</p>",
    ul([
        "Mọi người từ <b>35 tuổi</b> trở lên; nếu bình thường, lặp lại ít nhất mỗi 3 năm.",
        "Người lớn ở mọi tuổi bị <b>thừa cân</b> (với người gốc châu Á, BMI từ 23) kèm ít nhất một yếu tố nguy cơ: "
        "cha mẹ hoặc anh chị em ruột bị đái tháo đường, tăng huyết áp, rối loạn mỡ máu, bệnh tim mạch, ít vận động, hội chứng buồng trứng đa nang.",
        "Phụ nữ từng bị <b>đái tháo đường thai kỳ</b>: xét nghiệm ít nhất mỗi 3 năm, suốt đời.",
        "Người đã có <b>tiền đái tháo đường</b>: xét nghiệm mỗi năm.",
    ]),

    h2(4, "chan-doan", "Chẩn đoán dựa vào chỉ số nào?"),
    fig("dtd-chan-doan.svg", "Bảng ngưỡng chẩn đoán đái tháo đường theo ADA 2027: đường huyết đói từ 126 mg/dL, HbA1c từ 6,5%, nghiệm pháp 75 g glucose từ 200 mg/dL",
        "Ngưỡng chẩn đoán tiền đái tháo đường và đái tháo đường theo ADA 2027. " + GRAPHIC),
    "<p>Các ngưỡng chẩn đoán được tóm tắt trong bảng ở đầu bài. Nếu không có triệu chứng rõ, chẩn đoán cần <b>hai kết quả bất thường</b>, có thể từ cùng một mẫu máu "
    "(ví dụ đường huyết đói và HbA1c) hoặc từ hai lần xét nghiệm khác nhau. "
    "HbA1c có thể sai lệch ở người thiếu máu, bệnh huyết sắc tố (như thalassemia), mới truyền máu hoặc đang mang thai; "
    "khi đó bác sĩ sẽ dựa vào đường huyết.</p>",
    "<p><b>Tiền đái tháo đường</b> là giai đoạn đường huyết cao hơn bình thường nhưng chưa tới ngưỡng bệnh. "
    "Đây là cơ hội vàng để phòng bệnh: giảm khoảng <b>5–7% cân nặng</b> và vận động 150 phút mỗi tuần giúp giảm đáng kể nguy cơ tiến triển thành đái tháo đường.</p>",

    h2(5, "an-uong-van-dong", "Ăn uống và vận động"),
    fig("dtd-dia-an.svg", "Phương pháp đĩa ăn cho người đái tháo đường: một nửa đĩa rau không chứa tinh bột, một phần tư chất đạm, một phần tư tinh bột",
        "Phương pháp “đĩa ăn”: cách đơn giản để cân đối mỗi bữa. " + GRAPHIC),
    "<p>Không có một thực đơn duy nhất cho mọi người. Nguyên tắc chung:</p>",
    ul([
        "Áp dụng <b>phương pháp đĩa ăn</b>: nửa đĩa rau, một phần tư chất đạm, một phần tư tinh bột.",
        "Giảm cơm trắng, bánh mì trắng, bún phở; ưu tiên gạo lứt, ngũ cốc nguyên hạt, khoai.",
        "<b>Bỏ nước ngọt</b>, trà sữa, nước ép đóng chai; thay bằng nước lọc, trà không đường.",
        "Ăn trái cây nguyên miếng, chia nhỏ trong ngày.",
        "Hạn chế rượu bia. Người dùng insulin hoặc sulfonylurea uống rượu lúc đói dễ bị hạ đường huyết.",
        "<b>Vận động ít nhất 150 phút mỗi tuần</b> ở mức vừa, cộng 2–3 buổi tập sức cơ. "
        "Tránh ngồi lâu: cứ khoảng 30 phút nên đứng dậy đi lại vài phút.",
        "Bỏ thuốc lá; ngủ đủ giấc.",
    ]),

    h2(6, "thuoc", "Thuốc điều trị"),
    "<p>Bác sĩ chọn thuốc dựa trên mức đường huyết, cân nặng, bệnh tim, thận đi kèm, nguy cơ hạ đường huyết và chi phí:</p>",
    ul([
        "<b>Metformin</b>: rẻ, hiệu quả, ít gây hạ đường huyết, thường được dùng sớm. Uống trong hoặc sau bữa ăn để giảm khó chịu dạ dày.",
        "<b>Ức chế SGLT2</b> (như empagliflozin, dapagliflozin) và <b>đồng vận thụ thể GLP-1</b> (như semaglutide, dulaglutide, liraglutide): "
        "ADA khuyến cáo ưu tiên ở người có bệnh tim mạch xơ vữa, suy tim hoặc bệnh thận mạn, "
        "vì có lợi cho tim và thận độc lập với mức đường huyết. Thuốc GLP-1 còn giúp giảm cân.",
        "<b>Insulin</b>: cần khi đường huyết rất cao, có triệu chứng nặng, hoặc khi các thuốc khác không đủ. "
        "Dùng insulin không có nghĩa là bệnh đã “nặng hết cách”.",
        "Các nhóm khác: sulfonylurea (như gliclazid), ức chế DPP-4 (như sitagliptin), pioglitazon.",
    ]),
    box("warn", "Lưu ý an toàn",
        ul([
            "Không tự ngưng thuốc hoặc thay bằng thuốc quảng cáo “chữa khỏi tiểu đường”.",
            "Khi ốm nặng, nôn ói, không ăn uống được: hỏi bác sĩ về việc tạm ngưng một số thuốc "
            "(như metformin, ức chế SGLT2) và cách chỉnh insulin.",
            "Mang theo danh sách thuốc khi đi khám bất kỳ chuyên khoa nào.",
        ])),

    h2(7, "muc-tieu", "Mục tiêu kiểm soát"),
    table(["Chỉ số", "Mục tiêu thường dùng", "Ghi chú"], [
        ["<b>HbA1c</b>", "Dưới 7%", "Có thể chặt hơn ở người trẻ, không hạ đường huyết; nới hơn ở người cao tuổi, nhiều bệnh"],
        ["<b>Đường huyết trước ăn</b>", "80–130 mg/dL (4,4–7,2 mmol/L)", "Cá thể hóa theo hướng dẫn của bác sĩ"],
        ["<b>Huyết áp</b>", "Dưới 130/80 mmHg", "Nếu đạt được an toàn"],
        ["<b>Mỡ máu</b>", "Đa số người 40–75 tuổi được dùng statin", "Mục tiêu LDL tùy nguy cơ tim mạch"],
    ]),

    h2(8, "kiem-tra-dinh-ky", "Kiểm tra định kỳ để phát hiện biến chứng sớm"),
    fig("dtd-kiem-tra.svg", "Lịch kiểm tra cho người đái tháo đường type 2: HbA1c mỗi 3–6 tháng, khám mắt, thận, bàn chân mỗi năm, mỡ máu lúc chẩn đoán và định kỳ",
        "Lịch kiểm tra định kỳ cho người đái tháo đường type 2. " + GRAPHIC),
    ul([
        "<b>Mắt</b>: khám đáy mắt ngay khi chẩn đoán, sau đó mỗi 1–2 năm nếu bình thường; mỗi năm hoặc dày hơn nếu đã có tổn thương võng mạc.",
        "<b>Thận</b>: mỗi năm xét nghiệm albumin niệu và chức năng thận (eGFR).",
        "<b>Bàn chân</b>: bác sĩ khám cảm giác, mạch, da mỗi năm. Tự xem bàn chân mỗi ngày; không đi chân đất; cắt móng ngang.",
        "<b>Răng miệng</b> và <b>tiêm chủng</b> (cúm, phế cầu…) theo hướng dẫn của bác sĩ.",
    ]),

    h2(9, "ha-duong-huyet", "Hạ đường huyết: nhận biết và xử trí"),
    "<p>Hạ đường huyết là khi đường huyết dưới <b>70 mg/dL (3,9 mmol/L)</b>, hay gặp ở người dùng insulin hoặc sulfonylurea. "
    "Dấu hiệu: run tay, vã mồ hôi, đói cồn cào, hồi hộp, chóng mặt, lơ mơ.</p>",
    box("info", "Quy tắc 15–15 khi còn tỉnh táo",
        ul([
            "Ăn hoặc uống ngay <b>15–20 g đường nhanh</b>: khoảng nửa ly nước ngọt có đường, 1 thìa canh đường hòa nước, hoặc viên glucose.",
            "Sau <b>15 phút</b> đo lại. Nếu vẫn dưới 70 mg/dL, lặp lại.",
            "Khi đã ổn, ăn một bữa nhẹ nếu chưa tới bữa chính.",
            "Báo bác sĩ nếu hạ đường huyết lặp lại, để chỉnh thuốc.",
        ])),

    h2(10, "khi-nao-cap-cuu", "Khi nào cần cấp cứu?"),
    box("danger", "Gọi 115 hoặc đến cấp cứu ngay nếu:",
        ul([
            "Lơ mơ, ngất, co giật do hạ đường huyết. <b>Không</b> đổ nước đường vào miệng người không tỉnh, vì dễ sặc.",
            "Đường huyết rất cao kèm khát nhiều, tiểu nhiều, mệt lả, lú lẫn.",
            "Nôn ói nhiều, đau bụng, thở nhanh sâu, hơi thở có mùi trái cây (gợi ý nhiễm toan ceton).",
            "Vết loét bàn chân sưng đỏ, có mủ, sốt, hoặc da chuyển tím đen.",
            "Đau ngực, khó thở, yếu liệt một bên người.",
        ])),
    "<p>Xem thêm tại <a href=\"/dau-hieu-nguy-hiem/\">trang Dấu hiệu nguy hiểm</a>.</p>",
])

DTD_FAQ = [
    ("Tiền đái tháo đường có quay lại bình thường được không?",
     "Có thể. Giảm khoảng 5–7% cân nặng, vận động ít nhất 150 phút mỗi tuần và ăn uống hợp lý giúp nhiều người đưa đường huyết về bình thường hoặc làm chậm tiến triển thành đái tháo đường. Cần xét nghiệm lại mỗi năm."),
    ("Người đái tháo đường có được ăn trái cây không?",
     "Được. Nên ăn trái cây nguyên miếng với lượng vừa phải, chia nhỏ trong ngày, hạn chế loại rất ngọt như sầu riêng, mít, nhãn. Tránh nước ép và trái cây sấy, ngâm đường."),
    ("Dùng metformin lâu dài có hại gan, hại thận không?",
     "Metformin không gây hại gan, thận khi dùng đúng chỉ định. Bác sĩ kiểm tra chức năng thận định kỳ để chỉnh liều. Dùng lâu dài có thể làm giảm vitamin B12, nên bác sĩ có thể xét nghiệm thêm."),
    ("Đã tiêm insulin thì có phải tiêm suốt đời?",
     "Không nhất thiết. Một số người cần insulin tạm thời khi đường huyết rất cao, sau đó có thể giảm hoặc chuyển sang thuốc uống. Quyết định phụ thuộc vào đánh giá của bác sĩ."),
    ("Đái tháo đường type 2 có chữa khỏi được không?",
     "Hiện chưa có cách chữa khỏi hẳn. Một số người giảm cân nhiều có thể đưa đường huyết về bình thường mà không cần thuốc (gọi là lui bệnh), nhưng vẫn cần theo dõi suốt đời."),
]

ADA = "American Diabetes Association Professional Practice Committee. {t}: Standards of Care in Diabetes—2027. Diabetes Care. 2027;50(Suppl 1)."


def ada(sec, title):
    return (f"<p>{ADA.format(t=title)} "
            f'<a href="https://doi.org/10.2337/dc27-s{sec:03d}" rel="noopener" target="_blank">doi:10.2337/dc27-S{sec:03d}</a></p>')


DTD_REF = [
    ada(2, "2. Diagnosis and Classification of Diabetes"),
    ada(3, "3. Prevention or Delay of Diabetes and Associated Comorbidities"),
    ada(5, "5. Facilitating Positive Health Behaviors and Well-being to Improve Health Outcomes"),
    ada(6, "6. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises"),
    ada(9, "9. Pharmacologic Approaches to Glycemic Treatment"),
    ada(10, "10. Cardiovascular Disease and Risk Management"),
    '<p>NICE. Type 2 diabetes in adults: management (NG28). <a href="https://www.nice.org.uk/guidance/ng28" rel="noopener" target="_blank">nice.org.uk/guidance/ng28</a></p>',
]

# ---------------------------------------------------------------- 3. Cúm mùa
CUM = "".join([
    "<p>Cúm mùa là bệnh nhiễm virus đường hô hấp lây lan nhanh, thường bùng phát theo mùa. "
    "Đa số người khỏe mạnh tự khỏi sau khoảng 1 tuần, nhưng cúm có thể gây viêm phổi và tử vong, "
    "nhất là ở người cao tuổi, trẻ nhỏ, phụ nữ mang thai và người có bệnh mạn tính.</p>"
    "<p>Bài viết dựa trên hướng dẫn của Hiệp hội Bệnh truyền nhiễm Hoa Kỳ (IDSA) và hướng dẫn của NICE (Anh) về thuốc kháng virus cúm.</p>",

    h2(1, "cum-la-gi", "Cúm là gì, lây như thế nào?"),
    "<p>Cúm do virus cúm A và B gây ra. Virus lây qua giọt bắn khi ho, hắt hơi, nói chuyện, "
    "và qua tay chạm vào bề mặt nhiễm virus rồi đưa lên mắt, mũi, miệng. "
    "Người bệnh có thể lây từ khoảng 1 ngày trước khi có triệu chứng, và lây nhiều nhất trong 3–4 ngày đầu.</p>",

    h2(2, "trieu-chung", "Triệu chứng: cúm khác cảm lạnh thế nào?"),
    fig("cum-so-sanh.svg", "Bảng so sánh cúm và cảm lạnh: cúm khởi phát đột ngột, sốt cao, đau nhức cơ, mệt rõ; cảm lạnh khởi phát từ từ, chủ yếu hắt hơi, nghẹt mũi",
        "So sánh cúm và cảm lạnh thông thường. " + GRAPHIC),
    "<p>Cúm thường bắt đầu <b>đột ngột</b> với sốt cao, ớn lạnh, đau đầu, đau nhức cơ, mệt rã rời, ho khan, đau họng. "
    "Trẻ em có thể nôn ói, tiêu chảy. Người cao tuổi có thể không sốt cao, mà chỉ mệt, lú lẫn hoặc bệnh nền nặng lên.</p>"
    "<p>Ho và mệt có thể kéo dài 1–2 tuần dù đã hết sốt.</p>",

    h2(3, "nguoi-de-bi-nang", "Ai dễ bị cúm nặng?"),
    fig("cum-nguy-co.svg", "Các nhóm dễ bị cúm nặng: người từ 65 tuổi, trẻ dưới 5 tuổi, phụ nữ mang thai và 2 tuần sau sinh, bệnh mạn tính, suy giảm miễn dịch, béo phì nặng, người ở viện dưỡng lão",
        "Các nhóm có nguy cơ biến chứng cúm cao, theo IDSA 2018. " + GRAPHIC),
    "<p>Những người này nên <b>đi khám sớm</b> ngay khi nghi cúm, vì có thể được lợi từ thuốc kháng virus.</p>",

    h2(4, "chan-doan", "Chẩn đoán"),
    "<p>Trong mùa cúm, bác sĩ có thể chẩn đoán dựa trên triệu chứng. Xét nghiệm giúp xác định khi kết quả làm thay đổi cách điều trị, "
    "đặc biệt ở người nguy cơ cao hoặc nằm viện. IDSA khuyến cáo ưu tiên <b>xét nghiệm sinh học phân tử</b> (như RT-PCR) "
    "vì chính xác hơn test nhanh kháng nguyên. Test nhanh âm tính chưa loại trừ được cúm.</p>",

    h2(5, "cham-soc-tai-nha", "Chăm sóc tại nhà"),
    ul([
        "Nghỉ ngơi; uống đủ nước, ăn lỏng, dễ tiêu.",
        "Hạ sốt, giảm đau bằng <b>paracetamol</b> đúng liều theo cân nặng; không dùng quá liều ghi trên hộp.",
        "<b>Không dùng aspirin</b> cho trẻ em và thanh thiếu niên dưới 18 tuổi vì nguy cơ hội chứng Reye.",
        "<b>Kháng sinh không diệt được virus cúm</b>. Chỉ dùng khi bác sĩ xác định có bội nhiễm vi khuẩn.",
        "Ở nhà, hạn chế tiếp xúc người khác cho tới khi <b>hết sốt ít nhất 24 giờ mà không cần thuốc hạ sốt</b> và triệu chứng đã đỡ. "
        "Đeo khẩu trang khi buộc phải ra ngoài hoặc ở gần người khác.",
    ]),

    h2(6, "thuoc-khang-virus", "Thuốc kháng virus: khi nào cần?"),
    "<p>Thuốc kháng virus như <b>oseltamivir</b> cần bác sĩ kê đơn. Thuốc hiệu quả nhất khi dùng sớm, "
    "tốt nhất trong <b>48 giờ</b> đầu kể từ khi có triệu chứng. Theo IDSA 2018, nên dùng cho:</p>",
    ul([
        "Người bệnh phải nhập viện vì cúm, hoặc bệnh nặng, tiến triển xấu, dù đã quá 48 giờ.",
        "Người thuộc nhóm nguy cơ cao, dù bệnh còn nhẹ.",
        "Người khỏe mạnh có triệu chứng dưới 48 giờ: bác sĩ có thể cân nhắc để rút ngắn thời gian bệnh.",
    ]),
    "<p>Tác dụng phụ thường gặp của oseltamivir là buồn nôn, nôn; uống cùng bữa ăn giúp giảm. "
    "Không tự mua thuốc kháng virus để “uống phòng” khi chưa có chỉ định.</p>",

    h2(7, "phong-ngua", "Phòng ngừa"),
    ul([
        "<b>Tiêm vắc xin cúm mỗi năm</b> cho mọi người từ 6 tháng tuổi trở lên, đặc biệt các nhóm nguy cơ cao, "
        "phụ nữ mang thai và người chăm sóc trẻ nhỏ, người già. Virus thay đổi hằng năm nên cần tiêm nhắc mỗi mùa.",
        "Rửa tay thường xuyên bằng xà phòng hoặc dung dịch sát khuẩn.",
        "Che miệng, mũi khi ho, hắt hơi; đeo khẩu trang khi có triệu chứng hô hấp.",
        "Tránh tiếp xúc gần người đang bị cúm; giữ nhà thông thoáng.",
        "Người nguy cơ cao tiếp xúc gần với người bệnh có thể được bác sĩ cân nhắc dùng thuốc dự phòng.",
    ]),

    h2(8, "bien-chung-cap-cuu", "Biến chứng và dấu hiệu cần cấp cứu"),
    "<p>Biến chứng có thể gặp: viêm phổi do virus hoặc bội nhiễm vi khuẩn, viêm tai giữa ở trẻ, "
    "làm nặng hen, COPD, suy tim, đái tháo đường; hiếm hơn là viêm cơ tim, viêm não.</p>",
    fig("cum-dau-hieu-nguy-hiem.svg", "Dấu hiệu cúm nặng cần đi viện ngay ở người lớn và trẻ em: khó thở, đau ngực, lú lẫn, co giật, không uống được, li bì",
        "Dấu hiệu nguy hiểm khi bị cúm ở người lớn và trẻ em. " + GRAPHIC),
    box("danger", "Gọi 115 hoặc đến cơ sở y tế ngay nếu:",
        ul([
            "Khó thở, thở nhanh, môi tím; trẻ thở rút lõm lồng ngực.",
            "Đau hoặc tức ngực kéo dài.",
            "Lú lẫn, lơ mơ, co giật; trẻ li bì, khó đánh thức.",
            "Không uống được, không đi tiểu hoặc chóng mặt khi đứng.",
            "Sốt cao trên 3 ngày, hoặc đã đỡ rồi lại sốt và ho nặng hơn.",
            "Trẻ dưới 3 tháng tuổi bị sốt từ 38°C.",
        ])),
    "<p>Xem đầy đủ tại <a href=\"/dau-hieu-nguy-hiem/\">trang Dấu hiệu nguy hiểm</a>.</p>",
])

CUM_FAQ = [
    ("Bị cúm có cần uống kháng sinh không?",
     "Không. Cúm do virus gây ra, kháng sinh không có tác dụng. Dùng kháng sinh không cần thiết còn gây tác dụng phụ và làm vi khuẩn kháng thuốc. Bác sĩ chỉ kê kháng sinh khi có bội nhiễm vi khuẩn."),
    ("Đã tiêm vắc xin cúm rồi sao vẫn bị cúm?",
     "Vắc xin không ngăn được 100% trường hợp, nhưng giúp giảm nguy cơ mắc bệnh, giảm bệnh nặng, nhập viện và tử vong. Vắc xin cúm bất hoạt không gây bệnh cúm."),
    ("Bao lâu thì hết lây?",
     "Người lớn thường lây nhiều nhất trong 3–4 ngày đầu và có thể lây khoảng 1 tuần; trẻ nhỏ và người suy giảm miễn dịch có thể lây lâu hơn. Nên ở nhà cho tới khi hết sốt ít nhất 24 giờ mà không dùng thuốc hạ sốt và triệu chứng đã đỡ."),
    ("Phụ nữ mang thai có tiêm vắc xin cúm được không?",
     "Được, và nên tiêm. Phụ nữ mang thai dễ bị cúm nặng. Vắc xin cúm bất hoạt an toàn ở mọi giai đoạn thai kỳ và còn giúp bảo vệ em bé trong những tháng đầu sau sinh."),
    ("Có nên tự mua oseltamivir (Tamiflu) để uống khi bị cúm?",
     "Không nên. Thuốc cần bác sĩ đánh giá chỉ định, liều theo tuổi, cân nặng và chức năng thận. Đa số người khỏe mạnh bị cúm nhẹ tự khỏi mà không cần thuốc kháng virus."),
]

CUM_REF = [
    "<p>Uyeki TM, Bernstein HH, Bradley JS, et al. Clinical Practice Guidelines by the Infectious Diseases Society of America: 2018 Update on Diagnosis, Treatment, Chemoprophylaxis, and Institutional Outbreak Management of Seasonal Influenza. Clin Infect Dis. 2019;68(6):e1–e47. "
    '<a href="https://doi.org/10.1093/cid/ciy866" rel="noopener" target="_blank">doi:10.1093/cid/ciy866</a></p>',
    '<p>NICE. Amantadine, oseltamivir and zanamivir for the treatment of influenza (TA168). <a href="https://www.nice.org.uk/guidance/ta168" rel="noopener" target="_blank">nice.org.uk/guidance/ta168</a></p>',
    '<p>NICE. Oseltamivir, amantadine and zanamivir for the prophylaxis of influenza (TA158). <a href="https://www.nice.org.uk/guidance/ta158" rel="noopener" target="_blank">nice.org.uk/guidance/ta158</a></p>',
]


def art(slug, title, cat, content, summary, faq, refs, hero, seo_title, seo_desc, excerpt):
    # Hình đầu bài đã hiển thị ở phần mở đầu: bỏ bản lặp trong thân bài.
    content, n = re.subn(r'<figure><img src="\{IMG\}/' + re.escape(hero[0]) + r'".*?</figure>', "", content, count=1)
    assert n == 1, slug
    return {
        "slug": slug, "title": title, "excerpt": excerpt, "content": content,
        "summary": summary, "faq": faq, "references": refs,
        "read_time": read_time(content), "published": DAY, "modified": DAY,
        "series": "", "series_order": 0, "category": cat, "featured": False,
        "draft_only": True,
        "hero": {"url": "{IMG}/" + hero[0], "alt": hero[1], "caption": hero[2]},
        "seo_title": seo_title, "seo_description": seo_desc,
    }


ARTICLES = [
    art("tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi",
        "Tăng huyết áp: ngưỡng chẩn đoán, cách đo tại nhà và điều trị theo hướng dẫn mới",
        "tim-mach", HA,
        ["Tăng huyết áp thường không có triệu chứng; cách duy nhất để biết là đo huyết áp.",
         "AHA/ACC 2025 chẩn đoán từ 130/80 mmHg; ESC 2024 từ 140/90 mmHg tại phòng khám.",
         "Đo tại nhà đúng cách giúp chẩn đoán chính xác và theo dõi điều trị.",
         "Ăn nhạt, vận động, giảm cân, hạn chế rượu bia là nền tảng; nhiều người cần 2 thuốc.",
         "Huyết áp từ 180/120 kèm đau ngực, khó thở, yếu liệt, lú lẫn: gọi 115."],
        HA_FAQ, HA_REF,
        ("ha-phan-loai.svg", "Bảng phân loại huyết áp người lớn theo AHA/ACC 2025", "Phân loại huyết áp theo AHA/ACC 2025. " + GRAPHIC),
        "Tăng huyết áp: chẩn đoán, đo tại nhà, điều trị (hướng dẫn 2025)",
        "Huyết áp bao nhiêu là cao theo AHA/ACC 2025 và ESC 2024, cách đo tại nhà đúng, thay đổi lối sống, thuốc và khi nào cần gọi 115.",
        "Huyết áp bao nhiêu là cao, đo tại nhà thế nào cho đúng, khi nào cần uống thuốc và khi nào phải đi cấp cứu, theo hướng dẫn AHA/ACC 2025 và ESC 2024."),
    art("dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri",
        "Đái tháo đường type 2: dấu hiệu, chẩn đoán và điều trị theo ADA 2027",
        "noi-tiet", DTD,
        ["Đái tháo đường type 2 thường không có triệu chứng ở giai đoạn đầu; nên xét nghiệm tầm soát từ 35 tuổi.",
         "Chẩn đoán khi đường huyết đói từ 126 mg/dL, HbA1c từ 6,5% hoặc nghiệm pháp 75 g từ 200 mg/dL.",
         "Tiền đái tháo đường có thể cải thiện nhờ giảm 5–7% cân nặng và vận động 150 phút mỗi tuần.",
         "Ức chế SGLT2 và đồng vận GLP-1 được ưu tiên khi có bệnh tim, suy tim hoặc bệnh thận.",
         "Khám mắt, thận, bàn chân định kỳ để phát hiện biến chứng sớm."],
        DTD_FAQ, DTD_REF,
        ("dtd-chan-doan.svg", "Bảng ngưỡng chẩn đoán đái tháo đường theo ADA 2027", "Ngưỡng chẩn đoán đái tháo đường theo ADA 2027. " + GRAPHIC),
        "Đái tháo đường type 2: dấu hiệu, chẩn đoán, điều trị (ADA 2027)",
        "Dấu hiệu, ai cần tầm soát, chỉ số chẩn đoán, ăn uống, thuốc, mục tiêu kiểm soát và xử trí hạ đường huyết theo ADA 2027.",
        "Ai nên xét nghiệm, chỉ số nào để chẩn đoán, ăn uống và dùng thuốc ra sao, kiểm tra biến chứng thế nào, theo Tiêu chuẩn chăm sóc ADA 2027."),
    art("cum-mua-trieu-chung-dieu-tri-phong-ngua",
        "Cúm mùa: triệu chứng, điều trị tại nhà, thuốc kháng virus và phòng ngừa",
        "ho-hap", CUM,
        ["Cúm khởi phát đột ngột với sốt cao, đau nhức cơ, mệt rõ, khác với cảm lạnh thông thường.",
         "Người từ 65 tuổi, trẻ dưới 5 tuổi, phụ nữ mang thai, người bệnh mạn tính nên đi khám sớm.",
         "Thuốc kháng virus cần bác sĩ kê, hiệu quả nhất trong 48 giờ đầu; kháng sinh không trị được cúm.",
         "Không dùng aspirin cho trẻ dưới 18 tuổi.",
         "Tiêm vắc xin cúm mỗi năm cho mọi người từ 6 tháng tuổi."],
        CUM_FAQ, CUM_REF,
        ("cum-so-sanh.svg", "Bảng so sánh triệu chứng cúm và cảm lạnh", "So sánh cúm và cảm lạnh. " + GRAPHIC),
        "Cúm mùa: triệu chứng, điều trị, thuốc kháng virus, phòng ngừa",
        "Phân biệt cúm và cảm lạnh, ai dễ bị cúm nặng, chăm sóc tại nhà, khi nào dùng oseltamivir, tiêm vắc xin và dấu hiệu cần cấp cứu.",
        "Phân biệt cúm với cảm lạnh, chăm sóc tại nhà, khi nào cần thuốc kháng virus, tiêm vắc xin và các dấu hiệu nguy hiểm cần đi viện ngay."),
]

if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    from thoai_hoa_khop_goi import build as thkg
    ARTICLES.append(thkg())
    from viem_quanh_khop_vai import build as vqkv
    ARTICLES.append(vqkv())
    from bai_dot_2 import build as dot2
    ARTICLES.extend(dot2())
    from bai_dot_3 import build as dot3
    ARTICLES.extend(dot3())
    from bai_dot_4 import build as dot4
    ARTICLES.extend(dot4())
    from bai_dot_5 import build as dot5
    ARTICLES.extend(dot5())
    from bai_dot_6 import build as dot6
    ARTICLES.extend(dot6())
    from bai_dot_7 import build as dot7
    ARTICLES.extend(dot7())
    from bai_dot_8 import build as dot8
    ARTICLES.extend(dot8())
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(ARTICLES, ensure_ascii=False, indent=1), encoding="utf-8")
    for a in ARTICLES:
        print(a["slug"], a["read_time"], len(a["content"]))
