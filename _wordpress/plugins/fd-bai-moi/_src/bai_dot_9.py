"""Chuyên đề "Hậu môn nhân tạo", bài 2 đến 7 (31/12/2026). Bài 1 và tài liệu tham khảo dùng chung: bai_dot_8.py.

Bài 2 thay túi và da, 3 ăn uống, 4 hồi tràng (mất nước, thuốc), 5 biến chứng, 6 sinh hoạt, 7 đóng lại.
Mỗi mốc số phải giống nhau giữa các bài: 1.500 ml/24 giờ, 4-6 giờ không ra phân, 1-2 mm, 3-4 ngày, 6-8 tuần, sốt từ 38°C.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_dot_3 import box, h3
from bai_dot_8 import *  # noqa: F401,F403
from bai_dot_8 import NGUYHIEM, SAUMO, SLUG, bai, lk

TQ = bai(SLUG, "bài tổng quan về hậu môn nhân tạo")
GOI = "Trong bài, “<b>miệng</b>” là phần ruột nhìn thấy trên bụng, “<b>đế</b>” là miếng dán giữ túi."

# ================================================================ BÀI 2: THAY TÚI VÀ CHĂM SÓC DA
H2 = ("hmnt-thay-tui.svg", "Sáu bước thay túi hậu môn nhân tạo: chuẩn bị, gỡ túi, rửa, đo, cắt lỗ đế và dán túi mới", "Sáu bước thay túi. " + GRAPHIC)
C2 = "".join([
    "<p>Da quanh hậu môn nhân tạo có lành hay không phụ thuộc phần lớn vào một việc: phân có chạm vào da hay không. "
    "Bài này hướng dẫn chọn túi, xả túi, thay túi, chữa túi bị rò và chăm sóc da khi đã rát.</p>",
    f"<p>{GOI} Nếu bạn chưa biết mình mang loại nào, hãy đọc {TQ} trước.</p>",
    box("info", "Nhớ nhanh",
        ul([
            "Xả túi khi đầy <b>1/3 đến 1/2</b>. Thay đế mỗi <b>3–4 ngày</b>, không quá 7 ngày.",
            "Rửa bằng <b>nước ấm</b>, thấm thật khô. Không cồn, không ô xy già, không kem, không phấn rôm.",
            "Lỗ đế rộng hơn miệng <b>1–2 mm</b>. Đo lại mỗi tuần trong 6–8 tuần đầu.",
            "Rò, ngứa, rát: <b>gỡ ra xem ngay</b>. Đừng dán băng dính chồng lên.",
            "Da trợt, rỉ nước mà không đỡ sau khoảng 2 ngày đã sửa đúng cỡ đế: đi khám trong tuần.",
        ])),
    h2(1, "chon-tui", "Chọn loại túi nào?"),
    table(["Loại", "Hợp với ai"], [
        ["<b>Túi xả được đáy</b>", "Phân lỏng, hồi tràng, đại tràng ngang, và mọi loại trong những tuần đầu"],
        ["<b>Túi kín</b> (dùng xong bỏ)", "Phân thành khuôn, thường là đại tràng sigma. Thay 1–2 lần mỗi ngày"],
        ["<b>Loại một mảnh</b> (đế và túi liền nhau)", "Mềm, gọn, dễ dán. Hợp với người lớn tuổi, tay yếu"],
        ["<b>Loại hai mảnh</b> (đế rời, túi rời)", "Đổi túi mà giữ nguyên đế, đỡ bóc da nhiều lần. Dày hơn một chút"],
        ["<b>Đế lồi</b>", "Miệng tụt hoặc nằm sát da. Loại này ép lên da, chỉ dùng khi nhân viên y tế đã xem và chọn cỡ"],
    ]),
    "<p>Không có loại túi “tốt nhất” cho mọi người. Loại hợp với bạn là loại <b>dán kín được 3–4 ngày, không rát, tự thay được</b>. Hãy xin thử vài mẫu trước khi mua nhiều.</p>",
    h3("phu-kien", "Phụ kiện: cần mới dùng"),
    table(["Phụ kiện", "Dùng khi nào"], [
        ["<b>Bột</b> dành cho hậu môn nhân tạo", "Chỉ khi da đang trợt, rỉ nước. Da lành thì ngưng"],
        ["<b>Màng bảo vệ da</b> (khăn hoặc xịt không cồn)", "Phủ lên da trước khi dán, nhất là khi da dễ bong"],
        ["<b>Vòng đệm, keo dạng hồ</b>", "Lấp chỗ lõm, nếp nhăn. Keo dạng hồ để lấp chứ không để dán; dùng nhiều quá lại làm hở đế"],
        ["<b>Khăn hoặc xịt gỡ keo</b>", "Da mỏng, đau khi bóc. Rửa sạch lại bằng nước trước khi dán đế mới"],
        ["<b>Đai giữ túi</b>", "Miệng tụt, bụng mềm, hoạt động nhiều. Vừa đủ ôm, không siết"],
    ]),
    "<p>Càng nhiều lớp phụ kiện, đế càng khó dính. Nếu phải dùng nhiều thứ cùng lúc mà vẫn rò, đó là dấu hiệu cần đi khám để đổi loại đế.</p>",
    h2(2, "xa-tui", "Xả túi: sáu bước"),
    ul([
        "Xả khi túi đầy <b>1/3 đến 1/2</b>, kể cả khi chỉ có hơi. Túi nặng kéo bong đế.",
        "Rửa tay. Ngồi trên bồn cầu cho túi nằm giữa hai đùi, hoặc đứng đối diện bồn cầu.",
        "Lót vài tờ giấy vệ sinh trong bồn để phân không bắn lên.",
        "Mở kẹp đáy túi, vuốt phân xuống. Nếu bác sĩ dặn đo lượng phân, hứng vào ca có vạch chia trước khi đổ.",
        "Lau sạch đáy túi cả trong lẫn ngoài, đóng kẹp. Đáy túi còn dính phân là nguyên nhân hay gặp của mùi.",
        "Rửa tay lại. Nhìn nhanh mép đế xem có bong không.",
    ]),
    h2(3, "thay-tui", "Thay túi: sáu bước"),
    fig(*H2),
    h3("chuan-bi", "Chọn lúc và chuẩn bị"),
    ul([
        "Thay lúc ruột ít hoạt động, thường là <b>sáng sớm trước khi ăn</b>. Để sẵn giấy hoặc khăn vì phân có thể ra bất ngờ.",
        "Bày đủ đồ trước khi gỡ: túi mới, kéo đầu tròn, thước đo hoặc mẫu giấy, khăn mềm, nước ấm, túi rác, gương nhỏ.",
        "Cắt sẵn đế mới. Đế dính tốt hơn khi được làm ấm trong lòng bàn tay.",
    ]),
    h3("lam-dung", "Những chi tiết làm nên khác biệt"),
    ul([
        "<b>Gỡ</b>: một tay giữ da, một tay bóc chậm từ trên xuống. Đừng giật.",
        "<b>Xem mặt sau đế cũ</b>: chỗ nào keo bị ăn mòn, dính phân là chỗ đang rò. Đây là manh mối quan trọng nhất.",
        "<b>Rửa</b> bằng nước ấm và khăn mềm. Rớm vài chấm máu ở miệng khi lau là bình thường. Miệng không cần cọ rửa kỹ, chỉ cần lau sạch phân.",
        "<b>Lau thật khô</b> rồi mới dán. Da ẩm thì đế bong sớm.",
        "<b>Dán</b>, vuốt phẳng từ trong ra ngoài, rồi áp lòng bàn tay vài phút cho ấm keo.",
        "<b>Ghi ngày thay</b> lên lịch, kèm tình trạng da.",
    ]),
    "<p>Đế cần thay khi mặt sau trắng ra, nở hoặc cuộn mép, dù chưa rò. Nên có một ngày thay cố định, thay vì chờ đến lúc rò.</p>",
    h2(4, "do-mieng", "Đo miệng và cắt lỗ đế"),
    fig("hmnt-do-mieng.svg", "Ba kiểu lỗ đế: rộng hơn miệng 1–2 mm là vừa, quá rộng làm phân chạm da, quá chật làm siết và trầy miệng", "Lỗ đế thế nào là vừa? " + GRAPHIC),
    ul([
        "Miệng nhỏ dần trong khoảng 6 tuần sau mổ. Hãy <b>đo lại mỗi tuần trong 6–8 tuần đầu</b>, sau đó đo lại khi tăng hoặc sụt cân, khi có thoát vị hoặc sa.",
        "Miệng không tròn: đặt tờ nhựa trong lên trên, vẽ theo viền, cắt ra làm mẫu. Ghi chữ “trên” để không dán ngược.",
        "<b>Lỗ quá rộng</b>: phân nằm trên da, gây rát. <b>Lỗ quá chật</b>: miệng bị siết, sưng, trầy và phân dễ luồn dưới đế.",
        "Bụng thay đổi khi ngồi và đứng. Hãy nhìn vùng dán ở cả hai tư thế để thấy nếp gấp cần lấp.",
    ]),
    h2(5, "tui-bi-ro", "Túi hay bị rò: tìm nguyên nhân"),
    "<p>Rò là chuyện thường gặp: qua các nghiên cứu, hơn một nửa số người mang hậu môn nhân tạo từng bị rò. Phần lớn tìm được nguyên nhân và sửa được.</p>",
    table(["Dấu hiệu", "Nguyên nhân và cách sửa"], [
        ["Keo bị ăn mòn <b>đều quanh lỗ</b>", "Lỗ đế rộng quá. Đo lại, cắt rộng hơn miệng 1–2 mm"],
        ["Rò luôn ở <b>một phía</b>, thường khi ngồi", "Có nếp gấp hoặc chỗ lõm. Lấp bằng vòng đệm hoặc keo, đổi sang đế mềm hơn"],
        ["Phân <b>đóng quanh miệng</b>, không rơi xuống", "Hai mặt túi dính nhau, phân dẻo. Thổi chút hơi vào túi trước khi dán, che lỗ lọc hơi, cho gel bôi trơn vào trong túi (không để dính ra đế), uống đủ nước, thêm chất xơ nếu bác sĩ không hạn chế"],
        ["Miệng <b>thấp sát da</b> hoặc tụt vào", "Phân chảy luồn dưới đế. Cần khám để chọn đế lồi và đai"],
        ["Đế bong khi <b>đổ mồ hôi, trời nóng</b>", "Lau khô kỹ, dùng màng bảo vệ, thay sớm hơn trong mùa nóng"],
        ["Bụng <b>phồng</b> quanh miệng", "Có thể là thoát vị. Đo lại miệng khi đứng, dùng đế mềm, bản rộng; đi khám trong tuần"],
        ["Túi trống lâu rồi <b>ra ồ ạt</b>", "Có thể táo bón, hẹp hoặc bán tắc. Đi khám"],
        ["Phân <b>loãng hẳn đi</b>", "Tiêu chảy, thuốc mới, nhiễm trùng. Bù nước, đi khám nếu ra trên 1.500 ml trong 24 giờ"],
    ]),
    "<p><b>Nếu không giữ kín được quá 2–3 ngày</b> dù đã đo và cắt lại đúng cỡ, hãy đi khám. Mang theo cái đế vừa gỡ hoặc ảnh chụp mặt sau đế.</p>",
    h2(6, "da-rat", "Da bị rát: nhìn vị trí để đoán nguyên nhân"),
    fig("hmnt-rat-da.svg", "Bốn kiểu tổn thương da quanh hậu môn nhân tạo theo vị trí: sát miệng, chỗ bóc đế, đúng hình miếng đế, chấm lan ra ngoài", "Vị trí vết đỏ gợi ý nguyên nhân. " + GRAPHIC),
    table(["Bạn thấy", "Nguyên nhân và việc nên làm"], [
        ["Đỏ, rỉ nước <b>sát quanh miệng</b> hoặc theo đường rò", "<b>Phân chạm da vì lỗ đế rộng, đế bong.</b> Đo lại, cắt đúng cỡ, bù chỗ lõm bằng vòng đệm hoặc keo"],
        ["Đỏ, trầy <b>ở chỗ vừa bóc đế</b>", "<b>Giật mạnh, hoặc thay quá thường xuyên.</b> Giữ da, bóc chậm; dùng khăn gỡ keo"],
        ["Đỏ, ngứa <b>đúng hình miếng đế</b>, có mụn nước", "<b>Dị ứng keo hoặc phụ kiện</b> (ít gặp). Ngưng sản phẩm mới, đổi loại, đi khám"],
        ["Mảng đỏ ngứa, <b>nhiều chấm nhỏ ở rìa</b>", "<b>Nhiễm nấm</b>, hay gặp khi nóng ẩm, dùng kháng sinh, đái tháo đường. Đi khám để được kê thuốc chống nấm dạng không làm bong đế"],
        ["Mụn mủ nhỏ <b>ở chân lông</b>", "<b>Viêm nang lông do cạo.</b> Ngưng cạo sát, cắt ngắn bằng kéo hoặc máy cạo điện"],
        ["<b>Cục đỏ như hạt sùi</b> ở mép, dễ chảy máu", "<b>U hạt do cọ xát, chỉ khâu.</b> Đi khám; thường được chấm thuốc tại phòng khám"],
        ["<b>Loét rất đau, bờ tím</b>, lan nhanh", "<b>Có thể là viêm da mủ hoại thư</b>, hay gặp ở người bệnh viêm ruột. Khám sớm trong ngày, không tự cắt lọc"],
    ]),
    h3("da-trot", "Khi da đã trợt, rỉ nước"),
    ul([
        "<b>Sửa nguyên nhân trước</b>: đo lại, cắt lại lỗ đế, lấp chỗ lõm.",
        "Rửa bằng nước ấm, thấm khô. Rắc <b>một lớp mỏng bột</b> dành cho hậu môn nhân tạo lên chỗ ướt, phủi hết bột thừa.",
        "Chấm hoặc xịt <b>màng bảo vệ không cồn</b> lên lớp bột, chờ khô rồi mới dán đế.",
        "Thay sớm hơn thường lệ một chút để kiểm tra. Khi đã sửa đúng cỡ, da thường đỡ trong khoảng 2 ngày.",
        "Không tự bôi thuốc có corticoid, thuốc nam, nghệ, phấn rôm lên vùng dán đế.",
    ]),
    "<p>Các sản phẩm đắt tiền chưa chắc hơn. Một tổng quan năm 2024 về hậu môn nhân tạo hồi tràng không thấy sản phẩm chăm sóc da bổ sung nào tốt hơn rõ rệt so với cách chuẩn: rửa nước sạch và dán túi đúng cách.</p>",
    "<p>Tái khám đều có ích thật sự: trong một nghiên cứu nhiều bệnh viện ở Nhật Bản, tỉ lệ tổn thương da nặng ở nhóm khám theo lịch là 5,9%, so với 19,1% ở nhóm điều trị trước đó.</p>",
    h2(7, "cat-giu", "Cất giữ, bỏ túi và mang theo khi ra ngoài"),
    ul([
        "Cất túi nơi khô mát. Không để trong cốp xe hoặc phơi nắng vì nóng làm chảy keo.",
        "Xả hết phân vào bồn cầu, gói túi cũ trong túi rác kín rồi bỏ vào thùng rác. Không bỏ túi vào bồn cầu.",
        "Luôn mang theo một bộ dự phòng: túi đã cắt lỗ sẵn, khăn giấy, túi rác, chai nước nhỏ, đồ lót để thay. Để thêm một bộ ở nơi làm việc.",
        "Đặt mua sớm, đừng đợi đến cái túi cuối cùng.",
    ]),
    h2(8, "khi-nao-di-kham", "Khi nào cần đi khám?"),
    ul([
        "<b>Trong tuần</b>: túi không giữ kín quá 2–3 ngày, da rát không đỡ, ngứa kéo dài, u hạt, bụng phồng quanh miệng.",
        "<b>Trong ngày</b>: khe hở giữa miệng và da, da sưng nóng đỏ đau, có mủ, sốt từ 38°C, loét đau lan nhanh.",
        f"<b>Cấp cứu ngay</b>: miệng tím hoặc đen, chảy máu không cầm sau khi ấn 10 phút, túi trống kèm đau quặn và nôn. Xem {bai(B5, 'bài Biến chứng hậu môn nhân tạo')}.",
    ]),
])
F2 = [
    ("Bao lâu thay đế hậu môn nhân tạo một lần?", "Thường mỗi 3–4 ngày, không quá 7 ngày. Thay ngay khi rò, ngứa hoặc rát. Nếu phải thay mỗi ngày vì rò, bạn nên đi khám để đổi loại đế, vì bóc nhiều lần cũng làm trầy da."),
    ("Có cần đeo găng và dùng nước muối vô trùng không?", "Không cần tại nhà. Rửa tay sạch trước và sau, dùng nước ấm và khăn mềm là đủ. Nếu người nhà thay giúp, đeo găng dùng một lần thì tiện hơn nhưng không bắt buộc."),
    ("Có tắm được không, có cần che lại không?", "Tắm vòi sen được, có túi hoặc không có túi đều được, nước không chảy vào ruột. Nên tháo túi để tắm vào lúc ruột ít hoạt động. Sau khi tắm, lau thật khô mép đế hoặc vùng da trước khi dán."),
    ("Rửa quanh hậu môn nhân tạo bằng xà phòng được không?", "Nước ấm là đủ. Nếu dùng xà phòng, chọn loại dịu nhẹ, không mùi, không dưỡng ẩm và rửa lại thật sạch, vì cặn xà phòng và chất dưỡng làm đế khó dính."),
    ("Da quanh miệng rỉ nước, đế dán không dính, làm sao?", "Rắc lớp mỏng bột dành cho hậu môn nhân tạo lên chỗ ướt, phủi bột thừa, phủ màng bảo vệ không cồn, chờ khô rồi dán. Đồng thời đo lại và cắt đúng lỗ đế. Không đỡ sau khoảng 2 ngày thì đi khám trong tuần."),
    ("Ngửi thấy mùi khi túi vẫn đóng là do đâu?", "Túi nguyên vẹn, dán kín thì không lọt mùi. Có mùi thường nghĩa là đế đang hở hoặc đáy túi còn dính phân. Hãy kiểm tra hai chỗ này trước."),
]

# ================================================================ BÀI 3: ĂN UỐNG
H3_ = ("hmnt-an-uong.svg", "Ba giai đoạn ăn uống khi có hậu môn nhân tạo: 4–6 tuần đầu ăn mềm ít xơ, sau đó thử lại từng món, rồi ăn gần như thường", "Ba giai đoạn ăn uống sau mổ. " + GRAPHIC)
C3 = "".join([
    "<p>“Có hậu môn nhân tạo thì phải kiêng cả đời” là điều nhiều người tin, nhưng không đúng. Phần lớn người bệnh trở lại chế độ ăn gần như trước khi mổ. "
    "Điều cần học là <b>ăn theo từng giai đoạn</b> và <b>theo đúng loại</b> hậu môn nhân tạo của mình.</p>",
    box("info", "Nhớ nhanh",
        ul([
            "<b>4–6 tuần đầu</b>: mềm, ít chất xơ, chia 5–6 bữa nhỏ, nhai thật kỹ.",
            "<b>Sau đó</b>: thêm lại từng món một, mỗi món theo dõi 2–3 ngày.",
            "<b>Hồi tràng</b> sợ nghẹt thức ăn và mất nước. <b>Đại tràng</b> sợ táo bón.",
            "<b>Đủ đạm, đủ năng lượng</b> để lành vết mổ. Đừng kiêng quá mức.",
            "Hồi tràng <b>không ra gì 4–6 giờ</b> kèm đau quặn hoặc buồn nôn: đi cấp cứu.",
        ])),
    fig(*H3_),
    h2(1, "tuan-dau", "Bốn đến sáu tuần đầu: ăn mềm, ít xơ"),
    "<p>Sau mổ, ruột còn phù nề nên đường ra hẹp hơn. Thức ăn nhiều xơ, nhiều vỏ dễ kẹt lại, nhất là ở hồi tràng. Danh sách dưới đây theo hướng dẫn của UOAA (Hoa Kỳ), chọn các món quen thuộc ở Việt Nam:</p>",
    table(["Nên chọn", "Tạm tránh"], [
        ["<b>Tinh bột</b>: cơm trắng mềm, cháo, bún, phở, mì, bánh mì trắng, khoai tây bỏ vỏ", "Gạo lứt, bánh mì đen, khoai lang, bắp, bắp rang"],
        ["<b>Đạm</b>: thịt nạc băm hoặc hầm mềm, gà, cá, trứng, đậu hũ, sữa và sữa chua ít béo nếu uống sữa không bị đau bụng, tiêu chảy", "Thịt dai, nhiều gân, nhiều mỡ; đậu nguyên hạt, các loại hạt"],
        ["<b>Rau</b>: rau củ nấu thật mềm, bỏ vỏ và hạt, nghiền hoặc nấu canh", "Rau sống, măng, cần tây, nấm, bắp cải, súp lơ, dưa muối"],
        ["<b>Trái cây</b>: chuối chín, táo hấp hoặc nghiền, trái cây nấu mềm bỏ vỏ", "Trái cây còn vỏ, còn hạt, thơm (dứa), nho, dừa, trái cây sấy"],
        ["<b>Gia vị</b>: nêm nhẹ, ít dầu mỡ", "Đồ chiên, cay, nhiều mỡ, rượu bia, nước ngọt có ga"],
    ]),
    h3("vi-du", "Ví dụ một ngày ăn"),
    ul([
        "<b>Sáng</b>: cháo thịt băm, nửa quả chuối. <b>Giữa buổi</b>: sữa chua hoặc bánh mì trắng.",
        "<b>Trưa</b>: cơm mềm, cá hấp, canh rau củ nấu nhừ. <b>Xế</b>: súp khoai tây thịt gà.",
        "<b>Tối</b>: bún hoặc phở nước trong, thịt nạc thái mỏng. Uống sữa trong ngày nếu hợp.",
    ]),
    "<p>Đây chỉ là ví dụ. Người bệnh đái tháo đường, bệnh thận, suy tim cần thực đơn riêng.</p>",
    h3("du-dam", "Ăn đủ để lành vết mổ"),
    "<p>Với người bệnh ung thư, Bộ Y tế (2026) khuyên ăn <b>ít nhất 1,2 g đạm cho mỗi kg cân nặng mỗi ngày</b>. Người nặng 50 kg cần khoảng 60 g, "
    "có thể đạt bằng khoảng 150 g thịt nạc hoặc cá, 1 quả trứng, 1 bìa đậu phụ và 1 ly sữa trong ngày. Cân mỗi tuần một lần. "
    "Nếu sụt cân, ăn không quá nửa phần ăn nhiều ngày liền, hãy báo bác sĩ để được bổ sung dinh dưỡng.</p>",
    f"<p>Cách ăn từng giai đoạn sau mổ ung thư có trong bài {lk(SAUMO, 'Sau mổ ung thư đại tràng')}.</p>",
    h2(2, "them-mon", "Thêm lại từng món như thế nào?"),
    ul([
        "Mỗi lần chỉ thử <b>một món mới</b>, lượng nhỏ, nhai thật kỹ.",
        "Theo dõi <b>2–3 ngày</b>: đau quặn, phân lỏng, hơi, mùi, có mẩu thức ăn còn nguyên không.",
        "Hợp thì tăng dần. Không hợp thì ngưng, <b>thử lại sau vài tuần</b>. Không hợp hôm nay chưa chắc là mãi mãi.",
        "Ghi <b>nhật ký ăn uống</b>: giờ ăn, món ăn, lượng phân, khó chịu. Mang theo khi tái khám.",
    ]),
    table(["Tác dụng thường gặp", "Món hay liên quan"], [
        ["<b>Làm phân đặc hơn</b>", "Cơm trắng, chuối, khoai tây bỏ vỏ, bánh mì trắng, mì, táo nghiền, bột năng"],
        ["<b>Làm phân lỏng hơn</b>", "Đồ chiên, cay, sữa (nếu không dung nạp), nước ép táo, đồ uống nhiều đường, rượu bia, rau sống, trái cây tươi"],
        ["<b>Sinh hơi</b>", "Nước có ga, bia, kẹo cao su, hành, bắp cải, súp lơ, đậu, củ cải, đồ muối chua"],
        ["<b>Nặng mùi</b>", "Tỏi, hành, trứng, cá, măng tây, đậu, đồ nhiều mỡ, đồ hun khói"],
        ["<b>Dễ gây nghẹt</b> (hồi tràng)", "Bắp, bắp rang, nấm, cần tây, măng, dừa, thơm (dứa), hạt, trái cây sấy, xơ múi cam, vỏ nho, vỏ táo"],
        ["<b>Đổi màu phân</b>", "Củ dền, phẩm màu đỏ, viên sắt (đen). Nếu không ăn những thứ này mà phân đỏ hoặc đen, đi khám trong ngày"],
    ]),
    "<p>Mỗi người phản ứng khác nhau. Bảng này để bạn biết nên để ý món nào, không phải danh sách cấm.</p>",
    h2(3, "hoi-trang", "Nếu bạn có hồi tràng ra da"),
    ul([
        "<b>Chất xơ</b>: ăn rau mềm nấu kỹ, trái cây bỏ vỏ bỏ hạt, tăng rất chậm. Các món dễ gây nghẹt tránh hẳn 4–6 tuần đầu, về sau ăn ít và nhai thật kỹ.",
        "<b>Nước</b>: chia đều cả ngày, có nước canh, cháo muối. Khi phân lỏng, uống cách bữa ăn khoảng 30 phút.",
        "<b>Muối</b>: thường cần nhiều muối hơn người khác, trừ khi suy tim, bệnh thận, tăng huyết áp. Hãy hỏi bác sĩ mức phù hợp.",
        "<b>Giờ ăn</b>: ăn đều, bớt ăn uống vào buổi tối để đêm ít phải dậy xả túi.",
        f"Phân ra nhiều, khát, tiểu ít: xem cách uống oresol trong bài {bai(B4, 'Hồi tràng ra da')}.",
    ]),
    h3("nghet-thuc-an", "Nghi nghẹt thức ăn: làm gì trước?"),
    fig("hmnt-nghet.svg", "Nghi nghẹt thức ăn ở hồi tràng ra da: việc làm được khi đau nhẹ và dấu hiệu phải đi cấp cứu", "Nghi nghẹt thức ăn: làm gì, khi nào đi viện? " + GRAPHIC),
    "<p>Dấu hiệu sớm: đau quặn từng cơn, phân đột nhiên loãng, trong, rất hôi, phun thành tia rồi ngưng; miệng sưng. "
    "Cách làm dưới đây <b>chỉ dành cho người đau nhẹ, chưa nôn, bụng chưa căng</b>:</p>",
    ul([
        "Ngưng thức ăn đặc. Uống từng ngụm nước ấm, nước canh, oresol nếu không buồn nôn.",
        "Nếu miệng sưng, thay đế có lỗ rộng hơn để không bị siết.",
        "Tắm nước ấm hoặc chườm ấm nhẹ, đi bộ chậm; nằm co gối vào ngực, đổi tư thế.",
        "Xoa nhẹ bụng quanh miệng.",
        "<b>Không</b> đưa bất cứ thứ gì vào miệng ruột, không uống thuốc nhuận tràng, không uống thuốc giảm đau để cố chịu.",
    ]),
    box("danger", "Đi cấp cứu ngay khi nghi nghẹt hoặc tắc",
        ul([
            "Hồi tràng <b>không ra gì trong 4–6 giờ</b> kèm đau quặn hoặc buồn nôn.",
            "Nôn, bụng chướng căng, đau dữ dội hoặc đau quặn kéo dài trên 2–3 giờ.",
            "Miệng sưng to hoặc sẫm màu.",
        ]) +
        "<p>Khi đó hãy ngưng cả ăn và uống. Không tự lái xe. Mang theo một bộ túi mới và danh sách thuốc. "
        "Không phải lần nào cũng do thức ăn: dính ruột sau mổ cũng gây tắc, nên đừng tự xử lý kéo dài.</p>"),
    h2(4, "dai-trang", "Nếu bạn có đại tràng ra da"),
    ul([
        "Sau giai đoạn hồi phục, ăn chất xơ như khuyến cáo chung, khoảng <b>20–35 g mỗi ngày</b>, nếu bác sĩ không hạn chế.",
        "Uống khoảng <b>1,5–2 lít nước mỗi ngày</b>, trừ khi phải hạn chế nước vì suy tim hoặc bệnh thận.",
        "Ăn nhạt như khuyến cáo chung cho người lớn.",
    ]),
    h3("tao-bon", "Táo bón"),
    "<p>Dấu hiệu: phân cứng từng cục, khó ra, đau quặn từng cơn, bụng đầy, túi trống lâu hơn thường ngày. Hãy uống thêm nước, thêm rau, trái cây, đi bộ, xoa bụng nhẹ. "
    "Thuốc giảm đau nhóm á phiện, viên sắt cũng gây táo bón: hỏi bác sĩ nếu bạn đang dùng. Hỏi bác sĩ trước khi uống thuốc nhuận tràng.</p>",
    "<p><b>Nếu túi trống quá 24 giờ so với nếp thường ngày kèm đau bụng hoặc nôn, đi viện ngay</b> vì có thể là tắc ruột.</p>",
    "<p><b>Người có hồi tràng hoặc đại tràng ngang ra da không tự dùng thuốc nhuận tràng.</b> Không ra phân ở hai loại này thường là do nghẹt hoặc tắc, và thuốc có thể gây mất nước nặng.</p>",
    h2(5, "mui-hoi", "Bớt hơi, bớt mùi"),
    ul([
        "Ăn chậm, ngậm miệng khi nhai, không dùng ống hút, không bỏ bữa. Nuốt hơi và để bụng trống lâu đều làm nhiều hơi.",
        "Ghi lại món ăn trong 1–2 tuần để tìm ra món làm nặng mùi với riêng bạn.",
        "Có thể nhỏ dung dịch khử mùi chuyên dụng vào trong túi.",
        "Thuốc khử mùi dạng uống có thể làm phân đen hoặc xanh và ảnh hưởng thuốc khác: hỏi bác sĩ, dược sĩ trước.",
        "Mùi lạ, rất hôi kéo dài trên 1 tuần: báo bác sĩ.",
    ]),
    h2(6, "benh-kem", "Khi có bệnh khác đi kèm"),
    table(["Bệnh", "Điều cần lưu ý"], [
        ["<b>Ung thư, nguy cơ tắc ruột</b>", "Bộ Y tế (2026): người bệnh có hậu môn nhân tạo hoặc có nguy cơ tắc ruột nên <b>hạn chế chất xơ không tan</b> (rau già, vỏ, hạt)"],
        ["<b>Đái tháo đường</b>", "Món làm đặc phân (cơm trắng, bánh mì trắng) làm đường huyết tăng nhanh. Oresol cũng có đường. Đo đường huyết sát hơn, hỏi bác sĩ về liều thuốc khi ăn ít"],
        ["<b>Suy tim, bệnh thận, tăng huyết áp</b>", "Không tự tăng muối, không tự uống thêm nhiều nước. Cần bác sĩ cho mức cụ thể"],
        ["<b>Hẹp miệng, từng nghẹt nhiều lần</b>", "Giữ chế độ mềm, ít xơ lâu hơn; cần khám để tìm chỗ hẹp"],
        ["<b>Đang hóa trị</b>", "Ăn chín uống sôi, theo dõi lượng phân mỗi ngày, bù nước sớm khi tiêu chảy"],
    ]),
    "<p>Đừng kiêng quá mức: nghiên cứu ở Anh và Úc (2026) cho thấy nhiều người có hồi tràng ra da kiêng khem kéo dài hơn mức cần thiết. "
    "Ăn thiếu làm chậm lành vết mổ, sụt cân và mệt mỏi. Nếu được, hãy xin gặp người làm dinh dưỡng của bệnh viện.</p>",
])
F3 = [
    ("Có hậu môn nhân tạo có ăn được rau sống, trái cây không?", "Được, sau 4–6 tuần và thêm từng chút. Bắt đầu bằng rau mềm nấu kỹ, trái cây bỏ vỏ bỏ hạt. Người có hồi tràng ra da cần nhai thật kỹ và tăng chậm hơn vì dễ nghẹt."),
    ("Có uống cà phê, rượu bia được không?", "Lượng ít thường được khi đã hồi phục. Cà phê, rượu bia có thể làm phân lỏng, nhiều hơi. Khi đang tiêu chảy hoặc phân ra nhiều thì nên ngưng. Hỏi bác sĩ nếu bạn đang hóa trị hoặc có bệnh gan."),
    ("Sao ăn món nào cũng thấy ra nguyên miếng trong túi?", "Vỏ, hạt, bắp, nấm thường khó tiêu nên ra nguyên là bình thường. Nếu thấy nhiều mẩu thức ăn khác còn nguyên, bạn đang nhai chưa đủ kỹ. Thấy viên thuốc còn nguyên thì báo bác sĩ."),
    ("Nhịn ăn để túi đỡ đầy khi đi ra ngoài có được không?", "Không nên. Bỏ bữa làm bụng nhiều hơi hơn, người mệt và dễ sụt cân. Hãy ăn bữa nhỏ, chọn món đã quen, xả túi trước khi đi."),
    ("Có nên uống men vi sinh không?", "Sữa chua dùng được nếu bạn hợp. Men vi sinh dạng gói hoặc viên thì nên hỏi bác sĩ trước, nhất là khi đang hóa trị hoặc suy giảm miễn dịch."),
    ("Bao lâu thì ăn lại bình thường?", "Phần lớn sau 4–6 tuần đã bắt đầu ăn lại nhiều món, rồi mở rộng dần trong vài tháng. Người đã cắt nhiều ruột non, đang hóa trị hoặc có chỗ hẹp cần lâu hơn và có thực đơn riêng."),
]

# ================================================================ BÀI 4: HỒI TRÀNG, MẤT NƯỚC, THUỐC
H4 = ("hmnt-luong-phan.svg", "Lượng phân mỗi ngày của hậu môn nhân tạo hồi tràng: 300–700 ml khi ổn định, trên 1.500 ml là quá nhiều", "Lượng phân mỗi ngày của hậu môn nhân tạo hồi tràng. " + GRAPHIC)
C4 = "".join([
    "<p>Hồi tràng là đoạn cuối của ruột non. Khi phân thoát ra ở đây, nó chưa đi qua đại tràng, nơi hút lại phần lớn nước và muối. "
    "Vì vậy, người có hồi tràng ra da dễ mất nước hơn hẳn người có đại tràng ra da. Tin tốt là phần lớn trường hợp phòng được, nếu biết đo, biết uống đúng thứ và biết xem lại thuốc.</p>",
    f"<p>Nếu bạn chưa rõ mình mang loại nào, hãy đọc {TQ}.</p>",
    box("info", "Nhớ nhanh",
        ul([
            "<b>Đo lượng phân mỗi ngày</b> trong những tuần đầu và mỗi khi phân loãng hơn.",
            "<b>Từ 1.200 ml trong 24 giờ</b>: gọi hỏi nơi đã mổ. <b>Trên 1.500 ml</b>, hoặc khát, tiểu ít, chóng mặt: khám trong ngày.",
            "Phân ra nhiều: <b>uống oresol từng ngụm</b>, bớt nước lọc, trà, cà phê, nước ngọt.",
            "Hỏi trước bác sĩ: <b>thuốc huyết áp, lợi tiểu</b> nào phải tạm ngưng khi phân ra nhiều.",
            "Thấy <b>viên thuốc còn nguyên trong túi</b>: chụp ảnh, báo bác sĩ.",
        ])),
    h2(1, "vi-sao", "Mất nước hay gặp đến mức nào?"),
    ul([
        "Gộp 71 nghiên cứu trên hơn 82.000 người (2022): khoảng <b>1 trong 5 người</b> phải nhập viện lại trong 30 ngày đầu; riêng mất nước chiếm khoảng <b>6%</b>.",
        "Mất nước lặp lại có hại cho thận. Vì vậy, thử máu kiểm tra chức năng thận là một phần của tái khám.",
        "Được dạy trước thì giảm rõ. Hội Phẫu thuật đại trực tràng Hoa Kỳ (ASCRS/SAGES 2022) <b>khuyến cáo mạnh</b> rằng người sắp làm hồi tràng ra da phải được hướng dẫn cách phòng mất nước. "
        "Ở một chương trình được dẫn trong khuyến cáo, tỉ lệ nhập viện lại vì mất nước giảm từ 15,5% xuống 0%.",
    ]),
    h2(2, "do-luong-phan", "Đo lượng phân thế nào?"),
    fig(*H4),
    ul([
        "<b>Cách 1</b>: xả túi vào ca nhựa có vạch chia dành riêng, ghi từng lần rồi cộng trong 24 giờ.",
        "<b>Cách 2</b>: lấy một túi cũ, đổ nước đến mức bạn hay xả, rồi đong lượng nước đó. Nhân với số lần xả trong ngày để ước lượng.",
        "Ghi kèm: độ loãng, số lần tiểu, màu nước tiểu, cân nặng buổi sáng.",
    ]),
    table(["Lượng trong 24 giờ", "Nghĩa là gì, làm gì"], [
        ["<b>Khoảng 300–700 ml</b>, sệt", "Mức thường gặp khi đã ổn định. Mục tiêu của UOAA là 600–900 ml"],
        ["<b>Từ 1.000 ml</b>", "New Zealand coi là mức cần cảnh giác. Xem lại đồ ăn, thức uống, thuốc mới"],
        ["<b>Từ 1.200 ml</b>", "UOAA (Hoa Kỳ) khuyên gọi bác sĩ. Bắt đầu uống theo mục 4 bên dưới"],
        ["<b>Trên 1.500 ml</b>", "Hướng dẫn của Anh coi là quá nhiều, cần xử trí trong 24 giờ. Đi khám trong ngày"],
    ]),
    "<p>Đừng chỉ nhìn con số. Nhóm chuyên gia quốc tế (2025) nhấn mạnh phải xem cả triệu chứng: người ra 1.000 ml mà chóng mặt, tiểu ít thì vẫn cần khám trong ngày.</p>",
    h2(3, "dau-hieu-mat-nuoc", "Dấu hiệu mất nước, mất muối"),
    ul([
        "<b>Sớm</b>: khát nhiều, khô miệng, tiểu ít, nước tiểu sậm, mệt.",
        "<b>Rõ</b>: chóng mặt khi đứng dậy, nhức đầu, buồn nôn, sụt cân nhanh trong vài ngày.",
        "<b>Thiếu muối, kali, magiê</b>: chuột rút, yếu cơ, tê, hồi hộp.",
        "<b>Nặng, gọi 115</b>: lơ mơ, ngất, gần như không có nước tiểu, thở gấp.",
    ]),
    "<p>Người lớn tuổi có thể ít cảm thấy khát. Với họ, hãy dựa vào số lần tiểu, cân nặng và sự tỉnh táo.</p>",
    h2(4, "uong-gi", "Uống gì khi phân ra nhiều?"),
    h3("vong-xoan", "Vì sao càng uống nước lọc càng khát?"),
    fig("hmnt-vong-xoan.svg", "Vòng xoắn mất nước: phân ra nhiều gây khát, uống nhiều nước lọc kéo thêm muối ra ruột, phân càng nhiều; oresol cắt vòng xoắn này", "Vòng xoắn mất nước và cách cắt. " + GRAPHIC),
    "<p>Ruột non hút nước tốt nhất khi có <b>muối và đường đi cùng nhau với tỉ lệ đúng</b>. Nước lọc, trà, cà phê có rất ít muối, nên khi uống nhiều, cơ thể lại đẩy thêm muối ra lòng ruột, nước đi theo và phân càng nhiều. "
    "Nước ngọt, nước ép đậm đặc thì kéo nước vào ruột theo cách khác. Oresol có đủ muối và đường nên cắt được vòng xoắn này.</p>",
    fig("hmnt-uong-gi.svg", "Nên uống oresol từng ngụm và hạn chế nước lọc, nước ngọt, rượu bia khi phân qua hậu môn nhân tạo ra quá nhiều", "Uống gì khi phân ra quá nhiều. " + GRAPHIC),
    ul([
        "Pha oresol <b>đúng lượng nước ghi trên gói</b>, không pha đặc hoặc loãng hơn, không chia nhỏ gói. Dùng trong 24 giờ sau khi pha.",
        "Uống <b>từng ngụm nhỏ, rải đều</b>. Uống ừng ực một ly lớn làm phân ra nhiều hơn.",
        "Tạm giảm nước lọc, trà, cà phê, nước ngọt. Các hướng dẫn thường giới hạn nhóm này còn khoảng <b>500–1.000 ml mỗi ngày</b> khi phân ra quá nhiều; mức cụ thể do bác sĩ quyết định.",
        "<b>Đừng nhịn uống</b>, và đừng chờ đến khi khát mới uống.",
        "Người suy tim, bệnh thận, đái tháo đường: gọi bác sĩ sớm hơn, vì oresol có muối, kali và đường.",
    ]),
    "<p>Khi phân ra rất nhiều, bệnh viện có thể dùng dung dịch mặn hơn oresol thường. Loại này cần bác sĩ kê và chỉ cách pha, bạn không nên tự pha muối đường ở nhà.</p>",
    h2(5, "phan-ra-nhieu", "Phân đột nhiên ra nhiều: các bước xử trí"),
    h3("o-nha", "Ở nhà, trong vài giờ đầu"),
    ul([
        "Bắt đầu đo và ghi. Chuyển sang oresol từng ngụm.",
        "Ăn món làm đặc phân: cơm trắng, cháo muối, chuối, khoai tây bỏ vỏ, bánh mì trắng. Ngưng đồ chiên, sữa, rượu bia, cà phê.",
        "Nghĩ lại 48 giờ qua: món ăn lạ, kháng sinh hoặc thuốc mới, người nhà bị tiêu chảy, túi trống bất thường trước đó.",
        "Không tự uống thuốc cầm tiêu chảy khi có sốt, đau bụng, nôn hoặc phân có máu.",
        "Đến mốc 1.500 ml, hoặc có dấu hiệu mất nước: đi khám trong ngày.",
    ]),
    h3("o-benh-vien", "Ở bệnh viện, bác sĩ thường làm gì?"),
    ul([
        "<b>Tìm nguyên nhân</b>: nhiễm trùng ruột, bán tắc ruột, ổ viêm trong bụng, ruột non còn ngắn, bệnh viêm ruột tái phát, thuốc.",
        "<b>Thử máu, nước tiểu</b>: natri, kali, magiê, chức năng thận.",
        "<b>Bù dịch</b> bằng đường uống hoặc truyền. Bù magiê nếu thiếu.",
        "<b>Xem lại thuốc</b>, rồi cân nhắc thuốc làm chậm ruột như loperamide, đôi khi thêm thuốc giảm tiết dạ dày.",
    ]),
    "<p>Nói thật về bằng chứng: loperamide được các hướng dẫn khuyên dùng và một tổng hợp năm 2026 ghi nhận giảm khoảng 20–30% lượng phân. "
    "Nhưng một tổng quan các nghiên cứu năm 2024 lại chưa thấy khác biệt rõ giữa thuốc và nhóm chứng. Vì vậy, thuốc chỉ là một phần; uống đúng và tìm nguyên nhân vẫn là chính.</p>",
    h2(6, "thuoc-can-hoi", "Thuốc cần hỏi bác sĩ trước khi ra viện"),
    box("danger", "Thuốc huyết áp và lợi tiểu: hỏi trước, đừng đợi đến lúc mất nước",
        "<p>Người đang uống <strong>thuốc huyết áp nhóm ức chế men chuyển, chẹn thụ thể angiotensin</strong> (tên thường tận cùng là “-pril”, “-sartan”) hoặc <strong>thuốc lợi tiểu</strong> dễ mất nước nặng và hại thận hơn. "
        "Trong nghiên cứu trên 3.252 người ở Thụy Điển, 12,9% người dùng các thuốc này từ trước mổ phải nhập viện lại vì mất nước trong 90 ngày, so với 4,7% ở người không dùng.</p>"
        "<p>Hãy hỏi: “<strong>Nếu phân ra nhiều thì tôi tạm ngưng thuốc nào, bao lâu, khi nào uống lại?</strong>” Không tự ngưng khi đang khỏe.</p>"),
    "<p>Người cao tuổi, bệnh thận, đái tháo đường, đang hóa trị, đã cắt bớt ruột non cũng cần theo dõi sát hơn.</p>",
    h3("thuoc", "Vì sao thuốc có thể kém tác dụng?"),
    "<p>Thuốc uống đi qua ruột ngắn hơn nên có thể chưa kịp tan. Trong một khảo sát 50 người ở Đức, 22% từng thấy viên thuốc còn nguyên trong túi, và hơn 60% chưa từng được dặn về việc này.</p>",
    table(["Tình huống", "Nên làm"], [
        ["<b>Viên thuốc còn nguyên trong túi</b>", "Chụp ảnh, ghi tên thuốc, báo bác sĩ hoặc dược sĩ. Không tự uống bù"],
        ["<b>Viên phóng thích kéo dài, viên bao tan trong ruột</b>", "Tên hay có chữ XR, SR, ER, MR, retard. Có thể tác dụng kém. Hỏi đổi sang dạng tan nhanh hoặc dạng nước. <b>Không nghiền, không bẻ</b> hai loại này"],
        ["<b>Loperamide</b> (cầm tiêu chảy)", "Chỉ dùng khi bác sĩ kê, sau khi đã loại trừ nhiễm trùng và tắc ruột. Thường uống trước bữa ăn 30–60 phút"],
        ["<b>Thuốc làm phân ra nhiều hơn</b>", "Nhuận tràng, metformin, metoclopramide, một số kháng sinh, thuốc có magiê. Báo bác sĩ nếu phân loãng sau khi mới dùng. Không tự bỏ thuốc đái tháo đường"],
        ["<b>Giảm đau kháng viêm</b>", "Ibuprofen, diclofenac và các thuốc cùng nhóm: tránh khi phân ra nhiều hoặc đang thiếu nước vì dễ hại thận"],
        ["<b>Thuốc giảm tiết axit dạ dày</b> dùng lâu", "Có thể góp phần làm thiếu magiê. Hỏi có cần thử magiê máu không"],
        ["<b>Thuốc tránh thai uống</b>", "Có thể hấp thu kém. Hỏi bác sĩ về cách ngừa thai khác"],
        ["<b>Thuốc xổ trước nội soi</b>", "Nói rõ mình có hồi tràng ra da. Không uống theo phác đồ thông thường"],
    ]),
    "<p>Mỗi lần khám hoặc mua thuốc, hãy nói câu này trước tiên: “<b>Tôi có hậu môn nhân tạo ở hồi tràng</b>”.</p>",
    h2(7, "hoa-tri", "Khi đang hóa trị"),
    "<p>Bộ Y tế hướng dẫn so sánh lượng phân mỗi ngày với <b>trước khi bắt đầu hóa trị</b> để phát hiện tiêu chảy, và bù bằng oresol hoặc nước cháo muối. "
    "Vì vậy, hãy ghi lại lượng phân của mình trong vài ngày trước khi truyền thuốc. Gọi nơi điều trị ngay khi phân tăng rõ so với mức đó, hoặc khi <b>sốt từ 38°C</b>.</p>",
    h2(8, "theo-doi-lau-dai", "Theo dõi lâu dài"),
    ul([
        "<b>Trong 2 tuần đầu sau ra viện</b>: tái khám, thử điện giải và chức năng thận.",
        "<b>Mỗi năm</b>, nếu mang lâu: vitamin B12, công thức máu, chức năng thận, điện giải. Quan trọng hơn khi đã cắt đoạn cuối ruột non.",
        "<b>Mùa nóng, đi xa, sốt, tiêu chảy</b>: tăng theo dõi, luôn có oresol trong nhà và trong túi xách.",
        f"<b>Nếu là loại dự kiến tạm thời</b>: chủ động hỏi ngày đóng lại. Xem bài {bai(B7, 'Đóng hậu môn nhân tạo')}.",
    ]),
    box("danger", "Đi cấp cứu ngay",
        ul([
            "Lơ mơ, ngất, lả người, gần như không có nước tiểu.",
            "Không ra gì trong 4–6 giờ kèm đau quặn hoặc buồn nôn.",
            "Nôn liên tục, không uống được.",
            "Miệng tím sậm hoặc đen.",
        ]) + f"<p>Xem thêm {NGUYHIEM}.</p>"),
])
F4 = [
    ("Hồi tràng ra da mỗi ngày ra bao nhiêu là bình thường?", "Khi đã ổn định, thường khoảng 300–700 ml, sệt. Những ngày đầu sau mổ có thể nhiều hơn. Từ 1.200 ml nên gọi hỏi bác sĩ; trên 1.500 ml trong 24 giờ cần khám trong ngày."),
    ("Phân lỏng nhiều có nên uống thật nhiều nước lọc?", "Không. Uống quá nhiều nước lọc làm ruột mất thêm muối và phân ra nhiều hơn. Hãy uống oresol pha đúng cách từng ngụm, giảm nước lọc, trà, cà phê, nước ngọt, và đi khám khi đến mốc cảnh báo."),
    ("Không có oresol thì uống gì tạm?", "Cháo muối loãng hoặc nước canh có muối, uống từng ngụm trong lúc nhờ người đi mua oresol. Không tự pha muối đường áng chừng vì dễ sai tỉ lệ. Nên trữ sẵn oresol trong nhà."),
    ("Uống nước dừa thay oresol được không?", "Nước dừa có kali nhưng ít muối natri nên không thay được oresol khi phân ra nhiều. Người bệnh thận hoặc đang dùng thuốc giữ kali cần hỏi bác sĩ trước khi uống nước dừa."),
    ("Có tự uống loperamide được không?", "Không nên tự dùng. Thuốc nguy hiểm nếu phân nhiều là do nhiễm trùng hoặc bán tắc ruột. Khi bác sĩ kê, thuốc thường uống trước bữa ăn 30–60 phút và theo đúng liều."),
    ("Có hồi tràng ra da, ăn mặn hơn có hại huyết áp không?", "Nhiều người cần thêm muối vì mất muối qua phân, nhưng người tăng huyết áp, suy tim, bệnh thận thì phải hỏi bác sĩ mức cụ thể. Đừng tự tăng muối khi chưa được xem xét."),
]

# ================================================================ BÀI 5: BIẾN CHỨNG
H5 = ("hmnt-bien-chung.svg", "Tám biến chứng nhìn thấy được của hậu môn nhân tạo: hoại tử, tách mép, áp xe, rát da, tụt, sa ruột, thoát vị, hẹp", "Tám biến chứng có thể nhìn thấy. " + GRAPHIC)
C5 = "".join([
    "<p>Tùy nghiên cứu, khoảng <b>20–70%</b> người mang hậu môn nhân tạo gặp ít nhất một biến chứng. Con số này nghe đáng lo, nhưng phần lớn là rát da, rò túi, thoát vị nhẹ và xử trí được nếu phát hiện sớm. "
    "Điều quan trọng là phân biệt <b>việc có thể hẹn khám</b> với <b>việc phải đi ngay</b>.</p>",
    f"<p>{GOI} Phần biến chứng và cách xử trí dưới đây lấy quy trình của Bộ Y tế (Quyết định 4491) làm khung, rồi bổ sung hướng dẫn quốc tế.</p>",
    box("danger", "Đi cấp cứu ngay khi có một trong các dấu hiệu",
        ul([
            "Miệng <b>tím sậm, xanh hoặc đen</b>.",
            "<b>Đau bụng dữ dội, nôn, bụng chướng, túi trống.</b> Hồi tràng: không ra gì 4–6 giờ kèm đau quặn hoặc buồn nôn.",
            "Khối sa hoặc khối phồng <b>cứng, đau, không đẩy vào được</b>.",
            "<b>Chảy máu nhiều</b> hoặc ấn 10 phút không cầm.",
            "Lơ mơ, ngất, lả người, gần như không có nước tiểu.",
        ]) + f"<p>Xem thêm {NGUYHIEM}.</p>"),
    fig(*H5),
    h2(1, "ai-de-bi", "Ai dễ gặp biến chứng?"),
    ul([
        "Mổ cấp cứu, không kịp đánh dấu vị trí.",
        "Trên 60 tuổi, béo phì, đái tháo đường, hút thuốc, suy dinh dưỡng, dùng corticoid.",
        "Bệnh viêm ruột, xạ trị vùng bụng chậu, ho hoặc táo bón kéo dài.",
        "Chưa được dạy kỹ cách tự chăm sóc. Tại Bệnh viện Đại học Y Dược Cần Thơ, chỉ 31,1% người bệnh có kiến thức tốt về nhận biết và xử trí biến chứng.",
    ]),
    h2(2, "mau-sac", "Đọc màu của miệng"),
    fig("hmnt-mau-sac.svg", "Màu của miệng hậu môn nhân tạo: hồng đỏ ẩm là bình thường, nhợt cần báo bác sĩ, tím sậm và đen là cấp cứu", "Màu của miệng nói lên điều gì? " + GRAPHIC),
    "<p>Màu là dấu hiệu quan trọng nhất trong những ngày đầu, vì nó cho biết máu có nuôi đủ đoạn ruột hay không. Nhìn dưới ánh sáng trắng, chụp ảnh cùng một góc mỗi ngày trong tuần đầu. "
    "Nếu nghi ngờ, <b>đừng chờ đến sáng</b>.</p>",
    h2(3, "bien-chung-som", "Biến chứng sớm: trong khoảng 30 ngày đầu"),
    table(["Biến chứng và dấu hiệu", "Xử trí"], [
        ["<b>Hoại tử</b> (thiếu máu nuôi)<br>Mất màu hồng bóng, nhợt, có chấm đen, rồi tím đen. Hay xuất hiện trong 24 giờ đầu đến vài ngày đầu", "<b>Cấp cứu.</b> Bộ Y tế: phải phát hiện sớm và mổ làm lại. Nếu chỉ hoại tử nông trên mặt da, bác sĩ có thể theo dõi sát"],
        ["<b>Nhiễm khuẩn, áp xe</b><br>Ngày thứ 5–6: da đỏ, sưng, đau, sốt 38–38,5°C", "<b>Khám trong ngày</b> để mở chỉ khâu, dẫn lưu mủ"],
        ["<b>Rò phân ra da</b><br>1–2 tuần sau mổ, áp xe vỡ thành lỗ rò cạnh miệng", "<b>Khám trong ngày.</b> Có thể cần rạch rộng hoặc làm lại"],
        ["<b>Tách mép</b> giữa miệng và da<br>Khe hở quanh miệng, thường trong 1–3 tuần", "<b>Khám trong ngày.</b> Đa số lành bằng chăm sóc vết thương, đế phủ kín khe hở"],
        ["<b>Tụt</b><br>Miệng thấp dưới mặt da từ 0,5 cm trở lên, rò liên tục", "<b>Khám trong ngày.</b> Có thể dùng đế lồi và đai; mổ lại khi hẹp, hoại tử hoặc tụt sâu vào bụng"],
        ["<b>Tắc ruột sớm</b><br>2–3 tuần sau mổ, khi hậu môn nhân tạo đã hoạt động tốt: đau quặn, nôn, chướng, không ra phân và hơi", "<b>Cấp cứu</b>"],
        ["<b>Phân ra quá nhiều, mất nước</b><br>Hồi tràng ra trên 1.500 ml trong 24 giờ, khát, tiểu ít", f"<b>Khám trong ngày.</b> Xem bài {bai(B4, 'Hồi tràng ra da')}"],
    ]),
    h2(4, "thoat-vi", "Thoát vị quanh miệng"),
    fig("hmnt-thoat-vi.svg", "Phân biệt thoát vị quanh miệng (ruột đẩy ra dưới da làm bụng phồng) và sa ruột (ruột lộn ra ngoài qua miệng)", "Thoát vị và sa ruột khác nhau thế nào? " + GRAPHIC),
    "<p>Ruột đẩy ra dưới da qua chỗ yếu của thành bụng, làm bụng phồng quanh miệng khi đứng hoặc ho. Đây là biến chứng muộn hay gặp nhất: khoảng <b>30% sau 1 năm, 40% sau 2 năm</b> và tăng dần theo thời gian. "
    "Phần lớn chỉ thấy cộm, khó dán túi và <b>không cần mổ</b>.</p>",
    h3("song-chung", "Khi đã có thoát vị"),
    ul([
        "<b>Đo lại miệng khi đứng</b>, dùng đế mềm, bản rộng để đỡ rò.",
        "<b>Đai hoặc quần nâng bụng</b> giúp dễ chịu và gọn hơn. Đeo khi đang nằm, sau khi nằm nghỉ vài phút cho khối phồng xẹp; chọn loại không khoét lỗ, tháo ra nếu đau, trầy da. "
        "Chưa có bằng chứng đai làm thoát vị ngưng to thêm.",
        "<b>Vẫn nên vận động.</b> Một thử nghiệm nhỏ ở Anh (HALT, 2023) cho thấy chương trình tập có hướng dẫn kéo dài 12 tuần là an toàn và người bệnh theo được, dù chưa đủ lớn để kết luận về hiệu quả.",
        "<b>Mổ</b> khi đau nhiều, tắc ruột tái diễn hoặc không thể dán túi. Thoát vị có thể tái phát sau mổ.",
    ]),
    h3("phong-thoat-vi", "Giảm nguy cơ từ sớm"),
    ul([
        "Giữ cân nặng, bỏ thuốc lá, chữa ho và táo bón, không mang vác nặng trong 6–8 tuần đầu.",
        f"<b>Tập cơ bụng nhẹ</b>: một phân tích gộp năm 2025 thấy người tập ít bị thoát vị hơn, nhưng chỉ dựa trên 3 nghiên cứu và kết quả chưa đồng đều. Cách tập có trong bài {bai(B6, 'Sống với hậu môn nhân tạo', '#tap-co-bung')}.",
        "<b>Lưới dự phòng đặt ngay lúc mổ</b>: Hội Thoát vị châu Âu (2023) khuyến cáo mạnh cho người có nguy cơ cao, và khuyến cáo có điều kiện cho người làm hậu môn nhân tạo đại tràng đầu tận còn sống lâu dài. Hãy hỏi bác sĩ phẫu thuật nếu bạn sắp mổ.",
    ]),
    h2(5, "sa-ruot", "Sa ruột"),
    "<p>Ruột thò dài ra ngoài như ống tay áo lộn trái. Hay gặp nhất ở <b>đại tràng ngang kiểu quai</b> (tới 30%), ít gặp hơn ở đại tràng khác (2–10%) và hồi tràng (2–3%). "
    "Nhìn đáng sợ nhưng thường không nguy hiểm nếu <b>vẫn hồng, vẫn ra phân, không đau</b>.</p>",
    ul([
        "<b>Nằm ngửa, thả lỏng.</b> Đắp gạc lạnh, ẩm trong vài phút (bọc đá trong khăn, không để đá chạm thẳng vào ruột). Ruột bớt sưng thường tự co lại.",
        "Nếu đã được hướng dẫn, dùng khăn ẩm và lòng bàn tay ấn nhẹ, đều để đưa ruột vào. Không cố khi thấy đau.",
        "Cắt lỗ đế rộng hơn, dùng túi lớn, bôi trơn trong túi để ruột không bị cọ trầy.",
        "Đi khám trong ngày nếu mới bị lần đầu. <b>Cấp cứu nếu ruột tím sẫm, đau, không ra phân, nôn, hoặc khối sa cứng không đẩy vào được.</b>",
    ]),
    "<p>Bộ Y tế: với loại vĩnh viễn, cắt bỏ phần sa và làm lại; với loại tạm thời, xử trí cùng lúc với phẫu thuật bệnh chính.</p>",
    h2(6, "hep-tut", "Hẹp và tụt"),
    h3("hep", "Hẹp miệng"),
    "<p>Phân ra nhỏ như sợi, đau khi ra phân, hơi kêu to, táo bón rồi ra ồ ạt. Bộ Y tế nêu cách xử trí là <b>nong</b>, không được thì mổ làm lại. "
    "Việc nong bằng ngón tay hoặc que phải do bác sĩ chỉ định và hướng dẫn, vì nong có thể làm xơ sẹo và hẹp nặng hơn. Trong lúc chờ khám, ăn mềm và uống đủ nước. Không ra phân là phải đi cấp cứu.</p>",
    h3("tut", "Tụt muộn"),
    f"<p>Hay gặp khi tăng cân hoặc sẹo co kéo. Miệng nằm sát hoặc thấp hơn da nên phân luồn dưới đế. Phần lớn xử trí bằng đế lồi, đai và lấp chỗ lõm. Xem cách tìm chỗ rò trong bài {bai(B2, 'Thay túi và chăm sóc da', '#tui-bi-ro')}.</p>",
    h2(7, "chay-mau", "Chảy máu"),
    ul([
        "<b>Rớm máu khi lau</b>: ấn nhẹ khăn ẩm sạch, thường tự hết.",
        "<b>Chảy thành dòng từ mép miệng</b>: ấn gạc sạch liên tục 10 phút, không mở ra xem. Không cầm thì đi cấp cứu.",
        "<b>Máu từ trong lòng ruột, máu lẫn phân, phân đen</b>: đi khám trong ngày; ra nhiều, chóng mặt thì gọi 115.",
        "<b>Người xơ gan</b> có thể chảy máu nhiều do giãn tĩnh mạch quanh miệng: cần cấp cứu dù đã tạm cầm, vì dễ chảy lại.",
        "Đang uống thuốc chống đông, chống kết tập tiểu cầu: báo bác sĩ, không tự ngưng thuốc.",
    ]),
    h2(8, "da-va-u-hat", "Da rát, u hạt, loét"),
    f"<p>Đây là nhóm biến chứng hay gặp nhất. Bộ Y tế nêu nguyên nhân là do phân hoặc do hồ dán, và cách xử trí là thay dụng cụ, vệ sinh sạch quanh miệng. "
    f"Cách nhìn vị trí vết đỏ để đoán nguyên nhân và cách chữa da trợt có trong bài {bai(B2, 'Thay túi và chăm sóc da', '#da-rat')}.</p>",
    h2(9, "khi-nao-kham", "Xếp mức độ: khám khi nào?"),
    table(["Mức", "Gồm những gì"], [
        ["<b>Hẹn khám trong tuần</b>", "Da rát không đỡ, túi rò quá 2–3 ngày, bụng phồng mềm, không đau, phân nhỏ dần, u hạt"],
        ["<b>Khám trong ngày</b>", "Khe hở quanh miệng, da sưng nóng đỏ đau, sốt từ 38°C, tụt mới xuất hiện, sa lần đầu, máu lẫn phân, hồi tràng ra trên 1.500 ml"],
        ["<b>Cấp cứu ngay</b>", "Miệng tím hoặc đen, đau dữ dội, nôn, chướng, túi trống, khối phồng cứng đau, chảy máu không cầm, lơ mơ"],
    ]),
    "<p>Khi đi khám, hãy mang theo ảnh chụp mỗi ngày, bộ túi đang dùng, danh sách thuốc và giấy ra viện.</p>",
])
F5 = [
    ("Miệng hậu môn nhân tạo màu gì là nguy hiểm?", "Tím sậm, xanh hoặc đen là cấp cứu vì ruột thiếu máu nuôi. Nhợt hẳn đi cũng cần báo bác sĩ trong ngày. Màu bình thường là hồng đến đỏ, bóng và ẩm."),
    ("Bụng phồng quanh hậu môn nhân tạo có phải mổ không?", "Đó thường là thoát vị, phần lớn không cần mổ. Bạn nên khám trong tuần để được đo lại đế và chọn đai. Đi cấp cứu nếu khối phồng cứng, đau, không xẹp khi nằm, kèm nôn hoặc không ra phân."),
    ("Ruột thò dài ra ngoài thì làm gì trước tiên?", "Nằm ngửa, thả lỏng, đắp gạc lạnh ẩm vài phút. Nếu ruột vẫn hồng, vẫn ra phân, không đau, hãy đi khám trong ngày khi mới bị lần đầu. Nếu ruột tím, đau, nôn hoặc không ra phân, đi cấp cứu ngay."),
    ("Có tự nong hậu môn nhân tạo bằng ngón tay được không?", "Không tự làm. Nong sai cách có thể chảy máu, thủng ruột hoặc làm sẹo xơ và hẹp thêm. Chỉ làm khi bác sĩ chỉ định và đã hướng dẫn trực tiếp."),
    ("Đang có hậu môn nhân tạo mà sốt 38°C thì sao?", "Trong những tuần đầu sau mổ hoặc khi đang hóa trị, sốt từ 38°C cần khám trong ngày. Sốt kèm đau bụng tăng, nôn, bụng chướng hoặc lơ mơ thì đi cấp cứu."),
    ("Biến chứng muộn có thể xuất hiện sau bao lâu?", "Bất cứ lúc nào, kể cả sau nhiều năm. Thoát vị tăng dần theo thời gian, nên người mang lâu dài vẫn cần khám lại hậu môn nhân tạo mỗi năm."),
]

# ================================================================ BÀI 6: SỐNG VỚI HẬU MÔN NHÂN TẠO
H6 = ("hmnt-van-dong.svg", "Mốc vận động sau mổ làm hậu môn nhân tạo: tuần đầu đi bộ ngắn, 6 tuần đi bộ 30–45 phút, sau 12 tuần vận động mạnh dần", "Mốc vận động sau mổ. " + GRAPHIC)
C6 = "".join([
    "<p>“Từ nay còn đi đâu được nữa?” là câu nhiều người bệnh tự hỏi khi nhìn thấy hậu môn nhân tạo lần đầu. "
    "Khảo sát 87 người bệnh tại Bệnh viện Nhân dân Gia Định (2026) cho câu trả lời khá lạc quan: điểm chất lượng sống trung bình <b>8,26 trên 10</b>, và người mang càng lâu thì thích nghi càng tốt. "
    "Điểm thấp nhất là phần xã hội (7,02): hơn 4 trong 10 người chủ yếu ở nhà.</p>",
    "<p>Bài này giúp bạn trở lại từng việc: vận động, tắm, đi làm, đi xa, chuyện vợ chồng, và giúp người nhà chăm sóc mà không kiệt sức.</p>",
    box("info", "Nhớ nhanh",
        ul([
            "Đi bộ từ <b>5–10 phút mỗi ngày</b>, tăng dần đến 30–45 phút vào khoảng tuần thứ 6.",
            "<b>Không mang vác nặng trong 6–8 tuần đầu.</b> Vận động mạnh thường từ tuần 12.",
            "Tắm vòi sen được, có túi hoặc không. Bơi được khi vết mổ đã lành.",
            "Đi xa: mang <b>gấp đôi</b> số túi dự tính, để trong hành lý xách tay.",
            "Buồn chán kéo dài <b>trên 2 tuần</b>, mất ngủ, không muốn gặp ai: tìm hỗ trợ tâm lý.",
        ])),
    h2(1, "van-dong", "Vận động trở lại theo từng mốc"),
    fig(*H6),
    table(["Thời điểm", "Làm gì"], [
        ["<b>Vài ngày đầu</b>", "Ngồi dậy, đi quanh giường, tập cơ bụng nhẹ từ ngày 3–4 nếu bác sĩ đồng ý"],
        ["<b>Tuần 1–6</b>", "Đi bộ 5–10 phút mỗi ngày, tăng dần đến 30–45 phút. Không mang vác nặng, không hút bụi, không giặt vắt đồ ướt nặng"],
        ["<b>Tuần 6–12</b>", "Thêm việc nhà vừa sức, đạp xe nhẹ, bơi khi vết mổ đã lành. Chưa gập bụng, chưa plank"],
        ["<b>Từ tuần 12</b>", "Phần lớn trở lại vận động đều đặn. Tăng mức nặng từ từ, dừng khi thấy đau hoặc phồng quanh miệng"],
    ]),
    "<p>Hai việc cần hỏi bác sĩ trước: <b>nâng tạ nặng</b> vì dễ gây thoát vị, và <b>thể thao đối kháng</b> vì va đập mạnh có thể làm tổn thương miệng. Có loại tấm che bảo vệ dành cho người chơi thể thao.</p>",
    h3("tap-co-bung", "Bốn bài tập cơ bụng nhẹ"),
    fig("hmnt-bai-tap.svg", "Bốn bài tập cơ bụng nhẹ sau mổ: hóp bụng khi nằm, nâng nhẹ chậu, nghiêng gối hai bên, hóp bụng khi đứng tựa tường", "Bốn bài tập theo hướng dẫn của Anh. " + GRAPHIC),
    ul([
        "<b>Hóp bụng khi nằm</b>: nằm ngửa, gối gập. Hít vào bằng mũi, khi thở ra hóp nhẹ rốn về phía lưng, giữ 3 giây.",
        "<b>Nghiêng chậu</b>: hóp bụng, ép thắt lưng xuống giường, nhấc nhẹ mông, giữ 3 giây.",
        "<b>Nghiêng gối</b>: hóp bụng, hạ hai gối sang một bên đến mức thấy dễ chịu, đưa về giữa, đổi bên.",
        "<b>Hóp bụng khi đứng</b>: tựa lưng vào tường, hóp bụng, giữ 3 giây.",
    ]),
    "<p>Hướng dẫn của Anh khuyên tập mỗi động tác khoảng 5 lần mỗi ngày, duy trì đến 12 tuần sau mổ. Tập không được đau. "
    "Một phân tích gộp năm 2025 thấy người tập ít bị thoát vị quanh miệng hơn; tuy vậy, kết quả chỉ dựa trên 3 nghiên cứu và chưa đồng đều. Bài tập nhẹ, không tốn tiền, nên vẫn đáng làm khi bác sĩ đồng ý.</p>",
    h2(2, "sinh-hoat", "Tắm, bơi, mặc, ngủ"),
    table(["Việc", "Lời khuyên"], [
        ["<b>Tắm</b>", "Tắm vòi sen được, có túi hoặc không có túi. Nước không chảy vào ruột. Không xịt mạnh thẳng vào miệng"],
        ["<b>Bơi</b>", "Được khi vết mổ đã lành. Xả túi trước, kiểm tra mép đế; có thể dán thêm viền bảo vệ. Đồ bơi sẫm màu, có hoa văn che túi tốt hơn"],
        ["<b>Quần áo</b>", "Mặc gần như trước. Tránh cạp quần, thắt lưng siết ngang miệng. Quần lót cạp cao giúp giữ túi gọn"],
        ["<b>Ngủ</b>", "Xả túi trước khi ngủ, bớt ăn uống sát giờ ngủ. Người có hồi tràng ra da có thể phải dậy xả túi một lần"],
        ["<b>Tiếng kêu, mùi</b>", f"Phần lớn chỉ mình bạn nghe thấy. Túi dán kín thì không lọt mùi. Cách bớt hơi có trong bài {bai(B3, 'Ăn uống', '#mui-hoi')}"],
    ]),
    h2(3, "di-lam", "Đi làm và lái xe"),
    ul([
        "<b>Việc nhẹ, văn phòng</b>: trở lại khi đủ sức, theo hẹn của bác sĩ. Để sẵn một bộ túi dự phòng ở nơi làm việc.",
        "<b>Việc nặng</b>: xin đổi việc tạm thời trong vài tháng đầu. Hỏi về quần hoặc đai nâng bụng.",
        "<b>Nói với ai?</b> Bạn không bắt buộc phải kể với cả cơ quan. Nên cho một người tin cậy hoặc quản lý trực tiếp biết, để tiện xin nghỉ, đi vệ sinh, tránh việc nặng.",
        "<b>Lái ô tô</b>: hướng dẫn của Anh khuyên chờ khoảng 4 tuần sau mổ nội soi, 6 tuần sau mổ mở, và khi vết mổ đã lành. Trước khi lái lại, hãy thử xem phanh gấp có đau không. Dây an toàn không đè thẳng lên miệng.",
        "<b>Đi xe máy</b>: hướng dẫn trên viết cho ô tô. Hãy hỏi bác sĩ phẫu thuật trước, nhất là khi phải dắt xe, chở nặng.",
    ]),
    "<p>Không phải ai cũng quay lại công việc cũ ngay. Một khảo sát ở Trung Quốc trên 293 người mang hậu môn nhân tạo vĩnh viễn chỉ thấy gần 30% đã đi làm lại; người ít biến chứng và chấp nhận tốt hơn thì trở lại nhiều hơn. "
    "Vì vậy, chăm sóc da và tinh thần cũng chính là chuẩn bị để đi làm.</p>",
    h2(4, "di-xa", "Đi xa, đi máy bay"),
    fig("hmnt-di-xa.svg", "Danh sách đồ mang theo khi đi xa: gấp đôi số túi, đế cắt sẵn lỗ, khăn và túi rác, oresol, thuốc, giấy tóm tắt bệnh", "Túi đồ khi đi xa. " + GRAPHIC),
    ul([
        "Mang <b>gấp đôi</b> số túi dự tính, chia hai nơi, luôn có một bộ trong hành lý xách tay.",
        "<b>Cắt sẵn lỗ đế</b> ở nhà vì kéo có thể không được mang lên máy bay.",
        "Để túi ở chỗ mát, không để trong cốp xe hoặc nơi nắng chiếu.",
        "Mang oresol, thuốc đang uống và giấy tóm tắt bệnh: loại hậu môn nhân tạo, ngày mổ, số điện thoại nơi mổ.",
        "Ăn món quen, uống nước đóng chai hoặc đun sôi. Người có hồi tràng ra da bị tiêu chảy khi đi xa cần xử trí sớm hơn người khác.",
        "Xả túi trước khi lên xe, lên máy bay. Chọn chỗ ngồi gần lối đi.",
    ]),
    h2(5, "chuyen-vo-chong", "Chuyện vợ chồng"),
    "<p>Hậu môn nhân tạo không cản trở quan hệ khi cơ thể đã hồi phục. Khó khăn thường đến từ mặc cảm về cơ thể, sợ rò, sợ đau, và từ chính cuộc mổ.</p>",
    ul([
        "Nói với nhau trước. Cho bạn đời xem túi và miệng khi bạn đã sẵn sàng, để cả hai bớt sợ.",
        "Xả túi trước, dùng túi nhỏ hoặc che bằng vải, chọn tư thế không đè lên miệng.",
        "<b>Không bao giờ đưa vật gì vào miệng ruột.</b>",
        "Mổ hoặc xạ trị vùng chậu có thể gây <b>rối loạn cương, khô rát, đau</b>. Đây là di chứng điều trị được. Nhiều người không được nhân viên y tế hỏi đến, nên bạn hãy chủ động nói.",
        "Đang hóa trị hoặc còn tuổi sinh con: hỏi về cách ngừa thai. Thuốc tránh thai uống có thể kém tác dụng khi có hồi tràng ra da.",
    ]),
    h2(6, "tam-ly", "Khi thấy buồn, ngại, xấu hổ"),
    "<p>Tránh nhìn miệng, sợ người khác biết, khóc một mình trong những tuần đầu là phản ứng thường gặp, không phải yếu đuối. Các hướng dẫn khuyên hỏi thăm và đánh giá chuyện này ngay từ lần tái khám đầu tiên, chứ không đợi người bệnh tự nói ra.</p>",
    ul([
        "<b>Đi từng bước nhỏ</b>: nhìn miệng, chạm vào túi, tự xả túi, tự rửa, rồi tự thay. Tự làm được là cách lấy lại tự tin nhanh nhất.",
        "<b>Ra ngoài sớm, đoạn ngắn</b>: đi chợ, cà phê gần nhà trước, có người đi cùng. Biết trước chỗ có nhà vệ sinh sẽ bớt lo.",
        "<b>Gặp người cùng hoàn cảnh</b>: hỏi bệnh viện xem có nhóm hoặc câu lạc bộ người bệnh không.",
        "<b>Chuẩn bị một câu trả lời ngắn</b> khi bị hỏi, ví dụ: “Tôi mổ ruột, giờ khỏe rồi”. Bạn không nợ ai lời giải thích.",
    ]),
    box("danger", "Khi nào cần giúp đỡ ngay?",
        "<p>Buồn chán, mất ngủ, không muốn ăn, không muốn gặp ai <strong>kéo dài trên 2 tuần</strong>: hãy nói với bác sĩ để được hỗ trợ tâm lý.</p>"
        "<p>Nếu có ý nghĩ không muốn sống hoặc muốn làm hại bản thân, hãy <strong>nói ngay với người thân, đừng ở một mình, và đến bệnh viện gần nhất hoặc gọi 115</strong>.</p>"),
    h2(7, "nguoi-cham-soc", "Dành cho người nhà chăm sóc"),
    "<p>Phần lớn người nhà bắt đầu từ con số không: tại Bệnh viện Chợ Rẫy (2025), 92,5% thân nhân chưa từng chăm sóc người có hậu môn nhân tạo. "
    "Sau khi xem video hướng dẫn, tỉ lệ làm đúng, làm tốt tăng từ 25,4% lên 98,5% sau hai tuần. Bạn cũng sẽ làm được.</p>",
    table(["Việc cần học", "Cụ thể"], [
        ["<b>Thay túi</b>", "Tập trực tiếp với nhân viên y tế. Các hướng dẫn gợi ý 2–3 buổi, mỗi buổi 40–60 phút"],
        ["<b>Nhận ra dấu hiệu xấu</b>", "Miệng đổi màu, da đỏ trợt, phân ra quá nhiều, túi trống kèm đau, tiểu ít, lơ mơ"],
        ["<b>Ghi sổ</b>", "Ngày thay túi, lượng phân, cân nặng, ảnh chụp miệng và da"],
        ["<b>Ăn uống, nước, thuốc</b>", "Biết món dễ nghẹt, cách pha oresol, thuốc nào không được nghiền"],
    ]),
    ul([
        "<b>Để người bệnh tự làm phần làm được.</b> Làm thay hết khiến họ mất tự tin và phụ thuộc lâu hơn.",
        "Người bệnh run tay, mắt kém, hay quên: chọn túi một mảnh cắt sẵn, dán bảng 6 bước ở nơi thay túi, ghi ngày thay lên lịch.",
        "<b>Đừng nhăn mặt, đừng bịt mũi trước mặt người bệnh.</b> Mở cửa sổ, chuẩn bị trước, làm nhẹ nhàng.",
        "<b>Chia việc trong nhà.</b> Mỗi tuần cần có buổi được nghỉ. Mệt mỏi kéo dài, cáu gắt, mất ngủ là dấu hiệu bạn cần người thay.",
        "Khi người bệnh nhập viện vì bệnh khác, mang theo túi đang dùng và nói rõ loại hậu môn nhân tạo.",
    ]),
    h2(8, "thut-rua", "Thụt rửa: chỉ cho đại tràng xuống và sigma"),
    "<p>Bơm nước ấm qua miệng để ruột ra phân một lần theo giờ, nhờ đó giữa hai lần gần như không ra phân. Bộ Y tế cũng nhắc tới việc hướng dẫn người bệnh tự thụt tháo khi phân đùn ra không kiểm soát. Cần biết:</p>",
    ul([
        "<b>Phải được bác sĩ đồng ý và nhân viên y tế dạy trực tiếp</b> lần đầu. Hướng dẫn của Anh thường bắt đầu từ khoảng 3 tháng sau mổ.",
        "Dùng <b>đầu nón mềm</b>, không dùng ống cứng vì có thể thủng ruột. Mỗi lần 500–1.500 ml nước ấm, mất khoảng một giờ, mỗi 1–2 ngày.",
        "<b>Không làm</b> khi có hồi tràng hoặc đại tràng ngang ra da, thoát vị, sa, hẹp, viêm ruột đang hoạt động, viêm túi thừa, đang hóa trị hoặc xạ trị vùng bụng, bệnh tim hay bệnh thận chưa ổn.",
    ]),
])
F6 = [
    ("Có hậu môn nhân tạo có tập gym, chơi thể thao được không?", "Được, thường từ khoảng tuần 12 sau mổ và tăng từ từ. Đi bộ, đạp xe, bơi, yoga nhẹ đều phù hợp. Nâng tạ nặng dễ gây thoát vị nên phải hỏi bác sĩ; thể thao đối kháng cần tấm che bảo vệ."),
    ("Người khác có ngửi thấy mùi hay nhìn thấy túi không?", "Túi nguyên vẹn, dán kín thì không lọt mùi. Dưới quần áo thường, túi được xả đều gần như không lộ. Mùi khi chưa mở túi là dấu hiệu đế đang hở, cần kiểm tra."),
    ("Bao lâu thì đi làm lại được?", "Tùy công việc và cuộc mổ. Việc nhẹ thì trở lại khi đủ sức và bác sĩ đồng ý. Việc nặng cần tránh mang vác trong 6–8 tuần đầu và nên đổi việc tạm thời vài tháng."),
    ("Có hậu môn nhân tạo còn quan hệ vợ chồng được không?", "Được, khi cơ thể đã hồi phục. Xả túi trước, che túi, chọn tư thế không đè lên miệng. Nếu bị rối loạn cương, khô rát hoặc đau, hãy nói với bác sĩ vì những vấn đề này điều trị được."),
    ("Người nhà nên làm gì để người bệnh đỡ mặc cảm?", "Để người bệnh tự làm từng bước, khen khi làm được, rủ ra ngoài những đoạn ngắn và cùng đi tái khám. Tránh nhăn mặt, trêu đùa hoặc kể với người khác khi chưa được đồng ý."),
    ("Có đeo đai bụng suốt ngày không?", "Không bắt buộc với mọi người. Đai hoặc quần nâng bụng giúp dễ chịu khi hoạt động, nhất là khi đã có thoát vị. Đeo lúc đang nằm, vừa đủ ôm, tháo khi ngủ hoặc khi đau, trầy da."),
]

# ================================================================ BÀI 7: ĐÓNG HẬU MÔN NHÂN TẠO
H7 = ("hmnt-dong.svg", "Bốn chặng của việc đóng hậu môn nhân tạo: kiểm tra chỗ nối, chuẩn bị, mổ đóng, tập lại thói quen đi ngoài", "Bốn chặng khi đóng hậu môn nhân tạo. " + GRAPHIC)
C7 = "".join([
    "<p>Với người mang hậu môn nhân tạo dự kiến tạm thời, “bao giờ đóng lại được?” là câu hỏi quan trọng nhất. "
    "Câu trả lời ngắn: <b>thường sau khoảng 3–6 tháng</b>, khi chỗ nối ruột đã lành và sức khỏe đủ tốt. Bài này giúp bạn biết cần kiểm tra gì, chuẩn bị gì, và điều ít người được dặn trước: <b>thói quen đi ngoài sau khi đóng có thể thay đổi nhiều tháng</b>.</p>",
    box("info", "Nhớ nhanh",
        ul([
            "Bộ Y tế: đóng sau khoảng <b>3–6 tháng</b>, phải <b>soi đại tràng trước khi đóng</b> (phần vết thương trực tràng).",
            "Đừng để quên hẹn: để càng lâu, biến chứng sau đóng càng nhiều.",
            "Khoảng <b>16–26%</b> loại dự kiến tạm thời không đóng lại được. Hãy hỏi kế hoạch từ đầu.",
            "Sau đóng, đi ngoài nhiều lần, gấp, lắt nhắt là thường gặp, và <b>có cách điều trị</b>.",
            "Sốt từ 38°C, đau bụng tăng, nôn, bụng chướng, vết mổ chảy mủ: đi viện ngay.",
        ])),
    fig(*H7),
    h2(1, "ai-dong-duoc", "Ai đóng được?"),
    "<p>Bác sĩ dựa vào ba câu hỏi:</p>",
    ul([
        "<b>Chỗ nối bên dưới đã lành chưa?</b> Không rò, không hẹp.",
        "<b>Bệnh chính đã ổn chưa?</b> Ví dụ hóa trị, xạ trị đã xong, không có dấu hiệu tái phát.",
        "<b>Sức khỏe và cơ thắt hậu môn có đủ tốt không?</b> Dinh dưỡng, tim phổi, khả năng giữ phân.",
    ]),
    "<p>Không phải ai cũng đóng được. Tỉ lệ không đóng là khoảng 16% ở Ý (2025, theo dõi khoảng 9 tháng), 20% ở Thổ Nhĩ Kỳ (2026) và 26% ở Hà Lan (2015). "
    "Lý do thường là rò hoặc hẹp chỗ nối, đang hóa trị, bệnh nền nặng hoặc bệnh tiến triển. Đáng chú ý, trong nghiên cứu của Ý có 8 người chưa đóng chỉ vì vấn đề sắp xếp. "
    "Vì vậy, <b>hãy chủ động hỏi</b> nếu đã quá 6 tháng mà chưa có kế hoạch.</p>",
    h2(2, "khi-nao", "Đóng lúc nào là tốt nhất?"),
    table(["Thời điểm", "Bằng chứng cho thấy"], [
        ["<b>Rất sớm</b> (khoảng 1–4 tuần)", "Gộp các thử nghiệm ngẫu nhiên (2025): biến chứng ngoại khoa nhiều hơn. Một phân tích khác (2022): ít liệt ruột hơn nhưng có xu hướng phải mổ lại nhiều hơn. Chỉ cân nhắc ở người được chọn kỹ"],
        ["<b>Khoảng 3–6 tháng</b>", "Mốc trong quy trình đóng hậu môn nhân tạo của Bộ Y tế (2016), cũng là thời gian thường được các nhóm nghiên cứu quốc tế nhắc đến. Ở Ý, một nửa số người được đóng trong vòng 146 ngày"],
        ["<b>Quá lâu</b>", "New Zealand (2022): biến chứng sau đóng tăng theo thời gian chờ. Úc (2026): đóng muộn đi kèm nhiều viêm đại tràng do vi khuẩn C. difficile hơn"],
    ]),
    "<p>Một văn bản cũ hơn của Bộ Y tế (quy trình Ung bướu, 2013) từng nêu đóng hồi tràng bảo vệ chỗ nối trực tràng sau 2 tuần. Bằng chứng mới hơn cho thấy đóng sớm như vậy không hợp với tất cả mọi người, nên ngày đóng phải do bác sĩ phẫu thuật quyết định sau khi kiểm tra chỗ nối.</p>",
    fig("hmnt-cho-lau.svg", "Tỉ lệ biến chứng sau đóng hồi tràng ra da theo thời gian chờ: 8% trong 90 ngày, 20% từ 3 đến 12 tháng, 28% từ 1 đến 2 năm, 54% trên 2 năm", "Chờ càng lâu, biến chứng sau đóng càng nhiều. " + GRAPHIC),
    "<p>Những con số này không chứng minh rằng chờ lâu là nguyên nhân duy nhất, vì người phải chờ lâu thường bệnh nặng hơn. Nếu bạn đang hóa trị, bác sĩ sẽ cân nhắc đóng trước, giữa hay sau đợt hóa trị; đừng tự so sánh với người khác.</p>",
    h2(3, "chuan-bi", "Chuẩn bị trước khi đóng"),
    h3("kiem-tra", "Kiểm tra gì?"),
    ul([
        "<b>Khám hậu môn trực tràng bằng ngón tay, soi đại tràng</b> để xem chỗ nối, tìm hẹp, polyp, tổn thương mới.",
        "<b>Chụp</b> (CT, cộng hưởng từ hoặc chụp có thuốc cản quang) khi cần tìm chỗ rò hoặc tái phát.",
        "<b>Xét nghiệm máu</b>: thiếu máu, dinh dưỡng, chức năng thận, điện giải, nhất là với hồi tràng ra da.",
        "<b>Đánh giá cơ thắt hậu môn</b>, đặc biệt sau mổ trực tràng thấp hoặc xạ trị.",
    ]),
    h3("tu-chuan-bi", "Bạn tự chuẩn bị gì?"),
    ul([
        "<b>Tập cơ sàn chậu</b> từ trước khi đóng, nếu bác sĩ đồng ý: siết nhẹ như đang nín trung tiện, giữ vài giây, thả lỏng, lặp lại nhiều lần trong ngày. Nên nhờ nhân viên y tế chỉ một lần cho đúng.",
        "Ăn đủ đạm, giữ cân nặng, <b>bỏ thuốc lá</b>, đi bộ đều.",
        "Chăm da quanh miệng cho lành, vì đây là chỗ sẽ có vết mổ.",
        "Đưa danh sách thuốc, nhất là <b>thuốc chống đông, chống kết tập tiểu cầu, đái tháo đường</b>. Không tự ngưng.",
        "Chuẩn bị ở nhà: giấy mềm, vòi rửa, kem bảo vệ da hậu môn, miếng lót cho những tuần đầu.",
    ]),
    box("info", "Năm câu nên hỏi bác sĩ",
        ul([
            "Chỗ nối của tôi đã lành chưa, kiểm tra bằng cách nào?",
            "Dự kiến đóng ngày nào? Nếu phải lùi, lý do là gì?",
            "Mổ qua chỗ cũ hay phải mở bụng lại?",
            "Chỗ nối của tôi cách hậu môn bao xa, nguy cơ rối loạn đi ngoài nhiều không?",
            "Sau mổ gọi ai khi có vấn đề, tái khám lúc nào?",
        ])),
    h2(4, "cuoc-mo", "Cuộc mổ và những ngày sau đó"),
    "<p>Bác sĩ tách đoạn ruột khỏi da bụng, nối hai đầu ruột rồi đưa trở lại vào trong. Với kiểu quai, việc này thường làm qua chính chỗ cũ. Với kiểu đầu tận, đầu ruột kia nằm sâu trong bụng nên mổ thường lớn hơn.</p>",
    "<p>Trong nghiên cứu nhiều bệnh viện ở Ý, thời gian nằm viện trung bình là 7 ngày. Các biến chứng cần biết:</p>",
    table(["Biến chứng", "Gặp bao nhiêu?"], [
        ["<b>Nhiễm trùng, hở vết mổ</b>", "Ý (2025): 7% hở vết khâu da. Cần Thơ (2025, 31 người): 61,3% nhiễm trùng vết mổ. Vết mổ ở chỗ này vốn không vô trùng, nên cần được thay băng và theo dõi kỹ"],
        ["<b>Tắc ruột, liệt ruột</b>", "Khoảng 6% ở cả hai nghiên cứu; ở Ý đều điều trị được không cần mổ"],
        ["<b>Rò chỗ nối</b>", "2% ở Ý, 3,2% ở Cần Thơ"],
        ["<b>Thoát vị ở vết mổ cũ</b>", "Có thể xuất hiện về sau. Tránh mang nặng trong 6–8 tuần đầu"],
    ]),
    "<p>Ở Cần Thơ, dù nhiễm trùng vết mổ còn cao, kết quả chung khá và tốt đạt 87,1%.</p>",
    box("danger", "Đi viện ngay sau khi đóng nếu có",
        ul([
            "Sốt từ 38°C, rét run.",
            "Đau bụng tăng dần, bụng chướng, nôn, không trung tiện, không đi ngoài.",
            "Vết mổ sưng đỏ, chảy mủ, hoặc có phân chảy ra.",
            "Tiêu chảy nhiều kèm sốt, đau bụng, nhất là khi vừa dùng kháng sinh.",
            "Chảy máu nhiều qua hậu môn, choáng, ngất.",
        ])),
    h2(5, "roi-loan-di-ngoai", "Đi ngoài sau khi đóng: vì sao rối loạn?"),
    "<p>Sau mổ cắt trực tràng thấp, phần chứa phân nhỏ lại, cơ thắt và dây thần kinh yếu đi. Các hướng dẫn gọi tình trạng này là <b>hội chứng cắt trước thấp (LARS)</b>. Người mổ ở đại tràng phía trên, xa hậu môn, thường nhẹ hơn nhiều.</p>",
    fig("hmnt-di-ngoai.svg", "Năm dấu hiệu của rối loạn đi ngoài sau mổ trực tràng: đi nhiều lần, gấp, lắt nhắt, cảm giác chưa hết, khó phân biệt hơi và phân", "Năm dấu hiệu của rối loạn đi ngoài sau mổ trực tràng (theo NICE). " + GRAPHIC),
    ul([
        "Thường nặng nhất trong những tháng đầu, và có thể tự đỡ dần trong khoảng <b>6–12 tháng</b>.",
        "Bác sĩ có bảng 5 câu hỏi để chấm điểm: 0–20 là không đáng kể, 21–29 là nhẹ, <b>30–42 là nặng</b>.",
        "Trong một khảo sát ở Hà Lan nhiều năm sau mổ ung thư trực tràng, khoảng 50% người từng có hồi tràng ra da tạm thời bị mức nặng, so với 17% ở người không có. Sau khi tính cả chỗ nối thấp, xạ trị và rò chỗ nối, chênh lệch nhỏ lại nhưng vẫn còn.",
        "Chỉ khoảng <b>1 trong 3 người</b> đi khám vì chuyện này. Nhiều người âm thầm nhịn ăn, ở nhà. Đừng làm vậy.",
    ]),
    h3("cac-buoc", "Điều trị theo từng bước"),
    table(["Bước", "Làm gì"], [
        ["<b>1. Ăn uống, da, thuốc</b>", "Chia bữa nhỏ; ưu tiên chất xơ hòa tan (chuối, yến mạch, cà rốt nấu mềm), bớt rau già, vỏ, hạt, đồ cay, rượu, cà phê. Rửa nước ấm, thấm khô, bôi kem bảo vệ. Loperamide khi bác sĩ kê"],
        ["<b>2. Tập luyện có hướng dẫn</b>", "Tập cơ sàn chậu, phản hồi sinh học. Thụt rửa qua hậu môn bằng bộ dụng cụ riêng, sau khi khám và được dạy trực tiếp"],
        ["<b>3. Khi vẫn nặng</b>", "Khám chuyên khoa hậu môn trực tràng: kích thích thần kinh cùng hoặc thần kinh chày, các cách thụt rửa khác"],
        ["<b>4. Lựa chọn cuối</b>", "Làm lại hậu môn nhân tạo. Với một số người, đây là cách lấy lại cuộc sống chủ động, không phải thất bại"],
    ]),
    "<p>Một tổng quan năm 2025 xếp thụt rửa qua hậu môn và phục hồi chức năng sàn chậu vào nhóm nên làm trước, dù phần lớn nghiên cứu có chất lượng thấp. NICE (Anh) khuyên bắt đầu điều trị ngay ở tuyến ban đầu và chuyển chuyên khoa nếu không đỡ. "
    "Nếu triệu chứng mới xuất hiện hoặc nặng lên, cần loại trừ hẹp chỗ nối và bệnh tái phát trước.</p>",
    h2(6, "thang-dau", "Những tháng đầu sau đóng"),
    ul([
        "<b>Tuần 1–4</b>: ăn mềm, ít xơ, chia nhỏ. Uống đủ nước. Đi bộ hằng ngày.",
        "<b>Da hậu môn</b> dễ rát vì đi nhiều lần: rửa bằng vòi nước nhẹ, thấm khô, bôi lớp mỏng kem có kẽm hoặc mỡ bảo vệ.",
        "<b>Đi vệ sinh theo giờ</b>, thường sau bữa ăn 20–30 phút. Ngồi kê chân, không rặn lâu.",
        "<b>Ghi sổ</b> số lần đi, món ăn, thuốc. Sau 1–3 tháng mang sổ đi khám để chấm điểm và chỉnh cách điều trị.",
        "<b>Không mang nặng</b> trong 6–8 tuần đầu.",
    ]),
    f"<p>Người bệnh ung thư vẫn theo lịch thử CEA, chụp CT, nội soi như cũ: xem {lk(SAUMO + '#theo-doi-tai-phat', 'lịch theo dõi sau mổ ung thư đại tràng')}.</p>",
    h2(7, "khong-dong-duoc", "Nếu không đóng lại được"),
    f"<p>Đây là tin khó nghe, nhưng nhiều người sống tốt với hậu môn nhân tạo lâu dài. Hãy xin bác sĩ giải thích rõ lý do, xem có thể đánh giá lại sau bao lâu, và khám lại hậu môn nhân tạo mỗi năm. "
    f"Bài {bai(B6, 'Sống với hậu môn nhân tạo')} có hướng dẫn về vận động, đi làm, chuyện vợ chồng và tinh thần.</p>",
])
F7 = [
    ("Hậu môn nhân tạo tạm thời bao lâu thì đóng được?", "Bộ Y tế nêu khoảng 3–6 tháng, sau khi đã soi đại tràng. Thời gian thật tùy chỗ nối, việc hóa trị và sức khỏe. Nếu quá 6 tháng chưa có kế hoạch, hãy chủ động hỏi bác sĩ."),
    ("Đóng hậu môn nhân tạo có phải mổ lớn không?", "Với kiểu quai, thường mổ qua chính chỗ cũ nên nhẹ hơn lần đầu. Với kiểu đầu tận, bác sĩ phải nối với đoạn ruột nằm trong bụng nên cuộc mổ lớn hơn. Cả hai đều cần gây mê hoặc gây tê và theo dõi tại bệnh viện."),
    ("Sau khi đóng, bao lâu đi ngoài lại bình thường?", "Nhiều người đỡ dần trong 6–12 tháng. Người có chỗ nối thấp hoặc đã xạ trị có thể còn đi nhiều lần, gấp, lắt nhắt lâu hơn. Đây là tình trạng điều trị được, nên hãy đi khám thay vì chịu đựng."),
    ("Để hậu môn nhân tạo quá 1 năm còn đóng được không?", "Có thể được. Nhưng biến chứng sau đóng tăng theo thời gian chờ, nên cần đánh giá kỹ hơn. Hãy hẹn khám để kiểm tra chỗ nối và sức khỏe, đừng tự kết luận là đã muộn."),
    ("Đang hóa trị có đóng được không?", "Tùy từng người. Có nơi đóng trước, có nơi chờ xong hóa trị. Bác sĩ phẫu thuật và bác sĩ ung thư cần bàn chung vì còn phụ thuộc vào chỗ nối, công thức máu và lịch truyền thuốc."),
    ("Vết mổ sau đóng để hở có sao không?", "Bác sĩ có thể chủ động khâu thưa hoặc để hở một phần để giảm tụ dịch, nhiễm trùng. Vết thương sẽ đầy lên dần khi thay băng đều. Đi khám ngay nếu chảy mủ, sưng đỏ lan rộng, sốt hoặc có phân chảy ra."),
]


def build6():
    ds = []
    ds.append(art(B2, "Thay túi hậu môn nhân tạo và chăm sóc da xung quanh", CAT, C2,
        ["Xả túi khi đầy 1/3 đến 1/2; thay đế mỗi 3–4 ngày, không quá 7 ngày.",
         "Rửa bằng nước ấm, lau thật khô; không dùng cồn, kem, phấn rôm.",
         "Lỗ đế rộng hơn miệng 1–2 mm; đo lại mỗi tuần trong 6–8 tuần đầu.",
         "Rò, ngứa, rát: gỡ ra xem ngay, không dán băng dính chồng lên.",
         "Nhìn vị trí vết đỏ để đoán nguyên nhân: sát miệng là do phân, đúng hình đế là dị ứng.",
         "Đế không giữ kín quá 2–3 ngày hoặc da không đỡ: đi khám trong tuần."],
        F2, [R_4491, R_CTKT, R_ASCN, R_NZ, R_UCOL, R_UILE, R_UNEW, R_NIDDK, R_RUH, R_OSTOMY, R_QIN, R_FENG, R_POLI, R_SHIRA, R_LEBL, R_LOHN, R_SOLI, R_TSU],
        H2, "Thay túi hậu môn nhân tạo và chăm sóc da đúng cách",
        "Sáu bước thay túi hậu môn nhân tạo, cách cắt lỗ đế, xử lý túi bị rò và chữa da rát quanh miệng tại nhà. Khi nào cần đi khám.",
        "Chọn túi, xả túi, thay túi, tìm chỗ rò và chữa da rát: hướng dẫn từng bước cho người bệnh và người nhà."))
    ds[-1]["tags"] = ["Hậu môn nhân tạo", "Thay túi hậu môn nhân tạo", "Chăm sóc da", "Chăm sóc sau mổ"]
    ds[-1]["focus_keyword"] = "thay túi hậu môn nhân tạo"

    ds.append(art(B3, "Có hậu môn nhân tạo nên ăn gì, kiêng gì?", CAT, C3,
        ["4–6 tuần đầu: ăn mềm, ít xơ, chia 5–6 bữa nhỏ, nhai kỹ.",
         "Sau đó thêm lại từng món, mỗi món theo dõi 2–3 ngày.",
         "Hồi tràng: tránh món dễ nghẹt (bắp, nấm, măng, dừa, hạt, vỏ trái cây) lúc đầu.",
         "Đại tràng: đủ xơ, đủ nước, vận động để tránh táo bón.",
         "Hồi tràng không ra gì 4–6 giờ kèm đau quặn: đi cấp cứu, không uống nhuận tràng.",
         "Đừng kiêng quá mức; người bệnh ung thư cần ít nhất 1,2 g đạm cho mỗi kg mỗi ngày."],
        F3, [R_BYTDD, R_4491, R_UEAT, R_UBLOCK, R_UILE, R_UCOL, R_CAN, R_NIDDK, R_ASCN, R_NZ, R_MIG, R_WANG, R_MAGEE, R_FENG, R_HOEG],
        H3_, "Có hậu môn nhân tạo nên ăn gì, kiêng gì?",
        "Chế độ ăn khi có hậu môn nhân tạo theo từng giai đoạn: món nên ăn, món dễ gây nghẹt, cách trị táo bón, đầy hơi và dấu hiệu phải đi cấp cứu.",
        "Ăn theo từng giai đoạn và đúng loại hậu môn nhân tạo: món nên chọn, món dễ nghẹt, cách bớt hơi, bớt mùi, trị táo bón."))
    ds[-1]["tags"] = ["Hậu môn nhân tạo", "Dinh dưỡng sau mổ", "Táo bón", "Nghẹt thức ăn"]
    ds[-1]["focus_keyword"] = "hậu môn nhân tạo nên ăn gì"

    ds.append(art(B4, "Hồi tràng ra da: phòng mất nước và dùng thuốc an toàn", CAT, C4,
        ["Hồi tràng ra da dễ mất nước, mất muối; khoảng 1 trong 5 người nhập viện lại trong 30 ngày đầu.",
         "Đo lượng phân mỗi ngày trong những tuần đầu; từ 1.200 ml gọi hỏi bác sĩ, trên 1.500 ml khám trong ngày.",
         "Phân ra nhiều: uống oresol từng ngụm, bớt nước lọc, trà, cà phê, nước ngọt.",
         "Hỏi trước bác sĩ về thuốc huyết áp, lợi tiểu khi phân ra nhiều.",
         "Không nghiền, không bẻ viên phóng thích kéo dài; thấy viên thuốc nguyên trong túi thì báo.",
         "Không ra gì 4–6 giờ kèm đau quặn, hoặc lơ mơ, gần như không tiểu: đi cấp cứu."],
        F4, [R_3338, R_BYTDD, R_ASCN, R_NZ, R_UILE, R_UEAT, R_ERAS, R_CARR, R_HARB, R_WEN, R_WANG, R_HOEG, R_SOLI, R_VOGEL, R_LAMOT, R_SAND, R_BERG, R_REMA, R_MIG],
        H4, "Hồi tràng ra da: phòng mất nước, dùng thuốc an toàn",
        "Hồi tràng ra da ra bao nhiêu phân là nhiều, dấu hiệu mất nước, cách uống oresol đúng, thuốc cần hỏi bác sĩ và khi nào đi cấp cứu.",
        "Cách đo lượng phân, nhận ra mất nước, uống oresol đúng và những thuốc phải hỏi bác sĩ khi có hồi tràng ra da."))
    ds[-1]["tags"] = ["Hồi tràng ra da", "Hậu môn nhân tạo", "Mất nước", "Oresol", "Dùng thuốc an toàn"]
    ds[-1]["focus_keyword"] = "hồi tràng ra da"

    ds.append(art(B5, "Biến chứng hậu môn nhân tạo: cách nhận biết và xử trí", CAT, C5,
        ["Miệng tím sậm, xanh hoặc đen là cấp cứu.",
         "Túi trống kèm đau quặn, nôn, chướng bụng: nghĩ đến tắc ruột, đi cấp cứu.",
         "Tháng đầu: để ý hoại tử, áp xe, rò, tách mép, tụt, tắc ruột sớm, mất nước.",
         "Thoát vị quanh miệng rất hay gặp, phần lớn không cần mổ.",
         "Sa ruột: nằm ngửa, đắp gạc lạnh ẩm; ruột tím, đau, không ra phân thì đi cấp cứu.",
         "Chảy máu từ mép: ấn liên tục 10 phút; không cầm thì đi cấp cứu."],
        F5, [R_4491, R_CTKT, R_MISSTO, R_OSTOMY, R_EHS, R_ASCN, R_NZ, R_CAN, R_NIDDK, R_UCOL, R_TSU, R_BABA, R_LOHN, R_LARS, R_NMA, R_NONOP, R_HALT],
        H5, "Biến chứng hậu môn nhân tạo: nhận biết và xử trí",
        "Nhận biết hoại tử, áp xe, tụt, sa ruột, thoát vị, hẹp, chảy máu ở hậu môn nhân tạo; việc nào hẹn khám, việc nào phải đi cấp cứu.",
        "Đọc màu của miệng, nhận ra biến chứng sớm và muộn, biết việc nào hẹn khám và việc nào phải đi cấp cứu ngay."))
    ds[-1]["tags"] = ["Biến chứng hậu môn nhân tạo", "Hậu môn nhân tạo", "Thoát vị cạnh hậu môn nhân tạo", "Sa ruột", "Tắc ruột"]
    ds[-1]["focus_keyword"] = "biến chứng hậu môn nhân tạo"

    ds.append(art(B6, "Sống với hậu môn nhân tạo: vận động, đi làm, vợ chồng, tâm lý", CAT, C6,
        ["Đi bộ từ 5–10 phút mỗi ngày, tăng dần; không mang nặng trong 6–8 tuần đầu.",
         "Tập cơ bụng nhẹ mỗi ngày trong 12 tuần đầu nếu bác sĩ đồng ý.",
         "Tắm, bơi, đi làm, đi xa đều được khi đã hồi phục; mang gấp đôi số túi dự tính.",
         "Rối loạn cương, khô rát sau mổ hoặc xạ trị vùng chậu là di chứng điều trị được.",
         "Buồn chán kéo dài trên 2 tuần cần được hỗ trợ tâm lý.",
         "Người nhà nên học cùng, để người bệnh tự làm phần làm được, và chia việc để không kiệt sức."],
        F6, [R_4491, R_GD, R_CR, R_ASCN, R_NZ, R_UCOL, R_UILE, R_NIDDK, R_PA, R_NMA, R_SEX, R_BODY, R_STIG, R_CARE, R_WORK, R_IRRI, R_FENG],
        H6, "Sống với hậu môn nhân tạo: vận động, đi làm, tâm lý",
        "Có hậu môn nhân tạo vẫn vận động, tắm, bơi, đi làm, đi xa và quan hệ vợ chồng được. Mốc thời gian, bài tập nhẹ và lời khuyên cho người nhà.",
        "Trở lại vận động, đi làm, đi xa, chuyện vợ chồng; cách vượt qua mặc cảm và hướng dẫn cho người nhà chăm sóc."))
    ds[-1]["tags"] = ["Hậu môn nhân tạo", "Phục hồi sau mổ", "Sức khỏe tâm thần", "Người chăm sóc", "Tập cơ bụng"]
    ds[-1]["focus_keyword"] = "sống với hậu môn nhân tạo"

    ds.append(art(B7, "Đóng hậu môn nhân tạo: khi nào, chuẩn bị gì, đi ngoài ra sao?", CAT, C7,
        ["Thường đóng sau khoảng 3–6 tháng; Bộ Y tế yêu cầu soi đại tràng trước khi đóng.",
         "Ba điều kiện: chỗ nối đã lành, bệnh chính ổn, sức khỏe đủ tốt.",
         "Để quá lâu thì biến chứng sau đóng tăng; quá 6 tháng chưa có kế hoạch hãy chủ động hỏi.",
         "Khoảng 16–26% loại dự kiến tạm thời không đóng lại được.",
         "Sau đóng, đi ngoài nhiều lần, gấp, lắt nhắt là thường gặp, đỡ dần trong 6–12 tháng và điều trị được.",
         "Sốt, đau bụng tăng, nôn, chướng, vết mổ chảy mủ: đi viện ngay."],
        F7, [R_4491, R_3338, R_CT, R_BYT, R_CHAN, R_OSUL, R_TURN, R_TAN, R_RIZZO, R_SIER, R_CIVIL, R_MANUEL, R_NG151, R_LARSU, R_VERK, R_OSTOMY],
        H7, "Đóng hậu môn nhân tạo: khi nào và chuẩn bị gì?",
        "Đóng hậu môn nhân tạo sau bao lâu, cần kiểm tra và chuẩn bị gì, biến chứng sau mổ và cách điều trị rối loạn đi ngoài sau khi đóng.",
        "Thời điểm đóng, kiểm tra trước mổ, biến chứng cần biết và cách xử lý khi đi ngoài nhiều lần, gấp, lắt nhắt sau đóng."))
    ds[-1]["tags"] = ["Đóng hậu môn nhân tạo", "Hậu môn nhân tạo", "Rối loạn đi ngoài sau mổ trực tràng", "Ung thư đại trực tràng"]
    ds[-1]["focus_keyword"] = "đóng hậu môn nhân tạo"
    return ds
