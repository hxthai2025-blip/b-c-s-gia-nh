"""Đợt bài 2 (viết lại 21/12/2026): Rối loạn mỡ máu, Hen phế quản người lớn, Đột quỵ,
Viêm phổi mắc phải cộng đồng.

Nguồn dùng để viết:
- Đọc trực tiếp văn bản khuyến cáo NICE: NG238 (mỡ máu), NG245 (hen, BTS/NICE/SIGN 2024),
  NG128 (đột quỵ, sửa 2025) và TA990 (tenecteplase), NG250 (viêm phổi, 9/2025; thay CG191, NG138).
- ESC/EAS 2019 và bản cập nhật 2025, ATS/IDSA 2019: số liệu đã được công bố rộng rãi.
- ACC/AHA 2026 (mỡ máu), AHA/ASA 2026 (đột quỵ), GINA 2025, ATS 2025 (viêm phổi): CHƯA đọc
  được toàn văn (máy chủ bị chặn); chỉ dùng các điểm có trong tóm tắt và nhiều bản tóm tắt
  chuyên môn trùng khớp nhau. Các điểm này được liệt kê trong HUONG_DAN_BAI_UU_TIEN.md để
  bác sĩ kiểm tra trước khi đăng.
Mọi DOI đã đối chiếu Crossref; mọi đường dẫn NICE đã mở được.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_viet import box as _box

DAY = "2026-12-21"
OLD = ["2026-12-17"]  # ngày cập nhật của phiên bản trước (fd-bai-moi 1.3.0)


def box(kind, title, body):
    # Giao diện hiển thị <b> trong hộp thành dòng tiêu đề riêng: in đậm trong thân hộp dùng <strong>.
    return _box(kind, title, body.replace("<b>", "<strong>").replace("</b>", "</strong>"))


def h3(slug, text):
    return f'<h3 id="{slug}">{text}</h3>'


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

# =================================================================== 1. RỐI LOẠN MỠ MÁU
MM = "".join([
    "<p>Rối loạn mỡ máu (rối loạn lipid máu, thường gọi là “mỡ máu cao”) hầu như không gây triệu chứng. "
    "Người bệnh vẫn ăn ngủ bình thường cho tới khi mỡ đã lắng đọng nhiều năm trong thành động mạch và gây nhồi máu cơ tim, "
    "đột quỵ hoặc tắc mạch chân. Điều đáng mừng là đây cũng là yếu tố nguy cơ tim mạch <b>dễ đo, dễ theo dõi và có nhiều cách điều trị hiệu quả</b>.</p>",
    "<p>Bài viết giúp bạn đọc hiểu phiếu xét nghiệm, biết mục tiêu LDL-C của mình, các lựa chọn từ ăn uống tới thuốc, "
    "và những điểm mới trong các hướng dẫn công bố năm 2025–2026.</p>",
    box("info", "Điểm mới trong các hướng dẫn 2025–2026",
        ul([
            "<b>Hướng dẫn rối loạn mỡ máu 2026 của Trường môn Tim mạch Hoa Kỳ và Hội Tim mạch Hoa Kỳ (ACC/AHA)</b>, công bố tháng 3/2026, thay thế bản 2018: "
            "đưa trở lại <b>mục tiêu LDL-C và non-HDL-C cụ thể</b>, dùng thang điểm PREVENT để ước tính nguy cơ, và khuyến cáo <b>mọi người lớn đo Lp(a) ít nhất một lần</b>.",
            "<b>Bản cập nhật 2025 của Hội Tim mạch châu Âu và Hội Xơ vữa động mạch châu Âu (ESC/EAS)</b> giữ nguyên các mục tiêu LDL-C và bổ sung khuyến cáo về acid bempedoic.",
            "Châu Âu và Hoa Kỳ nay gần nhau hơn: với người đã có bệnh tim mạch và nguy cơ rất cao, cả hai cùng hướng tới <b>LDL-C dưới 55 mg/dL (1,4 mmol/L)</b>.",
            "ACC/AHA 2026 không khuyến cáo dùng thực phẩm bổ sung để hạ LDL-C hay triglycerid.",
        ])),

    h2(1, "mo-mau-la-gi", "Mỡ máu là gì và vì sao gây hại?"),
    "<p>Cholesterol và triglycerid là hai loại mỡ chính trong máu. Cơ thể cần chúng để tạo màng tế bào, nội tiết tố, mật và dự trữ năng lượng. "
    "Mỡ không tan trong máu nên được chở đi trong những “hạt vận chuyển” gọi là <b>lipoprotein</b>.</p>",
    "<p>Hạt <b>LDL</b> chở cholesterol từ gan tới các mô. Khi có quá nhiều, hạt LDL lách qua lớp lót của thành động mạch, bị giữ lại, "
    "gây phản ứng viêm và dần tạo thành <b>mảng xơ vữa</b>. Mảng này làm hẹp lòng mạch; nguy hiểm hơn, mảng có thể nứt ra, "
    "cục máu đông hình thành tại chỗ và bít tắc mạch đột ngột, gây nhồi máu cơ tim hoặc nhồi máu não.</p>",
    "<p>Nguy cơ phụ thuộc vào cả <b>mức LDL-C</b> lẫn <b>số năm</b> phải chịu mức đó. Vì vậy, người có LDL-C cao từ trẻ "
    "(ví dụ do di truyền) có thể bị bệnh mạch vành rất sớm. Ngược lại, hạ LDL-C làm giảm biến cố tim mạch: "
    "các phân tích gộp thử nghiệm statin cho thấy mỗi 1 mmol/L (khoảng 39 mg/dL) LDL-C giảm được đi kèm khoảng một phần năm số biến cố tim mạch lớn ít đi.</p>",

    h2(2, "doc-ket-qua", "Đọc kết quả xét nghiệm mỡ máu"),
    fig("mm-chi-so.svg", "Các chỉ số mỡ máu: LDL-C, HDL-C, triglycerid, non-HDL-C, lipoprotein(a) và cách đổi đơn vị",
        "Các chỉ số trong xét nghiệm mỡ máu. " + GRAPHIC),
    "<p>Phiếu xét nghiệm ở Việt Nam có thể ghi theo mmol/L hoặc mg/dL. Bảng dưới đây là các mức tham khảo thường dùng "
    "cho người <b>chưa có bệnh tim mạch</b>; mức “đạt” của từng người do bác sĩ xác định theo nguy cơ.</p>",
    table(["Chỉ số", "Mức tham khảo", "Ghi chú"], [
        ["<b>LDL-C</b>", "Tùy nguy cơ (xem mục 6). Từ 4,9 mmol/L (190 mg/dL) trở lên là rất cao", "Mục tiêu điều trị chính"],
        ["<b>HDL-C</b>", "Thấp khi dưới 1,0 mmol/L (40 mg/dL) ở nam, dưới 1,2 mmol/L (khoảng 46 mg/dL) ở nữ", "Không dùng thuốc chỉ để nâng HDL-C"],
        ["<b>Triglycerid</b>", "Bình thường dưới 1,7 mmol/L (150 mg/dL); từ 5,6 mmol/L (500 mg/dL) là tăng nặng", "Rất cao (từ khoảng 11,3 mmol/L, tức 1000 mg/dL) có nguy cơ viêm tụy cấp"],
        ["<b>Non-HDL-C</b>", "Mục tiêu thường cao hơn mục tiêu LDL-C khoảng 0,8 mmol/L (30 mg/dL)", "= Cholesterol toàn phần − HDL-C; có ích khi triglycerid cao"],
        ["<b>Lp(a)</b>", "Thường xem là cao từ khoảng 50 mg/dL (khoảng 105–125 nmol/L)", "Chủ yếu do gen; đo một lần trong đời là đủ với đa số người"],
    ]),
    "<p>Trong một số trường hợp, bác sĩ đo thêm <b>apolipoprotein B (apoB)</b>, chỉ số phản ánh tổng số hạt gây xơ vữa. "
    "Hướng dẫn ACC/AHA 2026 xem việc đo apoB là hợp lý để theo dõi người đang dùng thuốc hạ mỡ máu.</p>",
    box("info", "Có cần nhịn đói trước khi xét nghiệm mỡ máu?",
        "<p>Với đa số người, <b>không bắt buộc nhịn đói</b>. Mẫu máu lấy lúc không đói vẫn đủ để đánh giá nguy cơ. "
        "Bác sĩ có thể hẹn lấy máu lúc đói (nhịn ăn 8–12 giờ, vẫn uống nước lọc) nếu triglycerid cao, thường trên 4,5 mmol/L (400 mg/dL).</p>"),

    h2(3, "ai-can-xet-nghiem", "Ai nên xét nghiệm và bao lâu một lần?"),
    "<p>Người trưởng thành nên được kiểm tra mỡ máu như một phần của việc đánh giá nguy cơ tim mạch. "
    "Nên kiểm tra <b>sớm hơn và thường hơn</b> nếu có một trong các yếu tố sau:</p>",
    ul([
        "Tăng huyết áp, đái tháo đường, bệnh thận mạn, béo phì hoặc vòng eo lớn.",
        "Hút thuốc lá.",
        "Cha mẹ, anh chị em ruột bị nhồi máu cơ tim, đột quỵ sớm (nam trước 55 tuổi, nữ trước 65 tuổi), hoặc có mỡ máu rất cao.",
        "Bệnh viêm mạn tính như viêm khớp dạng thấp, vảy nến, lupus; nhiễm HIV.",
        "Phụ nữ từng bị tiền sản giật, đái tháo đường thai kỳ, hoặc mãn kinh sớm.",
        "Đang dùng thuốc có thể làm tăng mỡ máu (corticoid kéo dài, một số thuốc điều trị HIV, isotretinoin…).",
    ]),
    "<p>Tần suất cụ thể do bác sĩ quyết định: thường vài năm một lần ở người nguy cơ thấp và kết quả bình thường; "
    "hằng năm hoặc thường hơn khi có yếu tố nguy cơ hay đang điều trị. <b>Lp(a)</b> chỉ cần đo một lần, trừ khi bác sĩ có lý do đo lại.</p>",

    h2(4, "nguyen-nhan", "Nguyên nhân và tăng cholesterol máu gia đình"),
    "<p>Rối loạn mỡ máu là kết quả của gen và lối sống; đôi khi do bệnh khác hoặc thuốc gây ra (rối loạn mỡ máu thứ phát). "
    "Tìm và xử lý nguyên nhân thứ phát là bước đầu tiên trước khi dùng thuốc lâu dài.</p>",
    table(["Nhóm nguyên nhân", "Ví dụ"], [
        ["<b>Lối sống</b>", "Ăn nhiều mỡ bão hòa (mỡ động vật, da, nội tạng, dầu dừa, dầu cọ), đồ chiên rán, thịt chế biến; nhiều đường; ít vận động; thừa cân; rượu bia; thuốc lá"],
        ["<b>Bệnh lý</b>", "Đái tháo đường kiểm soát kém, suy giáp, bệnh thận mạn, hội chứng thận hư, bệnh gan ứ mật"],
        ["<b>Thuốc</b>", "Corticoid, một số thuốc lợi tiểu, thuốc ức chế miễn dịch, một số thuốc điều trị HIV, isotretinoin"],
        ["<b>Di truyền</b>", "Tăng cholesterol máu gia đình; Lp(a) tăng; một số thể tăng triglycerid di truyền"],
    ]),
    box("warn", "Nghĩ tới tăng cholesterol máu gia đình khi:",
        ul([
            "LDL-C từ 4,9 mmol/L (190 mg/dL) trở lên ở người lớn.",
            "Người thân trực hệ bị nhồi máu cơ tim, đột quỵ sớm hoặc có cholesterol rất cao.",
            "Có u vàng ở gân gót, gân mu tay, hoặc vòng giác mạc màu trắng xám trước 45 tuổi.",
        ]) + "<p>Đây là bệnh di truyền trội: cha hoặc mẹ mang gen thì mỗi người con có khoảng 50% khả năng mang gen. "
        "Khi một người được chẩn đoán, <b>người thân trực hệ, kể cả trẻ em, nên được xét nghiệm</b>. "
        "Hướng dẫn NICE khuyên chuyển chuyên khoa khi cholesterol toàn phần trên 9,0 mmol/L hoặc non-HDL-C trên 7,5 mmol/L, kể cả khi gia đình không ai bị bệnh tim sớm.</p>"),

    h2(5, "danh-gia-nguy-co", "Đánh giá nguy cơ tim mạch: bước quyết định"),
    "<p>Cùng một chỉ số LDL-C, người này cần dùng thuốc nhưng người kia chỉ cần điều chỉnh lối sống. "
    "Khác biệt nằm ở <b>nguy cơ tim mạch tổng thể</b>, được bác sĩ ước tính từ tuổi, giới, huyết áp, cholesterol, hút thuốc, "
    "đái tháo đường, chức năng thận và các bệnh đã có.</p>",
    ul([
        "<b>Người đã có bệnh tim mạch do xơ vữa</b> (đã nhồi máu cơ tim, đặt stent hoặc mổ bắc cầu mạch vành, đột quỵ nhồi máu não, bệnh động mạch chi dưới…) "
        "được xếp ngay vào nhóm nguy cơ cao hoặc rất cao, không cần tính điểm.",
        "<b>Người chưa có bệnh</b>: bác sĩ dùng thang điểm ước tính nguy cơ 10 năm. Hoa Kỳ (ACC/AHA 2026) dùng thang <b>PREVENT</b> cho người 30–79 tuổi, "
        "chia thành nguy cơ thấp (dưới 3%), ranh giới (3% đến dưới 5%), trung bình (5% đến dưới 10%) và cao (từ 10%). "
        "Châu Âu dùng <b>SCORE2</b> (và SCORE2-OP cho người cao tuổi); Anh dùng <b>QRISK3</b>.",
        "<b>Yếu tố làm tăng nguy cơ</b> mà thang điểm có thể bỏ sót: Lp(a) cao, tiền sử gia đình bệnh tim sớm, bệnh viêm mạn tính, bệnh thận mạn, tiền sản giật, mãn kinh sớm.",
        "Khi còn phân vân có nên dùng thuốc hay không, bác sĩ có thể đề nghị <b>chụp CT tính điểm vôi hóa động mạch vành</b> để biết đã có mảng xơ vữa hay chưa.",
    ]),

    h2(6, "muc-tieu-ldl", "Mục tiêu LDL-C: bao nhiêu là đạt?"),
    fig("mm-muc-tieu-ldl.svg", "Mục tiêu LDL-C theo mức nguy cơ: rất cao dưới 1,4 mmol/L, cao dưới 1,8, trung bình dưới 2,6, thấp dưới 3,0",
        "Mục tiêu LDL-C theo ESC/EAS 2019, cập nhật 2025. " + GRAPHIC),
    "<p>Nguyên tắc chung của các hướng dẫn hiện nay: <b>nguy cơ càng cao, LDL-C cần càng thấp</b>, và với người nguy cơ cao "
    "thì “càng thấp càng tốt, càng sớm càng tốt”. Hạ LDL-C xuống rất thấp bằng thuốc không làm thiếu cholesterol cho cơ thể, "
    "vì tế bào tự tổng hợp được phần cần thiết.</p>",
    fig("mm-so-sanh.svg", "Bảng so sánh mục tiêu LDL-C của ESC/EAS và ACC/AHA 2026 theo từng nhóm nguy cơ",
        "So sánh mục tiêu LDL-C giữa châu Âu và Hoa Kỳ. " + GRAPHIC),
    ul([
        "<b>ESC/EAS</b>: nguy cơ rất cao dưới 1,4 mmol/L (55 mg/dL) và giảm ít nhất 50% so với ban đầu; nguy cơ cao dưới 1,8 mmol/L (70 mg/dL) và giảm ít nhất 50%; "
        "trung bình dưới 2,6 mmol/L (100 mg/dL); thấp dưới 3,0 mmol/L (116 mg/dL).",
        "<b>ACC/AHA 2026</b>: người đã có bệnh tim mạch do xơ vữa và nguy cơ rất cao: LDL-C dưới 55 mg/dL (non-HDL-C dưới 85 mg/dL); "
        "bệnh tim mạch do xơ vữa khác: dưới 70 mg/dL (non-HDL-C dưới 100 mg/dL) với statin cường độ cao; "
        "chưa có bệnh nhưng nguy cơ cao: dưới 70 mg/dL; nguy cơ ranh giới hoặc trung bình: dưới 100 mg/dL.",
        "<b>NICE (Anh)</b>: đề nghị atorvastatin 20 mg khi nguy cơ 10 năm theo QRISK3 từ 10% trở lên, nhắm giảm non-HDL-C hơn 40%; "
        "người đã có bệnh tim mạch nhắm LDL-C từ 2,0 mmol/L trở xuống hoặc non-HDL-C từ 2,6 mmol/L trở xuống.",
    ]),

    h2(7, "loi-song", "Thay đổi lối sống: nền tảng cho mọi người"),
    "<p>Lối sống là nền tảng dù có dùng thuốc hay không. Với người nguy cơ thấp, đây có thể là tất cả những gì cần làm; "
    "với người đang uống thuốc, lối sống tốt giúp đạt mục tiêu với liều thấp hơn.</p>",
    fig("mm-an-uong.svg", "Thực phẩm nên ưu tiên (cá, đậu, rau, ngũ cốc nguyên hạt, dầu thực vật, các loại hạt) và nên hạn chế (mỡ động vật, nội tạng, thịt chế biến, đồ chiên, nước ngọt, rượu bia)",
        "Ăn uống khi mỡ máu cao. " + GRAPHIC),
    h3("an-uong", "Ăn uống"),
    ul([
        "<b>Đổi loại chất béo</b>: giảm mỡ bão hòa (mỡ heo, da gà vịt, nội tạng, bơ, nước cốt dừa, dầu cọ có trong mì gói và bánh công nghiệp); "
        "thay bằng dầu thực vật không bão hòa (dầu đậu nành, ô liu, mè, hạt cải), cá, đậu, hạt.",
        "<b>Tránh chất béo chuyển hóa (trans)</b>: có trong đồ chiên ngập dầu dùng đi dùng lại, bánh quy, bánh snack, bơ thực vật dạng cứng.",
        "<b>Tăng chất xơ hòa tan</b>: yến mạch, các loại đậu, rau, trái cây; chọn gạo lứt hoặc trộn gạo lứt với gạo trắng.",
        "<b>Ăn cá</b> ít nhất 2 lần mỗi tuần, ưu tiên cá béo như cá thu, cá hồi, cá trích, cá nục.",
        "<b>Chế biến</b>: ưu tiên luộc, hấp, kho ít mỡ, nướng; hạn chế chiên rán.",
        "<b>Khi triglycerid cao</b>: giảm đường, nước ngọt, trà sữa, bánh kẹo, cơm trắng, bún, bánh mì trắng; ngưng hoặc hạn chế tối đa rượu bia. "
        "Người có triglycerid từ 11,3 mmol/L (1000 mg/dL) trở lên cần chế độ ăn rất ít mỡ dưới sự hướng dẫn của chuyên gia dinh dưỡng.",
        "<b>Trứng</b>: cholesterol trong thức ăn ảnh hưởng ít hơn mỡ bão hòa. Người khỏe có thể ăn trứng ở mức vừa phải; người LDL-C cao hoặc đái tháo đường nên hỏi bác sĩ về lượng phù hợp.",
    ]),
    h3("van-dong", "Vận động, cân nặng, thuốc lá, rượu bia"),
    ul([
        "<b>Vận động</b> 150–300 phút mỗi tuần ở mức vừa (đi bộ nhanh, đạp xe, bơi) hoặc 75–150 phút mức gắng sức; thêm 2 buổi tập sức cơ mỗi tuần. Ngồi ít lại, cứ 30–60 phút đứng dậy đi lại.",
        "<b>Giảm cân</b> 5–10% nếu thừa cân giúp giảm rõ triglycerid và cải thiện HDL-C.",
        "<b>Bỏ thuốc lá</b> hoàn toàn: hút thuốc làm tăng xơ vữa độc lập với mỡ máu. Thuốc lá điện tử không phải là lựa chọn an toàn.",
        "<b>Rượu bia</b>: không có mức uống nào “tốt cho tim”; rượu bia làm tăng triglycerid và huyết áp.",
    ]),
    "<p>Thực phẩm chức năng (dầu cá mua tự do, men gạo đỏ, tỏi, nghệ…) <b>không thay thế được thuốc</b> đã được chứng minh giảm biến cố tim mạch. "
    "Men gạo đỏ còn chứa chất giống statin với hàm lượng không kiểm soát, có thể gây tác dụng phụ như statin.</p>",

    h2(8, "thuoc", "Thuốc điều trị rối loạn mỡ máu"),
    fig("mm-bac-dieu-tri.svg", "Bốn bước điều trị hạ LDL-C: lối sống, statin, thêm ezetimibe, thêm thuốc nhóm PCSK9 hoặc acid bempedoic",
        "Các bước điều trị hạ LDL-C. " + GRAPHIC),
    h3("statin", "Statin: thuốc hàng đầu"),
    "<p>Statin giảm tổng hợp cholesterol ở gan và tăng thu dọn LDL khỏi máu. Đây là nhóm thuốc có nhiều bằng chứng nhất về giảm "
    "nhồi máu cơ tim, đột quỵ và tử vong do tim mạch. Bác sĩ chọn <b>cường độ statin</b> theo mức LDL-C cần giảm:</p>",
    table(["Cường độ", "Ví dụ liều mỗi ngày", "Mức giảm LDL-C dự kiến"], [
        ["<b>Cao</b>", "Atorvastatin 40–80 mg; rosuvastatin 20–40 mg", "Khoảng 50% trở lên"],
        ["<b>Trung bình</b>", "Atorvastatin 10–20 mg; rosuvastatin 5–10 mg; simvastatin 20–40 mg", "Khoảng 30–49%"],
    ]),
    "<p>Người đã có bệnh tim mạch do xơ vữa thường được dùng statin cường độ cao. Liều cụ thể do bác sĩ kê; không tự đổi thuốc hay đổi liều.</p>",
    h3("phoi-hop", "Khi một thuốc chưa đủ"),
    ul([
        "<b>Ezetimibe</b> (uống): giảm hấp thu cholesterol ở ruột, hạ thêm khoảng 20–25% LDL-C khi dùng cùng statin. Có thể phối hợp ngay từ đầu ở người nguy cơ rất cao cần hạ nhiều.",
        "<b>Kháng thể đơn dòng PCSK9</b> (evolocumab, alirocumab): tiêm dưới da mỗi 2–4 tuần, hạ thêm khoảng 50–60% LDL-C.",
        "<b>Inclisiran</b>: tiêm dưới da, sau 2 liều đầu chỉ cần tiêm mỗi 6 tháng.",
        "<b>Acid bempedoic</b> (uống): cho người không dung nạp statin hoặc cần hạ thêm.",
    ]),
    "<p>Theo ACC/AHA 2026, ở người có bệnh tim mạch do xơ vữa đang dùng statin liều tối đa dung nạp được mà chưa đạt mục tiêu, "
    "việc thêm ezetimibe, thuốc nhóm PCSK9 hoặc acid bempedoic là hợp lý; lựa chọn tùy mức LDL-C cần hạ thêm và mong muốn của người bệnh.</p>",
    h3("thuoc-triglycerid", "Khi triglycerid cao"),
    "<p>Trước hết cần xử lý nguyên nhân: rượu bia, đái tháo đường kiểm soát kém, suy giáp, thuốc. "
    "Ở người nguy cơ cao đang dùng statin mà triglycerid vẫn cao, bác sĩ có thể cân nhắc <b>icosapent ethyl</b> (omega-3 tinh khiết liều cao, kê đơn). "
    "<b>Fibrat</b> dùng chủ yếu khi triglycerid tăng nặng, nhằm giảm nguy cơ viêm tụy. Dầu cá mua tự do không tương đương thuốc kê đơn.</p>",

    h2(9, "tac-dung-phu", "Tác dụng phụ, tương tác thuốc và những hiểu lầm"),
    box("warn", "Những hiểu lầm thường gặp về statin",
        ul([
            "<b>“Uống statin hại gan.”</b> Tăng men gan nặng rất hiếm. Bác sĩ thường kiểm tra men gan trước khi bắt đầu; không cần kiểm tra định kỳ nếu không có triệu chứng.",
            "<b>“Statin gây đau cơ ở mọi người.”</b> Trong các thử nghiệm có đối chứng giả dược, phần lớn cảm giác đau cơ không do statin. "
            "Nếu đau cơ, báo bác sĩ để đổi liều, đổi thuốc hoặc dùng cách ngày, không tự bỏ hẳn.",
            "<b>“Statin gây đái tháo đường.”</b> Statin có thể làm tăng nhẹ đường huyết ở người vốn có nguy cơ, nhưng lợi ích giảm nhồi máu cơ tim, đột quỵ vượt trội rõ.",
            "<b>“Mỡ máu về bình thường thì ngưng thuốc.”</b> Chỉ số tốt là nhờ thuốc; ngưng thuốc thì LDL-C tăng trở lại trong vài tuần.",
            "<b>“LDL-C thấp quá thì nguy hiểm.”</b> Các nghiên cứu hạ LDL-C xuống rất thấp bằng thuốc chưa cho thấy tác hại đáng kể; bác sĩ sẽ theo dõi.",
        ])),
    ul([
        "Đi khám ngay nếu <b>đau cơ dữ dội, yếu cơ kèm nước tiểu sẫm màu</b> (rất hiếm, cần loại trừ tiêu cơ vân).",
        "Báo bác sĩ mọi thuốc đang dùng. Một số thuốc tương tác với statin: kháng sinh clarithromycin, thuốc kháng nấm nhóm azol, một số thuốc điều trị HIV, "
        "ciclosporin, một số thuốc tim mạch. Uống nhiều nước bưởi chùm (grapefruit) cũng làm tăng nồng độ một số statin.",
    ]),

    h2(10, "nhom-dac-biet", "Những trường hợp cần lưu ý"),
    ul([
        "<b>Người cao tuổi</b>: lợi ích của statin vẫn còn ở người trên 75 tuổi, nhất là người đã có bệnh tim mạch. Quyết định bắt đầu hay tiếp tục được cá thể hóa theo sức khỏe chung, thuốc đang dùng và mong muốn của người bệnh; không tự ngưng.",
        "<b>Phụ nữ mang thai hoặc dự định mang thai, đang cho con bú</b>: statin và nhiều thuốc hạ mỡ máu khác thường được ngưng. Hãy báo bác sĩ sớm.",
        f'<b>Đái tháo đường</b>: phần lớn người đái tháo đường type 2 từ 40 tuổi được khuyên dùng statin. Xem bài <a href="{URL_DTD}">Đái tháo đường type 2</a>.',
        "<b>Bệnh thận mạn</b>: nguy cơ tim mạch tăng cao; chọn thuốc và liều theo chức năng thận.",
        "<b>Trẻ em</b> trong gia đình có tăng cholesterol máu gia đình: nên được kiểm tra sớm theo hướng dẫn của bác sĩ.",
    ]),

    h2(11, "theo-doi", "Theo dõi và tái khám"),
    ul([
        "Xét nghiệm lại mỡ máu sau khoảng <b>4–12 tuần</b> khi bắt đầu hoặc đổi thuốc, để xem đã đạt mục tiêu chưa; sau đó mỗi 3–12 tháng tùy tình trạng.",
        "Kiểm tra men gan trước khi bắt đầu statin; đo men cơ (CK) khi có triệu chứng ở cơ.",
        "Kiểm soát đồng thời huyết áp, đường huyết và bỏ thuốc lá, vì nguy cơ tim mạch là tổng hợp của nhiều yếu tố. "
        f'Xem thêm bài <a href="{URL_HA}">Tăng huyết áp</a>.',
    ]),
    h3("hoi-bac-si", "Câu hỏi nên hỏi bác sĩ"),
    ul([
        "Nguy cơ tim mạch 10 năm của tôi là bao nhiêu? Tôi thuộc nhóm nguy cơ nào?",
        "Mục tiêu LDL-C (và non-HDL-C) của tôi là bao nhiêu?",
        "Tôi đã đo Lp(a) chưa? Có cần đo không?",
        "Nếu bị đau cơ hay tác dụng phụ, tôi nên làm gì?",
        "Người thân trong gia đình tôi có cần xét nghiệm không?",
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
     "Có. Mỡ máu chịu ảnh hưởng lớn của gen; người gầy vẫn có thể có LDL-C rất cao, nhất là khi mắc tăng cholesterol máu gia đình. Vì vậy người lớn nên xét nghiệm mỡ máu dù cân nặng bình thường."),
    ("Uống statin buổi sáng hay buổi tối?",
     "Atorvastatin và rosuvastatin tác dụng kéo dài, có thể uống vào một giờ cố định bất kỳ trong ngày. Một số statin tác dụng ngắn như simvastatin nên uống buổi tối. Quan trọng nhất là uống đều mỗi ngày."),
    ("Đã ăn kiêng rất kỹ mà mỡ máu vẫn cao, có cần uống thuốc không?",
     "Có thể cần. Ở nhiều người, gen quyết định phần lớn mức LDL-C. Nếu nguy cơ tim mạch cao hoặc LDL-C vẫn trên mục tiêu sau khi thay đổi lối sống, bác sĩ thường đề nghị dùng thuốc, đồng thời vẫn duy trì ăn uống lành mạnh."),
    ("Có cần đo Lp(a) không?",
     "Cả ESC/EAS và ACC/AHA 2026 đều khuyên người lớn đo Lp(a) ít nhất một lần trong đời. Lp(a) cao làm tăng nguy cơ tim mạch; khi đó bác sĩ sẽ kiểm soát LDL-C và các yếu tố nguy cơ khác tích cực hơn. Các thuốc hạ Lp(a) đặc hiệu vẫn đang được nghiên cứu tại thời điểm các hướng dẫn này công bố."),
    ("Uống statin có phải uống suốt đời không?",
     "Thường là lâu dài, vì statin giúp ngăn mảng xơ vữa tiến triển chứ không chữa khỏi rối loạn mỡ máu. Bác sĩ sẽ xem lại định kỳ để điều chỉnh liều hoặc thuốc."),
    ("Dầu cá, men gạo đỏ có thay được statin không?",
     "Không. Dầu cá mua tự do không tương đương thuốc omega-3 kê đơn, và men gạo đỏ có hàm lượng hoạt chất không kiểm soát. Hướng dẫn ACC/AHA 2026 không khuyến cáo dùng thực phẩm bổ sung để hạ LDL-C hay triglycerid."),
    ("Người trên 75 tuổi có nên tiếp tục statin?",
     "Người đã dùng statin và dung nạp tốt thường được khuyên tiếp tục, nhất là khi đã có bệnh tim mạch. Bắt đầu statin mới ở tuổi này được quyết định riêng cho từng người, dựa trên sức khỏe chung và mong muốn của người bệnh."),
]

MM_REF = [
    ref("Blumenthal RS, Morris PB, et al. 2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of Dyslipidemia. Circulation. 2026;153(17).", "10.1161/CIR.0000000000001423"),
    ref("Ahmad Z, Garg A. The return of “goals” in the 2026 ACC/AHA/Multisociety guideline on the management of dyslipidemia. J Clin Lipidol. 2026;20(9):15-19.", "10.1016/j.jacl.2026.06.006"),
    ref("Mach F, Koskinas KC, et al. 2025 Focused Update of the 2019 ESC/EAS Guidelines for the management of dyslipidaemias. Eur Heart J. 2025;46(42):4359-4378.", "10.1093/eurheartj/ehaf190"),
    ref("Mach F, Baigent C, Catapano AL, et al. 2019 ESC/EAS Guidelines for the management of dyslipidaemias. Eur Heart J. 2020;41(1):111-188.", "10.1093/eurheartj/ehz455"),
    nice("ng238", "Cardiovascular disease: risk assessment and reduction, including lipid modification"),
]

# =================================================================== 2. HEN PHẾ QUẢN NGƯỜI LỚN
HEN = "".join([
    "<p>Hen phế quản (hen suyễn) là bệnh viêm mạn tính của đường thở, gây ho, khò khè, khó thở và nặng ngực từng đợt. "
    "Bệnh chưa chữa khỏi hẳn, nhưng <b>đa số người bệnh có thể sống, làm việc và chơi thể thao bình thường</b> "
    "nếu dùng đúng thuốc, đúng kỹ thuật và có kế hoạch xử trí khi hen nặng lên.</p>",
    "<p>Bài viết dành cho người lớn và thanh thiếu niên từ 12 tuổi, dựa trên Chiến lược toàn cầu về hen (GINA) bản cập nhật 2025 "
    "và hướng dẫn chung năm 2024 của Hội Lồng ngực Anh, Viện Y tế và Chăm sóc Xuất sắc Anh và Mạng lưới Hướng dẫn liên trường Scotland "
    "(BTS/NICE/SIGN, mã NG245).</p>",
    box("info", "Điểm mới cần biết",
        ul([
            "Người lớn và thanh thiếu niên bị hen <b>không nên dùng thuốc cắt cơn salbutamol đơn độc</b> mà không có corticoid dạng hít. NICE 2024 ghi rõ: không kê salbutamol cho người hen ở mọi lứa tuổi nếu không kê kèm corticoid hít.",
            "Lựa chọn ưu tiên là một bình phối hợp <b>corticoid hít và formoterol (ICS-formoterol)</b>, dùng khi cần (AIR) hoặc vừa duy trì vừa cắt cơn (MART).",
            "Chẩn đoán phải có <b>xét nghiệm khách quan</b>, không chỉ dựa vào triệu chứng. NICE 2024 đưa FeNO và bạch cầu ái toan vào bước đầu ở người lớn; GINA 2025 ưu tiên đo chức năng hô hấp.",
            "GINA 2025 khuyên hạn chế dùng corticoid hít liều cao kéo dài; nếu cần, thường chỉ trong 3–6 tháng rồi đánh giá lại.",
            "Montelukast cần được theo dõi tác dụng phụ về tâm thần kinh (theo cảnh báo của cơ quan quản lý dược Anh, được NICE nhắc lại năm 2025).",
        ])),

    h2(1, "hen-la-gi", "Hen phế quản là gì?"),
    "<p>Ở người bị hen, niêm mạc đường thở bị viêm kéo dài nên trở nên rất nhạy cảm. Khi gặp yếu tố kích thích, ba hiện tượng xảy ra cùng lúc: "
    "<b>cơ trơn quanh phế quản co thắt</b>, <b>niêm mạc phù nề</b> và <b>tiết nhiều đờm</b>. Lòng phế quản hẹp lại, không khí khó đi ra, gây khò khè và khó thở.</p>",
    "<p>Điểm đặc trưng của hen là triệu chứng và mức hẹp đường thở <b>thay đổi theo thời gian</b>: có lúc gần như bình thường, có lúc nặng lên thành cơn. "
    "Vì gốc rễ là viêm, điều trị hiện đại tập trung vào <b>thuốc chống viêm dạng hít</b>, chứ không chỉ cắt cơn bằng thuốc giãn phế quản.</p>",

    h2(2, "trieu-chung", "Dấu hiệu nhận biết"),
    ul([
        "Khò khè (tiếng rít khi thở ra), khó thở, nặng hoặc tức ngực, ho.",
        "Triệu chứng <b>lúc có lúc không</b>, thường nặng hơn về đêm hoặc sáng sớm.",
        "Xuất hiện hoặc nặng lên khi cảm cúm, gắng sức, cười to, gặp khói thuốc, bụi, phấn hoa, lông thú, nấm mốc, không khí lạnh, mùi mạnh.",
        "Thường có tiền sử viêm mũi dị ứng, chàm, hoặc người thân bị hen, dị ứng.",
    ]),
    "<p>Nhiều bệnh khác cũng gây ho, khó thở nên cần bác sĩ thăm khám. Bảng dưới đây giúp phân biệt hen với bệnh phổi tắc nghẽn mạn tính (COPD), bệnh hay bị nhầm nhất ở người lớn:</p>",
    table(["Đặc điểm", "Hen phế quản", "COPD"], [
        ["Tuổi khởi phát", "Thường từ nhỏ hoặc người trẻ, nhưng có thể khởi phát ở mọi tuổi", "Thường sau 40 tuổi"],
        ["Liên quan thuốc lá, khói bụi", "Có thể có hoặc không", "Hầu hết hút thuốc lâu năm hoặc tiếp xúc khói, bụi nghề nghiệp"],
        ["Diễn biến", "Thay đổi từng lúc, có giai đoạn gần như bình thường", "Khó thở tăng dần theo năm tháng"],
        ["Đo chức năng hô hấp", "Tắc nghẽn hồi phục rõ sau thuốc giãn phế quản", "Tắc nghẽn không hồi phục hoàn toàn"],
    ]),
    "<p>Các nguyên nhân khác cần loại trừ: suy tim, trào ngược dạ dày thực quản, rối loạn dây thanh, ho do thuốc huyết áp nhóm ức chế men chuyển, "
    "viêm mũi xoang với dịch chảy xuống họng. Một số người có cả hen và COPD.</p>",

    h2(3, "chan-doan", "Chẩn đoán hen như thế nào?"),
    "<p>Các hướng dẫn mới nhấn mạnh: <b>không chẩn đoán hen chỉ dựa vào triệu chứng</b>, mà cần ít nhất một xét nghiệm khách quan ủng hộ. "
    "Nên làm xét nghiệm <b>trước khi bắt đầu corticoid hít</b> nếu có thể, vì thuốc có thể làm kết quả trở về bình thường. "
    "Người đang có cơn nặng thì được điều trị ngay, xét nghiệm sau.</p>",
    table(["Xét nghiệm (người lớn)", "Ủng hộ chẩn đoán hen khi (theo NICE 2024)"], [
        ["<b>Bạch cầu ái toan trong máu</b> hoặc <b>FeNO</b> (khí NO trong hơi thở ra)", "Bạch cầu ái toan cao hơn giới hạn của phòng xét nghiệm, hoặc FeNO từ 50 ppb trở lên"],
        ["<b>Hô hấp ký có test giãn phế quản</b>", "FEV1 tăng từ 12% và từ 200 mL trở lên sau khi hít thuốc giãn phế quản"],
        ["<b>Lưu lượng đỉnh (PEF)</b> đo 2 lần mỗi ngày trong 2 tuần", "Dao động từ 20% trở lên"],
        ["<b>Test kích thích phế quản</b> (tại cơ sở chuyên khoa)", "Có tăng phản ứng phế quản"],
    ]),
    "<p>GINA 2025 coi đo chức năng hô hấp là lựa chọn đầu tiên để xác nhận chẩn đoán; FeNO và bạch cầu ái toan có vai trò hỗ trợ. "
    "Trên thực tế, đo hô hấp ký là xét nghiệm phổ biến nhất ở Việt Nam. Bác sĩ có thể chụp X-quang ngực để loại trừ bệnh khác, "
    "và hỏi về công việc nếu nghi hen nghề nghiệp (triệu chứng đỡ vào ngày nghỉ, kỳ nghỉ).</p>",

    h2(4, "thuoc", "Hai nhóm thuốc: cắt cơn và dự phòng"),
    fig("hen-thuoc.svg", "So sánh thuốc dự phòng (corticoid hít) và thuốc cắt cơn (ICS-formoterol hoặc salbutamol)",
        "Thuốc cắt cơn và thuốc dự phòng hen. " + GRAPHIC),
    ul([
        "<b>Thuốc dự phòng (kiểm soát)</b>: chủ yếu là corticoid dạng hít (ICS), đơn độc hoặc phối hợp thuốc giãn phế quản kéo dài. Thuốc giảm viêm, giảm số cơn nặng.",
        "<b>Thuốc cắt cơn (giảm triệu chứng)</b>: giãn phế quản nhanh. Hiện nay ưu tiên <b>ICS-formoterol</b> (ví dụ budesonid-formoterol) vì vừa cắt cơn vừa có thuốc chống viêm.",
    ]),
    "<p>Vì sao không nên chỉ dùng salbutamol? Salbutamol giúp đỡ khó thở trong vài giờ nhưng không chữa viêm. "
    "Người chỉ dùng salbutamol, nhất là khi dùng nhiều, có nguy cơ cơn hen nặng và tử vong cao hơn. "
    "Mỗi lần cắt cơn bằng ICS-formoterol, người bệnh nhận luôn một liều thuốc chống viêm đúng lúc đường thở đang viêm nặng lên.</p>",

    h2(5, "cac-buoc-dieu-tri", "Các bước điều trị hiện nay"),
    fig("hen-bac-dieu-tri.svg", "Năm bước điều trị hen từ 12 tuổi theo BTS/NICE/SIGN 2024: AIR, MART liều thấp, MART liều trung bình, đo FeNO và bạch cầu ái toan, chuyên khoa hen nặng",
        "Các bước điều trị hen từ 12 tuổi. " + GRAPHIC),
    ul([
        "<b>Bước 1, AIR</b> (liệu pháp giảm triệu chứng có chống viêm): người mới chẩn đoán dùng một bình ICS-formoterol liều thấp, <b>chỉ hít khi có triệu chứng</b>.",
        "<b>Bước 2, MART liều thấp</b> (duy trì và cắt cơn bằng cùng một bình): hít đều mỗi ngày, và hít thêm chính bình đó khi có triệu chứng. "
        "Người đến khám khi triệu chứng đã nhiều (ví dụ thường xuyên thức giấc ban đêm) có thể bắt đầu ngay từ bước này.",
        "<b>Bước 3, MART liều trung bình</b> khi vẫn chưa kiểm soát.",
        "<b>Bước 4</b>: đo FeNO và bạch cầu ái toan. Nếu tăng, chuyển chuyên khoa hen. Nếu không tăng, thử thêm thuốc kháng leukotrien (LTRA, ví dụ montelukast) "
        "hoặc thuốc kháng cholinergic tác dụng kéo dài (LAMA, ví dụ tiotropium) trong 8–12 tuần.",
        "<b>Bước 5</b>: chuyển chuyên khoa hen nặng.",
    ]),
    "<p>Với loại budesonid-formoterol 200/6 microgam (một số nơi ghi 160/4,5), GINA khuyên tổng số nhát trong một ngày, kể cả nhát duy trì, "
    "thường <b>không quá 12 nhát</b>. Bác sĩ sẽ ghi số nhát cụ thể trong kế hoạch hành động. Nếu phải dùng nhiều nhát hơn thường lệ, hãy liên hệ bác sĩ.</p>",
    "<p>Ở nơi không có sẵn ICS-formoterol, bác sĩ có thể kê corticoid hít (hoặc ICS kết hợp thuốc giãn phế quản kéo dài khác) dùng đều mỗi ngày, "
    "kèm salbutamol khi cần (GINA gọi là “Lộ trình 2”). Điều quan trọng là <b>luôn có thuốc chống viêm</b> trong phác đồ.</p>",
    "<p>Sau mỗi lần bắt đầu hoặc thay đổi thuốc, bác sĩ đánh giá lại sau <b>8–12 tuần</b>. Khi hen đã ổn định lâu (thường từ 3 tháng trở lên), "
    "bác sĩ có thể cân nhắc <b>giảm bậc</b> từ từ, mỗi lần cách nhau ít nhất 8–12 tuần. Không tự ngưng corticoid hít.</p>",
    h3("hen-nang", "Hen nặng và thuốc sinh học"),
    "<p>Một số ít người bệnh vẫn có triệu chứng hoặc cơn nặng dù đã dùng liều cao. Trước khi gọi là hen nặng, bác sĩ kiểm tra lại: "
    "kỹ thuật hít, việc dùng thuốc đều, hút thuốc (kể cả thuốc lá điện tử), tiếp xúc nghề nghiệp, các bệnh kèm như viêm mũi xoang, trào ngược, béo phì, "
    "ngưng thở khi ngủ, lo âu, trầm cảm. Người hen nặng thực sự được chuyên khoa đánh giá kiểu viêm và cân nhắc <b>thuốc sinh học</b> tiêm định kỳ "
    "(nhắm vào IgE, IL-5 hoặc thụ thể của IL-5, thụ thể IL-4, hoặc TSLP), giúp giảm cơn nặng và giảm phải dùng corticoid uống.</p>",

    h2(6, "ky-thuat-hit", "Dùng bình hít đúng kỹ thuật"),
    "<p>Sai kỹ thuật hít là một trong những lý do hay gặp nhất khiến hen không kiểm soát. NICE khuyên nhân viên y tế <b>xem người bệnh hít thử ở mỗi lần khám</b>, "
    "khi hen nặng lên hoặc khi đổi loại bình. Mang theo bình khi đi khám.</p>",
    fig("hen-binh-xit.svg", "Sáu bước dùng bình xịt định liều với buồng đệm",
        "Cách dùng bình xịt định liều với buồng đệm. " + GRAPHIC),
    h3("binh-bot-kho", "Với bình hít bột khô"),
    ul([
        "Không lắc bình (trừ khi hướng dẫn của bình yêu cầu); nạp liều theo đúng cách của từng loại (xoay, bấm, mở nắp).",
        "Thở ra hết, nhưng <b>không thở vào bình</b> vì hơi ẩm làm bột vón cục.",
        "Ngậm kín đầu bình, <b>hít nhanh, mạnh và sâu</b> ngay từ đầu (khác với bình xịt định liều cần hít chậm).",
        "Nín thở khoảng 10 giây rồi thở ra từ từ; súc miệng sau khi dùng thuốc có corticoid.",
        "Theo dõi ô đếm liều để thay bình kịp thời.",
    ]),
    "<p>Lỗi thường gặp: không thở ra hết trước khi hít, hít quá chậm với bình bột khô, xịt rồi mới hít (không đồng bộ) với bình xịt định liều, "
    "không nín thở, dùng bình đã hết thuốc. Nếu khó phối hợp tay và hơi thở, bác sĩ có thể kê <b>buồng đệm</b> hoặc đổi loại bình.</p>",

    h2(7, "kiem-soat", "Thế nào là hen được kiểm soát tốt?"),
    "<p>GINA dùng 4 câu hỏi về <b>4 tuần gần nhất</b>. Hen được kiểm soát tốt khi trả lời “không” với cả 4 câu:</p>",
    ul([
        "Có triệu chứng ban ngày hơn 2 lần mỗi tuần?",
        "Có thức giấc ban đêm vì hen?",
        "Phải dùng thuốc cắt cơn hơn 2 lần mỗi tuần? (không tính liều dùng trước khi vận động; người dùng ICS-formoterol làm thuốc cắt cơn sẽ được bác sĩ hướng dẫn cách tính riêng)",
        "Có bị giới hạn hoạt động vì hen?",
    ]),
    "<p>Bác sĩ có thể dùng thêm bảng câu hỏi như <b>Asthma Control Test (ACT)</b>: tổng điểm từ 20 trở lên thường là kiểm soát tốt. "
    "Mỗi lần tái khám, bác sĩ cũng hỏi về số ngày nghỉ học, nghỉ làm, số bình thuốc cắt cơn đã dùng, số đợt phải uống corticoid và số lần đi cấp cứu.</p>",
    "<p>Ngoài triệu chứng, cần đánh giá <b>nguy cơ cơn nặng</b>: từng có cơn phải cấp cứu hay nằm viện, dùng nhiều thuốc cắt cơn, chức năng phổi thấp, "
    "hút thuốc, không dùng corticoid hít, sai kỹ thuật hít, bạch cầu ái toan hoặc FeNO cao.</p>",

    h2(8, "ke-hoach-hanh-dong", "Kế hoạch hành động bằng văn bản"),
    fig("hen-ke-hoach.svg", "Kế hoạch hành động hen ba vùng: xanh kiểm soát tốt, vàng đang nặng lên, đỏ cơn nặng cần gọi 115",
        "Kế hoạch hành động hen. " + GRAPHIC),
    "<p>Mỗi người bị hen nên có một <b>kế hoạch hành động bằng văn bản</b>, do bác sĩ ghi tên thuốc, liều, khi nào tăng thuốc, "
    "khi nào cần uống corticoid và khi nào phải đi cấp cứu. Các hướng dẫn đều khuyến cáo kế hoạch này vì giúp giảm cơn nặng phải nhập viện. "
    "Nên xem lại kế hoạch sau mỗi lần nhập viện, đi cấp cứu và ở mỗi lần khám định kỳ.</p>",
    ul([
        "Người dùng <b>AIR hoặc MART</b>: khi triệu chứng tăng, dùng thêm nhát ICS-formoterol theo kế hoạch, không vượt số nhát tối đa bác sĩ đã ghi.",
        "Người dùng <b>corticoid hít đơn độc</b>: NICE cho phép bác sĩ hướng dẫn tạm tăng liều corticoid hít (có thể gấp 4 lần) trong 7 ngày khi hen nặng lên, "
        "không vượt liều tối đa cho phép. Chỉ làm khi đã được ghi rõ trong kế hoạch.",
        "Kế hoạch có thể dựa vào triệu chứng, vào lưu lượng đỉnh, hoặc cả hai.",
    ]),

    h2(9, "song-khoe", "Sống khỏe với hen"),
    ul([
        "<b>Không hút thuốc</b> và tránh khói thuốc thụ động. Thuốc lá điện tử cũng là nguyên nhân làm hen khó kiểm soát.",
        "<b>Không khí</b>: hạn chế khói bếp than, nhang khói trong phòng kín; xử lý nấm mốc trong nhà; theo dõi chỉ số ô nhiễm, giảm thời gian ở ngoài trời và đeo khẩu trang khi ô nhiễm cao.",
        "<b>Dị nguyên</b>: giặt chăn ga bằng nước nóng mỗi tuần; hạn chế thảm, thú nhồi bông trong phòng ngủ nếu dị ứng mạt bụi.",
        "<b>Vắc xin</b>: tiêm vắc xin cúm mỗi năm; hỏi bác sĩ về vắc xin COVID-19, phế cầu và RSV theo tuổi và bệnh nền. "
        f'Xem thêm bài <a href="{URL_CUM}">Cúm mùa</a>.',
        "<b>Vận động</b> đều đặn có lợi. Nếu khó thở khi gắng sức, đó thường là dấu hiệu hen chưa kiểm soát tốt; hãy báo bác sĩ.",
        "<b>Cân nặng</b>: giảm cân ở người béo phì giúp cải thiện kiểm soát hen.",
        "<b>Thuốc cần thận trọng</b>: aspirin và thuốc giảm đau kháng viêm (nếu từng bị hen nặng lên sau khi dùng); thuốc chẹn beta, kể cả thuốc nhỏ mắt điều trị glôcôm.",
        "<b>Bệnh kèm</b>: điều trị viêm mũi dị ứng, viêm xoang, trào ngược dạ dày thực quản, lo âu, trầm cảm.",
    ]),
    box("info", "Hen khi mang thai",
        "<p>Không tự ngưng thuốc hen khi có thai. Hen không kiểm soát gây hại cho mẹ và thai nhiều hơn thuốc hít. "
        "Khoảng một phần ba người bệnh có hen nặng lên khi mang thai, nên cần được theo dõi sát hơn.</p>"),

    h2(10, "con-hen-nang", "Nhận biết và xử trí cơn hen nặng"),
    box("danger", "Gọi 115 hoặc đến cấp cứu ngay nếu:",
        ul([
            "Khó thở nhiều, chỉ nói được từng từ, phải ngồi cúi người ra trước để thở, kích động.",
            "Thở rất nhanh (người lớn trên 30 lần mỗi phút), co kéo cơ cổ, lõm hõm ức và khe sườn; mạch nhanh trên 120 lần mỗi phút.",
            "Môi hoặc đầu ngón tay tím tái; SpO₂ dưới 90% nếu có máy đo; lơ mơ, lú lẫn, kiệt sức.",
            "Lưu lượng đỉnh từ 50% mức tốt nhất của bản thân trở xuống.",
            "Thuốc cắt cơn không đỡ, hoặc đỡ rất ngắn rồi khó thở lại.",
            "Tiếng khò khè giảm hoặc mất đi trong khi vẫn rất khó thở (“lồng ngực im lặng”): dấu hiệu rất nặng, không phải đã đỡ.",
        ]) + "<p>Trong lúc chờ: ngồi thẳng, nới lỏng quần áo, bình tĩnh, dùng thuốc cắt cơn theo kế hoạch hành động bác sĩ đã ghi.</p>" + DANGER),
    "<p>Sau mỗi cơn hen phải đi cấp cứu hoặc phải uống corticoid, cần tái khám sớm, thường trong vòng một tuần, để tìm nguyên nhân, "
    "kiểm tra kỹ thuật hít và tăng thuốc dự phòng nếu cần. Một cơn hen nặng là dấu hiệu nguy cơ cơn nặng tiếp theo cao hơn.</p>",
    h3("hoi-bac-si-hen", "Câu hỏi nên hỏi bác sĩ"),
    ul([
        "Chẩn đoán hen của tôi đã được xác nhận bằng xét nghiệm nào?",
        "Tôi đang ở bước điều trị nào? Bình hít của tôi là loại dùng khi cần hay dùng đều mỗi ngày?",
        "Mỗi ngày tôi được dùng tối đa bao nhiêu nhát?",
        "Bác sĩ có thể xem tôi hít thử và kiểm tra kỹ thuật không?",
        "Tôi có kế hoạch hành động bằng văn bản chưa?",
    ]),
])

HEN_FAQ = [
    ("Hen phế quản có chữa khỏi được không?",
     "Hiện chưa chữa khỏi hẳn, nhưng đa số người bệnh kiểm soát tốt, gần như không có triệu chứng và hiếm khi có cơn nặng nếu dùng thuốc chống viêm đúng cách. Khi ổn định lâu, bác sĩ có thể giảm bậc thuốc."),
    ("Dùng corticoid dạng hít lâu dài có hại không?",
     "Corticoid hít liều thấp đến trung bình đi thẳng vào phổi, lượng vào máu rất ít nên an toàn hơn nhiều so với corticoid uống. Tác dụng phụ hay gặp là khàn tiếng, nấm miệng; có thể giảm bằng buồng đệm và súc miệng sau khi hít. Liều cao kéo dài mới cần theo dõi kỹ hơn."),
    ("Tôi chỉ dùng salbutamol khi khó thở, có được không?",
     "Theo GINA và NICE/BTS/SIGN 2024, người lớn và thanh thiếu niên bị hen không nên dùng salbutamol đơn độc mà không có corticoid hít, vì thuốc không điều trị viêm và làm tăng nguy cơ cơn nặng. Hãy gặp bác sĩ để chuyển sang phác đồ có thuốc chống viêm, ví dụ ICS-formoterol dùng khi cần."),
    ("ICS-formoterol dùng khi cần có an toàn bằng dùng đều mỗi ngày không?",
     "Với hen nhẹ, các nghiên cứu cho thấy dùng ICS-formoterol khi cần giảm cơn nặng tốt hơn so với chỉ dùng salbutamol, và tương đương dùng corticoid hít đều mỗi ngày, với tổng lượng corticoid ít hơn. Bác sĩ sẽ chọn cách phù hợp với mức độ hen của bạn."),
    ("Người bị hen có chơi thể thao được không?",
     "Được, và nên vận động đều. Nếu khó thở khi gắng sức, thường là dấu hiệu hen chưa kiểm soát tốt. Bác sĩ có thể điều chỉnh thuốc dự phòng và hướng dẫn dùng thuốc trước khi tập; khởi động kỹ trước khi vận động mạnh."),
    ("Hen và COPD khác nhau thế nào?",
     "Hen thường khởi phát từ nhỏ hoặc người trẻ, triệu chứng thay đổi từng lúc, tắc nghẽn hồi phục rõ với thuốc. COPD thường gặp ở người trên 40 tuổi hút thuốc lâu năm, khó thở tăng dần, tắc nghẽn không hồi phục hoàn toàn. Một số người có cả hai; đo chức năng hô hấp giúp phân biệt."),
    ("Uống montelukast có cần lưu ý gì?",
     "Montelukast có thể gây tác dụng phụ về tâm thần kinh như rối loạn giấc ngủ, ác mộng, kích động, trầm cảm, hiếm khi có ý nghĩ tự hại. Nếu thấy thay đổi tâm trạng hay hành vi, hãy ngưng thuốc và báo bác sĩ ngay."),
]

HEN_REF = [
    nice("ng245", "Asthma: diagnosis, monitoring and chronic asthma management (BTS, NICE, SIGN), 2024"),
    ref("Global Initiative for Asthma (GINA). Global Strategy for Asthma Management and Prevention, 2025 update.", url="https://ginasthma.org/"),
    ref("Reddel HK, Bacharier LB, Bateman ED, et al. Global Initiative for Asthma Strategy 2021: executive summary and rationale for key changes. Eur Respir J. 2022;59(1):2102730.", "10.1183/13993003.02730-2021"),
    ref("Simpson AJ, et al. Global Initiative for Asthma Updates for Diagnosing Asthma in Adults. JAMA Netw Open. 2026;9(5):e2611907.", "10.1001/jamanetworkopen.2026.11907"),
]

# =================================================================== 3. ĐỘT QUỴ
DQ = "".join([
    "<p>Đột quỵ (tai biến mạch máu não) xảy ra khi một vùng não đột ngột bị thiếu máu nuôi hoặc bị chảy máu. "
    "Tế bào thần kinh rất nhạy với thiếu oxy: mỗi phút trôi qua, hàng triệu tế bào não chết đi. Vì vậy trong đột quỵ, "
    "<b>thời gian là não</b>. Được nhận biết sớm và đưa tới đúng nơi, nhiều người bệnh hồi phục tốt.</p>",
    "<p>Bài viết giúp bạn nhận biết đột quỵ, biết làm gì trong lúc chờ xe cấp cứu, hiểu các phương pháp điều trị và cách phòng tái phát, "
    "dựa trên hướng dẫn xử trí sớm đột quỵ nhồi máu não năm 2026 của Hội Tim mạch Hoa Kỳ và Hội Đột quỵ Hoa Kỳ (AHA/ASA) và hướng dẫn NICE.</p>",
    box("info", "Điểm mới trong điều trị đột quỵ (2024–2026)",
        ul([
            "<b>Tenecteplase</b> (tiêm tĩnh mạch một lần, liều 0,25 mg/kg) nay là lựa chọn thay thế alteplase trong 4,5 giờ đầu, theo AHA/ASA 2026; NICE đã khuyến cáo tenecteplase từ năm 2024.",
            "Một số người <b>đến muộn hơn 4,5 giờ</b>, không phù hợp lấy huyết khối, vẫn có thể được dùng thuốc tiêu sợi huyết nếu chẩn đoán hình ảnh cho thấy còn vùng não cứu được.",
            "Đối tượng <b>lấy huyết khối</b> được mở rộng hơn, gồm một số người có vùng nhồi máu lớn và người tắc động mạch thân nền trong 24 giờ.",
            "Với đột quỵ nhẹ, không gây tàn phế: thường dùng <b>phối hợp 2 thuốc chống kết tập tiểu cầu</b> trong thời gian ngắn thay vì thuốc tiêu sợi huyết.",
            "Phải <b>sàng lọc khả năng nuốt</b> trước khi cho người bệnh ăn, uống hoặc uống thuốc bằng đường miệng.",
        ])),

    h2(1, "phan-loai", "Có mấy loại đột quỵ?"),
    table(["Loại", "Cơ chế", "Tỷ lệ ước tính"], [
        ["<b>Nhồi máu não</b> (đột quỵ thiếu máu)", "Cục máu đông hoặc mảng xơ vữa làm tắc mạch máu não; cục máu đông có thể từ tim (rung nhĩ) bắn lên", "Khoảng 80–85%"],
        ["<b>Xuất huyết não</b>", "Mạch máu trong não vỡ, thường do tăng huyết áp lâu năm, bệnh mạch máu nhỏ, dị dạng mạch, thuốc chống đông", "Khoảng 10–15%"],
        ["<b>Xuất huyết dưới nhện</b>", "Thường do vỡ túi phình mạch não; đau đầu dữ dội đột ngột “chưa từng có”", "Ít gặp hơn"],
    ]),
    "<p><b>Cơn thiếu máu não thoáng qua</b> (TIA, “đột quỵ nhỏ”) có triệu chứng giống đột quỵ nhưng tự hết, thường trong vài phút đến vài giờ. "
    "Đây là <b>lời cảnh báo</b>: nguy cơ đột quỵ thật sự trong những ngày sau đó rất cao. Người bị TIA cần được khám chuyên khoa ngay, không chờ đợi.</p>",

    h2(2, "nhan-biet", "Nhận biết đột quỵ: BE-FAST"),
    fig("dq-be-fast.svg", "Các dấu hiệu đột quỵ BE-FAST: thăng bằng, mắt, mặt, tay, lời nói, thời gian gọi 115",
        "Nhận biết đột quỵ theo BE-FAST. " + GRAPHIC),
    "<p>BE-FAST là cách nhớ nhanh 6 chữ cái: <b>B</b>alance (thăng bằng), <b>E</b>yes (mắt), <b>F</b>ace (mặt), <b>A</b>rm (tay), "
    "<b>S</b>peech (lời nói), <b>T</b>ime (thời gian). Thêm “B” và “E” vào quy tắc FAST cũ giúp phát hiện được nhiều ca đột quỵ ở vùng tiểu não, thân não hơn.</p>",
    "<p>Đột quỵ còn có thể biểu hiện bằng <b>đau đầu dữ dội đột ngột</b> (nhất là kèm nôn, cổ cứng), lú lẫn, co giật hoặc hôn mê. "
    "Điểm chung là triệu chứng <b>xuất hiện đột ngột</b>. Một số tình trạng có thể giống đột quỵ như <b>hạ đường huyết</b>, co giật, đau nửa đầu; "
    "nhân viên y tế sẽ đo đường huyết ngay để phân biệt, nhưng người nhà không nên tự chờ hay tự xử lý.</p>",
    box("danger", "Chỉ cần MỘT dấu hiệu đột ngột: gọi 115 ngay",
        "<p>Không chờ xem có tự hết không. Kể cả khi triệu chứng đã đỡ hoặc hết sau vài phút, vẫn cần đi cấp cứu ngay.</p>"
        "<p>Ghi lại <b>thời điểm người bệnh còn bình thường lần cuối</b>. Nếu phát hiện khi vừa ngủ dậy, mốc là lúc đi ngủ. "
        "Đây là thông tin quyết định người bệnh có được dùng thuốc tiêu sợi huyết hay can thiệp lấy huyết khối hay không.</p>" + DANGER),

    h2(3, "trong-luc-cho", "Làm gì trong lúc chờ cấp cứu?"),
    fig("dq-trong-luc-cho.svg", "Những việc nên và không nên làm khi chờ xe cấp cứu đột quỵ",
        "Việc nên và không nên khi nghi đột quỵ. " + GRAPHIC),
    ul([
        "<b>Không cho ăn uống</b>, kể cả nước và thuốc: đột quỵ thường làm rối loạn nuốt, dễ sặc vào phổi gây viêm phổi. Cả AHA/ASA và NICE đều yêu cầu sàng lọc nuốt trước khi cho ăn uống bằng miệng.",
        "<b>Không tự cho uống aspirin</b> hay thuốc hạ huyết áp: khi chưa chụp CT hoặc MRI, không ai biết đó là nhồi máu hay xuất huyết não. "
        "Với người bị TIA, aspirin được bác sĩ cho dùng ngay sau khi đánh giá.",
        "<b>Không cạo gió, chích máu đầu ngón tay</b>: không có tác dụng và làm mất thời gian quý giá.",
        "<b>Chuẩn bị</b>: danh sách thuốc đang dùng (nhất là thuốc chống đông, chống kết tập tiểu cầu, insulin), giấy tờ khám bệnh cũ, số điện thoại người thân.",
    ]),
    "<p>Nên đến bệnh viện có khả năng điều trị đột quỵ (có chụp CT hoặc MRI, có đơn vị đột quỵ, lý tưởng là có can thiệp mạch). "
    "Nhân viên cấp cứu 115 thường biết nên chuyển đến đâu; tự chở bằng xe máy dễ bị ngã và có thể đến nhầm nơi.</p>",

    h2(4, "tai-benh-vien", "Tại bệnh viện: những việc diễn ra trong giờ đầu"),
    ul([
        "<b>Đánh giá nhanh</b>: đo huyết áp, đường huyết, đánh giá mức độ đột quỵ bằng thang điểm NIHSS.",
        "<b>Chụp CT hoặc MRI não</b> ngay để phân biệt nhồi máu hay xuất huyết. Nếu có thể cần lấy huyết khối, chụp thêm mạch máu (CTA) và có khi chụp tưới máu (CT perfusion) để xem vùng não còn cứu được.",
        "<b>Xét nghiệm máu, điện tâm đồ</b>. Bác sĩ hỏi kỹ thời điểm khởi phát và thuốc đang dùng.",
        "Các trung tâm đột quỵ đặt mục tiêu dùng thuốc tiêu sợi huyết <b>trong vòng 60 phút</b> sau khi người bệnh đến, càng sớm càng tốt.",
    ]),

    h2(5, "dieu-tri-nhoi-mau", "Điều trị nhồi máu não"),
    fig("dq-gio-vang.svg", "Mốc thời gian điều trị đột quỵ nhồi máu não: tiêu sợi huyết trong 4,5 giờ, lấy huyết khối tới 24 giờ",
        "“Giờ vàng” trong đột quỵ nhồi máu não. " + GRAPHIC),
    h3("tieu-soi-huyet", "Thuốc tiêu sợi huyết"),
    "<p>Thuốc tiêu sợi huyết đường tĩnh mạch làm tan cục máu đông, giúp máu lưu thông trở lại. Có hai thuốc: <b>alteplase</b> (tiêm và truyền trong 1 giờ) "
    "và <b>tenecteplase</b> (tiêm một lần), dùng cho người đủ điều kiện, thường <b>trong vòng 4,5 giờ</b> từ khi còn bình thường lần cuối. "
    "Một số người đến muộn hơn hoặc đột quỵ lúc ngủ vẫn có thể được dùng nếu hình ảnh MRI hoặc CT tưới máu cho thấy còn vùng não cứu được.</p>",
    "<p>Thuốc có nguy cơ chảy máu, kể cả chảy máu não, nên bác sĩ sẽ kiểm tra kỹ chống chỉ định (ví dụ đang dùng thuốc chống đông, mới phẫu thuật, "
    "xuất huyết gần đây) và giải thích lợi ích, nguy cơ với gia đình. Huyết áp cần được đưa về <b>từ 185/110 mmHg trở xuống</b> trước khi dùng thuốc. "
    "Với đột quỵ nhẹ, không gây tàn phế, hướng dẫn mới không khuyên dùng thuốc tiêu sợi huyết mà ưu tiên thuốc chống kết tập tiểu cầu.</p>",
    h3("lay-huyet-khoi", "Lấy huyết khối bằng dụng cụ"),
    "<p>Khi tắc một mạch máu lớn trong não, bác sĩ luồn ống thông từ động mạch ở bẹn hoặc cổ tay lên não để kéo hoặc hút cục máu đông ra. "
    "Theo NICE, can thiệp được thực hiện càng sớm càng tốt trong 6 giờ đầu (kèm thuốc tiêu sợi huyết nếu phù hợp), và trong 6–24 giờ "
    "ở người còn vùng não cứu được trên phim. Tắc động mạch thân nền cũng có thể được can thiệp trong 24 giờ. "
    "Hướng dẫn AHA/ASA 2026 mở rộng thêm cho một số người có vùng nhồi máu lớn. "
    "Quyết định dựa trên mức độ đột quỵ, tình trạng sinh hoạt trước đó và kết quả chụp.</p>",
    h3("cham-soc-chung", "Chăm sóc tại đơn vị đột quỵ"),
    ul([
        "Theo dõi tại <b>đơn vị đột quỵ</b> giúp giảm tử vong và tàn tật.",
        "Kiểm soát huyết áp, nhiệt độ và đường huyết (NICE khuyên giữ đường huyết trong khoảng 4–11 mmol/L).",
        "Sàng lọc nuốt trước khi ăn uống; nếu có rối loạn nuốt, chuyên gia đánh giá trong vòng 24 giờ và có thể cho ăn qua ống thông mũi dạ dày.",
        "Phòng viêm phổi hít, huyết khối tĩnh mạch chân, loét tì đè, nhiễm trùng tiết niệu; tập vận động sớm khi tình trạng cho phép.",
        "Bắt đầu <b>aspirin</b> sau khi đã loại trừ xuất huyết não bằng chụp não (thường sau 24 giờ nếu đã dùng thuốc tiêu sợi huyết).",
    ]),

    h2(6, "xuat-huyet-nao", "Điều trị xuất huyết não"),
    ul([
        "<b>Hạ huyết áp</b> có kiểm soát: NICE khuyên ở người đến trong 6 giờ có huyết áp tâm thu 150–220 mmHg, hạ về khoảng 140 mmHg trở xuống, nhưng không hạ quá nhanh.",
        "<b>Đảo ngược tác dụng thuốc chống đông</b> nếu người bệnh đang dùng.",
        "Theo dõi tại đơn vị đột quỵ hoặc hồi sức; phẫu thuật lấy máu tụ, dẫn lưu não thất trong một số trường hợp.",
        "Xuất huyết dưới nhện do vỡ túi phình cần được can thiệp hoặc phẫu thuật bịt túi phình sớm.",
    ]),

    h2(7, "phong-tai-phat", "Phòng đột quỵ tái phát"),
    fig("dq-phong-tai-phat.svg", "Mục tiêu phòng đột quỵ tái phát: huyết áp dưới 130/80, LDL-C dưới 1,8 mmol/L, thuốc chống huyết khối, kiểm soát đường huyết, lối sống",
        "Các mục tiêu phòng đột quỵ tái phát. " + GRAPHIC),
    "<p>Nguy cơ tái phát cao nhất trong những tuần đầu. Bác sĩ sẽ tìm nguyên nhân (siêu âm hoặc chụp mạch cảnh, siêu âm tim, "
    "theo dõi điện tim dài ngày để tìm rung nhĩ…) để chọn cách phòng phù hợp:</p>",
    ul([
        "<b>Thuốc chống kết tập tiểu cầu</b> cho đa số nhồi máu não không do tim. Sau đột quỵ nhẹ hoặc TIA nguy cơ cao, bác sĩ thường cho "
        "<b>aspirin phối hợp clopidogrel trong khoảng 21 ngày</b>, sau đó dùng một thuốc lâu dài.",
        "<b>Thuốc chống đông</b> nếu đột quỵ do rung nhĩ; thời điểm bắt đầu tùy kích thước vùng nhồi máu.",
        "<b>Hạ LDL-C</b> bằng statin, có thể thêm ezetimibe; mục tiêu thường dưới 1,8 mmol/L (70 mg/dL), có thể thấp hơn theo nguy cơ.",
        f'<b>Kiểm soát huyết áp</b>, thường dưới 130/80 mmHg. Xem bài <a href="{URL_HA}">Tăng huyết áp</a>.',
        f'<b>Kiểm soát đường huyết</b> nếu có đái tháo đường. Xem bài <a href="{URL_DTD}">Đái tháo đường type 2</a>.',
        "<b>Phẫu thuật bóc nội mạc hoặc đặt stent động mạch cảnh</b> khi hẹp nặng động mạch cảnh có triệu chứng; nên làm sớm, thường trong 2 tuần.",
        "Người trẻ có lỗ bầu dục thông thương (còn lỗ thông nhỏ giữa hai tâm nhĩ) có thể được cân nhắc bít lỗ thông trong một số trường hợp chọn lọc.",
    ]),
    box("warn", "Lưu ý khi dùng thuốc phòng tái phát",
        ul([
            "Không tự ngưng thuốc chống kết tập tiểu cầu hoặc chống đông, kể cả khi đi nhổ răng, nội soi, phẫu thuật: phải hỏi bác sĩ kê đơn.",
            "Báo bác sĩ nếu đi ngoài phân đen, nôn ra máu, chảy máu chân răng kéo dài, bầm tím nhiều.",
            "Không tự dùng thêm thuốc giảm đau kháng viêm, thực phẩm chức năng “bổ não”, “thông mạch” khi đang dùng thuốc chống đông vì có thể tăng chảy máu.",
        ])),
    h3("yeu-to-nguy-co", "Yếu tố nguy cơ cần kiểm soát"),
    table(["Yếu tố", "Việc cần làm"], [
        ["<b>Tăng huyết áp</b> (quan trọng nhất)", "Đo định kỳ, điều trị đạt mục tiêu"],
        ["<b>Rung nhĩ</b>", "Mạch không đều: đi khám; nhiều người cần thuốc chống đông"],
        ["<b>Đái tháo đường, rối loạn mỡ máu</b>", "Kiểm soát đạt mục tiêu; statin giảm nguy cơ nhồi máu não"],
        ["<b>Hút thuốc lá</b>", "Bỏ hoàn toàn, tránh khói thuốc thụ động"],
        ["<b>Rượu bia</b>", "Hạn chế tối đa; uống nhiều làm tăng cả nhồi máu và xuất huyết não"],
        ["<b>Ít vận động, thừa cân, ăn mặn</b>", "150 phút vận động vừa mỗi tuần, ăn nhạt, nhiều rau, ít đồ chế biến sẵn"],
        ["<b>Ngưng thở khi ngủ</b>", "Ngáy to, ngưng thở, buồn ngủ ban ngày: đi khám để điều trị"],
    ]),

    h2(8, "phuc-hoi", "Phục hồi chức năng sau đột quỵ"),
    "<p>Phục hồi chức năng nên bắt đầu sớm khi tình trạng ổn định, và kéo dài sau khi xuất viện. Não có khả năng tự tổ chức lại; "
    "tập luyện đều đặn, đúng cách giúp tận dụng khả năng này. Hướng dẫn phục hồi chức năng sau đột quỵ năm 2026 của AHA/ASA "
    "nhấn mạnh vai trò của nhóm đa chuyên ngành và của gia đình.</p>",
    ul([
        "<b>Vận động trị liệu</b>: tập ngồi, đứng, đi, giữ thăng bằng, phòng ngã.",
        "<b>Hoạt động trị liệu</b>: tập ăn uống, mặc quần áo, vệ sinh cá nhân, dùng tay bên yếu.",
        "<b>Ngôn ngữ trị liệu</b>: tập nói, hiểu lời, đọc viết, và tập nuốt an toàn.",
        "<b>Chăm sóc tâm lý</b>: trầm cảm, lo âu sau đột quỵ rất thường gặp và điều trị được. Người nhà nên để ý khi người bệnh buồn bã, mất hứng thú kéo dài.",
        "<b>Phòng biến chứng</b>: loét tì đè, co rút khớp, đau vai bên liệt, nhiễm trùng tiết niệu, té ngã.",
        "<b>Hỗ trợ người chăm sóc</b>: người nhà cũng cần được hướng dẫn cách đỡ, cách cho ăn, và được nghỉ ngơi.",
    ]),
    "<p>Hỏi bác sĩ trước khi lái xe hoặc quay lại làm việc sau đột quỵ hoặc TIA.</p>",
    h3("hoi-bac-si-dq", "Câu hỏi nên hỏi bác sĩ"),
    ul([
        "Đột quỵ của tôi (hoặc người nhà) thuộc loại nào, nguyên nhân là gì?",
        "Tôi cần uống những thuốc nào, trong bao lâu? Thuốc nào tuyệt đối không được tự ngưng?",
        "Mục tiêu huyết áp, LDL-C, đường huyết của tôi là bao nhiêu?",
        "Kế hoạch tập phục hồi chức năng tại nhà như thế nào?",
        "Khi nào tôi có thể lái xe, đi làm trở lại?",
    ]),
])

DQ_FAQ = [
    ("Triệu chứng tự hết sau vài phút thì có cần đi viện không?",
     "Có, cần đi ngay. Đó có thể là cơn thiếu máu não thoáng qua (TIA), báo hiệu nguy cơ đột quỵ thật sự rất cao trong những ngày tới. Được khám và điều trị sớm giúp giảm rõ nguy cơ này."),
    ("Có nên chích máu đầu ngón tay khi nghi đột quỵ không?",
     "Không. Chích máu, cạo gió không có tác dụng và làm mất thời gian vàng. Việc cần làm là gọi 115, ghi lại thời điểm khởi phát, cho nằm nghiêng nếu nôn, không cho ăn uống."),
    ("Tại sao không được tự cho uống aspirin?",
     "Vì chưa biết là nhồi máu hay xuất huyết não khi chưa chụp CT hoặc MRI. Nếu là xuất huyết, aspirin có thể làm chảy máu nặng hơn. Ngoài ra người bệnh có thể bị rối loạn nuốt, dễ sặc. Aspirin sẽ được bác sĩ cho dùng khi đã loại trừ xuất huyết."),
    ("Tenecteplase và alteplase khác nhau thế nào?",
     "Cả hai đều là thuốc tiêu sợi huyết. Tenecteplase chỉ cần tiêm tĩnh mạch một lần, còn alteplase phải tiêm rồi truyền liên tục trong một giờ. Các nghiên cứu cho thấy hiệu quả và độ an toàn tương đương, nên hướng dẫn mới cho phép dùng tenecteplase thay alteplase trong 4,5 giờ đầu."),
    ("Người trẻ có bị đột quỵ không?",
     "Có. Đột quỵ ở người trẻ ít hơn nhưng không hiếm, liên quan tăng huyết áp, hút thuốc, rượu bia, ma túy, bệnh tim bẩm sinh, rối loạn đông máu, bóc tách động mạch cổ. Dấu hiệu nhận biết và cách xử trí giống người lớn tuổi."),
    ("Sau đột quỵ bao lâu thì hồi phục?",
     "Tùy mức độ và vị trí tổn thương. Phần lớn tiến bộ nhanh nhất trong 3–6 tháng đầu, nhưng tập luyện vẫn mang lại cải thiện sau đó. Bắt đầu phục hồi chức năng sớm và tập đều đặn là yếu tố quan trọng."),
    ("Uống 2 thuốc chống kết tập tiểu cầu thì bao lâu?",
     "Với đột quỵ nhẹ hoặc TIA nguy cơ cao, phối hợp aspirin và clopidogrel thường chỉ dùng trong khoảng 21 ngày rồi chuyển sang một thuốc, vì dùng lâu làm tăng nguy cơ chảy máu. Thời gian cụ thể do bác sĩ quyết định."),
]

DQ_REF = [
    ref("Prabhakaran S, Gonzalez NR, Zachrison KS, et al. 2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: A Guideline From the American Heart Association/American Stroke Association. Stroke. 2026;57(8).", "10.1161/STR.0000000000000513"),
    ref("Richards LG, Ifejika NL, Stein J, et al. 2026 Guideline for Adult Stroke Rehabilitation and Recovery. Stroke. 2026;57(10).", "10.1161/STR.0000000000000536"),
    ref("Greenberg SM, Ziai WC, Cordonnier C, et al. 2022 Guideline for the Management of Patients With Spontaneous Intracerebral Hemorrhage. Stroke. 2022;53(7).", "10.1161/STR.0000000000000407"),
    ref("Aroor S, Singh R, Goldstein LB. BE-FAST (Balance, Eyes, Face, Arm, Speech, Time): Reducing the Proportion of Strokes Missed Using the FAST Mnemonic. Stroke. 2017;48(2):479-481.", "10.1161/STROKEAHA.116.015169"),
    nice("ng128", "Stroke and transient ischaemic attack in over 16s: diagnosis and initial management"),
    nice("ta990", "Tenecteplase for treating acute ischaemic stroke"),
]

# =================================================================== 4. VIÊM PHỔI MẮC PHẢI CỘNG ĐỒNG
VP = "".join([
    "<p>Viêm phổi mắc phải cộng đồng là viêm phổi xảy ra ở người đang sống ngoài bệnh viện, không mới nằm viện gần đây. "
    "Bệnh thường gặp, phần lớn có thể điều trị tại nhà, nhưng cũng có thể nặng và nguy hiểm, nhất là ở người cao tuổi và người có bệnh nền. "
    "Nhận biết sớm dấu hiệu nặng, dùng kháng sinh đúng và đủ, và biết khi nào cần tái khám là chìa khóa.</p>",
    "<p>Bài viết dựa trên hướng dẫn mới nhất của NICE về viêm phổi (NG250, tháng 9/2025) và hướng dẫn của Hội Lồng ngực Hoa Kỳ (ATS) năm 2025.</p>",
    box("info", "Điểm mới trong các hướng dẫn 2025",
        ul([
            "<b>NICE NG250 (9/2025)</b> thay thế các hướng dẫn cũ CG191 và NG138: ở người lớn, <b>ngưng kháng sinh sau 5 ngày</b> nếu đã ổn định; "
            "cân nhắc <b>corticoid</b> 4–7 ngày cho viêm phổi mức độ nặng đang nằm viện; <b>không chụp X-quang kiểm tra thường quy</b> sau khi xuất viện; "
            "trẻ 3 tháng đến 11 tuổi bị viêm phổi không nặng dùng kháng sinh <b>3 ngày</b>.",
            "<b>ATS 2025</b>: siêu âm phổi có thể thay X-quang ngực ở nơi có bác sĩ được đào tạo; ca không nặng đã ổn định có thể dùng kháng sinh <b>ngắn hơn 5 ngày (tối thiểu 3 ngày)</b>, "
            "ca nặng dùng từ 5 ngày trở lên; corticoid dành cho viêm phổi nặng, <b>không dùng</b> cho ca không nặng.",
        ])),

    h2(1, "viem-phoi-la-gi", "Viêm phổi là gì?"),
    "<p>Viêm phổi là tình trạng nhiễm trùng làm các phế nang (túi khí nhỏ ở cuối đường thở) bị viêm và chứa đầy dịch, mủ. "
    "Oxy khó đi vào máu nên người bệnh khó thở, mệt. Viêm phổi khác <b>viêm phế quản</b>: viêm phế quản chỉ ở đường dẫn khí, "
    "thường do virus, tự khỏi và hầu hết không cần kháng sinh.</p>",
    "<p>Viêm phổi xuất hiện sau 48 giờ nằm viện được gọi là viêm phổi mắc phải ở bệnh viện, có tác nhân và cách điều trị khác; bài này không bàn tới.</p>",

    h2(2, "nguyen-nhan", "Nguyên nhân và ai dễ mắc"),
    table(["Nhóm", "Tác nhân thường gặp", "Ghi chú"], [
        ["<b>Vi khuẩn điển hình</b>", "Phế cầu (<i>Streptococcus pneumoniae</i>), <i>Haemophilus influenzae</i>", "Phế cầu là nguyên nhân hay gặp nhất"],
        ["<b>Vi khuẩn không điển hình</b>", "<i>Mycoplasma pneumoniae</i>, <i>Chlamydophila</i>, <i>Legionella</i>", "Mycoplasma thường gây thành đợt dịch, hay gặp ở học sinh, người trẻ"],
        ["<b>Virus</b>", "Cúm, RSV, SARS-CoV-2 và các virus hô hấp khác", "Có thể kèm bội nhiễm vi khuẩn, nhất là sau cúm"],
        ["<b>Vi khuẩn khác</b>", "Tụ cầu vàng, trực khuẩn Gram âm", "Hay gặp hơn ở người có bệnh nền, mới dùng kháng sinh, viêm phổi do hít"],
    ]),
    "<p>Trong thực tế, thường không xác định được tác nhân cụ thể dù đã làm xét nghiệm, nên điều trị ban đầu dựa vào mức độ nặng, "
    "bệnh nền và tình hình kháng thuốc tại địa phương.</p>",
    "<p><b>Ai dễ bị viêm phổi và dễ nặng?</b> Người từ 65 tuổi, trẻ nhỏ, người hút thuốc, uống nhiều rượu, người có bệnh phổi mạn (COPD, hen), "
    "suy tim, đái tháo đường, bệnh thận, bệnh gan, suy giảm miễn dịch, người sau đột quỵ hoặc sa sút trí tuệ có rối loạn nuốt, người nằm lâu.</p>",

    h2(3, "trieu-chung", "Triệu chứng"),
    ul([
        "Ho, có thể khạc đờm vàng, xanh, gỉ sắt hoặc lẫn máu.",
        "Sốt, rét run; mệt mỏi, chán ăn, đau mỏi người.",
        "Khó thở, thở nhanh; đau ngực tăng khi hít sâu hoặc ho.",
    ]),
    box("warn", "Người cao tuổi có thể không sốt",
        "<p>Ở người cao tuổi, viêm phổi có thể chỉ biểu hiện bằng <b>lú lẫn mới xuất hiện</b>, ăn uống kém, ngã, mệt lả hoặc bệnh nền nặng lên, "
        "mà không sốt hay ho nhiều. Người nhà cần nghĩ tới viêm phổi khi người cao tuổi thay đổi đột ngột.</p>"),
    f'<p>Cảm lạnh, cúm thường gây sốt, ho, đau họng và đỡ dần sau vài ngày. Nếu sốt kéo dài, sốt lại sau khi đã đỡ, khó thở tăng hoặc đau ngực, '
    f'cần đi khám để kiểm tra viêm phổi. Xem thêm bài <a href="{URL_CUM}">Cúm mùa</a>.</p>',

    h2(4, "chan-doan", "Chẩn đoán"),
    "<p>Bác sĩ hỏi bệnh, nghe phổi, đo nhịp thở, mạch, huyết áp, nhiệt độ và <b>độ bão hòa oxy</b> (SpO₂). Các xét nghiệm thường dùng:</p>",
    ul([
        "<b>X-quang ngực</b> để xác nhận viêm phổi và mức độ lan rộng. NICE yêu cầu bệnh viện chẩn đoán, kể cả chụp X-quang, trong vòng 4 giờ sau khi người bệnh đến.",
        "<b>Siêu âm phổi</b> tại giường: ATS 2025 xem là lựa chọn thay X-quang chấp nhận được ở nơi có bác sĩ được đào tạo; NICE 2025 cũng cho phép dùng siêu âm phổi tại bệnh viện.",
        "<b>Xét nghiệm máu</b>: công thức máu, CRP (NICE khuyên cân nhắc đo CRP lúc nhập viện), chức năng thận (urê, creatinin), đường huyết; khí máu khi suy hô hấp.",
        "<b>Xét nghiệm vi sinh</b>: không cần làm thường quy ở ca nhẹ. Ca trung bình hoặc nặng có thể được cấy máu, cấy đờm, xét nghiệm kháng nguyên phế cầu hoặc Legionella trong nước tiểu.",
        "<b>Xét nghiệm virus</b> (cúm, COVID-19, RSV), nhất là trong mùa dịch.",
    ]),

    h2(5, "danh-gia-muc-do", "Đánh giá mức độ: điều trị tại nhà hay nằm viện?"),
    fig("vp-crb65.svg", "Thang điểm CRB-65 gồm lú lẫn, nhịp thở, huyết áp, tuổi từ 65 và ý nghĩa 0, 1, 2–4 điểm theo NICE NG250",
        "Thang điểm CRB-65 theo NICE NG250. " + GRAPHIC),
    "<p>Tại phòng khám, bác sĩ dùng thang điểm <b>CRB-65</b>, kết hợp đánh giá lâm sàng, để ước tính nguy cơ và quyết định nơi điều trị. "
    "Theo NICE NG250:</p>",
    ul([
        "<b>0 điểm</b> (nguy cơ tử vong dưới 1%): thường điều trị ngoại trú, kèm hướng dẫn khi nào phải quay lại.",
        "<b>1 điểm</b> (1–10%): có thể điều trị ngoại trú có theo dõi sát, hoặc chuyển cơ sở có thể theo dõi trong ngày, hoặc nhập viện.",
        "<b>Từ 2 điểm</b>: cân nhắc chuyển bệnh viện. 3–4 điểm là nguy cơ cao (trên 10%).",
    ]),
    "<p>Tại bệnh viện, bác sĩ dùng thang <b>CURB-65</b>, thêm chỉ số urê máu trên 7 mmol/L. Từ 3 điểm trở lên thường cần nằm viện và cân nhắc hồi sức tích cực. "
    "Ngoài điểm số, bác sĩ luôn xem xét độ bão hòa oxy, bệnh nền, tình trạng mang thai, sức khỏe chung, khả năng ăn uống, uống thuốc và có người chăm sóc tại nhà hay không. "
    "Người không uống được thuốc hoặc có dấu hiệu nhiễm khuẩn huyết thường cần được chuyển viện.</p>",

    h2(6, "dieu-tri", "Điều trị"),
    h3("khang-sinh", "Kháng sinh: sớm, đúng loại, đủ ngày nhưng không thừa"),
    ul([
        "Bắt đầu kháng sinh <b>càng sớm càng tốt</b> khi đã chẩn đoán; ở bệnh viện, trong vòng 4 giờ sau khi người bệnh đến.",
        "Dùng <b>đường uống</b> nếu người bệnh uống được và bệnh không quá nặng. Nếu phải tiêm truyền, bác sĩ xem lại sau 48 giờ để chuyển sang thuốc uống khi có thể.",
        "Ca nhẹ: thường dùng <b>amoxicillin</b>; người dị ứng penicillin có thể dùng doxycycline hoặc clarithromycin. "
        "Ca trung bình có thể thêm thuốc nhóm macrolid nếu nghi vi khuẩn không điển hình. Ca nặng dùng phối hợp kháng sinh, thường qua đường tĩnh mạch lúc đầu.",
        "Người có bệnh nền hoặc mới dùng kháng sinh có thể cần thuốc khác. Kháng sinh nhóm quinolon (levofloxacin, moxifloxacin) chỉ dùng khi các thuốc thường dùng không phù hợp, "
        "vì có nguy cơ tác dụng phụ kéo dài trên gân, cơ, thần kinh.",
        "Bác sĩ chọn thuốc dựa trên mức độ nặng, bệnh nền, dị ứng, kháng sinh đã dùng gần đây và tình hình kháng thuốc tại địa phương.",
    ]),
    fig("vp-on-dinh.svg", "Năm dấu hiệu viêm phổi đã ổn định: không sốt 48 giờ, huyết áp tâm thu từ 90, mạch không quá 100, nhịp thở không quá 24, SpO2 từ 90%",
        "Dấu hiệu ổn định khi điều trị viêm phổi. " + GRAPHIC),
    "<p><b>Dùng bao lâu?</b> Theo NICE 2025, người lớn bị viêm phổi ngưng kháng sinh <b>sau 5 ngày</b>, trừ khi kết quả vi sinh cần dùng lâu hơn "
    "hoặc người bệnh chưa ổn định (còn sốt trong 48 giờ qua, hoặc có hơn một dấu hiệu bất ổn: huyết áp tâm thu dưới 90 mmHg, mạch trên 100, "
    "nhịp thở trên 24 lần mỗi phút, SpO₂ dưới 90% khi thở khí trời). ATS 2025 gợi ý ca không nặng đã ổn định có thể ngưng sớm hơn, tối thiểu 3 ngày; "
    "ca nặng cần từ 5 ngày trở lên. Dùng kháng sinh lâu hơn cần thiết không giúp khỏi nhanh hơn mà tăng tác dụng phụ và vi khuẩn kháng thuốc.</p>",
    "<p><b>Khi xét nghiệm có virus</b> (ví dụ cúm), bác sĩ cân nhắc có cần kháng sinh hay không dựa trên mức độ nặng, bệnh nền và hình ảnh phổi, "
    "vì nhiễm vi khuẩn kèm theo không loại trừ được ngay. Người viêm phổi do cúm có thể được kê thêm thuốc kháng virus cúm.</p>",
    box("warn", "Không tự mua kháng sinh",
        "<p>Tự dùng kháng sinh không đúng loại, không đủ liều làm bệnh kéo dài, che lấp dấu hiệu nặng và tạo vi khuẩn kháng thuốc. "
        "Kháng sinh không có tác dụng với cảm lạnh, cúm thông thường. Không dùng lại thuốc thừa của lần trước hoặc của người khác.</p>"),
    h3("tai-benh-vien", "Điều trị tại bệnh viện"),
    ul([
        "Thở oxy để đạt độ bão hòa mục tiêu; khi oxy thông thường không đủ, có thể thử oxy dòng cao qua mũi, thở máy không xâm nhập, hoặc thở máy.",
        "<b>Corticoid</b>: với viêm phổi mức độ nặng đang nằm viện, NICE 2025 khuyên cân nhắc thêm corticoid (ưu tiên hydrocortisone tĩnh mạch) "
        "trong 4–7 ngày hoặc tới khi xuất viện. ATS 2025 cũng chỉ dùng cho ca nặng và khuyên <b>không dùng</b> cho ca không nặng nếu không có chỉ định khác.",
        "Truyền dịch, theo dõi sát; đo lại CRP hoặc procalcitonin sau 3–4 ngày nếu lo ngại điều trị chưa hiệu quả.",
    ]),
    h3("cham-soc-tai-nha", "Chăm sóc tại nhà"),
    ul([
        "Nghỉ ngơi, uống đủ nước, ăn đủ chất dù chán ăn; ăn thành nhiều bữa nhỏ.",
        "Hạ sốt, giảm đau bằng paracetamol theo liều trên nhãn hoặc theo bác sĩ.",
        "Không hút thuốc; không tự dùng thuốc giảm ho mạnh khi ho có đờm.",
        "Theo dõi nhịp thở, nhiệt độ; nếu có máy đo SpO₂, đo vài lần mỗi ngày và ghi lại.",
        "Uống kháng sinh đúng giờ, đúng số ngày bác sĩ ghi; báo bác sĩ nếu nổi mẩn, tiêu chảy nhiều.",
        "<b>Quay lại khám</b> nếu triệu chứng <b>không bắt đầu đỡ sau 3 ngày</b>, nặng lên nhanh, hoặc người bệnh mệt lả, li bì.",
    ]),
    box("danger", "Đi cấp cứu ngay nếu:",
        ul([
            "Khó thở tăng, thở nhanh, nói không thành câu.",
            "Môi, đầu ngón tay tím; SpO₂ dưới 92% khi đo tại nhà, hoặc thấp hơn mức bác sĩ đã dặn với người có bệnh phổi mạn.",
            "Lú lẫn, li bì, khó đánh thức.",
            "Đau ngực nhiều, ho ra máu nhiều.",
            "Tụt huyết áp, chóng mặt khi đứng, tiểu rất ít, da lạnh ẩm (nghi nhiễm khuẩn huyết).",
            "Không ăn uống được, nôn nhiều không uống được thuốc.",
        ]) + DANGER),

    h2(7, "tre-em", "Viêm phổi ở trẻ em"),
    "<p>Trẻ bị viêm phổi thường sốt, ho, thở nhanh, có thể rút lõm lồng ngực, bỏ ăn bú. Trẻ nhỏ cần được khám sớm. "
    "Theo NICE 2025, trẻ từ 3 tháng đến 11 tuổi bị viêm phổi <b>không nặng</b> được dùng kháng sinh <b>3 ngày</b>. "
    "Hết sốt và hết khó thở thường trong 3–4 ngày; ho có thể kéo dài tới 4 tuần.</p>",
    "<p>Cha mẹ nên đưa trẻ đi khám lại nếu <b>sốt kéo dài kèm</b> thở gắng sức hơn, uống ít hoặc bú kém, hoặc mệt lả không đỡ.</p>",

    h2(8, "hoi-phuc", "Hồi phục sau viêm phổi"),
    fig("vp-hoi-phuc.svg", "Mốc hồi phục sau viêm phổi: 1 tuần hết sốt, 4 tuần đỡ đau ngực và đờm, 6 tuần đỡ ho và khó thở, 3 tháng hết hầu hết triệu chứng, 6 tháng trở lại bình thường",
        "Mốc hồi phục sau viêm phổi ở người lớn theo NICE. " + GRAPHIC),
    "<p>Ho và mệt có thể kéo dài nhiều tuần dù đã hết nhiễm trùng; đây là bình thường. Nếu triệu chứng không theo các mốc trên hoặc nặng lên, cần tái khám. "
    "Tốc độ hồi phục tùy mức độ viêm phổi; người cao tuổi, có bệnh nền thường hồi phục chậm hơn.</p>",
    "<p><b>Có cần chụp lại X-quang?</b> NICE 2025 <b>không khuyên chụp lại thường quy</b> sau khi xuất viện. Bác sĩ cân nhắc chụp lại sau khoảng 6 tuần "
    "ở người hút thuốc, người trên 50 tuổi, người còn triệu chứng hoặc nặng lên, hoặc sụt cân không rõ lý do.</p>",

    h2(9, "phong-ngua", "Phòng ngừa"),
    ul([
        "<b>Vắc xin phế cầu</b>: khuyến cáo cho người cao tuổi và người lớn có bệnh nền; độ tuổi bắt đầu và loại vắc xin tùy khuyến cáo từng nước và tư vấn của bác sĩ.",
        "<b>Vắc xin cúm mỗi năm</b>; vắc xin COVID-19 theo khuyến cáo hiện hành; vắc xin RSV cho người cao tuổi theo tư vấn của bác sĩ.",
        "<b>Bỏ thuốc lá</b>, hạn chế rượu bia.",
        "Kiểm soát tốt bệnh nền: đái tháo đường, bệnh phổi, bệnh tim.",
        "Rửa tay thường xuyên, che miệng khi ho, đeo khẩu trang khi có triệu chứng hô hấp; giữ nhà thông thoáng, tránh khói bếp than.",
        "Người có rối loạn nuốt (sau đột quỵ, sa sút trí tuệ): ăn ở tư thế ngồi thẳng, thức ăn mềm phù hợp, vệ sinh răng miệng tốt để giảm viêm phổi hít.",
    ]),
    h3("hoi-bac-si-vp", "Câu hỏi nên hỏi bác sĩ"),
    ul([
        "Viêm phổi của tôi ở mức độ nào? Điều trị tại nhà có an toàn không?",
        "Tôi uống kháng sinh trong mấy ngày? Nếu hết sốt sớm có ngưng được không?",
        "Dấu hiệu nào cho thấy tôi phải quay lại ngay?",
        "Tôi có cần chụp lại X-quang không?",
        "Tôi nên tiêm những vắc xin nào?",
    ]),
])

VP_FAQ = [
    ("Viêm phổi có lây không?",
     "Vi khuẩn, virus gây viêm phổi có thể lây qua giọt bắn khi ho, hắt hơi. Nhưng người tiếp xúc không nhất thiết bị viêm phổi; nhiều người chỉ bị cảm nhẹ hoặc không bệnh. Che miệng khi ho, rửa tay, đeo khẩu trang giúp hạn chế lây."),
    ("Đã hết sốt có ngưng kháng sinh được không?",
     "Không tự ngưng. Hướng dẫn mới có xu hướng dùng kháng sinh ngắn hơn trước (thường 5 ngày, có khi 3 ngày với ca nhẹ đã ổn định), nhưng thời điểm ngưng do bác sĩ quyết định dựa trên các dấu hiệu ổn định. Hãy dùng đúng số ngày bác sĩ ghi."),
    ("Vì sao bây giờ uống kháng sinh ít ngày hơn trước?",
     "Các nghiên cứu cho thấy với người đã ổn định, dùng kháng sinh ngắn ngày hiệu quả tương đương dùng dài ngày, trong khi ít tác dụng phụ và ít tạo vi khuẩn kháng thuốc hơn. Người bệnh nặng hoặc chưa ổn định vẫn được dùng lâu hơn."),
    ("Ho kéo dài sau viêm phổi có đáng lo không?",
     "Ho có thể kéo dài khoảng 6 tuần sau viêm phổi và thường tự đỡ dần. Cần tái khám nếu ho ngày càng nặng, sốt lại, ho ra máu, khó thở tăng, sụt cân, hoặc ho kéo dài quá mốc này."),
    ("Ai nên tiêm vắc xin phế cầu?",
     "Thường khuyến cáo cho người cao tuổi và người lớn có bệnh nền như bệnh phổi, tim, gan, thận mạn, đái tháo đường, suy giảm miễn dịch, nghiện rượu, hút thuốc. Bác sĩ sẽ tư vấn loại vắc xin và lịch tiêm phù hợp."),
    ("Có thể điều trị viêm phổi tại nhà không?",
     "Có, với ca nhẹ ở người không có dấu hiệu nặng, ăn uống và uống thuốc được, có người chăm sóc. Bác sĩ dựa vào thang điểm CRB-65, độ bão hòa oxy và bệnh nền để quyết định. Cần quay lại khám nếu không đỡ sau 3 ngày hoặc nặng lên."),
    ("Viêm phổi có cần dùng corticoid không?",
     "Không với viêm phổi không nặng, trừ khi có bệnh khác cần corticoid. Với viêm phổi nặng đang nằm viện, bác sĩ có thể thêm corticoid trong vài ngày theo hướng dẫn mới. Không tự mua corticoid để uống."),
]

VP_REF = [
    nice("ng250", "Pneumonia: diagnosis and management, 2025"),
    ref("Jones BE, Ramirez JA, Oren E, et al. Diagnosis and Management of Community-acquired Pneumonia. An Official American Thoracic Society Clinical Practice Guideline. Am J Respir Crit Care Med. 2025.", "10.1164/rccm.202507-1692ST"),
    ref("Konstantinidis I, Jones BE, Ramirez J, et al. Summary for clinicians: clinical practice guideline for the diagnosis and management of community-acquired pneumonia. Ann Am Thorac Soc. 2026;23(7):1001-1008.", "10.1093/annalsats/aaoag068"),
    ref("Metlay JP, Waterer GW, Long AC, et al. Diagnosis and Treatment of Adults with Community-acquired Pneumonia. An Official Clinical Practice Guideline of the ATS and IDSA. Am J Respir Crit Care Med. 2019;200(7):e45-e67.", "10.1164/rccm.201908-1581ST"),
    ref("Lim WS, van der Eerden MM, Laing R, et al. Defining community acquired pneumonia severity on presentation to hospital: an international derivation and validation study. Thorax. 2003;58(5):377-382.", "10.1136/thorax.58.5.377"),
]


def build():
    out = [
        art("roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri",
            "Rối loạn mỡ máu: hiểu chỉ số, mục tiêu LDL-C và cách điều trị theo hướng dẫn mới 2026",
            "tim-mach", MM,
            ["Mỡ máu cao thường không có triệu chứng; chỉ phát hiện qua xét nghiệm máu.",
             "LDL-C là mục tiêu điều trị chính; mức cần đạt tùy nguy cơ tim mạch của từng người.",
             "ESC/EAS và ACC/AHA 2026 cùng hướng tới LDL-C dưới 55 mg/dL (1,4 mmol/L) ở người bệnh tim mạch nguy cơ rất cao.",
             "Mọi người lớn nên đo Lp(a) ít nhất một lần trong đời.",
             "Statin là thuốc hàng đầu; có thể thêm ezetimibe, thuốc nhóm PCSK9, inclisiran hoặc acid bempedoic khi chưa đạt mục tiêu.",
             "Thực phẩm chức năng không thay thế được thuốc; không tự ngưng thuốc khi chỉ số đã đẹp."],
            MM_FAQ, MM_REF,
            ("mm-muc-tieu-ldl.svg", "Mục tiêu LDL-C theo mức nguy cơ tim mạch", "Mục tiêu LDL-C theo ESC/EAS 2019, cập nhật 2025. " + GRAPHIC),
            "Rối loạn mỡ máu: chỉ số, mục tiêu LDL-C, thuốc (ACC/AHA 2026)",
            "Cách đọc LDL-C, HDL-C, triglycerid, Lp(a); mục tiêu LDL-C theo ESC/EAS 2025 và ACC/AHA 2026; ăn uống, statin, ezetimibe, PCSK9 và theo dõi.",
            "Đọc kết quả mỡ máu, biết mục tiêu LDL-C của mình, khi nào cần statin và thuốc phối hợp, ăn uống thế nào, theo ESC/EAS 2025 và hướng dẫn ACC/AHA 2026."),
        art("hen-phe-quan-nguoi-lon-chan-doan-dieu-tri",
            "Hen phế quản ở người lớn: chẩn đoán, thuốc hít, kế hoạch hành động và xử trí cơn hen",
            "ho-hap", HEN,
            ["Hen là viêm mạn tính đường thở; kiểm soát tốt được nhờ thuốc chống viêm dạng hít.",
             "Chẩn đoán cần xét nghiệm khách quan: đo chức năng hô hấp, FeNO, bạch cầu ái toan hoặc lưu lượng đỉnh.",
             "Người lớn không nên dùng salbutamol đơn độc mà không có corticoid hít.",
             "ICS-formoterol khi cần (AIR) hoặc duy trì và cắt cơn bằng một bình (MART) là lựa chọn ưu tiên.",
             "Kiểm tra kỹ thuật hít mỗi lần khám; mỗi người cần kế hoạch hành động bằng văn bản.",
             "Nói từng từ, tím môi, thuốc cắt cơn không đỡ: gọi 115."],
            HEN_FAQ, HEN_REF,
            ("hen-ke-hoach.svg", "Kế hoạch hành động hen ba vùng xanh, vàng, đỏ", "Kế hoạch hành động hen. " + GRAPHIC),
            "Hen phế quản người lớn: chẩn đoán, thuốc hít, cơn hen (GINA 2025)",
            "Dấu hiệu, xét nghiệm chẩn đoán, các bước điều trị AIR và MART theo GINA 2025 và NICE/BTS/SIGN 2024, kỹ thuật hít, kế hoạch hành động, cơn hen nặng.",
            "Nhận biết và chẩn đoán hen, vì sao không nên chỉ dùng salbutamol, các bước điều trị mới, cách dùng bình hít đúng, kế hoạch hành động và dấu hiệu cơn hen nặng."),
        art("dot-quy-dau-hieu-be-fast-cap-cuu-phong-ngua",
            "Đột quỵ: nhận biết BE-FAST, xử trí khi chờ cấp cứu, điều trị và phòng tái phát",
            "than-kinh", DQ,
            ["Chỉ cần một dấu hiệu đột ngột (méo miệng, yếu tay chân, nói khó, mất thăng bằng, nhìn mờ) là gọi 115 ngay.",
             "Ghi lại thời điểm người bệnh còn bình thường lần cuối.",
             "Không cho ăn uống, không tự cho uống aspirin, không chích máu đầu ngón tay.",
             "Tiêu sợi huyết (tenecteplase hoặc alteplase) trong 4,5 giờ và lấy huyết khối tới 24 giờ ở người đủ điều kiện.",
             "Triệu chứng tự hết (TIA) vẫn phải đi cấp cứu.",
             "Phòng tái phát: thuốc chống huyết khối, hạ huyết áp, hạ LDL-C, kiểm soát đường huyết, bỏ thuốc lá."],
            DQ_FAQ, DQ_REF,
            ("dq-be-fast.svg", "Các dấu hiệu nhận biết đột quỵ theo BE-FAST", "Nhận biết đột quỵ theo BE-FAST. " + GRAPHIC),
            "Đột quỵ: dấu hiệu BE-FAST, giờ vàng, điều trị mới (AHA/ASA 2026)",
            "Nhận biết đột quỵ theo BE-FAST, việc nên và không nên khi chờ cấp cứu, tenecteplase, lấy huyết khối theo AHA/ASA 2026, phòng tái phát và phục hồi.",
            "Cách nhận biết đột quỵ theo BE-FAST, làm gì trong lúc chờ xe cấp cứu, “giờ vàng” điều trị, phòng tái phát và phục hồi chức năng theo hướng dẫn AHA/ASA 2026 và NICE."),
        art("viem-phoi-mac-phai-cong-dong-trieu-chung-dieu-tri",
            "Viêm phổi mắc phải cộng đồng: triệu chứng, đánh giá mức độ, điều trị và phòng ngừa",
            "ho-hap", VP,
            ["Viêm phổi gây ho, sốt, khó thở, đau ngực; người cao tuổi có thể chỉ lú lẫn, không sốt.",
             "Bác sĩ dùng CRB-65 và độ bão hòa oxy để quyết định điều trị tại nhà hay nằm viện.",
             "Kháng sinh do bác sĩ kê; người lớn thường dùng 5 ngày nếu đã ổn định; không tự mua kháng sinh.",
             "Quay lại khám nếu không đỡ sau 3 ngày hoặc nặng lên.",
             "Corticoid chỉ dành cho viêm phổi nặng nằm viện; không chụp lại X-quang thường quy sau khi khỏi.",
             "Tiêm vắc xin phế cầu, cúm; bỏ thuốc lá để phòng bệnh."],
            VP_FAQ, VP_REF,
            ("vp-crb65.svg", "Thang điểm CRB-65 đánh giá mức độ viêm phổi", "Thang điểm CRB-65 theo NICE NG250. " + GRAPHIC),
            "Viêm phổi cộng đồng: triệu chứng, CRB-65, kháng sinh (NICE 2025)",
            "Nguyên nhân, triệu chứng, CRB-65, kháng sinh 5 ngày, corticoid cho ca nặng, chăm sóc tại nhà, dấu hiệu cấp cứu, hồi phục và vắc xin theo NICE 2025, ATS 2025.",
            "Viêm phổi cộng đồng: nhận biết, khi nào điều trị tại nhà hay nằm viện, dùng kháng sinh bao lâu, thời gian hồi phục và cách phòng bệnh theo NICE 2025 và ATS 2025."),
    ]
    extra = [
        (["rối loạn mỡ máu", "LDL-C", "statin", "cholesterol", "Lp(a)"], "rối loạn mỡ máu"),
        (["hen phế quản", "hen suyễn", "thuốc hít", "ICS-formoterol"], "hen phế quản"),
        (["đột quỵ", "tai biến mạch máu não", "BE-FAST", "tiêu sợi huyết"], "đột quỵ"),
        (["viêm phổi", "kháng sinh", "CRB-65", "vắc xin phế cầu"], "viêm phổi cộng đồng"),
    ]
    for a, (tags, kw) in zip(out, extra):
        a["published"] = a["modified"] = DAY
        a["replaces_modified"] = OLD
        a["tags"] = tags
        a["focus_keyword"] = kw
    return out
