"""Đợt bài 2: Rối loạn mỡ máu, Hen phế quản người lớn, Đột quỵ, Viêm phổi mắc phải cộng đồng.

Tài liệu tham khảo chỉ gồm các nguồn đã kiểm tra DOI/URL qua Crossref hoặc trang chính thức.
Với các hướng dẫn 2026 chưa đọc được toàn văn, bài chỉ nêu những điểm có trong tóm tắt
(abstract) hoặc tiêu đề bình luận chuyên môn; số liệu cụ thể lấy từ các hướng dẫn đã công bố
lâu hơn (ESC/EAS, NICE, BTS/NICE/SIGN, ATS/IDSA).
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_viet import box as _box


def box(kind, title, body):
    # Giao diện hiển thị <b> trong hộp cảnh báo thành dòng tiêu đề riêng: in đậm trong thân hộp dùng <strong>.
    return _box(kind, title, body.replace("<b>", "<strong>").replace("</b>", "</strong>"))

DAY = "2026-12-17"


def ref(text, doi=None, url=None):
    text = text.replace("/", "/\u200b")  # chuỗi tên hội dài không ngắt dòng được trên điện thoại
    if doi:
        return f'<p>{text} <a href="https://doi.org/{doi}" rel="noopener" target="_blank">doi:{doi}</a></p>'
    return f'<p>{text} <a href="{url}" rel="noopener" target="_blank">{url.split("//")[1].rstrip("/")}</a></p>'


def nice(code, title):
    return ref(f"NICE. {title} ({code.upper()}).", url=f"https://www.nice.org.uk/guidance/{code}")


URL_HA = "/tim-mach/tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi/"
URL_DTD = "/noi-tiet/dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri/"
URL_CUM = "/ho-hap/cum-mua-trieu-chung-dieu-tri-phong-ngua/"
DANGER = '<p>Xem thêm tại <a href="/dau-hieu-nguy-hiem/">trang Dấu hiệu nguy hiểm</a>.</p>'

# ============================================================ 1. RỐI LOẠN MỠ MÁU
MM = "".join([
    "<p>Rối loạn mỡ máu (còn gọi là rối loạn lipid máu, “mỡ máu cao”) thường không gây triệu chứng. "
    "Người bệnh chỉ biết qua xét nghiệm máu, hoặc khi mỡ đã lắng đọng trong thành động mạch gây nhồi máu cơ tim, đột quỵ. "
    "Đây là một trong những yếu tố nguy cơ tim mạch quan trọng nhất nhưng cũng có thể kiểm soát tốt nhất.</p>",
    "<p>Bài viết tóm tắt cách đọc kết quả, ai cần xét nghiệm, mục tiêu điều trị và các nhóm thuốc, dựa trên "
    "hướng dẫn của Hội Tim mạch châu Âu và Hội Xơ vữa động mạch châu Âu (ESC/EAS 2019, cập nhật 2025), "
    "Viện Y tế và Chăm sóc Xuất sắc Anh (NICE) và hướng dẫn mới về rối loạn mỡ máu năm 2026 của Trường môn Tim mạch Hoa Kỳ "
    "và Hội Tim mạch Hoa Kỳ (ACC/AHA).</p>",

    h2(1, "mo-mau-la-gi", "Mỡ máu là gì, vì sao gây hại?"),
    "<p>Cholesterol và triglycerid là hai loại mỡ chính trong máu. Chúng không tan trong nước nên được chở đi trong các hạt "
    "<b>lipoprotein</b>. Cơ thể cần mỡ để tạo màng tế bào, nội tiết tố và dự trữ năng lượng; vấn đề nằm ở chỗ có quá nhiều hạt mang "
    "cholesterol đi vào thành động mạch.</p>",
    "<p>Các hạt chứa <b>LDL-cholesterol</b> (LDL-C) đi qua lớp lót thành mạch, bị giữ lại và kích hoạt phản ứng viêm, tạo thành "
    "<b>mảng xơ vữa</b>. Mảng này làm hẹp lòng mạch; khi mảng nứt vỡ, cục máu đông hình thành và có thể bít tắc mạch đột ngột, "
    "gây nhồi máu cơ tim hoặc đột quỵ nhồi máu não. Bằng chứng từ nhiều nghiên cứu cho thấy LDL-C càng cao và tồn tại càng lâu, "
    "nguy cơ càng lớn; ngược lại, hạ LDL-C làm giảm biến cố tim mạch tương ứng với mức giảm.</p>",
    fig("mm-chi-so.svg", "Các chỉ số mỡ máu: LDL-C, HDL-C, triglycerid, non-HDL-C, lipoprotein(a) và cách đổi đơn vị",
        "Các chỉ số trong xét nghiệm mỡ máu. " + GRAPHIC),

    h2(2, "doc-ket-qua", "Đọc kết quả xét nghiệm mỡ máu"),
    "<p>Một xét nghiệm mỡ máu cơ bản gồm cholesterol toàn phần, LDL-C, HDL-C và triglycerid. Ở Việt Nam, kết quả có thể ghi theo "
    "mmol/L hoặc mg/dL. Một số điểm cần biết:</p>",
    ul([
        "<b>LDL-C</b> là mục tiêu điều trị chính. Không có một mức “bình thường” chung cho mọi người: mức cần đạt tùy vào nguy cơ tim mạch của từng người (xem mục 4).",
        "<b>HDL-C</b> cao thường đi kèm nguy cơ thấp hơn, nhưng các thuốc làm tăng HDL không giúp giảm biến cố tim mạch. Vì vậy không điều trị chỉ để nâng HDL.",
        "<b>Triglycerid</b> tăng thường do thừa cân, béo bụng, ăn nhiều đường và tinh bột tinh chế, uống rượu bia, đái tháo đường kiểm soát kém. "
        "Mức từ 500 mg/dL (5,6 mmol/L) trở lên là tăng nặng, làm tăng nguy cơ viêm tụy cấp, nhất là khi vượt 1000 mg/dL (11,3 mmol/L).",
        "<b>Non-HDL-C</b> (cholesterol toàn phần trừ HDL-C) phản ánh tất cả các hạt gây xơ vữa; hữu ích khi triglycerid cao, đái tháo đường, béo phì.",
        "<b>Lipoprotein(a)</b> [Lp(a)] chủ yếu do gen quyết định, ít thay đổi theo ăn uống. ESC/EAS khuyên mỗi người lớn nên đo Lp(a) ít nhất một lần trong đời "
        "để nhận diện người có nguy cơ cao do di truyền. Hướng dẫn 2026 của ACC/AHA cũng đề cập riêng tình trạng Lp(a) tăng.",
    ]),
    box("info", "Có cần nhịn đói trước khi xét nghiệm mỡ máu?",
        "<p>Với đa số người, <b>không bắt buộc nhịn đói</b>. Mẫu máu không nhịn đói cho kết quả đủ để đánh giá nguy cơ. "
        "Bác sĩ có thể yêu cầu xét nghiệm lúc đói nếu triglycerid cao (thường trên 400 mg/dL hoặc 4,5 mmol/L) hoặc cần đánh giá kỹ hơn.</p>"),

    h2(3, "nguyen-nhan", "Nguyên nhân và ai dễ bị rối loạn mỡ máu?"),
    "<p>Rối loạn mỡ máu là kết quả của gen và lối sống, đôi khi do bệnh khác gây ra (thứ phát).</p>",
    table(["Nhóm nguyên nhân", "Ví dụ"], [
        ["<b>Lối sống</b>", "Ăn nhiều mỡ bão hòa (mỡ động vật, da gà, nội tạng, dầu dừa, dầu cọ), đồ chiên rán, thịt chế biến; ít vận động; thừa cân; rượu bia; thuốc lá"],
        ["<b>Bệnh lý</b>", "Đái tháo đường, suy giáp, bệnh thận mạn, hội chứng thận hư, bệnh gan ứ mật, béo phì"],
        ["<b>Thuốc</b>", "Corticoid, một số thuốc lợi tiểu, thuốc ức chế miễn dịch, một số thuốc điều trị HIV, isotretinoin"],
        ["<b>Di truyền</b>", "Tăng cholesterol máu gia đình; Lp(a) tăng; một số thể tăng triglycerid di truyền"],
    ]),
    box("warn", "Nghĩ tới tăng cholesterol máu gia đình khi:",
        ul([
            "LDL-C từ 190 mg/dL (4,9 mmol/L) trở lên ở người lớn.",
            "Người thân trực hệ bị nhồi máu cơ tim, đột quỵ sớm (nam trước 55 tuổi, nữ trước 65 tuổi).",
            "Có u vàng ở gân gót, gân mu tay, hoặc vòng giác mạc màu trắng xám trước 45 tuổi.",
        ]) + "<p>Bệnh di truyền trội: cha hoặc mẹ mang gen thì mỗi người con có khoảng 50% khả năng mang gen. "
        "Khi một người được chẩn đoán, người thân trực hệ, kể cả trẻ em, nên được xét nghiệm.</p>"),

    h2(4, "muc-tieu-ldl", "Mục tiêu LDL-C tùy theo nguy cơ tim mạch"),
    "<p>Bước quan trọng nhất là <b>đánh giá nguy cơ tim mạch tổng thể</b>: tuổi, giới, huyết áp, hút thuốc, đái tháo đường, bệnh thận, "
    "tiền sử gia đình và các bệnh tim mạch đã có. Bác sĩ dùng các thang điểm (như SCORE2 ở châu Âu, QRISK3 ở Anh, PREVENT ở Hoa Kỳ) "
    "để ước tính nguy cơ trong 10 năm. Người đã có bệnh tim mạch do xơ vữa được xếp ngay vào nhóm nguy cơ rất cao.</p>",
    fig("mm-muc-tieu-ldl.svg", "Mục tiêu LDL-C theo mức nguy cơ: rất cao dưới 1,4 mmol/L, cao dưới 1,8, trung bình dưới 2,6, thấp dưới 3,0",
        "Mục tiêu LDL-C theo ESC/EAS 2019, cập nhật 2025. " + GRAPHIC),
    table(["Mức nguy cơ", "Mục tiêu LDL-C", "Ví dụ"], [
        ["<b>Rất cao</b>", "Dưới 1,4 mmol/L (55 mg/dL) và giảm ít nhất 50% so với ban đầu", "Đã nhồi máu cơ tim, đột quỵ nhồi máu não, đặt stent, bệnh động mạch chi dưới; đái tháo đường có tổn thương cơ quan đích"],
        ["<b>Cao</b>", "Dưới 1,8 mmol/L (70 mg/dL) và giảm ít nhất 50%", "Tăng cholesterol máu gia đình; LDL-C rất cao; bệnh thận mạn mức vừa"],
        ["<b>Trung bình</b>", "Dưới 2,6 mmol/L (100 mg/dL)", "Người trẻ mới mắc đái tháo đường, chưa có yếu tố nguy cơ khác"],
        ["<b>Thấp</b>", "Dưới 3,0 mmol/L (116 mg/dL)", "Nguy cơ 10 năm thấp theo thang điểm"],
    ]),
    "<p>Bản cập nhật 2025 của ESC/EAS giữ nguyên các mục tiêu này. Hướng dẫn rối loạn mỡ máu năm 2026 của ACC/AHA, thay thế bản 2018, "
    "theo các bình luận chuyên môn đã <b>đưa trở lại khái niệm “mục tiêu” LDL-C</b> thay vì chỉ dựa vào cường độ statin. "
    "Nói cách khác, các hướng dẫn lớn đang thống nhất hơn: với người nguy cơ cao, “càng thấp càng tốt, càng sớm càng tốt”.</p>",
    "<p>NICE (NG238) dùng cách tiếp cận hơi khác: đề nghị statin khi nguy cơ 10 năm theo QRISK3 từ 10% trở lên (sau khi đã điều chỉnh lối sống), "
    "và đặt mục tiêu giảm non-HDL-C hơn 40% so với ban đầu; ở người đã có bệnh tim mạch, có thể đặt mục tiêu LDL-C từ 2,0 mmol/L trở xuống "
    "hoặc non-HDL-C từ 2,6 mmol/L trở xuống.</p>",

    h2(5, "loi-song", "Thay đổi lối sống: nền tảng cho mọi người"),
    "<p>Lối sống quyết định một phần đáng kể mức mỡ máu và là nền tảng dù có dùng thuốc hay không.</p>",
    ul([
        "<b>Giảm mỡ bão hòa</b>: hạn chế mỡ động vật, da, nội tạng, bơ, dầu dừa, dầu cọ, bánh ngọt công nghiệp. Thay bằng dầu thực vật không bão hòa (dầu ô liu, dầu đậu nành, dầu hạt cải), cá, đậu, hạt.",
        "<b>Tránh chất béo chuyển hóa (trans)</b>: thường có trong đồ chiên rán ngập dầu, bánh quy, bánh snack, bơ thực vật dạng cứng.",
        "<b>Tăng chất xơ hòa tan</b>: yến mạch, các loại đậu, rau, trái cây ít ngọt.",
        "<b>Ăn cá</b> ít nhất 2 lần mỗi tuần, ưu tiên cá béo (cá thu, cá hồi, cá trích, cá nục).",
        "<b>Khi triglycerid cao</b>: giảm đường, nước ngọt, bánh kẹo, cơm trắng, bún, bánh mì trắng; ngưng hoặc hạn chế tối đa rượu bia.",
        "<b>Vận động</b> ít nhất 150 phút mỗi tuần ở mức vừa (đi bộ nhanh, đạp xe, bơi), kết hợp tập sức cơ 2 buổi mỗi tuần.",
        "<b>Giảm cân</b> 5–10% nếu thừa cân giúp giảm rõ triglycerid và cải thiện HDL-C.",
        "<b>Bỏ thuốc lá</b>: hút thuốc làm tăng nguy cơ xơ vữa độc lập với mỡ máu.",
    ]),
    "<p>Trứng: cholesterol trong thức ăn ảnh hưởng ít hơn mỡ bão hòa. Người khỏe mạnh có thể ăn trứng ở mức vừa phải; "
    "người có LDL-C cao hoặc đái tháo đường nên hỏi bác sĩ về lượng phù hợp. Thực phẩm chức năng (dầu cá, men gạo đỏ, tỏi…) "
    "không thay thế được thuốc đã được chứng minh hiệu quả.</p>",

    h2(6, "thuoc", "Thuốc điều trị rối loạn mỡ máu"),
    fig("mm-bac-dieu-tri.svg", "Bốn bước điều trị hạ LDL-C: lối sống, statin, thêm ezetimibe, thêm thuốc nhóm PCSK9 hoặc acid bempedoic",
        "Các bước điều trị hạ LDL-C. " + GRAPHIC),
    "<h3 id=\"statin\">Statin: thuốc hàng đầu</h3>",
    "<p>Statin (ví dụ atorvastatin, rosuvastatin) giảm tổng hợp cholesterol ở gan, giúp hạ LDL-C khoảng 30–50% hoặc hơn tùy liều. "
    "Đây là nhóm thuốc có nhiều bằng chứng nhất về giảm nhồi máu cơ tim, đột quỵ và tử vong do tim mạch. "
    "Người đã có bệnh tim mạch do xơ vữa thường được dùng statin cường độ cao.</p>",
    "<h3 id=\"phoi-hop\">Khi một thuốc chưa đủ</h3>",
    ul([
        "<b>Ezetimibe</b>: giảm hấp thu cholesterol ở ruột, thêm khoảng 20–25% hạ LDL-C khi phối hợp với statin. Có thể dùng ngay từ đầu ở người nguy cơ rất cao cần hạ nhiều.",
        "<b>Thuốc nhóm PCSK9</b>: kháng thể đơn dòng (evolocumab, alirocumab) tiêm dưới da mỗi 2–4 tuần, hoặc inclisiran tiêm mỗi 6 tháng sau 2 liều đầu. Hạ LDL-C thêm khoảng 50%. Dùng khi vẫn chưa đạt mục tiêu dù đã dùng statin và ezetimibe.",
        "<b>Acid bempedoic</b>: dạng uống, dùng cho người không dung nạp statin hoặc cần hạ thêm. Bản cập nhật ESC/EAS 2025 bổ sung khuyến cáo cho thuốc này.",
    ]),
    "<h3 id=\"thuoc-triglycerid\">Khi triglycerid cao</h3>",
    "<p>Trước hết cần tìm và xử lý nguyên nhân: rượu bia, đái tháo đường kiểm soát kém, suy giáp, thuốc. "
    "Ở người nguy cơ cao đang dùng statin mà triglycerid vẫn cao, bác sĩ có thể cân nhắc icosapent ethyl (một dạng omega-3 tinh khiết liều cao, kê đơn). "
    "Fibrat được dùng chủ yếu khi triglycerid tăng nặng để giảm nguy cơ viêm tụy. Dầu cá mua tự do không tương đương thuốc kê đơn.</p>",
    box("warn", "Những hiểu lầm thường gặp về statin",
        ul([
            "<b>“Uống statin hại gan.”</b> Tăng men gan nặng rất hiếm. Bác sĩ thường kiểm tra men gan trước khi bắt đầu; không cần kiểm tra thường xuyên nếu không có triệu chứng.",
            "<b>“Statin gây đau cơ ở mọi người.”</b> Trong các thử nghiệm có đối chứng giả dược, phần lớn đau cơ không do statin. Nếu đau cơ, báo bác sĩ để đổi liều, đổi thuốc hoặc dùng cách ngày, không tự bỏ hẳn. Đau cơ dữ dội kèm nước tiểu sẫm màu cần đi khám ngay.",
            "<b>“Statin gây đái tháo đường.”</b> Statin có thể làm tăng nhẹ đường huyết ở người vốn có nguy cơ, nhưng lợi ích giảm nhồi máu cơ tim, đột quỵ vượt trội rõ.",
            "<b>“Mỡ máu về bình thường thì ngưng thuốc.”</b> Chỉ số tốt là nhờ thuốc; ngưng thuốc thì LDL-C tăng trở lại trong vài tuần.",
        ])),
    box("info", "Phụ nữ mang thai hoặc dự định mang thai",
        "<p>Statin và nhiều thuốc hạ mỡ máu khác thường được ngưng khi có thai hoặc dự định có thai. Hãy báo bác sĩ sớm để được hướng dẫn.</p>"),

    h2(7, "theo-doi", "Theo dõi và tái khám"),
    ul([
        "Xét nghiệm lại mỡ máu sau khoảng 6–12 tuần khi bắt đầu hoặc đổi thuốc, sau đó mỗi 6–12 tháng khi đã ổn định.",
        "Người trưởng thành chưa có bệnh nên kiểm tra mỡ máu định kỳ; tần suất tùy tuổi và yếu tố nguy cơ, thường vài năm một lần ở người nguy cơ thấp.",
        "Kiểm soát đồng thời huyết áp, đường huyết và bỏ thuốc lá, vì nguy cơ tim mạch là tổng hợp của nhiều yếu tố. "
        f'Xem thêm bài <a href="{URL_HA}">Tăng huyết áp</a> và <a href="{URL_DTD}">Đái tháo đường type 2</a>.',
    ]),
    box("danger", "Gọi 115 hoặc đến cấp cứu ngay nếu:",
        ul([
            "Đau, tức, nặng ngực kéo dài trên vài phút, có thể lan lên hàm, vai, tay trái; vã mồ hôi, khó thở.",
            "Méo miệng, yếu hoặc tê một bên người, nói khó, nhìn mờ đột ngột (dấu hiệu đột quỵ).",
            "Đau bụng trên dữ dội lan ra sau lưng, nôn nhiều ở người có triglycerid rất cao (nghi viêm tụy cấp).",
        ]) + DANGER),
])

MM_FAQ = [
    ("Người gầy có bị mỡ máu cao không?",
     "Có. Mỡ máu chịu ảnh hưởng lớn của gen; người gầy vẫn có thể có LDL-C rất cao, nhất là khi mắc tăng cholesterol máu gia đình. Vì vậy người lớn nên xét nghiệm mỡ máu định kỳ dù cân nặng bình thường."),
    ("Uống statin buổi sáng hay buổi tối?",
     "Atorvastatin và rosuvastatin có thời gian tác dụng dài, có thể uống vào giờ cố định bất kỳ trong ngày. Một số statin tác dụng ngắn nên uống buổi tối. Điều quan trọng nhất là uống đều mỗi ngày."),
    ("Đã ăn kiêng rất kỹ mà mỡ máu vẫn cao, có cần uống thuốc không?",
     "Có thể cần. Ở nhiều người, gen quyết định phần lớn mức LDL-C. Nếu nguy cơ tim mạch cao hoặc LDL-C vẫn trên mục tiêu sau 3 tháng thay đổi lối sống, bác sĩ thường đề nghị dùng thuốc."),
    ("Có cần đo Lp(a) không?",
     "ESC/EAS khuyên mỗi người lớn đo Lp(a) ít nhất một lần trong đời. Lp(a) cao làm tăng nguy cơ tim mạch, giúp bác sĩ quyết định điều trị tích cực hơn với các yếu tố nguy cơ khác. Người thân của người có Lp(a) cao cũng nên kiểm tra."),
    ("Uống statin có phải uống suốt đời không?",
     "Thường là lâu dài, vì statin giúp ngăn mảng xơ vữa tiến triển chứ không chữa khỏi rối loạn mỡ máu. Bác sĩ sẽ xem lại định kỳ để điều chỉnh liều hoặc thuốc."),
]

MM_REF = [
    ref("Blumenthal RS, Morris PB, et al. 2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of Dyslipidemia. Circulation. 2026;153(17).", "10.1161/CIR.0000000000001423"),
    ref("Ahmad Z, Garg A. The return of “goals” in the 2026 ACC/AHA/Multisociety guideline on the management of dyslipidemia. J Clin Lipidol. 2026;20(9):15-19.", "10.1016/j.jacl.2026.06.006"),
    ref("Mach F, Koskinas KC, et al. 2025 Focused Update of the 2019 ESC/EAS Guidelines for the management of dyslipidaemias. Eur Heart J. 2025;46(42):4359-4378.", "10.1093/eurheartj/ehaf190"),
    ref("Mach F, Baigent C, Catapano AL, et al. 2019 ESC/EAS Guidelines for the management of dyslipidaemias. Eur Heart J. 2020;41(1):111-188.", "10.1093/eurheartj/ehz455"),
    ref("Grundy SM, Stone NJ, et al. 2018 AHA/ACC Guideline on the Management of Blood Cholesterol. Circulation. 2019;139(25).", "10.1161/CIR.0000000000000625"),
    nice("ng238", "Cardiovascular disease: risk assessment and reduction, including lipid modification"),
]

# ============================================================ 2. HEN PHẾ QUẢN NGƯỜI LỚN
HEN = "".join([
    "<p>Hen phế quản (hen suyễn) là bệnh viêm mạn tính của đường thở, gây ho, khò khè, khó thở, nặng ngực từng đợt. "
    "Bệnh không chữa khỏi hẳn nhưng <b>có thể kiểm soát tốt</b>: phần lớn người bệnh sống, làm việc, chơi thể thao bình thường "
    "nếu dùng thuốc đúng và đúng kỹ thuật.</p>",
    "<p>Bài viết dành cho người lớn và thanh thiếu niên, dựa trên Chiến lược toàn cầu về hen (GINA) và hướng dẫn chung năm 2024 "
    "của Hội Lồng ngực Anh, NICE và Mạng lưới Hướng dẫn liên trường Scotland (BTS/NICE/SIGN, NG245).</p>",

    h2(1, "hen-la-gi", "Hen phế quản là gì?"),
    "<p>Ở người bị hen, niêm mạc đường thở bị viêm kéo dài nên rất nhạy cảm. Khi gặp yếu tố kích thích, cơ trơn quanh phế quản co thắt, "
    "niêm mạc phù nề và tiết nhiều đờm, làm lòng phế quản hẹp lại. Điểm đặc trưng là triệu chứng và mức hẹp đường thở "
    "<b>thay đổi theo thời gian</b>: có lúc gần như bình thường, có lúc nặng lên thành cơn.</p>",
    "<p>Vì gốc rễ là <b>viêm</b>, điều trị hiện đại tập trung vào thuốc chống viêm dạng hít (corticoid hít), "
    "chứ không chỉ dùng thuốc giãn phế quản để cắt cơn.</p>",

    h2(2, "trieu-chung", "Dấu hiệu nhận biết"),
    ul([
        "Khò khè (tiếng rít khi thở ra), khó thở, nặng hoặc tức ngực, ho.",
        "Triệu chứng thường <b>nặng hơn về đêm hoặc sáng sớm</b>.",
        "Xuất hiện hoặc nặng lên khi cảm cúm, gắng sức, tiếp xúc khói thuốc, bụi, phấn hoa, lông thú, thời tiết lạnh, mùi mạnh.",
        "Có thể có tiền sử viêm mũi dị ứng, chàm, hoặc người thân bị hen, dị ứng.",
    ]),
    "<p>Ho kéo dài đơn thuần, khó thở chỉ khi gắng sức, hoặc khò khè ở người hút thuốc lâu năm có thể do bệnh khác như "
    "bệnh phổi tắc nghẽn mạn tính (COPD), suy tim, trào ngược, rối loạn dây thanh. Vì vậy cần được bác sĩ thăm khám và làm xét nghiệm.</p>",

    h2(3, "chan-doan", "Chẩn đoán hen như thế nào?"),
    "<p>Các hướng dẫn mới nhấn mạnh <b>cần xác nhận bằng xét nghiệm khách quan</b>, nên làm trước khi bắt đầu điều trị nếu có thể, "
    "vì sau khi dùng corticoid hít kết quả có thể trở về bình thường và khó chẩn đoán.</p>",
    table(["Xét nghiệm", "Ý nghĩa"], [
        ["<b>Đo chức năng hô hấp (hô hấp ký) có test giãn phế quản</b>", "Đánh giá mức tắc nghẽn và khả năng hồi phục sau khi hít thuốc giãn phế quản"],
        ["<b>Đo FeNO</b> (khí NO trong hơi thở ra)", "Phản ánh tình trạng viêm đường thở; NICE/BTS/SIGN 2024 đưa vào bước đầu ở người lớn"],
        ["<b>Bạch cầu ái toan trong máu</b>", "Gợi ý viêm kiểu dị ứng, hỗ trợ chẩn đoán cùng FeNO"],
        ["<b>Theo dõi lưu lượng đỉnh (PEF)</b> tại nhà", "Dao động lớn giữa các ngày gợi ý hen"],
        ["<b>Test kích thích phế quản</b>", "Làm ở cơ sở chuyên khoa khi các xét nghiệm khác chưa rõ"],
    ]),
    "<p>Bác sĩ cũng có thể chụp X-quang ngực để loại trừ bệnh khác, và làm xét nghiệm dị ứng khi nghi ngờ yếu tố dị nguyên cụ thể.</p>",

    h2(4, "thuoc", "Hai nhóm thuốc: cắt cơn và dự phòng"),
    fig("hen-thuoc.svg", "So sánh thuốc dự phòng (corticoid hít) và thuốc cắt cơn (ICS-formoterol hoặc salbutamol)",
        "Thuốc cắt cơn và thuốc dự phòng hen. " + GRAPHIC),
    "<p><b>Thay đổi quan trọng nhất</b> của các hướng dẫn những năm gần đây: người lớn và thanh thiếu niên bị hen "
    "<b>không nên chỉ dùng thuốc giãn phế quản tác dụng ngắn</b> (như salbutamol) mà không có corticoid hít. "
    "Dùng salbutamol đơn độc giúp đỡ khó thở tạm thời nhưng không chữa viêm; dùng nhiều làm tăng nguy cơ cơn hen nặng và tử vong.</p>",
    "<h3 id=\"air-mart\">Cách điều trị được ưu tiên hiện nay</h3>",
    ul([
        "<b>Liệu pháp giảm triệu chứng có chống viêm (AIR)</b>: với người mới chẩn đoán, triệu chứng nhẹ, dùng một bình phối hợp "
        "<b>corticoid hít liều thấp và formoterol</b> (ví dụ budesonid-formoterol) <b>khi cần</b> để cắt cơn. Mỗi lần cắt cơn, người bệnh nhận luôn một liều thuốc chống viêm.",
        "<b>Liệu pháp duy trì và cắt cơn bằng cùng một bình (MART)</b>: khi cần nhiều hơn, dùng ICS-formoterol đều hằng ngày "
        "và dùng thêm chính bình đó khi có triệu chứng. Liều duy trì tăng dần nếu chưa kiểm soát.",
        "Nếu vẫn chưa kiểm soát dù dùng đúng thuốc, đúng kỹ thuật: bác sĩ cân nhắc thêm thuốc kháng thụ thể leukotrien, thuốc kháng cholinergic tác dụng kéo dài, "
        "hoặc chuyển chuyên khoa đánh giá hen nặng và thuốc sinh học.",
    ]),
    "<p>Ở nơi không có sẵn ICS-formoterol, bác sĩ có thể kê corticoid hít dùng đều kèm salbutamol khi cần. Điều quan trọng là "
    "<b>luôn có thuốc chống viêm</b> trong phác đồ.</p>",
    "<h3 id=\"hen-nang\">Hen nặng và thuốc sinh học</h3>",
    "<p>Một tỷ lệ nhỏ người bệnh vẫn có triệu chứng hoặc cơn nặng dù đã dùng liều cao. Trước khi gọi là hen nặng, bác sĩ kiểm tra lại: "
    "kỹ thuật hít, việc dùng thuốc đều, hút thuốc, bệnh kèm (viêm mũi xoang, trào ngược, béo phì, ngưng thở khi ngủ). "
    "Người hen nặng thực sự được chuyển chuyên khoa để đánh giá kiểu viêm và cân nhắc <b>thuốc sinh học</b> tiêm định kỳ, "
    "giúp giảm cơn nặng và giảm phụ thuộc corticoid uống.</p>",

    h2(5, "ky-thuat-hit", "Dùng bình xịt đúng kỹ thuật"),
    "<p>Sai kỹ thuật hít là một trong những lý do hay gặp nhất khiến hen không kiểm soát. Mỗi loại dụng cụ (bình xịt định liều, "
    "bình hít bột khô, bình phun hạt mịn) có cách dùng khác nhau. Hãy nhờ bác sĩ, dược sĩ hoặc điều dưỡng xem bạn dùng thử "
    "mỗi lần tái khám.</p>",
    fig("hen-binh-xit.svg", "Sáu bước dùng bình xịt định liều với buồng đệm",
        "Cách dùng bình xịt định liều với buồng đệm. " + GRAPHIC),
    "<p>Với <b>bình hít bột khô</b> (ví dụ dạng đĩa tròn, dạng ống xoay): không lắc, không thở vào bình, "
    "cần hít <b>nhanh và mạnh</b> từ đầu, khác với bình xịt định liều cần hít chậm.</p>",

    h2(6, "kiem-soat", "Thế nào là hen được kiểm soát tốt?"),
    "<p>GINA dùng 4 câu hỏi về <b>4 tuần gần nhất</b>. Hen được kiểm soát tốt khi trả lời “không” với cả 4:</p>",
    ul([
        "Có triệu chứng ban ngày hơn 2 lần mỗi tuần?",
        "Có thức giấc ban đêm vì hen?",
        "Phải dùng thuốc cắt cơn hơn 2 lần mỗi tuần? (không tính liều dùng trước khi vận động; với AIR/MART, bác sĩ đánh giá theo cách riêng)",
        "Có bị giới hạn hoạt động vì hen?",
    ]),
    "<p>Ngoài triệu chứng, bác sĩ còn đánh giá <b>nguy cơ cơn nặng trong tương lai</b>: từng có cơn phải cấp cứu, dùng nhiều thuốc cắt cơn, "
    "chức năng phổi thấp, hút thuốc, không dùng corticoid hít, sai kỹ thuật hít.</p>",
    fig("hen-ke-hoach.svg", "Kế hoạch hành động hen ba vùng: xanh kiểm soát tốt, vàng đang nặng lên, đỏ cơn nặng cần gọi 115",
        "Kế hoạch hành động hen. " + GRAPHIC),
    "<p>Mỗi người bị hen nên có một <b>kế hoạch hành động bằng văn bản</b>, ghi rõ tên thuốc, liều, khi nào tăng thuốc, "
    "khi nào uống corticoid và khi nào phải đi cấp cứu. Kế hoạch này giảm được số cơn nặng phải nhập viện.</p>",

    h2(7, "yeu-to-kich-phat", "Tránh yếu tố kích phát"),
    ul([
        "<b>Không hút thuốc</b> và tránh khói thuốc thụ động; thuốc lá điện tử cũng gây hại đường thở.",
        "Giảm bụi nhà, mạt bụi: giặt chăn ga bằng nước nóng mỗi tuần, hạn chế thảm, thú nhồi bông trong phòng ngủ.",
        "Tránh khói bếp than, nhang khói trong phòng kín; theo dõi chỉ số ô nhiễm không khí, đeo khẩu trang khi ô nhiễm cao.",
        "<b>Tiêm vắc xin cúm mỗi năm</b>; hỏi bác sĩ về vắc xin phế cầu, COVID-19 và các vắc xin khác phù hợp với tuổi. "
        f'Xem thêm bài <a href="{URL_CUM}">Cúm mùa</a>.',
        "Báo bác sĩ trước khi dùng aspirin hoặc thuốc giảm đau kháng viêm nếu từng bị hen nặng lên sau khi dùng; "
        "thuốc chẹn beta (kể cả thuốc nhỏ mắt) cũng cần thận trọng.",
        "Hen liên quan nghề nghiệp: nếu triệu chứng đỡ vào ngày nghỉ, cần báo bác sĩ.",
        "Vận động đều đặn có lợi; nếu khó thở khi gắng sức, hỏi bác sĩ cách dùng thuốc trước khi tập.",
    ]),
    box("info", "Hen khi mang thai",
        "<p>Không tự ngưng thuốc hen khi có thai. Hen không kiểm soát gây hại cho mẹ và thai nhiều hơn thuốc hít. "
        "Hãy báo bác sĩ để được điều chỉnh và theo dõi sát hơn.</p>"),

    h2(8, "con-hen-nang", "Nhận biết cơn hen nặng"),
    box("danger", "Gọi 115 hoặc đến cấp cứu ngay nếu:",
        ul([
            "Khó thở nhiều, nói không thành câu, phải ngồi cúi người ra trước để thở.",
            "Thở rất nhanh, co kéo cơ cổ, lõm hõm ức và khe sườn.",
            "Môi hoặc đầu ngón tay tím tái; lơ mơ, lú lẫn, kiệt sức.",
            "Thuốc cắt cơn không đỡ, hoặc đỡ rất ngắn rồi khó thở lại.",
            "Lưu lượng đỉnh dưới 50% mức tốt nhất của bản thân.",
            "Tiếng khò khè giảm hoặc mất đi trong khi vẫn rất khó thở (dấu hiệu nặng, không phải đỡ).",
        ]) + "<p>Trong lúc chờ: ngồi thẳng, bình tĩnh, dùng thuốc cắt cơn theo kế hoạch đã được bác sĩ hướng dẫn.</p>" + DANGER),
    "<p>Sau mỗi cơn hen phải cấp cứu hoặc phải uống corticoid, nên tái khám sớm trong vòng vài ngày để rà soát nguyên nhân, "
    "kỹ thuật hít và điều chỉnh thuốc dự phòng.</p>",
])

HEN_FAQ = [
    ("Hen phế quản có chữa khỏi được không?",
     "Hiện chưa chữa khỏi hẳn, nhưng đa số người bệnh kiểm soát tốt, gần như không có triệu chứng và hiếm khi có cơn nặng nếu dùng thuốc chống viêm đều, đúng kỹ thuật. Một số người có thể giảm bậc thuốc khi ổn định lâu dài theo chỉ định của bác sĩ."),
    ("Dùng corticoid dạng hít lâu dài có hại không?",
     "Corticoid hít dùng liều thấp đến trung bình đi thẳng vào phổi, lượng vào máu rất ít nên an toàn hơn nhiều so với corticoid uống. Tác dụng phụ thường gặp là khàn tiếng, nấm miệng, có thể giảm bằng buồng đệm và súc miệng sau khi hít."),
    ("Tôi chỉ dùng salbutamol khi khó thở, có được không?",
     "Theo GINA và NICE/BTS/SIGN 2024, người lớn và thanh thiếu niên bị hen không nên chỉ dùng salbutamol đơn độc mà không có corticoid hít, vì không điều trị được viêm và làm tăng nguy cơ cơn nặng. Hãy gặp bác sĩ để được đổi sang phác đồ có thuốc chống viêm."),
    ("Người bị hen có chơi thể thao được không?",
     "Được, và nên vận động đều. Nếu khó thở khi gắng sức, đó thường là dấu hiệu hen chưa kiểm soát tốt. Bác sĩ có thể điều chỉnh thuốc dự phòng và hướng dẫn dùng thuốc trước khi tập, khởi động kỹ."),
    ("Hen và COPD khác nhau thế nào?",
     "Hen thường bắt đầu từ trẻ hoặc người trẻ, triệu chứng thay đổi từng lúc, tắc nghẽn có thể hồi phục. COPD thường gặp ở người trên 40 tuổi hút thuốc lâu năm, khó thở tăng dần và tắc nghẽn không hồi phục hoàn toàn. Một số người có cả hai; bác sĩ dựa vào đo chức năng hô hấp để phân biệt."),
]

HEN_REF = [
    nice("ng245", "Asthma: diagnosis, monitoring and chronic asthma management (BTS, NICE, SIGN), 2024"),
    ref("Reddel HK, Bacharier LB, Bateman ED, et al. Global Initiative for Asthma Strategy 2021: executive summary and rationale for key changes. Eur Respir J. 2022;59(1):2102730.", "10.1183/13993003.02730-2021"),
    ref("Simpson AJ, et al. Global Initiative for Asthma Updates for Diagnosing Asthma in Adults. JAMA Netw Open. 2026;9(5):e2611907.", "10.1001/jamanetworkopen.2026.11907"),
]

# ============================================================ 3. ĐỘT QUỴ
DQ = "".join([
    "<p>Đột quỵ (tai biến mạch máu não) xảy ra khi một vùng não bị thiếu máu nuôi hoặc bị chảy máu đột ngột. "
    "Mỗi phút não không được cấp máu, hàng triệu tế bào thần kinh chết đi. Đột quỵ là nguyên nhân hàng đầu gây tử vong và tàn tật "
    "ở người trưởng thành, nhưng <b>nếu được điều trị sớm, nhiều người hồi phục tốt</b>.</p>",
    "<p>Bài viết giúp nhận biết sớm, xử trí đúng khi chờ cấp cứu, hiểu các phương pháp điều trị và phòng tái phát, "
    "dựa trên hướng dẫn xử trí sớm đột quỵ nhồi máu não năm 2026 của Hội Tim mạch Hoa Kỳ và Hội Đột quỵ Hoa Kỳ (AHA/ASA) và hướng dẫn NICE.</p>",

    h2(1, "phan-loai", "Có mấy loại đột quỵ?"),
    table(["Loại", "Cơ chế", "Tỷ lệ ước tính"], [
        ["<b>Nhồi máu não</b> (đột quỵ thiếu máu)", "Cục máu đông hoặc mảng xơ vữa làm tắc mạch máu não; cục máu đông có thể từ tim (rung nhĩ) bắn lên", "Khoảng 80–85%"],
        ["<b>Xuất huyết não</b>", "Mạch máu trong não vỡ, thường do tăng huyết áp lâu năm, dị dạng mạch, thuốc chống đông", "Khoảng 10–15%"],
        ["<b>Xuất huyết dưới nhện</b>", "Thường do vỡ túi phình mạch não; đau đầu dữ dội đột ngột “chưa từng có”", "Ít gặp hơn"],
    ]),
    "<p><b>Cơn thiếu máu não thoáng qua</b> (TIA, “đột quỵ nhỏ”) có triệu chứng giống đột quỵ nhưng tự hết, thường trong vài phút đến vài giờ. "
    "Đây là <b>lời cảnh báo</b>: nguy cơ đột quỵ thật sự trong những ngày sau đó rất cao. Người bị TIA cần được khám chuyên khoa ngay, "
    "không chờ đợi.</p>",

    h2(2, "nhan-biet", "Nhận biết đột quỵ: BE-FAST"),
    fig("dq-be-fast.svg", "Các dấu hiệu đột quỵ BE-FAST: thăng bằng, mắt, mặt, tay, lời nói, thời gian gọi 115",
        "Nhận biết đột quỵ theo BE-FAST. " + GRAPHIC),
    "<p>Ngoài 6 dấu hiệu BE-FAST (hình đầu bài), đột quỵ có thể biểu hiện bằng <b>đau đầu dữ dội đột ngột</b> (nhất là kèm nôn, cổ cứng), "
    "lú lẫn, hoặc hôn mê. Điểm chung là triệu chứng <b>xuất hiện đột ngột</b>.</p>",
    box("danger", "Chỉ cần MỘT dấu hiệu đột ngột: gọi 115 ngay",
        "<p>Không chờ xem có tự hết không. Kể cả khi triệu chứng đã đỡ hoặc hết sau vài phút, vẫn cần đi cấp cứu ngay.</p>"
        "<p>Ghi lại <b>thời điểm người bệnh còn bình thường lần cuối</b>. Nếu phát hiện khi vừa ngủ dậy, mốc là lúc đi ngủ. "
        "Đây là thông tin quyết định người bệnh có được dùng thuốc tiêu sợi huyết hay can thiệp hay không.</p>" + DANGER),

    h2(3, "trong-luc-cho", "Làm gì trong lúc chờ cấp cứu?"),
    fig("dq-trong-luc-cho.svg", "Những việc nên và không nên làm khi chờ xe cấp cứu đột quỵ",
        "Việc nên và không nên khi nghi đột quỵ. " + GRAPHIC),
    "<p>Không cho người bệnh ăn uống vì đột quỵ thường làm rối loạn nuốt, dễ sặc vào phổi gây viêm phổi. "
    "Hướng dẫn AHA/ASA khuyến cáo <b>sàng lọc khả năng nuốt trước khi cho ăn uống</b> bằng đường miệng. "
    "Không tự cho uống aspirin vì chưa biết là nhồi máu hay xuất huyết não: aspirin có thể làm chảy máu nặng hơn. "
    "Các biện pháp dân gian như cạo gió, chích máu đầu ngón tay không có tác dụng và làm mất thời gian quý giá.</p>",
    "<p>Nên đến bệnh viện có khả năng điều trị đột quỵ (có chụp CT/MRI và đơn vị đột quỵ). Nhân viên cấp cứu 115 "
    "thường biết nên chuyển đến đâu.</p>",

    h2(4, "dieu-tri-cap", "Điều trị trong giai đoạn cấp"),
    "<p>Tại bệnh viện, người bệnh được <b>chụp CT hoặc MRI não</b> ngay để phân biệt nhồi máu hay xuất huyết, "
    "đồng thời đo đường huyết, xét nghiệm máu, điện tâm đồ.</p>",
    fig("dq-gio-vang.svg", "Mốc thời gian điều trị đột quỵ nhồi máu não: tiêu sợi huyết trong 4,5 giờ, lấy huyết khối tới 24 giờ",
        "“Giờ vàng” trong đột quỵ nhồi máu não. " + GRAPHIC),
    "<h3 id=\"tieu-soi-huyet\">Thuốc tiêu sợi huyết</h3>",
    "<p>Với nhồi máu não, thuốc tiêu sợi huyết (alteplase hoặc tenecteplase) đường tĩnh mạch giúp làm tan cục máu đông. "
    "Thuốc dùng cho người đủ điều kiện, thường <b>trong vòng 4,5 giờ</b> từ khi còn bình thường lần cuối; "
    "càng dùng sớm, hiệu quả càng cao. Hướng dẫn AHA/ASA 2026 đã cập nhật lựa chọn thuốc, tiêu chuẩn chỉ định và điều chỉnh "
    "danh sách chống chỉ định. Thuốc có nguy cơ chảy máu nên bác sĩ sẽ cân nhắc kỹ và giải thích với gia đình.</p>",
    "<h3 id=\"lay-huyet-khoi\">Lấy huyết khối bằng dụng cụ</h3>",
    "<p>Khi tắc một mạch máu lớn trong não, bác sĩ có thể luồn ống thông từ động mạch ở bẹn hoặc cổ tay lên não để kéo cục máu đông ra. "
    "Ở người được chọn lọc qua chẩn đoán hình ảnh, can thiệp có thể thực hiện tới <b>24 giờ</b>. "
    "Hướng dẫn 2026 cũng cập nhật tiêu chuẩn chọn người bệnh cho can thiệp này.</p>",
    "<h3 id=\"xuat-huyet-nao\">Xuất huyết não</h3>",
    "<p>Điều trị tập trung vào kiểm soát huyết áp, đảo ngược tác dụng thuốc chống đông nếu đang dùng, theo dõi tại đơn vị đột quỵ "
    "hoặc hồi sức, và phẫu thuật trong một số trường hợp.</p>",
    "<h3 id=\"cham-soc-chung\">Chăm sóc chung</h3>",
    ul([
        "Theo dõi tại <b>đơn vị đột quỵ</b> giúp giảm tử vong và tàn tật.",
        "Kiểm soát đường huyết, huyết áp, nhiệt độ; phòng viêm phổi hít, huyết khối tĩnh mạch chân, loét tì đè.",
        "Sàng lọc nuốt trước khi ăn uống; tập vận động sớm khi tình trạng cho phép.",
    ]),

    h2(5, "nguy-co", "Yếu tố nguy cơ và phòng ngừa"),
    "<p>Phần lớn đột quỵ có thể phòng được bằng kiểm soát yếu tố nguy cơ.</p>",
    table(["Yếu tố", "Việc cần làm"], [
        ["<b>Tăng huyết áp</b> (quan trọng nhất)", f'Đo định kỳ, điều trị đạt mục tiêu. Xem bài <a href="{URL_HA}">Tăng huyết áp</a>'],
        ["<b>Rung nhĩ</b>", "Mạch không đều: đi khám; nhiều người cần thuốc chống đông để phòng cục máu đông bắn lên não"],
        ["<b>Đái tháo đường</b>", f'Kiểm soát đường huyết và các yếu tố đi kèm. Xem bài <a href="{URL_DTD}">Đái tháo đường type 2</a>'],
        ["<b>Rối loạn mỡ máu</b>", "Hạ LDL-C theo mục tiêu; statin giảm nguy cơ đột quỵ nhồi máu não"],
        ["<b>Hút thuốc lá</b>", "Bỏ hoàn toàn, tránh khói thuốc thụ động"],
        ["<b>Rượu bia</b>", "Hạn chế tối đa; uống nhiều làm tăng nguy cơ cả nhồi máu và xuất huyết não"],
        ["<b>Ít vận động, thừa cân</b>", "150 phút vận động vừa mỗi tuần, ăn nhạt, nhiều rau, ít đồ chế biến sẵn"],
        ["<b>Ngưng thở khi ngủ</b>", "Ngáy to, ngưng thở, buồn ngủ ban ngày: đi khám để điều trị"],
    ]),

    h2(6, "phong-tai-phat", "Phòng đột quỵ tái phát"),
    "<p>Người đã bị đột quỵ hoặc TIA có nguy cơ tái phát cao, nhất là trong những tuần đầu. Bác sĩ sẽ tìm nguyên nhân "
    "(siêu âm mạch cảnh, siêu âm tim, theo dõi điện tim dài hạn tìm rung nhĩ…) để chọn cách phòng phù hợp:</p>",
    ul([
        "<b>Thuốc chống kết tập tiểu cầu</b> (aspirin, clopidogrel) cho đa số nhồi máu não không do tim; một số trường hợp dùng phối hợp 2 thuốc trong thời gian ngắn.",
        "<b>Thuốc chống đông</b> nếu do rung nhĩ.",
        "<b>Statin</b> và kiểm soát huyết áp lâu dài.",
        "<b>Phẫu thuật bóc nội mạc hoặc đặt stent động mạch cảnh</b> khi hẹp nặng động mạch cảnh có triệu chứng.",
        "Thay đổi lối sống như phần trên.",
    ]),
    box("warn", "Lưu ý khi dùng thuốc phòng tái phát",
        ul([
            "Không tự ngưng thuốc chống kết tập tiểu cầu hoặc chống đông, kể cả khi đi nhổ răng, nội soi, phẫu thuật: phải hỏi bác sĩ kê đơn.",
            "Báo bác sĩ nếu đi ngoài phân đen, nôn ra máu, chảy máu chân răng kéo dài, bầm tím nhiều.",
            "Không tự dùng thêm thuốc giảm đau kháng viêm, thực phẩm chức năng “bổ não”, “thông mạch” khi đang dùng thuốc chống đông vì có thể tăng chảy máu.",
        ])),

    h2(7, "phuc-hoi", "Phục hồi chức năng sau đột quỵ"),
    "<p>Phục hồi chức năng nên bắt đầu sớm, ngay khi tình trạng ổn định, và kéo dài sau khi xuất viện. "
    "Não có khả năng tự tổ chức lại; tập luyện đều đặn giúp tận dụng khả năng này. Hướng dẫn phục hồi chức năng sau đột quỵ "
    "năm 2026 của AHA/ASA nhấn mạnh vai trò của nhóm đa chuyên ngành và sự tham gia của gia đình.</p>",
    ul([
        "<b>Vận động trị liệu</b>: tập ngồi, đứng, đi, giữ thăng bằng, phòng ngã.",
        "<b>Hoạt động trị liệu</b>: tập ăn uống, mặc quần áo, vệ sinh cá nhân.",
        "<b>Ngôn ngữ trị liệu</b>: tập nói, hiểu lời, và tập nuốt an toàn.",
        "<b>Chăm sóc tâm lý</b>: trầm cảm, lo âu sau đột quỵ rất thường gặp và điều trị được. Người nhà nên để ý khi người bệnh buồn bã, mất hứng thú kéo dài.",
        "Phòng biến chứng: loét tì đè, co rút khớp, đau vai bên liệt, nhiễm trùng tiết niệu.",
    ]),
    "<p>Hỏi bác sĩ trước khi lái xe trở lại sau đột quỵ hoặc TIA.</p>",
])

DQ_FAQ = [
    ("Triệu chứng tự hết sau vài phút thì có cần đi viện không?",
     "Có, cần đi ngay. Đó có thể là cơn thiếu máu não thoáng qua (TIA), báo hiệu nguy cơ đột quỵ thật sự rất cao trong những ngày tới. Được khám và điều trị sớm giúp giảm rõ nguy cơ này."),
    ("Có nên chích máu đầu ngón tay khi nghi đột quỵ không?",
     "Không. Chích máu, cạo gió không có tác dụng và làm mất thời gian vàng. Việc cần làm là gọi 115, ghi lại thời điểm khởi phát, cho nằm nghiêng nếu nôn, không cho ăn uống."),
    ("Tại sao không được tự cho uống aspirin?",
     "Vì chưa biết là nhồi máu hay xuất huyết não khi chưa chụp CT hoặc MRI. Nếu là xuất huyết, aspirin có thể làm chảy máu nặng hơn. Ngoài ra người bệnh có thể bị rối loạn nuốt, dễ sặc."),
    ("Người trẻ có bị đột quỵ không?",
     "Có. Đột quỵ ở người trẻ tuy ít hơn nhưng đang được ghi nhận nhiều hơn, liên quan tăng huyết áp, hút thuốc, rượu bia, ma túy, bệnh tim bẩm sinh, rối loạn đông máu, bóc tách động mạch. Dấu hiệu nhận biết và cách xử trí giống người lớn tuổi."),
    ("Sau đột quỵ bao lâu thì hồi phục?",
     "Tùy mức độ và vị trí tổn thương. Phần lớn tiến bộ nhanh nhất trong 3–6 tháng đầu, nhưng tập luyện vẫn mang lại cải thiện sau đó. Bắt đầu phục hồi chức năng sớm và đều đặn là yếu tố quan trọng."),
]

DQ_REF = [
    ref("Prabhakaran S, et al. 2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline From the American Heart Association/American Stroke Association. Stroke. 2026;57(8).", "10.1161/STR.0000000000000513"),
    ref("Richards LG, et al. 2026 Guideline for Adult Stroke Rehabilitation and Recovery. Stroke. 2026;57(10).", "10.1161/STR.0000000000000536"),
    ref("Greenberg SM, Ziai WC, Cordonnier C, et al. 2022 Guideline for the Management of Patients With Spontaneous Intracerebral Hemorrhage. Stroke. 2022;53(7).", "10.1161/STR.0000000000000407"),
    ref("Aroor S, Singh R, Goldstein LB. BE-FAST (Balance, Eyes, Face, Arm, Speech, Time): Reducing the Proportion of Strokes Missed Using the FAST Mnemonic. Stroke. 2017;48(2):479-481.", "10.1161/STROKEAHA.116.015169"),
    nice("ng128", "Stroke and transient ischaemic attack in over 16s: diagnosis and initial management"),
]

# ============================================================ 4. VIÊM PHỔI MẮC PHẢI CỘNG ĐỒNG
VP = "".join([
    "<p>Viêm phổi mắc phải cộng đồng là viêm phổi xảy ra ở người đang sống ngoài bệnh viện, không mới nằm viện gần đây. "
    "Đây là bệnh nhiễm trùng thường gặp, có thể nhẹ và điều trị tại nhà, nhưng cũng có thể nặng, nhất là ở người cao tuổi, "
    "người có bệnh nền. Nhận biết sớm dấu hiệu nặng và dùng kháng sinh đúng là chìa khóa.</p>",
    "<p>Bài viết dựa trên hướng dẫn của Hội Lồng ngực Hoa Kỳ (ATS) năm 2025, hướng dẫn ATS/IDSA năm 2019 và các hướng dẫn NICE.</p>",

    h2(1, "nguyen-nhan", "Nguyên nhân"),
    ul([
        "<b>Vi khuẩn</b>: thường gặp nhất là phế cầu (<i>Streptococcus pneumoniae</i>); ngoài ra <i>Haemophilus influenzae</i>, "
        "<i>Mycoplasma pneumoniae</i>, <i>Legionella</i>, tụ cầu vàng… Ở một số người có bệnh nền, có thể gặp vi khuẩn kháng thuốc.",
        "<b>Virus</b>: cúm, virus hợp bào hô hấp (RSV), SARS-CoV-2 và các virus đường hô hấp khác. "
        "Viêm phổi có thể do virus đơn thuần hoặc bội nhiễm vi khuẩn sau cúm.",
        "Thường không xác định được tác nhân cụ thể dù đã làm xét nghiệm, nên điều trị ban đầu dựa vào kinh nghiệm và mức độ nặng.",
    ]),
    "<p><b>Ai dễ bị viêm phổi và dễ nặng?</b> Người từ 65 tuổi, trẻ nhỏ, người hút thuốc, uống nhiều rượu, người có bệnh phổi mạn "
    "(COPD, hen), suy tim, đái tháo đường, bệnh thận, bệnh gan, suy giảm miễn dịch, người sau đột quỵ hoặc có rối loạn nuốt.</p>",

    h2(2, "trieu-chung", "Triệu chứng"),
    ul([
        "Ho, có thể khạc đờm vàng, xanh hoặc lẫn máu.",
        "Sốt, rét run; mệt mỏi, chán ăn.",
        "Khó thở, thở nhanh; đau ngực tăng khi hít sâu hoặc ho.",
    ]),
    box("warn", "Người cao tuổi có thể không sốt",
        "<p>Ở người cao tuổi, viêm phổi có thể chỉ biểu hiện bằng <b>lú lẫn mới xuất hiện</b>, ăn uống kém, ngã, mệt lả hoặc "
        "bệnh nền nặng lên, mà không sốt hay ho nhiều. Người nhà cần nghĩ tới viêm phổi khi người cao tuổi thay đổi đột ngột.</p>"),
    f'<p>Cảm lạnh, cúm thường chỉ gây sốt, ho, đau họng và đỡ dần sau vài ngày. Nếu sốt kéo dài, sốt lại sau khi đã đỡ, '
    f'khó thở tăng hoặc đau ngực, cần đi khám để kiểm tra viêm phổi. Xem thêm bài <a href="{URL_CUM}">Cúm mùa</a>.</p>',

    h2(3, "chan-doan", "Chẩn đoán"),
    "<p>Bác sĩ hỏi bệnh, nghe phổi, đo nhịp thở, mạch, huyết áp, nhiệt độ và <b>độ bão hòa oxy</b> (SpO<sub>2</sub>). "
    "Các xét nghiệm thường dùng:</p>",
    ul([
        "<b>X-quang ngực</b> để xác định có viêm phổi và mức độ lan rộng.",
        "<b>Siêu âm phổi</b> tại giường: hướng dẫn ATS 2025 đã đánh giá vai trò của siêu âm phổi trong chẩn đoán, hữu ích khi có bác sĩ được đào tạo.",
        "Xét nghiệm máu: công thức máu, CRP; chức năng thận (urê, creatinin), đường huyết; khí máu khi suy hô hấp.",
        "Xét nghiệm tìm virus (cúm, COVID-19, RSV) trong mùa dịch; cấy đờm, cấy máu, xét nghiệm kháng nguyên nước tiểu ở người bệnh nặng nằm viện.",
    ]),

    h2(4, "danh-gia-muc-do", "Đánh giá mức độ: điều trị tại nhà hay nằm viện?"),
    fig("vp-crb65.svg", "Thang điểm CRB-65 gồm lú lẫn, nhịp thở, huyết áp, tuổi từ 65 và ý nghĩa 0, 1–2, 3–4 điểm",
        "Thang điểm CRB-65. " + GRAPHIC),
    "<p>Tại phòng khám, bác sĩ dùng thang điểm <b>CRB-65</b> kết hợp đánh giá lâm sàng để quyết định nơi điều trị. "
    "Tại bệnh viện, thang điểm <b>CURB-65</b> bổ sung thêm chỉ số urê máu (trên 7 mmol/L). Ngoài điểm số, bác sĩ còn xem "
    "độ bão hòa oxy, bệnh nền, khả năng ăn uống, uống thuốc và có người chăm sóc tại nhà hay không. "
    "SpO<sub>2</sub> dưới 92% thường là chỉ định nhập viện.</p>",

    h2(5, "dieu-tri", "Điều trị"),
    "<h3 id=\"khang-sinh\">Kháng sinh</h3>",
    ul([
        "Viêm phổi do vi khuẩn cần <b>kháng sinh do bác sĩ kê</b>; bắt đầu càng sớm càng tốt khi đã chẩn đoán, nhất là với ca nặng.",
        "Ca nhẹ ở người khỏe mạnh điều trị tại nhà thường dùng kháng sinh uống, ví dụ amoxicillin. Lựa chọn thay đổi tùy tuổi, bệnh nền, dị ứng thuốc và tình hình kháng thuốc tại địa phương.",
        "Theo NICE, viêm phổi mức độ nhẹ thường dùng kháng sinh <b>5 ngày</b> nếu đáp ứng tốt. Hướng dẫn ATS 2025 cũng xem xét lại thời gian dùng kháng sinh. "
        "Bác sĩ quyết định thời gian dựa trên đáp ứng; không tự ngưng sớm hay tự kéo dài.",
        "Hướng dẫn ATS 2025 đề cập tình huống <b>xét nghiệm virus dương tính</b>: bác sĩ thường vẫn cân nhắc dùng kháng sinh ban đầu, vì nhiễm vi khuẩn kèm theo không loại trừ được ngay.",
        "Nếu do cúm, bác sĩ có thể kê thêm thuốc kháng virus cúm.",
    ]),
    box("warn", "Không tự mua kháng sinh",
        "<p>Tự dùng kháng sinh không đúng loại, không đủ liều làm bệnh kéo dài, che lấp dấu hiệu nặng và tạo vi khuẩn kháng thuốc. "
        "Kháng sinh không có tác dụng với cảm lạnh, cúm thông thường.</p>"),
    "<h3 id=\"tai-benh-vien\">Điều trị tại bệnh viện</h3>",
    "<p>Người bệnh nặng được dùng kháng sinh đường tĩnh mạch, thở oxy, truyền dịch, theo dõi sát; ca rất nặng cần hồi sức tích cực. "
    "Với viêm phổi nặng, hướng dẫn ATS 2025 đã đánh giá việc dùng <b>corticoid toàn thân</b>; bác sĩ quyết định tùy từng trường hợp.</p>",
    "<h3 id=\"cham-soc-tai-nha\">Chăm sóc tại nhà</h3>",
    ul([
        "Nghỉ ngơi, uống đủ nước, ăn đủ chất dù chán ăn.",
        "Hạ sốt, giảm đau bằng paracetamol theo liều trên nhãn hoặc theo bác sĩ.",
        "Không hút thuốc; tránh dùng thuốc giảm ho mạnh khi ho có đờm.",
        "Theo dõi nhịp thở, nhiệt độ; nếu có máy đo SpO<sub>2</sub>, đo vài lần mỗi ngày.",
        "Tái khám nếu <b>không đỡ sau 48–72 giờ</b> dùng kháng sinh, hoặc bất kỳ lúc nào có dấu hiệu nặng.",
    ]),
    box("danger", "Đi cấp cứu ngay nếu:",
        ul([
            "Khó thở tăng, thở nhanh, nói không thành câu.",
            "Môi, đầu ngón tay tím; SpO<sub>2</sub> dưới 92% (hoặc thấp hơn mức bác sĩ đã dặn với người có bệnh phổi mạn).",
            "Lú lẫn, li bì, khó đánh thức.",
            "Đau ngực nhiều, ho ra máu nhiều.",
            "Tụt huyết áp, chóng mặt khi đứng, tiểu rất ít.",
            "Không ăn uống được, nôn nhiều không uống được thuốc.",
        ]) + DANGER),

    h2(6, "hoi-phuc", "Hồi phục sau viêm phổi"),
    fig("vp-hoi-phuc.svg", "Mốc hồi phục sau viêm phổi: 1 tuần hết sốt, 4 tuần đỡ đau ngực và đờm, 6 tuần đỡ ho và khó thở, 3 tháng hết hầu hết triệu chứng, 6 tháng trở lại bình thường",
        "Mốc hồi phục sau viêm phổi theo NICE CG191. " + GRAPHIC),
    "<p>Ho và mệt có thể kéo dài nhiều tuần dù đã khỏi nhiễm trùng, đây là bình thường. Tuy nhiên, nếu triệu chứng không theo "
    "các mốc trên hoặc nặng lên, cần tái khám. Người hút thuốc hoặc trên 50 tuổi có thể được bác sĩ hẹn chụp lại X-quang ngực "
    "sau khoảng 6 tuần để chắc chắn phổi đã sạch và không có bệnh khác ẩn bên dưới.</p>",

    h2(7, "phong-ngua", "Phòng ngừa"),
    ul([
        "<b>Vắc xin phế cầu</b>: khuyến cáo cho người từ 65 tuổi (một số quốc gia từ 50 tuổi) và người có bệnh nền, theo chỉ định của bác sĩ.",
        "<b>Vắc xin cúm mỗi năm</b>; vắc xin COVID-19 theo khuyến cáo hiện hành; vắc xin RSV cho người cao tuổi theo tư vấn của bác sĩ.",
        "<b>Bỏ thuốc lá</b>, hạn chế rượu bia.",
        "Kiểm soát tốt bệnh nền: đái tháo đường, bệnh phổi, bệnh tim.",
        "Rửa tay thường xuyên, che miệng khi ho, đeo khẩu trang khi có triệu chứng hô hấp.",
        "Người có rối loạn nuốt (sau đột quỵ, sa sút trí tuệ): ăn ngồi thẳng, thức ăn mềm phù hợp, vệ sinh răng miệng tốt để giảm viêm phổi hít.",
    ]),
])

VP_FAQ = [
    ("Viêm phổi có lây không?",
     "Các vi khuẩn, virus gây viêm phổi có thể lây qua giọt bắn khi ho, hắt hơi. Nhưng người tiếp xúc không nhất thiết bị viêm phổi; nhiều người chỉ bị cảm nhẹ hoặc không bệnh. Che miệng khi ho, rửa tay, đeo khẩu trang giúp hạn chế lây."),
    ("Đã hết sốt có ngưng kháng sinh được không?",
     "Không tự ngưng. Hãy dùng đủ thời gian bác sĩ kê. Hướng dẫn hiện nay có xu hướng rút ngắn thời gian dùng kháng sinh ở người đáp ứng tốt, nhưng quyết định này do bác sĩ đưa ra dựa trên tình trạng thực tế."),
    ("Ho kéo dài sau viêm phổi có đáng lo không?",
     "Ho có thể kéo dài tới khoảng 6 tuần sau viêm phổi và thường tự hết. Cần tái khám nếu ho ngày càng nặng, sốt lại, ho ra máu, khó thở tăng, sụt cân, hoặc ho kéo dài quá mốc này."),
    ("Ai nên tiêm vắc xin phế cầu?",
     "Thường khuyến cáo cho người từ 65 tuổi và người lớn có bệnh nền như bệnh phổi, tim, gan, thận mạn, đái tháo đường, suy giảm miễn dịch, nghiện rượu, hút thuốc. Bác sĩ sẽ tư vấn loại vắc xin và lịch tiêm phù hợp."),
    ("Có thể điều trị viêm phổi tại nhà không?",
     "Có, với ca nhẹ ở người không có dấu hiệu nặng, ăn uống và uống thuốc được, có người chăm sóc. Bác sĩ dựa vào thang điểm CRB-65, độ bão hòa oxy và bệnh nền để quyết định. Cần tái khám nếu không đỡ sau 48–72 giờ."),
]

VP_REF = [
    ref("Jones BE, et al. Diagnosis and Management of Community-acquired Pneumonia. An Official American Thoracic Society Clinical Practice Guideline. Am J Respir Crit Care Med. 2025.", "10.1164/rccm.202507-1692ST"),
    ref("Metlay JP, Waterer GW, Long AC, et al. Diagnosis and Treatment of Adults with Community-acquired Pneumonia. An Official Clinical Practice Guideline of the ATS and IDSA. Am J Respir Crit Care Med. 2019;200(7):e45-e67.", "10.1164/rccm.201908-1581ST"),
    ref("Lim WS, van der Eerden MM, Laing R, et al. Defining community acquired pneumonia severity on presentation to hospital: an international derivation and validation study. Thorax. 2003;58(5):377-382.", "10.1136/thorax.58.5.377"),
    nice("ng138", "Pneumonia (community-acquired): antimicrobial prescribing"),
    nice("cg191", "Pneumonia in adults: diagnosis and management"),
]


def build():
    out = [
        art("roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri",
            "Rối loạn mỡ máu: đọc chỉ số, mục tiêu LDL-C và điều trị theo hướng dẫn mới",
            "tim-mach", MM,
            ["Mỡ máu cao thường không có triệu chứng; chỉ phát hiện qua xét nghiệm máu.",
             "LDL-C là mục tiêu điều trị chính; mức cần đạt tùy nguy cơ tim mạch của từng người.",
             "Người đã có bệnh tim mạch do xơ vữa: mục tiêu LDL-C dưới 1,4 mmol/L (55 mg/dL) theo ESC/EAS.",
             "Nên đo Lp(a) ít nhất một lần trong đời.",
             "Statin là thuốc hàng đầu; có thể thêm ezetimibe, thuốc nhóm PCSK9 nếu chưa đạt mục tiêu.",
             "Không tự ngưng thuốc khi chỉ số đã về bình thường."],
            MM_FAQ, MM_REF,
            ("mm-muc-tieu-ldl.svg", "Mục tiêu LDL-C theo mức nguy cơ tim mạch", "Mục tiêu LDL-C theo ESC/EAS 2019, cập nhật 2025. " + GRAPHIC),
            "Rối loạn mỡ máu: chỉ số, mục tiêu LDL-C, statin và thuốc mới",
            "Cách đọc LDL-C, HDL-C, triglycerid, Lp(a); mục tiêu LDL-C theo nguy cơ; lối sống, statin, ezetimibe, PCSK9 theo ESC/EAS 2025 và ACC/AHA 2026.",
            "Đọc kết quả mỡ máu thế nào, LDL-C bao nhiêu là đạt, khi nào cần statin và thuốc phối hợp, theo ESC/EAS 2025 và hướng dẫn ACC/AHA 2026."),
        art("hen-phe-quan-nguoi-lon-chan-doan-dieu-tri",
            "Hen phế quản ở người lớn: chẩn đoán, thuốc cắt cơn, thuốc dự phòng và kế hoạch hành động",
            "ho-hap", HEN,
            ["Hen là viêm mạn tính đường thở; kiểm soát tốt được nhờ thuốc chống viêm dạng hít.",
             "Cần xác nhận chẩn đoán bằng đo chức năng hô hấp, FeNO hoặc lưu lượng đỉnh.",
             "Người lớn không nên chỉ dùng salbutamol đơn độc mà không có corticoid hít.",
             "ICS-formoterol khi cần (AIR) hoặc duy trì và cắt cơn bằng một bình (MART) là lựa chọn ưu tiên.",
             "Kiểm tra kỹ thuật hít mỗi lần tái khám; có kế hoạch hành động bằng văn bản.",
             "Nói không thành câu, tím môi, thuốc cắt cơn không đỡ: gọi 115."],
            HEN_FAQ, HEN_REF,
            ("hen-ke-hoach.svg", "Kế hoạch hành động hen ba vùng xanh, vàng, đỏ", "Kế hoạch hành động hen. " + GRAPHIC),
            "Hen phế quản người lớn: chẩn đoán, thuốc, kỹ thuật hít, cơn nặng",
            "Dấu hiệu hen, xét nghiệm chẩn đoán, thuốc cắt cơn và dự phòng theo GINA và NICE/BTS/SIGN 2024, cách dùng bình xịt, kế hoạch hành động, cơn hen nặng.",
            "Nhận biết và chẩn đoán hen, vì sao không nên chỉ dùng salbutamol, cách dùng bình xịt đúng, kế hoạch hành động và dấu hiệu cơn hen nặng cần cấp cứu."),
        art("dot-quy-dau-hieu-be-fast-cap-cuu-phong-ngua",
            "Đột quỵ: nhận biết BE-FAST, xử trí khi chờ cấp cứu, điều trị và phòng tái phát",
            "than-kinh", DQ,
            ["Chỉ cần một dấu hiệu đột ngột (méo miệng, yếu tay chân, nói khó, mất thăng bằng, nhìn mờ) là gọi 115 ngay.",
             "Ghi lại thời điểm người bệnh còn bình thường lần cuối.",
             "Không cho ăn uống, không tự cho uống aspirin, không chích máu đầu ngón tay.",
             "Tiêu sợi huyết trong 4,5 giờ và lấy huyết khối tới 24 giờ ở người đủ điều kiện.",
             "Triệu chứng tự hết (TIA) vẫn phải đi cấp cứu.",
             "Kiểm soát huyết áp, rung nhĩ, mỡ máu, đường huyết, bỏ thuốc lá để phòng tái phát."],
            DQ_FAQ, DQ_REF,
            ("dq-be-fast.svg", "Các dấu hiệu nhận biết đột quỵ theo BE-FAST", "Nhận biết đột quỵ theo BE-FAST. " + GRAPHIC),
            "Đột quỵ: dấu hiệu BE-FAST, giờ vàng, điều trị, phòng tái phát",
            "Nhận biết đột quỵ theo BE-FAST, việc nên và không nên khi chờ cấp cứu, tiêu sợi huyết, lấy huyết khối theo AHA/ASA 2026, phòng tái phát và phục hồi.",
            "Cách nhận biết đột quỵ theo BE-FAST, làm gì trong lúc chờ xe cấp cứu, “giờ vàng” điều trị, phòng tái phát và phục hồi chức năng theo hướng dẫn AHA/ASA 2026."),
        art("viem-phoi-mac-phai-cong-dong-trieu-chung-dieu-tri",
            "Viêm phổi mắc phải cộng đồng: triệu chứng, đánh giá mức độ, điều trị và phòng ngừa",
            "ho-hap", VP,
            ["Viêm phổi gây ho, sốt, khó thở, đau ngực; người cao tuổi có thể chỉ lú lẫn, không sốt.",
             "Bác sĩ dùng CRB-65 và độ bão hòa oxy để quyết định điều trị tại nhà hay nằm viện.",
             "Kháng sinh do bác sĩ kê; ca nhẹ thường dùng khoảng 5 ngày; không tự mua kháng sinh.",
             "Tái khám nếu không đỡ sau 48–72 giờ.",
             "Ho, mệt có thể kéo dài vài tuần; đa số hồi phục hoàn toàn trong 6 tháng.",
             "Tiêm vắc xin phế cầu, cúm; bỏ thuốc lá để phòng bệnh."],
            VP_FAQ, VP_REF,
            ("vp-crb65.svg", "Thang điểm CRB-65 đánh giá mức độ viêm phổi", "Thang điểm CRB-65. " + GRAPHIC),
            "Viêm phổi cộng đồng: triệu chứng, CRB-65, kháng sinh, phòng ngừa",
            "Nguyên nhân, triệu chứng, đánh giá mức độ bằng CRB-65, kháng sinh, chăm sóc tại nhà, dấu hiệu cần cấp cứu, hồi phục và vắc xin theo ATS 2025 và NICE.",
            "Viêm phổi cộng đồng: nhận biết, khi nào điều trị tại nhà hay nằm viện, dùng kháng sinh đúng, thời gian hồi phục và cách phòng bệnh theo ATS 2025, NICE."),
    ]
    for a in out:
        a["published"] = a["modified"] = DAY
    return out
