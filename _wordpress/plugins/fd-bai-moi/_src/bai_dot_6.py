"""Đợt bài 6 (23/12/2026): bổ sung 2 bài cho chuyên đề "Ung thư dạ dày", dành cho người lớn và người nhà.

7. Hóa trị và thuốc mới: chuẩn bị, tác dụng phụ, ăn uống, chăm sóc tại nhà
8. Giai đoạn muộn: giảm đau, nhận thuốc giảm đau gây nghiện, ăn uống, chăm sóc giảm nhẹ, những ngày cuối

Nguyên tắc: Bộ Y tế trước, sau đó so sánh với quốc tế.
Đọc toàn văn: QĐ 1514/QĐ-BYT 2020 (bài Sốt giảm bạch cầu, Tràn dịch, Phản vệ, Di căn cột sống, Xuất huyết tiêu hóa, Huyết khối, Đau, Dinh dưỡng);
  QĐ 1740/QĐ-BYT 2026 (viêm gan B); QĐ 1768/QĐ-BYT 2026 (dinh dưỡng, gồm mục chăm sóc giảm nhẹ); QĐ 3127/QĐ-BYT 2020; Thông tư 26/2025/TT-BYT;
  WHO 2018 (đau do ung thư); NICE CG140, CG151, CG179, NG31; MASCC/ESMO 2023; MASCC/ISOO 2020; SITC 2021; ESMO 2021 (cuối đời, suy mòn);
  MASCC 2022 (tắc ruột) và các bài truy cập mở được trích dẫn.
Chưa đọc được: QĐ 183/QĐ-BYT 2022 (chăm sóc giảm nhẹ), QĐ 1983/QĐ-BYT 2026. Xem _project/PHIEU_NGUON_UNG_THU_DA_DAY.md.
Không ghi liều thuốc hóa trị, thuốc giảm đau, thuốc chống nôn trong bài.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_dot_3 import box, h3, ref, nice
from bai_dot_4 import R_BYTDD, R_ASCOEX, R_FDA
from bai_dot_5 import a, CAT, SERIES, NGUYHIEM, S5, S6, S7, S8, R_BYT, R_1740, R_JGCA, R_DG04, R_ACSSV

DAY = "2026-12-23"

# ---------------------------------------------------------------- tài liệu tham khảo
R_1514 = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị một số bệnh ung bướu, ban hành kèm theo Quyết định số 1514/QĐ-BYT ngày 1/4/2020.", url="https://vnras.com/huong-dan-chan-doan-va-dieu-tri-mot-so-benh-ung-buou-theo-bo-y-te-quyet-dinh-so-1514-qd-byt-ngay-01-04-2020/")
R_TT26 = ref("Bộ Y tế. Thông tư số 26/2025/TT-BYT ngày 30/6/2025 quy định về đơn thuốc và việc kê đơn thuốc hóa dược, sinh phẩm trong điều trị ngoại trú.", url="https://vnras.com/thong-tu-so-26-2025-tt-byt-ngay-30-thang-06-nam-2025-quy-dinh-ve-don-thuoc-va-viec-ke-don-thuoc-hoa-duoc-sinh-pham-trong-dieu-tri-ngoai-tru-tai-co-so-kham-benh-chua-benh/")
R_NON = ref("Herrstedt J, Clark-Snow R, Ruhlmann CH, et al. 2023 MASCC and ESMO guideline update for the prevention of chemotherapy- and radiotherapy-induced nausea and vomiting. ESMO Open. 2024;9(2):102195.", doi="10.1016/j.esmoop.2023.102195")
R_MIENG = ref("Elad S, Cheng KKF, Lalla RV, et al. MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy. Cancer. 2020;126(19):4423–4431.", doi="10.1002/cncr.33100")
R_SITC = ref("Brahmer JR, Abu-Sbeih H, Ascierto PA, et al. Society for Immunotherapy of Cancer (SITC) clinical practice guideline on immune checkpoint inhibitor-related adverse events. J Immunother Cancer. 2021;9(6):e002435.", doi="10.1136/jitc-2021-002435")
R_TEBI = ref("Nwankwo J, Javed S, D'Souza R, et al. Management of Chemotherapy-Induced Peripheral Neuropathy: A Narrative Review and Evidence-Informed Clinical Framework. Cancers. 2026;18(23):3815.", doi="10.3390/cancers18233815")
R_TEBI2 = ref("Preti K, Davis ME. Chemotherapy-Induced Peripheral Neuropathy: Assessment and Treatment Strategies for Advanced Practice Providers. Clin J Oncol Nurs. 2024;28(4):351–357.", doi="10.1188/24.CJON.351-357")
R_URE = ref("Wongkraisri C, Chusuwanrak K, Laocharoenkeat A, et al. Randomized controlled trial on the efficacy of topical urea-based cream in preventing capecitabine-associated hand-foot syndrome. BMC Cancer. 2025;25:275.", doi="10.1186/s12885-025-13684-1")
R_DA = ref("Iimura Y, Kuroda S. Preventive and Therapeutic Interventions for Anticancer Drug-induced Dermatologic Toxicities: a Scoping Review. Curr Oncol Rep. 2026;28(1):53.", doi="10.1007/s11912-026-01797-0")
R_TOC = ref("Wikramanayake TC, Haberland NI, Akhundlu A, et al. Prevention and Treatment of Chemotherapy-Induced Alopecia: What Is Available and What Is Coming? Curr Oncol. 2023;30(4):3609–3626.", doi="10.3390/curroncol30040275")
R_TOC2 = ref("Gaumond SI, Lee KJ, Warp PV, et al. Parallel Toxicities: A Comparative Analysis of Chemotherapy-Induced Neutropenia and Alopecia. Cancers. 2025;17(7):1163.", doi="10.3390/cancers17071163")
R_NHA = ref("Cass Y, Connor TH, Tabachnik A. Safe handling of oral antineoplastic medications: Focus on targeted therapeutics in the home setting. J Oncol Pharm Pract. 2017;23(5):350–378.", doi="10.1177/1078155216637217")
R_ZOL = ref("Klempner S, Pazo-Cid R, Lonardi S, et al. Consensus guidance for prevention and management of nausea and vomiting in patients treated with zolbetuximab + chemotherapy: a RAND/UCLA modified Delphi panel study. ESMO Gastrointest Oncol. 2025;7:100131.", doi="10.1016/j.esmogo.2024.100131")
R_TDXD = ref("Chiu JWY, Lee SC, Ho JCm, et al. Clinical Guidance on the Monitoring and Management of Trastuzumab Deruxtecan (T-DXd)-Related Adverse Events: Insights from an Asia-Pacific Multidisciplinary Panel. Drug Saf. 2023;46(10):927–949.", doi="10.1007/s40264-023-01328-x")
R_CHAY = ref("Maroun JA, Anthony LB, Blais N, et al. Prevention and Management of Chemotherapy-Induced Diarrhea in Patients with Colorectal Cancer: A Consensus Statement by the Canadian Working Group on Chemotherapy-Induced Diarrhea. Curr Oncol. 2007;14(1):13–20.", doi="10.3747/co.2007.96")
R_MON = ref("Arends J, Strasser F, Gonella S, et al. Cancer cachexia in adult patients: ESMO Clinical Practice Guidelines. ESMO Open. 2021;6(3):100092.", doi="10.1016/j.esmoop.2021.100092")
R_WHOP = ref("World Health Organization. WHO guidelines for the pharmacological and radiotherapeutic management of cancer pain in adults and adolescents. Geneva: WHO; 2018 (ISBN 978-92-4-155039-0).", url="https://iris.who.int/handle/10665/279700")
R_FENT = ref("U.S. Food and Drug Administration. Accidental Exposures to Fentanyl Patches Continue to Be Deadly to Children.", url="https://www.fda.gov/consumers/consumer-updates/accidental-exposures-fentanyl-patches-continue-be-deadly-children")
R_CUOI = ref("Crawford GB, Dzierżanowski T, Hauser K, et al. Care of the adult cancer patient at the end of life: ESMO Clinical Practice Guidelines. ESMO Open. 2021;6(4):100225.", doi="10.1016/j.esmoop.2021.100225")
R_OLAN = ref("Monnery D, Collins J, Droney J. Practical prescribing in cancer cachexia. Curr Opin Support Palliat Care. 2026;20(3):184–190.", doi="10.1097/SPC.0000000000000814")
R_TACRUOT = ref("Madariaga A, Lau J, Ghoshal A, et al. MASCC multidisciplinary evidence-based recommendations for the management of malignant bowel obstruction in advanced cancer. Support Care Cancer. 2022;30(6):4711–4728.", doi="10.1007/s00520-022-06889-8")
R_TACRUOT2 = ref("Golob N, Petric R, Moltara ME. Management of malignant bowel obstruction in patients with advanced cancer at the end of life. Radiol Oncol. 2026;60(2):176–186.", doi="10.2478/raon-2026-0010")
R_MONVI = ref("Acharya T, Spathis A, Godfrey E, et al. Palliative management of malignant gastric outlet obstruction: A practice review. Palliat Med. 2026;40(3):333–343.", doi="10.1177/02692163251403430")
R_CHAYMAU = ref("Salvi D, Parmigiani M, Spada C, et al. Endoscopic Management of Malignancy-Related Gastrointestinal Bleeding: A Comprehensive Narrative Review. Med Sci. 2026;14(1):69.", doi="10.3390/medsci14010069")
R_HCM = ref("Mai T, Trinh O, Do D, et al. Health outcomes of cancer patients during the first year following admission to palliative care: A longitudinal study in Ho Chi Minh City, Vietnam. Medicine. 2026;105(29):e49840.", doi="10.1097/MD.0000000000049840")
R_CSVN = ref("Jenkins C, Ho HT, Nghiem HPL, et al. A qualitative study on the needs of cancer caregivers in Vietnam. Glob Health Action. 2021;14(1):1961403.", doi="10.1080/16549716.2021.1961403")

# ================================================================ 7. HÓA TRỊ, THUỐC MỚI, CHĂM SÓC TẠI NHÀ
B7 = "".join([
    "<p>Nghe đến hóa trị, nhiều người nghĩ ngay đến nôn ói, rụng tóc và kiệt sức. Thật ra <b>mỗi loại thuốc gây khó chịu khác nhau</b>, "
    "phần lớn có thể phòng trước hoặc giảm bớt nếu được báo sớm. Điều nguy hiểm nhất thường không phải là nôn, mà là <b>sốt khi bạch cầu xuống thấp</b>.</p>",
    "<p>Bài viết giúp người bệnh và gia đình biết cần chuẩn bị gì trước lần truyền đầu tiên, tự chăm sóc từng khó chịu tại nhà ra sao và khi nào phải đến bệnh viện ngay. "
    "Nội dung ưu tiên hướng dẫn của Bộ Y tế, sau đó so sánh với châu Âu, Anh và Hoa Kỳ. "
    "Bài <b>không nêu liều thuốc</b>, vì liều và lịch truyền do bác sĩ điều trị quyết định cho từng người.</p>",
    box("info", "Năm điều cần nhớ",
        ul([
            "<b>Sốt từ 38°C khi đang hóa trị là cấp cứu</b>, kể cả lúc nửa đêm. Không tự uống kháng sinh, không uống hạ sốt rồi chờ.",
            "<b>Xét nghiệm viêm gan B trước khi hóa trị</b>: quy định trong hướng dẫn mới của Bộ Y tế (6/2026).",
            "<b>Uống thuốc chống nôn đúng giờ để phòng</b>, đừng đợi nôn rồi mới uống.",
            "<b>Ăn đủ và giữ cân</b>: ở người ung thư đường tiêu hóa, giữ được cân nặng liên quan đến sống lâu hơn (Bộ Y tế, 6/2026).",
            "<b>Thuốc miễn dịch</b> có tác dụng phụ rất khác hóa trị và có thể xuất hiện cả nhiều tháng sau khi đã ngưng thuốc.",
        ])),
    fig("htdd-ba-muc.svg", "Ba mức xử trí khi đang hóa trị: tự chăm sóc tại nhà, gọi khoa điều trị trong ngày, đến bệnh viện ngay", "Ba mức xử trí khi đang hóa trị. " + GRAPHIC),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 3127 (2020)", "Tên và lịch các phác đồ cho ung thư dạ dày"],
        ["<b>Bộ Y tế</b>: Quyết định 1514 (2020)", "Sốt do giảm bạch cầu, phản ứng khi truyền thuốc, huyết khối"],
        ["<b>Bộ Y tế</b>: Quyết định 1740 (6/2026)", "Viêm gan B ở người chuẩn bị hóa trị"],
        ["<b>Bộ Y tế</b>: Quyết định 1768 (6/2026)", "Ăn uống theo từng triệu chứng"],
        ["<b>Quốc tế</b>: MASCC/ESMO 2023 và MASCC/ISOO 2020 (các hội ung thư và chăm sóc hỗ trợ)", "Phòng nôn; chăm sóc loét miệng"],
        ["<b>Quốc tế</b>: NICE CG151 (Anh); SITC 2021 và ASCO 2022 (Hoa Kỳ)", "Nhiễm trùng khi hóa trị; tác dụng phụ của thuốc miễn dịch; vận động"],
    ]),

    h2(1, "loai-thuoc", "Bạn đang dùng loại thuốc nào?"),
    "<p>Hãy xin bác sĩ ghi lại <b>tên thuốc và ngày truyền gần nhất</b>. Đây là thông tin đầu tiên nhân viên cấp cứu cần biết, vì mỗi nhóm thuốc có điểm đáng lo khác nhau.</p>",
    table(["Thuốc", "Cần để ý nhất"], [
        ["<b>Oxaliplatin</b>", "Tê, châm chích bàn tay, miệng, họng, rõ hơn khi gặp lạnh; buồn nôn mức vừa"],
        ["<b>Cisplatin</b>", "Rất dễ nôn nếu không được phòng trước; tê bì"],
        ["<b>5-FU, capecitabine, TS-1</b>", "Tiêu chảy, loét miệng; capecitabine hay gây đỏ rát bàn tay, bàn chân"],
        ["<b>Docetaxel, paclitaxel</b>", "Rụng tóc, giảm bạch cầu, tê bì bàn chân"],
        ["<b>Irinotecan</b>", "Tiêu chảy, rụng tóc, giảm bạch cầu"],
        ["<b>Trastuzumab</b> (nhắm HER2)", "Rất ít gây nôn; cần siêu âm tim định kỳ"],
        ["<b>Ramucirumab</b>", "Tăng huyết áp, mệt"],
        ["<b>Zolbetuximab</b> (nhắm CLDN18.2)", "Buồn nôn, nôn, nhiều nhất trong lần truyền đầu"],
        ["<b>Thuốc miễn dịch</b>: nivolumab, pembrolizumab, durvalumab", "Viêm ruột, phổi, gan, tuyến giáp, da; có thể xuất hiện muộn"],
        ["<b>Trastuzumab deruxtecan</b> (T-DXd)", "Viêm phổi do thuốc: khó thở khi gắng sức, ho, sốt; buồn nôn"],
    ]),
    h3("lich-truyen", "Mỗi đợt kéo dài bao lâu?"),
    table(["Phác đồ", "Lịch thường gặp theo Bộ Y tế (2020)"], [
        ["<b>XELOX (CAPOX)</b>: truyền oxaliplatin, uống capecitabine", "Mỗi đợt 3 tuần, 8 đợt sau mổ"],
        ["<b>SOX</b>: truyền oxaliplatin, uống TS-1", "Mỗi đợt 3 tuần, 8 đợt sau mổ"],
        ["<b>TS-1</b> uống đơn thuần", "Uống 4 tuần, nghỉ 2 tuần, lặp lại đến 12 tháng"],
        ["<b>FLOT</b>: 5-FU, leucovorin, oxaliplatin, docetaxel", "Mỗi đợt 2 tuần: 4 đợt trước mổ và 4 đợt sau mổ"],
    ]),
    "<p>Thời gian nghỉ giữa các đợt để tủy xương và niêm mạc hồi phục. Nếu xét nghiệm máu chưa đạt, bác sĩ có thể <b>lùi lịch hoặc giảm liều</b>. "
    "Đây là cách giữ an toàn, không có nghĩa là điều trị thất bại. "
    f"Vì sao có người hóa trị trước mổ, có người sau mổ, xem bài {a(S5, 'Chẩn đoán, giai đoạn và điều trị')}.</p>",

    h2(2, "chuan-bi", "Chuẩn bị gì trước lần truyền đầu tiên?"),
    fig("htdd-chuan-bi.svg", "Sáu việc cần chuẩn bị trước lần hóa trị đầu tiên: xét nghiệm, khám răng, danh sách thuốc, thẻ hóa trị, đồ dùng ở nhà, người đi cùng", "Chuẩn bị trước lần truyền đầu tiên. " + GRAPHIC),
    h3("viem-gan-b", "Viêm gan B: phải xét nghiệm trước khi hóa trị"),
    "<p>Theo Bộ Y tế, khoảng <b>9,4%</b> người từ 18 tuổi trở lên ở Việt Nam đang nhiễm vi rút viêm gan B, và tỉ lệ được phát hiện còn thấp. "
    "Vi rút có thể nằm yên nhiều năm rồi <b>bùng phát khi hóa trị</b>, gây viêm gan từ nhẹ đến rất nặng, có thể dẫn đến tử vong. "
    "Hướng dẫn của Bộ Y tế ngày 16/6/2026 nêu rõ:</p>",
    ul([
        "Người chuẩn bị hóa trị <b>phải được xét nghiệm HBsAg, anti-HBc và HBV DNA</b>.",
        "Người có nguy cơ được uống <b>thuốc kháng vi rút dự phòng</b> càng sớm càng tốt: trước 2 tuần, hoặc muộn nhất là cùng lúc với hóa trị.",
        "Uống tiếp <b>6–12 tháng sau khi hóa trị kết thúc</b>, tùy trường hợp. <b>Không tự ngưng</b>, vì ngưng thuốc cũng có thể làm bệnh bùng phát.",
        "Người nguy cơ thấp có thể không cần uống phòng, nhưng vẫn phải được theo dõi trong lúc điều trị.",
    ]),
    "<p>Nếu chưa ai nhắc đến xét nghiệm này, hãy hỏi thẳng: “Tôi đã được kiểm tra viêm gan B chưa?”.</p>",
    h3("viec-khac", "Những việc khác nên làm sớm"),
    ul([
        "<b>Xét nghiệm máu</b> (công thức máu, chức năng gan, thận) trước khi bắt đầu và trước mỗi đợt. Dùng thuốc miễn dịch thì thêm <b>xét nghiệm tuyến giáp</b>.",
        "<b>Xét nghiệm gen DPYD</b> trước khi dùng 5-FU hoặc capecitabine: Cơ quan Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA) khuyên làm, "
        "để tránh ngộ độc nặng ở số ít người thiếu men DPD. Hướng dẫn của Bộ Y tế năm 2020 chưa đề cập; hãy hỏi bác sĩ nơi có thể làm.",
        "<b>Khám răng</b>, chữa răng sâu và viêm nướu trước. Các chuyên gia MASCC/ISOO khuyên như vậy để giảm nguy cơ nhiễm trùng từ răng miệng.",
        "<b>Siêu âm tim</b> nếu dùng trastuzumab; <b>chụp CT ngực</b> nếu dùng trastuzumab deruxtecan.",
        "<b>Ghi danh sách mọi thuốc đang dùng</b>, kể cả thuốc nam, vitamin, thực phẩm chức năng. Nói rõ nếu bạn uống thuốc chống đông, thuốc tim mạch hoặc đái tháo đường.",
        "<b>Lập “thẻ hóa trị”</b> để trong ví: tên thuốc, ngày truyền gần nhất, bệnh kèm theo, số điện thoại của khoa, kể cả số gọi ban đêm.",
        "<b>Mua sẵn</b> nhiệt kế, gói oresol, bàn chải lông mềm, kem dưỡng ẩm, găng tay dùng một lần, sổ ghi triệu chứng và cân nặng.",
    ]),
    h3("khi-dang-truyen", "Khi đang truyền thuốc"),
    "<p>Phản ứng dị ứng nặng (phản vệ) có thể xảy ra ở bất kỳ đợt nào, thường ngay sau khi thuốc vào cơ thể hoặc trong giờ đầu (Bộ Y tế, Quyết định 1514). "
    "<b>Báo điều dưỡng ngay</b> khi thấy ngứa, nổi mề đay, sưng môi, khó thở, tức ngực, choáng, đau bụng hoặc nôn; và khi chỗ truyền đau, rát, sưng. "
    "Nếu các dấu hiệu dị ứng xuất hiện sau khi đã về nhà, hãy gọi 115.</p>",

    h2(3, "sot", "Sốt khi đang hóa trị: luôn coi là cấp cứu"),
    "<p>Hóa trị làm giảm <b>bạch cầu</b>, lực lượng chống nhiễm trùng của cơ thể. Khi bạch cầu rất thấp, nhiễm trùng có thể trở nặng nhanh mà dấu hiệu duy nhất là sốt; "
    "theo Bộ Y tế, chỉ khoảng 30% trường hợp tìm được nơi nhiễm trùng. Vì vậy Bộ Y tế yêu cầu dùng kháng sinh phổ rộng <b>ngay lập tức</b>, và NICE (Anh) cũng xếp tình trạng này là cấp cứu.</p>",
    box("danger", "Đang hóa trị mà có một trong các dấu hiệu sau: đến bệnh viện ngay, kể cả ban đêm",
        ul([
            "Sốt từ 38°C, hoặc rét run dù chưa thấy sốt.",
            "Mệt lả, lơ mơ, thở nhanh, tay chân lạnh, tiểu rất ít. Người lớn tuổi hoặc đang dùng corticoid có thể nhiễm trùng mà không sốt.",
            "Khó thở, đau ngực, sưng đau một bên chân.",
            "Nôn ra máu, đi ngoài phân đen, chảy máu không cầm, nổi nhiều chấm đỏ hoặc vết bầm.",
            "Nôn hoặc tiêu chảy liên tục, không giữ được nước và thuốc.",
            "Đau bụng dữ dội, bụng cứng hoặc chướng căng.",
        ]) + f"<p>Gọi <strong>115</strong> khi khó thở, lơ mơ hoặc ngất. Nói ngay câu đầu tiên: “<strong>Tôi đang hóa trị</strong>”, và đưa thẻ hóa trị. Xem thêm tại {NGUYHIEM}.</p>"),
    ul([
        "<b>Đo nhiệt độ khi thấy ớn lạnh, mệt bất thường</b>, và đo trước khi uống thuốc hạ sốt, vì thuốc có thể che mất cơn sốt.",
        "<b>Dưới 38°C nhưng thấy không khỏe</b>: gọi cho khoa điều trị, đừng chờ.",
        "<b>Dễ gặp hơn</b> ở người từ 65 tuổi, suy dinh dưỡng, thiếu máu, có bệnh kèm theo, có vết thương hở, hoặc đã từng sốt ở đợt trước.",
        "<b>Thuốc tăng bạch cầu (G-CSF)</b>: Bộ Y tế khuyên dùng phòng khi phác đồ có nguy cơ cao, khi nguy cơ trung bình kèm yếu tố thuận lợi, hoặc khi đợt trước đã bị sốt. Hãy hỏi bạn có thuộc nhóm này không.",
        "<b>Phòng nhiễm trùng mỗi ngày</b>: rửa tay, ăn chín uống sôi, giữ sạch răng miệng, tránh gần người đang sốt hoặc ho.",
    ]),

    h2(4, "xu-tri-tai-nha", "Xử trí từng khó chịu tại nhà"),
    fig("htdd-tac-dung-phu.svg", "Các tác dụng phụ thường gặp của thuốc điều trị ung thư dạ dày theo vị trí trên cơ thể và thuốc hay gây ra", "Tác dụng phụ theo vị trí và loại thuốc. Đồ họa: Family Doctor, hình sơ họa"),
    h3("buon-non", "Buồn nôn, nôn"),
    "<p>Hướng dẫn MASCC/ESMO 2023 xếp <b>cisplatin</b> vào nhóm rất dễ nôn; <b>oxaliplatin, irinotecan, trastuzumab deruxtecan</b> nhóm vừa; "
    "paclitaxel, docetaxel, 5-FU, capecitabine nhóm thấp. Bác sĩ chọn thuốc chống nôn theo mức này.</p>",
    ul([
        "<b>Uống thuốc chống nôn đúng giờ theo đơn</b>, kể cả khi chưa buồn nôn. Nôn có thể đến muộn, từ ngày thứ 2 đến ngày thứ 5 sau truyền.",
        "<b>Vẫn nôn dù đã uống thuốc</b>: báo bác sĩ, đợt sau có thể đổi sang phối hợp mạnh hơn.",
        "<b>Cách ăn</b> (Bộ Y tế, 6/2026): 5–6 bữa nhỏ; món ít mùi, để nguội; thêm gừng, bạc hà hoặc vị chua; uống nước xa bữa; ngồi hoặc tựa cao ít nhất 1 giờ sau ăn. Tránh đồ chiên rán, cay, nồng mùi.",
        "<b>Vừa nôn xong</b>: súc miệng, chờ khoảng 30 phút rồi nhấp từng ngụm nhỏ.",
        "Bộ Y tế nhấn mạnh các cách trên chỉ hỗ trợ, <b>không thay thuốc chống nôn</b>. MASCC/ESMO cũng nhận xét lợi ích của gừng chưa rõ ràng khi đã dùng thuốc chống nôn đúng cách.",
    ]),
    h3("tieu-chay", "Tiêu chảy"),
    "<p>Hay gặp nhất với irinotecan và 5-FU truyền nhanh. Nặng có thể gây mất nước, tụt huyết áp, phải nằm viện.</p>",
    ul([
        "<b>Bù nước trước tiên</b>: oresol pha đúng tỉ lệ ghi trên gói; thêm nước cháo muối, nước dừa.",
        "<b>Nên ăn</b>: chuối chín, khoai tây, cà rốt luộc, thịt gà nạc, cá nạc, sữa chua, chia nhỏ bữa. <b>Tạm tránh</b> cà phê, trà đặc, rượu bia, đồ dầu mỡ, rau sống, măng, gạo lứt, đồ ngọt nhiều đường, sữa nhiều lactose.",
        "<b>Hỏi khoa điều trị trước khi uống thuốc cầm tiêu chảy.</b> Nếu đang dùng thuốc miễn dịch, tiêu chảy có thể là viêm ruột và cần điều trị khác hẳn.",
        "<b>Đang uống capecitabine hoặc TS-1</b> mà đi ngoài nhiều hơn hẳn bình thường: gọi trong ngày, bác sĩ có thể cho tạm ngưng thuốc.",
    ]),
    h3("tao-bon", "Táo bón"),
    ul([
        "Theo Bộ Y tế, táo bón có thể do thuốc giảm đau, hóa chất hoặc khối u chèn ép, nên cần tìm nguyên nhân.",
        "Ăn khoai lang, đu đủ, thanh long, chuối chín, rau lá mềm nấu kỹ; uống khoảng 1,5–2 lít nước mỗi ngày nếu bác sĩ không hạn chế; đi bộ, xoa bụng nhẹ, đi vệ sinh đúng giờ.",
        "<b>Bụng chướng, đau quặn từng cơn, nôn, không xì hơi được</b>: nghi tắc ruột. Không tự uống thuốc xổ, không cố ăn thêm chất xơ, hãy đến bệnh viện.",
    ]),
    h3("loet-mieng", "Loét miệng, khô miệng"),
    ul([
        "Chải răng bằng bàn chải mềm sau ăn và trước khi ngủ. Súc miệng nhiều lần trong ngày bằng <b>nước muối loãng</b>: MASCC/ISOO cho biết cách này lành tính, giúp sạch và dễ chịu, dù chưa đủ bằng chứng là ngừa được loét.",
        "Chọn món mềm, ẩm, để nguội như cháo, súp, sữa chua; tránh cay, mặn, cứng, rượu bia.",
        "<b>Ngậm đá lạnh</b> khi truyền nhanh 5-FU giúp ngừa loét miệng, nhưng người dùng <b>oxaliplatin lại cần tránh lạnh</b>. Vì vậy chỉ ngậm khi được hướng dẫn.",
        "Đau đến mức khó ăn uống, có mảng trắng hoặc chảy máu trong miệng: gọi khoa trong ngày.",
    ]),
    h3("te-bi", "Tê bì tay chân, sợ lạnh"),
    "<p>Gặp với oxaliplatin, cisplatin, paclitaxel, docetaxel. Một tổng quan ghi nhận khoảng <b>68%</b> người bệnh bị trong tháng đầu sau hóa trị, và <b>30%</b> vẫn còn sau 6 tháng. "
    "Hiện <b>chưa có thuốc nào phòng được</b>, nên báo sớm để chỉnh liều là quan trọng nhất.</p>",
    ul([
        "<b>Đang dùng oxaliplatin</b>: không uống nước đá, không chạm tay trần vào đồ trong tủ lạnh, giữ ấm tay và cổ. Muốn ăn đồ nguội cho đỡ buồn nôn thì để ở nhiệt độ phòng, không ăn ngay khi vừa lấy từ tủ lạnh.",
        "<b>Phòng bỏng và ngã</b>: thử độ nóng của nước trước khi tắm, mang găng khi nấu ăn, đi giày dép vừa chân, bật đèn ban đêm, xem hai bàn chân mỗi tối.",
        "<b>Báo ngay</b> khi khó cài nút áo, hay làm rơi đồ hoặc đi không vững.",
        "<b>Đã đau rát do tổn thương thần kinh</b>: bác sĩ có thể kê duloxetine. Tập sức cơ, thăng bằng và đi bộ đều đặn cũng có thể giúp bớt triệu chứng.",
    ]),
    h3("tay-chan", "Đỏ rát, bong da bàn tay, bàn chân"),
    "<p>Gặp ở khoảng 22–77% người uống capecitabine, nhiều người bị ngay trong hai đợt đầu.</p>",
    ul([
        "Thoa kem dưỡng ẩm hằng ngày; tránh nước nóng, chà xát, đi bộ quá lâu; mang tất mềm, giày rộng.",
        "<b>Báo khi mới bắt đầu đỏ, đau</b>: bác sĩ có thể cho nghỉ thuốc ít ngày hoặc giảm liều. Đừng cố chịu đến khi phồng rộp.",
        "<b>Thuốc phòng</b>: trong một thử nghiệm lớn, <b>gel diclofenac bôi</b> giảm tỉ lệ bị từ mức vừa trở lên từ 15,0% còn 3,8%. Hãy hỏi bác sĩ trước khi dùng; không thay bằng diclofenac uống vì hại dạ dày. "
        "Kem urê 10% không ngừa được trong một thử nghiệm tại Thái Lan.",
    ]),
    h3("met-moi", "Mệt mỏi"),
    ul([
        "<b>Vận động nhẹ, đều đặn</b>: Bộ Y tế khuyên duy trì vận động trong lúc dùng thuốc; ASCO 2022 cũng khuyên tập sức bền và sức cơ khi đang điều trị. Bắt đầu bằng 5–10 phút đi bộ, vài lần mỗi ngày.",
        "<b>Không tập</b> khi đang sốt, nhiễm trùng, choáng, hoặc khi bác sĩ báo thiếu máu nặng, tiểu cầu rất thấp.",
        "Mệt tăng nhanh, xanh xao, khó thở: cần xét nghiệm máu. Với thuốc miễn dịch, cần kiểm tra thêm tuyến giáp và tuyến thượng thận.",
    ]),
    h3("rung-toc", "Rụng tóc"),
    ul([
        "Tùy thuốc: khoảng 80% với paclitaxel, docetaxel; 60–100% với irinotecan, epirubicin; 10–50% với nhóm 5-FU.",
        "Tóc thường mọc lại 3–6 tháng sau khi kết thúc hóa trị, có thể khác màu hoặc khác độ xoăn. Một số ít người mọc lại không đủ.",
        "Nên cắt ngắn trước, dùng khăn hoặc mũ mềm. Mũ làm lạnh da đầu có thể giảm rụng tóc nhưng không hợp với người bị tê bì nặng do oxaliplatin, cisplatin.",
    ]),
    h3("cuc-mau-dong", "Sưng một bên chân, khó thở: nghĩ đến cục máu đông"),
    "<p>Trong thang điểm Bộ Y tế sử dụng, ung thư dạ dày thuộc nhóm có nguy cơ huyết khối <b>rất cao</b>. Hãy đi lại thường xuyên, tránh nằm một chỗ. "
    "Thuốc chống đông phòng ngừa chỉ dành cho người có nguy cơ cao và do bác sĩ quyết định, vì khối u dạ dày cũng dễ chảy máu.</p>",

    h2(5, "mien-dich-nham-dich", "Thuốc miễn dịch và thuốc nhắm đích: dấu hiệu riêng"),
    h3("mien-dich", "Thuốc miễn dịch"),
    "<p>Thuốc giúp hệ miễn dịch tấn công khối u, nhưng đôi khi hệ miễn dịch tấn công cả cơ quan lành. Phần lớn xử trí được nếu báo sớm: tạm dừng thuốc và dùng corticoid theo chỉ định.</p>",
    fig("htdd-mien-dich.svg", "Thời điểm thường xuất hiện tác dụng phụ của thuốc miễn dịch: da tuần 3 đến 4, ruột tuần 5 đến 10, gan tuần 1 đến 15, và có thể sau khi ngưng thuốc", "Tác dụng phụ của thuốc miễn dịch thường xuất hiện khi nào? " + GRAPHIC),
    table(["Dấu hiệu", "Có thể là"], [
        ["Ban đỏ, ngứa", "Viêm da, thường sớm nhất, khoảng tuần 3–4"],
        ["Tiêu chảy, đau bụng, phân có máu", "Viêm ruột, thường sau 5–10 tuần; khoảng 11% người dùng bị tiêu chảy"],
        ["Ho mới, khó thở, đau ngực, sốt", "Viêm phổi, khoảng 4%"],
        ["Vàng mắt, nước tiểu sậm", "Viêm gan; thường không có triệu chứng nên cần xét nghiệm định kỳ"],
        ["Mệt, sợ lạnh; hoặc hồi hộp, sụt cân", "Suy giáp (khoảng 8%) hoặc cường giáp (khoảng 5%)"],
        ["Khát nhiều, tiểu nhiều, nôn, sụt cân nhanh", "Đái tháo đường khởi phát đột ngột, khoảng 1%"],
        ["Sụp mi, nhìn đôi, khó nuốt, yếu cơ; đau ngực, tim đập loạn", "Nhược cơ, viêm cơ tim: hiếm nhưng rất nguy hiểm, gọi <b>115</b>"],
    ]),
    "<p>Theo SITC 2021, tác dụng phụ có thể xuất hiện <b>bất cứ lúc nào, kể cả sau khi ngưng thuốc trên 6–12 tháng</b>. "
    "Vì vậy, sau này khám vì bất cứ lý do gì, hãy nói bạn <b>từng dùng thuốc miễn dịch</b>.</p>",
    h3("nham-dich", "Thuốc nhắm đích"),
    ul([
        "<b>Trastuzumab deruxtecan (T-DXd)</b>: đáng ngại nhất là <b>viêm phổi kẽ</b>. Trong thử nghiệm DESTINY-Gastric04, tỉ lệ này là 13,9%, phần lớn nhẹ. "
        "Dấu hiệu sớm thường là khó thở khi gắng sức, sau đó là ho, sốt. Báo <b>ngay trong ngày</b>: phát hiện sớm và ngưng thuốc kịp là điều quyết định.",
        "<b>Zolbetuximab</b>: khoảng 3/4 người dùng bị buồn nôn, 2/3 bị nôn, nhiều nhất ở lần truyền đầu. Nhân viên y tế có thể tạm dừng, truyền chậm lại và thêm thuốc. Các lần sau thường nhẹ hơn, đừng vội bỏ thuốc.",
        "<b>Trastuzumab</b>: có thể ảnh hưởng chức năng tim. Hội Tim mạch châu Âu khuyên siêu âm tim trước khi dùng và mỗi 3 tháng trong năm đầu. Báo khi phù chân, khó thở khi nằm.",
        "<b>Ramucirumab</b>: đo huyết áp tại nhà, mang sổ ghi khi tái khám.",
    ]),

    h2(6, "an-uong", "Ăn uống để giữ cân khi hóa trị"),
    "<p>Hướng dẫn dinh dưỡng của Bộ Y tế (6/2026) nhấn mạnh việc ăn đủ và duy trì vận động trong suốt thời gian dùng thuốc. "
    "Mục tiêu mỗi ngày là <b>25–30 kcal</b> và <b>ít nhất 1,2 g đạm</b> cho mỗi kg cân nặng. Người nặng 50 kg cần khoảng 1.250–1.500 kcal và 60 g đạm.</p>",
    table(["Khi bị", "Cách ăn theo Bộ Y tế (2026)"], [
        ["<b>Chán ăn</b>", "Ăn lúc khỏe nhất, thường là buổi sáng; thêm bữa nhẹ trước khi ngủ; cho thêm dầu, sữa vào cháo, súp; dùng sữa năng lượng cao ở bữa phụ; không uống nhiều canh trong bữa. Tránh cháo trắng loãng, gạo lứt muối mè vì ít chất"],
        ["<b>Đắng miệng, thay đổi mùi vị</b>", "Thêm vị chua, ngọt nhẹ, sả, gừng, húng; dùng thìa đũa gỗ hoặc nhựa; thịt lợn, bò có vị lạ thì đổi sang gà, cá, trứng, đậu phụ. Thường đỡ dần sau khi kết thúc đợt điều trị"],
        ["<b>Khô miệng</b>", "Món mềm, nhiều nước như cháo, mì, bún, phở, súp; nhai kẹo cao su không đường; tránh đồ khô cứng, cay, mặn, rượu bia, cà phê. Khô miệng dễ gây sâu răng, nên giữ sạch răng miệng"],
        ["<b>Khó nuốt</b>", "Món mịn, trơn, xay nhuyễn nhưng vẫn giàu đạm; chia nhỏ bữa. Nuốt nghẹn tăng dần thì phải báo bác sĩ"],
    ]),
    ul([
        "<b>Cân mỗi tuần một lần.</b> Sụt trên 5% cân nặng trong 6 tháng (người 50 kg sụt hơn 2,5 kg) là dấu hiệu cần đánh giá dinh dưỡng, đừng chờ đến hẹn.",
        "<b>Ăn không đủ dù đã được tư vấn và uống thêm sữa dinh dưỡng</b>: Bộ Y tế khuyên nuôi qua ống thông, hoặc truyền dinh dưỡng khi không dùng được đường ruột.",
        "<b>Không nhịn ăn, không theo keto</b> hay các chế độ nghèo năng lượng để “bỏ đói khối u”.",
        "<b>Glutamine</b>: Bộ Y tế (2026) cho biết chưa đủ dữ liệu về việc bổ sung khi hóa trị.",
        f"<b>Đã cắt dạ dày</b>: xem thêm cách chia bữa và phòng dumping trong bài {a(S6, 'Sau cắt dạ dày')}.",
    ]),

    h2(7, "thuoc-uong-an-toan", "Thuốc hóa trị uống và an toàn cho người nhà"),
    ul([
        "<b>Uống đúng ngày, đúng giờ</b>; ghi rõ ngày uống và ngày nghỉ lên lịch. <b>Quên một lần thì không uống bù gấp đôi</b>: uống liều kế tiếp đúng giờ, ghi lại và hỏi khoa điều trị.",
        "<b>Không bẻ, nghiền hoặc nhai</b> viên thuốc hóa trị. Khó nuốt thì báo bác sĩ.",
        "<b>Đang sốt, tiêu chảy nhiều hoặc loét miệng nặng</b>: gọi khoa trước khi uống viên tiếp theo.",
        "<b>Dọn chất nôn, phân, nước tiểu</b>: người nhà đeo găng, rửa tay trước và sau; dội bồn cầu hai lần; giặt riêng quần áo, ga giường bị dính. Nên giữ cách này trong suốt thời gian uống thuốc và 4–7 ngày sau khi ngưng.",
        "<b>Thuốc thừa</b>: mang trả bệnh viện, không cho người khác, không vứt vào bồn cầu.",
    ]),
    "<p>Ung thư không lây. Ôm, nắm tay, ngồi ăn cùng nhau là điều người bệnh rất cần.</p>",

    h2(8, "bo-y-te-va-the-gioi", "Bộ Y tế và thế giới: giống và khác ở đâu?"),
    table(["Bộ Y tế", "Hướng dẫn quốc tế"], [
        ["<b>Ngưỡng sốt</b>: từ 38,3°C đo một lần, hoặc từ 38°C kéo dài trên 1 giờ, kèm bạch cầu trung tính rất thấp", "NICE (Anh): trên 38°C; và chỉ cần người đang điều trị ung thư thấy không khỏe là đã phải nghĩ đến nhiễm trùng nặng"],
        ["<b>Kháng sinh</b>: phổ rộng, dùng ngay", "Giống nhau"],
        ["<b>Thuốc tăng bạch cầu</b>: dùng phòng khi nguy cơ trên 20%, hoặc 10–20% kèm yếu tố thuận lợi", "NICE: không dùng thường quy, trừ khi là một phần của phác đồ hoặc để giữ đúng liều hóa trị"],
        ["<b>Chống nôn</b> (2026): cách ăn chỉ hỗ trợ, không thay thuốc", "MASCC/ESMO 2023: chọn thuốc theo mức nguy cơ; nhóm nguy cơ cao dùng phối hợp 4 thuốc"],
        ["<b>Dinh dưỡng</b> (2026): 25–30 kcal/kg, ít nhất 1,2 g đạm/kg", "Châu Âu (ESMO 2021): giống nhau"],
        ["<b>Glutamine</b>: năm 2020 có gợi ý dùng; bản 2026 ghi chưa đủ dữ liệu khi hóa trị", "MASCC/ISOO 2020: chỉ gợi ý cho người hóa xạ trị vùng đầu cổ"],
        ["<b>Gen DPYD</b>: chưa đề cập (2020)", "FDA (Hoa Kỳ): khuyên xét nghiệm trước khi dùng 5-FU, capecitabine"],
    ]),
    "<p>Khi hai bên khác nhau về ngưỡng sốt, bài viết chọn mức an toàn hơn cho người ở nhà: <b>từ 38°C là đi bệnh viện</b>, không chờ đủ một giờ.</p>",

    h2(9, "cau-hoi-nen-hoi", "Những câu nên hỏi bác sĩ"),
    ul([
        "Tên các thuốc của tôi là gì, mỗi đợt mấy tuần, tổng cộng bao nhiêu đợt?",
        "Tôi đã xét nghiệm viêm gan B chưa? Có cần uống thuốc phòng không?",
        "Tôi có nên xét nghiệm gen DPYD không, làm ở đâu?",
        "Tôi có cần thuốc tăng bạch cầu không?",
        "Khi sốt ban đêm, tôi gọi số nào, đến bệnh viện nào gần nhất?",
        "Thuốc tim mạch, đái tháo đường, chống đông, thuốc nam tôi đang dùng có tiếp tục được không?",
        "Tôi và người nhà nên tiêm phòng gì, vào lúc nào? Tôi có cần tránh thai không?",
        "Chi phí mỗi đợt bao nhiêu, bảo hiểm y tế chi trả phần nào?",
    ]),
    box("warn", "Đừng âm thầm bỏ điều trị",
        "<p>Nếu quá khó chịu, hãy nói với bác sĩ trước khi quyết định dừng. Có thể đổi thuốc chống nôn, giảm liều, giãn lịch hoặc đổi phác đồ. "
        "Hãy báo mọi loại thuốc nam, thực phẩm chức năng đang dùng, vì một số loại có thể tương tác với thuốc điều trị.</p>"),
])
F7 = [
    ("Sốt 37,8°C khi đang hóa trị có cần đi bệnh viện không?", "Hãy gọi cho khoa điều trị và đo lại sau khoảng 30 phút, đừng uống hạ sốt để chờ. Nếu lên đến 38°C, hoặc có rét run, mệt lả, khó thở ở bất kỳ nhiệt độ nào, hãy đến bệnh viện ngay."),
    ("Hóa trị có phải kiêng thịt đỏ, hải sản, sữa không?", "Không cần kiêng theo truyền miệng. Người bệnh cần đủ đạm từ thịt, cá, trứng, sữa, đậu. Bộ Y tế (6/2026) khuyên không theo chế độ ăn nghèo năng lượng, kể cả keto. Chỉ nên tránh đồ sống, rượu bia và tạm tránh món làm bạn khó chịu."),
    ("Quên uống một liều capecitabine hoặc TS-1 thì làm sao?", "Không uống bù gấp đôi. Uống liều kế tiếp đúng giờ, ghi lại liều đã quên và báo cho khoa điều trị. Nếu vừa uống xong đã nôn, cũng đừng tự uống lại mà hãy gọi hỏi."),
    ("Hóa trị có rụng hết tóc không?", "Tùy thuốc. Paclitaxel, docetaxel và irinotecan hay gây rụng nhiều; capecitabine và 5-FU thường gây rụng ít hơn. Tóc thường mọc lại sau khi kết thúc hóa trị 3–6 tháng."),
    ("Người đang hóa trị có cần cách ly không?", "Không cần cách ly hoàn toàn và vẫn nên ở gần người thân. Nên tránh nơi đông đúc và người đang sốt, ho trong những ngày bạch cầu thấp; hãy hỏi bác sĩ thời điểm đó với phác đồ của bạn."),
    ("Thuốc miễn dịch có phải là hóa trị không?", "Không. Hóa trị diệt tế bào phân chia nhanh, còn thuốc miễn dịch giúp hệ miễn dịch nhận ra tế bào ung thư. Hai loại thường được dùng cùng nhau nhưng tác dụng phụ khác nhau, nên cần biết rõ bạn đang dùng loại nào."),
    ("Có nên uống nấm linh chi, nhân sâm, thuốc nam khi hóa trị không?", "Không nên tự dùng. Một số sản phẩm có thể tương tác với thuốc điều trị hoặc ảnh hưởng đến gan. Hãy mang sản phẩm đến hỏi bác sĩ, và đừng thay thế thuốc điều trị bằng các sản phẩm này."),
]

# ================================================================ 8. GIAI ĐOẠN MUỘN, GIẢM ĐAU, CHĂM SÓC TẠI NHÀ
B8 = "".join([
    "<p>Khi nghe “giai đoạn cuối”, nhiều gia đình nghĩ rằng không còn gì để làm. Thật ra vẫn còn rất nhiều việc giúp người bệnh "
    "<b>bớt đau, ngủ được, ăn được chút món mình thích và ở bên người thân</b>. Phần lớn có thể làm tại nhà nếu được hướng dẫn.</p>",
    "<p>Cũng cần phân biệt: <b>giai đoạn IV</b> (ung thư đã di căn) không đồng nghĩa với những ngày cuối đời. Nhiều người giai đoạn IV vẫn đi lại, sinh hoạt và điều trị trong nhiều tháng, có người lâu hơn. "
    f"Các thuốc điều trị ở giai đoạn này được viết trong bài {a(S5, 'Chẩn đoán, giai đoạn và điều trị')}; bài này nói về giảm đau, ăn uống và chăm sóc.</p>",
    box("info", "Năm điều cần nhớ",
        ul([
            "<b>Chăm sóc giảm nhẹ không phải là bỏ cuộc.</b> Bộ Y tế (6/2026) khuyên thực hiện trong suốt quá trình bệnh, song song với điều trị ung thư.",
            "<b>Đau là triệu chứng điều trị được.</b> Hãy nói ra mức đau, đừng cố chịu để “dành thuốc cho sau này”.",
            "<b>Đừng để nỗi lo “morphin làm mất sớm” cản trở việc giảm đau</b>: hướng dẫn châu Âu (ESMO 2021) khuyên nỗi lo này không nên ảnh hưởng đến quyết định dùng thuốc.",
            "<b>Không tự mua thuốc giảm đau kháng viêm</b> như ibuprofen, diclofenac, vì dễ gây chảy máu dạ dày.",
            "<b>Những ngày cuối, không ép ăn.</b> Truyền dịch không làm bớt khát; giữ ẩm miệng, giảm đau và ở bên cạnh mới giúp người bệnh dễ chịu.",
        ])),
    fig("gndd-giam-nhe.svg", "Chăm sóc giảm nhẹ bắt đầu từ sớm, song song với điều trị ung thư, và tăng dần khi bệnh tiến triển", "Chăm sóc giảm nhẹ đi cùng điều trị ung thư. Đồ họa: Family Doctor, hình sơ họa"),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 1514 (2020)", "Điều trị đau, dịch ổ bụng, chảy máu tiêu hóa, di căn cột sống"],
        ["<b>Bộ Y tế</b>: Quyết định 3127 (2020)", "Điều trị giảm nhẹ trong ung thư dạ dày"],
        ["<b>Bộ Y tế</b>: Quyết định 1768 (6/2026)", "Ăn uống khi bệnh nặng dần và trong những ngày cuối"],
        ["<b>Bộ Y tế</b>: Thông tư 26 (2025)", "Quy định kê đơn, nhận và trả thuốc giảm đau gây nghiện"],
        ["<b>Quốc tế</b>: WHO 2018; NICE CG140 (Anh)", "Dùng morphin và thuốc giảm đau mạnh an toàn"],
        ["<b>Quốc tế</b>: ESMO 2021; NICE NG31, CG179; MASCC 2022", "Chăm sóc cuối đời; phòng loét tì đè; tắc ruột"],
        ["<b>Nghiên cứu tại Việt Nam</b> (2021, 2026)", "Hiệu quả của chăm sóc giảm nhẹ; nhu cầu của người chăm sóc"],
    ]),

    h2(1, "cham-soc-giam-nhe", "Chăm sóc giảm nhẹ là gì, bắt đầu khi nào?"),
    "<p>Chăm sóc giảm nhẹ là <b>giảm đau và các khó chịu khác, hỗ trợ ăn uống, tinh thần và cuộc sống</b> cho cả người bệnh lẫn gia đình. "
    "Hướng dẫn ung thư dạ dày của Bộ Y tế nêu mục đích là nâng cao chất lượng sống, bằng những biện pháp đơn giản, dễ thực hiện ở các cơ sở y tế khác nhau.</p>",
    ul([
        "<b>Bắt đầu sớm</b>: khi bệnh còn điều trị được, chăm sóc giảm nhẹ đi song song với hóa trị, thuốc nhắm đích hoặc miễn dịch. Khi bệnh nặng dần, phần chăm sóc này tăng lên.",
        "<b>Có hiệu quả ở Việt Nam</b>: theo dõi 134 người tại Khoa Chăm sóc giảm nhẹ, Bệnh viện Ung Bướu TP.HCM, các triệu chứng thể chất giảm nhanh trong những tháng đầu. Triệu chứng có thể tăng lại khi bệnh nặng thêm, nên cần theo dõi liên tục.",
        "<b>Nên hỏi ngay</b> khi có đau, nôn, khó thở, mất ngủ, lo âu, hoặc khi gia đình bối rối trước các lựa chọn: “Bệnh viện mình có khoa hoặc bác sĩ chăm sóc giảm nhẹ không?”.",
    ]),

    h2(2, "giam-dau", "Giảm đau: đừng cố chịu"),
    "<p>Theo Bộ Y tế, 80–85% người bệnh ung thư có đau ở các mức độ khác nhau. Mục tiêu điều trị đi theo từng bước: <b>ngủ được không đau</b>, rồi <b>không đau khi nằm nghỉ</b>, rồi <b>bớt đau khi đi lại</b>.</p>",
    h3("do-muc-dau", "Cho điểm cơn đau từ 0 đến 10"),
    "<p>0 là không đau, 10 là đau nhất có thể tưởng tượng. Bộ Y tế chia: <b>1–4 nhẹ, 5–7 vừa, 8–10 nặng</b>. Mỗi ngày hãy ghi lại: đau ở đâu, kiểu đau (âm ỉ, quặn, rát bỏng, như điện giật), mấy điểm, uống thuốc lúc nào, bao lâu thì đỡ. "
    "Vài dòng ghi chép này giúp bác sĩ chỉnh thuốc nhanh hơn nhiều.</p>",
    fig("gndd-thang-dau.svg", "Thang đau từ 0 đến 10 và nhóm thuốc giảm đau tương ứng theo Bộ Y tế", "Mức đau và nhóm thuốc theo Bộ Y tế. " + GRAPHIC),
    table(["Mức đau", "Nhóm thuốc bác sĩ có thể chọn"], [
        ["<b>Nhẹ</b> (1–4 điểm)", "Thuốc không gây nghiện như paracetamol"],
        ["<b>Vừa</b> (5–7 điểm)", "Thuốc giảm đau nhóm opioid yếu như tramadol, codein, thường phối hợp paracetamol"],
        ["<b>Nặng</b> (8–10 điểm)", "Opioid mạnh như morphin, oxycodone, miếng dán fentanyl"],
        ["<b>Rát bỏng, như điện giật</b> (đau thần kinh)", "Thêm một số thuốc chống trầm cảm hoặc chống co giật; các thuốc này có tác dụng giảm đau thần kinh"],
    ]),
    ul([
        "<b>Uống nếu còn uống được</b>, và uống <b>đúng giờ</b>, không đợi đau mới uống (Bộ Y tế, WHO).",
        "<b>Có sẵn thuốc cho cơn đau đột ngột</b>: người dùng opioid đều đặn nên có thêm thuốc tác dụng nhanh theo đơn (WHO, NICE). Hỏi bác sĩ dùng thuốc nào, cách bao lâu được dùng lại, khi nào phải gọi.",
        "<b>Kiểm tra thuốc cảm</b> trong nhà: nhiều loại có sẵn paracetamol, uống chung dễ quá liều và hại gan.",
        "<b>Không tự mua thuốc giảm đau kháng viêm</b> (ibuprofen, diclofenac, naproxen, meloxicam…). Bộ Y tế lưu ý nhóm này gây viêm loét dạ dày, đặc biệt nguy hiểm khi có khối u ở dạ dày.",
    ]),
    h3("lo-lang-morphin", "Những lo lắng thường gặp về morphin"),
    table(["Nhiều người nghĩ", "Thực tế"], [
        ["“Dùng morphin nghĩa là sắp mất”", "Morphin được chọn theo <b>mức đau</b>, không theo thời gian còn lại. Có người dùng nhiều tháng và vẫn sinh hoạt"],
        ["“Morphin làm mất sớm hơn”", "ESMO 2021: nỗi lo này <b>không nên ảnh hưởng</b> đến quyết định dùng thuốc giảm đau nhóm opioid"],
        ["“Dùng sẽ bị nghiện”", "Cơ thể quen thuốc là bình thường, nên khi ngưng phải <b>giảm dần</b>, không dừng đột ngột (WHO, Bộ Y tế). Điều này khác với nghiện. Dùng đúng đơn và cất thuốc an toàn để tránh lạm dụng"],
        ["“Dùng sớm thì sau này hết tác dụng”", "Liều được điều chỉnh theo cơn đau; khi cần, bác sĩ có thể đổi sang thuốc khác cùng nhóm"],
    ]),
    h3("tac-dung-phu-morphin", "Tác dụng phụ và cách phòng"),
    ul([
        "<b>Táo bón</b>: gần như ai dùng opioid mạnh cũng bị. NICE khuyên uống <b>thuốc nhuận tràng đều đặn ngay từ đầu</b>; Bộ Y tế cũng lưu ý dùng nhuận tràng ở người dùng opioid kéo dài. Không uống khi nghi tắc ruột.",
        "<b>Buồn nôn, buồn ngủ</b>: hay gặp khi mới dùng hoặc mới tăng liều, thường chỉ thoáng qua. Không lái xe trong thời gian này. Buồn nôn kéo dài thì báo để được kê thuốc.",
        "<b>Miếng dán fentanyl</b>: thay mỗi 72 giờ, ghi ngày giờ lên miếng dán, gỡ miếng cũ trước khi dán miếng mới. Không cắt miếng dán, không chườm nóng lên chỗ dán. "
        "Báo bác sĩ khi sốt, ra mồ hôi nhiều hoặc quá gầy, vì WHO khuyên không dùng miếng dán trong các trường hợp này.",
        "<b>Miếng dán đã dùng vẫn còn đủ thuốc để gây chết người ở trẻ nhỏ</b> (FDA). Gập đôi, mặt dính vào trong, để xa trẻ em và hỏi nơi cấp thuốc cách bỏ an toàn.",
        "<b>Không tự tăng liều, không uống rượu, không dùng kèm thuốc ngủ</b> khi chưa hỏi bác sĩ.",
        "<b>Cất thuốc trong tủ có khóa</b>, xa trẻ em; không đưa cho người khác dùng.",
    ]),
    box("danger", "Nghi quá liều thuốc giảm đau mạnh: gọi 115 ngay",
        ul(["Ngủ lịm, gọi hoặc lay không tỉnh.", "Thở rất chậm, thở ngắt quãng, môi hoặc đầu ngón tay tím.", "Con ngươi co rất nhỏ."])
        + "<p>Trong lúc chờ: gỡ miếng dán nếu có, đặt người bệnh nằm nghiêng, không cho uống thêm gì, mang theo vỏ thuốc. "
        "Ở người bệnh đang trong những ngày cuối, buồn ngủ nhiều và thở không đều có thể do bệnh; hãy gọi bác sĩ đang theo dõi để được hướng dẫn.</p>"),
    h3("dau-xuong", "Đau xương, đau lưng do di căn"),
    "<p>Ngoài thuốc giảm đau, <b>xạ trị</b> giúp giảm đau xương; Bộ Y tế nêu các lịch từ 5 đến 20 buổi, còn WHO (2018) khuyên <b>một buổi duy nhất</b>: giảm đau tương đương, đỡ đi lại và đỡ tốn kém, nhưng nguy cơ gãy xương tại chỗ xạ cao hơn. "
    "Thuốc chống hủy xương cũng có thể được dùng. <b>Đau lưng kèm yếu hoặc tê hai chân, bí tiểu, mất tự chủ đại tiện</b> là dấu hiệu tủy sống bị chèn ép: đến bệnh viện ngay trong ngày để tránh liệt.</p>",

    h2(3, "nhan-thuoc", "Nhận thuốc giảm đau gây nghiện: gia đình cần biết gì?"),
    "<p>Morphin và một số thuốc giảm đau mạnh được quản lý chặt. Nắm trước quy định giúp gia đình không bị gián đoạn thuốc. Theo <b>Thông tư 26/2025/TT-BYT</b> (hiệu lực từ 1/7/2025):</p>",
    fig("gndd-nhan-thuoc.svg", "Các bước nhận thuốc giảm đau gây nghiện cho người bệnh ung thư theo Thông tư 26/2025/TT-BYT", "Nhận thuốc giảm đau gây nghiện theo Thông tư 26/2025/TT-BYT. " + GRAPHIC),
    ul([
        "Cơ sở điều trị lập <b>hồ sơ bệnh án ngoại trú</b>; người bệnh hoặc người đại diện viết <b>cam kết</b> sử dụng thuốc theo mẫu.",
        "Mỗi lần kê đơn tối đa <b>30 ngày</b>, chia thành 3 đợt liên tiếp, mỗi đợt không quá <b>10 ngày</b>.",
        "Lĩnh thuốc trong vòng <b>5 ngày</b> kể từ ngày kê đơn. Hãy hỏi rõ ngày nhận đợt 2 và đợt 3.",
        "<b>Người bệnh nằm tại nhà, không đến khám được</b>: cần giấy xác nhận còn cần giảm đau của <b>Trạm trưởng trạm y tế</b> xã, phường, đặc khu (mỗi giấy dùng cho một lần kê đơn), kèm tóm tắt bệnh án. "
        "Nếu nơi kê đơn chính là cơ sở đã điều trị lần gần đây nhất thì không cần tóm tắt bệnh án. Bác sĩ kê đơn phải làm việc tại cơ sở có giường bệnh nội trú.",
        "<b>Thuốc không dùng hết</b> phải trả lại nơi đã cấp hoặc bán để hủy; không được bán, cho hoặc tặng.",
    ]),
    "<p>Quy định có thể được sửa đổi. Trước mỗi lần đi lĩnh thuốc, nên gọi hỏi khoa dược của bệnh viện hoặc trạm y tế.</p>",

    h2(4, "van-de-thuong-gap", "Những vấn đề hay gặp và cách giúp"),
    fig("gndd-van-de.svg", "Các vấn đề hay gặp ở ung thư dạ dày giai đoạn muộn: hẹp môn vị, dịch ổ bụng, chảy máu, tắc ruột, khó thở, đau xương", "Vấn đề hay gặp ở giai đoạn muộn. Đồ họa: Family Doctor, hình sơ họa"),
    table(["Vấn đề", "Có thể làm gì?"], [
        ["<b>Hẹp lối ra dạ dày</b>: nôn thức ăn cũ, no rất nhanh", "Đặt <b>stent</b> qua nội soi hoặc mổ nối vị tràng để ăn lại được. Chọn cách nào tùy sức khỏe và tình trạng bệnh. Trong lúc chờ: ăn lỏng, từng ít một"],
        ["<b>Dịch ổ bụng</b> (bụng báng): bụng căng, khó thở", "Chọc hút dịch giúp dễ chịu nhanh nhưng dịch thường trở lại. Bộ Y tế lưu ý hút nhiều và nhanh có thể gây tụt huyết áp, nên phải làm tại cơ sở y tế"],
        ["<b>Khối u chảy máu</b>: nôn ra máu, phân đen, xanh xao", "<b>Cấp cứu.</b> Có thể cầm máu qua nội soi, xạ trị hoặc nút mạch. Viên sắt cũng làm phân đen, nhưng kèm choáng thì phải đi ngay"],
        ["<b>Tắc ruột</b>: bụng chướng, đau quặn, nôn, không xì hơi", "Đến bệnh viện. Thuốc giảm tiết dịch ruột giúp bớt nôn, thuốc giảm co thắt giúp bớt đau quặn; có thể cần ống thông, stent hoặc mổ. <b>Không uống thuốc xổ</b>"],
        ["<b>Khó thở</b>", "Ngồi tựa cao, mở cửa, quạt nhẹ hướng về mặt. Bác sĩ có thể dùng opioid liều thấp. Oxy chỉ có ích khi máu thiếu oxy (ESMO, NICE)"],
        ["<b>Mệt, gầy sút</b>", "Chia nhỏ việc trong ngày, vận động nhẹ khi còn sức, xử trí đau, thiếu máu, mất ngủ. Xem phần ăn uống bên dưới"],
    ]),

    h2(5, "an-uong", "Ăn uống: vì dễ chịu, không vì con số"),
    "<p>Nhiều gia đình buồn vì nấu gì người bệnh cũng không ăn. Đây thường là do <b>suy mòn ung thư</b>: bệnh làm mất cảm giác thèm ăn và cơ thể không dùng thức ăn như trước. "
    "Không phải người bệnh thiếu cố gắng, cũng không phải lỗi của người nấu. Bộ Y tế (6/2026) khuyên đặt mục tiêu theo từng giai đoạn:</p>",
    table(["Giai đoạn", "Mục tiêu theo Bộ Y tế (2026)"], [
        ["<b>Dự kiến còn trên 6 tháng</b>", "Vẫn cần dinh dưỡng đầy đủ để giữ sức và chịu được điều trị: ăn uống, sữa năng lượng cao, khi cần thì nuôi qua ống thông hoặc tĩnh mạch"],
        ["<b>Vài tuần đến vài tháng</b>", "Nhẹ nhàng, tránh can thiệp xâm lấn; ưu tiên giảm triệu chứng và hỗ trợ tinh thần"],
        ["<b>Những ngày cuối</b>", "Thoải mái là chính. Người bệnh hiếm khi thấy đói; một chút món yêu thích là đủ. Nuôi ăn và truyền dịch thường không giúp ích"],
    ]),
    ul([
        "Bày đĩa nhỏ, món yêu thích, vào lúc người bệnh khỏe nhất trong ngày. Thôi cân và thôi đếm từng bữa khi việc đó chỉ làm cả nhà căng thẳng.",
        "Mời, không ép. “Con để ở đây, khi nào ba muốn thì ăn” dễ chịu hơn “ba phải ăn hết bát này”.",
        "<b>Thuốc giúp thèm ăn</b>: Bộ Y tế nêu megestrol, corticoid khi phù hợp. Châu Âu khuyên corticoid chỉ dùng ngắn, 2–3 tuần, và lưu ý megestrol làm tăng nguy cơ huyết khối. "
        "Gần đây, <b>olanzapine liều thấp</b> có bằng chứng tốt hơn: trong một thử nghiệm 124 người, có cả ung thư dạ dày, 60% tăng ít nhất 5% cân nặng so với 9% ở nhóm dùng giả dược. Hãy hỏi bác sĩ có phù hợp không.",
    ]),

    h2(6, "cham-soc-hang-ngay", "Chăm sóc hằng ngày tại nhà"),
    ul([
        "<b>Phòng loét do nằm lâu</b>: đổi tư thế ít nhất mỗi 4–6 giờ (NICE), thường xuyên hơn khi da đã đỏ; dùng đệm mút dày; kê bắp chân để gót không tì xuống giường; giữ da khô, sạch. "
        "<b>Không xoa bóp hay chà lên vùng da đỏ.</b>",
        "<b>Chăm sóc miệng</b> vài lần mỗi ngày: lau hoặc chải nhẹ, nhấp từng ngụm nước, thoa dưỡng môi.",
        "<b>Phòng ngã</b>: giường thấp, đèn ngủ, dép chống trượt, bô hoặc ghế vệ sinh cạnh giường.",
        "<b>Thuốc</b>: một người phụ trách, một bảng giờ uống. Hỏi bác sĩ có thể bỏ bớt thuốc nào không còn cần thiết.",
        "<b>Giấc ngủ và không khí trong nhà</b>: ánh sáng dịu, ít ồn, giữ nếp sinh hoạt quen thuộc, nhạc hoặc kinh kệ nếu người bệnh thích.",
    ]),
    h3("nguoi-cham-soc", "Người chăm sóc cũng cần được chăm sóc"),
    "<p>Phỏng vấn người nhà và nhân viên y tế tại các bệnh viện ung bướu lớn ở Hà Nội và TP.HCM (2021) cho thấy điều người chăm sóc thiếu nhất là <b>thông tin về bệnh, hướng dẫn cho ăn gì, khi nào</b>, chỗ dựa tinh thần, chỗ ở và tiền bạc. "
    "Hãy chia ca, ngủ đủ, nhờ người khác những việc cụ thể như đi lấy thuốc, nấu một bữa. Hỏi phòng công tác xã hội của bệnh viện về hỗ trợ chi phí. "
    "Nếu bạn mất ngủ kéo dài, kiệt sức hoặc thấy tuyệt vọng, hãy đi khám cho chính mình.</p>",

    h2(7, "noi-chuyen", "Nói chuyện trong gia đình"),
    "<p>Nhiều gia đình muốn giấu bệnh vì thương. Nhưng người bệnh thường cảm nhận được, và việc cả nhà né tránh khiến họ phải lo một mình. "
    "ESMO coi trao đổi rõ ràng và cùng quyết định là điều thiết yếu, bắt đầu bằng việc <b>hỏi người bệnh đã biết gì và muốn biết đến đâu</b>.</p>",
    ul([
        "Câu mở đầu dễ nói: “Ba thấy bệnh mình thế nào?”, “Ba muốn nghe kỹ hay để con lo phần đó?”, “Điều gì làm mẹ lo nhất?”.",
        "Người bệnh có quyền chưa muốn nghe. Hãy để ngỏ: “Khi nào ba muốn hỏi, con sẽ nói thật”.",
        "<b>Nên bàn sớm khi còn tỉnh táo</b>: muốn được chăm sóc ở nhà hay bệnh viện, có muốn hồi sức tích cực không, ai thay mặt quyết định, việc tâm linh, giấy tờ, những người muốn gặp.",
        "Không cần bắt người bệnh “phải lạc quan”. Ngồi cạnh, lắng nghe đã là giúp đỡ.",
    ]),

    h2(8, "nhung-ngay-cuoi", "Những ngày cuối: điều gì là bình thường, nên làm gì?"),
    "<p>Không ai đoán chính xác được thời điểm. Một số thay đổi thường gặp khi người bệnh chỉ còn vài ngày: ngủ gần như cả ngày, ít nói, không còn muốn ăn uống, tay chân lạnh, da nổi vân tím, thở không đều hoặc khò khè, lú lẫn.</p>",
    fig("gndd-ngay-cuoi.svg", "Nên và không nên làm trong những ngày cuối của người bệnh ung thư", "Những ngày cuối: nên và không nên. " + GRAPHIC),
    ul([
        "<b>Khô miệng</b>: lau miệng, làm ẩm môi, cho nhấp ngụm nhỏ khi còn nuốt được. Bộ Y tế và ESMO đều cho biết <b>truyền dịch không làm bớt khát</b>. Có thể thử truyền ngắn ngày khi người bệnh lú lẫn đột ngột nghi do mất nước, theo đánh giá của bác sĩ.",
        "<b>Thở khò khè</b> do dịch đọng ở họng: nghe đáng sợ, nhưng người bệnh thường không nhận biết tiếng thở này. Đổi tư thế nằm nghiêng; hút đờm có thể làm đờm nhiều thêm (ESMO).",
        "<b>Bứt rứt, kích động</b>: kiểm tra xem có đau, bí tiểu hay táo bón không, rồi gọi bác sĩ.",
        "<b>Vẫn tiếp tục thuốc giảm đau</b>, kể cả khi không nuốt được: bác sĩ sẽ đổi sang tiêm dưới da hoặc miếng dán.",
        "<b>Chuẩn bị trước</b>: số điện thoại bác sĩ hoặc trạm y tế, thuốc dự phòng và cách dùng, ai ở cạnh ban đêm. Hãy nói trước với nhau: khi có chuyện sẽ gọi ai, có vào viện nữa không.",
    ]),

    h2(9, "bo-y-te-va-the-gioi", "Bộ Y tế và thế giới: giống và khác ở đâu?"),
    table(["Bộ Y tế", "Hướng dẫn quốc tế"], [
        ["<b>Bắt đầu thuốc giảm đau</b> (2020): đi theo bậc, “không dùng các thuốc opioid ngay từ đầu”", "WHO 2018: chọn theo mức đau. Đau vừa đến nặng có thể dùng opioid ngay, không cần thử lần lượt từng bậc"],
        ["<b>Cơn đau đột xuất</b> (2020): có thuốc tác dụng ngắn như oxycodone; riêng morphin ghi “không cho liều đột xuất”", "WHO, NICE: người dùng opioid đều đặn cần có sẵn thuốc tác dụng nhanh, thường là morphin uống, cho cơn đau đột xuất"],
        ["<b>Táo bón do opioid</b> (2026): dùng thuốc nhuận tràng khi cần", "NICE: kê thuốc nhuận tràng đều đặn cho mọi người bắt đầu opioid mạnh"],
        ["<b>Xạ trị giảm đau xương</b> (2020): 5–20 buổi", "WHO 2018: một buổi duy nhất, giảm đau tương đương, nhưng gãy xương tại chỗ xạ nhiều hơn"],
        ["<b>Ăn uống, truyền dịch cuối đời</b> (2026): ít khi có lợi, không dùng để giảm khát", "ESMO: tương tự. NICE: cân nhắc từng người, có thể thử rồi đánh giá lại mỗi 12 giờ"],
        ["<b>Thuốc giúp thèm ăn</b> (2026): megestrol, corticoid khi phù hợp", "ESMO 2021: corticoid chỉ dùng 2–3 tuần, thận trọng huyết khối với megestrol. ASCO 2023: có thể dùng olanzapine liều thấp"],
    ]),
    "<p>Điểm chung lớn hơn điểm khác: đều coi đau là việc phải điều trị, ưu tiên thuốc uống, lấy sự dễ chịu và mong muốn của người bệnh làm gốc. "
    "Nếu đau chưa đỡ sau khi đã dùng thuốc đúng đơn, hãy báo lại sớm để được chỉnh, đừng chờ đến lần hẹn sau.</p>",

    h2(10, "khi-nao-goi", "Khi nào phải gọi 115 hoặc đến bệnh viện?"),
    box("danger", "Đi ngay khi có",
        ul([
            "Nôn ra máu, đi ngoài phân đen kèm choáng, vã mồ hôi.",
            "Đau dữ dội không đỡ dù đã dùng thuốc đúng đơn; bụng cứng.",
            "Nôn liên tục, bụng chướng căng, không xì hơi được.",
            "Khó thở tăng nhanh, đau ngực, sưng đau một bên chân.",
            "Ngủ lịm gọi không dậy, thở rất chậm khi đang dùng thuốc giảm đau mạnh.",
            "Yếu hoặc tê hai chân, bí tiểu mới xuất hiện.",
            "Sốt từ 38°C, nhất là khi đang hóa trị.",
        ]) + f"<p>Gọi <strong>115</strong> khi khó thở, choáng, ngất. Xem thêm tại {NGUYHIEM}. Nếu gia đình đã thống nhất chăm sóc những ngày cuối tại nhà, hãy gọi trước cho bác sĩ hoặc trạm y tế đang theo dõi.</p>"),
    f"<p>Người bệnh còn đang truyền thuốc nên đọc thêm bài {a(S7, 'Hóa trị và thuốc mới: tác dụng phụ, chăm sóc tại nhà')}.</p>",
])
F8 = [
    ("Ung thư dạ dày giai đoạn cuối sống được bao lâu?", "Không con số nào đúng cho từng người. Tại Hoa Kỳ, khoảng 7% người đã di căn xa sống ít nhất 5 năm; phần lớn ngắn hơn, tùy sức khỏe, dấu ấn khối u và đáp ứng với thuốc. Hãy hỏi bác sĩ: “Đang tính bằng ngày, bằng tuần hay bằng tháng?”, câu trả lời này giúp gia đình chuẩn bị tốt hơn một con số chính xác."),
    ("Dùng morphin có bị nghiện, có làm mất sớm không?", "Dùng đúng đơn để giảm đau khác với nghiện. Cơ thể có thể quen thuốc, nên khi ngưng cần giảm dần theo hướng dẫn. Theo hướng dẫn châu Âu 2021, nỗi lo rút ngắn sự sống không nên cản trở việc dùng thuốc giảm đau nhóm opioid."),
    ("Có nên truyền đạm, truyền nước cho người bệnh khỏe lên không?", "Khi người bệnh còn nhiều tháng và không ăn được, truyền dinh dưỡng có thể có ích theo chỉ định. Trong những ngày cuối, Bộ Y tế (2026) cho biết nuôi ăn và truyền dịch hiếm khi có lợi và không làm bớt khát. Không tự gọi người đến truyền tại nhà khi chưa hỏi bác sĩ."),
    ("Có nên giấu bệnh với người bệnh không?", "Nên hỏi trước xem người bệnh đã biết gì và muốn biết đến đâu, rồi nói thật từng phần theo mong muốn đó. Giấu hoàn toàn thường khiến người bệnh cô đơn và mất cơ hội nói ra điều quan trọng."),
    ("Những ngày cuối nên ở nhà hay vào bệnh viện?", "Tùy mong muốn của người bệnh và khả năng chăm sóc. Ở nhà phù hợp khi đau và khó thở đã được kiểm soát, có người ở cạnh và có nơi để gọi khi cần. Bệnh viện phù hợp hơn khi triệu chứng khó kiểm soát hoặc gia đình quá sức. Đổi ý lúc nào cũng được."),
    ("Bảo hiểm y tế có chi trả khám và chăm sóc tại nhà không?", "Quy định về khám, chữa bệnh tại nhà đang được sửa đổi. Hãy hỏi phòng bảo hiểm y tế của bệnh viện hoặc trạm y tế nơi bạn ở vào thời điểm cần, để biết khoản nào được chi trả và thủ tục ra sao."),
    ("Có nên thử thuốc nam, thuốc gia truyền khi bác sĩ nói đã muộn?", "Nếu người bệnh muốn dùng thêm một sản phẩm, hãy hỏi bác sĩ để tránh hại gan, chảy máu hoặc tương tác thuốc. Đừng bỏ thuốc giảm đau, và cẩn trọng với lời hứa “chữa khỏi” hoặc yêu cầu trả rất nhiều tiền."),
]


def build():
    out = [
        art(S7, "Hóa trị ung thư dạ dày: tác dụng phụ, ăn uống và chăm sóc tại nhà", CAT, B7,
            ["Sốt từ 38°C khi đang hóa trị là cấp cứu: đến bệnh viện ngay, không tự uống kháng sinh.",
             "Phải xét nghiệm viêm gan B trước khi hóa trị (Bộ Y tế, 6/2026).",
             "Uống thuốc chống nôn đúng giờ để phòng; vẫn nôn thì báo để đổi thuốc.",
             "Dùng oxaliplatin: tránh lạnh. Dùng capecitabine: để ý bàn tay, bàn chân đỏ rát và tiêu chảy.",
             "Thuốc miễn dịch có thể gây viêm ruột, phổi, gan, tuyến giáp, kể cả nhiều tháng sau khi ngưng.",
             "Ăn 25–30 kcal và ít nhất 1,2 g đạm cho mỗi kg cân nặng mỗi ngày; không nhịn ăn, không keto.",
             "Người nhà đeo găng khi dọn chất nôn, phân, nước tiểu; giặt riêng đồ bị dính."],
            F7, [R_BYT, R_1514, R_1740, R_BYTDD, R_NON, nice("cg151", "Neutropenic sepsis: prevention and management in people with cancer"),
                 R_SITC, R_MIENG, R_CHAY, R_TEBI, R_TEBI2, R_DA, R_URE, R_TOC, R_TOC2, R_NHA, R_ZOL, R_TDXD, R_DG04, R_ASCOEX, R_MON, R_FDA],
            ("htdd-ba-muc.svg", "Ba mức xử trí khi đang hóa trị: tự chăm sóc tại nhà, gọi khoa điều trị trong ngày, đến bệnh viện ngay", "Ba mức xử trí khi đang hóa trị. " + GRAPHIC),
            "Hóa trị ung thư dạ dày: tác dụng phụ, chăm sóc tại nhà",
            "Chuẩn bị trước hóa trị ung thư dạ dày, xử trí nôn, tiêu chảy, tê bì, rụng tóc tại nhà, dấu hiệu phải đi viện ngay, ăn uống giữ cân theo Bộ Y tế 2026.",
            "Đang hóa trị ung thư dạ dày: chuẩn bị gì, xử trí nôn, tiêu chảy, tê bì, đỏ rát tay chân ra sao, ăn gì để giữ cân và khi nào phải đến bệnh viện ngay."),
        art(S8, "Ung thư dạ dày giai đoạn cuối: giảm đau, ăn uống và chăm sóc tại nhà", CAT, B8,
            ["Chăm sóc giảm nhẹ nên bắt đầu sớm, song song với điều trị ung thư (Bộ Y tế, 6/2026).",
             "Cho điểm đau 0–10 mỗi ngày và uống thuốc đúng giờ; đau chưa đỡ thì báo sớm.",
             "Đừng để nỗi lo “morphin làm mất sớm” cản trở việc giảm đau (ESMO 2021); phòng táo bón ngay từ đầu.",
             "Không tự mua thuốc giảm đau kháng viêm vì dễ gây chảy máu dạ dày.",
             "Đơn thuốc giảm đau gây nghiện: tối đa 30 ngày, chia 3 đợt, lĩnh trong 5 ngày.",
             "Những ngày cuối: không ép ăn; truyền dịch không làm bớt khát, giữ ẩm miệng thì có.",
             "Nôn ra máu, đau dữ dội, ngủ lịm không gọi dậy được, yếu hai chân: đến bệnh viện ngay."],
            F8, [R_1514, R_BYT, R_BYTDD, R_TT26, R_WHOP, nice("cg140", "Palliative care for adults: strong opioids for pain relief"),
                 R_FENT, R_CUOI, nice("ng31", "Care of dying adults in the last days of life"), nice("cg179", "Pressure ulcers: prevention and management"),
                 R_MON, R_OLAN, R_MONVI, R_TACRUOT, R_TACRUOT2, R_CHAYMAU, R_JGCA, R_HCM, R_CSVN, R_ACSSV],
            ("gndd-giam-nhe.svg", "Chăm sóc giảm nhẹ bắt đầu từ sớm, song song với điều trị ung thư, và tăng dần khi bệnh tiến triển", "Chăm sóc giảm nhẹ đi cùng điều trị ung thư. Đồ họa: Family Doctor, hình sơ họa"),
            "Ung thư dạ dày giai đoạn cuối: giảm đau, chăm sóc tại nhà",
            "Giảm đau, dùng morphin an toàn, nhận thuốc theo Thông tư 26/2025, ăn uống và chăm sóc tại nhà cho người ung thư dạ dày giai đoạn cuối, theo Bộ Y tế và WHO.",
            "Giảm đau đúng cách, nhận thuốc giảm đau gây nghiện ra sao, ăn uống thế nào khi bệnh nặng và chăm sóc những ngày cuối tại nhà, theo Bộ Y tế, WHO và châu Âu."),
    ]
    extra = [
        (["Ung thư dạ dày", "Hóa trị", "Thuốc miễn dịch", "Chăm sóc tại nhà"], "hóa trị ung thư dạ dày", 7),
        (["Ung thư dạ dày", "Chăm sóc giảm nhẹ", "Giảm đau", "Chăm sóc tại nhà"], "ung thư dạ dày giai đoạn cuối", 8),
    ]
    for x, (tags, kw, i) in zip(out, extra):
        x["published"] = DAY
        x["modified"] = DAY
        x["tags"] = tags
        x["focus_keyword"] = kw
        x["series"] = SERIES
        x["series_order"] = i
        if x["slug"] == S8:   # gói 1.10.0 (giao đầu giờ chiều 23/12) có bản trước của bài 8
            x["modified"] = "2026-12-23 15:00"
            x["replaces_modified"] = [DAY]
    return out
