"""Đợt bài 3 (21/12/2026), các bệnh thường gặp ở phòng khám bác sĩ gia đình:
Đau thắt lưng – thoát vị đĩa đệm, Gút, Bệnh tuyến giáp, Bệnh thận mạn.

Nguồn đã đọc toàn văn khi soạn bài:
- NICE NG59 (đau thắt lưng, cập nhật 29/7/2026), NG219 (gút, 2022), NG145 (bệnh tuyến giáp, sửa 2023),
  NG203 (bệnh thận mạn, 2021).
- WHO 2023: hướng dẫn điều trị không phẫu thuật đau thắt lưng mạn tính nguyên phát (bảng khuyến cáo).
- ACR 2020 (gút, toàn văn trên PMC).
- KDIGO 2024 (bệnh thận mạn: tóm tắt điều hành, toàn văn và "10 điểm chính" cho người bệnh).
- Tài liệu cho người bệnh của Hiệp hội Tuyến giáp Hoa Kỳ (ATA): suy giáp, cường giáp, điều trị hormon,
  xét nghiệm tuyến giáp, tuyến giáp và thai kỳ.
Chỉ đọc phần tóm tắt: hướng dẫn đau thắt lưng cấp của Hoa Kỳ 2026 (Skelly và cs., Pain Medicine),
Finucane 2020, Brinjikji 2015, BMJ 2019 (suy giáp cận lâm sàng), ETA 2018 (bệnh Basedow),
ATA 2026 (tuyến giáp và thai kỳ: chỉ nêu phạm vi, không trích khuyến cáo cụ thể).
Dự thảo KDIGO 2027 về thuốc (10/2026) chỉ được nhắc là "đang lấy ý kiến", không dùng như khuyến cáo.
Kết quả các thử nghiệm OPAL, Mathieson 2017, Peul 2007, CARES, FAST được nêu theo kết quả đã công bố;
bác sĩ kiểm tra lại trước khi đăng (danh sách trong HUONG_DAN_BAI_UU_TIEN.md).
Mọi DOI đã đối chiếu Crossref; mọi đường dẫn NICE, WHO, ATA đã mở được.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_viet import box as _box

DAY = "2026-12-21"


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
URL_GOI = "/co-xuong-khop/thoai-hoa-khop-goi-nguyen-nhan-trieu-chung-chan-doan-dieu-tri/"
DANGER = '<p>Xem thêm tại <a href="/dau-hieu-nguy-hiem/">trang Dấu hiệu nguy hiểm</a>.</p>'
US26 = "hướng dẫn Hoa Kỳ 2026"  # Skelly và cs., Pain Medicine 9/2026 (đau thắt lưng cấp dưới 6 tuần)

# ================================================================ 1. ĐAU THẮT LƯNG, THOÁT VỊ ĐĨA ĐỆM
DL = "".join([
    "<p>Đau thắt lưng là một trong những lý do thường gặp nhất khiến người trưởng thành đi khám. "
    "Theo Tổ chức Y tế Thế giới (WHO), năm 2020 cứ khoảng 13 người trên thế giới thì có 1 người bị đau thắt lưng; "
    "đây là <b>nguyên nhân hàng đầu gây giảm khả năng lao động và sinh hoạt</b> trên toàn cầu, ở mọi lứa tuổi và ở cả hai giới.</p>",
    "<p>Tin tốt là phần lớn các đợt đau lưng cấp <b>không do bệnh nguy hiểm</b> và cải thiện rõ sau vài tuần. "
    "Điều quan trọng là nhận ra sớm những dấu hiệu hiếm gặp cần đi khám ngay, không chụp phim khi chưa cần, "
    "và chọn đúng những cách điều trị đã được chứng minh. Bài viết tổng hợp ba hướng dẫn mới nhất: "
    "hướng dẫn đa chuyên ngành của Hoa Kỳ về đau thắt lưng cấp (tạp chí Pain Medicine, 9/2026), "
    "hướng dẫn NICE NG59 của Anh (cập nhật 7/2026) và hướng dẫn của WHO về đau thắt lưng mạn tính (2023).</p>",
    box("info", "Điểm mới trong các hướng dẫn 2023–2026",
        ul([
            "<b>Hướng dẫn Hoa Kỳ 2026 về đau thắt lưng cấp</b> (dưới 6 tuần) chia xử trí thành từng bước: tuần đầu tự chăm sóc "
            "(giữ vận động, chườm ấm, thuốc kháng viêm ngắn ngày nếu an toàn); nếu sau 1–2 tuần không đỡ thì thêm tập luyện, "
            "vật lý trị liệu, nắn chỉnh cột sống, châm cứu hoặc thuốc giãn cơ. <b>Không chụp phim thường quy</b> khi chưa có dấu hiệu cảnh báo "
            "và <b>không dùng opioid thường quy</b> ngay từ đầu.",
            "<b>NICE NG59 cập nhật 7/2026</b> tiếp tục khuyên không dùng đai lưng, kéo giãn, châm cứu, máy TENS, siêu âm trị liệu; "
            "nắn chỉnh và xoa bóp chỉ dùng kèm chương trình tập luyện. NICE cũng <b>gỡ hai khuyến cáo về liệu pháp tâm lý</b> "
            "vì có thể đã lỗi thời nhưng chưa được ưu tiên cập nhật.",
            "<b>Hướng dẫn WHO 2023</b> dành cho đau thắt lưng mạn tính nguyên phát (kéo dài trên 3 tháng) ở người lớn, kể cả người cao tuổi: "
            "có thể dùng giáo dục, tập luyện, liệu pháp thủ công và tâm lý; không khuyến cáo opioid, thuốc giãn cơ, thuốc chống co giật, corticoid cho nhóm này.",
            "Các hướng dẫn <b>chưa thống nhất về châm cứu</b>: WHO và hướng dẫn Hoa Kỳ cho phép cân nhắc, NICE không khuyến cáo (xem mục 6).",
        ])),

    h2(1, "dia-dem-than-kinh-toa", "Cột sống thắt lưng, đĩa đệm và dây thần kinh tọa"),
    "<p>Cột sống thắt lưng gồm 5 đốt sống. Giữa hai đốt sống là <b>đĩa đệm</b>: bên ngoài là vòng sợi chắc, bên trong là nhân nhầy mềm, "
    "giúp cột sống chịu lực và cử động linh hoạt. Phía sau đĩa đệm là ống sống, nơi các rễ thần kinh đi ra và chạy xuống chân.</p>",
    "<p><b>Thoát vị đĩa đệm</b> xảy ra khi nhân nhầy đẩy lồi hoặc thoát ra qua chỗ rách của vòng sợi. Nếu khối thoát vị chèn ép hoặc gây viêm rễ thần kinh, "
    "người bệnh bị <b>đau thần kinh tọa</b>: đau lan từ mông xuống mặt sau hoặc mặt ngoài chân, thường xuống quá gối, có thể kèm tê, châm chích hoặc yếu chân. "
    "Ở người đau thần kinh tọa, đau chân thường nổi bật hơn đau lưng.</p>",
    "<p>Nhiều người chỉ đau lưng mà không đau lan xuống chân. Phần lớn trường hợp này là <b>đau thắt lưng không đặc hiệu</b>, "
    "tức là không tìm được một tổn thương cụ thể giải thích toàn bộ cơn đau; cơ, dây chằng, các khớp nhỏ và đĩa đệm đều có thể góp phần. "
    "Phim chụp không tìm ra “thủ phạm” không có nghĩa là cơn đau không có thật.</p>",

    h2(2, "nguyen-nhan", "Nguyên nhân và yếu tố thuận lợi"),
    "<p>Đau thắt lưng thường là kết quả của nhiều yếu tố cùng lúc. Bác sĩ phân loại để chọn hướng xử trí:</p>",
    table(["Nhóm", "Ví dụ, đặc điểm"], [
        ["<b>Đau thắt lưng không đặc hiệu</b> (đa số)", "Thường xuất hiện sau mang vác, vận động sai tư thế, ngồi lâu. "
         "Hay gặp hơn ở người ít vận động, thừa cân, hút thuốc, làm việc nặng, căng thẳng, mất ngủ hoặc trầm cảm"],
        ["<b>Đau do rễ thần kinh</b>", "Thoát vị đĩa đệm (hay gặp ở người trẻ và trung niên). Hẹp ống sống thắt lưng (thường ở người lớn tuổi): "
         "đau, mỏi hai chân khi đi bộ, đỡ khi ngồi hoặc cúi người"],
        ["<b>Bệnh lý cột sống đặc hiệu</b> (hiếm nhưng quan trọng)", "Gãy xẹp đốt sống do loãng xương hoặc chấn thương; nhiễm trùng cột sống; "
         "ung thư di căn cột sống; bệnh lý viêm cột sống như viêm cột sống dính khớp; hội chứng chùm đuôi ngựa"],
        ["<b>Đau từ nơi khác lan tới</b>", "Sỏi thận, nhiễm trùng thận, bệnh phụ khoa, bệnh tụy, phình động mạch chủ bụng. Bác sĩ hỏi và khám để loại trừ"],
    ]),
    "<p>Tuổi càng cao, đĩa đệm càng mất nước và “thoái hóa” dần. Đây là thay đổi tự nhiên theo tuổi, giống như tóc bạc, "
    "và không phải lúc nào cũng gây đau (xem mục 4).</p>",

    h2(3, "dau-hieu-canh-bao", "Dấu hiệu cảnh báo: khi nào cần đi khám ngay?"),
    "<p>Chỉ một tỉ lệ nhỏ trường hợp đau lưng do bệnh nặng. Bác sĩ hỏi bệnh và khám để tìm những dấu hiệu gợi ý, gọi là <b>“dấu hiệu cờ đỏ”</b>.</p>",
    fig("dl-co-do.svg", "Các dấu hiệu cờ đỏ khi đau lưng: cần đi cấp cứu ngay và cần khám sớm trong vài ngày",
        "Dấu hiệu cảnh báo (cờ đỏ) khi đau lưng. " + GRAPHIC),
    "<p>Nguy hiểm nhất là <b>hội chứng chùm đuôi ngựa</b>: khối thoát vị lớn hoặc tổn thương khác chèn ép bó rễ thần kinh ở cuối ống sống, "
    "gây tê vùng “yên ngựa” (hậu môn, bộ phận sinh dục, mặt trong đùi), bí tiểu hoặc mất tự chủ đại tiểu tiện, yếu hai chân. "
    "Đây là <b>cấp cứu ngoại khoa</b>; chậm trễ có thể để lại di chứng tiểu không tự chủ, yếu liệt chân vĩnh viễn.</p>",
    "<p>Khung đánh giá quốc tế về dấu hiệu cờ đỏ (Finucane và cộng sự, 2020) lưu ý: từng dấu hiệu riêng lẻ có độ chính xác hạn chế, "
    "bác sĩ phải kết hợp tiền sử, triệu chứng, thăm khám và theo dõi diễn tiến. NICE cũng khuyên nghĩ tới chẩn đoán khác "
    "khi người bệnh có <b>triệu chứng mới hoặc thay đổi</b>. Vì vậy, nếu cơn đau thay đổi tính chất hoặc xuất hiện dấu hiệu mới, "
    "hãy quay lại khám thay vì chờ đợi.</p>",

    h2(4, "chup-phim", "Khi nào cần chụp X-quang hoặc MRI?"),
    "<p>Nhiều người nghĩ chụp phim càng sớm càng tốt. Thực tế, các hướng dẫn đều khuyên <b>không chụp thường quy</b>:</p>",
    ul([
        "<b>Hướng dẫn Hoa Kỳ 2026</b>: không chụp phim thường quy khi đau thắt lưng cấp dưới 6 tuần, không do chấn thương, "
        "không có dấu hiệu gợi ý bệnh lý cột sống nghiêm trọng (khuyến cáo mạnh). Chụp khi có dấu hiệu cờ đỏ, "
        "hoặc khi triệu chứng kéo dài trên 4–6 tuần hay nặng dần.",
        "<b>NICE NG59</b>: không chụp thường quy ở tuyến cơ sở, kể cả khi có đau thần kinh tọa. Ở tuyến chuyên khoa, "
        "chỉ chụp khi kết quả có khả năng làm thay đổi cách điều trị; người được chuyển khám chuyên khoa cũng có thể không cần chụp.",
    ]),
    "<p><b>Vì sao không nên chụp sớm?</b> Hình ảnh “thoái hóa”, “phình đĩa đệm”, thậm chí “lồi đĩa đệm” rất thường gặp ở người "
    "<b>hoàn toàn không đau lưng</b>, và tăng dần theo tuổi. Tổng quan hệ thống của Brinjikji và cộng sự (2015) cho thấy "
    "ở người không đau lưng, tỉ lệ thoái hóa đĩa đệm trên phim là 37% ở tuổi 20 và tới 96% ở tuổi 80.</p>",
    fig("dl-mri.svg", "Tỉ lệ thoái hóa, phình và lồi đĩa đệm trên MRI ở người không đau lưng theo tuổi",
        "Hình ảnh thoái hóa cột sống trên MRI ở người không đau lưng, theo tổng quan của Brinjikji và cộng sự (2015). " + GRAPHIC),
    "<p>Chụp sớm thường không giúp khỏi nhanh hơn, nhưng có thể làm người bệnh lo lắng hơn, sợ vận động, "
    "và dẫn tới những can thiệp không cần thiết. Kết quả phim chỉ có ý nghĩa khi được bác sĩ <b>đối chiếu với triệu chứng và thăm khám</b>.</p>",
    table(["Tình huống", "Hướng xử trí thường gặp"], [
        ["Đau lưng mới, không có dấu hiệu cờ đỏ", "Thường không cần chụp; tự chăm sóc, theo dõi"],
        ["Dấu hiệu chùm đuôi ngựa: tê vùng yên ngựa, bí tiểu, yếu chân tăng nhanh", "<b>Đi cấp cứu ngay</b>; bác sĩ chỉ định chụp MRI khẩn"],
        ["Nghi ung thư, nhiễm trùng, gãy xương, bệnh lý viêm cột sống", "Bác sĩ chọn xét nghiệm máu và loại phim phù hợp"],
        ["Đau kéo dài trên 4–6 tuần hoặc nặng dần dù đã điều trị", "Khám lại để đánh giá; cân nhắc chụp nếu kết quả giúp thay đổi điều trị"],
        ["Đau thần kinh tọa nặng, đang cân nhắc tiêm hoặc phẫu thuật", "MRI giúp xác định vị trí chèn ép và lập kế hoạch can thiệp"],
    ]),

    h2(5, "tu-cham-soc", "Những ngày đầu: tự chăm sóc đúng cách"),
    fig("dl-dien-tien.svg", "Các bước xử trí đau thắt lưng cấp theo thời gian",
        "Diễn tiến và các bước xử trí đau thắt lưng cấp. " + GRAPHIC),
    f"<p>Với đau lưng cấp không có dấu hiệu cờ đỏ, {US26} khuyến cáo mạnh các biện pháp tự chăm sóc:</p>",
    ul([
        "<b>Hiểu diễn tiến thường gặp</b>: đa số cải thiện dần trong vài tuần; biết dấu hiệu nào cần đi khám lại.",
        "<b>Vận động là an toàn và cần cho hồi phục</b>: tiếp tục các sinh hoạt nhẹ nhàng thường ngày như đi bộ, việc nhà nhẹ, "
        "điều chỉnh mức độ theo cơn đau. Không cần nằm bất động; nằm nghỉ nhiều ngày làm cơ yếu đi, cứng khớp và chậm hồi phục.",
        "<b>Chườm ấm</b> vùng lưng bằng túi chườm hoặc khăn ấm. Tránh để quá nóng gây bỏng, nhất là ở người đái tháo đường hoặc giảm cảm giác da.",
        "<b>Thuốc kháng viêm không steroid</b> (NSAID) như ibuprofen, naproxen: một đợt ngắn với liều như thuốc không kê đơn, "
        "nếu an toàn với bạn (xem mục 7).",
    ]),
    "<p>NICE cũng khuyên duy trì sinh hoạt bình thường và <b>đi làm trở lại sớm</b> khi có thể. Công việc có thể điều chỉnh tạm thời "
    "như giảm mang vác, xen kẽ đứng và ngồi. Nếu phải ngồi nhiều, hãy đứng dậy đi lại thường xuyên.</p>",
    box("warn", "Những việc nên tránh",
        ul([
            "Tự dùng thuốc không rõ thành phần, thuốc “gia truyền”, thuốc tiêm giảm đau: có thể chứa corticoid, "
            "gây loãng xương, tăng đường huyết, xuất huyết tiêu hóa.",
            "Để người không có chuyên môn bẻ, nắn cột sống.",
            "Nằm bất động nhiều ngày, hoặc sợ hãi tránh mọi cử động.",
        ])),

    h2(6, "dieu-tri-khi-chua-do", "Sau 1–2 tuần chưa đỡ: tập luyện, vật lý trị liệu và các phương pháp khác"),
    f"<p>Nếu cơn đau không giảm hoặc nặng hơn sau 1–2 tuần tự chăm sóc, {US26} khuyên bác sĩ đề xuất thêm một hoặc nhiều lựa chọn "
    "(không theo thứ tự ưu tiên): tối ưu thuốc kháng viêm, thuốc giãn cơ, vật lý trị liệu dựa trên tập luyện, nắn chỉnh và di động cột sống, châm cứu. "
    "Với người có nguy cơ đau kéo dài, nên cân nhắc <b>vật lý trị liệu có lồng ghép yếu tố tâm lý</b>, giúp giảm nỗi sợ vận động và lo âu về cơn đau.</p>",
    "<p>NICE khuyên cân nhắc <b>chương trình tập luyện theo nhóm</b>: tập sức mạnh, tập aerobic, tập thân – tâm (như yoga, pilates) hoặc phối hợp, "
    "chọn theo nhu cầu và khả năng của từng người. Nắn chỉnh, di động khớp hay xoa bóp <b>chỉ nên là một phần của gói điều trị có tập luyện</b>, "
    "không dùng đơn độc.</p>",
    fig("dl-nen-khong-nen.svg", "Bảng các việc nên và không nên làm khi đau thắt lưng",
        "Nên và không nên khi đau thắt lưng, tổng hợp từ NICE NG59, WHO 2023 và hướng dẫn Hoa Kỳ 2026. " + GRAPHIC),
    "<p>Bảng dưới đây so sánh ba hướng dẫn. Lưu ý: hướng dẫn Hoa Kỳ 2026 dành cho đau cấp (dưới 6 tuần), "
    "WHO 2023 dành cho đau mạn (trên 3 tháng), còn NICE áp dụng cho cả hai. Dấu “–” nghĩa là hướng dẫn không đề cập trong phần khuyến cáo chính.</p>",
    table(["Biện pháp", "NICE NG59 (2016–2026)", "WHO 2023 (đau mạn)", "Hoa Kỳ 2026 (đau cấp)"], [
        ["Tập luyện", "Cân nhắc tập theo nhóm", "Có thể dùng", "Một lựa chọn khi chưa đỡ sau 1–2 tuần"],
        ["Nắn chỉnh, di động cột sống", "Chỉ khi kèm tập luyện", "Có thể dùng", "Một lựa chọn khi chưa đỡ sau 1–2 tuần"],
        ["Xoa bóp", "Chỉ khi kèm tập luyện", "Có thể dùng", "–"],
        ["Châm cứu", "<b>Không khuyến cáo</b>", "Có thể dùng", "Một lựa chọn khi chưa đỡ sau 1–2 tuần"],
        ["Chườm ấm", "–", "–", "Cân nhắc ngay từ đầu"],
        ["Liệu pháp tâm lý", "Khuyến cáo cũ đã gỡ (7/2026)", "Có thể dùng", "Vật lý trị liệu có yếu tố tâm lý cho người nguy cơ đau kéo dài"],
        ["Đai, nẹp lưng; kéo giãn", "Không khuyến cáo", "Không khuyến cáo", "–"],
        ["Máy TENS, siêu âm trị liệu", "Không khuyến cáo", "Không khuyến cáo", "–"],
    ]),
    box("info", "Vì sao các hướng dẫn khác nhau về châm cứu?",
        "<p>NICE giữ khuyến cáo không dùng châm cứu từ năm 2016 và không thay đổi ở bản cập nhật 2026. "
        "WHO 2023 và hướng dẫn Hoa Kỳ 2026, dựa trên các tổng quan bằng chứng mới hơn, cho phép cân nhắc. "
        "Khi các hướng dẫn uy tín chưa thống nhất, nghĩa là bằng chứng còn chưa thật chắc chắn. Nếu muốn thử châm cứu, hãy trao đổi với bác sĩ, "
        "chọn cơ sở được cấp phép, dùng kim vô khuẩn dùng một lần và kết hợp với tập luyện.</p>"),

    h2(7, "thuoc-giam-dau", "Thuốc giảm đau: dùng thế nào cho an toàn?"),
    "<p>Thuốc chỉ là một phần của điều trị, giúp bạn đủ dễ chịu để vận động và tập luyện. "
    "Mọi hướng dẫn đều đặt các biện pháp không dùng thuốc làm nền tảng.</p>",
    table(["Nhóm thuốc", "Khuyến cáo", "Lưu ý"], [
        ["<b>Thuốc kháng viêm không steroid</b> (NSAID) dạng uống", "Có thể dùng đợt ngắn, liều thấp nhất có hiệu quả (NICE, WHO, Hoa Kỳ 2026)",
         "Thận trọng ở người cao tuổi, có bệnh dạ dày, thận, tim mạch, tăng huyết áp, đang dùng thuốc chống đông. Bác sĩ có thể kê thêm thuốc bảo vệ dạ dày"],
        ["<b>Paracetamol</b>", "NICE không khuyến cáo dùng đơn độc cho đau lưng; WHO chưa đủ bằng chứng để khuyến cáo cho đau mạn",
         "Hiệu quả với đau lưng rất hạn chế. Không dùng quá liều vì hại gan"],
        ["<b>Thuốc giãn cơ</b>", "Hoa Kỳ 2026: có thể dùng khi đau cấp chưa đỡ sau 1–2 tuần. WHO: không khuyến cáo cho đau mạn",
         "Gây buồn ngủ, chóng mặt; tránh lái xe, tránh rượu bia"],
        ["<b>Opioid</b> (như tramadol, codein, oxycodone)", "Không dùng thường quy cho đau cấp; không dùng cho đau mạn (NICE, WHO). "
         "Hoa Kỳ 2026: chỉ một đợt ngắn, loại tác dụng ngắn, cho người được chọn lọc",
         "Táo bón, buồn ngủ, té ngã, nguy cơ lệ thuộc thuốc"],
        ["<b>Gabapentin, pregabalin</b> và thuốc chống động kinh khác", "NICE: không dùng cho đau lưng và đau thần kinh tọa. WHO: không khuyến cáo cho đau mạn",
         "Không có lợi ích rõ ràng, lại có tác hại như chóng mặt, buồn ngủ, lệ thuộc"],
        ["<b>Thuốc chống trầm cảm</b> (SSRI, SNRI, ba vòng)", "NICE: không dùng để điều trị đau lưng. WHO: không khuyến cáo SNRI, ba vòng cho đau mạn",
         "Nếu có trầm cảm, lo âu đi kèm, bác sĩ điều trị riêng theo hướng dẫn tương ứng"],
        ["<b>Corticoid uống</b>", "NICE: không dùng cho đau thần kinh tọa. WHO: không khuyến cáo cho đau mạn. "
         "Hoa Kỳ 2026: có thể cân nhắc khi có tổn thương rễ thần kinh",
         "Không tự mua. Dùng kéo dài gây loãng xương, tăng đường huyết, xuất huyết tiêu hóa"],
    ]),
    "<p>Hai thử nghiệm ngẫu nhiên có đối chứng giả dược giải thích vì sao các hướng dẫn thận trọng với thuốc. "
    "Trong thử nghiệm OPAL (Lancet, 2023), opioid <b>không giảm đau tốt hơn giả dược</b> ở người đau lưng và đau cổ cấp. "
    "Trong thử nghiệm của Mathieson và cộng sự (NEJM, 2017), pregabalin <b>không làm giảm đau chân</b> do thần kinh tọa so với giả dược, "
    "nhưng gây nhiều tác dụng phụ hơn.</p>",

    h2(8, "tiem-hay-mo", "Thoát vị đĩa đệm, đau thần kinh tọa: khi nào tiêm, khi nào mổ?"),
    "<p>Nhiều người nghĩ thoát vị đĩa đệm là phải mổ. Thực tế, đau thần kinh tọa do thoát vị đĩa đệm thường cải thiện dần "
    "trong vài tuần đến vài tháng với điều trị không phẫu thuật; khối thoát vị có thể nhỏ lại theo thời gian.</p>",
    "<p>Thử nghiệm của Peul và cộng sự (NEJM, 2007) ở người đau thần kinh tọa nặng kéo dài 6–12 tuần cho thấy: mổ sớm giúp "
    "<b>hết đau chân nhanh hơn</b>, nhưng sau 1 năm, kết quả của nhóm mổ sớm và nhóm điều trị bảo tồn kéo dài (chỉ mổ khi cần) là "
    "<b>tương đương</b>. Vì vậy, với đa số người không có dấu hiệu nguy hiểm, quyết định mổ là lựa chọn cùng bàn bạc giữa người bệnh và bác sĩ, "
    "dựa trên mức đau, mức ảnh hưởng tới cuộc sống và mong muốn của người bệnh.</p>",
    "<p>Khuyến cáo của NICE về các thủ thuật và phẫu thuật:</p>",
    ul([
        f"<b>Tiêm ngoài màng cứng</b> (thuốc tê kèm corticoid): cân nhắc cho đau thần kinh tọa <b>cấp và nặng</b>; {US26} cũng cho phép "
        "cân nhắc khi có tổn thương rễ thần kinh. Không tiêm ngoài màng cứng cho đau cách hồi thần kinh do hẹp ống sống trung tâm.",
        "<b>Không tiêm thuốc vào cột sống khi chỉ đau lưng đơn thuần</b>, không có đau thần kinh tọa.",
        "<b>Phẫu thuật giải ép</b> (lấy khối thoát vị, giải phóng rễ thần kinh): cân nhắc khi điều trị không phẫu thuật không cải thiện được đau "
        "hoặc chức năng, và hình ảnh MRI phù hợp với triệu chứng. Chỉ số khối cơ thể, hút thuốc hay căng thẳng tâm lý "
        "không nên là lý do để không giới thiệu người bệnh đi khám phẫu thuật.",
        "<b>Đốt sóng cao tần nhánh thần kinh khớp</b>: có thể cân nhắc cho đau lưng mạn khu trú mức độ vừa – nặng khi điều trị không phẫu thuật thất bại, "
        "và chỉ thực hiện sau khi tiêm phong bế chẩn đoán cho kết quả dương tính.",
        "<b>Hàn xương (làm cứng) cột sống</b> để điều trị đau lưng: không khuyến cáo, trừ khi trong thử nghiệm lâm sàng ngẫu nhiên. "
        "<b>Thay đĩa đệm nhân tạo</b>: không khuyến cáo.",
    ]),

    h2(9, "dau-lung-man", "Đau lưng kéo dài trên 3 tháng"),
    "<p>Khi cơn đau kéo dài trên 3 tháng, NICE gọi là đau thắt lưng mạn tính; WHO dùng khái niệm "
    "<b>đau thắt lưng mạn tính nguyên phát</b> khi cơn đau không do một bệnh cụ thể. Mục tiêu lúc này là "
    "<b>giảm ảnh hưởng của cơn đau lên cuộc sống</b>: đi lại, làm việc, giấc ngủ, tâm trạng, chứ không chỉ là hết đau hoàn toàn.</p>",
    "<p>WHO 2023 đánh giá 37 biện pháp. Các biện pháp <b>có thể dùng</b> (khuyến cáo có điều kiện, cân nhắc theo từng người):</p>",
    ul([
        "Giáo dục có cấu trúc về bản chất của đau lưng và cách tự quản lý.",
        "Chương trình tập luyện có cấu trúc.",
        "Nắn chỉnh cột sống, xoa bóp, châm kim hoặc châm cứu.",
        "Liệu pháp tâm lý: liệu pháp nhận thức – hành vi, liệu pháp hành vi.",
        "Thuốc kháng viêm không steroid (cân nhắc kỹ nguy cơ); thuốc bôi chứa chiết xuất ớt.",
        "Chăm sóc phối hợp nhiều chuyên ngành theo mô hình sinh học – tâm lý – xã hội.",
        "Dụng cụ hỗ trợ di chuyển phù hợp (như nạng, xe lăn) khi cần, dựa trên đánh giá từng người.",
    ]),
    "<p>WHO khuyến cáo <b>không dùng</b> cho đau thắt lưng mạn: kéo giãn, siêu âm trị liệu, TENS, đai và nẹp lưng; opioid, "
    "thuốc chống trầm cảm nhóm SNRI và ba vòng, thuốc chống co giật, thuốc giãn cơ, corticoid, tiêm thuốc tê; "
    "một số thảo dược (móng quỷ, vỏ liễu trắng); dùng thuốc giảm cân để điều trị đau lưng. NICE cũng khuyên không dùng opioid và thuốc chống trầm cảm cho đau lưng mạn.</p>",
    box("info", "Đang dùng opioid, gabapentin, pregabalin hoặc thuốc an thần lâu ngày?",
        "<p>Đừng tự ngưng đột ngột. NICE khuyên bác sĩ giải thích nguy cơ nếu tiếp tục dùng và cùng người bệnh lập kế hoạch giảm liều từ từ, "
        "vì ngưng đột ngột có thể gây triệu chứng cai thuốc.</p>"),

    h2(10, "phong-ngua", "Phòng ngừa tái phát"),
    "<p>Đau thắt lưng hay tái phát. Bằng chứng tốt nhất hiện nay cho phòng ngừa là <b>tập luyện đều đặn</b>, có thể kèm giáo dục sức khỏe "
    "(Foster và cộng sự, Lancet 2018). Đai lưng và miếng lót giày không giúp phòng ngừa.</p>",
    ul([
        "Vận động hằng ngày: đi bộ, bơi, đạp xe; tập tăng sức mạnh cơ lưng, cơ bụng, cơ mông.",
        "Giữ cân nặng hợp lý; bỏ thuốc lá.",
        "Khi mang vác: giữ vật sát người, tránh vừa cúi vừa xoay người.",
        "Ngồi làm việc lâu: thay đổi tư thế, đứng dậy đi lại thường xuyên.",
        "Ngủ đủ giấc, quản lý căng thẳng.",
    ]),

    h2(11, "bac-si-gia-dinh", "Bác sĩ gia đình đồng hành cùng bạn thế nào?"),
    "<p>Phần lớn người đau lưng được chăm sóc tốt tại phòng khám bác sĩ gia đình. Tại đây, bác sĩ:</p>",
    ul([
        "Hỏi bệnh, khám thần kinh để tìm dấu hiệu cờ đỏ và phân biệt đau lưng không đặc hiệu với đau rễ thần kinh.",
        "Đánh giá nguy cơ đau kéo dài bằng công cụ như STarT Back (NICE khuyên cân nhắc ở lần khám đầu của mỗi đợt đau). "
        "Người nguy cơ thấp cần được trấn an và hướng dẫn tự chăm sóc; người nguy cơ cao cần chương trình tập luyện, vật lý trị liệu tích cực hơn.",
        "Kê thuốc an toàn, có xem xét bệnh nền và các thuốc đang dùng.",
        "Hướng dẫn tập luyện, phối hợp với kỹ thuật viên vật lý trị liệu, hỗ trợ quay lại làm việc.",
        "Theo dõi diễn tiến và chuyển khám chuyên khoa đúng lúc.",
    ]),
    table(["Mức độ", "Tình huống", "Hướng chuyển"], [
        ["<b>Cấp cứu ngay</b>", "Dấu hiệu chùm đuôi ngựa; yếu chân tăng nhanh; đau dữ dội sau chấn thương mạnh", "Khoa cấp cứu, chuyên khoa cột sống"],
        ["<b>Khám sớm</b>", "Nghi ung thư, nhiễm trùng, gãy xẹp đốt sống, bệnh lý viêm cột sống", "Chuyên khoa phù hợp: cơ xương khớp, chấn thương chỉnh hình, ung bướu…"],
        ["<b>Khám theo hẹn</b>", "Đau thần kinh tọa không cải thiện dù điều trị bảo tồn; đau lưng mạn ảnh hưởng nhiều tới sinh hoạt",
         "Chuyên khoa cột sống, phục hồi chức năng, phòng khám đau"],
    ]),
    f'<p>Nếu bạn vừa đau lưng vừa đau khớp gối, có thể đọc thêm bài <a href="{URL_GOI}">Thoái hóa khớp gối</a>.</p>',
    h3("hoi-bac-si-dl", "Câu hỏi nên hỏi bác sĩ"),
    ul([
        "Đau lưng của tôi có dấu hiệu nào đáng lo không?",
        "Tôi có cần chụp phim không? Nếu chưa cần thì khi nào cần?",
        "Tôi nên tập những bài nào, tập bao lâu thì thấy hiệu quả?",
        "Thuốc giảm đau này dùng trong bao lâu? Có ảnh hưởng dạ dày, thận không?",
        "Khi nào tôi có thể đi làm, chơi thể thao trở lại?",
        "Dấu hiệu nào cần quay lại khám ngay?",
    ]),
    box("danger", "Đi cấp cứu ngay nếu đau lưng kèm:",
        ul([
            "Tê bì vùng hậu môn, bộ phận sinh dục, mặt trong đùi (vùng “yên ngựa”).",
            "Bí tiểu, tiểu không tự chủ hoặc mất tự chủ đại tiện.",
            "Yếu chân tăng nhanh, tê yếu cả hai chân, đột ngột đi lại khó khăn.",
            "Đau lưng sau chấn thương mạnh như ngã cao, tai nạn giao thông.",
            "Đau lưng hoặc đau bụng dữ dội đột ngột kèm vã mồ hôi, choáng váng, ngất.",
        ]) + DANGER),
])

DL_FAQ = [
    ("Đau lưng có cần chụp MRI ngay không?",
     "Đa số không. Nếu đau dưới 6 tuần, không do chấn thương và không có dấu hiệu cảnh báo, các hướng dẫn khuyên không chụp thường quy. "
     "Hình ảnh thoái hóa, phình đĩa đệm rất thường gặp cả ở người không đau, nên chụp sớm dễ gây lo lắng mà không giúp khỏi nhanh hơn. "
     "Bác sĩ sẽ chỉ định chụp khi có dấu hiệu cờ đỏ, khi đau kéo dài trên 4–6 tuần hoặc nặng dần, hoặc khi cần lập kế hoạch tiêm, mổ."),
    ("Thoát vị đĩa đệm có tự khỏi không?",
     "Nhiều trường hợp cải thiện dần trong vài tuần đến vài tháng với điều trị không phẫu thuật và tập luyện; khối thoát vị có thể nhỏ lại theo thời gian. "
     "Phẫu thuật được cân nhắc khi điều trị bảo tồn không hiệu quả và hình ảnh phù hợp với triệu chứng, "
     "hoặc khi có dấu hiệu nguy hiểm như hội chứng chùm đuôi ngựa, yếu chân tăng nhanh."),
    ("Bị đau lưng nên nằm nghỉ hay vận động?",
     "Nên tiếp tục vận động nhẹ nhàng và sinh hoạt gần như bình thường, điều chỉnh theo mức đau. Vận động là an toàn và giúp hồi phục; "
     "nằm nghỉ nhiều ngày làm cơ yếu đi và chậm khỏi. Có thể nghỉ ngắn khi đau nhiều, nhưng không nên nằm bất động."),
    ("Có nên đeo đai lưng không?",
     "NICE và WHO đều không khuyến cáo dùng đai, nẹp lưng để điều trị đau thắt lưng, và đai cũng không giúp phòng ngừa tái phát. "
     "Tập luyện để tăng sức mạnh cơ lưng, cơ bụng quan trọng hơn. Đai nẹp chỉ dùng trong một số trường hợp đặc biệt theo chỉ định chuyên khoa, "
     "như sau chấn thương hoặc phẫu thuật."),
    ("Châm cứu có chữa được đau lưng không?",
     "Các hướng dẫn chưa thống nhất. WHO 2023 (đau mạn) và hướng dẫn Hoa Kỳ 2026 (đau cấp chưa đỡ sau 1–2 tuần) cho phép cân nhắc châm cứu; "
     "NICE không khuyến cáo. Nếu muốn thử, hãy trao đổi với bác sĩ, chọn cơ sở được cấp phép, dùng kim vô khuẩn dùng một lần và kết hợp với tập luyện."),
    ("Thuốc giảm đau nào dùng được khi đau lưng?",
     "Thuốc kháng viêm không steroid như ibuprofen, naproxen có thể dùng đợt ngắn, liều thấp nhất có hiệu quả nếu bạn không có chống chỉ định "
     "như bệnh dạ dày, thận, tim mạch hay đang dùng thuốc chống đông. Paracetamol đơn độc ít hiệu quả với đau lưng. "
     "Không tự dùng opioid, gabapentin, pregabalin, corticoid. Tránh thuốc không rõ thành phần vì có thể chứa corticoid gây hại."),
    ("Bao lâu thì tôi có thể đi làm trở lại?",
     "Nên trở lại làm việc sớm khi có thể, kể cả khi còn đau nhẹ; công việc có thể điều chỉnh tạm thời như giảm mang vác, xen kẽ đứng và ngồi. "
     "Nếu công việc nặng nhọc, hãy trao đổi với bác sĩ để có kế hoạch quay lại từng bước."),
]

DL_REF = [
    nice("ng59", "Low back pain and sciatica in over 16s: assessment and management, updated 2026"),
    ref("Skelly AC, Kansagara D, Oswald J, Chou R, Alford DP, et al. Assessment and treatment of acute low back pain: "
        "a multidisciplinary clinical practice guideline. Pain Med. 2026.", "10.1093/pm/pnag110"),
    ref("World Health Organization. WHO guideline for non-surgical management of chronic primary low back pain in adults "
        "in primary and community care settings. Geneva: WHO; 2023.", url="https://www.who.int/publications/i/item/9789240081789"),
    ref("Finucane LM, Downie A, Mercer C, et al. International Framework for Red Flags for Potential Serious Spinal Pathologies. "
        "J Orthop Sports Phys Ther. 2020;50(7):350-372.", "10.2519/jospt.2020.9971"),
    ref("Brinjikji W, Luetmer P, Comstock B, et al. Systematic literature review of imaging features of spinal degeneration "
        "in asymptomatic populations. AJNR Am J Neuroradiol. 2015;36(4):811-816.", "10.3174/ajnr.A4173"),
    ref("Hartvigsen J, Hancock MJ, Kongsted A, et al. What low back pain is and why we need to pay attention. "
        "Lancet. 2018;391(10137):2356-2367.", "10.1016/S0140-6736(18)30480-X"),
    ref("Foster NE, Anema JR, Cherkin D, et al. Prevention and treatment of low back pain: evidence, challenges, and promising directions. "
        "Lancet. 2018;391(10137):2368-2383.", "10.1016/S0140-6736(18)30489-6"),
    ref("Jones CMP, Day RO, Koes BW, et al. Opioid analgesia for acute low back pain and neck pain (the OPAL trial): "
        "a randomised placebo-controlled trial. Lancet. 2023;402(10398):304-312.", "10.1016/S0140-6736(23)00404-X"),
    ref("Mathieson S, Maher CG, McLachlan AJ, et al. Trial of pregabalin for acute and chronic sciatica. "
        "N Engl J Med. 2017;376(12):1111-1120.", "10.1056/NEJMoa1614292"),
    ref("Peul WC, van Houwelingen HC, van den Hout WB, et al. Surgery versus prolonged conservative treatment for sciatica. "
        "N Engl J Med. 2007;356(22):2245-2256.", "10.1056/NEJMoa064039"),
]

# ================================================================ 2. GÚT
GUT = "".join([
    "<p>Gút (gout, thống phong) là bệnh viêm khớp do <b>tinh thể urat</b> lắng đọng trong khớp và mô quanh khớp, "
    "hậu quả của tình trạng acid uric máu tăng cao kéo dài. Đây là thể viêm khớp do viêm thường gặp nhất ở người trưởng thành. "
    "Cơn gút điển hình đến rất nhanh, thường trong một đêm: khớp ngón chân cái sưng, nóng, đỏ và đau dữ dội, "
    "đến mức chạm nhẹ tấm chăn cũng đau.</p>",
    "<p>Gút là bệnh mạn tính, nhưng cũng là một trong số ít bệnh khớp có thể <b>kiểm soát triệt để</b>: khi acid uric được hạ xuống "
    "dưới mức mục tiêu đủ lâu, tinh thể urat tan dần, cơn gút thưa dần rồi hết, hạt tophi nhỏ lại. Bài viết giúp bạn hiểu cách xử trí cơn cấp, "
    "ai cần thuốc hạ acid uric, lộ trình điều trị theo mục tiêu và cách ăn uống đúng, theo hướng dẫn NICE NG219 của Anh, "
    "hướng dẫn 2020 của Hội Thấp khớp học Hoa Kỳ (ACR) và hướng dẫn KDIGO 2024 cho người bệnh thận mạn.</p>",
    box("info", "Những điểm then chốt trong các hướng dẫn hiện hành",
        ul([
            "<b>Hạ acid uric theo mục tiêu</b>: bắt đầu liều thấp, xét nghiệm acid uric hằng tháng, tăng liều đến khi acid uric dưới "
            "360 µmol/L (6 mg/dL); dưới 300 µmol/L (5 mg/dL) nếu có hạt tophi hoặc vẫn còn cơn (NICE, ACR).",
            "<b>Allopurinol</b> là thuốc đầu tay theo ACR, kể cả ở người bệnh thận mạn mức độ vừa – nặng. NICE cho chọn allopurinol hoặc febuxostat, "
            "ưu tiên allopurinol nếu có bệnh tim mạch lớn.",
            "Dùng kèm <b>thuốc phòng cơn ít nhất 3–6 tháng</b> khi bắt đầu thuốc hạ acid uric (ACR, khuyến cáo mạnh).",
            "Người gốc Đông Nam Á nên được cân nhắc <b>xét nghiệm gen HLA-B*58:01</b> trước khi dùng allopurinol, "
            "để giảm nguy cơ dị ứng thuốc nặng (ACR).",
            "<b>KDIGO 2024</b>: ở người bệnh thận mạn, cân nhắc thuốc hạ acid uric ngay sau cơn gút đầu tiên; nhưng <b>không</b> dùng thuốc hạ acid uric "
            "chỉ để làm chậm bệnh thận khi tăng acid uric không triệu chứng.",
        ])),

    h2(1, "gut-la-gi", "Acid uric, tinh thể urat và bệnh gút"),
    "<p>Acid uric là chất thải sinh ra khi cơ thể phân hủy purin, một thành phần có trong tế bào của chính cơ thể và trong thức ăn. "
    "Phần lớn acid uric được thải qua thận. Khi acid uric máu vượt quá khoảng 405 µmol/L (6,8 mg/dL), urat dễ kết tinh thành "
    "những tinh thể hình kim trong khớp, gân và mô dưới da. Hệ miễn dịch phản ứng với các tinh thể này, gây ra cơn viêm dữ dội, tức là cơn gút.</p>",
    "<p>Tăng acid uric máu khá thường gặp, nhưng <b>phần lớn người tăng acid uric không bao giờ bị gút</b>. Ở người bị gút, bệnh thường tiến triển qua các giai đoạn:</p>",
    ul([
        "<b>Tăng acid uric không triệu chứng</b>: chỉ phát hiện qua xét nghiệm máu.",
        "<b>Cơn gút cấp</b>: khớp sưng, nóng, đỏ, đau dữ dội, thường tự lui sau 1–2 tuần.",
        "<b>Giai đoạn giữa các cơn</b>: khớp trở lại bình thường, nhưng tinh thể vẫn còn và tiếp tục tích tụ nếu acid uric còn cao.",
        "<b>Gút mạn</b>: cơn dày hơn, kéo dài hơn, nhiều khớp; xuất hiện <b>hạt tophi</b> (cục urat dưới da ở ngón chân, ngón tay, khuỷu, vành tai), "
        "viêm khớp mạn và hủy khớp.",
    ]),
    "<p>NICE nhấn mạnh: nếu không điều trị, bệnh sẽ tiến triển, vì acid uric cao liên tục tạo ra tinh thể mới. "
    "Các yếu tố làm tăng nguy cơ gút gồm: di truyền, nam giới, tuổi cao (phụ nữ thường sau mãn kinh), thừa cân, béo phì, "
    "uống nhiều rượu bia, ăn nhiều nội tạng, thịt đỏ, hải sản, đồ uống nhiều đường fructose, bệnh thận mạn, tăng huyết áp "
    "và một số thuốc như thuốc lợi tiểu. Gút cũng hay đi kèm đái tháo đường và bệnh tim mạch.</p>",

    h2(2, "trieu-chung-chan-doan", "Nhận biết cơn gút và chẩn đoán"),
    "<p>Theo NICE, nghĩ tới gút khi:</p>",
    ul([
        "Một hoặc cả hai khớp ngón chân cái đột ngột đau dữ dội (thường chỉ qua một đêm), kèm sưng, nóng, đỏ.",
        "Có hạt tophi.",
        "Các khớp khác như mu bàn chân, cổ chân, gối, bàn tay, cổ tay, khuỷu đột ngột đau, sưng, đỏ.",
    ]),
    "<p>Cơn gút thường đau nhất trong khoảng một ngày đầu rồi lui dần sau 1–2 tuần. Cơn hay khởi phát sau bữa ăn nhiều thịt, hải sản, rượu bia, "
    "khi mất nước, ốm sốt, sau phẫu thuật, hoặc trong những tháng đầu dùng thuốc hạ acid uric.</p>",
    "<p>Để chẩn đoán, bác sĩ hỏi bệnh, khám khớp và cho làm xét nghiệm:</p>",
    table(["Xét nghiệm", "Ý nghĩa"], [
        ["<b>Acid uric máu</b>", "Từ 360 µmol/L (6 mg/dL) trở lên ủng hộ chẩn đoán. Trong cơn gút, acid uric có thể giảm tạm thời: "
         "nếu kết quả thấp mà vẫn nghi gút, NICE khuyên đo lại ít nhất 2 tuần sau khi hết cơn"],
        ["<b>Chọc hút dịch khớp</b>, soi tìm tinh thể urat", "Cách chẩn đoán chắc chắn nhất; làm khi chẩn đoán chưa rõ, nhất là khi cần loại trừ nhiễm trùng khớp"],
        ["<b>X-quang, siêu âm hoặc chụp CT năng lượng kép</b>", "Khi không chọc hút được hoặc chẩn đoán vẫn chưa rõ; giúp thấy tinh thể, hạt tophi và tổn thương khớp"],
        ["<b>Chức năng thận, đường huyết, mỡ máu, huyết áp</b>", "Đánh giá bệnh đi kèm và chọn thuốc phù hợp"],
    ]),
    box("warn", "Không phải khớp sưng đỏ nào cũng là gút",
        "<p>Nhiễm trùng khớp có biểu hiện rất giống gút nhưng có thể phá hủy khớp nhanh chóng. Nếu khớp sưng, nóng, đỏ kèm <b>sốt, rét run, mệt lả</b>, "
        "hãy đi khám ngay; NICE khuyên chuyển ngay theo quy trình cấp cứu khi nghi nhiễm trùng khớp. Bác sĩ cũng cần phân biệt gút với "
        "bệnh lắng đọng tinh thể canxi pyrophosphat (giả gút) và các bệnh viêm khớp khác.</p>"),

    h2(3, "xu-tri-con-cap", "Xử trí khi lên cơn gút cấp"),
    fig("gut-con-cap.svg", "Bốn bước xử trí khi lên cơn gút cấp",
        "Xử trí cơn gút cấp theo NICE NG219 và ACR 2020. " + GRAPHIC),
    "<p>Mục tiêu là cắt cơn viêm càng sớm càng tốt. NICE và ACR đều khuyến cáo một trong ba nhóm thuốc sau; bác sĩ chọn tùy bệnh đi kèm, "
    "các thuốc đang dùng và mong muốn của người bệnh:</p>",
    table(["Thuốc", "Cách dùng", "Lưu ý"], [
        ["<b>Colchicine</b>", "ACR khuyến cáo mạnh dùng <b>liều thấp</b> thay vì liều cao vì hiệu quả tương đương, ít tác dụng phụ hơn. Liều cụ thể theo đơn bác sĩ",
         "Hay gây tiêu chảy, buồn nôn. Tương tác với một số thuốc (như clarithromycin, một số thuốc kháng nấm); cần giảm liều khi có bệnh thận, bệnh gan"],
        ["<b>Thuốc kháng viêm không steroid</b> (NSAID) như naproxen, ibuprofen", "Dùng ngắn ngày trong cơn; NICE khuyên cân nhắc dùng kèm thuốc bảo vệ dạ dày",
         "Thận trọng hoặc tránh khi có bệnh thận mạn, suy tim, loét dạ dày, đang dùng thuốc chống đông"],
        ["<b>Corticoid</b>", "Uống ngắn ngày; tiêm vào khớp hoặc tiêm bắp khi không dùng được hai nhóm thuốc trên",
         "Có thể làm tăng đường huyết, huyết áp tạm thời; không tự mua dùng kéo dài"],
    ]),
    "<p>Với người bệnh thận mạn, KDIGO 2024 ưu tiên colchicine liều thấp hoặc corticoid (tiêm khớp hoặc uống) hơn thuốc kháng viêm không steroid. "
    "Khi các thuốc trên đều không dùng được, bác sĩ chuyên khoa thấp khớp có thể cân nhắc thuốc ức chế interleukin-1.</p>",
    "<p><b>Biện pháp hỗ trợ</b>: chườm lạnh bằng túi đá bọc khăn mỏng lên khớp đau và để khớp được nghỉ ngơi; NICE và ACR đều ghi nhận "
    "chườm lạnh giúp giảm đau khi dùng kèm thuốc. Nếu đang dùng allopurinol hoặc febuxostat, <b>đừng tự ngưng thuốc</b> khi lên cơn mà hãy hỏi bác sĩ; "
    "thuốc hạ acid uric là điều trị lâu dài.</p>",

    h2(4, "ai-can-thuoc", "Ai cần dùng thuốc hạ acid uric lâu dài?"),
    "<p>Thuốc hạ acid uric không làm dịu cơn gút đang diễn ra, mà giúp <b>ngăn cơn mới</b> bằng cách hòa tan dần tinh thể urat. "
    "NICE khuyên bàn bạc lựa chọn này với mọi người bệnh gút, kể cả sau cơn đầu tiên.</p>",
    table(["Tình huống", "Khuyến cáo"], [
        ["Có hạt tophi, tổn thương khớp do gút trên phim, hoặc từ 2 cơn mỗi năm trở lên", "<b>Nên dùng</b> (ACR: khuyến cáo mạnh; NICE: nên dùng khi có hạt tophi, hoặc cơn nhiều, gây phiền toái)"],
        ["Viêm khớp gút mạn; đang dùng thuốc lợi tiểu; bệnh thận mạn giai đoạn 3–5", "<b>Nên dùng</b> (NICE)"],
        ["Đã có hơn 1 cơn nhưng dưới 2 cơn mỗi năm", "Có thể dùng (ACR, khuyến cáo có điều kiện)"],
        ["Mới bị cơn đầu tiên", "Bàn bạc với bác sĩ. ACR: thường chưa cần, trừ khi có bệnh thận mạn từ giai đoạn 3, acid uric trên 535 µmol/L (9 mg/dL) "
         "hoặc sỏi tiết niệu. KDIGO: cân nhắc ở người bệnh thận mạn"],
        ["Tăng acid uric nhưng chưa từng lên cơn gút, không có hạt tophi", "Thường <b>không</b> dùng thuốc (ACR); KDIGO không khuyên dùng chỉ để làm chậm bệnh thận"],
    ]),
    "<p>Thuốc hạ acid uric thường được <b>dùng lâu dài, có khi suốt đời</b>, kể cả khi đã đạt mục tiêu và không còn cơn. "
    "Ngưng thuốc làm acid uric tăng trở lại, tinh thể tái hình thành và cơn gút quay lại.</p>",
    "<p><b>Thời điểm bắt đầu</b>: NICE khuyên bắt đầu ít nhất 2–4 tuần sau khi cơn đã dịu; nếu cơn xảy ra thường xuyên, có thể bắt đầu ngay trong cơn. "
    "ACR cũng cho phép bắt đầu trong cơn khi đã có chỉ định.</p>",

    h2(5, "dieu-tri-theo-muc-tieu", "Điều trị theo mục tiêu: acid uric bao nhiêu là đạt?"),
    fig("gut-muc-tieu.svg", "Các mức acid uric máu và mục tiêu điều trị bệnh gút",
        "Mục tiêu acid uric máu theo NICE NG219 và ACR 2020. " + GRAPHIC),
    "<p>Cả NICE và ACR đều khuyến cáo chiến lược <b>điều trị theo mục tiêu</b>: không dùng một liều cố định cho mọi người, "
    "mà điều chỉnh liều đến khi acid uric máu đạt mức cần thiết.</p>",
    ul([
        "<b>Mục tiêu chung</b>: acid uric dưới 360 µmol/L (6 mg/dL).",
        "<b>Mục tiêu thấp hơn</b>, dưới 300 µmol/L (5 mg/dL): khi có hạt tophi, viêm khớp gút mạn, hoặc vẫn còn cơn thường xuyên "
        "dù acid uric đã dưới 360 µmol/L (NICE).",
    ]),
    fig("gut-lo-trinh.svg", "Lộ trình bốn bước hạ acid uric theo mục tiêu",
        "Lộ trình hạ acid uric theo mục tiêu, theo NICE NG219 và ACR 2020. " + GRAPHIC),
    ul([
        "<b>Bắt đầu liều thấp</b>: allopurinol từ 100 mg/ngày trở xuống (thấp hơn nữa, ví dụ từ 50 mg/ngày trở xuống, ở người bệnh thận mạn), "
        "hoặc febuxostat từ 40 mg/ngày trở xuống (ACR). Khởi đầu thấp giúp giảm nguy cơ dị ứng nặng với allopurinol.",
        "<b>Xét nghiệm acid uric mỗi tháng</b> và tăng liều từng bước theo kết quả, nếu dung nạp tốt (NICE). Nhiều người cần allopurinol "
        "trên 300 mg/ngày mới đạt mục tiêu, kể cả người bệnh thận mạn khi được theo dõi; liều tối đa được phép tại Hoa Kỳ là 800 mg/ngày (ACR).",
        "<b>Đạt mục tiêu</b>: tiếp tục dùng thuốc; NICE khuyên kiểm tra acid uric mỗi năm một lần.",
    ]),
    box("info", "Vì sao mới uống thuốc hạ acid uric lại có thể lên cơn?",
        "<p>Khi acid uric bắt đầu giảm, tinh thể urat trong khớp tan ra và có thể kích hoạt cơn viêm. Vì vậy, ACR khuyến cáo mạnh dùng kèm "
        "<b>thuốc phòng cơn</b> (colchicine, thuốc kháng viêm không steroid hoặc prednisolon liều thấp) ít nhất <b>3–6 tháng</b> đầu, "
        "kéo dài thêm nếu vẫn còn cơn. NICE ưu tiên colchicine trong giai đoạn chỉnh liều. Nếu lên cơn trong giai đoạn này, "
        "<b>không ngưng thuốc hạ acid uric</b> trừ khi bác sĩ dặn.</p>"),

    h2(6, "thuoc-ha-acid-uric", "Allopurinol, febuxostat và các thuốc khác"),
    table(["Thuốc", "Vị trí trong điều trị", "Lưu ý an toàn"], [
        ["<b>Allopurinol</b>", "Thuốc đầu tay theo ACR, kể cả ở người bệnh thận mạn giai đoạn 3 trở lên. NICE: một trong hai thuốc đầu tay; "
         "<b>ưu tiên</b> nếu có bệnh tim mạch lớn (đã nhồi máu cơ tim, đột quỵ, đau thắt ngực không ổn định)",
         "Hiếm gặp nhưng nguy hiểm: hội chứng quá mẫn với allopurinol, hội chứng Stevens–Johnson. Nguy cơ cao hơn khi liều khởi đầu cao, có bệnh thận, "
         "mang gen HLA-B*58:01. Ngưng thuốc và đi khám ngay nếu nổi ban, sốt, loét miệng"],
        ["<b>Febuxostat</b>", "NICE: một trong hai thuốc đầu tay, hoặc thay thế khi allopurinol không đạt mục tiêu hay không dung nạp",
         "Người có bệnh tim mạch: ACR khuyên chuyển sang thuốc khác nếu được; NICE ưu tiên allopurinol"],
        ["<b>Probenecid</b> (tăng thải acid uric qua thận)", "Lựa chọn thay thế ở một số người",
         "Ở người bệnh thận mạn giai đoạn 3 trở lên, ưu tiên allopurinol hoặc febuxostat hơn probenecid (ACR, KDIGO)"],
    ]),
    box("warn", "Xét nghiệm gen HLA-B*58:01 trước khi dùng allopurinol",
        "<p>Người mang gen HLA-B*58:01 có nguy cơ cao bị dị ứng allopurinol nặng. ACR 2020 khuyên cân nhắc xét nghiệm gen này trước khi dùng allopurinol "
        "cho <b>người gốc Đông Nam Á</b> (ví dụ người Hán, người Hàn Quốc, người Thái) và người Mỹ gốc Phi, những nhóm có tỉ lệ mang gen cao hơn. "
        "Việt Nam thuộc khu vực Đông Nam Á; hãy hỏi bác sĩ về việc làm xét nghiệm này trước khi bắt đầu thuốc.</p>"),
    "<p><b>Febuxostat và tim mạch</b>: trong thử nghiệm CARES (NEJM, 2018) ở người gút có bệnh tim mạch, febuxostat không làm tăng tổng biến cố tim mạch "
    "so với allopurinol, nhưng tỉ lệ tử vong do tim mạch và tử vong chung cao hơn; ACR lưu ý kết quả khó diễn giải vì nhiều người bỏ dở nghiên cứu. "
    "Thử nghiệm FAST (Lancet, 2020) tại châu Âu sau đó không thấy febuxostat làm tăng nguy cơ tim mạch hay tử vong so với allopurinol. "
    "Vì vậy, các hướng dẫn vẫn ưu tiên allopurinol ở người có bệnh tim mạch, và việc dùng febuxostat cho nhóm này cần được bàn bạc kỹ.</p>",

    h2(7, "an-uong", "Ăn uống và lối sống: hỗ trợ, không thay thế thuốc"),
    fig("gut-an-uong.svg", "Bảng ăn uống và lối sống nên làm, nên hạn chế khi bị gút",
        "Ăn uống và lối sống khi bị gút, theo NICE NG219 và ACR 2020. " + GRAPHIC),
    "<p>Nhiều người bệnh gút kiêng khem rất khắt khe nhưng vẫn lên cơn, vì chế độ ăn chỉ hạ acid uric ở mức vừa phải. "
    "NICE nêu rõ: <b>chưa có chế độ ăn riêng nào được chứng minh</b> ngăn được cơn gút hay hạ được acid uric; người bệnh nên ăn uống lành mạnh, cân bằng. "
    "Thừa cân, béo phì và uống nhiều rượu bia có thể làm bệnh nặng hơn.</p>",
    "<p>ACR 2020 khuyến cáo (có điều kiện) cho mọi người bệnh gút:</p>",
    ul([
        "Hạn chế rượu bia.",
        "Hạn chế thức ăn nhiều purin: nội tạng động vật, thịt đỏ, một số hải sản.",
        "Hạn chế đồ uống chứa siro ngô giàu fructose như nhiều loại nước ngọt.",
        "Giảm cân nếu thừa cân, béo phì.",
        "Không cần uống bổ sung vitamin C.",
    ]),
    "<p>Rau xanh, trái cây, ngũ cốc nguyên hạt, các loại đậu và sữa ít béo vẫn nên có trong bữa ăn cân bằng; không cần kiêng tuyệt đối. "
    "Kiêng khem quá mức dễ gây thiếu chất mà không thay được thuốc ở người có chỉ định.</p>",
    box("info", "Thuốc đang dùng có thể ảnh hưởng tới acid uric",
        ul([
            "<b>Thuốc lợi tiểu thiazid</b> như hydrochlorothiazide: ACR khuyên đổi sang thuốc hạ huyết áp khác nếu được.",
            "<b>Losartan</b>: ACR khuyên ưu tiên khi chọn thuốc hạ huyết áp, nếu phù hợp.",
            "<b>Aspirin liều thấp</b> dùng để phòng bệnh tim mạch: <b>không tự ngưng</b> (ACR).",
            "Không nên thêm hoặc đổi sang fenofibrate để hạ acid uric (ACR).",
        ]) + f'<p>Xem thêm: <a href="{URL_HA}">Tăng huyết áp</a>, <a href="{URL_DTD}">Đái tháo đường type 2</a>.</p>'),

    h2(8, "bac-si-gia-dinh", "Bác sĩ gia đình theo dõi bạn thế nào? Khi nào cần chuyên khoa?"),
    "<p>Sau khi cơn gút đã dịu, NICE khuyên hẹn tái khám để:</p>",
    ul([
        "Đo acid uric máu.",
        "Giải thích về bệnh gút, cách tự xử trí và phòng cơn.",
        "Đánh giá lối sống và các bệnh đi kèm, đặc biệt là yếu tố nguy cơ tim mạch và bệnh thận mạn.",
        "Rà soát thuốc đang dùng và bàn về lợi ích, nguy cơ của điều trị hạ acid uric lâu dài.",
    ]),
    "<p>NICE khuyên cân nhắc chuyển khám chuyên khoa thấp khớp (cơ xương khớp) khi:</p>",
    ul([
        "Chẩn đoán gút chưa chắc chắn.",
        "Không dùng được, không dung nạp hoặc không hiệu quả với các thuốc điều trị.",
        "Có bệnh thận mạn giai đoạn 3b đến 5.",
        "Đã ghép tạng.",
    ]),
    h3("hoi-bac-si-gut", "Câu hỏi nên hỏi bác sĩ"),
    ul([
        "Tôi có cần dùng thuốc hạ acid uric không? Dùng trong bao lâu?",
        "Mục tiêu acid uric của tôi là bao nhiêu? Bao lâu xét nghiệm một lần?",
        "Tôi có nên xét nghiệm gen HLA-B*58:01 trước khi dùng allopurinol không?",
        "Khi lên cơn, tôi nên dùng thuốc gì, liều bao nhiêu?",
        "Các thuốc tôi đang dùng (huyết áp, lợi tiểu, aspirin) có ảnh hưởng tới bệnh gút không?",
        "Tôi có cần kiểm tra thận, đường huyết, mỡ máu không?",
    ]),
    box("danger", "Đi khám ngay nếu:",
        ul([
            "Khớp sưng, nóng, đỏ kèm sốt, rét run, mệt lả: cần loại trừ nhiễm trùng khớp.",
            "Nổi ban da, phồng rộp, loét miệng, sốt khi đang dùng allopurinol hoặc thuốc mới: có thể là dị ứng thuốc nặng.",
            "Tiêu chảy, nôn nhiều khi đang dùng colchicine.",
            "Đau quặn vùng hông lưng kèm sốt hoặc tiểu ra máu.",
        ]) + DANGER),
])

GUT_FAQ = [
    ("Acid uric cao có phải là bị gút không?",
     "Không hẳn. Phần lớn người tăng acid uric máu không bao giờ bị gút. Gút được chẩn đoán khi có cơn viêm khớp điển hình hoặc hạt tophi, kèm acid uric cao "
     "hoặc tìm thấy tinh thể urat. Tăng acid uric chưa từng lên cơn thường không cần thuốc hạ acid uric, nhưng nên kiểm tra huyết áp, chức năng thận, "
     "đường huyết, mỡ máu và điều chỉnh lối sống."),
    ("Hết đau rồi có cần uống thuốc hạ acid uric nữa không?",
     "Có, nếu bạn có chỉ định dùng thuốc. Thuốc hạ acid uric thường dùng lâu dài, có khi suốt đời, kể cả khi đã đạt mục tiêu và không còn cơn. "
     "Ngưng thuốc làm acid uric tăng lại, tinh thể tái hình thành và cơn gút quay trở lại."),
    ("Vì sao mới uống allopurinol lại lên cơn gút nhiều hơn?",
     "Khi acid uric bắt đầu giảm, tinh thể urat tan ra và có thể kích hoạt cơn viêm. Đây là lý do bác sĩ thường kê kèm thuốc phòng cơn như colchicine liều thấp "
     "trong 3–6 tháng đầu. Đừng ngưng thuốc hạ acid uric; hãy báo bác sĩ để được điều chỉnh."),
    ("Bị gút có được ăn thịt, hải sản, uống bia không?",
     "Nên hạn chế rượu bia, nội tạng, thịt đỏ, một số hải sản và nước ngọt nhiều đường, nhưng không cần kiêng tuyệt đối. NICE cho biết chưa có chế độ ăn riêng nào "
     "được chứng minh ngăn được cơn gút; ăn uống cân bằng, giữ cân nặng hợp lý là quan trọng. Ở người có chỉ định, thuốc hạ acid uric mới là điều trị chính."),
    ("Allopurinol có hại thận không?",
     "Allopurinol vẫn được dùng cho người bệnh thận mạn, với liều khởi đầu thấp hơn và tăng dần dưới sự theo dõi; ACR xem đây là thuốc đầu tay kể cả khi bệnh thận "
     "mức độ vừa – nặng. Tác dụng phụ đáng lo nhất là dị ứng nặng, hiếm gặp; hãy ngưng thuốc và đi khám ngay nếu nổi ban, sốt, loét miệng."),
    ("Colchicine uống thế nào cho an toàn?",
     "ACR khuyến cáo mạnh dùng colchicine liều thấp vì hiệu quả tương đương liều cao mà ít tác dụng phụ hơn. Uống đúng liều bác sĩ kê, không tự tăng liều khi còn đau. "
     "Báo bác sĩ các thuốc đang dùng vì colchicine tương tác với một số thuốc; ngưng thuốc và đi khám nếu tiêu chảy, nôn nhiều."),
    ("Có cần xét nghiệm gen trước khi uống allopurinol không?",
     "ACR 2020 khuyên cân nhắc xét nghiệm gen HLA-B*58:01 cho người gốc Đông Nam Á và người Mỹ gốc Phi trước khi dùng allopurinol, vì người mang gen này "
     "có nguy cơ dị ứng thuốc nặng cao hơn. Hãy hỏi bác sĩ về xét nghiệm này và nơi có thể làm."),
]

GUT_REF = [
    nice("ng219", "Gout: diagnosis and management, 2022"),
    ref("FitzGerald JD, Dalbeth N, Mikuls T, et al. 2020 American College of Rheumatology Guideline for the Management of Gout. "
        "Arthritis Care Res (Hoboken). 2020;72(6):744-760.", "10.1002/acr.24180"),
    ref("Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. KDIGO 2024 Clinical Practice Guideline for the Evaluation "
        "and Management of Chronic Kidney Disease. Kidney Int. 2024;105(4S):S117-S314.", "10.1016/j.kint.2023.10.018"),
    ref("Dalbeth N, Gosling AL, Gaffo A, Abhishek A. Gout. Lancet. 2021;397(10287):1843-1855.", "10.1016/S0140-6736(21)00569-9"),
    ref("White WB, Saag KG, Becker MA, et al. Cardiovascular Safety of Febuxostat or Allopurinol in Patients with Gout. "
        "N Engl J Med. 2018;378(13):1200-1210.", "10.1056/NEJMoa1710895"),
    ref("Mackenzie IS, Ford I, Nuki G, et al. Long-term cardiovascular safety of febuxostat compared with allopurinol in patients with gout (FAST): "
        "a multicentre, prospective, randomised, open-label, non-inferiority trial. Lancet. 2020;396(10264):1745-1757.", "10.1016/S0140-6736(20)32234-0"),
]

# ================================================================ 3. BỆNH TUYẾN GIÁP
TG = "".join([
    "<p>Tuyến giáp là tuyến nội tiết nhỏ hình con bướm nằm ở phía trước cổ, dưới yết hầu. Hormon tuyến giáp theo máu tới mọi cơ quan, "
    "giúp cơ thể sử dụng năng lượng, giữ thân nhiệt, và giúp não, tim, cơ bắp hoạt động bình thường. Vì vậy, khi tuyến giáp hoạt động quá ít "
    "(suy giáp) hay quá nhiều (cường giáp), triệu chứng có thể xuất hiện ở khắp cơ thể và rất dễ nhầm với bệnh khác.</p>",
    "<p>Bệnh tuyến giáp thường gặp, nhất là ở phụ nữ, và <b>đáp ứng tốt với điều trị</b>. Bài viết giúp bạn nhận biết triệu chứng, "
    "hiểu kết quả xét nghiệm TSH, FT4, dùng levothyroxine đúng cách và biết các lựa chọn điều trị cường giáp, theo hướng dẫn NICE NG145 của Anh "
    "và tài liệu cho người bệnh của Hiệp hội Tuyến giáp Hoa Kỳ (ATA).</p>",
    box("info", "Những điểm then chốt trong các hướng dẫn",
        ul([
            "Xét nghiệm đầu tiên là <b>TSH</b>; khi TSH bất thường mới đo thêm FT4, và FT3 nếu TSH thấp (NICE).",
            "<b>Không xét nghiệm tuyến giáp khi đang ốm cấp</b>, trừ khi nghi bệnh do tuyến giáp. Đang uống <b>biotin</b> (vitamin B7, có trong nhiều thuốc bổ "
            "tóc, móng) phải báo bác sĩ vì có thể làm sai kết quả; ATA khuyên ngưng 2–3 ngày trước khi lấy máu.",
            "Suy giáp điều trị bằng <b>levothyroxine</b>. NICE không khuyến cáo dùng thường quy liothyronine (T3) hay hormon tuyến giáp chiết xuất từ động vật.",
            "<b>Suy giáp cận lâm sàng</b> thường không cần thuốc ngay: NICE cân nhắc điều trị khi TSH từ 10 mIU/L trở lên ở hai lần đo cách nhau 3 tháng; "
            "hướng dẫn của tạp chí BMJ (2019) khuyến cáo mạnh không dùng thuốc cho đa số người lớn.",
            "ATA đã ban hành <b>hướng dẫn 2026 về bệnh tuyến giáp trước, trong và sau thai kỳ</b>, cập nhật bản 2017.",
        ])),

    h2(1, "tuyen-giap-hoat-dong", "Tuyến giáp hoạt động thế nào?"),
    "<p>Tuyến giáp sản xuất hai hormon chính: <b>thyroxine (T4)</b> và <b>triiodothyronine (T3)</b>. Tuyến giáp tạo chủ yếu T4; "
    "T4 được chuyển thành T3 ở các mô khác trong cơ thể. Để làm ra hormon, tuyến giáp cần iod từ thức ăn.</p>",
    "<p>Tuyến giáp chịu sự điều khiển của <b>tuyến yên</b> trong não thông qua hormon <b>TSH</b>. Có thể hình dung tuyến yên như một bộ điều nhiệt: "
    "khi hormon tuyến giáp trong máu thấp, tuyến yên tăng TSH để “thúc” tuyến giáp làm việc; khi hormon tuyến giáp dư thừa, tuyến yên giảm TSH, "
    "có khi xuống gần bằng 0. Vì vậy, <b>TSH cao thường gợi ý suy giáp, TSH thấp thường gợi ý cường giáp</b>, trừ trường hợp hiếm gặp bệnh nằm ở chính tuyến yên.</p>",
    "<p>Các bệnh tuyến giáp thường gặp gồm suy giáp, cường giáp, bướu cổ và nhân tuyến giáp, cùng các rối loạn tuyến giáp liên quan đến thai kỳ.</p>",

    h2(2, "trieu-chung", "Triệu chứng: khi cơ thể chậm lại hoặc tăng tốc"),
    fig("tg-trieu-chung.svg", "So sánh triệu chứng thường gặp của suy giáp và cường giáp",
        "Triệu chứng thường gặp của suy giáp và cường giáp. " + GRAPHIC),
    "<p><b>Suy giáp</b> làm cơ thể chậm lại: mệt mỏi, sợ lạnh, da khô, táo bón, buồn chán, hay quên. Các triệu chứng này mơ hồ, có thể đến từ từ "
    "nên dễ bị bỏ qua hoặc cho là do tuổi tác. <b>Cường giáp</b> làm cơ thể tăng tốc: hồi hộp, tim đập nhanh hoặc không đều, run tay, đổ mồ hôi, sợ nóng, "
    "lo âu, khó ngủ, sụt cân dù ăn ngon, đi ngoài nhiều lần. Người bệnh Basedow có thể kèm mắt đỏ, sưng, cộm hoặc lồi.</p>",
    "<p>Không phải ai cũng có đủ các triệu chứng, và nhiều bệnh khác cũng gây ra chúng. NICE lưu ý một triệu chứng đơn lẻ chưa đủ để nghĩ tới bệnh tuyến giáp; "
    "ở phụ nữ tuổi mãn kinh, triệu chứng bệnh tuyến giáp dễ bị nhầm với triệu chứng mãn kinh. <b>Xét nghiệm máu là cách duy nhất để biết chắc</b> (ATA).</p>",

    h2(3, "ai-can-xet-nghiem", "Khi nào nên xét nghiệm tuyến giáp?"),
    "<p>NICE khuyên xét nghiệm tuyến giáp có chọn lọc, theo từng tình huống:</p>",
    table(["Tình huống", "Khuyến cáo của NICE"], [
        ["Có triệu chứng gợi ý bệnh tuyến giáp", "Cân nhắc xét nghiệm"],
        ["Đái tháo đường type 1 hoặc bệnh tự miễn khác", "<b>Nên</b> xét nghiệm"],
        ["Rung nhĩ mới phát hiện", "<b>Nên</b> xét nghiệm"],
        ["Trầm cảm hoặc lo âu không rõ nguyên nhân", "Cân nhắc xét nghiệm"],
        ["Trẻ em chậm lớn, thay đổi hành vi hoặc kết quả học tập không rõ lý do", "Cân nhắc xét nghiệm"],
        ["Chỉ vì có đái tháo đường type 2", "<b>Không</b> xét nghiệm nếu không có lý do khác"],
        ["Đang ốm cấp (sốt, nhiễm trùng, nằm viện…)", "<b>Không</b> xét nghiệm, trừ khi nghi bệnh cấp do tuyến giáp, vì bệnh cấp làm sai lệch kết quả"],
    ]),
    "<p>Bác sĩ cũng thường theo dõi chức năng tuyến giáp ở người từng phẫu thuật tuyến giáp, điều trị iod phóng xạ hoặc xạ trị vùng cổ, "
    "và người dùng các thuốc ảnh hưởng tới tuyến giáp như amiodarone, lithium. Phụ nữ đang hoặc từng có bệnh tuyến giáp nên báo bác sĩ khi định có thai.</p>",

    h2(4, "doc-xet-nghiem", "Đọc kết quả xét nghiệm TSH, FT4, FT3"),
    fig("tg-xet-nghiem.svg", "Bảng đọc nhanh kết quả TSH và FT4",
        "Đọc nhanh kết quả TSH và FT4, theo NICE NG145 và ATA. " + GRAPHIC),
    "<p>Với người lớn không nghi bệnh tuyến yên, NICE khuyên đo <b>TSH trước</b>. Nếu TSH cao, đo thêm FT4 (thyroxine tự do) trên cùng mẫu máu; "
    "nếu TSH thấp, đo thêm FT4 và FT3. Khi nghi bệnh tuyến yên, bác sĩ đo cả TSH và FT4 ngay từ đầu.</p>",
    table(["TSH", "FT4", "Thường gợi ý", "Bước tiếp theo thường gặp"], [
        ["Cao", "Thấp", "<b>Suy giáp</b>", "Điều trị levothyroxine; có thể đo kháng thể TPO một lần để tìm nguyên nhân tự miễn"],
        ["Cao", "Bình thường", "<b>Suy giáp cận lâm sàng</b> (nhẹ)", "Đo lại sau khoảng 3 tháng trước khi quyết định điều trị (xem mục 6)"],
        ["Thấp", "Cao (hoặc FT3 cao)", "<b>Cường giáp</b>", "Tìm nguyên nhân (kháng thể TRAb, xạ hình tuyến giáp); khám chuyên khoa nội tiết"],
        ["Thấp", "Bình thường, FT3 bình thường", "<b>Cường giáp cận lâm sàng</b>", "Đo lại; xin ý kiến chuyên khoa nếu TSH dưới 0,1 mIU/L ở hai lần "
         "cách nhau ít nhất 3 tháng kèm bướu cổ, kháng thể dương tính hoặc triệu chứng (NICE)"],
        ["Thấp hoặc bình thường", "Thấp", "Có thể do <b>bệnh tuyến yên</b> (hiếm)", "Khám chuyên khoa nội tiết"],
    ]),
    "<p>Một vài lưu ý giúp kết quả đáng tin cậy hơn:</p>",
    ul([
        "Mỗi phòng xét nghiệm có khoảng tham chiếu riêng; hãy đối chiếu với khoảng in trên phiếu kết quả.",
        "Bệnh cấp tính có thể làm sai lệch kết quả; nên xét nghiệm khi đã khỏi bệnh.",
        "Biotin liều cao trong thực phẩm bổ sung có thể làm kết quả cao hoặc thấp giả (NICE); ATA khuyên ngưng biotin 2–3 ngày trước khi lấy máu.",
        "Nếu triệu chứng thay đổi, NICE khuyên chỉ làm lại xét nghiệm sau ít nhất 6 tuần kể từ lần trước.",
    ]),
    "<p><b>Kháng thể</b>: kháng thể kháng TPO giúp xác định viêm tuyến giáp tự miễn (Hashimoto); NICE khuyên chỉ đo một lần, không lặp lại. "
    "Kháng thể kháng thụ thể TSH (TRAb) giúp khẳng định bệnh Basedow. <b>Siêu âm tuyến giáp</b> không cần làm thường quy ở người cường giáp; "
    "NICE chỉ cân nhắc khi sờ thấy nhân tuyến giáp.</p>",

    h2(5, "suy-giap", "Suy giáp: nguyên nhân và điều trị bằng levothyroxine"),
    "<p>Nguyên nhân thường gặp nhất là <b>viêm tuyến giáp tự miễn Hashimoto</b>: hệ miễn dịch tấn công nhầm tuyến giáp, hay gặp ở phụ nữ. "
    "Các nguyên nhân khác gồm: sau phẫu thuật tuyến giáp, sau điều trị iod phóng xạ hoặc xạ trị vùng cổ, viêm tuyến giáp, một số thuốc "
    "(lithium, amiodarone, một số thuốc điều trị ung thư), thiếu iod, suy giáp bẩm sinh, và hiếm hơn là tổn thương tuyến yên (ATA).</p>",
    "<p><b>Levothyroxine</b> là thuốc điều trị đầu tay (NICE). Đây là dạng tổng hợp giống hệt hormon T4 cơ thể vẫn tạo ra, "
    "dùng để bù phần thiếu hụt (ATA).</p>",
    ul([
        "<b>Liều khởi đầu</b> (NICE): khoảng 1,6 microgam/kg cân nặng mỗi ngày cho người dưới 65 tuổi không có bệnh tim mạch; "
        "25–50 microgam/ngày rồi tăng dần cho người từ 65 tuổi trở lên hoặc có bệnh tim mạch.",
        "<b>Mục tiêu</b>: đưa TSH về trong khoảng tham chiếu, tránh dùng liều quá cao làm TSH bị ức chế hoặc gây cường giáp do thuốc.",
        "<b>Theo dõi</b>: ATA khuyên kiểm tra máu 6–8 tuần sau khi bắt đầu hoặc đổi liều. NICE khuyên đo TSH mỗi 3 tháng cho tới khi ổn định "
        "(hai lần liên tiếp trong khoảng tham chiếu, cách nhau 3 tháng), sau đó mỗi năm một lần.",
        "<b>Kiên nhẫn</b>: triệu chứng có thể cải thiện chậm hơn xét nghiệm vài tuần đến vài tháng; người có TSH rất cao trước điều trị "
        "có thể cần tới 6 tháng để TSH về bình thường (NICE).",
        "<b>Lâu dài</b>: phần lớn bệnh tuyến giáp là vĩnh viễn nên đa số người bệnh dùng levothyroxine suốt đời. Không tự ngưng thuốc khi thấy khỏe (ATA).",
    ]),
    fig("tg-levothyroxine.svg", "Năm lưu ý khi uống levothyroxine",
        "Cách uống levothyroxine đúng, theo NICE NG145 và ATA. " + GRAPHIC),
    "<p>Cách uống levothyroxine đúng (ATA):</p>",
    ul([
        "Uống mỗi ngày một lần, tốt nhất vào buổi sáng lúc bụng đói vì thức ăn làm giảm hấp thu. Có thể uống buổi tối trước khi ngủ nếu thuận tiện hơn; "
        "quan trọng nhất là ngày nào cũng giống nhau.",
        "Sắt, canxi, đậu nành, một số thuốc kháng acid dạ dày và thuốc hạ mỡ máu làm giảm hấp thu levothyroxine. Hãy hỏi bác sĩ, dược sĩ nên uống cách nhau bao lâu.",
        "Thuốc tránh thai, estrogen, testosterone, amiodarone, phenytoin, carbamazepine, lithium có thể làm thay đổi nhu cầu liều; "
        "báo bác sĩ khi bắt đầu hoặc ngưng các thuốc này.",
        "Nên dùng cùng một biệt dược hoặc cùng một nhà sản xuất. Nếu buộc phải đổi, hãy báo bác sĩ để kiểm tra lại xét nghiệm.",
        "Quên một liều: uống ngay khi nhớ ra, hoặc uống gấp đôi vào hôm sau. Quên quá 1–2 liều: hỏi bác sĩ.",
    ]),
    box("warn", "Những loại thuốc không nên tự dùng",
        "<p>NICE không khuyến cáo dùng thường quy liothyronine (T3), đơn độc hay phối hợp với levothyroxine, và không khuyến cáo hormon tuyến giáp "
        "chiết xuất từ tuyến giáp động vật, vì chưa đủ bằng chứng có lợi hơn levothyroxine và chưa rõ tác hại lâu dài. ATA lưu ý hàm lượng hormon "
        "trong chế phẩm chiết xuất động vật thay đổi giữa các lô, khó giữ ổn định nồng độ trong máu. Cũng không tự dùng “thuốc bổ tuyến giáp”, "
        "iod liều cao hay thực phẩm chức năng không rõ thành phần.</p>"),

    h2(6, "suy-giap-can-lam-sang", "Suy giáp cận lâm sàng: có cần uống thuốc?"),
    "<p>Suy giáp cận lâm sàng là khi <b>TSH cao hơn khoảng tham chiếu nhưng FT4 vẫn bình thường</b>. Tình trạng này hay gặp, thường được phát hiện tình cờ, "
    "và nhiều người không có triệu chứng. TSH có thể tự trở về bình thường, vì vậy cần đo lại trước khi kết luận.</p>",
    "<p>Khuyến cáo của NICE cho người lớn:</p>",
    ul([
        "TSH từ 10 mIU/L trở lên ở hai lần đo cách nhau 3 tháng: cân nhắc điều trị levothyroxine.",
        "Dưới 65 tuổi, TSH cao hơn khoảng tham chiếu nhưng dưới 10 mIU/L ở hai lần đo cách nhau 3 tháng, và có triệu chứng suy giáp: "
        "cân nhắc dùng thử levothyroxine 6 tháng. Nếu TSH đã về bình thường mà triệu chứng không đỡ, cân nhắc ngưng thuốc.",
        "Khi chưa điều trị: đo TSH và FT4 mỗi năm nếu có dấu hiệu gợi ý bệnh tuyến giáp nền (như kháng thể tuyến giáp tăng, từng phẫu thuật tuyến giáp), "
        "hoặc 2–3 năm một lần nếu không có.",
    ]),
    "<p>Hướng dẫn thực hành của tạp chí BMJ (2019) đi xa hơn: <b>khuyến cáo mạnh không dùng hormon tuyến giáp</b> cho người lớn bị suy giáp cận lâm sàng, "
    "vì tổng hợp 21 thử nghiệm cho thấy thuốc không cải thiện có ý nghĩa chất lượng cuộc sống hay các triệu chứng như mệt mỏi, trầm cảm. "
    "Khuyến cáo này không áp dụng cho phụ nữ đang muốn có thai và người có TSH trên 20 mIU/L, và có thể không phù hợp với người có triệu chứng nặng "
    "hoặc người trẻ (khoảng 30 tuổi trở xuống). Thử nghiệm TRUST (NEJM, 2017) ở người từ 65 tuổi cũng không thấy levothyroxine cải thiện triệu chứng "
    "so với giả dược.</p>",

    h2(7, "cuong-giap", "Cường giáp: nguyên nhân và các lựa chọn điều trị"),
    "<p>Ba nhóm nguyên nhân thường gặp (ATA):</p>",
    ul([
        "<b>Bệnh Basedow (Graves)</b>: nguyên nhân thường gặp nhất. Đây là bệnh tự miễn, kháng thể kích thích toàn bộ tuyến giáp sản xuất quá nhiều hormon; "
        "hay gặp ở phụ nữ trẻ và có tính gia đình.",
        "<b>Nhân độc tuyến giáp hoặc bướu đa nhân độc</b>: một hoặc nhiều nhân trong tuyến giáp tự sản xuất quá nhiều hormon; hay gặp hơn ở vùng thiếu iod.",
        "<b>Viêm tuyến giáp</b>: tuyến giáp bị viêm làm hormon dự trữ rò vào máu, có thể sau nhiễm virus, sau sinh hoặc do thuốc. "
        "Thường tự hết sau vài tuần đến vài tháng, đôi khi chuyển sang suy giáp.",
    ]),
    "<p>Phân biệt nguyên nhân rất quan trọng vì cách điều trị khác nhau. NICE khuyên đo kháng thể TRAb để khẳng định bệnh Basedow, "
    "cân nhắc xạ hình tuyến giáp nếu TRAb âm tính. Nhiễm độc giáp thoáng qua do viêm tuyến giáp thường chỉ cần điều trị hỗ trợ như thuốc chẹn beta.</p>",
    table(["Phương pháp", "Cách tác dụng", "Lưu ý chính"], [
        ["<b>Thuốc chẹn beta</b> (như propranolol)", "Giảm hồi hộp, run tay, lo âu trong lúc chờ hormon về bình thường; có thể dùng ngay cả trước khi biết nguyên nhân",
         "Không làm thay đổi nồng độ hormon tuyến giáp"],
        ["<b>Thuốc kháng giáp</b>: thiamazol (methimazol), carbimazol, propylthiouracil (PTU)",
         "Giảm sản xuất hormon. Với bệnh Basedow thường dùng một đợt 12–18 tháng; một số người lui bệnh và ngưng được thuốc",
         "Thiamazol, carbimazol thường được ưu tiên vì ít tác dụng phụ hơn; PTU được cân nhắc khi đang có thai hoặc định có thai. "
         "Cần xét nghiệm công thức máu, men gan trước khi dùng"],
        ["<b>Iod phóng xạ</b>", "Uống một liều iod phóng xạ để phá hủy phần mô giáp hoạt động quá mức; hiệu quả với Basedow và nhân độc, không dùng cho viêm tuyến giáp",
         "Không dùng khi có thai, cho con bú; cần hạn chế tiếp xúc gần người khác vài tuần và hoãn có con; có thể làm bệnh mắt Basedow nặng hơn. "
         "Sau điều trị, nhiều người bị suy giáp và cần levothyroxine"],
        ["<b>Phẫu thuật</b> cắt tuyến giáp", "Giảm triệu chứng nhanh; không cần hoãn có thai",
         "Cần kiểm soát cường giáp trước mổ và chọn phẫu thuật viên giàu kinh nghiệm; cắt toàn bộ tuyến giáp thì phải dùng levothyroxine suốt đời"],
    ]),
    "<p>Lựa chọn điều trị triệt để cho bệnh Basedow khác nhau giữa các hướng dẫn. Theo Hội Tuyến giáp châu Âu (ETA 2018), người mới mắc Basedow "
    "thường được điều trị bằng thuốc kháng giáp 12–18 tháng, ưu tiên thiamazol. NICE của Anh khuyên iod phóng xạ là lựa chọn triệt để đầu tay, "
    "trừ khi thuốc kháng giáp có khả năng giúp lui bệnh (ví dụ Basedow nhẹ, không biến chứng) thì người bệnh được chọn giữa hai cách; "
    "phẫu thuật cắt toàn bộ tuyến giáp khi bướu chèn ép, nghi ung thư, hoặc không dùng được hai cách kia. Bác sĩ chuyên khoa nội tiết sẽ cùng bạn "
    "cân nhắc tuổi, mức độ bệnh, bệnh mắt, kế hoạch sinh con và mong muốn của bạn.</p>",
    box("warn", "Đang dùng thuốc kháng giáp: khi nào cần đi khám ngay?",
        ul([
            "<b>Sốt hoặc đau họng nặng</b>: có thể do giảm bạch cầu hạt, biến chứng hiếm nhưng nguy hiểm. Đi khám ngay để xét nghiệm công thức máu "
            "và tạm ngưng thuốc cho tới khi bác sĩ cho phép dùng lại (ATA).",
            "<b>Vàng mắt, vàng da, ngứa, nước tiểu sẫm màu</b>: có thể tổn thương gan.",
            "<b>Nổi ban đỏ, mề đay</b>: báo bác sĩ ngay.",
        ]) + "<p>Nếu đã bị giảm bạch cầu hạt, NICE khuyên ngưng và không dùng lại bất kỳ thuốc kháng giáp nào. "
        "Nếu phát hiện có thai khi đang dùng thuốc kháng giáp, hãy liên hệ bác sĩ ngay.</p>"),

    h2(8, "thai-ky", "Bệnh tuyến giáp và thai kỳ"),
    "<p>Chức năng tuyến giáp bình thường của mẹ đặc biệt quan trọng cho sức khỏe của thai nhi. Một số điểm chính:</p>",
    ul([
        "Đang dùng levothyroxine: ATA khuyên ngay khi biết có thai, tăng liều khoảng 20–30% (ví dụ uống gấp đôi liều thường ngày 2 ngày mỗi tuần) "
        "và liên hệ bác sĩ. Hãy trao đổi trước kế hoạch này với bác sĩ khi chuẩn bị có thai. Xét nghiệm tuyến giáp thường làm ít nhất mỗi 3 tháng thai kỳ, "
        "dày hơn trong nửa đầu thai kỳ.",
        "Suy giáp khi mang thai thường do viêm tuyến giáp Hashimoto, hoặc do người đã bị suy giáp chưa được dùng đủ liều thuốc (ATA).",
        "Bệnh Basedow gặp ở khoảng 2 trên 1.000 thai kỳ; bệnh có thể khởi phát hoặc nặng lên khi mang thai, thường đỡ vào cuối thai kỳ "
        "và có thể nặng lại sau sinh (ATA).",
        "Nhiễm độc giáp thai kỳ thoáng qua: hormon tuyến giáp tăng tạm thời ở đầu thai kỳ do hormon thai nghén hCG cao, hay gặp ở người nghén nặng, "
        "thường tự cải thiện khi thai lớn dần (ATA).",
        "Thuốc kháng giáp: PTU được ưu tiên khi định có thai và trong 3 tháng đầu thai kỳ (ETA 2018). Không điều trị iod phóng xạ khi có thai, cho con bú; "
        "NICE khuyên không dùng nếu định có thai hoặc có con trong 4–6 tháng tới.",
        "Sau sinh có thể bị viêm tuyến giáp sau sinh: cường giáp tạm thời, đôi khi sau đó là suy giáp.",
    ]),
    "<p>Hướng dẫn 2026 của ATA cho bệnh tuyến giáp trước, trong và sau thai kỳ đề cập toàn diện: xét nghiệm tuyến giáp, bổ sung iod, tự miễn tuyến giáp, "
    "suy giáp, cường giáp và bệnh Basedow, nhân và ung thư tuyến giáp, thời kỳ sau sinh. Phụ nữ có bệnh tuyến giáp nên <b>gặp bác sĩ trước khi có thai</b> "
    "để được điều chỉnh thuốc và lên kế hoạch theo dõi.</p>",

    h2(9, "buou-co", "Bướu cổ và nhân tuyến giáp"),
    "<p>Bướu cổ (tuyến giáp to) và nhân tuyến giáp rất thường gặp, và <b>phần lớn không phải ung thư</b> (NICE). Bác sĩ sẽ khám, xét nghiệm chức năng tuyến giáp, "
    "siêu âm và chọc hút tế bào bằng kim nhỏ khi cần. NICE khuyên người bệnh lưu ý các dấu hiệu cảnh báo cần đi khám sớm: "
    "<b>khó thở, nhân to nhanh, khàn tiếng, khó nuốt</b>.</p>",

    h2(10, "bac-si-gia-dinh", "Bác sĩ gia đình và bác sĩ chuyên khoa nội tiết"),
    "<p>Bác sĩ gia đình có thể chẩn đoán và điều trị phần lớn trường hợp suy giáp nguyên phát, theo dõi suy giáp cận lâm sàng và điều chỉnh liều levothyroxine "
    "theo xét nghiệm. Với cường giáp, NICE khuyên bác sĩ tuyến cơ sở cân nhắc thuốc kháng giáp kèm điều trị hỗ trợ (như chẹn beta) trong lúc người bệnh "
    "chờ khám chuyên khoa; việc chọn điều trị triệt để do bác sĩ chuyên khoa cùng người bệnh quyết định.</p>",
    "<p>Nên khám chuyên khoa nội tiết khi:</p>",
    ul([
        "Cường giáp; hoặc cường giáp cận lâm sàng với TSH dưới 0,1 mIU/L ở hai lần đo cách nhau ít nhất 3 tháng, kèm bướu cổ, kháng thể dương tính hoặc triệu chứng.",
        "Nghi bệnh tuyến yên, ví dụ FT4 thấp mà TSH không tăng.",
        "Có thai hoặc định có thai khi đang có bệnh tuyến giáp.",
        "Bướu cổ, nhân tuyến giáp có dấu hiệu cảnh báo.",
        "Trẻ em có bệnh tuyến giáp.",
    ]),
    f'<p>Xem thêm bài <a href="{URL_DTD}">Đái tháo đường type 2</a> trong chuyên mục Nội tiết.</p>',
    h3("hoi-bac-si-tg", "Câu hỏi nên hỏi bác sĩ"),
    ul([
        "Kết quả TSH, FT4 của tôi có ý nghĩa gì? Tôi có cần làm thêm xét nghiệm nào không?",
        "Tôi cần điều trị ngay hay chỉ theo dõi? Bao lâu xét nghiệm lại?",
        "Tôi nên uống levothyroxine vào lúc nào, cách các thuốc khác bao lâu?",
        "Nếu định có thai, tôi cần chuẩn bị gì?",
        "Thuốc kháng giáp có tác dụng phụ gì, khi nào tôi phải đi khám ngay?",
        "Với bệnh Basedow, ưu và nhược điểm của từng cách điều trị đối với tôi là gì?",
    ]),
    box("danger", "Đi cấp cứu ngay nếu:",
        ul([
            "Đang dùng thuốc kháng giáp mà sốt cao, đau họng nặng, loét miệng.",
            "Người cường giáp có tim đập rất nhanh hoặc không đều, đau ngực, khó thở, sốt cao, kích động hoặc lú lẫn.",
            "Bướu cổ to nhanh gây khó thở, khó nuốt.",
            "Người suy giáp trở nên lơ mơ, lạnh người, chậm chạp nhiều.",
        ]) + DANGER),
])

TG_FAQ = [
    ("TSH cao một chút có phải uống thuốc ngay không?",
     "Thường không. TSH tăng nhẹ với FT4 bình thường (suy giáp cận lâm sàng) cần được đo lại sau khoảng 3 tháng, vì TSH có thể tự về bình thường. "
     "NICE cân nhắc điều trị khi TSH từ 10 mIU/L trở lên ở hai lần đo, hoặc dùng thử 6 tháng ở người dưới 65 tuổi có triệu chứng; hướng dẫn BMJ 2019 "
     "khuyến cáo không dùng thuốc cho đa số người lớn. Phụ nữ đang muốn có thai cần được bác sĩ đánh giá riêng."),
    ("Uống levothyroxine có phải uống suốt đời không?",
     "Đa số người suy giáp do Hashimoto, sau phẫu thuật hoặc sau iod phóng xạ cần dùng suốt đời, vì tuyến giáp không tự hồi phục. Một số trường hợp "
     "như suy giáp tạm thời sau viêm tuyến giáp, hoặc dùng thử khi suy giáp cận lâm sàng, có thể ngưng thuốc theo hướng dẫn của bác sĩ. Không tự ngưng thuốc."),
    ("Đang uống biotin hay thuốc bổ tóc có ảnh hưởng xét nghiệm tuyến giáp không?",
     "Có thể. Biotin liều cao trong thực phẩm bổ sung có thể làm kết quả xét nghiệm tuyến giáp cao hoặc thấp giả. Hãy báo bác sĩ mọi thuốc bổ đang dùng; "
     "ATA khuyên ngưng sản phẩm chứa biotin 2–3 ngày trước khi lấy máu."),
    ("Bệnh Basedow có chữa khỏi được không?",
     "Có nhiều cách kiểm soát tốt. Một số người lui bệnh sau đợt thuốc kháng giáp 12–18 tháng và ngưng được thuốc, nhưng bệnh có thể tái phát. "
     "Iod phóng xạ hoặc phẫu thuật giải quyết triệt để cường giáp, nhưng sau đó thường bị suy giáp và cần levothyroxine lâu dài, một điều trị đơn giản, "
     "dễ theo dõi. Bác sĩ chuyên khoa sẽ cùng bạn chọn cách phù hợp."),
    ("Bị suy giáp có mang thai được không?",
     "Được, nếu bệnh được điều trị tốt. Hãy gặp bác sĩ trước khi có thai để chỉnh liều. Khi có thai, nhu cầu levothyroxine thường tăng: ATA khuyên tăng liều "
     "khoảng 20–30% ngay khi biết có thai và liên hệ bác sĩ, xét nghiệm tuyến giáp thường xuyên hơn, nhất là trong nửa đầu thai kỳ."),
    ("Có nên dùng hormon tuyến giáp “tự nhiên” hoặc thuốc T3 không?",
     "NICE không khuyến cáo dùng thường quy liothyronine (T3) hay hormon tuyến giáp chiết xuất từ động vật, vì chưa đủ bằng chứng có lợi hơn levothyroxine "
     "và chưa rõ tác hại lâu dài. Hàm lượng hormon trong chế phẩm chiết xuất động vật thay đổi giữa các lô nên khó giữ ổn định."),
    ("Nhân tuyến giáp có phải là ung thư không?",
     "Phần lớn nhân tuyến giáp và bướu cổ không phải ung thư. Bác sĩ sẽ khám, siêu âm và chọc hút tế bào khi cần để đánh giá. Hãy đi khám sớm nếu nhân to nhanh, "
     "khàn tiếng, khó nuốt hoặc khó thở."),
]

TG_REF = [
    nice("ng145", "Thyroid disease: assessment and management, 2019, updated 2023"),
    ref("American Thyroid Association. Hypothyroidism (Underactive). Patient information.", url="https://www.thyroid.org/hypothyroidism/"),
    ref("American Thyroid Association. Hyperthyroidism (Overactive). Patient information.", url="https://www.thyroid.org/hyperthyroidism/"),
    ref("American Thyroid Association. Thyroid Hormone Treatment. Patient information.", url="https://www.thyroid.org/thyroid-hormone-treatment/"),
    ref("American Thyroid Association. Thyroid Function Tests. Patient information.", url="https://www.thyroid.org/thyroid-function-tests/"),
    ref("American Thyroid Association. Thyroid Disease in Pregnancy. Patient information.", url="https://www.thyroid.org/thyroid-disease-pregnancy/"),
    ref("Bekkering GE, Agoritsas T, Lytvyn L, et al. Thyroid hormones treatment for subclinical hypothyroidism: a clinical practice guideline. "
        "BMJ. 2019;365:l2006.", "10.1136/bmj.l2006"),
    ref("Stott DJ, Rodondi N, Kearney PM, et al. Thyroid Hormone Therapy for Older Adults with Subclinical Hypothyroidism. "
        "N Engl J Med. 2017;376(26):2534-2544.", "10.1056/NEJMoa1603825"),
    ref("Kahaly GJ, Bartalena L, Hegedüs L, et al. 2018 European Thyroid Association Guideline for the Management of Graves' Hyperthyroidism. "
        "Eur Thyroid J. 2018;7(4):167-186.", "10.1159/000490384"),
    ref("Korevaar TIM, Leung AM, Alexander EK, et al. American Thyroid Association 2026 Guidelines for Thyroid Disease in Preconception, Pregnancy, "
        "and Postpartum. Thyroid. 2026;36(5):481-544.", "10.1177/10507256261445624"),
]

# ================================================================ 4. BỆNH THẬN MẠN
TM = "".join([
    "<p>Thận là hai cơ quan hình hạt đậu nằm hai bên cột sống thắt lưng. Mỗi ngày, thận lọc máu để thải chất độc và nước thừa qua nước tiểu, "
    "giữ cân bằng muối khoáng, tham gia điều hòa huyết áp, sản xuất hormon giúp tạo hồng cầu và giữ xương chắc khỏe.</p>",
    "<p><b>Bệnh thận mạn</b> là tình trạng tổn thương thận hoặc suy giảm chức năng thận kéo dài trên 3 tháng. Bệnh thường <b>âm thầm, không triệu chứng</b> "
    "cho tới giai đoạn muộn, nhưng làm tăng nguy cơ suy thận, nhồi máu cơ tim, đột quỵ và suy tim. Tin tốt là chỉ cần hai xét nghiệm đơn giản để phát hiện sớm, "
    "và ngày nay đã có nhiều cách làm chậm bệnh hiệu quả. Bài viết dựa trên hướng dẫn KDIGO 2024 của Tổ chức Cải thiện Kết cục Bệnh thận Toàn cầu "
    "và hướng dẫn NICE NG203 của Anh.</p>",
    box("info", "Điểm mới trong các hướng dẫn",
        ul([
            "<b>KDIGO 2024</b> (thay bản 2012): người có nguy cơ cần làm <b>cả hai xét nghiệm</b>, eGFR (máu) và ACR (nước tiểu); dùng phương trình ước tính "
            "nguy cơ suy thận trong 5 năm để quyết định chuyển chuyên khoa.",
            "Các nhóm thuốc nền tảng giúp làm chậm bệnh và bảo vệ tim: <b>ức chế men chuyển hoặc chẹn thụ thể angiotensin</b>, <b>ức chế SGLT2</b> "
            "(cho nhiều người có eGFR từ 20 trở lên, kể cả không bị đái tháo đường) và <b>statin</b>. Ở người đái tháo đường type 2 có albumin niệu, "
            "có thể thêm finerenone hoặc thuốc đồng vận GLP-1.",
            "KDIGO khuyên huyết áp tâm thu <b>dưới 120 mmHg</b> nếu dung nạp được; NICE đặt mục tiêu dưới 140/90 mmHg, hoặc dưới 130/80 mmHg nếu ACR từ 70 mg/mmol trở lên.",
            "Thử nghiệm FLOW (NEJM, 2024): semaglutide giảm nguy cơ biến cố thận nặng ở người đái tháo đường type 2 có bệnh thận mạn.",
            "KDIGO đang lấy ý kiến bản dự thảo hướng dẫn về thuốc (10/2026), đề xuất mở rộng chỉ định thuốc ức chế SGLT2; đây <b>chưa phải khuyến cáo chính thức</b>.",
        ])),

    h2(1, "benh-than-man-la-gi", "Thế nào là bệnh thận mạn?"),
    "<p>Theo KDIGO, bệnh thận mạn là bất thường về cấu trúc hoặc chức năng thận kéo dài <b>tối thiểu 3 tháng</b> và ảnh hưởng tới sức khỏe. "
    "Hai dấu hiệu thường dùng nhất là:</p>",
    ul([
        "<b>Mức lọc cầu thận ước tính (eGFR) dưới 60 mL/phút/1,73 m²</b>: thận lọc kém đi.",
        "<b>Albumin niệu</b>: tỉ số albumin/creatinine niệu (ACR) từ 3 mg/mmol (30 mg/g) trở lên, cho thấy màng lọc của thận bị tổn thương, "
        "kể cả khi eGFR còn bình thường.",
    ]),
    "<p>Ngoài ra, bác sĩ có thể dựa vào các dấu hiệu tổn thương khác như tiểu máu, bất thường trên siêu âm hay trên sinh thiết thận. "
    "Chẩn đoán cần được <b>khẳng định bằng xét nghiệm lặp lại</b>, vì eGFR và ACR có thể thay đổi tạm thời.</p>",
    "<p>Ở giai đoạn sớm, đa số người bệnh không có triệu chứng. Khi bệnh tiến triển, có thể xuất hiện mệt mỏi, chán ăn, phù chân, chuột rút, ngứa, "
    "mất ngủ, khó thở, đau xương khớp. Các triệu chứng này không đặc hiệu nên dễ bị bỏ qua. Điều đáng mừng là theo NICE, "
    "<b>bệnh thận mạn không tiến triển ở nhiều người</b>; phát hiện sớm và điều trị đúng giúp làm chậm bệnh và giảm nguy cơ tim mạch.</p>",

    h2(2, "nguyen-nhan-ai-can-kiem-tra", "Nguyên nhân và ai nên kiểm tra thận?"),
    "<p>Hai nguyên nhân hàng đầu là <b>đái tháo đường</b> và <b>tăng huyết áp</b>. Các nguyên nhân khác gồm viêm cầu thận, bệnh thận đa nang "
    "và các bệnh thận di truyền, sỏi hoặc tắc nghẽn đường tiết niệu, bệnh hệ thống như lupus, tổn thương thận cấp trước đó, "
    "và dùng lâu dài các thuốc có hại cho thận.</p>",
    fig("tm-sang-loc.svg", "Các nhóm người nên kiểm tra thận và hai xét nghiệm eGFR, ACR",
        "Ai nên kiểm tra thận, theo NICE NG203 và KDIGO 2024. " + GRAPHIC),
    "<p>NICE khuyên xét nghiệm eGFR và ACR cho người lớn có một trong các yếu tố sau:</p>",
    ul([
        "Đái tháo đường; tăng huyết áp.",
        "Từng bị tổn thương thận cấp.",
        "Bệnh tim mạch: bệnh mạch vành, suy tim mạn, bệnh động mạch ngoại biên, bệnh mạch máu não.",
        "Bệnh cấu trúc đường tiết niệu, sỏi thận tái phát, phì đại tuyến tiền liệt.",
        "Bệnh hệ thống có thể ảnh hưởng tới thận, như lupus ban đỏ hệ thống.",
        "Bệnh gút.",
        "Gia đình có người suy thận giai đoạn cuối hoặc bệnh thận di truyền.",
        "Tình cờ phát hiện tiểu máu hoặc protein niệu.",
    ]),
    "<p>Người dùng lâu dài các thuốc có thể ảnh hưởng tới thận, như lithium, thuốc ức chế miễn dịch nhóm ức chế calcineurin, thuốc kháng viêm không steroid, "
    "nên được kiểm tra eGFR ít nhất mỗi năm. Sau một đợt tổn thương thận cấp, NICE khuyên theo dõi ít nhất 3 năm, kể cả khi eGFR đã trở về bình thường. "
    "Ngược lại, NICE lưu ý tuổi, giới, dân tộc hay béo phì đơn thuần (không kèm hội chứng chuyển hóa, đái tháo đường, tăng huyết áp) "
    "<b>không phải</b> là lý do để xét nghiệm.</p>",
    f'<p>Xem thêm: <a href="{URL_HA}">Tăng huyết áp</a>, <a href="{URL_DTD}">Đái tháo đường type 2</a>.</p>',

    h2(3, "xet-nghiem", "Hai xét nghiệm đơn giản: eGFR và ACR"),
    table(["Xét nghiệm", "Cách làm", "Lưu ý"], [
        ["<b>eGFR</b> (mức lọc cầu thận ước tính)", "Lấy máu đo creatinine; máy tính eGFR theo tuổi và giới (phương trình CKD-EPI). Đơn vị: mL/phút/1,73 m²",
         "Không ăn thịt trong 12 giờ trước khi lấy máu. eGFR dưới 60 lần đầu: làm lại trong vòng 2 tuần để loại trừ tổn thương thận cấp. "
         "KDIGO khuyên dùng thêm cystatin C khi có, để ước tính chính xác hơn"],
        ["<b>ACR</b> (tỉ số albumin/creatinine niệu)", "Lấy một mẫu nước tiểu, tốt nhất là nước tiểu buổi sáng sớm",
         "Dùng ACR, không dùng que thử nước tiểu thông thường để phát hiện đạm niệu. ACR từ 3 đến 70 mg/mmol: xác nhận bằng mẫu nước tiểu sáng sớm; "
         "từ 70 mg/mmol trở lên thì không cần làm lại"],
    ]),
    "<p>ACR có thể tăng tạm thời khi bị nhiễm trùng tiểu, sốt, sau vận động gắng sức hoặc khi đang hành kinh; khi đó bác sĩ sẽ hẹn xét nghiệm lại. "
    "Creatinine chịu ảnh hưởng của khối cơ và chế độ ăn, nên eGFR có thể kém chính xác ở người rất gầy, rất nhiều cơ hoặc vừa ăn nhiều thịt.</p>",
    "<p>NICE khuyên siêu âm thận cho người bệnh thận mạn khi: bệnh tiến triển nhanh; tiểu máu nhìn thấy được hoặc tiểu máu vi thể kéo dài; "
    "có triệu chứng tắc nghẽn đường tiểu; gia đình có người bị thận đa nang và người bệnh trên 20 tuổi; eGFR dưới 30; "
    "hoặc khi bác sĩ chuyên khoa thận cần cân nhắc sinh thiết thận.</p>",

    h2(4, "phan-do", "Phân độ và mức nguy cơ"),
    fig("tm-phan-do.svg", "Bảng phân độ nguy cơ bệnh thận mạn theo eGFR và ACR",
        "Phân độ bệnh thận mạn theo eGFR (G1–G5) và ACR (A1–A3), theo NICE NG203 và KDIGO 2024. " + GRAPHIC),
    "<p>Bệnh thận mạn được xếp loại theo <b>hai trục</b>: mức lọc cầu thận (G1 đến G5) và mức albumin niệu (A1 đến A3). Kết hợp hai trục cho biết "
    "nguy cơ suy thận và biến cố tim mạch: eGFR càng thấp, ACR càng cao thì nguy cơ càng lớn. Ví dụ, người có eGFR 50 (G3a) với ACR bình thường (A1) "
    "có nguy cơ thấp hơn nhiều so với người có eGFR 50 kèm ACR cao (A3).</p>",
    "<p>Bác sĩ còn theo dõi <b>xu hướng</b>: theo KDIGO, eGFR thay đổi trên 20% giữa hai lần đo đã vượt quá dao động thông thường và cần được đánh giá. "
    "Phương trình ước tính nguy cơ suy thận (KFRE) giúp dự báo khả năng cần lọc máu hoặc ghép thận trong 5 năm.</p>",
    "<p>Số lần tối thiểu kiểm tra eGFR mỗi năm theo NICE; bác sĩ điều chỉnh theo nguyên nhân, tốc độ tiến triển, bệnh kèm và thuốc đang dùng:</p>",
    table(["Mức eGFR", "A1 (ACR dưới 3)", "A2 (ACR 3–30)", "A3 (ACR trên 30)"], [
        ["G1–G2 (từ 60 trở lên)", "0–1", "1", "Từ 1 trở lên"],
        ["G3a (45–59)", "1", "1", "2"],
        ["G3b (30–44)", "1–2", "2", "Từ 2 trở lên"],
        ["G4 (15–29)", "2", "2", "3"],
        ["G5 (dưới 15)", "4", "Từ 4 trở lên", "Từ 4 trở lên"],
    ]),

    h2(5, "loi-song", "Làm chậm bệnh bằng lối sống"),
    fig("tm-bao-ve-than.svg", "Năm trụ cột bảo vệ thận: ăn uống, vận động, huyết áp, thuốc và dùng thuốc an toàn",
        "Các trụ cột bảo vệ thận, theo KDIGO 2024 và NICE NG203. " + GRAPHIC),
    ul([
        "<b>Ăn ít muối</b>: dưới 5 g muối mỗi ngày, tương đương khoảng 2 g natri (KDIGO). Hạn chế nước mắm, nước tương, bột nêm, đồ muối chua, "
        "thực phẩm chế biến sẵn, mì gói.",
        "<b>Ăn đa dạng, nhiều thực vật</b>: nhiều rau, trái cây, ngũ cốc nguyên hạt, chất xơ, các loại đậu, đạm thực vật, chất béo không bão hòa và các loại hạt; "
        "ít thịt chế biến sẵn và thực phẩm siêu chế biến (KDIGO).",
        "<b>Đạm vừa đủ</b>: với eGFR dưới 60, KDIGO khuyên khoảng 0,8 g đạm/kg cân nặng mỗi ngày (người 60 kg: khoảng 48 g) và tránh ăn quá 1,3 g/kg/ngày; "
        "không hạn chế đạm ở người già yếu, suy mòn cơ. NICE không khuyến cáo chế độ ăn rất ít đạm (dưới 0,6–0,8 g/kg/ngày). "
        "Để dễ ước lượng: 1 quả trứng hoặc khoảng 28 g thịt, cá chứa 6–8 g đạm; 250 mL sữa chứa 8–10 g đạm (KDIGO).",
        "<b>Kali</b>: ở giai đoạn đầu, rau quả giàu kali vẫn được khuyến khích; khi chức năng thận giảm nhiều, bác sĩ hoặc chuyên gia dinh dưỡng "
        "sẽ điều chỉnh chế độ ăn để tránh kali máu cao (KDIGO).",
        "<b>Vận động</b>: KDIGO khuyên vận động cường độ vừa, tổng cộng ít nhất 150 phút mỗi tuần, hoặc ở mức phù hợp với sức khỏe tim mạch và thể lực; "
        "tránh ngồi lâu.",
        "<b>Giữ cân nặng hợp lý</b> và <b>không dùng thuốc lá</b> dưới mọi hình thức.",
    ]),

    h2(6, "thuoc-bao-ve-than", "Kiểm soát huyết áp và các thuốc bảo vệ thận"),
    "<p>Kiểm soát huyết áp là trọng tâm của điều trị. KDIGO khuyên đưa huyết áp tâm thu <b>dưới 120 mmHg</b> nếu dung nạp được, đo theo cách chuẩn hóa "
    "tại phòng khám; mục tiêu được nới lỏng ở người già yếu, dễ té ngã hoặc hay chóng mặt khi đứng dậy. NICE đặt mục tiêu huyết áp phòng khám "
    "dưới 140/90 mmHg (tâm thu trong khoảng 120–139) khi ACR dưới 70 mg/mmol, và dưới 130/80 mmHg (tâm thu 120–129) khi ACR từ 70 mg/mmol trở lên.</p>",
    table(["Nhóm thuốc", "Dành cho ai (theo KDIGO 2024)", "Lưu ý khi dùng"], [
        ["<b>Ức chế men chuyển</b> (tên thường có đuôi -pril) hoặc <b>chẹn thụ thể angiotensin</b> (đuôi -sartan)",
         "Người có albumin niệu (A2–A3); là thuốc hạ áp đầu tay khi có albumin niệu. Dùng liều cao nhất mà người bệnh dung nạp được",
         "Kiểm tra huyết áp, creatinine, kali sau 2–4 tuần. Creatinine tăng nhẹ là thường gặp; tiếp tục thuốc trừ khi creatinine tăng trên 30% trong 4 tuần. "
         "Không phối hợp hai nhóm này với nhau"],
        ["<b>Ức chế SGLT2</b> (như dapagliflozin, empagliflozin)",
         "Đái tháo đường type 2 có bệnh thận mạn và eGFR từ 20 trở lên; eGFR từ 20 trở lên kèm ACR từ 200 mg/g (khoảng 22,6 mg/mmol) hoặc suy tim, "
         "dù có hay không đái tháo đường; có thể cân nhắc khi eGFR 20–45 dù ACR thấp hơn",
         "Tiếp tục dùng cả khi eGFR giảm dưới 20, cho tới khi lọc máu hoặc ghép thận. Tạm ngưng khi nhịn ăn kéo dài, phẫu thuật, bệnh nặng. "
         "Có thể gây tiểu nhiều, nhiễm nấm sinh dục"],
        ["<b>Statin</b>", "Người từ 50 tuổi bị bệnh thận mạn chưa lọc máu; người 18–49 tuổi có bệnh mạch vành, đái tháo đường, từng đột quỵ "
         "hoặc nguy cơ tim mạch 10 năm trên 10%", "Có thể phối hợp ezetimibe khi eGFR dưới 60; báo bác sĩ nếu đau cơ nhiều"],
        ["<b>Finerenone</b>", "Đái tháo đường type 2, eGFR trên 25, kali máu bình thường, vẫn còn albumin niệu (ACR trên 30 mg/g) "
         "dù đã dùng ức chế men chuyển hoặc chẹn thụ thể liều tối đa", "Theo dõi kali máu"],
        ["<b>Đồng vận GLP-1</b> (như semaglutide)", "Đái tháo đường type 2 có bệnh thận mạn, chưa đạt mục tiêu đường huyết dù đã dùng metformin "
         "và ức chế SGLT2, hoặc không dùng được các thuốc này", "Thường gây buồn nôn lúc mới dùng; thử nghiệm FLOW cho thấy semaglutide giảm biến cố thận nặng"],
        ["<b>Aspirin</b>", "Người bệnh thận mạn đã có bệnh tim mạch xơ vữa, để phòng tái phát", "Nguy cơ chảy máu cao hơn (NICE)"],
    ]),
    "<p>Toan chuyển hóa (bicarbonate máu thấp), thiếu máu, rối loạn chuyển hóa xương và kali máu cao là các biến chứng bác sĩ sẽ theo dõi và điều trị khi cần; "
    "ví dụ KDIGO khuyên cân nhắc điều trị khi bicarbonate máu dưới 18 mmol/L. KDIGO đang lấy ý kiến bản dự thảo hướng dẫn về thuốc trong bệnh thận mạn "
    "(10/2026), trong đó đề xuất mở rộng chỉ định thuốc ức chế SGLT2; khi bản chính thức được công bố, bài viết sẽ được cập nhật.</p>",

    h2(7, "thuoc-an-toan", "Dùng thuốc an toàn, đặc biệt khi ốm"),
    "<p>Người bệnh thận mạn dễ bị tổn thương thận do thuốc hơn người khác (KDIGO). Một số nguyên tắc:</p>",
    ul([
        "<b>Không tự dùng kéo dài thuốc giảm đau kháng viêm không steroid</b> (ibuprofen, diclofenac, meloxicam…). NICE lưu ý dùng kéo dài có thể làm bệnh thận "
        "tiến triển; dùng ngắn ngày cũng có thể làm giảm eGFR tạm thời.",
        "<b>Hạn chế thuốc không kê đơn, thực phẩm chức năng và thuốc nam</b> có thể gây hại cho thận; hỏi bác sĩ trước khi dùng (KDIGO).",
        "Nhiều thuốc cần <b>chỉnh liều theo eGFR</b>; luôn cho bác sĩ, dược sĩ biết bạn bị bệnh thận mạn.",
        "Mang theo danh sách thuốc đang dùng mỗi lần đi khám; đề nghị bác sĩ rà soát khi phải dùng quá nhiều thuốc.",
        "Phụ nữ trong độ tuổi sinh sản: hỏi bác sĩ về thuốc có thể ảnh hưởng tới thai và biện pháp tránh thai phù hợp (KDIGO).",
        "Cần chụp CT có thuốc cản quang: báo bác sĩ về bệnh thận. KDIGO lưu ý nguy cơ tổn thương thận do thuốc cản quang tiêm tĩnh mạch thực tế thấp; "
        "không nên bỏ qua chẩn đoán hình ảnh cần thiết chỉ vì lo ngại này.",
    ]),
    fig("tm-ngay-om.svg", "Bốn bước xử trí thuốc khi ốm, mất nước ở người bệnh thận mạn",
        "Kế hoạch dùng thuốc trong những ngày ốm, theo KDIGO 2024. " + GRAPHIC),
    "<p>Khi bị <b>nôn, tiêu chảy, sốt cao, ăn uống kém</b>, cơ thể mất nước và thận dễ bị tổn thương cấp. KDIGO khuyên người bệnh hỏi trước bác sĩ "
    "những thuốc cần tạm ngưng trong những ngày ốm; thường gặp là metformin, thuốc ức chế SGLT2, ức chế men chuyển, chẹn thụ thể angiotensin. "
    "Quan trọng không kém là <b>phải có kế hoạch dùng lại thuốc</b> khi đã khỏe, vì quên dùng lại cũng gây hại. Trước phẫu thuật theo kế hoạch, "
    "bác sĩ có thể cho tạm ngưng các thuốc này 48–72 giờ.</p>",

    h2(8, "chuyen-khoa", "Bác sĩ gia đình đồng hành, khi nào cần khám chuyên khoa thận?"),
    "<p>Phần lớn người bệnh thận mạn được theo dõi tại tuyến cơ sở. Bác sĩ gia đình phát hiện sớm ở người có nguy cơ, khẳng định chẩn đoán, phân độ, "
    "điều trị tăng huyết áp, đái tháo đường, mỡ máu, bắt đầu các thuốc bảo vệ thận, rà soát thuốc, lập kế hoạch cho những ngày ốm và hẹn tái khám định kỳ.</p>",
    "<p>NICE khuyên chuyển khám chuyên khoa thận (có tính tới mong muốn và bệnh kèm của người bệnh) khi:</p>",
    ul([
        "Nguy cơ cần lọc máu hoặc ghép thận trong 5 năm trên 5% theo phương trình KFRE; KDIGO cân nhắc từ mức 3–5%.",
        "ACR từ 70 mg/mmol trở lên, trừ khi do đái tháo đường và đã được điều trị phù hợp.",
        "ACR trên 30 mg/mmol (A3) kèm tiểu máu.",
        "eGFR giảm kéo dài từ 25% trở lên kèm chuyển sang nhóm G khác trong vòng 12 tháng, hoặc giảm từ 15 mL/phút/1,73 m² trở lên mỗi năm.",
        "Tăng huyết áp không kiểm soát được dù đã dùng ít nhất 4 loại thuốc hạ áp đủ liều.",
        "Nghi bệnh thận hiếm gặp hoặc di truyền, hoặc nghi hẹp động mạch thận.",
    ]),
    "<p>KDIGO cũng khuyên chuyển chuyên khoa khi eGFR dưới 30. Ở giai đoạn muộn, người bệnh nên được tư vấn sớm về các lựa chọn lọc máu, ghép thận "
    "hay điều trị bảo tồn để chủ động chuẩn bị.</p>",
    h3("hoi-bac-si-tm", "Câu hỏi nên hỏi bác sĩ"),
    ul([
        "eGFR và ACR của tôi là bao nhiêu? Tôi đang ở nhóm nguy cơ nào?",
        "Nguyên nhân bệnh thận của tôi là gì? Tôi có cần siêu âm hay xét nghiệm thêm không?",
        "Huyết áp mục tiêu của tôi là bao nhiêu?",
        "Tôi có nên dùng thuốc ức chế men chuyển, chẹn thụ thể, SGLT2 hay statin không?",
        "Khi bị nôn, tiêu chảy, sốt, tôi cần tạm ngưng thuốc nào và khi nào dùng lại?",
        "Mỗi ngày tôi nên ăn bao nhiêu muối, bao nhiêu đạm?",
    ]),
    box("danger", "Đi khám ngay nếu:",
        ul([
            "Tiểu rất ít hoặc không đi tiểu được.",
            "Khó thở, phù tăng nhanh, tăng cân nhanh trong vài ngày.",
            "Lơ mơ, lú lẫn, co giật.",
            "Tim đập chậm hoặc không đều, yếu cơ nhiều (có thể do kali máu cao).",
            "Nôn, tiêu chảy kéo dài, không ăn uống được, nhất là khi đang dùng thuốc lợi tiểu, ức chế men chuyển, chẹn thụ thể, SGLT2 hoặc metformin.",
        ]) + DANGER),
])

TM_FAQ = [
    ("Creatinine bình thường có nghĩa là thận khỏe không?",
     "Chưa chắc. Creatinine cần được quy đổi thành eGFR theo tuổi và giới mới đánh giá đúng chức năng lọc. Hơn nữa, thận có thể đã tổn thương "
     "(albumin niệu tăng) dù eGFR còn bình thường. Vì vậy, người có nguy cơ cần làm cả hai xét nghiệm eGFR và ACR."),
    ("Bệnh thận mạn có chữa khỏi được không?",
     "Tổn thương thận mạn thường không hồi phục hoàn toàn, nhưng có thể làm chậm tiến triển rõ rệt. Theo NICE, bệnh không tiến triển ở nhiều người. "
     "Kiểm soát huyết áp, đường huyết, ăn ít muối, dùng các thuốc bảo vệ thận như ức chế men chuyển, chẹn thụ thể, SGLT2 và statin "
     "giúp giảm nguy cơ suy thận và biến cố tim mạch."),
    ("Bị bệnh thận có phải kiêng đạm, kiêng trái cây không?",
     "Không nên kiêng quá mức. Với eGFR dưới 60, KDIGO khuyên ăn đạm vừa đủ, khoảng 0,8 g/kg cân nặng mỗi ngày, và tránh ăn quá nhiều đạm; NICE không khuyến cáo "
     "chế độ ăn rất ít đạm. Rau quả vẫn được khuyến khích ở giai đoạn đầu; chỉ khi chức năng thận giảm nhiều hoặc kali máu cao, "
     "bác sĩ mới điều chỉnh lượng trái cây giàu kali."),
    ("Thuốc nam, thực phẩm chức năng có giúp “bổ thận” không?",
     "Chưa có sản phẩm “bổ thận” nào được chứng minh làm chậm bệnh thận mạn. Ngược lại, KDIGO khuyên hạn chế thuốc không kê đơn, thực phẩm chức năng "
     "và thuốc nam vì một số loại có thể gây hại cho thận. Hãy hỏi bác sĩ trước khi dùng bất kỳ sản phẩm nào."),
    ("Tôi không bị đái tháo đường, có cần dùng thuốc ức chế SGLT2 không?",
     "Có thể. Thuốc ức chế SGLT2 đã được chứng minh có lợi ở người bệnh thận mạn cả khi có và không có đái tháo đường. KDIGO khuyên dùng cho người có eGFR "
     "từ 20 trở lên kèm albumin niệu nhiều hoặc suy tim, và có thể cân nhắc ở một số người khác. Bác sĩ sẽ dựa vào eGFR, ACR và bệnh kèm để quyết định."),
    ("Uống thuốc ức chế men chuyển làm creatinine tăng, có phải ngưng thuốc không?",
     "Không nhất thiết. Creatinine tăng nhẹ sau khi bắt đầu thuốc là thường gặp. KDIGO khuyên kiểm tra huyết áp, creatinine, kali sau 2–4 tuần và tiếp tục thuốc "
     "trừ khi creatinine tăng trên 30% trong 4 tuần. Đừng tự ngưng thuốc; hãy để bác sĩ đánh giá."),
    ("Bao lâu tôi cần xét nghiệm thận một lần?",
     "Tùy mức eGFR và ACR. Theo NICE, người có eGFR từ 45 trở lên và ACR bình thường thường chỉ cần kiểm tra eGFR khoảng mỗi năm một lần hoặc thưa hơn; "
     "người có eGFR thấp hoặc ACR cao cần kiểm tra 2–4 lần mỗi năm hoặc hơn. Bác sĩ sẽ điều chỉnh theo bệnh kèm và thuốc đang dùng."),
]

TM_REF = [
    nice("ng203", "Chronic kidney disease: assessment and management, 2021"),
    ref("Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. KDIGO 2024 Clinical Practice Guideline for the Evaluation "
        "and Management of Chronic Kidney Disease. Kidney Int. 2024;105(4S):S117-S314.", "10.1016/j.kint.2023.10.018"),
    ref("Levin A, Ahmed SB, Carrero JJ, et al. Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management "
        "of Chronic Kidney Disease: known knowns and known unknowns. Kidney Int. 2024;105(4):684-701.", "10.1016/j.kint.2023.10.016"),
    ref("Kidney Disease: Improving Global Outcomes (KDIGO) Diabetes Work Group. KDIGO 2022 Clinical Practice Guideline for Diabetes Management "
        "in Chronic Kidney Disease. Kidney Int. 2022;102(5S):S1-S127.", "10.1016/j.kint.2022.06.008"),
    ref("Kidney Disease: Improving Global Outcomes (KDIGO) Blood Pressure Work Group. KDIGO 2021 Clinical Practice Guideline for the Management "
        "of Blood Pressure in Chronic Kidney Disease. Kidney Int. 2021;99(3S):S1-S87.", "10.1016/j.kint.2020.11.003"),
    ref("Perkovic V, Tuttle KR, Rossing P, et al. Effects of Semaglutide on Chronic Kidney Disease in Patients with Type 2 Diabetes. "
        "N Engl J Med. 2024;391(2):109-121.", "10.1056/NEJMoa2403347"),
]


def build():
    out = [
        art("dau-that-lung-thoat-vi-dia-dem-khi-nao-can-chup-dieu-tri",
            "Đau thắt lưng, thoát vị đĩa đệm: khi nào cần chụp phim và điều trị theo khuyến cáo mới 2026",
            "co-xuong-khop", DL,
            ["Phần lớn đau thắt lưng cấp không do bệnh nguy hiểm và cải thiện sau vài tuần.",
             "Tê vùng hậu môn – sinh dục, bí tiểu, yếu chân tăng nhanh: đi cấp cứu ngay.",
             "Không chụp X-quang, MRI thường quy trong 6 tuần đầu nếu không có dấu hiệu cảnh báo.",
             "Giữ vận động, chườm ấm, thuốc kháng viêm ngắn ngày nếu an toàn; tránh nằm nghỉ nhiều ngày.",
             "Chưa đỡ sau 1–2 tuần: thêm tập luyện, vật lý trị liệu, nắn chỉnh; không dùng opioid thường quy.",
             "Thoát vị đĩa đệm thường cải thiện không cần mổ; phẫu thuật khi điều trị bảo tồn thất bại hoặc có dấu hiệu nguy hiểm."],
            DL_FAQ, DL_REF,
            ("dl-dien-tien.svg", "Các bước xử trí đau thắt lưng cấp theo thời gian",
             "Diễn tiến và các bước xử trí đau thắt lưng cấp, theo hướng dẫn Hoa Kỳ 2026 và NICE NG59. " + GRAPHIC),
            "Đau thắt lưng, thoát vị đĩa đệm: chụp MRI khi nào, điều trị (2026)",
            "Dấu hiệu cảnh báo, khi nào cần chụp X-quang, MRI, tự chăm sóc, tập luyện, thuốc giảm đau, tiêm và phẫu thuật thoát vị đĩa đệm theo NICE 2026, WHO 2023 và hướng dẫn Hoa Kỳ 2026.",
            "Đau lưng khi nào cần đi khám ngay, có cần chụp MRI không, nên nằm nghỉ hay vận động, thuốc nào an toàn, thoát vị đĩa đệm khi nào phải mổ, theo các khuyến cáo mới nhất."),
        art("gut-con-cap-ha-acid-uric-dieu-tri-lau-dai",
            "Bệnh gút: xử trí cơn cấp, hạ acid uric theo mục tiêu và điều trị lâu dài",
            "co-xuong-khop", GUT,
            ["Gút do tinh thể urat lắng đọng khi acid uric máu cao kéo dài; cơn điển hình ở khớp ngón chân cái, đến nhanh trong một đêm.",
             "Cơn cấp: colchicine liều thấp, thuốc kháng viêm không steroid hoặc corticoid ngắn ngày, dùng càng sớm càng tốt; chườm lạnh.",
             "Khớp sưng nóng đỏ kèm sốt, rét run: đi khám ngay để loại trừ nhiễm trùng khớp.",
             "Thuốc hạ acid uric dùng lâu dài, chỉnh liều đến khi acid uric dưới 360 µmol/L (6 mg/dL).",
             "3–6 tháng đầu dùng kèm thuốc phòng cơn; không tự ngưng thuốc hạ acid uric khi lên cơn.",
             "Ăn uống lành mạnh, hạn chế rượu bia, nội tạng, nước ngọt; giảm cân nếu thừa cân."],
            GUT_FAQ, GUT_REF,
            ("gut-muc-tieu.svg", "Các mức acid uric máu và mục tiêu điều trị bệnh gút",
             "Mục tiêu acid uric máu theo NICE NG219 và ACR 2020. " + GRAPHIC),
            "Bệnh gút: cơn cấp, mục tiêu acid uric, allopurinol (NICE, ACR)",
            "Nhận biết cơn gút, xử trí cơn cấp, ai cần thuốc hạ acid uric, mục tiêu dưới 360 µmol/L, allopurinol, febuxostat, xét nghiệm HLA-B*58:01, ăn uống theo NICE NG219 và ACR 2020.",
            "Cơn gút cấp xử trí thế nào, khi nào cần thuốc hạ acid uric và dùng bao lâu, mục tiêu acid uric bao nhiêu là đạt, ăn uống ra sao, theo hướng dẫn NICE, ACR và KDIGO 2024."),
        art("benh-tuyen-giap-suy-giap-cuong-giap-xet-nghiem-tsh",
            "Bệnh tuyến giáp: suy giáp, cường giáp, đọc xét nghiệm TSH và điều trị",
            "noi-tiet", TG,
            ["Suy giáp làm cơ thể chậm lại, cường giáp làm cơ thể tăng tốc; chỉ xét nghiệm máu mới khẳng định được.",
             "TSH là xét nghiệm đầu tiên: TSH cao thường gợi ý suy giáp, TSH thấp thường gợi ý cường giáp.",
             "Không xét nghiệm khi đang ốm cấp; báo bác sĩ nếu đang uống biotin.",
             "Levothyroxine uống mỗi ngày vào cùng một thời điểm, lúc đói, cách xa sắt, canxi; thường dùng lâu dài.",
             "Suy giáp cận lâm sàng thường chỉ cần theo dõi; quyết định điều trị dựa trên TSH lặp lại và triệu chứng.",
             "Đang dùng thuốc kháng giáp mà sốt, đau họng: đi khám ngay để kiểm tra bạch cầu."],
            TG_FAQ, TG_REF,
            ("tg-xet-nghiem.svg", "Bảng đọc nhanh kết quả TSH và FT4",
             "Đọc nhanh kết quả TSH và FT4, theo NICE NG145 và ATA. " + GRAPHIC),
            "Bệnh tuyến giáp: suy giáp, cường giáp, đọc TSH, levothyroxine",
            "Triệu chứng suy giáp, cường giáp, khi nào xét nghiệm, cách đọc TSH và FT4, uống levothyroxine đúng, suy giáp cận lâm sàng, điều trị Basedow, thai kỳ theo NICE NG145 và ATA.",
            "Nhận biết suy giáp và cường giáp, đọc kết quả TSH, FT4, uống levothyroxine đúng cách, khi nào cần điều trị suy giáp nhẹ, các lựa chọn điều trị Basedow và lưu ý khi mang thai."),
        art("benh-than-man-sang-loc-egfr-acr-bao-ve-than",
            "Bệnh thận mạn: ai cần kiểm tra, đọc eGFR và ACR, cách bảo vệ thận theo KDIGO 2024",
            "than-tiet-nieu", TM,
            ["Bệnh thận mạn thường không có triệu chứng; chỉ phát hiện qua xét nghiệm máu (eGFR) và nước tiểu (ACR).",
             "Người đái tháo đường, tăng huyết áp, bệnh tim mạch, gút, từng tổn thương thận cấp nên được kiểm tra thận.",
             "Chẩn đoán khi bất thường kéo dài trên 3 tháng; mức nguy cơ dựa trên cả eGFR và ACR.",
             "Ăn ít muối (dưới 5 g/ngày), nhiều rau và đạm thực vật, vận động, không hút thuốc, kiểm soát huyết áp.",
             "Thuốc ức chế men chuyển hoặc chẹn thụ thể, ức chế SGLT2 và statin giúp làm chậm bệnh, bảo vệ tim.",
             "Tránh tự dùng thuốc giảm đau kháng viêm, thuốc nam; khi ốm nôn, tiêu chảy, hỏi bác sĩ về thuốc cần tạm ngưng."],
            TM_FAQ, TM_REF,
            ("tm-phan-do.svg", "Bảng phân độ nguy cơ bệnh thận mạn theo eGFR và ACR",
             "Phân độ bệnh thận mạn theo eGFR và ACR, theo NICE NG203 và KDIGO 2024. " + GRAPHIC),
            "Bệnh thận mạn: kiểm tra eGFR, ACR, bảo vệ thận (KDIGO 2024)",
            "Ai cần kiểm tra thận, cách đọc eGFR và ACR, phân độ nguy cơ, ăn uống, huyết áp, thuốc ức chế men chuyển, SGLT2, statin và dùng thuốc an toàn theo KDIGO 2024 và NICE NG203.",
            "Bệnh thận mạn thường âm thầm: ai nên xét nghiệm, đọc eGFR và ACR thế nào, cách làm chậm bệnh bằng lối sống và thuốc, dùng thuốc an toàn khi ốm, theo KDIGO 2024 và NICE."),
    ]
    extra = [
        (["đau thắt lưng", "thoát vị đĩa đệm", "đau thần kinh tọa", "đau lưng", "chụp MRI cột sống"], "đau thắt lưng"),
        (["bệnh gút", "acid uric", "allopurinol", "cơn gút cấp", "thống phong"], "bệnh gút"),
        (["bệnh tuyến giáp", "suy giáp", "cường giáp", "TSH", "levothyroxine", "Basedow"], "bệnh tuyến giáp"),
        (["bệnh thận mạn", "suy thận", "eGFR", "albumin niệu", "SGLT2", "KDIGO"], "bệnh thận mạn"),
    ]
    for a, (tags, kw) in zip(out, extra):
        a["published"] = a["modified"] = DAY
        a["tags"] = tags
        a["focus_keyword"] = kw
    return out
