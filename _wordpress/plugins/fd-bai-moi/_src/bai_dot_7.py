"""Đợt bài 7 (23/12/2026): chuyên đề "Khám sức khỏe và tầm soát", 6 bài, dành cho người lớn và gia đình.

1. Khám sức khỏe định kỳ theo tuổi          2. Đọc kết quả xét nghiệm máu, nước tiểu
3. Tầm soát ung thư: loại nào nên làm        4. Tính nguy cơ tim mạch và cách giảm
5. Vắc xin cho người lớn, người cao tuổi     6. Chuẩn bị đi khám

Nguyên tắc: văn bản Bộ Y tế làm khung, sau đó so sánh với quốc tế.
Đọc trực tiếp: QĐ 1983/QĐ-BYT 2026, Thông tư 25/2026/TT-BYT, Công văn 5008 và 7311/BYT-KCB 2026, Chỉ thị 17/CT-TTg 2026, QĐ 3898/QĐ-BYT 2025 (vú), QĐ 3792/QĐ-BYT 2024 (cổ tử cung),
  QĐ 3129/2020 và 1740/2026 (gan), 3087/2020 (tiền đái tháo đường), 2388/2024 (thận), 3192/2010 (huyết áp), 320/2014 (hóa sinh), 3848/2026 (Dengue),
  Thông tư 13/2026/TT-BYT (tiêm chủng), QĐ 1982/2026 (dinh dưỡng), QĐ 3805/2014 và 25/2013 (chuẩn bị nội soi, siêu âm, chụp có thuốc cản quang);
  sách Khuyến cáo lịch tiêm chủng 2026 (Hội Y học dự phòng Việt Nam); USPSTF (kể cả điện tim 2018, thuốc lá 2021);
  WHO (COVID-19 2026, zona 2025, cúm 2022, HPV 2022, phế cầu người lớn tuổi 2021, Dengue 2024, viêm gan B 2017, uốn ván 2017, dại 2026, thiếu máu 2024,
  cổ tử cung 2021 và 2026, ung thư 2026, viêm gan C 2026, vận động 2020, ICOPE 2024, 5 thời điểm an toàn thuốc 2019); AAFP 2026–2027; ACIP 2025;
  NICE NG12, NG238; ACS 2025, 2026; Cochrane 2019, 2026; Aust Prescr 2025, Croatia 2013, 2025 (chuẩn bị lấy máu) và các bài truy cập mở được trích dẫn.
Đọc qua tóm tắt hoặc tổng quan: ACC/AHA 2026 (mỡ máu), IDSA 2019, ESC 2025 (vắc xin và tim mạch), NHS-Galleri.
Các điểm cần bác sĩ xác nhận nằm trong _project/PHIEU_NGUON_KHAM_SUC_KHOE.md. Mọi DOI đã đối chiếu Crossref.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_dot_3 import box, h3, ref, nice
from bai_dot_4 import R_ACS26
from bai_dot_5 import R_AP26, R_BYT as R_3127
from bai_dot_6 import R_1514

DAY = "2026-12-23"
SERIES = "kham-suc-khoe-tam-soat"
CAT = "suc-khoe-gia-dinh"

K1 = "kham-suc-khoe-dinh-ky-nguoi-lon-theo-do-tuoi"
K2 = "doc-ket-qua-xet-nghiem-mau-nuoc-tieu"
K3 = "tam-soat-ung-thu-nguoi-lon-nen-lam-chua-can"
K4 = "tinh-nguy-co-tim-mach-cach-giam"
K5 = "tiem-vac-xin-nguoi-lon-nguoi-cao-tuoi"
K6 = "chuan-bi-di-kham-nhin-an-thuoc-ho-so-cau-hoi"


def k(slug, text, neo=""):
    """Liên kết tới bài trong chuyên đề (plugin tự bỏ liên kết khi bài đích chưa đăng)."""
    return f'<a href="/{CAT}/{slug}/{neo}">{text}</a>'


def lk(url, text):
    return f'<a href="{url}">{text}</a>'


THA = "/tim-mach/tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi/"
MAU = "/tim-mach/roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri/"
DTD = "/noi-tiet/dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri/"
GIAP = "/noi-tiet/benh-tuyen-giap-suy-giap-cuong-giap-xet-nghiem-tsh/"
THAN = "/than-tiet-nieu/benh-than-man-sang-loc-egfr-acr-bao-ve-than/"
GUT = "/co-xuong-khop/gut-con-cap-ha-acid-uric-dieu-tri-lau-dai/"
DOTQUY = "/than-kinh/dot-quy-dau-hieu-be-fast-cap-cuu-phong-ngua/"
CUM = "/ho-hap/cum-mua-trieu-chung-dieu-tri-phong-ngua/"
VPHOI = "/ho-hap/viem-phoi-mac-phai-cong-dong-trieu-chung-dieu-tri/"
DTRANG = "/kien-thuc-tieu-hoa/tam-soat-ung-thu-dai-trang-xet-nghiem-phan-noi-soi/"
DDAY = "/kien-thuc-tieu-hoa/tam-soat-ung-thu-da-day-noi-soi-tu-may-tuoi/"
HP = "/kien-thuc-tieu-hoa/vi-khuan-hp-ung-thu-da-day-xet-nghiem-diet-tru/"
CONGCU = lk("/cong-cu-suc-khoe/", "công cụ đọc huyết áp và BMI")
NGUYHIEM = lk("/dau-hieu-nguy-hiem/", "trang Dấu hiệu nguy hiểm")

# ---------------------------------------------------------------- tài liệu tham khảo dùng chung
KCB = "https://kcb.vn/upload/2005611/"
R_1983 = ref("Bộ Y tế. Hướng dẫn kiểm soát yếu tố nguy cơ, người có yếu tố nguy cơ, người mắc bệnh không lây nhiễm tại cộng đồng, ban hành kèm theo Quyết định số 1983/QĐ-BYT ngày 1/7/2026.", url="https://hoiyhocduphong.vn/wp-content/uploads/2026/07/9.-QD.1983-BYT.pdf")
R_1982 = ref("Bộ Y tế. Hướng dẫn chuyên môn các biện pháp thực hiện dinh dưỡng trong phòng bệnh, ban hành kèm theo Quyết định số 1982/QĐ-BYT ngày 1/7/2026.", url="https://hoiyhocduphong.vn/wp-content/uploads/2026/07/8.-QD.1982-BYT.pdf")
R_CT17 = ref("Thủ tướng Chính phủ. Chỉ thị số 17/CT-TTg ngày 6/5/2026 về khám sức khỏe định kỳ hoặc khám sàng lọc miễn phí cho người dân.", url=KCB + "20260507/17_CT-TTg_06052026-signed_d4c35.pdf")
R_TT25 = ref("Bộ Y tế. Thông tư số 25/2026/TT-BYT ngày 30/6/2026 sửa đổi, bổ sung một số thông tư, trong đó có quy định về khám sức khỏe tại Thông tư số 32/2023/TT-BYT.", url=KCB + "20260708/Thong_tu_bo_sung_sua_doi_mot_so_TT_trinh_ban_hanh_signed_3f70c.pdf")
R_5008 = ref("Bộ Y tế. Công văn số 5008/BYT-KCB ngày 6/7/2026 về việc hướng dẫn nội dung chuyên môn khám sức khỏe định kỳ cho người dân.", url=KCB + "20260707/Cong_van_so_5008__BYT-KCB_ngay_06_7_2026__thay_the_CV_so_3401_signed_f0c0f.pdf")
R_7311 = ref("Bộ Y tế. Công văn số 7311/BYT-KCB ngày 29/9/2026 về việc hướng dẫn giải quyết một số khó khăn, vướng mắc trong công tác khám sức khỏe định kỳ miễn phí toàn dân.", url=KCB + "20260930/259.9.CV_giai_dap.signed_90f29.pdf")
R_3898 = ref("Bộ Y tế. Hướng dẫn sàng lọc phát hiện sớm ung thư vú, ban hành kèm theo Quyết định số 3898/QĐ-BYT ngày 18/12/2025.", url="https://cdn.thuvienphapluat.vn/uploads/DanLuat-BanAn/2025/2/685061.pdf")
R_3792 = ref("Bộ Y tế. Hướng dẫn dự phòng và kiểm soát ung thư cổ tử cung, ban hành kèm theo Quyết định số 3792/QĐ-BYT ngày 17/12/2024.", url="https://bongsonhospital.com.vn/wp-content/uploads/2025/01/9-HD-DPKS-UTCTC-kem-QD3792.pdf")
R_1740 = ref("Bộ Y tế. Hướng dẫn chẩn đoán, điều trị viêm gan vi rút B, ban hành kèm theo Quyết định số 1740/QĐ-BYT ngày 16/6/2026.", url=KCB + "20260617/BYT__QD_ban_hanh_HDCDT_viem_gan_vi_rut_B_-_final_2_signed_8c1b5.pdf")
R_3129 = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị ung thư biểu mô tế bào gan, ban hành kèm theo Quyết định số 3129/QĐ-BYT ngày 17/7/2020.", url=KCB + "20210723/3129_QD-BYT_Huong-dan-chan-doan-va-dieu-tri-ung-thu-bieu-mo-te-bao-gan.pdf")
R_3087 = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị tiền đái tháo đường, ban hành kèm theo Quyết định số 3087/QĐ-BYT ngày 16/7/2020.", url=KCB + "20210723/3087_QD-BYT_Huong-dan-chan-doan-va-dieu-tri-tien-dai-thao-duong-1.pdf")
R_2388 = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị bệnh thận mạn và một số bệnh lý thận, ban hành kèm theo Quyết định số 2388/QĐ-BYT ngày 12/8/2024.", url=KCB + "20240826/QD_ban_hanh_HD_chan_doan__dieu_tri_benh_than_man_va_mot_so_benh_ly_than__2024_08_12_f0584.pdf")
R_3192 = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị tăng huyết áp, ban hành kèm theo Quyết định số 3192/QĐ-BYT ngày 31/8/2010.", url=KCB + "20210723/huong_dan_chan_doan_dieu_tri_tha.pdf")
R_320 = ref("Bộ Y tế. Hướng dẫn quy trình kỹ thuật chuyên ngành Hóa sinh, ban hành kèm theo Quyết định số 320/QĐ-BYT năm 2014.", url=KCB + "20210723/H%C3%B3a-sinh.pdf")
R_3848 = ref("Bộ Y tế. Hướng dẫn chẩn đoán, điều trị sốt xuất huyết Dengue, ban hành kèm theo Quyết định số 3848/QĐ-BYT ngày 8/12/2026.", url=KCB + "20261210/QD_ban_hanh_sot_Dengue_-_07Dec.signed_2dcf0.pdf")
R_TT13 = ref("Bộ Y tế. Thông tư số 13/2026/TT-BYT quy định về hoạt động tiêm chủng (hiệu lực từ 1/7/2026).", url="https://hoiyhocduphong.vn/wp-content/uploads/2026/07/4.-TT.13.2026-BYT.pdf")
USP = "https://uspstf.ahrq.gov/uspstf/recommendation/"
R_USP = ref("U.S. Preventive Services Task Force. A and B Recommendations (truy cập 23/12/2026).", url="https://uspstf.ahrq.gov/uspstf/recommendation-topics/uspstf-a-and-b-recommendations")
R_USGIAP = ref("U.S. Preventive Services Task Force. Thyroid Cancer: Screening (2017).", url=USP + "thyroid-cancer-screening")
R_USBT = ref("U.S. Preventive Services Task Force. Ovarian Cancer: Screening (2018).", url=USP + "ovarian-cancer-screening")
R_USTUY = ref("U.S. Preventive Services Task Force. Pancreatic Cancer: Screening (2019).", url=USP + "pancreatic-cancer-screening")
R_USTLT = ref("U.S. Preventive Services Task Force. Prostate Cancer: Screening (2018).", url=USP + "prostate-cancer-screening")
R_USNT = ref("U.S. Preventive Services Task Force. Asymptomatic Bacteriuria in Adults: Screening (2019).", url=USP + "asymptomatic-bacteriuria-in-adults-screening")
R_USVD = ref("U.S. Preventive Services Task Force. Vitamin D Deficiency in Adults: Screening (2021).", url=USP + "vitamin-d-deficiency-screening")
R_USASP = ref("U.S. Preventive Services Task Force. Aspirin Use to Prevent Cardiovascular Disease: Preventive Medication (2022).", url=USP + "aspirin-to-prevent-cardiovascular-disease-preventive-medication")
R_COCH = ref("Krogsbøll LT, Jørgensen KJ, Gøtzsche PC. General health checks in adults for reducing morbidity and mortality from disease. Cochrane Database Syst Rev. 2019;(1):CD009009.", doi="10.1002/14651858.CD009009.pub3")
R_BMJO = ref("Tanner L, Kenny RPW, Inskip A, et al. Which ‘health check’ programmes for the assessment of cardiovascular risk factors and disease could be used to prevent illness and improve health in countries with universal healthcare? A systematic umbrella review. BMJ Open. 2026;16(5):e112719.", doi="10.1136/bmjopen-2025-112719")
R_STEPS = ref("Van Hoang M, Vu LTH, Bui QTT, et al. Hypertension and its association with behavioral risk factors for non-communicable diseases: insights from the 2021 Vietnam WHO STEPS survey. BMC Res Notes. 2026;19(1):332.", doi="10.1186/s13104-026-07909-0")
R_ICOPE = ref("World Health Organization. Integrated care for older people (ICOPE): guidance for person-centred assessment and pathways in primary care, 2nd ed. Geneva: WHO; 2024.", url="https://www.who.int/publications/i/item/9789240103726")
R_GLOBO = ref("International Agency for Research on Cancer. GLOBOCAN 2024: Viet Nam fact sheet.", url="https://gco.iarc.who.int/media/globocan/factsheets/populations/704-viet-nam-fact-sheet.pdf")
R_GALL = ref("Neal RD, Dolly S, Johnson P, et al. Performance of a multi-cancer early detection test in the randomized controlled NHS-Galleri trial. Nat Med. 2026;32(10):3770–3780.", doi="10.1038/s41591-026-04652-8")
R_NG12 = nice("ng12", "Suspected cancer: recognition and referral")
R_LIPID26 = ref("Blumenthal RS, Morris PB, Gaudino M, et al. 2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of Dyslipidemia. J Am Coll Cardiol. 2026;87(19):2624–2757.", doi="10.1016/j.jacc.2025.11.016")
R_EFLM = ref("Nordestgaard BG, Langsted A, Mora S, et al. Fasting is not routinely required for determination of a lipid profile: clinical and laboratory implications including flagging at desirable concentration cut-points—a joint consensus statement from the European Atherosclerosis Society and European Federation of Clinical Chemistry and Laboratory Medicine. Eur Heart J. 2016;37(25):1944–1958.", doi="10.1093/eurheartj/ehw152")
R_BIOTIN = ref("U.S. Food and Drug Administration. Biotin Interference with Troponin Lab Tests.", url="https://www.fda.gov/medical-devices/in-vitro-diagnostics/biotin-interference-troponin-lab-tests-assays-subject-biotin-interference")
R_KR = ref("Oh CM, Lim J, Jung YS, et al. Decreasing trends in thyroid cancer incidence in South Korea: What happened in South Korea? Cancer Med. 2021;10(12):4087–4096.", doi="10.1002/cam4.3926")

DOTHOA = "Đồ họa: Family Doctor, hình sơ họa"
from bai_viet import ada
R_ADA = ada(2, "2. Diagnosis and Classification of Diabetes")

# ================================================================ 1. KHÁM SỨC KHỎE ĐỊNH KỲ THEO TUỔI
B1 = "".join([
    "<p>Từ năm 2026, người dân được <b>khám sức khỏe định kỳ hoặc khám sàng lọc miễn phí ít nhất một lần mỗi năm</b>. "
    "Nhiều gia đình hỏi: ở tuổi của tôi cần kiểm tra những gì, và có nên mua thêm “gói khám tổng quát” không?</p>",
    "<p>Bài viết trả lời theo từng độ tuổi, lấy các văn bản năm 2026 của Bộ Y tế làm khung rồi so sánh với Hoa Kỳ và Tổ chức Y tế Thế giới (WHO). "
    "Nội dung dành cho <b>người lớn chưa có triệu chứng</b>. Nếu bạn đang thấy điều gì bất thường, hãy đi khám ngay, đừng chờ đến kỳ khám định kỳ.</p>",
    box("info", "Năm điều cần nhớ",
        ul([
            "<b>Khám đúng quan trọng hơn khám nhiều</b>: huyết áp, cân nặng, vòng eo, đường huyết, mỡ máu và thuốc lá là những mục đáng làm nhất.",
            "<b>Từ 40 tuổi</b>, Bộ Y tế khuyên thêm thử đường huyết, đo lưu lượng đỉnh (thổi hơi) và điện tim. <b>Từ 60 tuổi</b>, thêm thử đạm trong nước tiểu.",
            "<b>Phụ nữ</b>: tầm soát ung thư cổ tử cung từ 21–25 tuổi, khám và chụp X-quang vú mỗi năm từ 40 tuổi.",
            "<b>Không phải ai cũng cần xét nghiệm, chụp chiếu.</b> Kết quả gần đây còn giá trị thì không phải làm lại.",
            "<b>Kết quả bất thường phải được theo dõi đến cùng.</b> Đây mới là phần giúp bạn khỏe hơn.",
        ])),
    fig("ksk-theo-tuoi.svg", "Bảng các việc nên kiểm tra khi khám sức khỏe định kỳ theo ba nhóm tuổi: 18–39, 40–59 và từ 60 tuổi", "Nên kiểm tra gì theo từng độ tuổi. " + GRAPHIC),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 1983 (7/2026)", "Các bước khám và xét nghiệm nhanh theo tuổi tại cộng đồng"],
        ["<b>Chính phủ, Bộ Y tế</b>: Chỉ thị 17 (5/2026), Thông tư 25 (6/2026), Công văn 5008 và 7311 (7 và 9/2026)", "Quyền được khám miễn phí, nội dung khám, dùng lại kết quả cũ"],
        ["<b>Bộ Y tế</b>: Quyết định 3087 (2020), 3792 (2024), 3898 (2025), 1740 (2026)", "Đái tháo đường, ung thư cổ tử cung, ung thư vú, viêm gan B"],
        ["<b>Hoa Kỳ</b>: Ban chuyên trách Dự phòng (USPSTF), tra cứu ngày 23/12/2026", "So sánh tuổi bắt đầu và khoảng cách giữa hai lần kiểm tra"],
        ["<b>WHO</b>: ICOPE 2024", "Kiểm tra trí nhớ, đi lại, ăn uống, nhìn, nghe, tâm trạng ở người cao tuổi"],
        ["<b>Tổng quan nghiên cứu</b>: Cochrane 2019, BMJ Open 2026", "Khám tổng quát có giúp sống lâu hơn không"],
    ]),

    h2(1, "quyen-loi", "Khám sức khỏe định kỳ miễn phí: bạn được gì?"),
    "<p>Chỉ thị 17/CT-TTg ngày 6/5/2026 đặt mục tiêu đến hết năm 2026 toàn dân được khám sức khỏe định kỳ hoặc khám sàng lọc miễn phí và được lập <b>Sổ sức khỏe điện tử</b> trên ứng dụng VNeID. "
    "Những điểm người dân cần biết:</p>",
    ul([
        "<b>Phần khám với bác sĩ là phần chính.</b> Mẫu phiếu cho người từ 18 tuổi gồm: tiền sử gia đình và bản thân, thuốc đang dùng; chiều cao, cân nặng, BMI, mạch, huyết áp; "
        "khám nội khoa, ngoại khoa, da, mắt, tai mũi họng, răng hàm mặt và sản phụ khoa.",
        "<b>Xét nghiệm và chụp chiếu chỉ làm khi bác sĩ chỉ định.</b> Bộ Y tế nêu rõ: không phải trường hợp nào cũng bắt buộc phải làm. "
        "Vì vậy, đừng nghĩ mình bị “cắt bớt” nếu buổi khám không có siêu âm hay thử máu.",
        "<b>Khám để đi học, đi làm thì khác</b>: có danh mục cố định gồm công thức máu, đường huyết, urê, creatinin, men gan, nước tiểu và X-quang phổi.",
        "<b>Không phải làm lại xét nghiệm còn giá trị.</b> Bác sĩ xem kết quả có sẵn trên hệ thống bảo hiểm y tế, VNeID hoặc Sổ sức khỏe điện tử. Hãy mang theo cả kết quả giấy.",
        "<b>Đã khám ở cơ quan hoặc khám bệnh nghề nghiệp</b> trong năm thì được tính là đã khám định kỳ.",
        "<b>Người cao tuổi, khuyết tật nặng, nằm một chỗ</b> có thể được khám tại nhà hoặc khám lưu động.",
    ]),
    "<p>Hãy hỏi <b>trạm y tế xã, phường</b> nơi bạn ở về lịch khám. Tính đến tháng 9/2026, Bộ Y tế vẫn đang hoàn thiện hướng dẫn chuyên môn về khám sàng lọc miễn phí, "
    "nên nội dung có thể khác nhau giữa các địa phương.</p>",

    h2(2, "co-song-lau-hon", "Khám tổng quát có giúp sống lâu hơn không?"),
    "<p>Câu trả lời thẳng thắn: <b>khám đại trà cho mọi người, tự nó, chưa được chứng minh là giúp giảm tử vong</b>. "
    "Tổng quan Cochrane (2019) gộp các thử nghiệm với 251.891 người lớn và thấy tỉ lệ tử vong ở nhóm được mời khám tổng quát gần như bằng nhóm không được mời. "
    "Phần lớn các thử nghiệm này bắt đầu từ nhiều thập kỷ trước, tại châu Âu và Hoa Kỳ.</p>",
    "<p>Một tổng quan mới trên BMJ Open (2026) cho thấy các chương trình khám sức khỏe giúp huyết áp, cân nặng và mỡ máu tốt hơn; lợi ích rõ hơn khi <b>nhắm vào người có nguy cơ cao</b> "
    "và khi người có kết quả bất thường <b>được điều trị tiếp</b>. Từ đó có thể rút ra ba điều thực tế:</p>",
    ul([
        "Đừng mua gói dài vì nghĩ rằng càng nhiều xét nghiệm càng an toàn. Mỗi xét nghiệm thừa là thêm một cơ hội báo động nhầm.",
        "Hãy chọn những việc đã có bằng chứng ở đúng tuổi và đúng nguy cơ, như bảng ở phần 3.",
        "Hãy hỏi trước: “Nếu kết quả bất thường thì tôi sẽ làm gì tiếp, ở đâu?”.",
    ]),
    "<p>Ở Việt Nam, việc đo huyết áp đặc biệt đáng làm: điều tra toàn quốc năm 2021 cho thấy <b>26,4%</b> người 18–69 tuổi bị tăng huyết áp, so với 18,9% năm 2015. "
    "Bệnh thường không gây khó chịu gì cho đến khi có biến chứng.</p>",

    h2(3, "theo-tuoi", "Nên kiểm tra gì theo từng độ tuổi?"),
    h3("moi-nguoi", "Mọi người lớn"),
    table(["Việc cần làm", "Bộ Y tế Việt Nam", "Hoa Kỳ (USPSTF)"], [
        ["<b>Huyết áp</b>", "Mỗi lần khám, đo 2 lần rồi lấy trung bình", "Mỗi năm nếu từ 40 tuổi hoặc có nguy cơ; mỗi 3–5 năm nếu 18–39 tuổi, nguy cơ thấp và lần trước bình thường"],
        ["<b>Cân nặng, BMI, vòng eo</b>", "Mỗi lần khám", "BMI từ 30: nên được hỗ trợ giảm cân có hướng dẫn"],
        ["<b>Thuốc lá, rượu bia, ăn uống, vận động</b>", "Có trong phiếu tự điền trước khi khám", "Hỏi mọi người lớn và giúp bỏ thuốc lá, giảm rượu bia"],
        ["<b>Tâm trạng</b>", "Hỏi dấu hiệu trầm cảm, lo âu", "Tầm soát trầm cảm cho mọi người lớn; lo âu đến 64 tuổi"],
        ["<b>Viêm gan B</b>", "Mọi người đang sống tại Việt Nam nên xét nghiệm, nhất là người sinh trước năm 2003", "Người có nguy cơ cao"],
        ["<b>Viêm gan C, HIV</b>", "Viêm gan C: cần tăng cường sàng lọc, chưa nêu mốc tuổi (2024). HIV: hỏi bác sĩ khi có nguy cơ", "Viêm gan C: một lần, 18–79 tuổi. HIV: ít nhất một lần, 15–65 tuổi"],
    ]),
    "<p>Xét nghiệm viêm gan B là việc nhiều người bỏ quên: khoảng 9,4% người từ 18 tuổi ở nước ta đang nhiễm vi rút, phần lớn không biết. "
    f"Cách đọc bộ ba xét nghiệm này có trong bài {k(K2, 'Đọc kết quả xét nghiệm máu, nước tiểu', '#viem-gan')}.</p>",
    h3("tuoi-18-39", "Từ 18 đến 39 tuổi"),
    table(["Việc cần làm", "Bộ Y tế Việt Nam", "Quốc tế"], [
        ["<b>Đường huyết</b>", "Khi thừa cân (BMI từ 23) kèm một yếu tố nguy cơ, hoặc từng bị đái tháo đường thai kỳ", "Hoa Kỳ: từ 35 tuổi"],
        ["<b>Ung thư cổ tử cung</b> (phụ nữ đã quan hệ tình dục)", "Từ 21 tuổi: xét nghiệm tế bào hoặc quan sát với a-xít a-xê-tíc (VIA), mỗi 3 năm. Từ 25 tuổi: có thể dùng xét nghiệm HPV, mỗi 5 năm", "Hội Ung thư Hoa Kỳ: xét nghiệm HPV từ 25 tuổi, mỗi 5 năm. WHO: từ 30 tuổi"],
        ["<b>Vú</b>", "25–39 tuổi: tự khám mỗi tháng, bác sĩ khám mỗi 1–3 năm", "Hoa Kỳ: chưa chụp X-quang vú ở tuổi này nếu nguy cơ trung bình"],
    ]),
    "<p>Yếu tố nguy cơ đi kèm thừa cân gồm: cha mẹ, anh chị em ruột hoặc con bị đái tháo đường; bệnh tim mạch do xơ vữa; tăng huyết áp; rối loạn mỡ máu; ít vận động; hội chứng buồng trứng đa nang.</p>",
    h3("tuoi-40-59", "Từ 40 đến 59 tuổi"),
    "<p>Theo Bộ Y tế, nguy cơ các bệnh không lây nhiễm tăng rõ từ tuổi 40. Đây là giai đoạn buổi khám định kỳ có ích nhất.</p>",
    table(["Việc cần làm", "Bộ Y tế Việt Nam", "Quốc tế"], [
        ["<b>Đường huyết</b>", "Thử nhanh khi khám", "Hoa Kỳ: nếu bình thường, lặp lại sau 3 năm"],
        ["<b>Điện tim</b> tìm rung nhĩ", "Làm khi khám, để đánh giá nguy cơ đột quỵ", "USPSTF: chưa đủ bằng chứng để khuyên làm hoặc không làm"],
        ["<b>Lưu lượng đỉnh</b> (thổi hơi) tìm bệnh phổi tắc nghẽn", "Làm khi khám, cùng với hỏi ho, đờm, khó thở", "USPSTF: không tầm soát ở người không có triệu chứng hô hấp"],
        ["<b>Mỡ máu, nguy cơ tim mạch 10 năm</b>", "Nguy cơ tăng rõ từ 40 tuổi, nên sàng lọc rối loạn mỡ máu; đây là một trong 9 yếu tố nguy cơ tim mạch chính", "Hoa Kỳ: ước tính nguy cơ ở người 40–75 tuổi để quyết định dùng statin"],
        ["<b>Vú</b>", "40–70 tuổi: mỗi năm khám và chụp X-quang vú", "Hoa Kỳ: 40–74 tuổi, mỗi 2 năm"],
        ["<b>Cổ tử cung</b>", "Tiếp tục đến 65 tuổi. Sau đó có thể dừng nếu 2 lần đúng hẹn liên tiếp trước đó đều âm tính", "Hoa Kỳ: dừng ở 65 tuổi nếu các lần trước bình thường"],
        ["<b>Đại trực tràng</b>", "Hỏi triệu chứng từ 40 tuổi", "Hoa Kỳ: tầm soát từ 45 tuổi"],
        ["<b>Dạ dày</b>", "Nội soi từ 40 tuổi nếu có người thân mắc bệnh; 45–50 tuổi với người khác nếu có điều kiện", "Hàn Quốc: từ 40 tuổi. Nhật Bản: từ 50 tuổi"],
        ["<b>Phổi</b>", "Chưa có tiêu chí tầm soát chung", "Hoa Kỳ: 50–80 tuổi, hút từ 20 gói-năm, chụp CT liều thấp mỗi năm"],
    ]),
    f"<p>Từng loại ung thư được giải thích trong bài {k(K3, 'Tầm soát ung thư ở người lớn')}. Cách ước tính nguy cơ nhồi máu cơ tim, đột quỵ có trong bài {k(K4, 'Tính nguy cơ tim mạch và cách giảm')}.</p>",
    h3("tuoi-60", "Từ 60 tuổi trở lên"),
    "<p>Ngoài các mục của tuổi 40–59, cần thêm những việc giúp <b>giữ khả năng tự sinh hoạt</b>:</p>",
    table(["Việc cần làm", "Ai khuyên?"], [
        ["<b>Đạm trong nước tiểu</b>, tìm bệnh thận mạn sớm", "Bộ Y tế: thử nhanh từ 60 tuổi. Người đang điều trị bệnh thận, tăng huyết áp, đái tháo đường đã có lịch riêng nên không cần làm lại"],
        ["<b>Mật độ xương</b>", "Hoa Kỳ: phụ nữ từ 65 tuổi, hoặc sớm hơn sau mãn kinh nếu có nguy cơ"],
        ["<b>Động mạch chủ bụng</b>, siêu âm một lần", "Hoa Kỳ: nam 65–75 tuổi từng hút thuốc"],
        ["<b>Nguy cơ té ngã</b>", "Hoa Kỳ: từ 65 tuổi, người dễ ngã nên được hướng dẫn tập thăng bằng và sức cơ"],
        ["<b>Nguy cơ suy dinh dưỡng</b>", "Bộ Y tế (7/2026): phiếu 6 câu về ăn uống, sụt cân 3 tháng qua, đi lại, bệnh cấp hoặc chấn động tâm lý, trí nhớ, BMI. Từ 11/14 điểm trở xuống là có nguy cơ"],
        ["<b>Thuốc đang uống</b>", "WHO: rà soát định kỳ xem thuốc nào không còn cần"],
        ["<b>Vắc xin</b>", f"Cúm mỗi năm, phế cầu, zona và các vắc xin khác: xem bài {k(K5, 'Vắc xin cho người lớn và người cao tuổi')}"],
    ]),
    "<p>Ở tuổi này cũng cần biết <b>khi nào nên dừng</b> một số tầm soát ung thư. Khi sức khỏe không còn cho phép điều trị, tầm soát dễ gây hại hơn là có lợi. Hãy bàn với bác sĩ, đừng tự bỏ hoặc cố làm cho đủ.</p>",
    h3("ong-ba", "Sáu câu kiểm tra nhanh cho ông bà tại nhà"),
    "<p>WHO (ICOPE 2024) đưa ra bộ câu hỏi ngắn mà người nhà có thể cùng làm. Nếu có một câu bất thường, hãy đưa ông bà đi khám, vì nhiều vấn đề có thể cải thiện được.</p>",
    table(["Khả năng", "Cách thử", "Nên đi khám khi"], [
        ["<b>Trí nhớ</b>", "Đọc ba từ “hoa, cửa, gạo”, hỏi hôm nay là ngày nào, đang ở đâu, rồi nhờ nhắc lại ba từ", "Sai ngày hoặc nơi ở, hoặc không nhớ đủ ba từ"],
        ["<b>Đi lại</b>", "Khoanh tay, đứng lên ngồi xuống ghế 5 lần. Đứng cạnh để đỡ", "Không làm được trong 14 giây"],
        ["<b>Ăn uống</b>", "Hỏi cân nặng và sự ngon miệng", "Sụt hơn 3 kg trong 3 tháng dù không cố giảm, hoặc chán ăn"],
        ["<b>Nhìn</b>", "Hỏi việc nhìn xa, đọc chữ nhỏ, đau hoặc khó chịu ở mắt", "Có khó khăn; hoặc đang bị đái tháo đường, tăng huyết áp, dùng corticoid"],
        ["<b>Nghe</b>", "Đứng phía sau, cách một sải tay, nói thầm bốn từ quen thuộc, thử từng tai", "Nhắc lại đúng ít hơn ba từ"],
        ["<b>Tâm trạng</b>", "Hai tuần qua có buồn chán, tuyệt vọng, mất hứng thú không?", "Có một trong hai điều này"],
    ]),

    h2(4, "buoi-kham", "Một buổi khám đúng diễn ra thế nào?"),
    fig("ksk-sau-buoc.svg", "Sáu bước khám phát hiện sớm bệnh không lây nhiễm theo Bộ Y tế: điền phiếu, rà soát phiếu, đo chỉ số, khám, xét nghiệm nhanh, kết luận", "Sáu bước của buổi khám. " + GRAPHIC),
    "<p>Theo Quyết định 1983, buổi khám cho người từ 18 tuổi gồm sáu bước. Hai việc bạn cần làm từ hôm trước là <b>điền phiếu</b> và <b>nhịn ăn ít nhất 8 giờ</b> (vẫn uống nước lọc) để kết quả đường huyết chính xác. "
    f"Cách chuẩn bị chi tiết, kể cả khi bạn đang uống thuốc, có trong bài {k(K6, 'Chuẩn bị đi khám')}.</p>",
    h3("cham-diem", "Tự chấm điểm nguy cơ đái tháo đường trước khi đi"),
    "<p>Bộ Y tế (Quyết định 3087) có bảng câu hỏi ngắn. Cộng điểm của bạn; <b>từ 5 điểm là nguy cơ cao</b>, nên thử đường huyết dù chưa đến tuổi.</p>",
    table(["Câu hỏi", "Điểm"], [
        ["Tuổi", "40–49: 1 điểm; 50–59: 2 điểm; từ 60: 3 điểm"],
        ["Nam giới", "1 điểm"],
        ["Từng bị đái tháo đường thai kỳ", "1 điểm"],
        ["Cha mẹ, anh chị em ruột bị đái tháo đường", "1 điểm"],
        ["Tăng huyết áp", "1 điểm"],
        ["Ít vận động", "1 điểm"],
        ["BMI (cân nặng chia cho bình phương chiều cao)", "23 đến dưới 25: 1 điểm; 25 đến dưới 30: 2 điểm; từ 30: 3 điểm"],
    ]),

    h2(5, "bon-con-so", "Đọc nhanh bốn con số ngay tại chỗ"),
    table(["Chỉ số", "Bình thường", "Cần chú ý", "Cần khám tiếp"], [
        ["<b>BMI</b> (kg/m²)", "18,5–22,9", "23–24,9: thừa cân", "Từ 25: béo phì. Dưới 18,5: thiếu cân"],
        ["<b>Vòng eo</b>", "Nam dưới 90 cm, nữ dưới 80 cm", "", "Nam từ 90 cm, nữ từ 80 cm"],
        ["<b>Huyết áp</b> (mmHg)", "Dưới 130/85", "130–139 hoặc 85–89", "Từ 140 hoặc từ 90"],
        ["<b>Đường huyết lúc đói</b> (mmol/L)", "Dưới 5,6", "5,6–6,9: tiền đái tháo đường", "Từ 7,0: nghi đái tháo đường"],
    ]),
    f"<p>Mốc huyết áp trong bảng là mốc Bộ Y tế dùng khi khám ở cộng đồng. Hướng dẫn Hoa Kỳ (AHA/ACC 2025) gọi là tăng huyết áp từ 130/80 mmHg, nên nếu bạn ở khoảng giữa thì vẫn cần theo dõi. "
    f"Xem bài {lk(THA, 'Tăng huyết áp')} hoặc nhập số đo vào {CONGCU}. "
    "Một lần đo cao chưa đủ để kết luận: hãy nghỉ 30 phút rồi đo lại, và đo thêm tại nhà.</p>",
    "<p>Thử đường huyết ở đầu ngón tay chỉ để phát hiện người nghi ngờ. Muốn chẩn đoán đái tháo đường phải xét nghiệm máu tĩnh mạch, và thường cần làm lại lần hai.</p>",

    h2(6, "kham-som", "Ai cần khám sớm hơn hoặc dày hơn?"),
    ul([
        "<b>Gia đình có người mắc bệnh sớm</b>: cha, anh em trai bị nhồi máu cơ tim hoặc đột quỵ trước 55 tuổi; mẹ, chị em gái trước 65 tuổi; người thân ruột bị đái tháo đường type 2 hoặc rối loạn mỡ máu gia đình. "
        "Bộ Y tế khuyên những người này kiểm tra sớm hơn mốc tuổi chung.",
        f"<b>Có người thân ruột bị ung thư</b> vú, đại trực tràng hoặc dạ dày: tuổi bắt đầu tầm soát sớm hơn. Xem bài {k(K3, 'Tầm soát ung thư ở người lớn')}.",
        "<b>Từng bị đái tháo đường hoặc tăng huyết áp khi mang thai</b>: cần theo dõi lâu dài sau sinh. Riêng đường huyết, thử ít nhất mỗi 3 năm.",
        "<b>Đang hút thuốc, béo bụng, ít vận động.</b> Bộ Y tế cũng nhắc: tránh quan niệm “người gầy không cần lo bệnh chuyển hóa”.",
        "<b>Viêm gan B, viêm gan C mạn hoặc xơ gan</b>: cần siêu âm gan và xét nghiệm định kỳ để tìm ung thư gan sớm, thường mỗi 6 tháng hoặc dày hơn theo bác sĩ.",
        "<b>Đang điều trị bệnh mạn tính</b>: theo lịch tái khám của bệnh đó. Không cần làm lại các xét nghiệm đã có trong hồ sơ.",
        "<b>Làm nghề có tiếp xúc độc hại</b> (bụi, tiếng ồn, hóa chất): khám bệnh nghề nghiệp theo quy định của nơi làm việc.",
    ]),

    h2(7, "chua-can", "Những xét nghiệm chưa cần làm khi bạn đang khỏe"),
    "<p>Các xét nghiệm dưới đây có ích khi có triệu chứng hoặc nguy cơ đặc biệt. Làm đại trà ở người khỏe dễ dẫn đến lo lắng, sinh thiết và phẫu thuật không cần thiết.</p>",
    table(["Xét nghiệm", "Vì sao chưa cần?"], [
        ["Siêu âm tuyến giáp tìm ung thư", "Hoa Kỳ khuyên không làm (2017). Tại Hàn Quốc, siêu âm đại trà làm số ca phát hiện tăng khoảng 10 lần (6,3 lên 63,4 trên 100.000 dân, 1999–2012) mà tử vong không tăng tương ứng: phần lớn là u nhỏ không gây hại"],
        ["CA-125 hoặc siêu âm tìm ung thư buồng trứng", "Hoa Kỳ khuyên không làm ở phụ nữ không triệu chứng, không mang gen nguy cơ cao (2018)"],
        ["CA 15-3, CEA tìm ung thư vú", "Bộ Y tế: không có giá trị sàng lọc (2025)"],
        ["Tìm ung thư tuyến tụy", "Hoa Kỳ khuyên không làm ở người không triệu chứng (2019)"],
        ["Gói “tìm nhiều loại ung thư qua một ống máu”", "Thử nghiệm lớn tại Anh với hơn 142.000 người không đạt mục tiêu chính (2026)"],
        ["Vitamin D ở người khỏe", "Chưa đủ bằng chứng để khuyên làm (Hoa Kỳ 2021)"],
        ["Cấy nước tiểu khi không tiểu buốt, không mang thai", "Hoa Kỳ khuyên không làm (2019), vì dễ dẫn đến dùng kháng sinh thừa"],
    ]),
    f"<p>Riêng <b>PSA tìm ung thư tuyến tiền liệt</b> là lựa chọn cần bàn với bác sĩ trước khi làm. Xem bài {k(K3, 'Tầm soát ung thư ở người lớn', '#tien-liet-tuyen')}.</p>",

    h2(8, "sau-khi-co-ket-qua", "Nhận kết quả rồi làm gì tiếp?"),
    ul([
        "<b>Xin bản kết quả và giữ lại.</b> Kiểm tra xem đã có trên Sổ sức khỏe điện tử (VNeID) chưa. So với năm trước thường có ích hơn nhìn một con số đơn lẻ.",
        "<b>Hỏi ba câu</b>: “Điều gì đáng lo nhất?”, “Tôi cần làm gì, trong bao lâu?”, “Khi nào kiểm tra lại?”.",
        f"<b>Có chỉ số lệch nhẹ?</b> Đừng tự uống thuốc. Xem bài {k(K2, 'Đọc kết quả xét nghiệm máu, nước tiểu')} rồi hẹn bác sĩ.",
        "<b>Được giới thiệu lên tuyến trên?</b> Hãy đi trong thời gian bác sĩ dặn, dù bạn thấy vẫn khỏe.",
        "<b>Mọi kết quả bình thường?</b> Giữ thói quen tốt và hẹn năm sau. Nếu giữa hai lần khám có triệu chứng mới, hãy đi khám ngay.",
    ]),
    box("danger", "Đừng chờ đến kỳ khám định kỳ nếu có các dấu hiệu này",
        "<p><strong>Gọi 115 ngay:</strong> đau ngực, khó thở; méo miệng, yếu liệt tay chân, nói khó; lơ mơ, ngất; huyết áp từ 180/110 mmHg kèm các dấu hiệu trên.</p>"
        "<p><strong>Đi khám trong vài ngày:</strong></p>"
        + ul([
            "Sụt cân không rõ lý do, sốt kéo dài, nổi hạch to dần.",
            "Đi ngoài ra máu hoặc phân đen, nuốt nghẹn, ho ra máu, tiểu ra máu.",
            "Ra máu âm đạo sau mãn kinh hoặc sau quan hệ; khối ở vú, núm vú tụt hoặc chảy dịch máu.",
            "Khát nhiều, tiểu nhiều; phù chân, mệt khi gắng sức.",
        ])
        + "<p>Bộ Y tế nhắc: không nên coi mệt kéo dài, khó thở khi gắng sức hay đau ngực là “bình thường của tuổi già”. "
        + f"Xem thêm {NGUYHIEM}.</p>"),
])
F1 = [
    ("Bao lâu nên khám sức khỏe một lần?",
     "Chính sách hiện nay là ít nhất mỗi năm một lần, miễn phí. Không phải xét nghiệm nào cũng cần làm hằng năm: huyết áp nên đo mỗi năm, đường huyết bình thường có thể lặp lại sau 1–3 năm, tầm soát cổ tử cung mỗi 3 hoặc 5 năm tùy xét nghiệm."),
    ("Có nên mua gói khám tổng quát ở bệnh viện tư không?",
     "Bạn có thể chọn nếu muốn chủ động thời gian, nhưng hãy so danh mục với bảng theo tuổi trong bài. Gói có nhiều dấu ấn ung thư, siêu âm tuyến giáp hoặc xét nghiệm hiếm không làm bạn an toàn hơn. Hãy hỏi trước ai sẽ giải thích và theo dõi kết quả."),
    ("Tôi thấy khỏe, có cần thử máu mỗi năm không?",
     "Không bắt buộc. Theo hướng dẫn năm 2026 của Bộ Y tế, xét nghiệm do bác sĩ chỉ định theo tuổi và nguy cơ. Từ 40 tuổi nên thử đường huyết. Mỡ máu nên được kiểm tra khi đánh giá nguy cơ tim mạch."),
    ("Khám ở trạm y tế có đủ không?",
     "Với người chưa có triệu chứng, các mục quan trọng nhất như đo huyết áp, cân nặng, vòng eo, thử đường huyết, hỏi bệnh và tư vấn đều có thể làm ở tuyến xã nếu trạm được phép khám sức khỏe. Khi có kết quả bất thường, trạm sẽ chuyển bạn đến nơi phù hợp."),
    ("Năm nay cơ quan đã cho khám rồi, có phải khám nữa không?",
     "Không cần làm lại những gì đã làm. Khám sức khỏe của cơ quan được tính là khám định kỳ trong năm. Bạn chỉ cần bổ sung những mục còn thiếu theo tuổi, ví dụ tầm soát cổ tử cung, vú hoặc đại trực tràng."),
    ("Kết quả khám bình thường thì có thể yên tâm bao lâu?",
     "Kết quả chỉ nói về thời điểm khám. Nó không loại trừ mọi bệnh và không bảo đảm cho cả năm. Nếu có triệu chứng mới, hãy đi khám ngay dù vừa khám tháng trước."),
]

# ================================================================ 2. ĐỌC KẾT QUẢ XÉT NGHIỆM
R_RI = ref("Timbrell NE. The Role and Limitations of the Reference Interval Within Clinical Chemistry and Its Reliability for Disease Detection. Br J Biomed Sci. 2024;81:12339.", doi="10.3389/bjbs.2024.12339")
R_CTM = ref("Thomas RL. Beyond the Numbers: A Practical Framework for Interpreting the Full Blood Count for Foundation Doctors. Cureus. 2026;18(10):e117989.", doi="10.7759/cureus.117989")
R_CTM05 = ref("Tefferi A, Hanson CA, Inwards DJ. How to interpret and pursue an abnormal complete blood cell count in adults. Mayo Clin Proc. 2005;80(7):923–936.", doi="10.4065/80.7.923")
R_WHOHB = ref("World Health Organization. Guideline on haemoglobin cutoffs to define anaemia in individuals and populations. Geneva: WHO; 2024 (ISBN 978-92-4-008854-2).", url="https://www.who.int/publications/i/item/9789240088542")
R_THAL = ref("Angastiniotis M, Fucharoen S, Paiboonsukwong K, et al. Thalassaemia prevention in Asia: progress, challenges, and future directions. Lancet Reg Health Southeast Asia. 2026;53:100810.", doi="10.1016/j.lansea.2026.100810")
R_BSGGAN = ref("Newsome PN, Cramb R, Davison SM, et al. Guidelines on the management of abnormal liver blood tests. Gut. 2018;67(1):6–19.", doi="10.1136/gutjnl-2017-314924")
R_2855 = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị bệnh viêm gan vi rút C, ban hành kèm theo Quyết định số 2855/QĐ-BYT ngày 25/9/2024.", url="https://vnras.com/quyet-dinh-so-2855-qd-byt-ngay-25-thang-9-nam-2024-ve-viec-ban-hanh-huong-dan-chan-doan-va-dieu-tri-benh-viem-gan-vi-rut-c/")
R_WHCV = ref("World Health Organization. Hepatitis C: Fact sheet, 28/7/2026.", url="https://www.who.int/news-room/fact-sheets/detail/hepatitis-c")
R_ATAX = ref("American Thyroid Association. Thyroid Function Tests. Patient information.", url="https://www.thyroid.org/thyroid-function-tests/")
R_IDSA = ref("Nicolle LE, Gupta K, Bradley SF, et al. Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria: 2019 Update by the Infectious Diseases Society of America. Clin Infect Dis. 2019;68(10):e83–e110.", doi="10.1093/cid/ciy1121")
R_ACRG = ref("FitzGerald JD, Dalbeth N, Mikuls T, et al. 2020 American College of Rheumatology Guideline for the Management of Gout. Arthritis Care Res. 2020;72(6):744–760.", doi="10.1002/acr.24180")
R_DUONGNIEU = ref("Fishman B, Shlomai G, Twig G, et al. Renal glucosuria is associated with lower body weight and lower rates of elevated systolic blood pressure: results of a nationwide cross-sectional study of 2.5 million adolescents. Cardiovasc Diabetol. 2019;18(1):124.", doi="10.1186/s12933-019-0929-7")

B2 = "".join([
    "<p>Cầm tờ kết quả xét nghiệm có vài dòng in đậm hoặc đánh dấu H, L, ai cũng lo. Tin tốt là phần lớn các con số lệch nhẹ <b>không phải là bệnh nặng</b>. "
    "Điều quan trọng là biết con số nào có thể chờ, con số nào cần khám sớm.</p>",
    "<p>Bài viết đi lần lượt qua các xét nghiệm hay gặp khi khám sức khỏe: công thức máu, đường huyết, mỡ máu, gan, viêm gan B và C, thận, acid uric, tuyến giáp và nước tiểu. "
    "Mốc được lấy từ tài liệu của Bộ Y tế, sau đó so sánh với hướng dẫn quốc tế. Bài giúp bạn hiểu và hỏi đúng câu, <b>không thay được việc bác sĩ đọc kết quả cùng với thăm khám</b>.</p>",
    box("info", "Năm điều cần nhớ",
        ul([
            "<b>Nằm ngoài khoảng tham chiếu chưa phải là bệnh.</b> Khoảng này chỉ bao 95% người khỏe, nên cứ 20 người khỏe lại có khoảng 1 người bị “đánh dấu”.",
            "<b>So với khoảng ghi trên chính phiếu của bạn</b>, vì máy và hóa chất mỗi nơi một khác.",
            "<b>Xem xu hướng.</b> Con số thay đổi dần qua các năm nói nhiều hơn một lần đo.",
            "<b>Một số chỉ số có mốc bệnh rõ ràng</b>: đường huyết, HbA1c, HBsAg, mức lọc cầu thận. Vượt mốc thì phải kiểm tra tiếp, dù bạn thấy khỏe.",
            "<b>Đừng tự mua thuốc</b> “hạ men gan”, “giải độc”, viên sắt hay kháng sinh vì một dòng in đậm.",
        ])),
    fig("xn-mot-dong.svg", "Cách đọc một dòng trên phiếu xét nghiệm: tên xét nghiệm, kết quả, dấu H hoặc L, khoảng tham chiếu và đơn vị", "Đọc một dòng trên phiếu xét nghiệm. " + GRAPHIC),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 320 (2014)", "Trị số bình thường của các xét nghiệm hóa sinh"],
        ["<b>Bộ Y tế</b>: Quyết định 3087 (2020), 2388 (2024), 1740 (2026), 2855 (2024)", "Đường huyết; thận và nước tiểu; viêm gan B; viêm gan C"],
        ["<b>WHO</b> 2024", "Mốc thiếu máu"],
        ["<b>Hội Tiêu hóa Anh</b> (BSG) 2018", "Men gan bất thường"],
        ["<b>Hoa Kỳ</b>: ADA 2027, ACC/AHA 2026, USPSTF, ACR 2020, IDSA 2019", "Đái tháo đường; mỡ máu; xét nghiệm không nên làm đại trà; acid uric; vi khuẩn trong nước tiểu"],
        ["<b>Anh</b>: NICE NG12", "Khi nào kết quả gợi ý phải tìm ung thư"],
    ]),

    h2(1, "mot-dong", "Đọc một dòng kết quả thế nào cho đúng?"),
    "<p>Mỗi dòng có tên xét nghiệm, kết quả, đơn vị và <b>khoảng tham chiếu</b>. Khoảng này được tính từ một nhóm người khỏe, lấy phần giữa gồm 95% số người. "
    "Vì vậy 5% người khỏe luôn nằm ngoài khoảng: một nửa cao hơn, một nửa thấp hơn. Nếu làm 20 xét nghiệm không liên quan nhau, khả năng có ít nhất một dòng bị đánh dấu ở người khỏe là khoảng 64%.</p>",
    "<p>Hãy phân biệt hai loại mốc:</p>",
    ul([
        "<b>Khoảng tham chiếu</b> (công thức máu, men gan, creatinin…): cho biết bạn khác số đông hay không. Lệch nhẹ thường cần xem lại cùng bệnh sử.",
        "<b>Mốc quyết định</b> (đường huyết, HbA1c, mỡ máu, mức lọc cầu thận, HBsAg…): dựa trên nguy cơ bệnh. Vượt mốc là phải làm tiếp.",
    ]),
    h3("lam-sai", "Những điều làm kết quả lệch dù bạn không bệnh"),
    table(["Yếu tố", "Hay làm sai lệch"], [
        ["Vừa ăn, uống nước ngọt", "Đường huyết, triglycerid tăng"],
        ["Tập nặng, mất nước, ăn nhiều thịt hôm trước", "Creatinin, đạm niệu, men gan AST"],
        ["Đang hành kinh", "Máu trong nước tiểu"],
        ["Đang sốt, nhiễm trùng, vừa ốm dậy", "Bạch cầu, đạm niệu"],
        ["Uống biotin (viên “đẹp tóc, móng”)", "Tuyến giáp, troponin và một số xét nghiệm khác"],
        ["Mẫu máu bị vỡ hồng cầu hoặc để lâu", "Kali sai; đường huyết giảm giả"],
    ]),
    f"<p>Cách chuẩn bị để tránh sai số có trong bài {k(K6, 'Chuẩn bị đi khám')}.</p>",

    h2(2, "cong-thuc-mau", "Công thức máu"),
    table(["Chỉ số", "Mốc tham khảo", "Khi lệch, thường nghĩ đến"], [
        ["<b>Hemoglobin</b> (Hb, HGB): huyết sắc tố", "Thiếu máu khi dưới 130 g/L ở nam, dưới 120 g/L ở nữ không mang thai (WHO 2024)", "Thấp: thiếu sắt, mất máu, bệnh thận, thalassemia. Cao: hút thuốc, bệnh phổi, mất nước"],
        ["<b>MCV</b>: kích thước hồng cầu", "Theo phiếu của phòng xét nghiệm", "Nhỏ: thiếu sắt hoặc mang gen thalassemia. To: thiếu vitamin B12, folat, uống nhiều rượu, bệnh gan"],
        ["<b>Bạch cầu</b> (WBC)", "Theo phiếu", "Cao: nhiễm trùng, viêm, căng thẳng cơ thể, corticoid. Thấp: nhiễm vi rút, thuốc"],
        ["<b>Tiểu cầu</b> (PLT)", "Khoảng 150–450 × 10⁹/L", "Thấp: nhiễm trùng, sốt xuất huyết, bệnh gan, rượu, thuốc. Cao: thiếu sắt, viêm, sau mất máu"],
    ]),
    h3("thieu-mau", "Thiếu máu: đừng vội uống sắt"),
    "<p>Theo WHO, ở nam giới Hb 110–129 g/L là thiếu máu nhẹ, 80–109 là vừa, <b>dưới 80 g/L là nặng</b>; ở phụ nữ không mang thai mức nhẹ là 110–119. Thiếu máu là dấu hiệu, chưa phải là chẩn đoán. Hai điểm cần lưu ý ở người Việt Nam:</p>",
    ul([
        "<b>Hồng cầu nhỏ chưa chắc là thiếu sắt.</b> Khá nhiều người mang gen thalassemia mà không biết: ước tính 1,1% mang gen beta, 4,2% mang HbE, 4% và 5,2% mang hai dạng gen alpha; tỉ lệ thay đổi nhiều theo vùng và dân tộc. "
        "Người mang gen không cần uống sắt nếu không thiếu. Xét nghiệm <b>ferritin</b> giúp phân biệt. Nếu sắp kết hôn hoặc sinh con, hãy hỏi về xét nghiệm gen cho cả hai người.",
        "<b>Nam giới và phụ nữ sau mãn kinh bị thiếu máu do thiếu sắt cần tìm chỗ chảy máu</b> trong đường tiêu hóa. "
        f"Hướng dẫn của Anh khuyên xét nghiệm tìm máu trong phân để quyết định nội soi. Xem bài {lk(DTRANG, 'Tầm soát ung thư đại tràng')} và {lk(DDAY, 'Tầm soát ung thư dạ dày')}.",
    ]),
    h3("bach-cau", "Bạch cầu, tiểu cầu lệch nhẹ"),
    "<p>Lệch nhẹ một mình, trong khi bạn vẫn khỏe, thường chỉ cần thử lại sau vài tuần. Tiểu cầu đôi khi bị đếm thiếu do vón cục trong ống máu, nên kết quả thấp bất ngờ cần được kiểm tra lại trước khi kết luận.</p>"
    "<p><b>Nên khám sớm</b> khi lệch rõ, khi hai hoặc ba dòng (hồng cầu, bạch cầu, tiểu cầu) cùng bất thường, khi bất thường kéo dài, hoặc kèm sốt, sụt cân, nổi hạch, chảy máu, bầm tím.</p>",

    h2(3, "duong-huyet", "Đường huyết và HbA1c"),
    table(["Xét nghiệm", "Bình thường", "Tiền đái tháo đường", "Đái tháo đường"], [
        ["<b>Đường huyết đói</b> (mmol/L)", "Dưới 5,6", "5,6–6,9", "Từ 7,0"],
        ["<b>HbA1c</b> (%)", "Dưới 5,7", "5,7–6,4", "Từ 6,5"],
        ["<b>2 giờ sau uống 75 g đường</b> (mmol/L)", "Dưới 7,8", "7,8–11,0", "Từ 11,1"],
    ]),
    "<p>Bộ Y tế và Hiệp hội Đái tháo đường Hoa Kỳ dùng cùng các mốc này. Nếu không có triệu chứng, cần <b>hai kết quả bất thường</b> mới chẩn đoán. "
    "HbA1c không dùng được ở người mới mất máu hoặc truyền máu, đang lọc máu, thiếu men G6PD, nhiễm HIV hoặc mang thai (Bộ Y tế); khi đó bác sĩ dựa vào đường huyết.</p>"
    "<p>Tiền đái tháo đường chưa phải là bệnh, nhưng là lúc dễ đảo ngược nhất bằng giảm cân và vận động. Bộ Y tế khuyên người ở mức này được theo dõi định kỳ. "
    f"Xem bài {lk(DTD, 'Đái tháo đường type 2')}.</p>",

    h2(4, "mo-mau", "Mỡ máu"),
    "<p>Đây là phần hay bị hiểu sai nhất, vì <b>LDL-C không có một mức “bình thường” chung cho mọi người</b>. Phiếu xét nghiệm có thể ghi “bình thường dưới 3,4 mmol/L”, nhưng người đã bị nhồi máu cơ tim cần thấp hơn nhiều.</p>",
    table(["Chỉ số", "Mốc cần biết (mmol/L)"], [
        ["<b>LDL-C</b> (“mỡ xấu”)", "Hoa Kỳ 2026: dưới 2,6 nếu nguy cơ ranh giới đến trung bình; dưới 1,8 nếu nguy cơ cao; dưới 1,4 nếu nguy cơ rất cao"],
        ["<b>Triglycerid</b>", "Bình thường dưới 1,7. Từ 5,6: tăng nặng. Trên khoảng 10–11: nguy cơ viêm tụy cấp"],
        ["<b>HDL-C</b> (“mỡ tốt”)", "Thấp khi dưới 1,0 ở nam, dưới 1,2 ở nữ"],
        ["<b>Lp(a)</b>", "Đo một lần trong đời; từ 125 nmol/L (50 mg/dL) là tăng nguy cơ"],
    ]),
    f"<p>Muốn biết mình ở nhóm nguy cơ nào, xem bài {k(K4, 'Tính nguy cơ tim mạch và cách giảm')}. Về thuốc và mục tiêu điều trị, xem bài {lk(MAU, 'Rối loạn mỡ máu')}.</p>",

    h2(5, "gan", "Men gan và bilirubin"),
    table(["Chỉ số", "Trị số bình thường theo Bộ Y tế (2014)", "Hay tăng khi"], [
        ["<b>ALT</b> (GPT)", "Nam dưới 41, nữ dưới 31 U/L", "Gan nhiễm mỡ, viêm gan B, C, thuốc"],
        ["<b>AST</b> (GOT)", "Nam dưới 37, nữ dưới 31 U/L", "Như trên; rượu bia; tập nặng, tổn thương cơ"],
        ["<b>GGT</b>", "Nam 8–61, nữ 5–36 U/L", "Rượu bia, béo phì, một số thuốc, bệnh đường mật"],
        ["<b>Bilirubin toàn phần</b>", "Dưới 17,1 µmol/L", "Tăng nhẹ đơn độc: hay gặp nhất là hội chứng Gilbert, lành tính. Kèm vàng da: khám ngay"],
    ]),
    "<p>Ba điều Hội Tiêu hóa Anh (BSG) nhấn mạnh:</p>",
    ul([
        "<b>Tăng ít không có nghĩa là nhẹ, tăng nhiều không có nghĩa là nặng.</b> Men gan có thể bình thường ngay cả khi đã xơ gan.",
        "<b>Đừng chỉ thử lại nhiều lần rồi chờ.</b> Trong một nghiên cứu, 84% trường hợp vẫn bất thường sau một tháng. Hãy tìm nguyên nhân ngay từ lần đầu.",
        "<b>Bộ xét nghiệm tìm nguyên nhân</b> thường gồm HBsAg, anti-HCV, siêu âm bụng, đường huyết, mỡ máu, ferritin.",
    ]),
    "<p>Riêng người nhiễm viêm gan B, Bộ Y tế (6/2026) dùng mốc chặt hơn khi xét điều trị: ALT trên <b>30 U/L ở nam, 19 U/L ở nữ</b> đã coi là tăng. "
    "Vì vậy ALT “trong khoảng tham chiếu” chưa đủ để người mang vi rút yên tâm.</p>",
    "<p>Việc nên làm khi men gan tăng: ngưng rượu bia, liệt kê mọi thứ đang uống (kể cả thuốc nam, trà giảm cân, thực phẩm chức năng) và đi khám. Thuốc “bổ gan”, “hạ men gan” có thể làm đẹp con số mà che mất nguyên nhân.</p>",

    h2(6, "viem-gan", "Viêm gan B và C: đọc bộ ba xét nghiệm"),
    fig("xn-viem-gan-b.svg", "Bảng đọc kết quả viêm gan B theo ba xét nghiệm HBsAg, anti-HBc và anti-HBs", "Đọc bộ ba xét nghiệm viêm gan B theo Bộ Y tế (6/2026). " + GRAPHIC),
    table(["HBsAg", "Anti-HBc", "Anti-HBs", "Nghĩa là gì?", "Cần làm gì?"], [
        ["Dương", "Dương", "Bất kỳ", "Đang nhiễm viêm gan B", "Khám chuyên khoa gan, theo dõi suốt đời. Người nhà cần được xét nghiệm"],
        ["Âm", "Dương", "Từ 10", "Đã nhiễm và đã hồi phục", "Không cần tiêm vắc xin. Báo bác sĩ trước khi hóa trị hoặc dùng thuốc ức chế miễn dịch"],
        ["Âm", "Dương", "Dưới 10", "Có thể đã nhiễm, hoặc dương tính giả", "Hỏi bác sĩ; có thể cần HBV DNA nếu miễn dịch suy giảm"],
        ["Âm", "Âm", "Từ 10", "Đã có miễn dịch nhờ vắc xin", "Hoàn tất các mũi nếu chưa tiêm đủ"],
        ["Âm", "Âm", "Dưới 10", "Chưa nhiễm, chưa có miễn dịch", "Tiêm vắc xin đủ liều"],
    ]),
    "<p>Nếu chỉ làm được một xét nghiệm, Bộ Y tế yêu cầu tối thiểu phải có <b>HBsAg</b>. Vi rút viêm gan B lây qua máu, quan hệ tình dục và từ mẹ sang con. Trong nhà có người nhiễm thì không dùng chung dao cạo, bàn chải đánh răng, kim; những người còn lại nên xét nghiệm và tiêm vắc xin nếu chưa có miễn dịch.</p>",
    "<p><b>Viêm gan C</b>: anti-HCV dương tính nghĩa là đã từng <b>hoặc</b> đang nhiễm. Phải làm thêm <b>HCV RNA</b> mới biết vi rút còn hay không. Nên làm cho rõ, vì theo WHO thuốc uống hiện nay chữa khỏi hơn 95% người bệnh, thường trong 8–12 tuần. Viêm gan C không lây qua ăn uống chung hay ôm.</p>",

    h2(7, "than", "Chức năng thận"),
    table(["Chỉ số", "Mốc cần biết", "Ý nghĩa"], [
        ["<b>Creatinin</b>", "Nam 62–106, nữ 44–88 µmol/L (Bộ Y tế 2014)", "Phụ thuộc khối cơ và bữa ăn nhiều thịt, nên không đủ để đánh giá một mình"],
        ["<b>Mức lọc cầu thận</b> (eGFR)", "Dưới 60 mL/phút/1,73 m² lần đầu: làm lại trong vòng 2 tuần (Bộ Y tế 2024)", "Tính từ creatinin, tuổi, giới. Đây là con số quan trọng nhất"],
        ["<b>Tỉ số albumin/creatinin nước tiểu</b> (ACR)", "Trên 3 mg/mmol (30 mg/g) là bất thường", "Phát hiện thận tổn thương sớm, khi creatinin vẫn bình thường"],
        ["<b>Urê</b>", "1,7–8,3 mmol/L", "Tăng: bệnh thận, sốt hoặc nhiễm trùng, bệnh tim mạch, ăn nhiều đạm. Giảm: suy gan nặng, suy dinh dưỡng"],
    ]),
    "<p>Chỉ gọi là <b>bệnh thận mạn</b> khi bất thường kéo dài <b>từ 3 tháng</b> trở lên. Một lần creatinin tăng nhẹ có thể do mất nước, thuốc giảm đau kháng viêm hoặc tập nặng. "
    f"Hãy ngưng tự uống thuốc giảm đau, uống đủ nước và thử lại theo hẹn. Xem bài {lk(THAN, 'Bệnh thận mạn')}.</p>",

    h2(8, "acid-uric", "Acid uric và tuyến giáp"),
    "<p><b>Acid uric cao mà chưa từng đau khớp thì chưa phải là bệnh gút.</b> Trị số bình thường theo Bộ Y tế là 202–416 µmol/L ở nam và 143–399 µmol/L ở nữ. "
    "Hội Thấp khớp học Hoa Kỳ (2020) khuyên không bắt đầu thuốc hạ acid uric ở người chưa có cơn gút, sỏi thận hay hạt tophi. Việc nên làm là giảm rượu bia, nước ngọt, giảm cân và kiểm tra huyết áp, thận, đường huyết. "
    f"Xem bài {lk(GUT, 'Bệnh gút')}.</p>",
    "<p><b>TSH</b> là xét nghiệm đầu tiên khi nghi bệnh tuyến giáp, mốc bình thường khoảng 0,27–4,2 mIU/L. TSH cao gợi ý suy giáp, TSH thấp gợi ý cường giáp, nhưng cần thêm FT4 và thường phải thử lại. "
    f"Viên biotin có thể làm sai kết quả: nên ngưng ít nhất 2–3 ngày, tốt nhất là một tuần, trước khi lấy máu. Xem bài {lk(GIAP, 'Bệnh tuyến giáp')}.</p>",

    h2(9, "nuoc-tieu", "Tổng phân tích nước tiểu"),
    table(["Dòng bất thường", "Có thể do", "Nên làm gì?"], [
        ["<b>Đạm</b> (protein)", "Sốt, tập nặng, nhiễm trùng tiểu, hành kinh; hoặc bệnh thận", "Thử lại bằng nước tiểu đầu buổi sáng, làm thêm ACR và eGFR"],
        ["<b>Máu, hồng cầu</b> từ 1+", "Hành kinh, nhiễm trùng, sỏi; bệnh thận; hiếm hơn là u đường tiết niệu", "Thử lại; dương tính từ 2 trong 3 lần là dai dẳng, cần khám. Từ 60 tuổi không nên bỏ qua"],
        ["<b>Bạch cầu, nitrit</b>", "Nhiễm trùng tiểu nếu có tiểu buốt, tiểu rắt, sốt", "Có triệu chứng: khám. Không triệu chứng: không cần kháng sinh, trừ khi mang thai hoặc sắp làm thủ thuật tiết niệu"],
        ["<b>Đường</b> (glucose)", "Đường huyết cao; hoặc đang uống thuốc nhóm SGLT2 (dapagliflozin, empagliflozin)", "Thử đường huyết. Nếu do thuốc SGLT2 thì đây là tác dụng mong đợi"],
    ]),
    "<p><b>Tiểu ra máu nhìn thấy bằng mắt</b> thì khác hẳn: dù chỉ một lần và không đau, vẫn phải khám. NICE (Anh) khuyên chuyển khám nhanh người từ 45 tuổi tiểu máu mà không do nhiễm trùng, để tìm ung thư đường tiết niệu.</p>",

    h2(10, "dau-an-ung-thu", "Dấu ấn ung thư: vì sao bình thường chưa chắc yên tâm?"),
    "<p>CEA, CA 125, CA 19-9, CA 15-3 được dùng chủ yếu để <b>theo dõi người đã bị ung thư</b>. Ở người khỏe, chúng gây hai kiểu hiểu lầm. Một là tăng nhẹ mà không có ung thư: CEA tăng ở người hút thuốc, xơ gan, viêm tụy; CA 125 tăng khi viêm phần phụ, viêm tụy, xơ gan. Hai là vẫn bình thường dù đã có ung thư sớm.</p>",
    ul([
        "Bộ Y tế (2025): <b>CA 15-3 và CEA không có giá trị sàng lọc ung thư vú</b>.",
        "Hoa Kỳ (USPSTF): không dùng CA 125 để tìm ung thư buồng trứng ở phụ nữ không triệu chứng.",
        "<b>AFP</b> có ích ở người viêm gan B, C mạn hoặc xơ gan, và phải đi kèm siêu âm gan.",
        "<b>PSA</b> cũng tăng khi viêm hoặc phì đại tuyến tiền liệt lành tính. Chỉ nên làm sau khi đã bàn với bác sĩ về lợi và hại.",
    ]),
    f"<p>Loại tầm soát nào thật sự có ích, xem bài {k(K3, 'Tầm soát ung thư ở người lớn')}.</p>",

    h2(11, "lam-gi", "Kết quả lệch: đi theo năm bước này"),
    fig("xn-nam-buoc.svg", "Năm bước xử trí khi kết quả xét nghiệm lệch: có triệu chứng không, so với lần trước, có yếu tố làm sai không, thử lại đúng cách, khám đúng chuyên khoa", "Năm bước khi có kết quả lệch. " + GRAPHIC),
    ul([
        "<b>Bước 1. Tôi có triệu chứng không?</b> Có triệu chứng thì đi khám ngay, không chờ thử lại.",
        "<b>Bước 2. So với lần trước.</b> Lệch nhẹ và giống năm ngoái thường ít đáng lo hơn thay đổi mới.",
        "<b>Bước 3. Có gì làm sai kết quả không?</b> Ăn sáng, tập nặng, đang ốm, hành kinh, thuốc, biotin.",
        "<b>Bước 4. Thử lại đúng cách</b> theo hẹn của bác sĩ, tốt nhất cùng một phòng xét nghiệm.",
        "<b>Bước 5. Khám với một bác sĩ theo dõi lâu dài.</b> Mang theo mọi kết quả cũ. Một người nhìn toàn cảnh giúp tránh xét nghiệm lặp và thuốc thừa.",
    ]),
    box("danger", "Liên hệ bác sĩ ngay trong ngày hoặc đi cấp cứu",
        ul([
            "Nơi xét nghiệm gọi điện báo kết quả nguy hiểm. Hãy hỏi rõ tên chỉ số và làm theo hướng dẫn.",
            "Vàng da, vàng mắt, nước tiểu sậm như nước trà; lơ mơ, bụng chướng ở người bệnh gan.",
            "Hb dưới 80 g/L, hoặc thiếu máu kèm khó thở, đau ngực, choáng, đi ngoài phân đen.",
            "Tiểu cầu thấp kèm chấm đỏ dưới da, chảy máu cam, chảy máu chân răng, ra máu âm đạo nhiều; hoặc đang sốt trong mùa sốt xuất huyết.",
            "Đường huyết cao kèm khát nhiều, tiểu nhiều, nôn, thở nhanh, lơ mơ.",
            "Triglycerid rất cao kèm đau bụng dữ dội vùng trên rốn.",
        ]) + f"<p>Gọi <strong>115</strong> khi khó thở, đau ngực, ngất hoặc lơ mơ. Xem thêm {NGUYHIEM}.</p>"),
])
F2 = [
    ("Kết quả in đậm có phải là tôi bị bệnh không?",
     "Chưa chắc. In đậm hoặc chữ H, L chỉ báo rằng con số nằm ngoài khoảng tham chiếu của phòng xét nghiệm. Khoảng 5% người khỏe cũng nằm ngoài khoảng này. Bác sĩ sẽ xem mức lệch, kết quả cũ, triệu chứng và thuốc bạn đang dùng."),
    ("Men gan tăng nhẹ có cần uống thuốc bổ gan không?",
     "Không nên tự uống. Việc cần làm là tìm nguyên nhân: rượu bia, gan nhiễm mỡ, viêm gan B hoặc C, thuốc và thực phẩm chức năng. Nhiều sản phẩm “mát gan”, thuốc nam không rõ nguồn gốc lại có thể là nguyên nhân gây hại gan."),
    ("Vì sao hai nơi xét nghiệm cho kết quả khác nhau?",
     "Mỗi nơi dùng máy và hóa chất khác nhau, giờ lấy máu và việc ăn uống cũng khác. Chênh lệch nhỏ là bình thường. Để theo dõi lâu dài, nên làm ở cùng một nơi và so với khoảng tham chiếu của nơi đó."),
    ("Xét nghiệm máu bình thường có loại trừ được ung thư không?",
     "Không. Nhiều ung thư giai đoạn sớm không làm thay đổi công thức máu hay sinh hóa máu, và dấu ấn ung thư có thể bình thường. Hãy làm đúng loại tầm soát theo tuổi, và đi khám khi có triệu chứng kéo dài."),
    ("Bao lâu nên thử lại khi có kết quả lệch nhẹ?",
     "Tùy chỉ số. Công thức máu lệch nhẹ sau một đợt ốm thường thử lại sau vài tuần. Bất thường về thận cần xác nhận sau 3 tháng. Men gan nên được tìm nguyên nhân ngay, không chỉ thử lại. Hãy theo lịch bác sĩ hẹn."),
    ("Có vi khuẩn trong nước tiểu nhưng không tiểu buốt, có cần uống kháng sinh không?",
     "Thường là không. Ở người không mang thai và không sắp làm thủ thuật tiết niệu, kháng sinh không có lợi mà còn gây tác dụng phụ và kháng thuốc. Nếu có tiểu buốt, sốt hoặc đau lưng thì cần đi khám."),
]

# ================================================================ 3. TẦM SOÁT UNG THƯ
from bai_dot_4 import R_ACS26
from bai_dot_5 import R_BYT as R_3127
from bai_dot_6 import R_1514
R_WHOCX = ref("World Health Organization. WHO guideline for screening and treatment of cervical pre-cancer lesions for cervical cancer prevention, 2nd ed. Geneva: WHO; 2021 (ISBN 978-92-4-003082-4).", url="https://www.who.int/publications/i/item/9789240030824")
R_ACSCX = ref("Perkins RB, Wolf AMD, Church TR, et al. Self-collected vaginal specimens for human papillomavirus testing and guidance on screening exit: An update to the American Cancer Society cervical cancer screening guideline. CA Cancer J Clin. 2026;76(1):e70041.", doi="10.3322/caac.70041")
R_USCX = ref("U.S. Preventive Services Task Force. Cervical Cancer: Screening (2018).", url=USP + "cervical-cancer-screening")
R_USVU = ref("U.S. Preventive Services Task Force. Breast Cancer: Screening (2024).", url=USP + "breast-cancer-screening")
R_USPHOI = ref("U.S. Preventive Services Task Force. Lung Cancer: Screening (2021).", url=USP + "lung-cancer-screening")
R_KHVU = ref("Báo Sức khỏe & Đời sống (Bộ Y tế). Bộ Y tế triển khai Kế hoạch quốc gia phòng chống ung thư vú và ung thư cổ tử cung, 30/7/2026.", url="https://suckhoedoisong.vn/bo-y-te-trien-khai-ke-hoach-quoc-gia-phong-chong-ung-thu-vu-va-ung-thu-co-tu-cung-169260730095023864.htm")
R_2812 = ref("Bộ Y tế. Kế hoạch triển khai Chương trình Sức khỏe phổi Việt Nam 2026–2027, ban hành kèm theo Quyết định số 2812/QĐ-BYT ngày 4/9/2026.", url=KCB + "20261103/Ke_hoach_chuong_trinh_suc_khoe_phoi_VN_2026.08.26.signed_7a17c.pdf")
R_AASLD = ref("Singal AG, Llovet JM, Yarchoan M, et al. AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma. Hepatology. 2023;78(6):1922–1965.", doi="10.1097/HEP.0000000000000466")
R_HCCSS = ref("Decraecker M, Ningarhari M, Brusset B, et al. Hepatocellular Carcinoma Guidelines: Convergence, Divergence and Clinical Implications. Liver Int. 2027;47(1):e70989.", doi="10.1111/liv.70989")
R_LDCTA = ref("Xu X, Chen H, Xu W. LDCT screening for lung cancer in East Asian never-smokers: balancing benefits and overdiagnosis-related harms. Lancet Reg Health West Pac. 2026;70:101877.", doi="10.1016/j.lanwpc.2026.101877")
R_LDCT = ref("Stone E, Marshall H, Yang P, et al. Lessons Learned From International Lung Cancer Screening Trials; People at Risk Deserve Screening for Early Detection. Respirology. 2025;30(9):802–816.", doi="10.1111/resp.70097")
R_ACSTLT = ref("Hoffman RM, Wolf AMD, Etzioni RD, et al. American Cancer Society guideline for the early detection of prostate cancer, 2026. CA Cancer J Clin. 2026;76(6):e70112.", doi="10.3322/caac.70112")
R_COPSA = ref("Franco JV, Hwang EC, Jung JH, et al. Prostate-specific antigen (PSA) test for prostate cancer screening. Cochrane Database Syst Rev. 2026;(5):CD004720.", doi="10.1002/14651858.CD004720.pub4")
R_PSABL = ref("Hwang EC, Franco JVA, Jung JH, et al. A turning point in the prostate-specific antigen screening debate: Insights from the 2026 Cochrane update and implications for clinical guidelines. Investig Clin Urol. 2026;67(6):503.", doi="10.4111/icu.20260392")
R_WHOUT = ref("World Health Organization. Cancer: Fact sheet, 3/7/2026.", url="https://www.who.int/news-room/fact-sheets/detail/cancer")
R_WHOCTC = ref("World Health Organization. Cervical cancer: Fact sheet, 10/11/2026.", url="https://www.who.int/news-room/fact-sheets/detail/cervical-cancer")

B3 = "".join([
    "<p>“Bác sĩ cho tôi làm hết các xét nghiệm tìm ung thư.” Đây là câu nói rất thường gặp ở phòng khám. "
    "Nhưng không phải loại ung thư nào cũng nên tìm khi bạn đang khỏe: có loại tầm soát giúp giảm tử vong rõ rệt, có loại chủ yếu mang lại lo lắng và những ca mổ không cần thiết.</p>",
    "<p><b>Tầm soát</b> là tìm bệnh ở người chưa có triệu chứng. Bài viết xếp các loại ung thư thường gặp ở người Việt Nam thành ba nhóm: nên làm, cần bàn với bác sĩ, và chưa cần làm; "
    "ưu tiên hướng dẫn của Bộ Y tế rồi so sánh với WHO và Hoa Kỳ. Nếu bạn <b>đã có triệu chứng</b>, hãy đi khám để chẩn đoán, đừng chờ đợt tầm soát.</p>",
    box("info", "Năm điều cần nhớ",
        ul([
            "<b>Nên làm đúng tuổi</b>: cổ tử cung, vú, đại trực tràng; dạ dày nếu có điều kiện.",
            "<b>Nên làm nếu có nguy cơ</b>: gan (viêm gan B, C, xơ gan) và phổi (hút thuốc nhiều năm).",
            "<b>Cần bàn trước</b>: PSA tìm ung thư tuyến tiền liệt.",
            "<b>Chưa cần ở người khỏe</b>: tuyến giáp, buồng trứng, tụy và gói “một ống máu tìm nhiều loại ung thư”.",
            "<b>Dương tính chưa phải là ung thư, âm tính chưa loại trừ hẳn.</b> Kết quả bất thường nào cũng phải được kiểm tra đến cùng.",
        ])),
    fig("tsut-ba-nhom.svg", "Ba nhóm tầm soát ung thư: nên làm đúng tuổi hoặc khi có nguy cơ, cần bàn với bác sĩ, chưa cần làm ở người khỏe", "Ba nhóm tầm soát ung thư. " + GRAPHIC),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 3792 (2024)", "Ung thư cổ tử cung"],
        ["<b>Bộ Y tế</b>: Quyết định 3898 (2025)", "Ung thư vú"],
        ["<b>Bộ Y tế</b>: Quyết định 3129 (2020), 1740 (2026)", "Ung thư gan"],
        ["<b>Bộ Y tế</b>: Quyết định 3127 và 1514 (2020), 1983 (2026)", "Dạ dày; tuyến tiền liệt; hỏi triệu chứng khi khám định kỳ"],
        ["<b>Quốc tế</b>: WHO 2021; Hội Ung thư Hoa Kỳ (ACS) 2025–2026; USPSTF 2017–2024; AASLD 2023", "So sánh tuổi bắt đầu, khoảng cách và tuổi dừng"],
        ["<b>Nghiên cứu mới</b>: Cochrane 2026 (PSA), NHS-Galleri 2026, tổng quan về CT phổi 2025–2026", "Lợi ích và tác hại thật sự"],
    ]),

    h2(1, "loi-hai", "Tầm soát có thể giúp gì và gây hại gì?"),
    fig("tsut-viet-nam.svg", "Biểu đồ số ca mắc mới và số ca tử vong của tám loại ung thư tại Việt Nam năm 2024", "Số ca mắc mới và tử vong tại Việt Nam năm 2024 (GLOBOCAN). Đồ họa: Family Doctor, vẽ từ số liệu của Cơ quan Nghiên cứu Ung thư Quốc tế."),
    "<p>Năm 2024, Việt Nam có khoảng <b>177.400 ca ung thư mới và 111.000 ca tử vong</b>. Nhìn hai cột trong hình, có thể thấy vì sao không thể áp dụng một cách cho mọi loại:</p>",
    ul([
        "<b>Phổi và gan</b>: số tử vong gần bằng số mắc mới, một phần vì thường phát hiện muộn. Tìm sớm ở đúng người có nguy cơ rất đáng giá.",
        "<b>Vú, đại trực tràng, cổ tử cung</b>: phát hiện sớm thì điều trị tốt. Cổ tử cung và đại trực tràng còn có thể <b>chặn được trước khi thành ung thư</b>.",
        "<b>Tuyến giáp</b>: rất nhiều ca mắc nhưng ít tử vong. Tìm thêm ca nhỏ không giúp sống lâu hơn.",
    ]),
    "<p>Tác hại cũng có thật: báo động nhầm, sinh thiết, biến chứng thủ thuật, và <b>chẩn đoán quá mức</b>, nghĩa là tìm ra một khối u mà cả đời nó không gây hại, nhưng vẫn bị mổ. Trước khi làm một xét nghiệm, hãy hỏi: "
    "“Nó có giúp tôi sống lâu hơn không?”, “Khả năng báo nhầm bao nhiêu?”, “Nếu bất thường thì làm gì tiếp?”.</p>",

    h2(2, "bang-tom-tat", "Bảng tóm tắt: ai nên làm, từ tuổi nào?"),
    table(["Ung thư", "Ai nên làm?", "Cách làm"], [
        ["<b>Cổ tử cung</b>", "Phụ nữ đã quan hệ tình dục, 21–65 tuổi", "Tế bào hoặc VIA mỗi 3 năm; hoặc HPV mỗi 5 năm từ 25 tuổi"],
        ["<b>Vú</b>", "Phụ nữ 40–70 tuổi; sớm hơn nếu nguy cơ cao", "Mỗi năm: bác sĩ khám và chụp X-quang vú"],
        ["<b>Đại trực tràng</b>", "Nam và nữ 45–75 tuổi; sớm hơn nếu có người thân mắc bệnh", "Xét nghiệm phân FIT mỗi năm, hoặc nội soi mỗi 10 năm"],
        ["<b>Dạ dày</b>", "Từ 40 tuổi nếu có người thân mắc bệnh; 45–50 tuổi với người khác, nếu có điều kiện", "Nội soi, kiểm tra vi khuẩn HP"],
        ["<b>Gan</b>", "Người viêm gan B, viêm gan C mạn hoặc xơ gan", "Siêu âm gan và AFP, thường mỗi 6 tháng"],
        ["<b>Phổi</b>", "Người 50–80 tuổi, hút từ 20 gói-năm, còn hút hoặc bỏ chưa quá 15 năm (theo Hoa Kỳ)", "Chụp CT ngực liều thấp mỗi năm"],
        ["<b>Tuyến tiền liệt</b>", "Nam từ 50 tuổi, sau khi bàn với bác sĩ", "PSA máu"],
    ]),

    h2(3, "co-tu-cung", "Ung thư cổ tử cung: loại dễ phòng nhất"),
    "<p>Theo WHO, khoảng 95% ung thư cổ tử cung bắt nguồn từ nhiễm vi rút HPV kéo dài, và thường mất <b>15–20 năm</b> để tế bào bất thường thành ung thư. Trong thời gian đó, tổn thương tiền ung thư có thể được tìm thấy và chữa khỏi. Vậy mà theo số liệu Bộ Y tế dẫn từ điều tra 2020–2021, chỉ <b>28%</b> phụ nữ 30–49 tuổi từng được tầm soát ít nhất một lần. Kế hoạch quốc gia 2026–2035 đặt mục tiêu nâng lên <b>70%</b>, bằng xét nghiệm có độ chính xác cao.</p>",
    table(["", "Bộ Y tế (12/2024)", "WHO (2021)", "Hội Ung thư Hoa Kỳ (2020, cập nhật 12/2025)"], [
        ["<b>Bắt đầu</b>", "21 tuổi với tế bào, VIA; 25 tuổi với HPV. Ưu tiên nhóm 30–49 tuổi", "30 tuổi", "25 tuổi"],
        ["<b>Xét nghiệm HPV</b>", "Mỗi 5 năm", "Mỗi 5–10 năm, là lựa chọn ưu tiên", "Mỗi 5 năm, là lựa chọn ưu tiên"],
        ["<b>Tế bào (Pap) hoặc VIA</b>", "Mỗi 3 năm", "Mỗi 3 năm, khi chưa có HPV", "Tế bào mỗi 3 năm"],
        ["<b>Tự lấy mẫu HPV</b>", "Được chấp nhận", "Được chấp nhận", "Được; nếu âm tính, làm lại sau 3 năm"],
        ["<b>Dừng</b>", "Sau 65 tuổi, nếu 2 lần đúng hẹn liên tiếp trước đó đều âm tính", "Sau 50 tuổi, nếu 2 lần đúng hẹn liên tiếp đều âm tính", "65 tuổi, sau khi xét nghiệm ở tuổi 60 và 65 đều âm tính"],
    ]),
    ul([
        "<b>Đã tiêm vắc xin HPV vẫn phải tầm soát</b>, vì vắc xin không phòng được mọi loại HPV. Cả Bộ Y tế và Hoa Kỳ đều khuyên như vậy.",
        "<b>Ngại khám phụ khoa?</b> Bộ Y tế đã có hướng dẫn tự lấy mẫu HPV bằng que tăm bông hoặc bàn chải nhỏ. Hãy hỏi nơi khám có bộ dụng cụ này không.",
        "<b>Gói “HPV kèm tế bào”</b> được chấp nhận từ 30 tuổi. Nếu cả hai đều âm tính, 5 năm sau mới cần làm lại, không cần làm mỗi năm.",
        "<b>Từng điều trị tổn thương tiền ung thư</b> (CIN 2, CIN 3): không dừng ở tuổi 65. Bộ Y tế khuyên theo dõi bằng xét nghiệm HPV mỗi 3 năm, trong ít nhất 25 năm sau điều trị.",
        "<b>Người có HIV</b> có lịch riêng: từ 21 tuổi, xét nghiệm HPV mỗi 3–5 năm. Hãy hỏi bác sĩ đang điều trị.",
        "<b>Đã cắt tử cung cả cổ tử cung vì bệnh lành tính</b>: Hoa Kỳ khuyên không cần tầm soát nữa, nếu trước đó không có tổn thương tiền ung thư mức độ cao.",
    ]),
    f"<p>Trước ngày lấy mẫu cần kiêng một vài việc, xem {k(K6, 'phần chuẩn bị tầm soát cổ tử cung', '#tung-viec')}.</p>",
    h3("ket-qua-hpv", "Phiếu kết quả ghi thế này thì làm gì tiếp?"),
    "<p><b>HPV dương tính không phải là ung thư.</b> Theo Bộ Y tế, trên 90% trường hợp nhiễm HPV tự hết trong vòng 2 năm, và dưới 5% thành tổn thương tiền ung thư mức độ vừa hoặc nặng trong 3 năm. Việc cần làm là đi đúng bước tiếp theo:</p>",
    table(["Phiếu ghi", "Bước tiếp theo (Bộ Y tế, 2024)"], [
        ["HPV <b>âm tính</b>", "Làm lại sau 5 năm"],
        ["HPV <b>týp 16 hoặc 18</b> dương tính", "Soi cổ tử cung"],
        ["HPV <b>týp nguy cơ cao khác</b> dương tính", "Làm thêm tế bào. Tế bào bình thường: xét nghiệm lại sau 12 tháng. Tế bào bất thường: soi cổ tử cung"],
        ["Tế bào <b>bình thường</b> (NILM)", "Làm lại sau 3 năm"],
        ["Tế bào <b>ASC-US</b> (chưa rõ ý nghĩa)", "Làm HPV ngay, dương tính thì soi cổ tử cung; hoặc làm lại tế bào sau 1 năm"],
        ["Tế bào <b>LSIL, ASC-H, HSIL, AGC</b>", "Soi cổ tử cung, sinh thiết nếu cần"],
        ["<b>VIA</b> dương tính", "Khám chuyên khoa để kiểm tra lại, soi cổ tử cung và sinh thiết nếu cần"],
    ]),
    "<p>LSIL là tổn thương mức độ thấp, HSIL là mức độ cao. Cả hai <b>chưa phải là chẩn đoán ung thư</b>, nhưng đừng trì hoãn việc soi. Tổn thương mức độ cao có thể chữa khỏi bằng áp nhiệt, áp lạnh hoặc cắt một phần cổ tử cung.</p>",

    h2(4, "vu", "Ung thư vú: chụp X-quang vú là chính"),
    "<p>Ung thư vú đứng đầu ở phụ nữ Việt Nam, hay gặp nhất ở tuổi <b>40–50</b>, sớm hơn các nước phương Tây. Hướng dẫn riêng của Bộ Y tế ban hành ngày 18/12/2025:</p>",
    table(["Tuổi", "Nguy cơ trung bình"], [
        ["25–39", "Tự khám vú mỗi tháng; bác sĩ khám mỗi 1–3 năm"],
        ["40–70", "Mỗi năm: bác sĩ khám và chụp X-quang vú; thêm siêu âm nếu mô vú đặc"],
        ["Trên 70", "Tiếp tục hay dừng tùy sức khỏe; dừng khi tuổi thọ kỳ vọng dưới 10 năm hoặc không thể điều trị ung thư vú"],
    ]),
    "<p>Hoa Kỳ (USPSTF 2024) khuyên chụp <b>mỗi 2 năm</b> từ 40 đến 74 tuổi. Lịch hằng năm của Bộ Y tế dày hơn và phù hợp với việc bệnh gặp sớm ở nước ta. Nếu bạn không thể đi mỗi năm, hai năm một lần vẫn tốt hơn nhiều so với không đi.</p>",
    h3("vu-nguy-co-cao", "Ai có nguy cơ cao?"),
    "<p>Người có mẹ, chị em gái hoặc con gái bị ung thư vú; mang gen BRCA1, BRCA2 hoặc gen tương tự; từng xạ trị vùng ngực lúc 10–30 tuổi; từng có tổn thương tiền ung thư ở vú. Bộ Y tế khuyên bắt đầu khám mỗi năm từ 25 tuổi. "
    "X-quang vú bắt đầu <b>sớm hơn 10 năm</b> so với tuổi người thân trẻ nhất mắc bệnh, không trước 30 và chậm nhất là 40 tuổi. Ví dụ: chị gái mắc bệnh lúc 45 tuổi thì em gái nên chụp từ 35 tuổi. Một số người cần thêm cộng hưởng từ (MRI) và tư vấn di truyền.</p>",
    h3("vu-sieu-am", "Siêu âm có thay được X-quang vú không?"),
    "<p>Không. Theo Bộ Y tế, <b>X-quang vú là phương pháp đã được chứng minh làm giảm tử vong</b>; siêu âm chỉ nên đi kèm, nhất là khi mô vú đặc. Các chất CA 15-3, CEA không có giá trị sàng lọc. "
    "Nên khám và chụp trong tuần đầu sau sạch kinh, khi vú ít căng đau.</p>",
    h3("bi-rads", "Đọc kết quả BI-RADS"),
    table(["BI-RADS", "Nghĩa là gì?", "Làm gì tiếp?"], [
        ["<b>0</b>", "Chưa đủ thông tin", "Chụp hoặc siêu âm thêm. Không có nghĩa là xấu"],
        ["<b>1, 2</b>", "Bình thường hoặc lành tính", "Khám định kỳ"],
        ["<b>3</b>", "Rất có thể lành tính, nguy cơ ung thư dưới 2%", "Kiểm tra lại trong 6 tháng"],
        ["<b>4, 5</b>", "Nghi ngờ đến rất nghi ngờ", "Sinh thiết để biết chắc"],
    ]),

    h2(5, "tieu-hoa", "Đại trực tràng và dạ dày"),
    f"<p><b>Đại trực tràng</b>: người nguy cơ trung bình nên bắt đầu từ <b>45 tuổi</b>, bằng xét nghiệm tìm máu ẩn trong phân (FIT) mỗi năm hoặc nội soi mỗi 10 năm. Có cha mẹ, anh chị em ruột hoặc con mắc bệnh trước 60 tuổi thì nội soi từ 40 tuổi, hoặc sớm hơn 10 năm so với tuổi người đó mắc bệnh. "
    f"FIT dương tính phải nội soi, tốt nhất trong 6 tháng. Chi tiết ở bài {lk(DTRANG, 'Tầm soát ung thư đại tràng')}.</p>",
    f"<p><b>Dạ dày</b>: nước ta có tỉ lệ mắc cao hơn các nước phương Tây. Bộ Y tế (2020) khuyên nội soi từ <b>40 tuổi nếu có người thân mắc bệnh</b>, và 45–50 tuổi với người còn lại nếu có điều kiện. Tìm và diệt vi khuẩn HP cũng giúp phòng bệnh. "
    f"Chi tiết ở bài {lk(DDAY, 'Tầm soát ung thư dạ dày')}.</p>",

    h2(6, "gan", "Ung thư gan: trước hết phải biết mình có viêm gan B, C hay không"),
    "<p>Người có gan khỏe không cần thử AFP hằng năm. Nhưng người <b>viêm gan B, viêm gan C mạn hoặc xơ gan</b> thì rất nên tầm soát, vì khối u nhỏ có thể chữa khỏi mà lại không gây triệu chứng gì.</p>",
    table(["Nguồn", "Ai?", "Bao lâu một lần?"], [
        ["Bộ Y tế 2020 (Quyết định 3129)", "Viêm gan B, C mạn; xơ gan không do vi rút", "Mỗi 6 tháng"],
        ["Bộ Y tế 2020 (Quyết định 3129)", "Xơ gan do viêm gan B hoặc C", "Mỗi 3 tháng"],
        ["Bộ Y tế 6/2026 (Quyết định 1740)", "Viêm gan B đang hoặc đã điều trị thuốc kháng vi rút", "12–24 tuần (3–6 tháng)"],
        ["Bộ Y tế 6/2026 (Quyết định 1740)", "Viêm gan B chưa cần uống thuốc", "24–48 tuần (6–12 tháng), tùy nguy cơ"],
        ["Hoa Kỳ (AASLD 2023), châu Âu", "Xơ gan; viêm gan B có nguy cơ", "Khoảng mỗi 6 tháng"],
    ]),
    "<p>Cách làm: <b>siêu âm gan kèm AFP</b>. Chỉ thử AFP thì bỏ sót nhiều: với ngưỡng thường dùng 20 ng/mL, AFP chỉ tăng ở khoảng 6 trong 10 người có ung thư gan. Mốc 6 tháng là điểm gặp nhau của hầu hết hướng dẫn; bác sĩ sẽ chỉnh dày hoặc thưa hơn theo tình trạng gan của bạn. "
    f"Nếu bạn chưa từng thử viêm gan B, đây là việc nên làm đầu tiên: xem bài {k(K2, 'Đọc kết quả xét nghiệm', '#viem-gan')}.</p>",

    h2(7, "phoi", "Ung thư phổi: chủ yếu dành cho người hút thuốc nhiều năm"),
    "<p>Các thử nghiệm lớn cho thấy chụp <b>CT ngực liều thấp</b> hằng năm giúp giảm khoảng 20% tử vong do ung thư phổi ở người hút thuốc nhiều. Hoa Kỳ khuyên làm khi có đủ ba điều kiện: "
    "50–80 tuổi; đã hút từ <b>20 gói-năm</b>; còn hút hoặc mới bỏ trong 15 năm trở lại.</p>",
    "<p><b>Cách tính gói-năm</b>: số gói mỗi ngày nhân với số năm hút. Hút 1 gói mỗi ngày trong 20 năm, hoặc nửa gói mỗi ngày trong 40 năm, đều là 20 gói-năm.</p>",
    ul([
        "<b>X-quang phổi thường quy không thay được CT.</b> USPSTF nêu rõ X-quang ngực, xét nghiệm đờm và dấu ấn máu không có lợi khi dùng để tầm soát.",
        "<b>Ở Việt Nam</b>, chương trình Sức khỏe phổi 2026–2027 của Bộ Y tế chưa đưa ra tiêu chí tầm soát ung thư phổi, nên hãy bàn với bác sĩ hô hấp.",
        "<b>Người không hút thuốc</b>: các hướng dẫn lớn chưa khuyên chụp thường quy. Đài Loan từ năm 2022 chụp mỗi 2 năm cho người không hút nhưng có cha mẹ, anh chị em ruột hoặc con bị ung thư phổi; kết quả về tử vong còn đang chờ.",
        "<b>Bỏ thuốc lá</b> vẫn là việc giảm nguy cơ nhiều nhất. Theo WHO, sau 10 năm không hút, nguy cơ ung thư phổi còn khoảng một nửa so với người vẫn hút.",
    ]),

    h2(8, "tien-liet-tuyen", "Ung thư tuyến tiền liệt: hiểu rõ rồi hãy thử PSA"),
    "<p>PSA là xét nghiệm máu đơn giản, nhưng quyết định có làm hay không thì không đơn giản. Tổng quan Cochrane (5/2026), với gần 790.000 nam giới, cho thấy cứ <b>1.000 người</b> được tầm soát, sau khoảng 23 năm:</p>",
    table(["Lợi", "Hại"], [
        ["Bớt khoảng <b>2 người</b> tử vong do ung thư tuyến tiền liệt", "Thêm khoảng <b>36 người</b> bị chẩn đoán ung thư, phần lớn khu trú"],
        ["Có thể bớt trường hợp phát hiện khi đã di căn", "Thêm khoảng <b>25 người</b> rối loạn cương và <b>3 người</b> tiểu không tự chủ do điều trị"],
    ]),
    table(["Nơi ban hành", "Khuyến cáo"], [
        ["Hội Ung thư Hoa Kỳ (2026)", "50–69 tuổi: PSA mỗi 2 năm sau khi được giải thích lợi hại. Gia đình có người mắc sớm hoặc nhiều người mắc: mỗi năm từ 45 tuổi. 70–74 tuổi: tùy từng người. Dừng ở 75 tuổi"],
        ["USPSTF, Hoa Kỳ (2018)", "55–69 tuổi: quyết định theo từng người. Từ 70 tuổi: không làm"],
        ["Ủy ban Tầm soát quốc gia Anh", "Không làm đại trà cho nam giới; chỉ nhắm vào người mang gen BRCA2"],
        ["Bộ Y tế Việt Nam (2020)", "Ghi nhận PSA có giá trị sàng lọc, chưa nêu tuổi và khoảng cách"],
    ]),
    "<p>Nếu bạn chọn làm: tránh xuất tinh và đạp xe đường dài trong 48 giờ trước, và hoãn lại nếu đang nhiễm trùng tiểu. PSA từ 3 ng/mL ở tuổi 45–69 nên được <b>thử lại sau 2 tuần đến 3 tháng</b> trước khi làm gì tiếp; "
    "nếu vẫn cao, thường chụp cộng hưởng từ rồi mới quyết định sinh thiết. Ung thư nguy cơ thấp có thể chỉ cần theo dõi tích cực.</p>",

    h2(9, "chua-can", "Những loại chưa nên làm khi bạn đang khỏe"),
    table(["Tầm soát", "Vì sao?"], [
        ["<b>Siêu âm tuyến giáp</b>", "USPSTF khuyên không làm (2017). Ở Hàn Quốc, tỉ lệ phát hiện tăng khoảng 10 lần từ 1999 đến 2012 mà tử vong không tăng tương ứng. Mổ tuyến giáp có thể để lại khàn tiếng hoặc hạ canxi máu kéo dài"],
        ["<b>Buồng trứng</b> (CA 125, siêu âm)", "USPSTF khuyên không làm ở phụ nữ không triệu chứng, không mang gen nguy cơ cao (2018)"],
        ["<b>Tuyến tụy</b>", "USPSTF khuyên không làm ở người không triệu chứng (2019)"],
        ["<b>Một ống máu tìm nhiều loại ung thư</b>", "Thử nghiệm NHS-Galleri tại Anh (142.250 người, công bố 2026) không làm giảm số ca phát hiện ở giai đoạn III–IV. Xét nghiệm này không thay được các cách tầm soát đã được chứng minh"],
        ["<b>Bộ dấu ấn ung thư</b> (CEA, CA 19-9, CA 72-4…)", "Tăng trong nhiều bệnh lành tính và có thể bình thường khi đã có ung thư"],
    ]),
    "<p>Những khuyến cáo này không áp dụng khi bạn đã sờ thấy khối ở cổ, đau bụng, sụt cân hoặc mang gen nguy cơ cao. Khi đó đây là khám để chẩn đoán.</p>",

    h2(10, "gia-dinh", "Trong nhà có người bị ung thư thì làm gì?"),
    ul([
        "<b>Ghi lại</b>: ai bị, loại ung thư gì, lúc mấy tuổi. Đưa thông tin này cho bác sĩ.",
        "<b>Nhớ quy tắc 10 năm</b>: với ung thư vú và đại trực tràng, thường bắt đầu sớm hơn 10 năm so với tuổi người thân mắc bệnh.",
        "<b>Hỏi về tư vấn di truyền</b> khi có từ hai người thân mắc ung thư vú, có người mắc khi còn rất trẻ, hoặc trong họ đã có người mang gen đột biến như BRCA.",
        "<b>Đừng chỉ sợ gen.</b> Chỉ khoảng 10% ung thư vú do di truyền (Bộ Y tế). Theo WHO, khoảng <b>38%</b> ung thư có thể phòng được: không hút thuốc, bớt rượu bia, giữ cân nặng, vận động, ăn nhiều rau quả, tiêm vắc xin HPV và viêm gan B.",
    ]),
    f"<p>Hai loại ung thư <b>phòng được bằng vắc xin</b> là gan (vắc xin viêm gan B) và cổ tử cung (vắc xin HPV). Xem bài {k(K5, 'Vắc xin cho người lớn')}.</p>",

    h2(11, "ket-qua", "Kết quả bất thường: đừng hoảng, đừng bỏ"),
    table(["Kết quả", "Bước tiếp theo"], [
        ["HPV, tế bào cổ tử cung hoặc VIA bất thường", "Khám chuyên khoa phụ sản, theo bảng ở phần 3"],
        ["BI-RADS 4, 5", "Sinh thiết"],
        ["FIT dương tính", "Nội soi đại tràng, tốt nhất trong 6 tháng. Không thử lại FIT để “cho chắc”"],
        ["AFP tăng hoặc siêu âm có khối ở gan", "Chụp CT hoặc cộng hưởng từ có tiêm thuốc"],
        ["Nốt nhỏ ở phổi", "Phần lớn nốt phát hiện khi tầm soát không phải ung thư. Đọc kết quả với bác sĩ hô hấp để biết khi nào chụp lại"],
        ["PSA cao", "Thử lại, sau đó cộng hưởng từ"],
    ]),
    box("danger", "Đã có triệu chứng thì đi khám ngay, không chờ tầm soát",
        ul([
            "Khối ở vú, da vú co kéo hoặc đổi màu, núm vú tụt, chảy dịch một bên, hạch nách.",
            "Ra máu âm đạo sau quan hệ, giữa kỳ kinh hoặc sau mãn kinh; khí hư bất thường kéo dài.",
            "Đi ngoài ra máu, thay đổi thói quen đi ngoài, phân đen; nuốt nghẹn, nôn ra máu.",
            "Ho kéo dài, ho ra máu, đau ngực.",
            "Vàng da, đau hạ sườn phải, sụt cân không rõ lý do.",
            "Tiểu ra máu, tiểu khó.",
        ]) + f"<p>Ho ra máu nhiều, nôn ra máu, khó thở hoặc ngất: gọi <strong>115</strong>. Xem thêm {NGUYHIEM}.</p>"),
])
F3 = [
    ("Có xét nghiệm máu nào tìm được mọi loại ung thư không?",
     "Chưa có. Thử nghiệm lớn nhất về xét nghiệm máu tìm nhiều loại ung thư, thực hiện tại Anh và công bố năm 2026, không đạt mục tiêu chính. Các dấu ấn như CEA, CA 125 cũng không dùng để tầm soát ở người khỏe. Hãy ưu tiên những cách đã được chứng minh."),
    ("Đã tiêm vắc xin HPV có cần tầm soát cổ tử cung nữa không?",
     "Có. Vắc xin giảm mạnh nguy cơ nhưng không phòng được mọi loại HPV, và không chữa được nhiễm đã có từ trước. Hãy tầm soát theo đúng tuổi như người chưa tiêm."),
    ("Siêu âm vú có thay được chụp X-quang vú không?",
     "Không. X-quang vú là phương pháp đã được chứng minh giảm tử vong và nhìn rõ các đốm vôi nhỏ. Siêu âm bổ sung tốt khi mô vú đặc hoặc khi khám thấy khối. Bộ Y tế khuyên không dùng siêu âm đơn độc để tầm soát."),
    ("Chụp X-quang vú có hại vì tia X không?",
     "Có dùng tia X nhưng liều rất thấp. Với phụ nữ từ 40 tuổi, lợi ích phát hiện sớm lớn hơn nguy cơ này. Khi chụp, vú được ép lại vài giây nên có thể hơi đau; chụp trong tuần đầu sau sạch kinh sẽ dễ chịu hơn."),
    ("Tuổi nào thì ngừng tầm soát?",
     "Tùy loại. Cổ tử cung: sau 65 tuổi, nếu hai lần đúng hẹn liên tiếp trước đó đều âm tính và chưa từng điều trị tổn thương tiền ung thư. Vú: sau 70 tuổi tùy sức khỏe. Đại trực tràng: 75 tuổi. Nguyên tắc chung là dừng khi việc phát hiện sớm không còn giúp ích cho người đó."),
    ("Tôi không hút thuốc nhưng sống cùng người hút, có cần chụp CT phổi không?",
     "Các hướng dẫn lớn chưa khuyên chụp thường quy. Nếu bạn có người thân ruột bị ung thư phổi hoặc hít khói thuốc nhiều năm, hãy hỏi bác sĩ hô hấp. Việc có ích ngay hôm nay là giữ nhà không khói thuốc và giúp người nhà bỏ thuốc."),
    ("Kết quả tầm soát bình thường thì yên tâm bao lâu?",
     "Đến lần tầm soát kế tiếp theo lịch, với điều kiện không có triệu chứng mới. Không xét nghiệm nào chính xác tuyệt đối, vì vậy nếu có dấu hiệu bất thường giữa hai lần, hãy đi khám ngay."),
]

# ================================================================ 4. NGUY CƠ TIM MẠCH
R_WHORISK = ref("Kaptoge S, Pennells L, De Bacquer D, et al. World Health Organization cardiovascular disease risk charts: revised models to estimate risk in 21 global regions. Lancet Glob Health. 2019;7(10):e1332–e1345.", doi="10.1016/S2214-109X(19)30318-3")
R_SCOREAP = ref("SCORE2 Asia-Pacific writing group. Risk prediction of cardiovascular disease in the Asia-Pacific region: the SCORE2 Asia-Pacific model. Eur Heart J. 2025;46(8):702–715.", doi="10.1093/eurheartj/ehae609")
R_CHORAY = ref("Hai T, Tai N, Kha N, et al. Reassessing Cardiovascular Risk Stratification in Vietnam: Insights from SCORE2 and the Original SCORE Model. Acta Inform Med. 2025;33(2):112–117.", doi="10.5455/aim.2025.33.112-117")
R_LIFE26 = ref("Sabouret P, Mafrica D, Giamundo DM, et al. The 2026 ACC/AHA Dyslipidemia Guideline: A Critical and Transatlantic Perspective on Personalized Lipid Management. Life. 2026;16(9):1470.", doi="10.3390/life16091470")
R_NG238 = nice("ng238", "Cardiovascular disease: risk assessment and reduction, including lipid modification")
R_USECG = ref("U.S. Preventive Services Task Force. Cardiovascular Disease Risk: Screening With Electrocardiography (2018).", url=USP + "cardiovascular-disease-risk-screening-with-electrocardiography")
R_USTL = ref("U.S. Preventive Services Task Force. Tobacco Smoking Cessation in Adults, Including Pregnant Persons: Interventions (2021).", url=USP + "tobacco-use-in-adults-and-pregnant-women-counseling-and-interventions")
R_WHOTL = ref("World Health Organization. Tobacco: Health benefits of smoking cessation, 25/2/2020.", url="https://www.who.int/news-room/questions-and-answers/item/tobacco-health-benefits-of-smoking-cessation")
R_MUOI = ref("Lan VTH, Quyen BTT, Duy PQ, et al. Trends in Salt Consumption and Reduction Practices in Vietnam During 2015–2021: Analyzing Urinary Sodium Levels Among 18–69 Aged Populations. Int J Public Health. 2025;70:1608065.", doi="10.3389/ijph.2025.1608065")
R_WHOVD = ref("World Health Organization. WHO guidelines on physical activity and sedentary behaviour. Geneva: WHO; 2020 (ISBN 978-92-4-001512-8).", url="https://www.who.int/publications/i/item/9789240015128")
R_AHA25 = ref("Jones DW, Ferdinand KC, Taler SJ, et al. 2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention, Detection, Evaluation and Management of High Blood Pressure in Adults. Circulation. 2025.", doi="10.1161/CIR.0000000000001356")

B4 = "".join([
    "<p>Nhồi máu cơ tim và đột quỵ thường đến bất ngờ, nhưng hiếm khi đến không lý do. Phía sau là những yếu tố tích lũy nhiều năm: huyết áp, mỡ máu, đường huyết, thuốc lá, vòng bụng. "
    "Từng thứ một có thể chỉ “hơi cao”, nhưng khi cộng lại thì nguy cơ tăng rõ.</p>",
    "<p>Tháng 7/2026, Bộ Y tế ban hành bảng đánh giá nguy cơ tim mạch dùng ngay tại trạm y tế, chỉ cần đếm yếu tố nguy cơ và đo huyết áp. Bài viết hướng dẫn bạn tự làm theo bảng đó trong khoảng 5 phút, "
    "so sánh với các công cụ quốc tế, rồi chỉ ra việc nào giúp giảm nguy cơ nhiều nhất.</p>",
    box("info", "Năm điều cần nhớ",
        ul([
            "<b>Đếm 9 yếu tố nguy cơ rồi đối chiếu với huyết áp</b>, bạn sẽ biết mình ở mức thấp, trung bình, cao hay rất cao.",
            "<b>Từ 3 yếu tố trở lên, hoặc có đái tháo đường</b>: nên đi khám dù huyết áp chỉ hơi cao.",
            "<b>Đã từng nhồi máu cơ tim, đột quỵ, bệnh mạch vành</b>: nguy cơ rất cao, không cần tính nữa mà cần điều trị đều.",
            "<b>Bỏ thuốc lá</b> là một trong những việc có lợi nhất: sau 1 năm, nguy cơ bệnh mạch vành còn khoảng một nửa so với người vẫn hút.",
            "<b>Không tự uống aspirin để phòng bệnh</b>, nhất là khi đã từ 60 tuổi.",
        ])),
    fig("tm-chin-yeu-to.svg", "Chín yếu tố nguy cơ tim mạch chính theo Bộ Y tế, mỗi yếu tố tính 1 điểm", "Chín yếu tố nguy cơ tim mạch theo Bộ Y tế 2026. " + GRAPHIC),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 1983 (7/2026)", "9 yếu tố nguy cơ, bảng nguy cơ, việc cần làm theo mức huyết áp, mục tiêu lối sống"],
        ["<b>Bộ Y tế</b>: Quyết định 3192 (2010), 3087 (2020)", "Đo huyết áp đúng cách; tiền đái tháo đường"],
        ["<b>Quốc tế</b>: WHO 2019; SCORE2 châu Á – Thái Bình Dương 2025; ACC/AHA 2026 (PREVENT); NICE (QRISK3)", "Các công cụ tính nguy cơ 10 năm, mục tiêu mỡ máu"],
        ["<b>Quốc tế</b>: USPSTF 2018–2022; WHO", "Aspirin, điện tim, lợi ích khi bỏ thuốc lá, vận động"],
        ["<b>Số liệu Việt Nam</b>: điều tra STEPS 2021; nghiên cứu tại TP.HCM 2025", "Mức độ phổ biến của tăng huyết áp, thuốc lá, ăn mặn"],
    ]),

    h2(1, "nguy-co-la-gi", "“Nguy cơ tim mạch” nghĩa là gì?"),
    "<p>Là khả năng một người bị nhồi máu cơ tim, đột quỵ hoặc tử vong vì bệnh tim mạch trong một khoảng thời gian, thường là 10 năm tới. "
    "Nguy cơ 10% nghĩa là: trong 100 người có các chỉ số giống bạn, khoảng 10 người sẽ gặp biến cố trong 10 năm. Không ai biết trước đó là ai, nhưng làm giảm các yếu tố nguy cơ thì con số này giảm theo.</p>",
    "<p>Biết nguy cơ giúp trả lời hai câu hỏi thường gặp: “Huyết áp hoặc mỡ máu của tôi như vậy đã cần uống thuốc chưa?” và “Nên thay đổi điều gì trước?”.</p>",
    "<p>Ở Việt Nam, điều tra năm 2021 cho thấy cứ 4 người lớn thì khoảng 1 người tăng huyết áp (26,4%), và gần một nửa nam giới còn hút thuốc (48%).</p>",

    h2(2, "tu-tinh", "Tự tính theo bảng của Bộ Y tế: ba bước"),
    h3("buoc-1", "Bước 1. Đếm yếu tố nguy cơ (mỗi dòng 1 điểm)"),
    table(["", "Yếu tố", "Tính 1 điểm khi"], [
        ["1", "<b>Tuổi</b>", "Nam trên 55 tuổi, nữ trên 65 tuổi"],
        ["2", "<b>Thuốc lá, thuốc lào</b>", "Đang hút"],
        ["3", "<b>Rượu bia</b>", "Trên 2 đơn vị mỗi ngày ở nam, trên 1 đơn vị ở nữ (1 đơn vị là 1 lon bia khoảng 360 ml, 1 ly vang 150 ml hoặc 1 chén rượu mạnh 30 ml)"],
        ["4", "<b>Ít vận động</b>", "Dưới 30 phút mỗi ngày"],
        ["5", "<b>Ăn mặn hoặc ít rau quả</b>", "Hay ăn mặn, hoặc dưới 400 g rau và trái cây mỗi ngày (khoảng 2 bát con)"],
        ["6", "<b>Béo bụng hoặc thừa cân</b>", "Vòng eo trên 90 cm ở nam, trên 80 cm ở nữ; hoặc BMI trên 23"],
        ["7", "<b>Đái tháo đường</b>", "Đường huyết lúc đói trên 7,0 mmol/L hoặc đang điều trị"],
        ["8", "<b>Rối loạn mỡ máu</b>", "Đã được chẩn đoán hoặc đang điều trị"],
        ["9", "<b>Gia đình có bệnh tim mạch sớm</b>", "Cha hoặc anh em trai mắc trước 55 tuổi; mẹ hoặc chị em gái mắc trước 65 tuổi"],
    ]),
    h3("buoc-2", "Bước 2. Đo huyết áp đúng cách"),
    f"<p>Ngồi nghỉ 5–10 phút, không uống cà phê, rượu bia và không hút thuốc trong 2 giờ trước đó. Ngồi tựa lưng, tay để ngang tim, không nói chuyện. Đo ít nhất 2 lần cách nhau 1–2 phút rồi lấy trung bình. "
    f"Xem hình hướng dẫn trong bài {lk(THA, 'Tăng huyết áp')}.</p>",
    h3("buoc-3", "Bước 3. Tra bảng"),
    fig("tm-bang-nguy-co.svg", "Bảng nguy cơ tim mạch của Bộ Y tế năm 2026 theo số yếu tố nguy cơ và mức huyết áp", "Bảng nguy cơ tim mạch của Bộ Y tế (Quyết định 1983, 7/2026). " + GRAPHIC),
    table(["Bạn có", "120–129 và 80–84", "130–139 và 85–89", "140–159 hoặc 90–99", "160–179 hoặc 100–109", "Từ 180 hoặc từ 110"], [
        ["Không yếu tố nào", "–", "–", "Thấp", "Trung bình", "Cao"],
        ["1–2 yếu tố", "Thấp", "Thấp", "Trung bình", "Trung bình", "Rất cao"],
        ["Từ 3 yếu tố, hoặc đái tháo đường", "Trung bình", "Cao", "Cao", "Cao", "Rất cao"],
        ["Đã có bệnh tim mạch", "Rất cao", "Rất cao", "Rất cao", "Rất cao", "Rất cao"],
    ]),
    "<p>Hai số huyết áp rơi vào hai cột khác nhau thì lấy cột cao hơn. Bảng gốc bắt đầu từ mức 120/80; nếu huyết áp thấp hơn, hãy xem cột đầu tiên.</p>",
    h3("vi-du", "Hai ví dụ minh họa"),
    ul([
        "<b>Nam 58 tuổi, hút thuốc, vòng eo 94 cm, huyết áp 134/86.</b> Có 3 yếu tố (tuổi, thuốc lá, béo bụng), tra bảng được nguy cơ <b>cao</b>. Nếu bỏ thuốc và giảm vòng bụng, chỉ còn 1 yếu tố, bảng cho kết quả <b>thấp</b>.",
        "<b>Nữ 50 tuổi, đang điều trị đái tháo đường, huyết áp 126/82.</b> Huyết áp không cao nhưng vì có đái tháo đường nên nguy cơ đã ở mức <b>trung bình</b>.",
    ]),

    h2(3, "cong-cu-khac", "Các công cụ khác bác sĩ có thể dùng"),
    table(["Công cụ", "Dành cho ai?", "Điểm cần biết"], [
        ["<b>Bảng của WHO</b> (2019)", "40–74 tuổi", "Có bản không cần thử máu, dùng BMI thay cho mỡ máu"],
        ["<b>SCORE2 châu Á – Thái Bình Dương</b> (2025)", "40–69 tuổi, chưa có bệnh tim mạch và đái tháo đường", "Hiệu chỉnh riêng cho châu Á. Cùng chỉ số như nhau, nam 50 tuổi có nguy cơ từ 7% đến 14% tùy nước"],
        ["<b>PREVENT</b> (Hoa Kỳ)", "30–79 tuổi", "Tính cả 10 năm và 30 năm, có thêm chức năng thận. Dưới 3% là thấp, từ 10% là cao"],
        ["<b>QRISK3</b> (Anh)", "25–84 tuổi", "Đề nghị dùng statin khi từ 10% trở lên"],
    ]),
    "<p><b>Đừng so con số phần trăm của công cụ này với ngưỡng của công cụ kia</b>, vì mỗi công cụ được xây dựng từ dân số khác nhau và tính những biến cố khác nhau. Hãy hỏi bác sĩ đang dùng thang nào.</p>",
    "<p>Một nghiên cứu trên 317 người 40–69 tuổi, bề ngoài khỏe mạnh, đi khám sức khỏe tại TP.HCM (2025) cho thấy theo thang SCORE2, hơn một nửa thuộc nhóm nguy cơ cao hoặc rất cao. “Không có triệu chứng” không có nghĩa là không có nguy cơ.</p>",
    h3("them-gi", "Có cần chụp mạch vành, điện tim, Lp(a) không?"),
    ul([
        "<b>Lp(a)</b>: Hoa Kỳ (2026) khuyên mỗi người lớn đo một lần trong đời. Lp(a) cao chủ yếu do gen và làm tăng nguy cơ.",
        "<b>Chụp CT đo vôi hóa mạch vành</b>: chỉ làm chọn lọc, khi bác sĩ và bạn còn phân vân có nên dùng thuốc. Không dùng để tầm soát đại trà.",
        "<b>Điện tim lúc nghỉ</b>: điện tim bình thường không loại trừ hẹp mạch vành. USPSTF khuyên không làm điện tim để tầm soát ở người nguy cơ thấp. Bộ Y tế làm điện tim từ 40 tuổi với mục đích tìm <b>rung nhĩ</b>, một nguyên nhân gây đột quỵ.",
    ]),

    h2(4, "huyet-ap", "Huyết áp: làm gì theo từng mức?"),
    table(["Huyết áp (mmHg)", "Theo Bộ Y tế 7/2026, nên làm gì?"], [
        ["<b>Từ 180/110, kèm</b> đau ngực, khó thở, lú lẫn, yếu liệt", "Cấp cứu: gọi 115"],
        ["<b>Từ 180/110</b>, không triệu chứng", "Đi khám ngay trong ngày"],
        ["<b>140–179 hoặc 90–109</b>", "Nghỉ yên 30 phút rồi đo lại; vẫn cao thì đi khám để xác định. Có choáng, mệt, chóng mặt thì đi khám ngay"],
        ["<b>130–139 hoặc 85–89</b>, có nguy cơ cao, đái tháo đường, bệnh thận hoặc bệnh tim mạch", "Đi khám"],
        ["<b>130–139 hoặc 85–89</b>, nguy cơ thấp hoặc trung bình", "Thay đổi lối sống tích cực 3–6 tháng, đo lại mỗi 3 tháng"],
    ]),
    f"<p>Bộ Y tế chẩn đoán tăng huyết áp từ <b>140/90</b>; Hội Tim mạch Hoa Kỳ (2025) dùng mốc sớm hơn là <b>130/80</b>. Trên website này, {CONGCU} dùng thang của Hoa Kỳ. "
    f"Mốc cấp cứu cũng khác nhau: Hoa Kỳ dùng 180/120, còn bài này theo mốc 180/110 của Bộ Y tế. "
    f"Dù theo mốc nào, huyết áp càng gần bình thường thì tim, não và thận càng được bảo vệ. Chi tiết ở bài {lk(THA, 'Tăng huyết áp')}.</p>",
    "<p><b>Giảm muối</b> là việc đáng làm nhất về ăn uống. Người Việt ăn trung bình khoảng <b>8 g muối mỗi ngày</b> (2021), trong khi Bộ Y tế khuyên dưới 5 g, tức chừng một thìa cà phê gạt. Muối đến nhiều từ nước mắm, nước tương và gia vị nêm, chấm: "
    "hãy pha loãng nước chấm, nêm ít lại và bớt chan nước dùng.</p>",

    h2(5, "mo-mau", "Mỡ máu: con số “tốt” tùy vào nguy cơ của bạn"),
    "<p>Cùng một mức LDL (mỡ máu “xấu”), người này chỉ cần ăn uống lại, người kia cần uống thuốc. Mục tiêu theo hướng dẫn Hoa Kỳ 2026:</p>",
    table(["Bạn thuộc nhóm", "Mục tiêu LDL"], [
        ["Nguy cơ ranh giới hoặc trung bình", "Dưới 2,6 mmol/L (100 mg/dL)"],
        ["Nguy cơ cao, chưa có bệnh tim mạch", "Dưới 1,8 mmol/L (70 mg/dL)"],
        ["Đã có bệnh tim mạch do xơ vữa", "Dưới 1,8 mmol/L"],
        ["Đã có bệnh tim mạch và nguy cơ rất cao", "Dưới 1,4 mmol/L (55 mg/dL)"],
    ]),
    f"<p>Statin là thuốc hàng đầu khi cần dùng thuốc. Đừng tự ngưng khi thấy chỉ số đã đẹp, vì chỉ số đẹp là <b>nhờ</b> thuốc. Chi tiết ở bài {lk(MAU, 'Rối loạn mỡ máu')}.</p>",

    h2(6, "duong-huyet", "Đường huyết: chặn từ giai đoạn tiền đái tháo đường"),
    f"<p>Đái tháo đường làm hại mạch máu lớn lẫn nhỏ, nên bảng của Bộ Y tế xếp ngang với có từ 3 yếu tố nguy cơ. Nếu đường huyết lúc đói ở mức 5,6–6,9 mmol/L (tiền đái tháo đường), Bộ Y tế khuyên: giảm <b>3–7% cân nặng</b> nếu thừa cân, đi bộ nhanh ít nhất 30 phút mỗi ngày, 5 ngày mỗi tuần, "
    f"giữ vòng eo dưới 90 cm ở nam và 80 cm ở nữ. Với người nặng 70 kg, 3–7% là khoảng 2–5 kg. Xem bài {lk(DTD, 'Đái tháo đường type 2')}.</p>",

    h2(7, "thuoc-la", "Bỏ thuốc lá: lợi ích đến nhanh hơn bạn nghĩ"),
    fig("tm-bo-thuoc.svg", "Các mốc cơ thể hồi phục sau khi bỏ thuốc lá theo WHO, từ 20 phút đến 15 năm", "Cơ thể hồi phục ra sao sau khi bỏ thuốc lá (WHO). " + GRAPHIC),
    table(["Sau khi bỏ thuốc", "Cơ thể thay đổi ra sao?"], [
        ["20 phút", "Nhịp tim và huyết áp giảm"],
        ["12 giờ", "Khí độc CO trong máu về bình thường"],
        ["2–12 tuần", "Tuần hoàn và chức năng phổi tốt lên"],
        ["1–9 tháng", "Bớt ho, bớt khó thở"],
        ["1 năm", "Nguy cơ bệnh mạch vành còn khoảng một nửa so với người vẫn hút"],
        ["5–15 năm", "Nguy cơ đột quỵ về như người không hút"],
        ["10 năm", "Nguy cơ ung thư phổi còn khoảng một nửa"],
        ["15 năm", "Nguy cơ bệnh mạch vành về như người không hút"],
    ]),
    "<p>Bỏ thuốc ở tuổi nào cũng có lợi: so với người tiếp tục hút, bỏ ở khoảng 30 tuổi được thêm gần 10 năm sống, 40 tuổi được 9 năm, 50 tuổi được 6 năm, 60 tuổi vẫn được 3 năm. Người đã bị nhồi máu cơ tim mà bỏ thuốc thì giảm một nửa nguy cơ tái phát.</p>",
    h3("cach-bo-thuoc", "Bắt đầu thế nào?"),
    ul([
        "<b>Chọn một ngày</b> trong vòng 30 ngày tới và nói với gia đình.",
        "<b>Ghi lại</b> lúc nào bạn thèm thuốc nhất: sau bữa ăn, khi uống cà phê, khi căng thẳng. Chuẩn bị việc thay thế cho từng lúc đó.",
        "<b>Nếu hút điếu đầu tiên trong 30 phút sau khi thức dậy</b>, bạn có thể đã lệ thuộc nicotin. Hãy hỏi bác sĩ về thuốc hỗ trợ; tư vấn kết hợp với thuốc giúp tăng khả năng bỏ được.",
        "<b>Không dùng thuốc lá điện tử để cai</b>: USPSTF cho rằng chưa đủ bằng chứng và khuyên chọn cách đã được chứng minh.",
        "<b>Hút lại không phải là thất bại.</b> Nhiều người phải thử vài lần mới bỏ được hẳn.",
    ]),

    h2(8, "loi-song", "Vận động, ăn uống, cân nặng, rượu bia"),
    table(["Việc cần làm", "Mục tiêu theo Bộ Y tế", "Cách bắt đầu"], [
        ["<b>Vận động</b>", "Ít nhất 150 phút mức vừa hoặc 75 phút mức nặng mỗi tuần", "Đi bộ nhanh 30 phút, 5 ngày mỗi tuần; có thể chia thành từng lần 10–15 phút"],
        ["<b>Rau và trái cây</b>", "Ít nhất 400 g mỗi ngày", "Chia ra khoảng 240–320 g rau và 160–240 g trái cây; thêm một đĩa rau vào mỗi bữa chính"],
        ["<b>Muối</b>", "Dưới 5 g mỗi ngày", "Nếm trước khi thêm; bớt nước chấm"],
        ["<b>Cân nặng</b>", "BMI 18,5–22,9; vòng eo dưới 90 cm (nam), 80 cm (nữ)", "Giảm từ từ, không nhịn ăn kéo dài, không dùng sản phẩm giảm cân không rõ nguồn gốc"],
        ["<b>Rượu bia</b>", "Tốt nhất là không uống", "Đặt ngày không rượu; không ép nhau uống"],
    ]),
    "<p>WHO khuyên người cao tuổi tập thêm bài giữ thăng bằng và sức cơ để phòng té ngã. Nếu bạn đã có bệnh tim, hãy hỏi bác sĩ trước khi tập nặng.</p>",

    h2(9, "aspirin", "Có nên uống aspirin mỗi ngày để phòng bệnh?"),
    "<p>Nhiều người tự mua aspirin liều thấp uống “cho loãng máu”. Hướng dẫn hiện nay thận trọng hơn trước vì aspirin có thể gây <b>chảy máu dạ dày và chảy máu não</b>:</p>",
    ul([
        "<b>Từ 60 tuổi, chưa có bệnh tim mạch</b>: USPSTF (2022) khuyên <b>không bắt đầu</b> uống để phòng bệnh.",
        "<b>40–59 tuổi, nguy cơ 10 năm từ 10%</b>: lợi ích nhỏ, chỉ dùng khi bác sĩ đánh giá là phù hợp.",
        "<b>Đã nhồi máu cơ tim, đặt stent, đột quỵ do tắc mạch</b>: aspirin là thuốc điều trị. <b>Không tự ngưng</b>.",
        "<b>Đang uống mà không rõ vì sao</b>: đừng ngưng đột ngột, hãy hỏi bác sĩ ở lần khám gần nhất.",
    ]),

    h2(10, "ke-hoach", "Kế hoạch 3 tháng cho người có nguy cơ trung bình hoặc cao"),
    table(["Thời gian", "Việc nên làm"], [
        ["<b>Tuần 1</b>", "Đo huyết áp tại nhà sáng và tối, ghi lại. Đo vòng eo, cân nặng. Hẹn khám và thử đường huyết, mỡ máu, chức năng thận"],
        ["<b>Tuần 2–4</b>", "Chọn ngày bỏ thuốc lá. Đi bộ 30 phút mỗi ngày. Giảm một nửa lượng nước chấm"],
        ["<b>Tháng 2</b>", "Uống thuốc đều nếu đã được kê. Thêm rau mỗi bữa, bớt rượu bia. Hỏi bác sĩ khi có tác dụng phụ, đừng tự ngưng"],
        ["<b>Tháng 3</b>", "Đo lại huyết áp, cân nặng, vòng eo và đếm lại yếu tố nguy cơ. Mang sổ ghi đến bác sĩ để chỉnh kế hoạch"],
    ]),
    f"<p>Lần khám đó nên mang theo gì và hỏi gì, xem bài {k(K6, 'Chuẩn bị đi khám')}.</p>",
    box("danger", "Gọi 115 ngay khi có một trong các dấu hiệu sau",
        ul([
            "Đau, tức, nặng ngực; lan ra tay, hàm hoặc lưng; kèm vã mồ hôi, khó thở.",
            "Đột ngột méo miệng, yếu tay chân, nói khó, mất thăng bằng hoặc nhìn mờ, dù chỉ vài phút rồi hết.",
            "Huyết áp từ 180/110 kèm đau ngực, khó thở, lú lẫn hoặc yếu liệt.",
            "Ngất, khó thở dữ dội.",
        ]) + f"<p>Không tự lái xe, không tự uống thuốc hạ áp nhanh. Xem {lk(DOTQUY, 'dấu hiệu đột quỵ BE-FAST')} và {NGUYHIEM}.</p>"),
])
F4 = [
    ("Tôi mới 35 tuổi, có cần tính nguy cơ tim mạch không?",
     "Bạn vẫn nên đếm 9 yếu tố nguy cơ và đo huyết áp. Các công cụ tính phần trăm thường dùng từ 40 tuổi, riêng PREVENT dùng được từ 30 tuổi và có thêm nguy cơ 30 năm. Ở tuổi này, bỏ thuốc lá, giữ vòng eo và ăn nhạt mang lại lợi ích lâu dài nhất."),
    ("Huyết áp 135/85 đã phải uống thuốc chưa?",
     "Tùy nguy cơ. Theo Bộ Y tế, nếu nguy cơ thấp hoặc trung bình và không có bệnh kèm, hãy thay đổi lối sống tích cực trong 3–6 tháng và đo lại mỗi 3 tháng. Nếu có đái tháo đường, bệnh thận, bệnh tim mạch hoặc nguy cơ cao thì nên đi khám để bác sĩ quyết định."),
    ("Điện tim bình thường thì tim có khỏe không?",
     "Chưa chắc. Điện tim lúc nghỉ có thể hoàn toàn bình thường ở người bị hẹp mạch vành. Nếu bạn đau ngực khi gắng sức, hãy nói rõ với bác sĩ để được làm thêm thăm dò phù hợp."),
    ("Người gầy có cần lo bệnh tim mạch không?",
     "Có. Hướng dẫn của Bộ Y tế nhắc tránh quan niệm “người gầy không cần lo bệnh chuyển hóa”. Người gầy vẫn có thể hút thuốc, tăng huyết áp, mỡ máu cao do gen hoặc béo bụng."),
    ("Bỏ thuốc lá ở tuổi 60 có muộn không?",
     "Không. Theo WHO, bỏ thuốc ở khoảng 60 tuổi vẫn được thêm khoảng 3 năm sống so với người tiếp tục hút. Lợi ích về nhịp tim, huyết áp bắt đầu ngay trong ngày đầu tiên."),
    ("Bao lâu nên tính lại nguy cơ?",
     "Mỗi lần khám sức khỏe định kỳ hằng năm, và sau khoảng 3 tháng thay đổi lối sống hoặc điều trị. Hãy tính lại sớm hơn nếu bạn mới phát hiện đái tháo đường, tăng huyết áp hoặc có người thân bị nhồi máu cơ tim, đột quỵ khi còn trẻ."),
    ("Dầu cá, tỏi đen hay nấm có thay được thuốc không?",
     "Không. Hướng dẫn mỡ máu Hoa Kỳ 2026 không khuyến cáo dùng thực phẩm bổ sung để hạ LDL hoặc triglycerid. Nếu đang dùng, hãy báo cho bác sĩ vì có thể tương tác với thuốc."),
]

# ================================================================ 5. VẮC XIN CHO NGƯỜI LỚN
HYHDP = "https://hoiyhocduphong.vn/"
IRIS = "https://iris.who.int/server/api/core/bitstreams/"
R_LICH26 = ref("Hội Y học dự phòng Việt Nam (chủ biên: Phan Trọng Lân, Trần Đắc Phu). Khuyến cáo lịch tiêm chủng cho mọi lứa tuổi ở Việt Nam, tái bản lần 3 có sửa chữa và bổ sung. Hà Nội: Nhà xuất bản Y học; 2026.", url=HYHDP + "wp-content/uploads/2026/01/Sach-Khuyen-cao-lich-tiem-chung-cho-moi-lua-tuoi-tai-ban-lan-3-2026.pdf")
R_HOICUM = ref("Hội Y học dự phòng Việt Nam. Lịch tiêm chủng vắc xin cúm.", url=HYHDP + "vac-xin-lich-tiem-chung-vac-xin-cum/")
R_WPC = ref("World Health Organization. Considerations for pneumococcal vaccination in older adults. Wkly Epidemiol Rec. 2021;96(23):217–228.", url=IRIS + "809bd3ad-0849-4a3e-8871-1c7baa90caa8/content")
R_WCUM = ref("World Health Organization. Vaccines against influenza: WHO position paper – May 2022. Wkly Epidemiol Rec. 2022;97(19):185–208.", url="https://www.who.int/publications/i/item/who-wer9719")
R_WZONA = ref("World Health Organization. WHO position paper on herpes zoster vaccines – July 2025. Wkly Epidemiol Rec. 2025;100(27/28):265–284.", url=IRIS + "265193ca-9091-42ec-bed6-b8aeb9c1b37b/content")
R_WCOVID = ref("World Health Organization. WHO position paper on COVID-19 vaccines – July 2026. Wkly Epidemiol Rec. 2026;101(30):134–151.", url=IRIS + "abc7e160-6cd7-4762-a492-40293d4fa7b1/content")
R_WSXH = ref("World Health Organization. WHO position paper on dengue vaccines – May 2024. Wkly Epidemiol Rec. 2024;99(18):203–224.", url="https://www.who.int/publications/i/item/who-wer-9918-203-224")
R_WHPV = ref("World Health Organization. Human papillomavirus vaccines: WHO position paper (2022 update). Wkly Epidemiol Rec. 2022;97(50):645–672.", url="https://www.who.int/publications/i/item/who-wer9750-645-672")
R_WVGB = ref("World Health Organization. Hepatitis B vaccines: WHO position paper – July 2017. Wkly Epidemiol Rec. 2017;92(27):369–392.", url="https://www.who.int/publications/i/item/who-wer9227")
R_WDAI = ref("World Health Organization. Rabies: fact sheet (cập nhật 17/9/2026).", url="https://www.who.int/news-room/fact-sheets/detail/rabies")
R_AAFP26 = ref("Savoy M, Wehr C. 2026–2027 Influenza, RSV, and SARS-CoV-2 Immunization Recommendations for Nonpregnant, Immunocompetent Adults and Health Care Personnel. Am Fam Physician. 2026;114(5) (đăng trực tuyến 16/10/2026).", url="https://www.aafp.org/assets/image/upload/v1792188721/aafp-2026-2027-immunization-recommendations.pdf")
R_ACIP25 = ref("Kobayashi M, Leidner AJ, Gierke R, et al. Expanded Recommendations for Use of Pneumococcal Conjugate Vaccines Among Adults Aged ≥50 Years: Recommendations of the Advisory Committee on Immunization Practices — United States, 2024. MMWR Morb Mortal Wkly Rep. 2025;74(1):1–8.", doi="10.15585/mmwr.mm7401a1")
R_ESC25 = ref("Heidecker B, Libby P, Vassiliou VS, et al. Vaccination as a new form of cardiovascular prevention: a European Society of Cardiology clinical consensus statement. Eur Heart J. 2025;46(36):3518–3531.", doi="10.1093/eurheartj/ehaf384")

B5 = "".join([
    "<p>Nhiều người nghĩ tiêm vắc xin là chuyện của trẻ nhỏ. Nhưng miễn dịch giảm dần theo năm tháng, và những bệnh như cúm, viêm phổi do phế cầu, zona lại thường nặng hơn ở người lớn tuổi và người có bệnh nền.</p>",
    "<p>Bài viết trả lời hai câu hỏi: <b>tôi nên tiêm gì</b> và <b>tiêm khi nào</b>. Nội dung dựa trên sách khuyến cáo lịch tiêm chủng năm 2026 của Hội Y học dự phòng Việt Nam và các hướng dẫn của Bộ Y tế, "
    "sau đó so sánh với Tổ chức Y tế Thế giới (WHO) và Hoa Kỳ. Bài dành cho người lớn không mang thai.</p>",
    box("info", "Năm điều cần nhớ",
        ul([
            "<b>Cúm: mỗi năm một mũi</b> cho mọi người lớn, tốt nhất trước mùa cúm, khoảng tháng 9–10.",
            "<b>Viêm gan B: thử máu trước rồi mới tiêm.</b> Nếu chưa nhiễm và chưa có miễn dịch thì tiêm đủ 3 mũi.",
            "<b>Từ 50 tuổi</b>, hỏi về vắc xin zona. <b>Từ 60 tuổi</b>, hoặc sớm hơn nếu có bệnh nền, hỏi thêm phế cầu và RSV.",
            "<b>Uốn ván, bạch hầu, ho gà: nhắc lại mỗi 10 năm.</b> Vi khuẩn uốn ván có trong đất, bụi và phân, lây qua vết thương.",
            "<b>Tiêm xong, ở lại ít nhất 30 phút</b> và theo dõi tại nhà ít nhất 24 giờ.",
        ])),
    fig("vx-theo-tuoi.svg", "Bảng vắc xin nên tiêm cho người lớn theo ba nhóm tuổi 19–49, 50–59 và từ 60 tuổi", "Vắc xin cho người lớn theo độ tuổi. " + GRAPHIC),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Hội Y học dự phòng Việt Nam</b>: Khuyến cáo lịch tiêm chủng cho mọi lứa tuổi (tái bản lần 3, 2026)", "Khung chính của bài: loại vắc xin và lịch tiêm theo tuổi, theo bệnh nền"],
        ["<b>Bộ Y tế</b>: Thông tư 13 (2026)", "Khám trước khi tiêm, theo dõi sau khi tiêm"],
        ["<b>Bộ Y tế</b>: Quyết định 1983, 1740, 3848 (2026), 2388 và 3792 (2024)", "Vắc xin phòng biến chứng tim mạch và ung thư; viêm gan B; sốt xuất huyết; bệnh thận mạn; HPV"],
        ["<b>WHO</b>: viêm gan B 2017, cúm và HPV 2022, sốt xuất huyết 2024, zona 2025, COVID-19 2026", "So sánh độ tuổi và nhóm ưu tiên"],
        ["<b>Hoa Kỳ</b>: Viện Hàn lâm Bác sĩ Gia đình (AAFP) 2026–2027; Ủy ban Tư vấn Tiêm chủng (ACIP) 2025", "Cúm, RSV, COVID-19; phế cầu"],
        ["<b>Châu Âu</b>: Hội Tim mạch châu Âu (ESC) 2025", "Vắc xin và bệnh tim mạch"],
    ]),

    h2(1, "vi-sao", "Vì sao người lớn vẫn cần tiêm?"),
    ul([
        "<b>Miễn dịch giảm dần theo thời gian.</b> Những mũi tiêm lúc nhỏ không bảo vệ suốt đời.",
        "<b>Nhiều người chưa từng được tiêm đủ</b>, và nhiều vắc xin chỉ mới có những năm gần đây.",
        "<b>Tuổi cao và bệnh nền làm bệnh nặng hơn.</b> Cúm, phế cầu và RSV có thể gây viêm phổi, làm nặng thêm suy tim và bệnh phổi tắc nghẽn.",
        "<b>Bảo vệ người trong nhà.</b> Người lớn là nguồn lây bệnh cho trẻ nhỏ.",
    ]),
    "<p>Tháng 7/2026, Bộ Y tế đưa tiêm chủng vào hướng dẫn phòng bệnh không lây nhiễm: vắc xin <b>viêm gan B và HPV</b> để phòng ung thư; vắc xin <b>cúm, phế cầu, zona, RSV</b> để phòng đợt cấp và biến chứng của bệnh tim mạch như nhồi máu cơ tim, đột quỵ và bệnh phổi tắc nghẽn mạn tính. "
    "Hội Tim mạch châu Âu (2025) cũng ghi nhận vắc xin cúm giúp giảm các biến cố tim mạch lớn.</p>",

    h2(2, "theo-tuoi", "Nên tiêm gì theo độ tuổi?"),
    "<p>Bảng này dành cho người <b>chưa tiêm đủ</b>. Nếu bạn có bệnh nền, xem thêm phần 4.</p>",
    table(["Vắc xin", "19–49 tuổi", "50–59 tuổi", "Từ 60 tuổi"], [
        ["<b>Cúm</b>", "Mỗi năm 1 mũi", "Mỗi năm 1 mũi", "Mỗi năm 1 mũi, có thể chọn loại liều cao"],
        ["<b>Uốn ván, bạch hầu, ho gà</b>", "1 mũi, rồi nhắc mỗi 10 năm. Chưa từng tiêm: 3 mũi (0, 1, 6 tháng)", "Như bên", "Như bên"],
        ["<b>Viêm gan B</b>", "3 mũi (0, 1, 6 tháng) nếu thử máu thấy cần", "Như bên", "Như bên"],
        ["<b>Zona</b>", "2 mũi, chỉ khi có nguy cơ cao", "2 mũi, cách 2–6 tháng", "2 mũi, cách 2–6 tháng"],
        ["<b>Phế cầu</b>", "Khi có bệnh nền", "Khi có bệnh nền", "1 mũi; loại vắc xin tùy lần tiêm trước"],
        ["<b>RSV</b>", "Không tiêm thường quy", "1 mũi nếu có bệnh nền", "1 mũi"],
        ["<b>Sốt xuất huyết</b>", "2 mũi, cách 3 tháng", "2 mũi, cách 3 tháng", "2 mũi, cách 3 tháng; nên bàn với bác sĩ trước (phần 3)"],
        ["<b>HPV</b>", "3 mũi (0, 2, 6 tháng), đến 45 tuổi", "Không", "Không"],
        ["<b>Sởi, quai bị, rubella</b>", "2 mũi, cách 1 tháng", "2 mũi, cách 1 tháng", "2 mũi, cách 1 tháng"],
        ["<b>Thủy đậu</b>", "2 mũi, cách 1 tháng, nếu chưa mắc", "Khi có nguy cơ", "Khi có nguy cơ"],
    ]),
    "<p>Viêm gan A, não mô cầu, viêm não Nhật Bản, thương hàn, sốt vàng: hãy hỏi thêm nếu nơi ở, công việc hoặc chuyến đi sắp tới có nguy cơ.</p>",
    "<p><b>Chi phí:</b> chương trình tiêm miễn phí của Nhà nước dành cho trẻ em và phụ nữ có thai. Người lớn phần lớn tiêm theo hình thức tự nguyện và tự chi trả. "
    "Hãy gọi trước cho cơ sở tiêm chủng để hỏi loại vắc xin đang có và giá.</p>",

    h2(3, "tung-loai", "Từng loại vắc xin: điều cần biết"),
    h3("cum", "Cúm: mỗi năm một mũi"),
    ul([
        "<b>Vì sao phải tiêm lại?</b> Vi rút cúm thay đổi liên tục nên vắc xin được cập nhật hằng năm.",
        "<b>Khi nào?</b> Khoảng tháng 9–10, vì cơ thể cần chừng 2 tuần để tạo đủ kháng thể. Lỡ thời điểm này vẫn nên tiêm, do cúm ở nước ta lưu hành quanh năm.",
        "<b>Loại nào?</b> Người từ 60 tuổi có thể chọn loại liều cao. Nếu không có, hãy tiêm loại thường, đừng chờ.",
        "<b>Dị ứng trứng?</b> Hãy báo trước. Sách của Hội Y học dự phòng xếp dị ứng trứng vào chống chỉ định. WHO và Hoa Kỳ thì cho phép tiêm; WHO khuyên theo dõi ít nhất 15 phút tại nơi có thể cấp cứu.",
    ]),
    f"<p>Cách nhận biết và điều trị cúm có trong bài {lk(CUM, 'Cúm mùa')}.</p>",
    h3("phe-cau", "Phế cầu: phòng viêm phổi, nhiễm trùng máu và viêm màng não"),
    "<p>Phế cầu là vi khuẩn hay gây viêm phổi nặng ở người từ 50 tuổi và người có bệnh mạn tính. Vắc xin có hai họ: loại cộng hợp (PCV13, PCV15, PCV20) và loại polysaccharide (PPSV23). Con số là số típ vi khuẩn mà vắc xin phòng được.</p>",
    table(["Bạn đã từng tiêm", "Nên làm gì tiếp?"], [
        ["Chưa tiêm lần nào, hoặc không nhớ", "Một mũi PCV20 là đủ. Hoặc PCV15 trước, sau đó PPSV23: thường cách ít nhất 1 năm, sớm nhất là 8 tuần nếu suy giảm miễn dịch"],
        ["Chỉ PCV13 hoặc chỉ PPSV23", "Một mũi PCV20, cách mũi trước ít nhất 1 năm"],
        ["Cả PCV13 và PPSV23", "Hỏi bác sĩ về một mũi PCV20, cách mũi cuối ít nhất 5 năm"],
    ]),
    f"<p>Người khỏe mạnh không cần tiêm nhắc PPSV23 thường quy. Xem thêm bài {lk(VPHOI, 'Viêm phổi mắc phải cộng đồng')}.</p>",
    h3("zona", "Zona (giời leo): hai mũi từ 50 tuổi"),
    "<p>Ai từng mắc thủy đậu đều có thể bị zona, vì vi rút nằm yên trong hạch thần kinh rồi hoạt động lại. Theo WHO, khoảng <b>1 trong 3 người</b> sẽ mắc trong đời; trong số người sống đến 85 tuổi, khoảng một nửa từng bị. "
    "Khoảng 5–30% người bệnh bị đau dai dẳng sau zona, có khi kéo dài nhiều tháng đến nhiều năm.</p>",
    ul([
        "<b>Lịch tiêm</b>: 2 mũi, cách 2–6 tháng. Người suy giảm miễn dịch có thể tiêm mũi hai sau 1–2 tháng.",
        "<b>Mũi hai rất quan trọng.</b> Nếu trễ hẹn, kể cả hơn một năm, vẫn nên tiêm tiếp và không cần làm lại từ đầu.",
        "<b>Hiệu quả</b>: một nghiên cứu theo dõi trong thực tế cho thấy giảm khoảng 70% số ca mắc ở người từ 50 tuổi, và khoảng 64% ở người có bệnh làm suy giảm miễn dịch. Miễn dịch còn duy trì đến 11 năm sau tiêm.",
        "<b>Đã từng bị zona vẫn nên tiêm</b>, sau khi qua giai đoạn cấp. Không cần xét nghiệm xem từng mắc thủy đậu hay chưa.",
        "<b>Phản ứng hay gặp</b>: đau chỗ tiêm (khoảng 8 trên 10 người), mệt, sốt, đau cơ; thường hết sau 1–3 ngày. Nên chọn ngày hôm sau không phải làm việc nặng.",
    ]),
    h3("viem-gan-b", "Viêm gan B: thử máu trước khi tiêm"),
    "<p>Khoảng 9,4% người từ 18 tuổi ở nước ta đang nhiễm viêm gan B và phần lớn không biết. Vì vậy cần xét nghiệm trước để không bỏ sót người cần điều trị:</p>",
    table(["Kết quả xét nghiệm", "Việc cần làm"], [
        ["<b>HBsAg dương tính</b>", "Đang nhiễm: không tiêm, đi khám chuyên khoa gan"],
        ["HBsAg âm tính, <b>anti-HBc dương tính</b>", "Đã từng nhiễm: không cần tiêm. Báo bác sĩ trước khi hóa trị hoặc dùng thuốc ức chế miễn dịch"],
        ["Chỉ <b>anti-HBs từ 10 mIU/mL</b>", "Đã có miễn dịch. Nếu trước đây tiêm chưa đủ mũi thì hoàn tất"],
        ["<b>Cả ba đều âm tính</b>", "Tiêm 3 mũi (0, 1, 6 tháng). Nếu có điều kiện, thử lại anti-HBs sau mũi cuối 1–2 tháng"],
    ]),
    ul([
        "<b>Đừng để muộn.</b> Theo WHO, tỉ lệ tạo được miễn dịch từ 90% trở lên khi tiêm trước 50 tuổi, và giảm còn khoảng 80% ở tuổi 60. Nếu tiêm đủ mà không đáp ứng, có thể tiêm thêm một đợt 3 mũi.",
        "<b>Người đái tháo đường</b> là nhóm được nhấn mạnh nên tiêm. Hãy nói rõ bệnh nền, vì nhãn của một loại vắc xin ghi chống chỉ định ở người bệnh tim, thận, gan và đái tháo đường; khi đó cần chọn loại khác.",
        f"<b>Vợ chồng, người sống cùng nhà với người nhiễm</b> nên xét nghiệm và tiêm. Cách đọc ba xét nghiệm có trong bài {k(K2, 'Đọc kết quả xét nghiệm máu, nước tiểu', '#viem-gan')}.",
    ]),
    h3("uon-van", "Uốn ván, bạch hầu, ho gà: nhắc lại mỗi 10 năm"),
    "<p>Trong các lần nhắc, nên có ít nhất một mũi có thêm thành phần ho gà (Tdap). Khi bị thương, hãy rửa sạch vết thương và đi khám ngay trong ngày. Việc tiêm tùy vào mũi gần nhất:</p>",
    ul([
        "<b>Đã tiêm đủ, mũi cuối cách đây 5–10 năm</b>: vết thương sạch và nhỏ thì không cần tiêm; vết lớn hoặc bẩn cần thêm một mũi.",
        "<b>Mũi cuối trên 10 năm, tiêm chưa đủ hoặc không nhớ</b>: cần tiêm một mũi. Với vết lớn hoặc bẩn, bác sĩ có thể tiêm thêm huyết thanh (globulin) kháng uốn ván.",
    ]),
    h3("rsv", "RSV: vi rút hợp bào hô hấp"),
    "<p>RSV không chỉ gây bệnh ở trẻ nhỏ. Ở người lớn tuổi hoặc người có bệnh tim, phổi, đái tháo đường, bệnh thận, béo phì, vi rút này có thể gây viêm phổi và làm nặng thêm suy tim, bệnh phổi tắc nghẽn. "
    "Vắc xin tiêm <b>một mũi</b> từ 60 tuổi, hoặc từ 50 tuổi nếu có bệnh nền. Hiện chưa có khuyến cáo tiêm nhắc lại. "
    "Hội chứng Guillain-Barré (yếu liệt do viêm dây thần kinh) là biến cố rất hiếm: ước tính tăng thêm khoảng 18 ca trên 1 triệu liều với một loại vắc xin RSV. Nếu bạn từng mắc hội chứng này, hãy báo trước khi tiêm.</p>",
    h3("sot-xuat-huyet", "Sốt xuất huyết"),
    ul([
        "<b>Lịch tiêm</b>: 2 mũi, cách 3 tháng. Không cần thử máu xem đã từng mắc hay chưa. Lần mắc thứ hai thường dễ nặng hơn, nên người đã từng mắc cũng cần phòng bệnh.",
        "<b>Đây là vắc xin sống</b>, nên không dùng cho người suy giảm miễn dịch, đang uống corticoid liều cao, đang mang thai hoặc cho con bú.",
        "<b>Từ 60 tuổi, hãy bàn kỹ với bác sĩ.</b> Bộ Y tế (12/2026) ghi nhận nhóm tuổi này có tỉ lệ nhập viện và tử vong do sốt xuất huyết cao hơn 3–5 lần. Tuy nhiên WHO (2024) tạm giới hạn đến 60 tuổi, chờ thêm dữ liệu về hiệu quả và an toàn.",
        "<b>Tiêm rồi vẫn phải diệt muỗi</b>, lăng quăng và ngủ màn.",
    ]),
    h3("hpv", "HPV: cho cả nam và nữ, đến 45 tuổi"),
    "<p>Vắc xin phòng các bệnh do HPV như ung thư cổ tử cung, ung thư hậu môn, mụn cóc sinh dục. Hiệu quả cao nhất khi tiêm trước lần quan hệ tình dục đầu tiên; càng lớn tuổi lợi ích càng giảm. "
    "Từ 15 đến 45 tuổi cần 3 mũi (0, 2, 6 tháng).</p>",
    ul([
        "<b>Chọn loại nào?</b> Loại 4 týp dùng cho nữ đến 26 tuổi. Loại 9 týp dùng cho cả nam và nữ đến 45 tuổi, phòng được các týp gây trên 90% ung thư cổ tử cung. Bộ Y tế (2024) nhận định các loại phòng ung thư cổ tử cung tốt tương đương nhau.",
        "<b>Bảo vệ được bao lâu?</b> Loại 4 týp đã được theo dõi 14 năm và vẫn còn hiệu quả.",
        "<b>Không tiêm khi đang mang thai.</b>",
        f"<b>Tiêm rồi vẫn phải tầm soát ung thư cổ tử cung</b>, vì vắc xin chỉ phòng, không chữa được nhiễm HPV đã có. Xem bài {k(K3, 'Tầm soát ung thư ở người lớn', '#co-tu-cung')}.",
    ]),
    h3("covid-19", "COVID-19: tình hình tại Việt Nam"),
    "<p>Theo sách của Hội Y học dự phòng (thông tin đến hết năm 2025), các vắc xin COVID-19 <b>hiện không còn được sử dụng tại Việt Nam</b> vì đã hết thời hạn cấp phép khẩn cấp. "
    "WHO (7/2026) vẫn khuyên nhóm nguy cơ cao nhất, như người từ 75–80 tuổi, người từ 60 tuổi có bệnh nền nặng và người suy giảm miễn dịch, tiêm ít nhất một liều mỗi năm. "
    "Nếu bạn thuộc nhóm này, hãy hỏi cơ sở tiêm chủng xem đã có vắc xin mới được cấp phép hay chưa.</p>",
    h3("dai", "Bị chó, mèo cắn hoặc cào: xử trí bệnh dại ngay"),
    "<p>Bệnh dại khi đã phát thì gần như chắc chắn tử vong, nhưng phòng được nếu xử trí sớm. <b>Rửa vết thương ngay bằng xà phòng dưới vòi nước ít nhất 15 phút</b>, rồi đến cơ sở tiêm chủng hoặc bệnh viện ngay trong ngày. "
    "Người chưa từng tiêm cần 5 mũi vào các ngày 0, 3, 7, 14, 28; vết thương nặng có thể cần thêm huyết thanh kháng dại. Sau khi bị cắn, <b>không có chống chỉ định</b> tiêm vắc xin dại, kể cả khi có bệnh nền hoặc đang mang thai.</p>",

    h2(4, "benh-nen", "Có bệnh nền thì ưu tiên gì?"),
    table(["Bạn có", "Nên ưu tiên", "Điều cần lưu ý"], [
        ["<b>Bệnh tim mạch, từng đột quỵ</b>", "Cúm mỗi năm, phế cầu, RSV (từ 50 tuổi), zona (từ 50 tuổi)", "Báo trước nếu đang dùng thuốc chống đông hoặc có bệnh dễ chảy máu"],
        ["<b>COPD, hen</b>", "Cúm mỗi năm, phế cầu, RSV (từ 50 tuổi), nhắc uốn ván – bạch hầu – ho gà", "Tiêm khi bệnh đang ổn định"],
        ["<b>Đái tháo đường</b>", "Cúm mỗi năm, phế cầu, viêm gan B, RSV (từ 50 tuổi), zona", "Hỏi loại vắc xin viêm gan B phù hợp"],
        ["<b>Bệnh thận mạn</b>", "Cúm mỗi năm; phế cầu và viêm gan B, nhất là khi eGFR dưới 30", "Bộ Y tế (2024): thử anti-HBs 1–2 tháng sau khi tiêm đủ, sau đó mỗi năm"],
        ["<b>Bệnh gan mạn</b>", "Cúm, phế cầu; viêm gan A và B nếu chưa có miễn dịch", "Thử máu trước khi tiêm viêm gan B"],
        ["<b>Sắp hóa trị, cắt lách, ghép tạng hoặc dùng thuốc ức chế miễn dịch</b>", "Phế cầu, cúm, zona, viêm gan B", "Nếu kịp, tiêm trước khi bắt đầu điều trị; riêng phế cầu trước ít nhất 2 tuần"],
    ]),
    "<p><b>Suy giảm miễn dịch thì không tiêm vắc xin sống</b>: sởi – quai bị – rubella, thủy đậu, sốt xuất huyết. Vắc xin bất hoạt vẫn tiêm được, nhưng cơ thể đáp ứng kém hơn. "
    "Trong thời gian hóa trị hoặc xạ trị, thường chỉ tiêm vắc xin cúm bất hoạt; vắc xin phế cầu nên chờ ít nhất 3 tháng sau khi kết thúc. Người dùng corticoid trên 14 ngày phải dừng thuốc ít nhất 1 tháng mới tiêm được vắc xin sống; <b>không tự ngưng thuốc</b>, hãy hỏi bác sĩ điều trị. "
    "Người sống cùng nhà cũng nên tiêm đủ, vì đó là một lớp bảo vệ cho người bệnh.</p>",
    f"<p>Mức eGFR được giải thích trong bài {lk(THAN, 'Bệnh thận mạn')}.</p>",

    h2(5, "so-sanh", "Việt Nam và quốc tế khác nhau ở đâu?"),
    table(["Vắc xin", "Việt Nam (Hội Y học dự phòng, Bộ Y tế)", "WHO", "Hoa Kỳ"], [
        ["<b>Cúm</b>", "Mọi người lớn, mỗi năm", "Ưu tiên nhân viên y tế, người có bệnh nền, người lớn tuổi, phụ nữ mang thai", "Mọi người từ 19 tuổi. Từ 65 tuổi ưu tiên loại tăng cường, nhưng không chờ nếu chưa có"],
        ["<b>Phế cầu</b>", "Từ 60 tuổi; mọi tuổi nếu có bệnh nền", "Các nước nên ưu tiên trẻ em trước (2021)", "Mọi người từ 50 tuổi; 19–49 tuổi nếu có bệnh nền"],
        ["<b>Zona</b>", "Từ 50 tuổi; từ 18 tuổi nếu nguy cơ cao", "Người lớn tuổi, ở những nước mà zona là vấn đề sức khỏe quan trọng", "–"],
        ["<b>RSV</b>", "Từ 60 tuổi; từ 50 tuổi nếu có bệnh nền", "–", "Từ 75 tuổi; 50–74 tuổi nếu có nguy cơ"],
        ["<b>Sốt xuất huyết</b>", "Từ 4 tuổi, không ghi giới hạn tuổi trên", "Trẻ 6–16 tuổi ở vùng dịch nặng; người có bệnh nền đến 60 tuổi", "–"],
        ["<b>HPV</b>", "Nữ và nam 9–45 tuổi (loại 9 týp)", "Trước hết là trẻ em gái 9–14 tuổi; phụ nữ từ 15 tuổi và nam giới khi có đủ nguồn lực", "–"],
        ["<b>COVID-19</b>", "Không còn sử dụng (thông tin đến hết 2025)", "Nhóm nguy cơ cao nhất: ít nhất 1 liều mỗi năm", "Mọi người từ 19 tuổi, mỗi năm; từ 65 tuổi 2 mũi"],
    ]),
    "<p>Dấu “–” nghĩa là bài chưa dùng nguồn của tổ chức đó cho mục này. Các mốc tuổi khác nhau vì mỗi nơi có loại vắc xin, chi phí và tình hình bệnh khác nhau. Khi ở Việt Nam, hãy theo khuyến cáo trong nước và tư vấn của bác sĩ khám trước tiêm.</p>",

    h2(6, "truoc-trong-sau", "Trước, trong và sau khi tiêm"),
    h3("truoc-tiem", "Trước khi tiêm: năm điều cần nói với bác sĩ"),
    ul([
        "Bạn đang mắc bệnh gì, có sốt hay đang điều trị đợt cấp không.",
        "Các thuốc đang uống, nhất là corticoid, thuốc ức chế miễn dịch, thuốc chống đông.",
        "Từng dị ứng thuốc, thức ăn hoặc phản ứng nặng với lần tiêm trước.",
        "Đang mang thai, có thể mang thai hoặc đang cho con bú.",
        "Đã tiêm những gì, khi nào. Mang theo sổ tiêm hoặc ảnh chụp.",
    ]),
    table(["Tình huống", "Có tiêm được không?"], [
        ["Cảm nhẹ không sốt, đang uống kháng sinh", "Thường vẫn tiêm được"],
        ["Bệnh mạn tính đang ổn định", "Tiêm được, và là nhóm nên tiêm"],
        ["Sốt từ 38°C, bệnh cấp tính, bệnh mạn tính đang nặng lên", "Hoãn, tiêm khi ổn định"],
        ["Từng phản vệ nặng với đúng loại vắc xin hoặc thành phần đó", "Không tiêm loại đó"],
    ]),
    h3("sau-tiem", "Sau khi tiêm: theo dõi những gì?"),
    fig("vx-sau-tiem.svg", "Các mốc theo dõi sau khi tiêm vắc xin: ở lại 30 phút, theo dõi tại nhà ít nhất 24 giờ, phản ứng nhẹ hết trong vài ngày đến một tuần", "Theo dõi sau khi tiêm vắc xin. " + GRAPHIC),
    ul([
        "<b>30 phút đầu</b>: ngồi lại tại điểm tiêm. Phản ứng dị ứng nặng rất hiếm nhưng có thể xảy ra nhanh và cần được xử trí ngay.",
        "<b>Ít nhất 24 giờ tiếp theo</b>: theo dõi tại nhà nhiệt độ, nhịp thở, tinh thần, chỗ tiêm. Người cao tuổi sống một mình nên có người đến ở cùng.",
        "<b>Phản ứng thường gặp</b>: sốt nhẹ dưới 38,5°C, đau hoặc sưng nhẹ chỗ tiêm, mệt; hết sau vài ngày đến một tuần. Uống nhiều nước, nghỉ ngơi, không đè và không đắp bất cứ thứ gì lên chỗ tiêm. Thuốc hạ sốt dùng theo hướng dẫn của nhân viên y tế.",
        "<b>Ghi lại</b> tên vắc xin, ngày tiêm, ngày hẹn. Xin giấy xác nhận hoặc kiểm tra trên hồ sơ điện tử.",
    ]),

    h2(7, "tinh-huong", "Nhiều mũi cùng lúc, lỡ hẹn, mất sổ: xử trí thế nào?"),
    table(["Tình huống", "Cách xử trí"], [
        ["<b>Tiêm nhiều loại trong một buổi</b>", "Được, ở các vị trí khác nhau. Cúm và phế cầu thường tiêm cùng buổi. Có thể mệt và đau cơ nhiều hơn một chút"],
        ["<b>Hai vắc xin sống</b>", "Tiêm cùng ngày, hoặc cách nhau ít nhất 4 tuần. Riêng vắc xin sốt xuất huyết: không tiêm cùng ngày với vắc xin sống khác, trừ sốt vàng"],
        ["<b>Lỡ hẹn mũi tiếp theo</b>", "Tiêm tiếp mũi còn thiếu, không cần làm lại từ đầu"],
        ["<b>Mất sổ, không nhớ đã tiêm gì</b>", "Không có giấy tờ thì coi như chưa tiêm. Riêng viêm gan B có thể thử máu để biết"],
        ["<b>Đã tiêm đủ mà vẫn mắc bệnh</b>", "Có thể xảy ra, vì không vắc xin nào bảo vệ 100% và mức bảo vệ khác nhau tùy loại. Hãy đi khám như bình thường"],
    ]),

    h2(8, "vi-du", "Ví dụ: kế hoạch cho một người 65 tuổi bị đái tháo đường"),
    "<p>Người này không nhớ đã tiêm gì trong 10 năm qua. Kế hoạch dưới đây chỉ để hình dung; bác sĩ khám trước tiêm sẽ điều chỉnh cho từng người.</p>",
    table(["Lần", "Thời điểm", "Việc nên làm"], [
        ["1", "Tháng đầu", "Khám, thử máu viêm gan B (ba xét nghiệm). Tiêm cúm và phế cầu"],
        ["2", "1 tháng sau", "Zona mũi 1; uốn ván – bạch hầu – ho gà; viêm gan B mũi 1 nếu cần"],
        ["3", "2 tháng sau", "RSV; viêm gan B mũi 2"],
        ["4", "3–7 tháng sau", "Zona mũi 2 (cách mũi 1 từ 2 đến 6 tháng)"],
        ["5", "7 tháng sau", "Viêm gan B mũi 3"],
        ["Mỗi năm", "Tháng 9–10", "Cúm, đồng thời xem lại sổ tiêm"],
    ]),
    f"<p>Hãy mang danh sách thuốc và sổ tiêm mỗi lần đi khám. Xem bài {k(K6, 'Chuẩn bị đi khám')}.</p>",
    box("danger", "Báo nhân viên y tế hoặc gọi 115 ngay nếu sau tiêm có",
        ul([
            "Nổi mày đay, ngứa khắp người, sưng mặt hoặc môi.",
            "Khó thở, thở rít, tức ngực.",
            "Đau bụng, nôn; choáng, lạnh tay chân hoặc ngất.",
            "Co giật, lơ mơ, gọi hỏi không đáp ứng, tím tái.",
        ]) + f"<p>Sốt trên 39°C hoặc phản ứng nặng dần sau khi về nhà: đến bệnh viện ngay, mang theo phiếu tiêm. Xem thêm {NGUYHIEM}.</p>"),
])
F5 = [
    ("Tôi không nhớ đã tiêm những gì, có phải tiêm lại hết không?",
     "Nếu không có sổ hoặc giấy tờ thì coi như chưa tiêm. Với viêm gan B, thử máu sẽ biết bạn đã có miễn dịch hay chưa. Các loại còn lại, bác sĩ khám trước tiêm sẽ chọn những mũi cần nhất theo tuổi và bệnh nền."),
    ("Đang cảm nhẹ hoặc đang uống kháng sinh có tiêm được không?",
     "Bệnh nhẹ, không sốt hoặc đang uống kháng sinh thường không phải lý do để hoãn. Hãy hoãn khi sốt từ 38°C hoặc đang mắc bệnh cấp tính nặng."),
    ("Đang uống thuốc huyết áp, thuốc tiểu đường có tiêm được không?",
     "Được, khi bệnh đang ổn định; đây là nhóm nên tiêm. Cứ uống thuốc như bình thường. Nếu bạn dùng thuốc chống đông hoặc có bệnh dễ chảy máu, hãy báo trước để nhân viên y tế chọn cách tiêm phù hợp."),
    ("Tôi đã bị zona rồi, có cần tiêm nữa không?",
     "Vẫn nên tiêm, vì zona có thể tái phát. Hãy đợi hết giai đoạn cấp, khi mụn nước đã lành, rồi hỏi bác sĩ về lịch 2 mũi."),
    ("Tôi 48 tuổi, tiêm HPV còn ích lợi không?",
     "Vắc xin HPV đang được dùng tại Việt Nam cho người đến 45 tuổi. Sau tuổi này, với phụ nữ, việc có ích nhất là tầm soát ung thư cổ tử cung đúng hẹn."),
    ("Tiêm cúm và phế cầu cùng một ngày có sao không?",
     "Không sao. Hai loại này thường được tiêm cùng buổi, ở hai vị trí khác nhau. Bạn có thể thấy mệt và đau cơ nhiều hơn một chút so với tiêm riêng."),
    ("Bố mẹ tôi trên 80 tuổi, còn nên tiêm không?",
     "Nên, vì tuổi càng cao, cúm, phế cầu và zona càng dễ gây biến chứng. Khuyến cáo trong nước không ghi giới hạn tuổi trên cho vắc xin cúm và phế cầu. Hãy đưa các cụ đến khám trước tiêm khi bệnh nền đang ổn định và theo dõi sát trong 24 giờ đầu."),
]

# ================================================================ 6. CHUẨN BỊ ĐI KHÁM
R_3805 = ref("Bộ Y tế. Hướng dẫn quy trình kỹ thuật Nội khoa, chuyên ngành Tiêu hóa, ban hành kèm theo Quyết định số 3805/QĐ-BYT ngày 25/9/2014.", url=KCB + "20210723/Huong-dan-QTKT-Tieu-Hoa.pdf")
R_25 = ref("Bộ Y tế. Hướng dẫn quy trình kỹ thuật Chẩn đoán hình ảnh và điện quang can thiệp, ban hành kèm theo Quyết định số 25/QĐ-BYT ngày 3/1/2013.", url=KCB + "20210723/Ch%E1%BA%A9n-%C4%91o%C3%A1n-h%C3%ACnh-%E1%BA%A3nh-v%C3%A0-%C4%91i%E1%BB%87n-quang-can-thi%E1%BB%87p-Radiologyl.pdf")
R_AUPR = ref("Lee L, Rankin W. Preparation for blood tests: what can go wrong before the sample reaches the lab. Aust Prescr. 2025;48(4):122–127.", doi="10.18773/austprescr.2025.034")
R_CRO = ref("Nikolac N, Šupak Smolčić V, Šimundić AM, Ćelap I. Croatian Society of Medical Biochemistry and Laboratory Medicine: national recommendations for venous blood sampling. Biochem Med (Zagreb). 2013;23(3):242–254.", doi="10.11613/BM.2013.031")
R_CROTG = ref("Bokulić A, Zec I, Marijančević D, et al. National recommendations of the Croatian society of medical biochemistry and laboratory medicine: Thyroid function tests from the laboratory point of view. Biochem Med (Zagreb). 2025;35(3):030505.", doi="10.11613/BM.2025.030505")
R_KACK = ref("Kackov S, Šimundić AM, Gatti-Drnić A. Are patients well informed about the fasting requirements for laboratory blood testing? Biochem Med (Zagreb). 2013;23(3):326–331.", doi="10.11613/BM.2013.040")
R_STONYS = ref("Stonys R, Vitkus D. Assessing Non-Laboratory Healthcare Professionals’ Attitude towards the Importance of Patient Preparation for Laboratory Tests. Healthcare. 2024;12(10):989.", doi="10.3390/healthcare12100989")
R_CAPHE = ref("Benozzi SF, Unger G, Campion A, et al. Coffee intake one hour prior to phlebotomy produces no clinically significant changes in routine biochemical test results. Biochem Med (Zagreb). 2023;33(2):020705.", doi="10.11613/BM.2023.020705")
R_NHIN4 = ref("Solé-Enrech G, Cano-Corres R, Escribano-Tembleque R, et al. Evaluation of the impact of reducing fasting hours on laboratory results in a mediterranean population. Biochem Med (Zagreb). 2025;35(2):020703.", doi="10.11613/BM.2025.020703")
R_FEEHD = ref("Aldasouqi S, Mora S, Bhalla G, et al. Fasting-Evoked En Route Hypoglycemia in Diabetes (FEEHD): An Overlooked Form of Hypoglycemia in Clinical Practice. Int J Endocrinol. 2018;2018:1528437.", doi="10.1155/2018/1528437")
R_5M = ref("World Health Organization. 5 moments for medication safety (WHO/HIS/SDS/2019.4). Geneva: WHO; 2019.", url="https://www.who.int/publications/i/item/WHO-HIS-SDS-2019.4")
R_CW = ref("Muscat DM, Chang EHF, Thompson R, et al. Evaluation of the Choosing Wisely Australia 5 Questions resource and a shared decision-making preparation video: protocol for an online experiment. BMJ Open. 2019;9(11):e033126.", doi="10.1136/bmjopen-2019-033126")
R_BROWN = ref("Brown RF, Butow PN, Dunn SM, Tattersall MHN. Promoting patient participation and shortening cancer consultations: a randomised trial. Br J Cancer. 2001;85(9):1273–1279.", doi="10.1054/bjoc.2001.2073")
R_TING = ref("Ting YY, Reid JL, Treloar E, et al. Do you have any questions? An analysis of question asking patterns in surgical outpatient consultations. ANZ J Surg. 2022;92(6):1388–1393.", doi="10.1111/ans.17642")

B6 = "".join([
    "<p>Nhiều buổi khám phải hẹn lại chỉ vì chuyện nhỏ: lỡ ăn sáng, quên đơn thuốc, không nhớ mình đã mổ năm nào. Trong một khảo sát ở Croatia, chỉ <b>6 trong 10 người</b> đến lấy máu đã chuẩn bị đúng, "
    "và hơn một nửa cho biết không được dặn phải chuẩn bị thế nào.</p>",
    "<p>Bài viết hướng dẫn từng việc: nhịn ăn, uống thuốc, giấy tờ, cách kể bệnh và những câu nên hỏi bác sĩ. Nội dung lấy tài liệu của Bộ Y tế làm khung rồi so sánh với quốc tế. "
    "Mỗi nơi khám có thể quy định khác nhau, nên <b>lời dặn của nơi bạn đặt lịch luôn được ưu tiên</b>.</p>",
    box("info", "Năm điều cần nhớ",
        ul([
            "<b>Nhịn ăn ít nhất 8 giờ</b> trước khi thử đường huyết lúc đói, nhưng <b>vẫn uống nước lọc</b>. Không phải xét nghiệm nào cũng cần nhịn.",
            "<b>Không tự ngưng thuốc.</b> Khi đặt lịch, hãy đọc tên từng thuốc và hỏi: sáng hôm đó uống như thường hay chờ lấy máu xong?",
            "<b>Đang tiêm insulin hoặc uống thuốc đái tháo đường</b>: hẹn lấy máu sớm, mang theo kẹo và bữa sáng để phòng hạ đường huyết.",
            "<b>Mang theo tất cả thuốc đang dùng</b>, kết quả cũ, giấy tờ và một người thân nếu được.",
            "<b>Viết sẵn ba câu muốn hỏi</b> và đưa bác sĩ xem ngay từ đầu buổi khám.",
        ])),
    fig("dk-chuan-bi.svg", "Bảng kiểm chuẩn bị đi khám: khi đặt lịch, tối hôm trước, sáng hôm khám và những thứ cần mang theo", "Bảng kiểm trước khi đi khám. " + GRAPHIC),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 1983 (7/2026)", "Điền phiếu từ hôm trước, nhịn ăn ít nhất 8 giờ trước khi khám sức khỏe"],
        ["<b>Bộ Y tế</b>: Quyết định 320 và 3805 (2014), 25 (2013)", "Chuẩn bị lấy máu; siêu âm bụng, nội soi; chụp có tiêm thuốc cản quang"],
        ["<b>Bộ Y tế</b>: Quyết định 3192 (2010), 2388 và 3792 (2024), 3898 (2025)", "Đo huyết áp; xét nghiệm thận; lấy mẫu cổ tử cung; khám và chụp vú"],
        ["<b>Bộ Y tế</b>: Thông tư 25 và Công văn 7311 (2026)", "Phiếu khám sức khỏe; dùng lại kết quả còn giá trị"],
        ["<b>Quốc tế</b>: Úc 2025; Croatia 2013 và 2025; châu Âu 2016; Hoa Kỳ (ADA 2027, ACC/AHA 2026)", "Thuốc và thực phẩm chức năng làm sai kết quả; mỡ máu; tuyến giáp; đường huyết"],
        ["<b>WHO</b>: 5 thời điểm an toàn thuốc (2019)", "Câu nên hỏi về thuốc"],
    ]),

    h2(1, "nhin-an", "Nhịn ăn: xét nghiệm nào cần, nhịn bao lâu?"),
    "<p>“Nhịn ăn” nghĩa là không ăn và không uống gì <b>ngoài nước lọc</b>. Cà phê, trà, sữa, nước ngọt, nước trái cây, kẹo và kẹo cao su đều không tính là nhịn. Sáng hôm đó cũng không hút thuốc lá.</p>",
    table(["Xét nghiệm, thủ thuật", "Có cần nhịn ăn?", "Ghi chú"], [
        ["<b>Đường huyết lúc đói</b>", "Có, ít nhất 8 giờ", "Ăn vào làm kết quả tăng, dễ báo động nhầm"],
        ["<b>HbA1c</b> (đường huyết trung bình 2–3 tháng)", "Không", "Bộ Y tế: lúc no hay đói đều được"],
        ["<b>Mỡ máu</b>", "Thường không", "Cần nhịn 8–12 giờ nếu lần trước triglycerid trên 4,5 mmol/L, hoặc nơi khám yêu cầu"],
        ["<b>Men gan, acid uric, canxi</b>", "Nên nhịn bữa sáng", "Theo tài liệu hóa sinh của Bộ Y tế (2014)"],
        ["<b>Công thức máu, creatinin, viêm gan B và C</b>", "Thường không bắt buộc", "Nếu lấy cùng lúc với đường huyết thì nhịn luôn. Trước khi thử creatinin, không ăn nhiều thịt trong 12 giờ"],
        ["<b>Nước tiểu</b>", "Không", "Tốt nhất là nước tiểu đầu buổi sáng"],
        ["<b>Siêu âm bụng</b>", "Có, 6 giờ", "Để xem rõ túi mật và đường mật. Có thể phải nhịn tiểu để xem bàng quang, tử cung, tuyến tiền liệt"],
        ["<b>Nội soi dạ dày</b>", "Có, ít nhất 6 giờ", "Nếu soi có thuốc an thần, theo lời dặn riêng của nơi soi"],
        ["<b>Nội soi đại tràng</b>", "Phải làm sạch ruột", f"Xem bài {lk(DTRANG, 'Tầm soát ung thư đại tràng')}"],
        ["<b>Chụp có tiêm thuốc cản quang</b>", "Có, thường 4 giờ", "Báo trước nếu có bệnh thận hoặc từng dị ứng (phần 4)"],
    ]),
    h3("nhin-dung", "Nhịn ăn sao cho đúng?"),
    ul([
        "<b>Tính giờ ngược lại.</b> Nếu lấy máu lúc 7 giờ sáng, chỉ cần ăn xong trước 22–23 giờ tối hôm trước. Bữa tối ăn như thường ngày, không cần kiêng khem đặc biệt.",
        "<b>Đừng nhịn quá 16 giờ.</b> Nhịn lâu không làm kết quả chính xác hơn mà còn có thể sai lệch.",
        "<b>Uống nước lọc đều.</b> Nhịn cả nước làm urê trong máu tăng, đồng thời khiến người lớn tuổi dễ tụt huyết áp và té ngã khi đứng dậy.",
        "<b>Không uống rượu bia</b> trong 24 giờ trước. Nếu thử mỡ máu, nên tránh rượu bia và tập nặng trong 48 giờ.",
        "<b>Đến sớm và ngồi nghỉ 15 phút</b> trước khi lấy máu.",
    ]),
    "<p><b>Lỡ ăn hoặc uống cà phê thì sao?</b> Hãy nói thật với nhân viên, đừng giấu. Nhiều xét nghiệm vẫn làm được, chỉ những mục cần đói mới phải hẹn lại. "
    "Một nghiên cứu nhỏ trên 27 người khỏe cho thấy một tách cà phê đen không đường uống trước đó 1 giờ gần như không làm đổi các xét nghiệm thường quy, nhưng các hướng dẫn vẫn khuyên không uống.</p>",

    h2(2, "thuoc-dang-uong", "Thuốc đang uống: uống như thường hay chờ?"),
    "<p>Đây là phần dễ sai nhất. Nguyên tắc chung: <b>không tự ngưng thuốc</b>, chỉ hỏi xem sáng hôm đó nên uống trước hay sau khi lấy máu.</p>",
    fig("dk-thuoc-sang.svg", "Ba nhóm thuốc sáng hôm lấy máu: thường uống như mọi ngày, thường chờ lấy máu xong và cần báo trước; hỏi lại nơi khám", "Thuốc buổi sáng hôm lấy máu. " + GRAPHIC),
    table(["Thuốc", "Sáng hôm lấy máu", "Vì sao?"], [
        ["<b>Thuốc huyết áp, thuốc tim</b>", "Thuốc huyết áp: vẫn uống đúng giờ với nước lọc, trừ khi bác sĩ dặn khác. Thuốc tim: thường cũng vậy, hãy xác nhận khi đặt lịch", "Bỏ liều có thể làm huyết áp tăng trở lại"],
        ["<b>Thuốc đái tháo đường</b> (viên uống, insulin tiêm trước bữa ăn)", "Chờ lấy máu xong, ăn sáng rồi mới dùng. Hỏi bác sĩ về liều insulin tối hôm trước", "Dùng thuốc mà không ăn dễ gây hạ đường huyết. Người đang tiêm insulin không tự bỏ mũi"],
        ["<b>Warfarin, acenocoumarol</b>, khi thử INR", "Lấy máu trước, uống liều trong ngày sau", "Để kết quả phản ánh đúng liều đang dùng"],
        ["<b>Levothyroxine</b>, khi thử tuyến giáp", "Lấy máu trước, uống sau", "Vừa uống xong, hormon trong máu cao tạm thời"],
        ["<b>Thuốc cần đo nồng độ trong máu</b> (một số thuốc động kinh, thuốc tim, thuốc chống thải ghép)", "Lấy máu ngay trước liều kế tiếp. Ghi rõ giờ uống liều gần nhất", "Kết quả chỉ có nghĩa khi biết giờ uống"],
        ["<b>Viên sắt</b>, khi thử sắt trong máu", "Báo nếu đã uống trong 10 ngày qua", "Sắt trong máu tăng giả"],
    ]),
    h3("biotin", "Viên “đẹp tóc, móng” và thuốc bổ"),
    f"<p><b>Biotin</b> (vitamin B7) có trong nhiều viên uống cho tóc, móng và có thể làm sai xét nghiệm tuyến giáp, troponin (dùng để tìm nhồi máu cơ tim) cùng một số xét nghiệm khác. "
    f"Hội Tuyến giáp Hoa Kỳ khuyên ngưng 2–3 ngày trước khi lấy máu; một tài liệu của Úc (2025) khuyên ít nhất một tuần. Cách an toàn là ngưng một tuần nếu kịp, còn nếu phải cấp cứu thì báo ngay cho nhân viên y tế. Xem thêm bài {lk(GIAP, 'Bệnh tuyến giáp')}.</p>",
    h3("thuoc-nam", "Thuốc nam, thuốc bắc, thực phẩm chức năng"),
    "<p>Nhiều người không kể vì ngại bị rầy, hoặc nghĩ đó không phải là thuốc. Hãy mang cả gói hoặc hộp theo. Một số sản phẩm bị trộn lén corticoid hoặc thuốc kháng viêm giảm đau mà không ghi trên nhãn, "
    "vừa có hại vừa làm sai kết quả. Bác sĩ cần biết để chẩn đoán đúng, không phải để trách bạn.</p>",
    h3("thuoc-truoc-thu-thuat", "Trước nội soi, sinh thiết, nhổ răng"),
    "<p>Nếu đang uống <b>thuốc chống đông hoặc thuốc chống kết tập tiểu cầu</b> (như aspirin, clopidogrel), hãy báo từ lúc đặt lịch. Chỉ bác sĩ điều trị mới quyết định có tạm ngưng hay không, vì tự ngưng có thể gây đột quỵ hoặc tắc stent.</p>",

    h2(3, "ha-duong-huyet", "Người đái tháo đường: đề phòng hạ đường huyết khi nhịn ăn"),
    "<p>Trong một khảo sát tại Hoa Kỳ, trong 12 tháng có <b>khoảng 1 trong 5 người</b> đang dùng insulin hoặc thuốc kích thích tụy tiết insulin từng bị hạ đường huyết trong lúc nhịn ăn để đi xét nghiệm. "
    "Nguy hiểm nhất là khi việc này xảy ra lúc đang chạy xe đến nơi khám. Bạn có thể tránh được:</p>",
    ul([
        "<b>Hỏi xem có thật sự cần nhịn không.</b> HbA1c không cần nhịn, mỡ máu thường cũng không.",
        "<b>Hẹn giờ lấy máu sớm nhất</b> trong buổi sáng và hỏi trước về liều thuốc tối hôm trước, sáng hôm sau.",
        "<b>Mang theo</b> máy đo đường huyết, kẹo hoặc nước đường, bữa sáng và thuốc. Ăn ngay khi lấy máu xong.",
        "<b>Nhờ người chở</b>, nhất là khi bạn từng bị hạ đường huyết.",
        "<b>Nếu run tay, vã mồ hôi, đói cồn cào, chóng mặt hoặc đo dưới 3,9 mmol/L (70 mg/dL)</b>: dừng nhịn ngay, ăn hoặc uống 15–20 g đường, ví dụ nửa ly nước ngọt có đường. Đo lại sau 15 phút. Xét nghiệm lúc đói có thể hẹn hôm khác.",
    ]),
    f"<p>Cách xử trí đầy đủ có trong bài {lk(DTD, 'Đái tháo đường type 2')}.</p>",

    h2(4, "tung-viec", "Chuẩn bị theo từng loại kiểm tra"),
    ul([
        "<b>Đo huyết áp</b>: trong 2 giờ trước không uống cà phê, rượu bia, không hút thuốc. Đi vệ sinh, ngồi nghỉ 5–10 phút, mặc áo có tay áo rộng, dễ xắn lên.",
        f"<b>Nước tiểu</b>: rửa sạch, bỏ phần nước tiểu đầu rồi hứng phần giữa dòng. Nên tránh ngày hành kinh. Xem bài {k(K2, 'Đọc kết quả xét nghiệm máu, nước tiểu')}.",
        f"<b>PSA</b> (tuyến tiền liệt): tránh xuất tinh và đạp xe đường dài trong 48 giờ trước; hoãn lại nếu đang nhiễm trùng tiểu. Xem {k(K3, 'phần tuyến tiền liệt', '#tien-liet-tuyen')} trước khi quyết định làm.",
        "<b>Khám và chụp X-quang vú</b>: hẹn trong tuần đầu sau khi sạch kinh, lúc vú bớt căng đau. Tháo vòng cổ, khuyên tai. Báo nếu có đặt túi ngực, đang dùng thuốc nội tiết hoặc có người thân bị ung thư vú; mang theo kết quả lần trước.",
        f"<b>Tầm soát ung thư cổ tử cung</b> (Bộ Y tế, 2024): chọn ngày đã sạch kinh. Trong 24 giờ trước, không quan hệ tình dục, không thụt rửa, không đặt thuốc hay bôi gel vào âm đạo. Đang viêm hoặc đang chữa bệnh phụ khoa thì hẹn lại, sau khi chữa xong ít nhất 7 ngày. "
        f"Riêng ra máu bất thường thì đi khám ngay, không chờ. Xem {k(K3, 'phần cổ tử cung', '#co-tu-cung')}.",
        "<b>X-quang, chụp cắt lớp (CT)</b>: phụ nữ báo ngay nếu có thể đang mang thai.",
        "<b>Tiêm thuốc cản quang</b>: báo trước nếu có bệnh thận, đái tháo đường (nhất là đang uống metformin), hen, hoặc từng dị ứng với thuốc cản quang. Bác sĩ có thể cần thử creatinin trước.",
        f"<b>Tiêm vắc xin</b>: mang sổ tiêm; hoãn nếu đang sốt. Xem bài {k(K5, 'Vắc xin cho người lớn và người cao tuổi')}.",
        "<b>Từng ngất hoặc sợ kim</b>: nói với nhân viên trước khi lấy máu để được nằm. Lấy xong, giữ băng ép ít nhất 15 phút.",
    ]),

    h2(5, "mang-theo", "Mang theo những gì?"),
    ul([
        "<b>Giấy tờ</b>: căn cước hoặc VNeID, thẻ bảo hiểm y tế, giấy hẹn hoặc giấy chuyển tuyến.",
        "<b>Kết quả cũ</b>: giấy ra viện, xét nghiệm, phim và đĩa. Theo Bộ Y tế, kết quả còn giá trị thì không phải làm lại, nên mang theo vừa đỡ tốn tiền vừa giúp bác sĩ so sánh.",
        "<b>Tất cả thuốc đang dùng, bỏ chung vào một túi</b>: thuốc kê đơn, thuốc tự mua, thuốc xịt, thuốc nhỏ mắt, thuốc nam, thực phẩm chức năng. Mang cả vỏ hộp để bác sĩ thấy tên và hàm lượng.",
        "<b>Sổ ghi huyết áp, đường huyết</b> đo ở nhà, và sổ tiêm chủng.",
        "<b>Kính, máy trợ thính</b> nếu thường dùng, nhất là với ông bà.",
        "<b>Một người thân.</b> Một nghiên cứu tại Úc quay phim 182 buổi khám ngoại khoa cho thấy: khi có người đi cùng, người bệnh ung thư hỏi được nhiều câu hơn. Người thân còn giúp kể thêm và nhớ lời dặn.",
    ]),
    h3("phieu-mot-trang", "Phiếu tóm tắt một trang"),
    "<p>Hãy chép lại bảng này vào giấy hoặc điện thoại và cập nhật mỗi khi có thay đổi. Phiếu khám sức khỏe của Bộ Y tế cũng hỏi những điều này.</p>",
    table(["Mục", "Ví dụ cách ghi"], [
        ["<b>Bệnh đang có</b>", "Tăng huyết áp từ 2018, đái tháo đường từ 2022"],
        ["<b>Thuốc đang dùng</b>", "Chép tên và hàm lượng ghi trên hộp; uống mấy viên, vào giờ nào; bắt đầu từ khi nào"],
        ["<b>Dị ứng</b>", "Nổi mề đay khi uống kháng sinh (ghi rõ tên thuốc, năm xảy ra)"],
        ["<b>Đã mổ, đã nằm viện</b>", "Mổ ruột thừa 1998; nằm viện vì viêm phổi 2024"],
        ["<b>Người thân ruột</b>", "Cha bị nhồi máu cơ tim lúc 52 tuổi; chị gái bị ung thư vú lúc 45 tuổi"],
        ["<b>Thói quen</b>", "Hút 10 điếu mỗi ngày, 20 năm; uống bia 2 lần mỗi tuần"],
        ["<b>Số đo ở nhà</b>", "Huyết áp 7 ngày gần nhất, sáng và tối"],
        ["<b>Điều lo nhất</b>", "Viết một câu"],
    ]),
    "<p>Tuổi mắc bệnh của người thân rất quan trọng: cha hoặc anh em trai bị nhồi máu cơ tim trước 55 tuổi, mẹ hoặc chị em gái trước 65 tuổi có thể khiến bạn cần kiểm tra sớm hơn.</p>",

    h2(6, "ke-benh", "Kể bệnh trong một phút"),
    "<p>Nói điều khiến bạn đi khám ngay ở câu đầu tiên, rồi trả lời lần lượt:</p>",
    table(["Câu hỏi", "Gợi ý"], [
        ["<b>Từ khi nào?</b>", "Bắt đầu đột ngột hay từ từ; liên tục hay từng cơn; đang nặng lên hay giảm"],
        ["<b>Ở đâu?</b>", "Chỉ tay vào chỗ đó; có lan đi đâu không"],
        ["<b>Kiểu gì, mức nào?</b>", "Nhói, tức, rát, âm ỉ; từ 0 đến 10 thì mấy điểm; có làm mất ngủ hoặc phải nghỉ việc không"],
        ["<b>Khi nào nặng hơn, khi nào đỡ?</b>", "Sau ăn, khi leo cầu thang, khi nằm, khi hít sâu"],
        ["<b>Có gì đi kèm?</b>", "Sốt, sụt cân, nôn, ra máu, khó thở, tê yếu"],
        ["<b>Đã làm gì?</b>", "Thuốc đã uống, đỡ hay không; đã khám ở đâu, kết luận thế nào"],
    ]),
    "<p><b>Ví dụ:</b> “Tôi đau vùng trên rốn 3 tuần nay, âm ỉ, thường sau bữa ăn khoảng một giờ, đêm có khi thức giấc. Tôi không nôn, phân bình thường, nhưng sụt 2 kg. "
    "Tôi tự mua thuốc giảm acid uống 5 ngày, đỡ ít. Cha tôi từng bị ung thư dạ dày. Tôi lo nhất là mình cũng bị như vậy.”</p>",
    "<p>Hãy nói thật, kể cả những điều khó nói: rượu, thuốc lá, bỏ thuốc giữa chừng, chuyện tình dục, tiểu són, buồn chán. Bác sĩ có trách nhiệm giữ kín. "
    "Nếu triệu chứng lúc có lúc không, như nổi ban hoặc co giật, hãy chụp ảnh hoặc quay video.</p>",

    h2(7, "nen-hoi-gi", "Nên hỏi bác sĩ những gì?"),
    "<p>Trong một thử nghiệm với 318 người bệnh ung thư, người được phát sẵn danh sách câu hỏi đã hỏi nhiều hơn về diễn biến của bệnh. Khi bác sĩ cùng xem danh sách đó, buổi khám lại <b>ngắn hơn</b>, người bệnh <b>bớt lo và nhớ tốt hơn</b>. "
    "Vì vậy hãy đưa tờ giấy ra ngay từ đầu, đừng đợi đến lúc đứng dậy.</p>",
    h3("hoi-ve-benh", "Về bệnh"),
    ul([
        "Bác sĩ nghĩ tôi bị gì? Còn khả năng nào khác không?",
        "Bệnh này thường diễn biến ra sao? Dấu hiệu nào thì tôi phải quay lại ngay?",
        "Tôi nên ăn uống, vận động, làm việc thế nào? Người nhà có cần đi kiểm tra không?",
    ]),
    h3("hoi-ve-xet-nghiem", "Về xét nghiệm, thủ thuật: năm câu của chương trình “Lựa chọn khôn ngoan”"),
    "<ol><li>Tôi có thật sự cần làm việc này không?</li><li>Có những nguy cơ gì?</li><li>Có cách nào đơn giản hơn, an toàn hơn không?</li>"
    "<li>Nếu không làm gì thì sao?</li><li>Chi phí bao nhiêu, bảo hiểm trả phần nào?</li></ol>",
    h3("hoi-ve-thuoc", "Về thuốc: theo năm thời điểm của WHO"),
    table(["Khi", "Câu nên hỏi"], [
        ["<b>Bắt đầu thuốc mới</b>", "Thuốc này tên gì, để làm gì? Có tác dụng phụ nào cần chú ý? Có cách điều trị nào khác không?"],
        ["<b>Uống hằng ngày</b>", "Uống lúc nào, trước hay sau ăn? Kiêng gì? Quên một liều thì làm sao?"],
        ["<b>Thêm một thuốc nữa</b>", "Có thật sự cần thêm không? Có tương tác với những thuốc tôi đang dùng không?"],
        ["<b>Rà soát định kỳ</b>", "Thuốc nào không còn cần nữa? Bao lâu thì xem lại toa một lần?"],
        ["<b>Dừng thuốc</b>", "Khi nào thì dừng? Thuốc nào không được ngưng đột ngột? Thuốc thừa hoặc hết hạn thì xử lý thế nào?"],
    ]),

    h2(8, "sau-khi-kham", "Trước khi ra về và những ngày sau"),
    ul([
        "<b>Nhắc lại bằng lời của mình</b>: “Tôi hiểu là cần uống thuốc này buổi sáng, hai tuần sau thử máu lại, đúng không ạ?”. Nếu sai, bác sĩ sẽ chỉnh ngay.",
        "<b>Hỏi rõ ai báo kết quả, bao lâu, bằng cách nào.</b> Không nhận được tin không có nghĩa là kết quả bình thường.",
        "<b>Xin bản in kết quả, đơn thuốc</b> và xem đã có trên Sổ sức khỏe điện tử (VNeID) chưa. Cất chung vào một túi hồ sơ.",
        "<b>Cập nhật danh sách thuốc</b>: gạch bỏ thuốc đã ngưng để tránh uống trùng.",
        "<b>Ghi lịch tái khám</b> vào điện thoại. Nếu thuốc gây khó chịu, hãy gọi hỏi, đừng tự bỏ.",
        f"<b>Có kết quả lạ?</b> Xem bài {k(K2, 'Đọc kết quả xét nghiệm máu, nước tiểu')} để biết chỉ số nào có thể chờ, chỉ số nào cần khám sớm.",
    ]),

    h2(9, "bang-kiem", "Bảng kiểm theo thời gian"),
    table(["Khi nào", "Việc cần làm"], [
        ["<b>Khi đặt lịch</b>", "Hỏi: cần nhịn ăn, nhịn tiểu không? Thuốc nào chờ lấy máu xong mới uống? Mang giấy tờ gì? Nếu có đái tháo đường, xin giờ sớm nhất"],
        ["<b>Một tuần trước</b>", "Ngưng viên có biotin. Gom kết quả cũ, viết danh sách thuốc. Đổi ngày nếu trùng kỳ kinh (nước tiểu, cổ tử cung, vú)"],
        ["<b>Hai ngày trước</b>", "Không rượu bia, không tập nặng. Viết ba câu muốn hỏi. Có lấy mẫu cổ tử cung: 24 giờ trước không quan hệ tình dục, không thụt rửa, không đặt thuốc"],
        ["<b>Tối hôm trước</b>", "Điền phiếu khám. Ăn tối như thường, ghi giờ ăn xong. Xếp sẵn túi thuốc, giấy tờ, kết quả cũ, kẹo và bữa sáng"],
        ["<b>Sáng hôm khám</b>", "Uống nước lọc. Uống thuốc theo lời dặn. Mặc áo dễ xắn tay. Đến sớm để ngồi nghỉ 15 phút"],
        ["<b>Sau khi lấy máu</b>", "Giữ băng ép ít nhất 15 phút. Ăn sáng, rồi dùng thuốc đái tháo đường và các thuốc đã hoãn"],
        ["<b>Trước khi ra về</b>", "Nhắc lại lời dặn, hỏi ngày có kết quả, ngày tái khám và dấu hiệu phải quay lại ngay"],
    ]),

    h2(10, "so-sanh", "Bộ Y tế và quốc tế khác nhau ở đâu?"),
    table(["Câu hỏi", "Bộ Y tế Việt Nam", "Quốc tế"], [
        ["<b>Nhịn ăn bao lâu?</b>", "Ít nhất 8 giờ trước buổi khám sức khỏe (2026). Một số xét nghiệm 10–12 giờ (2014)", "Hoa Kỳ (ADA): ít nhất 8 giờ cho đường huyết. Úc (2025): 10–12 giờ, không quá 16 giờ"],
        ["<b>Mỡ máu có phải nhịn?</b>", "Tài liệu 2014: nhịn bữa sáng, vì ăn vào làm triglycerid tăng", "Châu Âu (2016), Hoa Kỳ (2026): thường không cần, chỉ làm lại lúc đói khi triglycerid cao"],
        ["<b>Thuốc tuyến giáp</b>", "Chưa thấy quy định riêng", "Croatia (2025): uống sau khi lấy máu"],
        ["<b>Biotin</b>", "Chưa thấy quy định riêng", "Hội Tuyến giáp Hoa Kỳ: ngưng 2–3 ngày. Úc (2025): ít nhất 1 tuần"],
    ]),
    "<p>Một nghiên cứu nhỏ tại Tây Ban Nha (2025) trên 30 người tình nguyện cho thấy nhịn 4–6 giờ cũng cho kết quả đủ tin cậy với nhiều xét nghiệm. Số người còn ít, nên trước mắt hãy theo mốc 8 giờ của Bộ Y tế.</p>",

    box("danger", "Đừng nhịn ăn chờ xét nghiệm, đừng đợi đến lịch hẹn nếu có các dấu hiệu này",
        "<p><strong>Gọi 115 ngay:</strong></p>"
        + ul([
            "Đau ngực, khó thở; méo miệng, yếu liệt tay chân, nói khó; co giật, ngất.",
            "Đang dùng insulin hoặc thuốc đái tháo đường mà lơ mơ, gọi không tỉnh. <b>Không đổ nước đường vào miệng</b> người không tỉnh, vì dễ sặc.",
            "Nôn ra máu, đi ngoài phân đen kèm choáng váng.",
        ])
        + "<p><strong>Đi khám trong ngày:</strong> sốt cao kèm rét run, đau bụng tăng dần, đau đầu dữ dội khác mọi lần, đột ngột nhìn mờ.</p>"
        + f"<p>Xem thêm {NGUYHIEM}.</p>"),
])
F6 = [
    ("Nhịn ăn để thử máu thì có được uống nước không?",
     "Có. Nước lọc không làm sai kết quả, và bạn nên uống như bình thường. Nhịn cả nước có thể làm urê tăng, khó lấy máu và dễ choáng. Chỉ tránh cà phê, trà, sữa, nước ngọt và rượu bia."),
    ("Sáng đi thử máu có uống thuốc huyết áp không?",
     "Có. Bạn vẫn uống đúng giờ với nước lọc, trừ khi bác sĩ dặn khác. Riêng thuốc đái tháo đường thường chờ lấy máu và ăn sáng xong mới dùng, để tránh hạ đường huyết."),
    ("Lỡ ăn sáng rồi thì có phải về không?",
     "Chưa chắc. Hãy báo giờ ăn và món đã ăn. HbA1c, công thức máu, viêm gan B và C, nước tiểu và phần lớn các xét nghiệm mỡ máu vẫn làm được. Đường huyết lúc đói và siêu âm túi mật có thể phải hẹn lại."),
    ("Đang có kinh nguyệt có nên đi khám sức khỏe không?",
     "Vẫn đi được, nhưng nên báo trước. Nước tiểu có thể lẫn máu, xét nghiệm cổ tử cung nên dời sang ngày khác, còn khám và chụp vú tốt nhất là trong tuần đầu sau khi sạch kinh."),
    ("Đang cảm sốt có nên đi khám định kỳ không?",
     "Nếu chỉ là khám định kỳ thì nên dời lại đến khi khỏe, vì bệnh cấp tính làm nhiều chỉ số thay đổi. Nếu sốt cao, khó thở hoặc mệt nhiều thì hãy đi khám bệnh ngay, đừng chờ."),
    ("Tôi có kết quả ở bệnh viện khác, có phải làm lại không?",
     "Bộ Y tế hướng dẫn: nếu kết quả còn giá trị cho việc chẩn đoán thì không chỉ định làm lại. Bác sĩ sẽ xem ngày làm và tình trạng của bạn. Vì vậy hãy mang theo cả giấy, phim và mở sẵn Sổ sức khỏe điện tử trên VNeID."),
    ("Bác sĩ khám nhanh quá, tôi chưa kịp hỏi thì làm sao?",
     "Đưa tờ giấy ghi ba câu quan trọng nhất ngay khi vừa ngồi xuống. Nếu vẫn chưa hiểu, hãy nói: “Xin bác sĩ giải thích lại giúp tôi”. Bạn cũng có thể hỏi điều dưỡng, dược sĩ, hoặc hẹn thêm một buổi tư vấn với bác sĩ gia đình."),
]


# ================================================================ KHAI BÁO 6 BÀI
def build():
    out = [
        art(K1, "Khám sức khỏe định kỳ: nên kiểm tra gì theo từng độ tuổi?", CAT, B1,
            ["Từ năm 2026, mỗi người dân được khám sức khỏe định kỳ hoặc khám sàng lọc miễn phí ít nhất một lần mỗi năm.",
             "Việc đáng làm nhất ở mọi tuổi: đo huyết áp, cân nặng, vòng eo và hỏi thuốc lá, rượu bia.",
             "Từ 40 tuổi thêm thử đường huyết, thổi hơi, điện tim; từ 60 tuổi thêm thử đạm trong nước tiểu (Bộ Y tế, 7/2026).",
             "Phụ nữ: tầm soát cổ tử cung từ 21–25 tuổi; khám và chụp X-quang vú mỗi năm từ 40 tuổi.",
             "Mọi người đang sống tại Việt Nam nên thử viêm gan B, nhất là người sinh trước năm 2003.",
             "Siêu âm tuyến giáp, dấu ấn ung thư, gói “một ống máu” chưa cần làm khi bạn đang khỏe.",
             "Kết quả bất thường phải được theo dõi đến cùng."],
            F1, [R_1983, R_1982, R_CT17, R_TT25, R_5008, R_7311, R_3087, R_3792, R_3898, R_1740, R_2855, R_3127, R_USP, R_ADA, R_ACSCX, R_WHOCX, R_ACS26, R_AP26,
                 R_AHA25, R_ICOPE, R_COCH, R_BMJO, R_STEPS, R_USGIAP, R_KR, R_USBT, R_USTUY, R_USVD, R_USNT, R_GALL],
            ("ksk-theo-tuoi.svg", "Bảng các việc nên kiểm tra khi khám sức khỏe định kỳ theo ba nhóm tuổi: 18–39, 40–59 và từ 60 tuổi", "Nên kiểm tra gì theo từng độ tuổi. " + GRAPHIC),
            "Khám sức khỏe định kỳ: nên kiểm tra gì theo từng độ tuổi?",
            "Khám sức khỏe định kỳ ở tuổi 18–39, 40–59 và từ 60 cần kiểm tra gì theo Bộ Y tế 2026, quyền được khám miễn phí và xét nghiệm nào chưa cần làm.",
            "Ở tuổi của bạn nên kiểm tra những gì, xét nghiệm nào chưa cần làm và nhận kết quả rồi phải làm gì tiếp, theo các văn bản năm 2026 của Bộ Y tế."),
        art(K2, "Đọc kết quả xét nghiệm máu, nước tiểu: chỉ số nào đáng lo?", CAT, B2,
            ["Nằm ngoài khoảng tham chiếu chưa phải là bệnh: khoảng 5% người khỏe cũng nằm ngoài khoảng này.",
             "Đường huyết lúc đói từ 7,0 mmol/L hoặc HbA1c từ 6,5% là mốc đái tháo đường, thường cần thử lại để chẩn đoán.",
             "Hồng cầu nhỏ chưa chắc thiếu sắt: có thể do mang gen thalassemia. Đừng vội uống viên sắt.",
             "Men gan tăng thì tìm nguyên nhân ngay, không chỉ thử lại hay uống “bổ gan”.",
             "HBsAg dương tính là đang nhiễm viêm gan B: cần khám chuyên khoa gan và theo dõi suốt đời.",
             "Mức lọc cầu thận dưới 60 lần đầu: thử lại trong vòng 2 tuần.",
             "Tiểu ra máu nhìn thấy bằng mắt, dù một lần và không đau, vẫn phải đi khám."],
            F2, [R_320, R_3087, R_2388, R_1740, R_2855, R_3898, R_WHOHB, R_WHCV, R_ADA, R_LIPID26, R_BSGGAN, R_NG12, R_ACRG, R_IDSA, R_USNT, R_USBT,
                 R_RI, R_CTM, R_CTM05, R_THAL, R_DUONGNIEU, R_BIOTIN, R_ATAX],
            ("xn-mot-dong.svg", "Cách đọc một dòng trên phiếu xét nghiệm: tên xét nghiệm, kết quả, dấu H hoặc L, khoảng tham chiếu và đơn vị", "Đọc một dòng trên phiếu xét nghiệm. " + GRAPHIC),
            "Đọc kết quả xét nghiệm máu, nước tiểu: chỉ số nào đáng lo?",
            "Cách đọc kết quả xét nghiệm máu và nước tiểu theo Bộ Y tế: công thức máu, đường huyết, men gan, viêm gan B, thận; số nào chờ được, số nào cần khám sớm.",
            "Phiếu xét nghiệm có dòng in đậm thì có đáng lo không? Cách đọc từng chỉ số, điều gì hay làm sai kết quả và khi nào cần gặp bác sĩ ngay."),
        art(K3, "Tầm soát ung thư ở người lớn: loại nào nên làm, loại nào chưa cần?", CAT, B3,
            ["Nên làm đúng tuổi: cổ tử cung, vú, đại trực tràng; dạ dày nếu có điều kiện.",
             "Nên làm khi có nguy cơ: gan (viêm gan B, C, xơ gan) và phổi (hút thuốc nhiều năm).",
             "Chụp X-quang vú mỗi năm từ 40 đến 70 tuổi (Bộ Y tế, 12/2025); siêu âm không thay được.",
             "PSA tìm ung thư tuyến tiền liệt: bàn với bác sĩ về lợi và hại trước khi làm.",
             "Chưa nên làm khi đang khỏe: tuyến giáp, buồng trứng, tụy và gói “một ống máu tìm nhiều loại ung thư”.",
             "Có người thân ruột mắc ung thư vú hoặc đại trực tràng: thường bắt đầu sớm hơn 10 năm so với tuổi người đó mắc bệnh.",
             "Kết quả bất thường phải kiểm tra đến cùng; đã có triệu chứng thì đi khám, không chờ tầm soát."],
            F3, [R_3792, R_3898, R_3129, R_1740, R_3127, R_1514, R_1983, R_2812, R_KHVU, R_GLOBO, R_WHOUT, R_WHOCX, R_WHOCTC, R_ACSCX, R_USCX, R_USVU, R_ACS26,
                 R_AASLD, R_HCCSS, R_USPHOI, R_LDCT, R_LDCTA, R_WHOTL, R_ACSTLT, R_USTLT, R_COPSA, R_PSABL, R_USGIAP, R_KR, R_USBT, R_USTUY, R_GALL],
            ("tsut-ba-nhom.svg", "Ba nhóm tầm soát ung thư: nên làm đúng tuổi hoặc khi có nguy cơ, cần bàn với bác sĩ, chưa cần làm ở người khỏe", "Ba nhóm tầm soát ung thư. " + GRAPHIC),
            "Tầm soát ung thư: loại nào nên làm, loại nào chưa cần?",
            "Tầm soát ung thư cổ tử cung, vú, đại trực tràng, gan, phổi, tuyến tiền liệt: ai nên làm, từ mấy tuổi, bao lâu một lần theo Bộ Y tế, WHO và Hoa Kỳ.",
            "Loại ung thư nào nên tầm soát, từ mấy tuổi, bằng cách nào, và những gói xét nghiệm nào chưa cần làm khi bạn đang khỏe."),
        art(K4, "Tính nguy cơ tim mạch theo Bộ Y tế 2026 và cách giảm nguy cơ", CAT, B4,
            ["Đếm 9 yếu tố nguy cơ rồi đối chiếu với huyết áp để biết mình ở mức thấp, trung bình, cao hay rất cao.",
             "Từ 3 yếu tố trở lên, hoặc có đái tháo đường: nên đi khám dù huyết áp chỉ hơi cao.",
             "Đã nhồi máu cơ tim, đột quỵ, bệnh mạch vành: nguy cơ rất cao, cần điều trị đều.",
             "Bỏ thuốc lá: sau 1 năm, nguy cơ bệnh mạch vành còn khoảng một nửa so với người vẫn hút.",
             "Muối dưới 5 g mỗi ngày, vận động ít nhất 150 phút mỗi tuần, giữ vòng eo dưới 90 cm (nam), 80 cm (nữ).",
             "Từ 60 tuổi, chưa có bệnh tim mạch: không tự uống aspirin để phòng bệnh.",
             "Đau ngực, méo miệng, yếu tay chân, nói khó: gọi 115 ngay."],
            F4, [R_1983, R_1982, R_3192, R_3087, R_STEPS, R_MUOI, R_CHORAY, R_WHORISK, R_SCOREAP, R_LIPID26, R_LIFE26, R_NG238, R_AHA25, R_USASP, R_USECG,
                 R_USTL, R_WHOTL, R_WHOVD],
            ("tm-chin-yeu-to.svg", "Chín yếu tố nguy cơ tim mạch chính theo Bộ Y tế, mỗi yếu tố tính 1 điểm", "Chín yếu tố nguy cơ tim mạch theo Bộ Y tế 2026. " + GRAPHIC),
            "Tính nguy cơ tim mạch theo Bộ Y tế 2026 và cách giảm",
            "Tự tính nguy cơ tim mạch theo bảng của Bộ Y tế 2026: 9 yếu tố nguy cơ, huyết áp, mỡ máu, đường huyết, bỏ thuốc lá và kế hoạch 3 tháng để giảm nguy cơ.",
            "Tự tính nguy cơ nhồi máu cơ tim, đột quỵ trong vài phút theo bảng mới của Bộ Y tế, rồi chọn việc nào giúp giảm nguy cơ nhiều nhất."),
        art(K5, "Vắc xin cho người lớn và người cao tuổi: nên tiêm gì, khi nào?", CAT, B5,
            ["Cúm: mọi người lớn nên tiêm mỗi năm một mũi, tốt nhất khoảng tháng 9–10.",
             "Từ 50 tuổi: hỏi về vắc xin zona (2 mũi). Từ 60 tuổi hoặc có bệnh nền: thêm phế cầu và RSV.",
             "Viêm gan B: thử máu trước; chưa nhiễm và chưa có miễn dịch thì tiêm 3 mũi.",
             "Uốn ván, bạch hầu, ho gà: nhắc lại mỗi 10 năm.",
             "Suy giảm miễn dịch, đang hóa trị: không tiêm vắc xin sống; hỏi bác sĩ điều trị trước khi tiêm.",
             "Tiêm xong ở lại ít nhất 30 phút, theo dõi tại nhà ít nhất 24 giờ.",
             "Bị chó, mèo cắn: rửa vết thương bằng xà phòng dưới vòi nước ít nhất 15 phút rồi đi tiêm ngay trong ngày."],
            F5, [R_LICH26, R_HOICUM, R_TT13, R_1983, R_1740, R_3848, R_2388, R_3792, R_WCUM, R_WPC, R_WZONA, R_WCOVID, R_WSXH, R_WHPV, R_WVGB, R_WDAI, R_AAFP26, R_ACIP25, R_ESC25],
            ("vx-theo-tuoi.svg", "Bảng vắc xin nên tiêm cho người lớn theo ba nhóm tuổi 19–49, 50–59 và từ 60 tuổi", "Vắc xin cho người lớn theo độ tuổi. " + GRAPHIC),
            "Vắc xin cho người lớn, người cao tuổi: tiêm gì, khi nào?",
            "Lịch vắc xin cho người lớn, người cao tuổi, người có bệnh nền: cúm, phế cầu, zona, viêm gan B, uốn ván, RSV, sốt xuất huyết và theo dõi sau tiêm.",
            "Người lớn nên tiêm vắc xin nào ở tuổi 19–49, 50–59 và từ 60, có bệnh nền thì ưu tiên gì và theo dõi ra sao sau khi tiêm."),
        art(K6, "Chuẩn bị đi khám: nhịn ăn, uống thuốc, mang gì và hỏi gì?", CAT, B6,
            ["Nhịn ăn ít nhất 8 giờ trước khi thử đường huyết lúc đói, nhưng vẫn uống nước lọc. Không phải xét nghiệm nào cũng cần nhịn.",
             "Siêu âm bụng: nhịn ăn 6 giờ (Bộ Y tế).",
             "Không tự ngưng thuốc: khi đặt lịch, hỏi thuốc nào uống như thường, thuốc nào chờ lấy máu xong.",
             "Người đái tháo đường: hẹn lấy máu sớm, mang theo kẹo và bữa sáng để phòng hạ đường huyết.",
             "Báo viên uống “đẹp tóc, móng” (biotin), thuốc nam, thực phẩm chức năng vì có thể làm sai kết quả.",
             "Mang tất cả thuốc đang dùng, kết quả cũ, giấy tờ và một người thân.",
             "Viết ba câu muốn hỏi, đưa bác sĩ xem ngay từ đầu buổi khám."],
            F6, [R_1983, R_320, R_3805, R_25, R_3192, R_2388, R_3792, R_3898, R_TT25, R_7311, R_AUPR, R_CRO, R_CROTG, R_STONYS, R_CAPHE, R_NHIN4, R_KACK, R_FEEHD, R_EFLM,
                 R_LIPID26, R_ADA, R_BIOTIN, R_ATAX, R_ACSTLT, R_5M, R_CW, R_BROWN, R_TING],
            ("dk-chuan-bi.svg", "Bảng kiểm chuẩn bị đi khám: khi đặt lịch, tối hôm trước, sáng hôm khám và những thứ cần mang theo", "Bảng kiểm trước khi đi khám. " + GRAPHIC),
            "Chuẩn bị đi khám: nhịn ăn, uống thuốc, mang gì và hỏi gì?",
            "Chuẩn bị đi khám: xét nghiệm nào cần nhịn ăn, bao lâu, thuốc huyết áp và đái tháo đường uống lúc nào, giấy tờ cần mang và những câu nên hỏi bác sĩ.",
            "Nhịn ăn mấy giờ, sáng hôm đó có uống thuốc không, mang theo gì và hỏi bác sĩ câu nào: bảng kiểm từng bước cho bạn và người nhà."),
    ]
    extra = [
        (["Khám sức khỏe định kỳ", "Tầm soát", "Y học gia đình", "Người cao tuổi"], "khám sức khỏe định kỳ", 1),
        (["Xét nghiệm máu", "Xét nghiệm nước tiểu", "Viêm gan B", "Khám sức khỏe định kỳ"], "đọc kết quả xét nghiệm máu", 2),
        (["Tầm soát ung thư", "Ung thư cổ tử cung", "Ung thư vú", "Ung thư gan", "Ung thư phổi"], "tầm soát ung thư", 3),
        (["Nguy cơ tim mạch", "Tăng huyết áp", "Rối loạn mỡ máu", "Bỏ thuốc lá"], "nguy cơ tim mạch", 4),
        (["Vắc xin", "Người cao tuổi", "Cúm mùa", "Phế cầu", "Zona"], "vắc xin cho người lớn", 5),
        (["Chuẩn bị đi khám", "Xét nghiệm máu", "An toàn thuốc", "Y học gia đình"], "chuẩn bị đi khám", 6),
    ]
    for x, (tags, kw, i) in zip(out, extra):
        # Sau loạt dạ dày (8:00 cùng ngày); bài 1 muộn nhất để đứng đầu các danh sách "mới nhất".
        x["published"] = f"{DAY} 20:0{6 - i}"
        x["modified"] = f"{DAY} 20:10"
        x["tags"] = tags
        x["focus_keyword"] = kw
        x["series"] = SERIES
        x["series_order"] = i
        if x["slug"] in (K4, K6):   # gói 1.11.0 (giao tối 23/12) có bản trước của bài 4 và bài 6
            x["modified"] = f"{DAY} 22:30"
            x["replaces_modified"] = [f"{DAY} 20:10"]
    return out
