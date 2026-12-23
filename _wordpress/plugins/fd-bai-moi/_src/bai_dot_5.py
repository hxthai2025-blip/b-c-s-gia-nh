"""Đợt bài 5 (23/12/2026): chuyên đề "Ung thư dạ dày", 6 bài, dành cho người lớn và người nhà.

1. Dấu hiệu, nguyên nhân, ai có nguy cơ            2. Vi khuẩn HP: xét nghiệm, diệt trừ, kiểm tra lại
3. Viêm teo, chuyển sản ruột, loạn sản             4. Tầm soát, nội soi từ mấy tuổi
5. Chẩn đoán, giai đoạn, điều trị                   6. Sau cắt dạ dày: ăn uống, dumping, B12, theo dõi

Nguyên tắc: nêu phác đồ Bộ Y tế trước, sau đó so sánh với đồng thuận Việt Nam và hướng dẫn quốc tế.
Đọc toàn văn: QĐ 3127/QĐ-BYT 2020 (ung thư dạ dày), QĐ 708/QĐ-BYT 2015 (phần diệt H. pylori), QĐ 1768/QĐ-BYT 2026 (dinh dưỡng);
  VNAGE 2022 (H. pylori); JGCA 2025; Hàn Quốc 2024; CSCO 2023; Trung Quốc 2024 (ung thư dạ dày sớm); ACG 2025; AGA 2020;
  JSGE 2026; HDGC 2020; đồng thuận dumping 2020; các tổng quan truy cập mở 2026.
Đọc phần khuyến cáo chính thức: MAPS III 2025 (châu Âu). Đọc qua tóm tắt hoặc tổng quan: ESMO 2026, NCCN 2026, ACG H. pylori 2024, IARC 2026, Bangkok II 2026, Taipei II 2025.
Các điểm cần bác sĩ xác nhận nằm trong _project/PHIEU_NGUON_UNG_THU_DA_DAY.md. Mọi DOI đã đối chiếu Crossref.
Không ghi liều thuốc diệt HP và liều hóa trị trong bài.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_dot_3 import box, h3, ref, nice
from bai_dot_4 import R_BYTDD, R_NG12, R_NG89, R_VTE, R_SURV, R_ASCOEX, R_ESPENS, R_FDA, R_CEA, R_GLOBO

DAY = "2026-12-23"
DAY2 = "2026-12-23 12:00"   # phiên bản thứ hai trong ngày của bài 2, 5, 6 (giờ Việt Nam)
SERIES = "ung-thu-da-day"
CAT = "kien-thuc-tieu-hoa"

S1 = "ung-thu-da-day-dau-hieu-nguyen-nhan-nguy-co"
S2 = "vi-khuan-hp-ung-thu-da-day-xet-nghiem-diet-tru"
S3 = "viem-teo-chuyen-san-ruot-loan-san-da-day-bao-lau-noi-soi-lai"
S4 = "tam-soat-ung-thu-da-day-noi-soi-tu-may-tuoi"
S5 = "ung-thu-da-day-chan-doan-giai-doan-dieu-tri"
S6 = "sau-cat-da-day-an-uong-dumping-vitamin-b12-theo-doi"
S7 = "hoa-tri-ung-thu-da-day-tac-dung-phu-cham-soc-tai-nha"            # nội dung ở bai_dot_6.py
S8 = "ung-thu-da-day-giai-doan-cuoi-giam-dau-cham-soc-tai-nha"         # nội dung ở bai_dot_6.py
DT_TS = "tam-soat-ung-thu-dai-trang-xet-nghiem-phan-noi-soi"   # bài thuộc chuyên đề Ung thư đại tràng


def a(slug, text):
    """Liên kết tới bài trong cùng mục (plugin tự bỏ liên kết khi bài đích chưa đăng)."""
    return f'<a href="/{CAT}/{slug}/">{text}</a>'


PPI = '<a href="/kien-thuc-tieu-hoa/thuoc-dieu-tri-trao-nguoc-da-day-cach-dung-ppi/">Thuốc điều trị trào ngược: cách dùng PPI</a>'
GERD = '<a href="/kien-thuc-tieu-hoa/gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day/">Phân biệt trào ngược và viêm loét dạ dày</a>'
NGUYHIEM = '<a href="/dau-hieu-nguy-hiem/">trang Dấu hiệu nguy hiểm</a>'

# ---------------------------------------------------------------- tài liệu tham khảo dùng chung
R_BYT = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị ung thư dạ dày, ban hành kèm theo Quyết định số 3127/QĐ-BYT ngày 17/7/2020.", url="https://vnras.com/huong-dan-chan-doan-va-dieu-tri-ung-thu-da-day-theo-bo-y-te-quyet-dinh-so-3127-qd-byt-ngay-17-07-2020/")
R_BYTHP = ref("Bộ Y tế. Hướng dẫn sử dụng kháng sinh, phần Diệt Helicobacter pylori trong bệnh lý dạ dày tá tràng, ban hành kèm theo Quyết định số 708/QĐ-BYT ngày 2/3/2015.", url="https://kcb.vn/thu-vien-tai-lieu/tai-lieu-huong-dan-su-dung-khang-sinh.html")
R_VN24 = ref("International Agency for Research on Cancer. GLOBOCAN 2024: Viet Nam fact sheet.", url="https://gco.iarc.who.int/media/globocan/factsheets/populations/704-viet-nam-fact-sheet.pdf")
R_VNAGE = ref("Quach DT, Mai BH, Tran MK, et al. Vietnam Association of Gastroenterology (VNAGE) consensus on the management of Helicobacter pylori infection. Front Med. 2023;9:1065045.", doi="10.3389/fmed.2022.1065045")
R_EGCVN = ref("Quach DT, Ho QDD, Vu KV, et al. Improving Efficacy of Endoscopic Diagnosis of Early Gastric Cancer: Gaps to Overcome from the Real-World Practice in Vietnam. Biomed Res Int. 2020;2020:7239075.", doi="10.1155/2020/7239075")
R_MAPS = ref("Dinis-Ribeiro M, Libânio D, Uchima H, et al. Management of epithelial precancerous conditions and early neoplasia of the stomach (MAPS III): ESGE, EHMSG and ESP Guideline update 2025. Endoscopy. 2025;57(5):504–554.", doi="10.1055/a-2529-5025")
R_ACG = ref("Morgan DR, Corral JE, Li D, et al. ACG Clinical Guideline: Diagnosis and Management of Gastric Premalignant Conditions. Am J Gastroenterol. 2025;120(4):709–737.", doi="10.14309/ajg.0000000000003350")
R_ACGHP = ref("Chey WD, Howden CW, Moss SF, et al. ACG Clinical Guideline: Treatment of Helicobacter pylori Infection. Am J Gastroenterol. 2024;119(9):1730–1753.", doi="10.14309/ajg.0000000000002968")
R_AGA = ref("Gupta S, Li D, El Serag HB, et al. AGA Clinical Practice Guidelines on Management of Gastric Intestinal Metaplasia. Gastroenterology. 2020;158(3):693–702.", doi="10.1053/j.gastro.2019.12.003")
R_JSGE = ref("Sugimoto M, Kamada T, Ito M, et al. Evidence-based clinical practice guidelines for peptic ulcer disease 2026 (Japanese Society of Gastroenterology). J Gastroenterol. 2026;61(10):1361–1381.", doi="10.1007/s00535-026-02504-3")
R_IARC = ref("Park JY, Lee YC, Moayyedi P, et al. Helicobacter pylori Screen-and-Treat Programs for Gastric Cancer Prevention: IARC Working Group Report. N Engl J Med. 2026;394(11):1131–1137.", doi="10.1056/NEJMsb2515372")
R_AP26 = ref("Yoon J, Oh DY. From screening to surveillance: integrated prevention of Helicobacter pylori–associated gastric cancer in the Asia-Pacific region. Lancet Reg Health West Pac. 2026;73:101958.", doi="10.1016/j.lanwpc.2026.101958")
R_YEOH = ref("Yeoh KG. Metaplasia and the Origins of Gastric Cancer: Implications for Screening and Surveillance. J Gastroenterol Hepatol. 2026;41(12):3768–3778.", doi="10.1111/jgh.70825")
R_CAPELLI = ref("Capelli C, Gattuso A, Grosso R, et al. Management of Gastric Precancerous Lesions and Early Cancer: Practice-Oriented Answers to Clinical Questions. Cancers. 2026;18(14):2276.", doi="10.3390/cancers18142276")
R_CNEGC = ref("Li P, Li Z, Linghu E, et al. Chinese national clinical practice guidelines on the prevention, diagnosis, and treatment of early gastric cancer. Chin Med J. 2024;137(8):887–908.", doi="10.1097/CM9.0000000000003101")
R_PARK = ref("Park JY, Georges D, Alberts CJ, et al. Global lifetime estimates of expected and preventable gastric cancers across 185 countries. Nat Med. 2025;31(9):3020–3027.", doi="10.1038/s41591-025-03793-6")
R_BKK = ref("Vilaichone R, Quach DT, Bongkotvirawan P, et al. Helicobacter pylori Management in ASEAN Countries: The Bangkok II Consensus Report. J Gastroenterol Hepatol. 2026;41(12):3816–3838.", doi="10.1111/jgh.70779")
R_TAIPEI = ref("Liou JM, Malfertheiner P, Hong TC, et al. Screening and eradication of Helicobacter pylori for gastric cancer prevention: Taipei Global Consensus II. Gut. 2025;74(11):1767–1791.", doi="10.1136/gutjnl-2025-336027")
R_NHACA = ref("Lim NR, Kim B. Family-Based Helicobacter pylori Screening and Eradication: Evidence and Guidelines. Korean J Helicobacter Up Gastrointest Res. 2026;26(4):384–391.", doi="10.7704/kjhugr.2026.0056")
R_SOSANHHP = ref("Sugimoto M, Murata M. Differences and trends in worldwide clinical guidelines for Helicobacter pylori infection. Transl Gastroenterol Hepatol. 2026;11:47.", doi="10.21037/tgh-2025-159")
R_1740 = ref("Bộ Y tế. Hướng dẫn chẩn đoán, điều trị bệnh viêm gan vi rút B, ban hành kèm theo Quyết định số 1740/QĐ-BYT ngày 16/6/2026.", url="https://kcb.vn/upload/2005611/20260617/BYT__QD_ban_hanh_HDCDT_viem_gan_vi_rut_B_-_final_2_signed_8c1b5.pdf")
R_FORD = ref("Ford AC, Yuan Y, Park JY, et al. Eradication Therapy to Prevent Gastric Cancer in Helicobacter pylori–Positive Individuals: Systematic Review and Meta-Analysis. Gastroenterology. 2025;169(2):261–276.", doi="10.1053/j.gastro.2024.12.033")
R_CHOI = ref("Choi IJ, Kim CG, Lee JY, et al. Family History of Gastric Cancer and Helicobacter pylori Treatment. N Engl J Med. 2020;382(5):427–436.", doi="10.1056/NEJMoa1909666")
R_PAN = ref("Pan KF, Li WQ, Zhang L, et al. Gastric cancer prevention by community eradication of Helicobacter pylori: a cluster-randomized controlled trial. Nat Med. 2024;30(11):3250–3260.", doi="10.1038/s41591-024-03153-w")
R_LEE = ref("Lee YC, Chiang TH, Chiu HM, et al. Screening for Helicobacter pylori to Prevent Gastric Cancer: A Pragmatic Randomized Clinical Trial. JAMA. 2024;332(19):1642–1651.", doi="10.1001/jama.2024.14887")
R_HDGC = ref("Blair VR, McLeod M, Carneiro F, et al. Hereditary diffuse gastric cancer: updated clinical practice guidelines. Lancet Oncol. 2020;21(8):e386–e397.", doi="10.1016/S1470-2045(20)30219-9")
R_JGCA = ref("Japanese Gastric Cancer Association. Japanese gastric cancer treatment guidelines 2025 (7th edition). Gastric Cancer. 2026;29(2):271–299.", doi="10.1007/s10120-025-01698-4")
R_KR = ref("Kim IH, Kang SJ, Choi W, et al. Korean Practice Guidelines for Gastric Cancer 2024: An Evidence-based, Multidisciplinary Approach. J Gastric Cancer. 2025;25(1):5–114.", doi="10.5230/jgc.2025.25.e11")
R_CSCO = ref("Wang F, Zhang X, Tang L, et al. The Chinese Society of Clinical Oncology (CSCO): Clinical guidelines for the diagnosis and treatment of gastric cancer, 2023. Cancer Commun. 2024;44(1):127–172.", doi="10.1002/cac2.12516")
R_ESMO = ref("Al-Batran SE, Bencivenga M, Crosby T, et al. Gastric and oesophageal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol. 2026;37(12):1585–1602.", doi="10.1016/j.annonc.2026.09.015")
R_YEN = ref("Yen CC, Wu IC, Yu CC, et al. Tackling similarities and differences in global practice guidelines for gastric cancer: a review on the latest Taiwan guidelines with Asia-Pacific, European and US guidelines. Gastric Cancer. 2026;29(4):681–701.", doi="10.1007/s10120-026-01753-8")
R_LIX = ref("Li X, Yin JY, Wu W. Immunotherapy and targeted therapy for gastric cancer: insights from the 2026 ASCO guideline updates and perioperative advances. Exp Hematol Oncol. 2026;15(1):137.", doi="10.1186/s40164-026-00861-6")
R_MATTER = ref("Janjigian YY, Al-Batran SE, Wainberg ZA, et al. Perioperative Durvalumab in Gastric and Gastroesophageal Junction Cancer. N Engl J Med. 2025;393(3):217–230.", doi="10.1056/NEJMoa2503701")
R_DG04 = ref("Shitara K, Van Cutsem E, Gümüş M, et al. Trastuzumab Deruxtecan or Ramucirumab plus Paclitaxel in Gastric Cancer. N Engl J Med. 2025;393(4):336–348.", doi="10.1056/NEJMoa2503119")
R_SPOT = ref("Shitara K, Lordick F, Bang YJ, et al. Zolbetuximab plus mFOLFOX6 in patients with CLDN18.2-positive, HER2-negative, untreated, locally advanced unresectable or metastatic gastric or gastro-oesophageal junction adenocarcinoma (SPOTLIGHT): a multicentre, randomised, double-blind, phase 3 trial. Lancet. 2023;401(10389):1655–1668.", doi="10.1016/S0140-6736(23)00620-7")
R_KN811 = ref("Janjigian YY, Kawazoe A, Bai Y, et al. Pembrolizumab plus trastuzumab and chemotherapy for HER2-positive gastric or gastro-oesophageal junction adenocarcinoma: interim analyses from the phase 3 KEYNOTE-811 randomised placebo-controlled trial. Lancet. 2023;402(10418):2197–2208.", doi="10.1016/S0140-6736(23)02033-0")
R_CM649 = ref("Janjigian YY, Shitara K, Moehler M, et al. First-line nivolumab plus chemotherapy versus chemotherapy alone for advanced gastric, gastro-oesophageal junction, and oesophageal adenocarcinoma (CheckMate 649). Lancet. 2021;398(10294):27–40.", doi="10.1016/S0140-6736(21)00797-2")
R_DUMP = ref("Scarpellini E, Arts J, Karamanolis G, et al. International consensus on the diagnosis and management of dumping syndrome. Nat Rev Endocrinol. 2020;16(8):448–466.", doi="10.1038/s41574-020-0357-5")
R_ACSSV = ref("American Cancer Society. Stomach Cancer Survival Rates (cập nhật 27/2/2026).", url="https://www.cancer.org/cancer/types/stomach-cancer/detection-diagnosis-staging/survival-rates.html")
R_SALT = ref("World Health Organization. Sodium reduction (fact sheet).", url="https://www.who.int/news-room/fact-sheets/detail/sodium-reduction")
R_MEDHP = ref("MedlinePlus. Bismuth, Metronidazole, and Tetracycline.", url="https://medlineplus.gov/druginfo/meds/a601028.html")

CAPCUU = ul([
    "Nôn ra máu đỏ, hoặc nôn ra chất sẫm như bã cà phê.",
    "Đi ngoài phân đen như nhựa đường, mùi rất khó chịu, kèm choáng váng, vã mồ hôi hoặc ngất.",
    "Đau bụng dữ dội, đột ngột, bụng cứng (nghi thủng dạ dày).",
    "Nôn liên tục, không ăn uống được; hoặc nghẹn, không nuốt được cả nước.",
]) + f"<p>Gọi <strong>115</strong> hoặc đến cơ sở cấp cứu gần nhất. Xem thêm tại {NGUYHIEM}.</p>"

# ================================================================ 1. DẤU HIỆU, NGUYÊN NHÂN, NGUY CƠ
B1 = "".join([
    "<p>Ung thư dạ dày là một trong năm loại ung thư thường gặp nhất tại Việt Nam. Theo GLOBOCAN 2024, "
    "nước ta ước tính có khoảng <b>12.370 ca mắc mới</b> và <b>10.280 ca tử vong</b> trong một năm. "
    "Hai con số gần bằng nhau vì phần lớn người bệnh được phát hiện muộn: "
    "một khảo sát tại 12 bệnh viện năm 2018 chỉ ghi nhận khoảng <b>4%</b> ca ở giai đoạn sớm. "
    "Tại Hàn Quốc, nơi người dân được nội soi định kỳ từ 40 tuổi, khoảng <b>64%</b> ca phẫu thuật là ung thư giai đoạn sớm.</p>",
    "<p>Khác biệt này rất quan trọng, vì ung thư dạ dày phát hiện sớm có thể được <b>cắt qua nội soi</b>, không cần mổ, "
    "và hơn 95% người bệnh sống ít nhất 5 năm. Bài viết giúp bạn nhận ra dấu hiệu cần đi khám, biết mình có thuộc nhóm nguy cơ cao không "
    "và những việc có thể làm ngay để giảm nguy cơ. Nội dung ưu tiên hướng dẫn của Bộ Y tế, có so sánh với các hướng dẫn mới trên thế giới.</p>",
    box("info", "Ba điều nên biết trước",
        ul([
            "Giai đoạn sớm <b>thường không có triệu chứng</b>, hoặc chỉ là đầy hơi, khó tiêu, rất dễ nhầm với “đau dạ dày”.",
            "Vi khuẩn <b>HP</b> là nguyên nhân quan trọng nhất và <b>điều trị được</b>. Tuy vậy, phần lớn người nhiễm HP không bị ung thư.",
            "Nếu <b>cha mẹ, anh chị em ruột hoặc con</b> từng mắc bệnh, Bộ Y tế khuyên nội soi thường xuyên <b>từ 40 tuổi</b>, dù bạn đang khỏe.",
        ])),
    fig("utdd-dau-hieu.svg", "Dấu hiệu cần đi khám sớm và cần cấp cứu trong ung thư dạ dày", "Dấu hiệu cần đi khám. " + GRAPHIC),

    h2(1, "ung-thu-hinh-thanh", "Ung thư dạ dày hình thành như thế nào?"),
    "<p>Dạ dày là chiếc túi cơ nằm ở vùng bụng trên, chứa thức ăn, nhào trộn với acid và men tiêu hóa rồi đẩy dần xuống ruột non. "
    "Lớp lót bên trong gọi là <b>niêm mạc</b>. Theo Bộ Y tế, <b>90–95%</b> ung thư dạ dày là <b>ung thư biểu mô tuyến</b>, "
    "bắt đầu từ lớp niêm mạc này. Bài viết nói về nhóm đó; các loại hiếm hơn như u lympho hay u mô đệm (GIST) có cách điều trị khác.</p>",
    "<p>Phần lớn trường hợp không xuất hiện đột ngột mà trải qua nhiều năm: <b>viêm mạn tính → viêm teo → chuyển sản ruột → loạn sản → ung thư</b>. "
    "Chỉ một số ít người đi hết con đường này, và mỗi bước đều là một cơ hội để can thiệp "
    f"(xem bài {a(S3, 'Viêm teo, chuyển sản ruột, loạn sản dạ dày')}). "
    "Riêng <b>thể lan tỏa</b> có thể không đi theo chuỗi này: tế bào ung thư lan ngầm trong thành dạ dày, hay gặp ở người trẻ hơn "
    "và khó thấy hơn khi nội soi.</p>",
    "<p>Theo Bộ Y tế, khối u hay gặp nhất ở <b>vùng hang môn vị</b> gần lối ra của dạ dày (60–70%), sau đó là bờ cong nhỏ (18–30%); các vùng khác ít gặp hơn. "
    "Vị trí khối u ảnh hưởng đến triệu chứng:</p>",
    fig("utdd-vi-tri.svg", "Các vùng của dạ dày, nơi ung thư hay gặp và triệu chứng gợi ý", "Vị trí hay gặp của ung thư dạ dày. Đồ họa: Family Doctor, hình sơ họa"),

    h2(2, "dau-hieu", "Các dấu hiệu cần chú ý"),
    "<p>Hướng dẫn của Bộ Y tế (Quyết định 3127/QĐ-BYT) mô tả triệu chứng giai đoạn sớm là “rất nghèo nàn và không đặc hiệu”. "
    "Khi khối u lớn lên, triệu chứng rõ hơn, xuất hiện thường xuyên và liên tục.</p>",
    table(["Có thể gặp từ sớm", "Thường gặp khi bệnh đã tiến triển"], [
        ["Không có gì bất thường, tình cờ thấy khi nội soi kiểm tra", "<b>Sụt cân</b> không rõ lý do; sụt trên 10% trọng lượng cơ thể là dấu hiệu xấu"],
        ["Ậm ạch, đầy hơi vùng bụng trên, mau no", "Đau bụng trên thường xuyên, liên tục"],
        ["Đau thượng vị <b>không theo chu kỳ</b>, không liên quan rõ tới bữa ăn", "Nôn sau ăn, nôn ra thức ăn cũ (u làm hẹp lối ra dạ dày)"],
        ["Mệt mỏi, chán ăn", "Nuốt nghẹn tăng dần (u gần chỗ nối với thực quản)"],
        ["Xanh xao, thiếu máu do u rỉ máu ít một", "Nôn ra máu, đi ngoài phân đen; sờ thấy khối ở bụng; bụng to dần do có dịch"],
    ]),
    "<p>Các dấu hiệu này gặp trong nhiều bệnh lành tính, nhưng <b>không ai có thể tự phân biệt bằng cảm giác</b>. "
    "Việc cần làm là đi khám và nội soi đúng lúc.</p>",
    box("danger", "Đi cấp cứu ngay khi có", CAPCUU),

    h2(3, "khi-nao-can-noi-soi", "Đau dạ dày: khi nào cần nội soi?"),
    "<p>Hầu hết người bị đau, đầy bụng <b>không</b> mắc ung thư. Trong một nghiên cứu trên 472.744 người Việt đi nội soi vì triệu chứng tiêu hóa trên, "
    "khoảng <b>0,4%</b> có ung thư. Điểm đáng chú ý: 145 người trong số đó <b>dưới 40 tuổi</b>, và phần lớn (138 người) là ung thư dạ dày. "
    "Vì vậy Hội Khoa học Tiêu hóa Việt Nam (VNAGE) đặt mốc tuổi nội soi thấp hơn nhiều nước:</p>",
    table(["Hướng dẫn", "Ai có triệu chứng nên nội soi dạ dày?"], [
        ["<b>Việt Nam</b> (VNAGE 2022)", "Người khó tiêu chưa từng được khám: <b>nữ từ 35, nam từ 40 tuổi</b>. Mọi tuổi nếu có dấu hiệu báo động"],
        ["<b>Anh</b> (NICE NG12)", "Nuốt nghẹn ở mọi tuổi. <b>Từ 55 tuổi</b>: sụt cân kèm đau bụng trên, trào ngược hoặc khó tiêu"],
    ]),
    "<p>Sự khác nhau này có lý do: ung thư dạ dày ở Việt Nam gặp nhiều hơn và ở tuổi trẻ hơn so với Anh. Người Việt nên theo mốc của Việt Nam.</p>",
    h3("dau-hieu-bao-dong", "Dấu hiệu báo động theo đồng thuận Việt Nam"),
    ul([
        "Nuốt nghẹn tăng dần.",
        "Sụt cân không chủ ý.",
        "Thiếu máu.",
        "Dấu hiệu chảy máu tiêu hóa: nôn ra máu, đi ngoài phân đen.",
        "Nôn tái diễn hoặc kéo dài.",
        "Sờ thấy khối ở vùng bụng trên.",
        "Khó tiêu <b>mới xuất hiện</b> ở nữ từ 35, nam từ 40 tuổi.",
        "Khó tiêu <b>không đỡ khi uống thuốc giảm acid</b> (nhóm PPI), hoặc tái phát sau khi ngưng thuốc 2–4 tuần.",
    ]),
    box("warn", "Đỡ đau sau khi uống thuốc dạ dày chưa loại trừ được ung thư",
        "<p>Thuốc giảm acid có thể làm dịu triệu chứng, kể cả khi có khối u. Đừng kéo dài việc tự mua thuốc nhiều tháng mà chưa nội soi lần nào. "
        "Nếu bạn từng bị <strong>loét dạ dày</strong>, hãy soi lại đúng hẹn để chắc chắn ổ loét đã lành: theo VNAGE, khoảng "
        "<strong>5–10%</strong> ổ loét dạ dày có kết quả sinh thiết lần đầu lành tính, về sau được xác định là ác tính.</p>"),
    f"<p>Đọc thêm: {GERD}.</p>",

    h2(4, "ai-co-nguy-co", "Nguyên nhân và ai có nguy cơ cao hơn?"),
    fig("utdd-nguy-co.svg", "Yếu tố nguy cơ ung thư dạ dày thay đổi được và không thay đổi được", "Các yếu tố làm tăng nguy cơ ung thư dạ dày. " + GRAPHIC),
    h3("vi-khuan-hp", "Vi khuẩn HP"),
    "<p>Bộ Y tế ghi nhận nhiễm HP làm tăng nguy cơ ung thư dạ dày khoảng <b>6 lần</b>. Một nghiên cứu của "
    "Cơ quan Nghiên cứu Ung thư Quốc tế (IARC, 2025) ước tính <b>khoảng 76%</b> số ca ung thư dạ dày sẽ xảy ra ở thế hệ sinh năm 2008–2017 "
    "là do vi khuẩn này. Tuy vậy, chỉ khoảng <b>1–3%</b> người nhiễm HP bị ung thư dạ dày. "
    f"Ai nên xét nghiệm và điều trị thế nào, xem bài {a(S2, 'Vi khuẩn HP và ung thư dạ dày')}.</p>",
    h3("an-uong-loi-song", "Ăn uống, rượu bia, thuốc lá"),
    table(["Làm tăng nguy cơ (Bộ Y tế)", "Giúp giảm nguy cơ"], [
        ["Ăn <b>mặn</b>, đồ muối, đồ khô, đồ hun khói", "Rau, trái cây tươi như cam, chanh; thực phẩm giàu vitamin A, C"],
        ["Thực phẩm chứa nhiều <b>nitrat</b>", "Thức ăn nhiều chất xơ"],
        ["Thức ăn không được bảo quản lạnh", "Thực phẩm tươi, bảo quản lạnh đúng cách"],
        ["<b>Rượu bia, thuốc lá</b>", "Không hút thuốc, hạn chế rượu bia"],
    ]),
    h3("gia-dinh-di-truyen", "Gia đình và di truyền"),
    "<p>Theo Bộ Y tế, <b>1–15%</b> người bệnh ung thư dạ dày có tính chất gia đình. Người có người thân bậc một "
    "(cha mẹ, anh chị em ruột, con) mắc bệnh có nguy cơ cao hơn, tùy nghiên cứu <b>khoảng 2–10 lần</b> (ACG 2025). "
    "Lý do có thể là cùng nhiễm HP, cùng thói quen ăn uống, hoặc do gen. Nên hỏi bác sĩ về tư vấn di truyền khi:</p>",
    ul([
        "Có từ <b>hai người</b> trong gia đình (bậc một hoặc bậc hai) bị ung thư dạ dày, trong đó ít nhất một người là <b>thể lan tỏa</b>.",
        "Có người bị ung thư dạ dày thể lan tỏa <b>trước 50 tuổi</b>.",
        "Trong nhà vừa có người bị ung thư dạ dày thể lan tỏa, vừa có người bị <b>ung thư vú thể tiểu thùy trước 70 tuổi</b>; hoặc một người mắc cả hai bệnh trước 70 tuổi.",
    ]),
    "<p>Đó là những tiêu chuẩn chính của quốc tế để xét nghiệm gen <b>CDH1</b> (hội chứng ung thư dạ dày lan tỏa di truyền). Bệnh này hiếm, "
    "nhưng nếu có, người trong nhà cần được theo dõi ở trung tâm chuyên sâu.</p>",
    h3("benh-da-day-co-san", "Bệnh dạ dày có sẵn và yếu tố khác"),
    ul([
        "<b>Viêm teo, chuyển sản ruột, loạn sản</b> niêm mạc dạ dày; u tuyến (adenoma) của dạ dày.",
        "<b>Viêm dạ dày tự miễn</b>, hay đi kèm thiếu vitamin B12 và bệnh tuyến giáp.",
        "Từng cắt một phần dạ dày, từng xạ trị vùng bụng.",
        "<b>Nam giới</b> mắc nhiều gấp 2–4 lần nữ giới; bệnh tăng theo tuổi và hiếm gặp dưới 30 tuổi (Bộ Y tế).",
    ]),

    h2(5, "di-kham", "Đi khám: bác sĩ sẽ làm gì?"),
    "<p>Bác sĩ hỏi triệu chứng, tiền sử gia đình, thuốc đang dùng (nhất là thuốc giảm đau, kháng viêm), khám bụng, tìm dấu hiệu thiếu máu và hạch. "
    "Bước quyết định là <b>nội soi dạ dày và sinh thiết</b>: Bộ Y tế ghi nhận khi lấy <b>6–8 mẫu</b>, kết quả đúng trên 95%.</p>",
    table(["Xét nghiệm", "Dùng để làm gì?"], [
        ["<b>Nội soi và sinh thiết</b>", "Tìm và khẳng định ung thư, kể cả tổn thương nhỏ. Kết hợp tìm vi khuẩn HP, viêm teo, chuyển sản ruột"],
        ["<b>Công thức máu, ferritin</b>", "Tìm thiếu máu, thiếu sắt do rỉ máu"],
        ["<b>Siêu âm bụng</b>", "Xem gan, hạch, dịch ổ bụng. <b>Không</b> thấy được ung thư dạ dày sớm"],
        ["<b>CEA, CA 72-4, CA 19-9</b>", "Theo dõi sau điều trị. CEA chỉ tăng ở khoảng 1/3 người bệnh nên bình thường <b>không loại trừ</b> ung thư"],
        ["<b>Test HP</b>", "Cho biết có vi khuẩn hay không, <b>không</b> cho biết có ung thư hay không"],
    ]),

    h2(6, "giam-nguy-co", "Bạn có thể làm gì để giảm nguy cơ?"),
    ul([
        "<b>Hỏi bác sĩ về vi khuẩn HP</b>, nhất là khi gia đình có người mắc bệnh. Tổng hợp nhiều nghiên cứu (2025) cho thấy điều trị HP "
        "giảm khoảng <b>36%</b> nguy cơ mắc ung thư dạ dày.",
        "<b>Ăn nhạt</b>: Tổ chức Y tế Thế giới khuyên dưới 5 g muối mỗi ngày, tính cả nước mắm, bột canh, mì gói. "
        "Hạn chế dưa muối, cá khô, mắm, thịt hun khói.",
        "<b>Ăn nhiều rau và trái cây tươi</b>, bảo quản thực phẩm trong tủ lạnh.",
        "<b>Bỏ thuốc lá, hạn chế rượu bia.</b>",
        f"<b>Nội soi đúng tuổi</b>: từ 40 tuổi nếu gia đình có người mắc; 45–50 tuổi với người còn lại nếu có điều kiện (Bộ Y tế). Xem bài {a(S4, 'Tầm soát ung thư dạ dày')}.",
        "<b>Không tự uống aspirin, vitamin liều cao hay thực phẩm chức năng</b> để ngừa ung thư dạ dày: "
        "hướng dẫn Hoa Kỳ (ACG 2025) không khuyến cáo aspirin, thuốc kháng viêm hoặc chất chống oxy hóa cho mục đích này, kể cả ở người đã có tổn thương tiền ung thư.",
    ]),
])
F1 = [
    ("Đau dạ dày lâu năm có thành ung thư không?", "Phần lớn là không. Nguy cơ cao hơn khi bạn nhiễm HP kéo dài, niêm mạc đã viêm teo, chuyển sản ruột, hoặc gia đình có người mắc bệnh. Nếu đau lâu năm mà chưa từng nội soi, hoặc triệu chứng thay đổi, bạn nên đi khám."),
    ("Loét dạ dày có thành ung thư không?", "Loét hành tá tràng hầu như không hóa ung thư. Với loét dạ dày, vấn đề là một số khối u có hình dạng giống ổ loét. Vì vậy loét dạ dày cần được sinh thiết và soi lại sau điều trị cho tới khi lành hẳn."),
    ("Ung thư dạ dày có lây không?", "Không. Bản thân ung thư không lây qua ăn uống hay tiếp xúc. Vi khuẩn HP, một nguyên nhân quan trọng, thì có thể lây giữa người sống cùng nhà."),
    ("Ung thư dạ dày có di truyền không?", "Đa số trường hợp không do một gen di truyền cụ thể, nhưng người có cha mẹ, anh chị em ruột hoặc con mắc bệnh có nguy cơ cao hơn. Một nhóm nhỏ liên quan gen CDH1. Hãy báo tiền sử gia đình cho bác sĩ để được tư vấn xét nghiệm HP và nội soi sớm."),
    ("Người trẻ có bị ung thư dạ dày không?", "Có, dù hiếm dưới 30 tuổi. Người trẻ hay gặp thể lan tỏa và dễ bị bỏ qua. Sụt cân, nôn kéo dài, nuốt nghẹn, thiếu máu hoặc đi ngoài phân đen thì cần nội soi ở mọi tuổi."),
    ("Uống thuốc giảm acid (PPI) lâu ngày có gây ung thư dạ dày không?", "Hiện chưa có bằng chứng chứng minh PPI gây ung thư dạ dày (ACG 2025). Dù vậy, thuốc chỉ nên dùng đúng chỉ định, đúng thời gian và được bác sĩ xem lại định kỳ. Không tự ngưng nếu bạn đang cần thuốc để bảo vệ dạ dày."),
    ("Ung thư dạ dày có chữa khỏi không?", "Có thể, nhất là khi phát hiện sớm. Ung thư rất sớm cắt trọn qua nội soi có tỉ lệ sống trên 5 năm hơn 95%. Ở Hàn Quốc, tính chung mọi giai đoạn, tỉ lệ này là 77,5% nhờ phát hiện sớm; hướng dẫn của Bộ Y tế ghi 20–25%, chủ yếu vì phần lớn người bệnh được phát hiện muộn."),
]

# ================================================================ 2. VI KHUẨN HP
B2 = "".join([
    "<p>Vi khuẩn <b>Helicobacter pylori</b>, thường gọi tắt là HP, sống trong lớp nhầy phủ niêm mạc dạ dày. "
    "Tại Việt Nam, gần <b>2/3 dân số</b> có kháng thể với vi khuẩn này, nghĩa là đã từng hoặc đang nhiễm. "
    "Vì thế, tờ kết quả “HP dương tính” rất phổ biến và cũng khiến nhiều người lo lắng.</p>",
    "<p>Hai thái cực đều không tốt: hoảng sợ, tự mua kháng sinh uống nhiều đợt; hoặc bỏ mặc vì “ai mà chẳng có HP”. "
    "Bài viết giúp bạn biết <b>ai thật sự nên xét nghiệm</b>, xét nghiệm nào đáng tin và cách uống thuốc để diệt được ngay từ lần đầu. "
    "Nội dung dựa trên hướng dẫn của Bộ Y tế và đồng thuận của Hội Khoa học Tiêu hóa Việt Nam (VNAGE 2022), so sánh với các hướng dẫn quốc tế đến năm 2026.</p>",
    box("info", "Ba điều nên biết trước",
        ul([
            "<b>Phải xét nghiệm trước khi điều trị.</b> Không uống theo đơn của người khác và không uống “phòng ngừa”.",
            "Ở Việt Nam, lựa chọn đầu tiên hiện nay là <b>phác đồ 4 thuốc có bismuth, uống đủ 14 ngày</b>.",
            "Uống xong <b>phải kiểm tra lại</b>, ít nhất 4 tuần sau viên kháng sinh cuối cùng. Hết đau không có nghĩa là đã hết vi khuẩn.",
        ])),
    fig("hp-ai-can-xet-nghiem.svg", "Ai nên xét nghiệm và điều trị vi khuẩn HP theo Bộ Y tế và VNAGE", "Ai nên xét nghiệm vi khuẩn HP. " + GRAPHIC),

    h2(1, "hp-nguy-hiem-den-muc-nao", "Nhiễm HP nguy hiểm đến mức nào?"),
    "<p>HP gây viêm niêm mạc dạ dày kéo dài. Theo Bộ Y tế, vi khuẩn này là thủ phạm của <b>60–90%</b> trường hợp loét dạ dày, tá tràng "
    "và làm tăng nguy cơ ung thư dạ dày khoảng <b>6 lần</b>. Tổ chức Y tế Thế giới xếp HP vào nhóm tác nhân gây ung thư ở người.</p>",
    "<p>Nhưng phần lớn người nhiễm không gặp biến chứng nặng. VNAGE ước tính chỉ khoảng <b>10%</b> bị loét và <b>1–3%</b> bị ung thư dạ dày:</p>",
    fig("hp-100-nguoi.svg", "Trong 100 người nhiễm HP có khoảng 10 người bị loét và 1 đến 3 người bị ung thư dạ dày", "Điều gì xảy ra với 100 người nhiễm HP? " + GRAPHIC),
    "<p>Ai trong số đó sẽ tiến triển phụ thuộc vào chủng vi khuẩn, gen, thói quen ăn mặn, hút thuốc và thời gian nhiễm. "
    f"Khi niêm mạc đã viêm teo hoặc chuyển sản ruột, nguy cơ cao hơn và cần theo dõi riêng (xem bài {a(S3, 'Viêm teo, chuyển sản ruột, loạn sản dạ dày')}).</p>",

    h2(2, "diet-hp-co-giam-ung-thu", "Diệt HP có thật sự giảm nguy cơ ung thư?"),
    "<p><b>Có</b>, và bằng chứng ngày càng chắc hơn. Hướng dẫn ung thư dạ dày của Bộ Y tế năm 2020 còn ghi một số nghiên cứu "
    "chưa thấy điều trị HP làm thay đổi tỉ lệ ung thư. Các nghiên cứu lớn công bố từ 2020 đến 2025 cho câu trả lời rõ hơn:</p>",
    table(["Nghiên cứu", "Kết quả chính"], [
        ["<b>Tổng hợp nhiều thử nghiệm</b> (Ford, 2025)", "Người được điều trị HP giảm khoảng <b>36%</b> nguy cơ mắc và <b>22%</b> nguy cơ tử vong vì ung thư dạ dày"],
        ["<b>Hàn Quốc</b> (Choi, 2020): người có người thân bậc một mắc bệnh", "Sau hơn 9 năm, tỉ lệ ung thư là <b>1,2%</b> ở nhóm điều trị so với <b>2,7%</b> ở nhóm giả dược"],
        ["<b>Trung Quốc</b> (Pan, 2024): hơn 180.000 người", "Giảm khoảng <b>14%</b> số ca sau gần 12 năm, lợi ích rõ hơn ở người đã sạch vi khuẩn"],
        ["<b>Đài Loan</b> (Lee, 2024): mời cả cộng đồng xét nghiệm phân", "Sau khoảng 5–6 năm chưa thấy khác biệt có ý nghĩa: lợi ích cần nhiều thời gian và cần nhiều người tham gia"],
    ]),
    ul([
        "Lợi ích lớn nhất khi diệt HP <b>trước khi</b> niêm mạc viêm teo nặng.",
        "Diệt HP <b>giảm chứ không xóa hết</b> nguy cơ. Người đã viêm teo, chuyển sản ruột lan rộng vẫn cần nội soi theo hẹn.",
    ]),

    h2(3, "ai-nen-xet-nghiem", "Ai nên xét nghiệm HP?"),
    "<p>Nguyên tắc của VNAGE: <b>chỉ xét nghiệm khi đã sẵn sàng điều trị nếu kết quả dương tính</b>. "
    "Hội chưa khuyến cáo xét nghiệm hàng loạt cho toàn dân Việt Nam, vì vi khuẩn kháng thuốc nhiều và dễ tái nhiễm.</p>",
    table(["Nhóm người", "Khuyến cáo"], [
        ["Đang bị hoặc từng bị <b>loét dạ dày, loét hành tá tràng</b>", "<b>Nên</b> (Bộ Y tế, VNAGE)"],
        ["<b>Khó tiêu</b> kéo dài", "<b>Nên</b> (Bộ Y tế, VNAGE)"],
        ["Đã mổ hoặc cắt qua nội soi <b>ung thư dạ dày</b>", "<b>Nên</b> (Bộ Y tế, VNAGE)"],
        ["Cha mẹ, anh chị em ruột bị <b>ung thư dạ dày</b>; VNAGE tính cả con", "<b>Nên</b> (Bộ Y tế, VNAGE)"],
        ["Đã cắt <b>u tuyến hoặc polyp tăng sản</b> của dạ dày; viêm teo toàn bộ hoặc lan hết thân vị", "<b>Nên</b> (Bộ Y tế)"],
        ["<b>Viêm teo, chuyển sản ruột, loạn sản</b> niêm mạc dạ dày", "<b>Nên</b> (VNAGE)"],
        ["<b>U lympho MALT</b> độ thấp ở dạ dày", "<b>Nên</b> (VNAGE)"],
        ["Dùng lâu dài aspirin hoặc thuốc kháng viêm; cần PPI kéo dài vì trào ngược", "Nên cân nhắc (VNAGE)"],
        ["Thiếu máu thiếu sắt không rõ nguyên nhân; giảm tiểu cầu miễn dịch", "Nên cân nhắc (VNAGE)"],
        ["Khỏe mạnh nhưng muốn kiểm tra vì lo ung thư", "Có thể làm sau khi được giải thích lợi và hại (Bộ Y tế, VNAGE)"],
    ]),
    h3("the-gioi", "Thế giới đang mở rộng hơn"),
    "<p>Hướng dẫn mới của Hội Tiêu hóa Nhật Bản (JSGE 2026) khuyên điều trị cho <b>mọi người lớn</b> bị nhiễm, bất kể tuổi; "
    "Đồng thuận toàn cầu Đài Bắc II (2025) cũng theo hướng này để phòng ung thư dạ dày. "
    "Nhóm chuyên gia của IARC (2026) khuyên những nơi có tỉ lệ ung thư dạ dày từ trung bình đến cao tổ chức chương trình xét nghiệm và điều trị HP cho cộng đồng. "
    "Đài Loan đang mở rộng chương trình này ra toàn quốc, kết hợp với tầm soát ung thư đại trực tràng. "
    "Ở Việt Nam, nếu bạn khỏe mạnh và còn phân vân, hãy trao đổi với bác sĩ thay vì tự xét nghiệm rồi tự mua thuốc.</p>",

    h2(4, "xet-nghiem-nao", "Xét nghiệm nào đáng tin?"),
    fig("hp-xet-nghiem.svg", "So sánh test thở, test nhanh khi nội soi, xét nghiệm phân và xét nghiệm máu tìm HP", "Các cách tìm vi khuẩn HP. " + GRAPHIC),
    ul([
        "<b>Test thở</b>: thổi vào túi hoặc thẻ trước và sau khi uống một loại thuốc thử. Không cần nội soi, độ nhạy khoảng 96%, độ đặc hiệu 93%. "
        "VNAGE ưu tiên loại <b>C13</b> vì không có phóng xạ; loại C14 dùng lượng phóng xạ rất nhỏ.",
        "<b>Test nhanh trên mẫu sinh thiết</b> (test urease): làm ngay khi nội soi. Nếu bạn đã cần nội soi, đây là cách thuận tiện nhất.",
        "<b>Tìm kháng nguyên HP trong phân</b>: lựa chọn thay thế, dùng nhiều trên thế giới; dữ liệu ở người lớn Việt Nam còn ít.",
        "<b>Xét nghiệm máu tìm kháng thể</b>: <b>không nên dùng</b> để quyết định điều trị hoặc kiểm tra sau điều trị, "
        "vì kháng thể có thể còn dương tính rất lâu sau khi vi khuẩn đã hết.",
    ]),
    box("warn", "Để kết quả không bị sai",
        ul([
            "Ngưng <strong>kháng sinh và bismuth ít nhất 4 tuần</strong>, ngưng <strong>thuốc giảm acid nhóm PPI ít nhất 2 tuần</strong> trước khi xét nghiệm.",
            "Không tự ngưng PPI nếu bạn đang bị loét, từng chảy máu dạ dày hoặc đang uống thuốc chống đông: hãy hỏi bác sĩ trước.",
            "Nhịn ăn theo hướng dẫn của nơi làm test thở.",
        ])),

    h2(5, "phac-do", "Phác đồ diệt HP hiện nay"),
    "<p>Diệt HP cần <b>phối hợp nhiều thuốc</b>, gồm một thuốc giảm acid và ít nhất hai kháng sinh. "
    "Đây là thuốc kê đơn; bài viết không ghi liều vì liều phải do bác sĩ chọn theo cân nặng, chức năng thận, dị ứng và thuốc bạn đang dùng.</p>",
    table(["Hướng dẫn", "Lựa chọn đầu tiên"], [
        ["<b>Bộ Y tế 2015</b> (Quyết định 708)", "Bộ ba có clarithromycin <b>chỉ dùng ở nơi vi khuẩn kháng thuốc này dưới 20%</b>. Nơi kháng nhiều hơn: <b>4 thuốc có bismuth, 14 ngày</b>"],
        ["<b>VNAGE 2022</b> (Việt Nam)", "<b>4 thuốc có bismuth, 14 ngày</b> (PPI, bismuth, tetracycline, metronidazole). Không dùng bộ ba có clarithromycin"],
        ["<b>ASEAN 2026</b> (đồng thuận Bangkok II, có chuyên gia Việt Nam)", "<b>4 thuốc có bismuth, 14 ngày</b>. Nhóm thuốc giảm acid mới (PCAB) có nhiều hứa hẹn. Ai điều trị xong cũng cần kiểm tra lại"],
        ["<b>Đài Bắc II 2025</b> (đồng thuận toàn cầu)", "<b>4 thuốc có bismuth, 14 ngày</b>"],
        ["<b>ACG 2024</b> (Hoa Kỳ)", "<b>4 thuốc có bismuth, 14 ngày</b>. Chỉ dùng clarithromycin khi đã biết vi khuẩn còn nhạy"],
        ["<b>JSGE 2026</b> (Nhật Bản)", "Phác đồ có thuốc giảm acid thế hệ mới (vonoprazan); thử độ nhạy với clarithromycin trước nếu làm được"],
    ]),
    "<p>Phần lớn hướng dẫn mới gặp nhau ở một điểm: <b>4 thuốc có bismuth, uống 14 ngày</b>. Phác đồ này cũng hợp với Việt Nam: "
    "tỉ lệ kháng clarithromycin ở nước ta khoảng <b>34%</b>, vượt mốc 20% của Bộ Y tế, nên cả hai tài liệu Việt Nam đều dẫn tới cùng lựa chọn. "
    "Vi khuẩn cũng kháng metronidazole nhiều (khoảng 69%), nhưng khi uống đủ 4 thuốc, đủ 14 ngày, phần lớn thử nghiệm trong nước "
    "vẫn đạt tỉ lệ sạch vi khuẩn <b>từ 90% trở lên</b> (VNAGE).</p>",
    h3("khi-that-bai", "Khi lần đầu không thành công"),
    ul([
        "<b>Thất bại lần một</b>: bác sĩ đổi sang phác đồ khác, không lặp lại kháng sinh cũ đã thất bại. Bộ Y tế và VNAGE có phác đồ chứa levofloxacin cho tình huống này.",
        "<b>Thất bại lần hai</b>: nên <b>nuôi cấy vi khuẩn và làm kháng sinh đồ</b> trước khi uống tiếp (Bộ Y tế, VNAGE).",
        "<b>Đã uống rất đúng mà vẫn thất bại</b>: VNAGE khuyên tạm dừng, chuyển sang theo dõi, chờ phác đồ hiệu quả hơn. "
        "Uống thêm nhiều đợt kháng sinh chỉ làm vi khuẩn kháng thuốc mạnh hơn.",
    ]),

    h2(6, "uong-thuoc-dung-cach", "Uống thuốc thế nào để thành công ngay lần đầu?"),
    "<p>Lần điều trị đầu tiên có cơ hội thành công cao nhất. Bỏ thuốc giữa chừng là lý do thường gặp khiến vi khuẩn kháng thuốc.</p>",
    fig("hp-uong-thuoc.svg", "Sáu lưu ý khi uống thuốc diệt HP bốn thuốc có bismuth", "Uống thuốc diệt HP đúng cách. " + GRAPHIC),
    ul([
        "<b>Trước khi bắt đầu</b>, báo bác sĩ nếu bạn dị ứng thuốc (nhất là penicillin), có bệnh gan, thận, đang uống thuốc chống đông, "
        "thuốc tim, thuốc động kinh, hoặc có thể đang mang thai.",
        "<b>Đúng lúc</b>: thuốc giảm acid (PPI) uống 30 phút trước bữa sáng và bữa tối; kháng sinh uống cùng bữa ăn, liều thứ tư (nếu có) uống trước khi ngủ (VNAGE).",
        "<b>Uống với một ly nước đầy</b>. Phác đồ có tetracycline cần <b>cách sữa, thực phẩm giàu canxi</b> ít nhất 1 giờ trước hoặc 2 giờ sau; "
        "uống tách khỏi thuốc trung hòa acid, viên sắt, viên kẽm.",
        "<b>Không uống rượu bia</b> trong suốt đợt thuốc và ít nhất 3 ngày sau khi ngưng, vì metronidazole có thể gây nôn, đau đầu, đỏ bừng mặt. "
        "<b>Không hút thuốc</b>: hút thuốc có thể làm giảm khả năng sạch vi khuẩn.",
        "<b>Tránh nắng gắt</b>: tetracycline làm da dễ cháy nắng.",
        "<b>Quên một liều</b>: bỏ qua liều đó, uống liều sau đúng giờ, không uống gấp đôi. Quên hơn 4 liều thì gọi lại bác sĩ.",
    ]),
    table(["Tác dụng phụ", "Nên làm gì?"], [
        ["Lưỡi sẫm màu, <b>phân sẫm màu</b>", "Do bismuth, vô hại và hết sau khi ngưng. Khác với phân đen như nhựa đường, dính, hôi: cần đi khám ngay"],
        ["Buồn nôn, đắng miệng, đi ngoài lỏng nhẹ", "Thường chịu được; gọi bác sĩ nếu nặng. Đừng tự bỏ thuốc. Men vi sinh có thể giúp giảm khó chịu (JSGE 2026)"],
        ["Tê bì tay chân, nhìn mờ, co giật", "<b>Ngưng thuốc</b> và liên hệ bác sĩ ngay"],
        ["Phát ban, sưng mặt môi, khó thở", "<b>Ngưng thuốc</b>, gọi 115 nếu khó thở"],
    ]),

    h2(7, "kiem-tra-lai", "Kiểm tra lại và phòng nhiễm lại"),
    h3("kiem-tra-sau-dieu-tri", "Mọi người đều cần kiểm tra lại"),
    "<p>VNAGE khuyên <b>tất cả</b> người đã điều trị làm xét nghiệm kiểm tra. Cách thường dùng là <b>test thở</b>, "
    "thực hiện khi đã ngưng kháng sinh và bismuth ít nhất 4 tuần, ngưng PPI ít nhất 2 tuần. "
    "Người bị <b>loét dạ dày</b>, có tổn thương nghi ngờ hoặc tổn thương tiền ung thư cần <b>nội soi lại</b>, không chỉ test thở.</p>",
    h3("phong-lay", "HP lây thế nào và phòng ra sao?"),
    "<p>HP lây chủ yếu qua đường miệng – miệng và phân – miệng, nhất là trong gia đình: có nhà tới <b>80%</b> thành viên cùng nhiễm. "
    "Tại Việt Nam, sau khi điều trị thành công, tỉ lệ HP xuất hiện trở lại được ghi nhận tới 23% sau 12 tháng. Để giảm nguy cơ:</p>",
    ul([
        "Rửa tay bằng xà phòng trước khi ăn, trước khi nấu ăn và sau khi đi vệ sinh.",
        "Ăn chín, uống sôi, dùng nguồn nước sạch.",
        "<b>Không mớm cơm</b>, không nhai thức ăn cho trẻ nhỏ.",
        "Dùng riêng bát đũa, bàn chải; có đũa gắp chung. VNAGE cho rằng lây qua đũa có lẽ rất hiếm, nhưng đây vẫn là thói quen vệ sinh tốt.",
    ]),
    h3("ca-nha-xet-nghiem", "Cả nhà có cần xét nghiệm cùng lúc?"),
    "<p>Không bắt buộc, nhưng đây là điểm các hướng dẫn đang thay đổi. Hướng dẫn Hoa Kỳ (ACG 2024) khuyên xét nghiệm và điều trị cho <b>người lớn sống cùng nhà</b> với người nhiễm. "
    "Đồng thuận Đài Bắc II (2025) coi cách làm theo gia đình là hướng có thể hữu ích. "
    "Gộp các nghiên cứu nhỏ cho thấy khi cả nhà cùng điều trị, vi khuẩn sạch nhiều hơn và ít tái nhiễm hơn, nhưng bằng chứng còn hạn chế.</p>",
    "<p>Nếu chưa thể làm cho cả nhà, hãy ưu tiên theo thứ tự:</p>",
    ul([
        "<b>Cha mẹ, anh chị em ruột, con</b> của người bị ung thư dạ dày: nhóm có bằng chứng chắc nhất là điều trị giúp giảm ung thư.",
        "Người đang có <b>triệu chứng dạ dày</b>.",
        "Vợ, chồng và người lớn ăn ở cùng, khi trong nhà có người <b>đã sạch vi khuẩn rồi lại nhiễm</b>.",
    ]),
    "<p>Trẻ em có chỉ định riêng, cần hỏi bác sĩ nhi khoa.</p>",
])
F2 = [
    ("HP dương tính có phải là bị ung thư không?", "Không. HP dương tính chỉ cho biết dạ dày đang có vi khuẩn. Khoảng 1–3% người nhiễm bị ung thư dạ dày, thường sau nhiều năm. Muốn biết niêm mạc có tổn thương hay không, cần nội soi khi có chỉ định."),
    ("Có HP nhưng không đau, có cần chữa không?", "Tùy từng người. Nên điều trị nếu bạn từng bị loét, có người thân ruột thịt bị ung thư dạ dày, hoặc đã có viêm teo, chuyển sản ruột. Người khỏe mạnh không thuộc nhóm trên có thể điều trị sau khi bác sĩ giải thích lợi ích, tác dụng phụ và nguy cơ kháng thuốc."),
    ("Dị ứng penicillin có diệt HP được không?", "Được. Phác đồ 4 thuốc có bismuth với tetracycline và metronidazole không chứa penicillin. Quan trọng là báo rõ tiền sử dị ứng trước khi được kê đơn."),
    ("Vì sao đã uống thuốc mà xét nghiệm máu vẫn dương tính?", "Xét nghiệm máu tìm kháng thể, là dấu vết của lần nhiễm trước, nên có thể dương tính rất lâu dù vi khuẩn đã hết. Muốn kiểm tra sau điều trị, hãy dùng test thở hoặc xét nghiệm trên mẫu sinh thiết."),
    ("Nghệ, tỏi, men vi sinh có diệt được HP không?", "Chưa có bằng chứng cho thấy các sản phẩm này thay được kháng sinh. Men vi sinh có thể giúp giảm tác dụng phụ khi dùng cùng phác đồ, nhưng không dùng một mình để diệt HP."),
    ("Diệt HP xong có cần nội soi nữa không?", "Người có loét dạ dày, viêm teo hoặc chuyển sản ruột lan rộng, loạn sản, hoặc từng cắt ung thư dạ dày qua nội soi vẫn cần soi lại theo hẹn. Người khác theo lịch tầm soát chung."),
]

# ================================================================ 3. VIÊM TEO, CHUYỂN SẢN RUỘT, LOẠN SẢN
B3 = "".join([
    "<p>Cầm phiếu giải phẫu bệnh ghi “viêm teo”, “chuyển sản ruột” (còn gọi là “dị sản ruột”) hay “loạn sản”, "
    "nhiều người nghĩ mình sắp bị ung thư. Thực tế, <b>cả ba đều chưa phải ung thư</b>, và phần lớn người bị viêm teo hoặc chuyển sản ruột "
    "sẽ không bao giờ bị ung thư dạ dày: tính trung bình, mỗi năm chỉ khoảng <b>2 trên 1.000 người</b> có chuyển sản ruột tiến triển thành ung thư.</p>",
    "<p>Điều đó không có nghĩa là nên bỏ qua. Những thay đổi này cho biết niêm mạc dạ dày đã bị tổn thương lâu ngày, "
    "và một nhóm nhỏ có nguy cơ cao cần được theo dõi đúng cách. Bài viết giúp bạn đọc phiếu kết quả, biết mình thuộc nhóm nào "
    "và bao lâu cần nội soi lại.</p>",
    box("info", "Ba điều nên biết trước",
        ul([
            "Việc quan trọng nhất là <b>xét nghiệm và điều trị vi khuẩn HP</b>, sau đó kiểm tra lại chắc chắn đã sạch.",
            "<b>Tổn thương nhẹ, chỉ ở hang vị</b> và không có yếu tố nguy cơ: thường <b>không cần</b> soi lại định kỳ.",
            "<b>Tổn thương lan rộng, thể không hoàn toàn, hoặc gia đình có người bị ung thư dạ dày</b>: cần soi lại mỗi 1–3 năm. "
            "<b>Loạn sản</b> cần được đánh giá lại sớm hơn.",
        ])),
    fig("tut-chuoi-tien-trien.svg", "Chuỗi thay đổi của niêm mạc dạ dày: viêm mạn, viêm teo, chuyển sản ruột, loạn sản, ung thư", "Từ viêm mạn đến ung thư dạ dày. Đồ họa: Family Doctor, hình sơ họa"),

    h2(1, "doc-phieu-giai-phau-benh", "Đọc phiếu giải phẫu bệnh"),
    table(["Trên phiếu ghi", "Nghĩa là"], [
        ["<b>Viêm dạ dày mạn tính</b>, “hoạt động” hoặc “không hoạt động”", "Niêm mạc viêm lâu ngày, hay gặp nhất là do HP. “Hoạt động” nghĩa là đang có tế bào viêm cấp"],
        ["<b>Viêm teo</b>", "Các tuyến tiết acid và men tiêu hóa mất dần, niêm mạc mỏng đi"],
        ["<b>Chuyển sản ruột / dị sản ruột</b> (GIM)", "Tế bào dạ dày được thay bằng tế bào giống ở ruột. Là phản ứng của niêm mạc với tổn thương kéo dài, <b>chưa phải ung thư</b>"],
        ["Chuyển sản ruột <b>hoàn toàn</b>", "Giống ruột non; nguy cơ thấp hơn"],
        ["Chuyển sản ruột <b>không hoàn toàn</b>", "Giống đại tràng; nguy cơ cao gấp khoảng 3–5 lần so với thể hoàn toàn"],
        ["<b>Loạn sản độ thấp</b> / không xác định loạn sản", "Tế bào đã bất thường hoặc chưa kết luận được. Cần soi lại kỹ"],
        ["<b>Loạn sản độ cao</b>", "Rất bất thường, sát với ung thư. Cần được đánh giá và cắt bỏ sớm"],
        ["<b>OLGA, OLGIM</b> từ 0 đến IV", "Điểm về mức độ và độ lan rộng của viêm teo, chuyển sản ruột. <b>III–IV là nguy cơ cao</b>"],
        ["<b>Kimura</b> C1–C3, O1–O3 (phiếu nội soi)", "Mức độ teo nhìn thấy khi soi. Từ <b>C3 trở lên</b> được xem là lan rộng"],
    ]),
    "<p>Nếu phiếu của bạn chỉ ghi “chuyển sản ruột” mà không nói rõ vị trí hay thể hoàn toàn, hãy hỏi lại bác sĩ. "
    "Hai thông tin đó quyết định lịch theo dõi.</p>",

    h2(2, "nguy-co-thanh-ung-thu", "Nguy cơ thành ung thư là bao nhiêu?"),
    "<p>Theo tổng hợp của Hội Tiêu hóa Hoa Kỳ (AGA 2020), người có chuyển sản ruột có nguy cơ bị ung thư dạ dày khoảng "
    "<b>0,16% mỗi năm</b>, tức khoảng <b>1,6% sau 10 năm</b>. Tổng quan năm 2026 đưa ra con số tương tự, 0,18–0,25% mỗi năm. "
    "Nguy cơ này không chia đều mà tập trung ở những người có các đặc điểm sau:</p>",
    table(["Đặc điểm", "Nguy cơ so với người không có đặc điểm đó"], [
        ["Có <b>người thân bậc một</b> (cha mẹ, anh chị em ruột, con) bị ung thư dạ dày", "Khoảng <b>4,5 lần</b>"],
        ["Chuyển sản ruột <b>thể không hoàn toàn</b>", "Khoảng <b>3–5 lần</b>"],
        ["<b>Lan rộng</b>: có cả ở hang vị lẫn thân vị", "Khoảng <b>2 lần</b>"],
        ["Viêm teo, chuyển sản ruột ở mức nặng (OLGA, OLGIM III–IV)", "Cao rõ rệt trong nhiều nghiên cứu"],
        ["Còn nhiễm HP, đang hút thuốc lá", "Làm tổn thương tiếp tục tiến triển"],
    ]),
    "<p><b>Loạn sản</b> thì khác hẳn. Với loạn sản độ cao, theo ACG 2025, khoảng <b>một phần tư</b> số người được phát hiện có ung thư xâm lấn "
    "trong vòng 12 tháng. Với loạn sản độ thấp hoặc chưa xác định, tới 30% được xếp lại ở mức nặng hơn khi đánh giá kỹ.</p>",

    h2(3, "bao-lau-noi-soi-lai", "Bao lâu cần nội soi lại?"),
    "<p><b>Bộ Y tế</b> hiện chưa có lịch riêng cho viêm teo và chuyển sản ruột; hướng dẫn năm 2020 chỉ nêu người viêm loét dạ dày mạn tính, "
    "nhiễm HP “cần theo dõi thường xuyên”. Vì vậy, tài liệu gần nhất với người Việt là đồng thuận của Hội Khoa học Tiêu hóa Việt Nam "
    "(<b>VNAGE 2022</b>), kết hợp với các hướng dẫn quốc tế mới:</p>",
    fig("tut-lich-soi-lai.svg", "Lịch nội soi lại theo mức độ viêm teo, chuyển sản ruột và loạn sản", "Bao lâu nội soi lại? " + GRAPHIC),
    h3("so-sanh-huong-dan", "Các hướng dẫn khuyên thế nào?"),
    table(["Hướng dẫn", "Ai cần soi lại, bao lâu một lần?"], [
        ["<b>Việt Nam</b> (VNAGE 2022)", "Viêm teo hoặc chuyển sản ruột <b>nặng, lan rộng</b>, hoặc <b>thể không hoàn toàn</b>: tiếp tục nội soi theo dõi sau khi đã diệt HP, <b>1–3 năm</b> một lần tùy nguy cơ"],
        ["<b>Châu Âu</b> (MAPS III 2025)", "Lan rộng hoặc OLGA/OLGIM III–IV: <b>3 năm</b>; nếu thêm tiền sử gia đình: 1–2 năm. Chỉ ở hang vị nhưng có người thân mắc bệnh, thể không hoàn toàn hoặc HP chưa sạch: <b>3 năm</b>. Nhẹ đến vừa, chỉ ở hang vị, không có yếu tố nguy cơ: <b>không cần</b>"],
        ["<b>Hoa Kỳ</b> (ACG 2025)", "Lan ra thân vị, thể không hoàn toàn, tổn thương nặng, có người thân bậc một mắc bệnh, hoặc đến từ vùng có nhiều ca mắc như Đông Á: cân nhắc <b>3 năm</b>. Nguy cơ thấp: không khuyên soi định kỳ"],
        ["<b>Châu Á – Thái Bình Dương</b> (APAGE 2025)", "OLGIM III–IV: <b>2 năm</b>. OLGIM II: 3 năm"],
    ]),
    "<p>Điểm chung rất rõ: <b>lan rộng thì theo dõi, nhẹ và khu trú thì không cần soi mỗi năm</b>. "
    "Theo MAPS III, nhóm nhẹ và khu trú này chiếm phần lớn số người gặp trong thực tế.</p>",
    box("warn", "Soi dày hơn không đồng nghĩa với an toàn hơn",
        "<p>Nhiều người soi lại mỗi 3–6 tháng vì lo lắng. Với tổn thương nhẹ, việc này không có trong khuyến cáo nào ở trên, tốn kém và gây khó chịu. "
        "Quan trọng hơn là <strong>một lần soi kỹ</strong>, lấy đủ mẫu ở hang vị và thân vị, để biết đúng mức nguy cơ của bạn. "
        "Nếu có triệu chứng mới như sụt cân, nuốt nghẹn, đi ngoài phân đen, hãy đi khám ngay, không chờ tới hẹn.</p>"),

    h2(4, "loan-san", "Khi phiếu ghi loạn sản"),
    ul([
        "<b>Nhờ đọc lại tiêu bản</b>: ACG 2025 khuyên mẫu nghi loạn sản nên được một bác sĩ giải phẫu bệnh chuyên về tiêu hóa xem lại, vì có thể nhầm với viêm nặng.",
        "<b>Nội soi lại bằng máy có chế độ tăng cường hình ảnh</b>, do người có kinh nghiệm thực hiện (VNAGE, MAPS III, ACG).",
        "<b>Nhìn thấy tổn thương</b>: nên cắt bỏ qua nội soi để vừa điều trị vừa có kết quả chính xác.",
        "<b>Không nhìn thấy tổn thương</b>: soi lại sau <b>6 tháng</b> với loạn sản độ cao, <b>12 tháng</b> với loạn sản độ thấp (VNAGE và MAPS III giống nhau).",
        "<b>Diệt HP</b> nếu còn nhiễm.",
    ]),
    f"<p>Nếu mẫu cắt ra là ung thư rất sớm, nhiều trường hợp chỉ cần cắt qua nội soi là đủ. Xem bài {a(S5, 'Ung thư dạ dày: chẩn đoán và điều trị')}.</p>",

    h2(5, "viec-nen-lam", "Nên làm gì ngay bây giờ?"),
    ul([
        f"<b>Xét nghiệm và diệt HP</b>, rồi kiểm tra lại. Đây là khuyến cáo mạnh của ACG 2025 và MAPS III (xem bài {a(S2, 'Vi khuẩn HP')}).",
        "<b>Bỏ thuốc lá.</b> Hạn chế rượu bia.",
        "<b>Ăn nhạt</b>, bớt dưa muối, cá khô, mắm, thịt hun khói; ăn nhiều rau và trái cây tươi.",
        "<b>Không tự uống aspirin, vitamin liều cao, “thuốc tái tạo niêm mạc”</b> để ngừa ung thư. ACG 2025 không khuyến cáo aspirin, "
        "thuốc kháng viêm hay chất chống oxy hóa cho mục đích này. Người đang dùng aspirin vì bệnh tim mạch thì tiếp tục theo chỉ định.",
        f"<b>Không tự ngưng thuốc giảm acid</b> nếu đang cần; hãy hỏi bác sĩ xem còn phải uống không (đọc thêm: {PPI}).",
        "<b>Giữ phiếu nội soi, hình ảnh và phiếu giải phẫu bệnh</b>; chụp lại và mang theo mỗi lần khám.",
    ]),
    h3("co-hoi-phuc-khong", "Viêm teo và chuyển sản ruột có hồi phục được không?"),
    "<p>Viêm giảm rõ sau khi sạch HP, và viêm teo hoặc chuyển sản ruột <b>nhẹ</b> có thể cải thiện ở một số người. Tổn thương đã nặng, lan rộng thì ít khi trở lại hoàn toàn bình thường. "
    "Mục tiêu thực tế là <b>ngăn không cho tiến triển</b> và phát hiện sớm nếu có thay đổi xấu.</p>",

    h2(6, "polyp-va-viem-tu-mien", "Polyp dạ dày và viêm dạ dày tự miễn"),
    table(["Loại polyp", "Cách xử trí thường gặp (ACG 2025)"], [
        ["<b>Polyp tuyến đáy vị</b>: nhỏ, hay gặp, có thể liên quan việc uống PPI lâu dài", "Lành tính, thường không cần cắt nếu nhỏ. Rất nhiều polyp ở người trẻ thì cần tìm bệnh di truyền"],
        ["<b>Polyp tăng sản</b>: hay đi cùng HP, viêm teo", "Phần lớn lành; tới 2% có thể hóa ác, chủ yếu khi trên 10 mm. Nên diệt HP, cân nhắc cắt polyp trên 10 mm"],
        ["<b>U tuyến (adenoma)</b>", "Nên cắt hết, bất kể kích thước, và soi lại trong vòng 12 tháng"],
    ]),
    "<p><b>Viêm dạ dày tự miễn</b> xảy ra khi hệ miễn dịch tấn công tế bào tiết acid ở thân vị. Bệnh gặp ở nữ nhiều gấp khoảng 3 lần nam, "
    "hay kèm bệnh tuyến giáp, thiếu sắt và thiếu vitamin B12. MAPS III khuyên nội soi khoảng 3 năm một lần; ACG 2025 cho rằng nên quyết định theo từng người. "
    "Nếu bạn viêm teo chủ yếu ở thân vị mà không có HP, hãy hỏi bác sĩ về bệnh này.</p>",

    h2(7, "cau-hoi-cho-bac-si", "Câu hỏi nên mang theo khi tái khám"),
    ul([
        "Viêm teo, chuyển sản ruột của tôi ở hang vị, thân vị hay cả hai?",
        "Thể hoàn toàn hay không hoàn toàn? Mức Kimura, OLGA hoặc OLGIM là bao nhiêu?",
        "Lần này đã lấy mẫu ở những vị trí nào? (MAPS III khuyên ít nhất 2 mẫu ở hang vị và 2 mẫu ở thân vị, để riêng hai lọ.)",
        "Tôi có HP không? Khi nào kiểm tra lại?",
        "Tôi nên nội soi lại khi nào và ở đâu có nội soi tăng cường hình ảnh?",
        "Người thân của tôi có cần xét nghiệm HP hoặc nội soi không?",
    ]),
])
F3 = [
    ("Chuyển sản ruột có phải ung thư không?", "Không. Đây là thay đổi của niêm mạc do tổn thương kéo dài. Khoảng 2 trên 1.000 người có chuyển sản ruột tiến triển thành ung thư mỗi năm. Nguy cơ cao hơn nếu tổn thương lan rộng, thể không hoàn toàn hoặc gia đình có người mắc bệnh."),
    ("Chuyển sản ruột có chữa hết được không?", "Chưa có thuốc nào được các hướng dẫn khuyến cáo để làm mất chuyển sản ruột. Diệt HP, bỏ thuốc lá và ăn nhạt giúp giảm nguy cơ tiến triển; một số trường hợp nhẹ có thể cải thiện theo thời gian."),
    ("Tôi bị viêm teo nhẹ ở hang vị, có cần soi mỗi năm không?", "Thường là không. Nếu tổn thương nhẹ, chỉ ở hang vị, đã sạch HP và gia đình không có người bị ung thư dạ dày, hướng dẫn châu Âu (MAPS III) không khuyên soi định kỳ. Hướng dẫn Hoa Kỳ (ACG 2025) thận trọng hơn với người đến từ vùng có nhiều ca mắc, có thể cân nhắc soi mỗi 3 năm. Không hướng dẫn nào khuyên soi mỗi năm cho nhóm này. Hãy hỏi bác sĩ đã soi cho bạn để chắc chắn."),
    ("Bị viêm teo hoặc chuyển sản ruột nên kiêng ăn gì?", "Hạn chế đồ mặn, dưa muối, cá khô, mắm, đồ hun khói và rượu bia; bỏ thuốc lá. Ăn nhiều rau, trái cây tươi, đủ đạm. Không cần kiêng khem quá mức hay ăn toàn cháo lâu dài."),
    ("Loạn sản độ cao có phải mổ cắt dạ dày không?", "Thường không cần ngay. Nếu nhìn thấy tổn thương, bác sĩ ưu tiên cắt qua nội soi. Kết quả giải phẫu bệnh của mẫu cắt sẽ quyết định có cần điều trị thêm hay không."),
    ("Con tôi có cần đi nội soi không nếu tôi bị chuyển sản ruột?", "Chuyển sản ruột ở cha mẹ chưa phải lý do để con nội soi sớm. Điều cần lưu ý là HP có thể lây trong gia đình, và nếu bạn từng bị ung thư dạ dày thì người thân ruột thịt nên hỏi bác sĩ về xét nghiệm HP và nội soi."),
]

# ================================================================ 4. TẦM SOÁT
B4 = "".join([
    "<p>Tầm soát là kiểm tra <b>khi bạn đang khỏe, chưa có triệu chứng</b>, để tìm ung thư ở giai đoạn sớm hoặc những thay đổi có thể dẫn tới ung thư. "
    "Với dạ dày, cách làm chính là <b>nội soi</b>. Tại Hàn Quốc, chương trình nội soi định kỳ từ 40 tuổi đi cùng với việc "
    "giảm khoảng <b>41%</b> nguy cơ tử vong vì ung thư dạ dày ở người có tham gia.</p>",
    f"<p>Nếu bạn <b>đang</b> sụt cân, nuốt nghẹn, nôn kéo dài, thiếu máu, đi ngoài phân đen hoặc khó tiêu kéo dài, bạn cần đi khám để chẩn đoán chứ không phải tầm soát, "
    f"ở bất kỳ tuổi nào (xem bài {a(S1, 'Ung thư dạ dày: dấu hiệu, nguyên nhân')}).</p>",
    box("info", "Bộ Y tế khuyên gì?",
        "<p>Hướng dẫn chẩn đoán và điều trị ung thư dạ dày (Quyết định 3127/QĐ-BYT, 2020) nêu rõ Việt Nam <strong>chưa có chương trình tầm soát quốc gia</strong>, nhưng:</p>"
        + ul([
            "<b>Có tiền sử gia đình</b>: nội soi thường xuyên <b>từ 40 tuổi trở lên</b>.",
            "<b>Viêm loét dạ dày mạn tính, nhiễm HP</b>: cần theo dõi thường xuyên.",
            "<b>Người còn lại</b>: nếu có điều kiện, nội soi kiểm tra <b>từ 45–50 tuổi</b>.",
        ])),
    fig("tsdd-bat-dau.svg", "Tuổi bắt đầu nội soi tầm soát ung thư dạ dày theo mức nguy cơ", "Bắt đầu nội soi dạ dày từ khi nào? " + GRAPHIC),

    h2(1, "tu-may-tuoi", "Bắt đầu từ mấy tuổi?"),
    h3("nguoi-nguy-co-cao", "Người có nguy cơ cao hơn"),
    ul([
        "<b>Cha mẹ, anh chị em ruột hoặc con bị ung thư dạ dày</b>: Bộ Y tế khuyên nội soi từ 40 tuổi. Hướng dẫn châu Âu (MAPS III 2025) gợi ý "
        "xét nghiệm và điều trị HP ngay từ <b>20–30 tuổi</b>, nội soi từ 45 tuổi <b>hoặc sớm hơn 10 năm</b> so với tuổi người thân được chẩn đoán, tùy mốc nào đến trước. "
        "Ví dụ: cha bị bệnh lúc 46 tuổi thì con nên hỏi bác sĩ về nội soi từ khoảng 36 tuổi.",
        f"<b>Đã biết có viêm teo, chuyển sản ruột lan rộng hoặc loạn sản</b>: theo lịch riêng, xem bài {a(S3, 'Viêm teo, chuyển sản ruột, loạn sản dạ dày')}.",
        "<b>Nhiều người trong nhà mắc ung thư dạ dày</b>, hoặc có người mắc thể lan tỏa trước 50 tuổi: cần tư vấn di truyền tại trung tâm chuyên sâu.",
        "<b>Nhiễm HP, hút thuốc, ăn mặn, nam giới trên 40 tuổi</b>: càng nhiều yếu tố, càng nên nội soi sớm một lần để đánh giá.",
    ]),
    h3("the-gioi", "Các nước khuyên thế nào?"),
    table(["Nơi ban hành", "Ai nên được tầm soát?"], [
        ["<b>Việt Nam</b> (Bộ Y tế 2020)", "Từ <b>40</b> tuổi nếu có tiền sử gia đình; <b>45–50</b> tuổi với người còn lại, nếu có điều kiện"],
        ["<b>Hàn Quốc</b>", "Từ <b>40</b> tuổi, nội soi mỗi <b>2 năm</b> (chương trình quốc gia từ 2002)"],
        ["<b>Nhật Bản</b>", "Từ <b>50</b> tuổi, nội soi hoặc chụp X-quang dạ dày mỗi <b>2 năm</b>"],
        ["<b>Trung Quốc</b> (2024)", "Trên <b>40</b> tuổi, nhiễm HP và có thêm yếu tố nguy cơ"],
        ["<b>Châu Âu</b> (MAPS III 2025)", "Theo số ca mắc của từng vùng: vùng cao mỗi 2–3 năm, vùng trung bình có thể mỗi 5 năm, vùng thấp không tầm soát đại trà"],
        ["<b>Hoa Kỳ</b> (ACG 2025)", "Chưa đủ bằng chứng để khuyến cáo tầm soát bằng nội soi cho cộng đồng"],
    ]),
    "<p>Vì sao khác nhau? Vì nơi nào càng nhiều người mắc bệnh thì tầm soát càng có lợi. Theo số liệu Bộ Y tế trích dẫn (11,38 ca trên 100.000 dân), "
    "Việt Nam ở mức <b>trung bình</b> theo cách xếp của châu Âu. Vì vậy, trọng tâm hiện nay là <b>người có nguy cơ cao</b>, "
    "không phải yêu cầu tất cả mọi người đi soi.</p>",

    h2(2, "bao-lau-mot-lan", "Bao lâu nội soi một lần?"),
    "<p>Bộ Y tế chưa quy định khoảng cách cụ thể cho người khỏe mạnh. Kết quả của <b>lần soi đầu tiên</b> là căn cứ tốt nhất để hẹn lần sau:</p>",
    table(["Kết quả lần soi đầu", "Lần sau (trao đổi với bác sĩ)"], [
        ["Bình thường, không có HP, gia đình không ai mắc bệnh", "Chưa có lịch thống nhất cho người Việt. Hàn Quốc và Nhật Bản soi mỗi 2 năm; châu Âu gợi ý khoảng 5 năm ở vùng nguy cơ trung bình"],
        ["Có HP, niêm mạc không teo hoặc teo nhẹ ở hang vị", "Điều trị và kiểm tra lại HP; thường không cần soi mỗi năm"],
        ["Viêm teo, chuyển sản ruột lan rộng hoặc thể không hoàn toàn", "Mỗi <b>1–3 năm</b> (VNAGE 2022)"],
        ["Gia đình có người thân bậc một mắc bệnh", "Nội soi đều đặn từ 40 tuổi; dày hơn (1–2 năm) nếu niêm mạc đã tổn thương lan rộng"],
        ["Loạn sản", "Đánh giá lại sớm, trong 6–12 tháng hoặc cắt ngay nếu thấy tổn thương"],
    ]),
    "<p>Tầm soát đều có lợi hơn tầm soát một lần. Trong nghiên cứu tại Hàn Quốc, nguy cơ tử vong giảm khoảng <b>40%</b> ở người từng tầm soát một lần, "
    "<b>68%</b> ở người tầm soát hai lần và <b>81%</b> ở người tầm soát từ ba lần. "
    "MAPS III gợi ý ngừng tầm soát sau <b>80 tuổi</b>, hoặc sớm hơn nếu có bệnh nặng khác.</p>",

    h2(3, "xet-nghiem-nao", "Xét nghiệm nào dùng được, xét nghiệm nào không?"),
    fig("tsdd-lua-chon.svg", "So sánh giá trị của nội soi, test HP, xét nghiệm máu, siêu âm trong tầm soát ung thư dạ dày", "Giá trị của từng xét nghiệm khi tầm soát. " + GRAPHIC),
    ul([
        "<b>Nội soi dạ dày</b>: cách duy nhất vừa nhìn thấy tổn thương nhỏ vừa lấy được mẫu sinh thiết.",
        "<b>Test HP</b>: không tìm ung thư, nhưng tìm ra nguyên nhân có thể điều trị.",
        "<b>Chụp X-quang dạ dày có thuốc cản quang</b>: Nhật Bản vẫn dùng, nhưng nội soi đã dần thay thế. Kết quả bất thường vẫn phải nội soi.",
        "<b>Pepsinogen trong máu</b>: gợi ý niêm mạc bị teo; một số nơi dùng để chọn người cần nội soi. "
        "Nhật Bản không khuyên dùng để tầm soát cộng đồng, ACG 2025 cũng không khuyên dùng dấu ấn trong máu thay nội soi.",
        "<b>CEA, CA 72-4, CA 19-9</b>: <b>không dùng để tầm soát</b>. Bộ Y tế chỉ nêu vai trò theo dõi sau điều trị và tiên lượng.",
        "<b>Siêu âm bụng, CT</b>: không thấy được ung thư dạ dày giai đoạn sớm.",
        "<b>Nội soi viên nang điều khiển bằng từ trường</b>: hướng dẫn Trung Quốc 2024 chấp nhận cho người không thể soi thường. Cách này không lấy được mẫu sinh thiết và không phải nơi nào cũng có.",
    ]),
    box("warn", "Kết quả máu bình thường chưa đủ để yên tâm",
        "<p>Nhiều “gói tầm soát ung thư” chỉ gồm xét nghiệm máu và siêu âm. CEA bình thường ở khoảng <strong>2/3</strong> người đã bị ung thư dạ dày. "
        "Nếu bạn thuộc nhóm nguy cơ cao, hãy hỏi thẳng: gói này <strong>có nội soi dạ dày không</strong>?</p>"),

    h2(4, "loi-ich-rui-ro", "Lợi ích và rủi ro của nội soi tầm soát"),
    table(["Lợi ích", "Điều cần cân nhắc"], [
        ["Phát hiện sớm: tại Hàn Quốc, ung thư giai đoạn sớm trong số ca được mổ tăng từ 28,6% (1995) lên 63,6% (2019)", "Khó chịu, buồn nôn khi soi; đau họng nhẹ sau soi"],
        ["U sớm có thể cắt qua nội soi, không cần mổ", "Chảy máu, thủng: rất hiếm khi chỉ soi và sinh thiết"],
        ["Tìm và điều trị HP, theo dõi viêm teo", "Tác dụng phụ của thuốc an thần; cần người đưa về"],
        ["Giảm nguy cơ tử vong vì ung thư dạ dày", "<b>Có thể bỏ sót</b>: ở vùng nguy cơ cao, khoảng 1 trong 5 ung thư sớm từng bị bỏ sót ở lần soi trong 3 năm trước đó"],
    ]),
    "<p>Vì có thể bỏ sót, <b>chất lượng của lần soi quan trọng không kém việc có đi soi hay không</b>. "
    "Và nếu xuất hiện triệu chứng mới, hãy đi khám lại dù lần soi trước bình thường.</p>",

    h2(5, "chuan-bi", "Chuẩn bị nội soi dạ dày"),
    fig("tsdd-chuan-bi.svg", "Năm bước chuẩn bị nội soi dạ dày", "Chuẩn bị nội soi dạ dày. " + GRAPHIC),
    ul([
        "<b>Báo thuốc đang dùng</b>: thuốc chống đông, chống kết tập tiểu cầu, thuốc đái tháo đường, thuốc tiêm giảm cân. Không tự ngưng.",
        "<b>Hỏi trước về PPI và kháng sinh</b> nếu lần soi này có làm test HP: thường cần ngưng PPI 2 tuần, kháng sinh và bismuth 4 tuần.",
        "<b>Nhịn ăn</b> thường ít nhất 6 giờ. Nơi soi sẽ dặn giờ ngừng uống nước, nhất là khi có tiêm thuốc an thần.",
        "<b>Uống thuốc tan bọt</b> (simethicone) khi được đưa: giúp nhìn rõ niêm mạc.",
        "<b>Soi có an thần</b>: cần người đi cùng; không lái xe, không ký giấy tờ quan trọng trong ngày.",
    ]),

    h2(6, "ca-soi-chat-luong", "Thế nào là một ca nội soi tốt?"),
    "<p>Khảo sát 12 bệnh viện Việt Nam (2018) cho thấy những nơi thường quy dùng <b>thuốc tan bọt</b> phát hiện ung thư sớm nhiều gấp khoảng 1,9 lần, "
    "nơi thường quy dùng <b>nội soi tăng cường hình ảnh</b> nhiều gấp khoảng 2,7 lần. Các tổng quan về MAPS III (2025–2026) nhấn mạnh thêm:</p>",
    ul([
        "Quan sát dạ dày <b>ít nhất 7 phút</b>, chụp ảnh đủ các vùng.",
        "Đánh giá mức độ viêm teo, chuyển sản ruột ngay từ lần soi đầu tiên.",
        "Khi cần đánh giá nguy cơ, lấy <b>ít nhất 2 mẫu ở hang vị và 2 mẫu ở thân vị</b>, để riêng hai lọ.",
    ]),
    "<p>Sau khi soi, hãy hỏi: niêm mạc có teo hay chuyển sản ruột không, ở đâu; có HP không; có lấy sinh thiết không, khi nào có kết quả; và <b>khi nào cần soi lại</b>.</p>",
    "<p>Người từ 45 tuổi cũng đến lúc tầm soát ung thư đại tràng. Có thể hỏi bác sĩ về việc soi dạ dày và đại tràng trong cùng một buổi. "
    f"Đọc thêm: {a(DT_TS, 'Tầm soát ung thư đại tràng')}.</p>",
])
F4 = [
    ("Bao nhiêu tuổi nên nội soi dạ dày lần đầu?", "Theo Bộ Y tế: từ 40 tuổi nếu có tiền sử gia đình, 45–50 tuổi với người còn lại nếu có điều kiện. Nếu đang có triệu chứng khó tiêu, đồng thuận Việt Nam khuyên nội soi với nữ từ 35 và nam từ 40 tuổi; có dấu hiệu báo động thì soi ở mọi tuổi."),
    ("Không đau gì có cần nội soi không?", "Nên cân nhắc nếu bạn từ 45–50 tuổi, hoặc từ 40 tuổi khi gia đình có người mắc bệnh, vì ung thư sớm thường không gây đau. Người trẻ, khỏe mạnh, không có yếu tố nguy cơ thường chưa cần."),
    ("Nội soi dạ dày có đau không, có nên gây mê?", "Soi thường gây buồn nôn, khó chịu vài phút nhưng không đau nhiều. Soi có thuốc an thần dễ chịu hơn và phù hợp với người quá lo lắng, nhưng cần nhịn ăn đúng, có người đưa về và được đánh giá sức khỏe trước."),
    ("Xét nghiệm máu tìm ung thư dạ dày có thay được nội soi không?", "Không. CEA, CA 72-4, CA 19-9 thường bình thường ở giai đoạn sớm. Pepsinogen chỉ gợi ý niêm mạc bị teo. Chưa hướng dẫn nào trong bài khuyên dùng xét nghiệm máu thay nội soi."),
    ("Sau nội soi cần kiêng gì?", "Nếu có gây tê họng, chờ hết tê (khoảng 1 giờ) rồi mới ăn uống để tránh sặc. Hôm đó ăn mềm, tránh đồ quá nóng, rượu bia, nhất là khi có sinh thiết. Đau bụng dữ dội, nôn ra máu, đi ngoài phân đen thì đến bệnh viện ngay."),
    ("Bảo hiểm y tế có chi trả nội soi tầm soát không?", "Quyền lợi này đang thay đổi. Dự thảo nghị định công bố tháng 9/2026 có đề cập việc chi trả sàng lọc một số ung thư, nhưng đến ngày soạn bài (23/12/2026) chưa được ban hành. Hãy hỏi nơi khám hoặc cơ quan bảo hiểm xã hội trước khi làm."),
]

# ================================================================ 5. CHẨN ĐOÁN, GIAI ĐOẠN, ĐIỀU TRỊ
B5 = "".join([
    "<p>Nhận kết quả “ung thư dạ dày” là cú sốc với bất kỳ ai. Điều đầu tiên nên biết: bệnh <b>có cách điều trị ở mọi giai đoạn</b>, "
    "và khi phát hiện sớm, nhiều người khỏi hẳn. Vài ngày đến vài tuần để làm đủ xét nghiệm và hội chẩn thường không làm mất cơ hội điều trị, "
    "trừ khi đang chảy máu, thủng hoặc hẹp tắc dạ dày.</p>",
    "<p>Bài viết lấy hướng dẫn của <b>Bộ Y tế</b> (Quyết định 3127/QĐ-BYT) làm khung, rồi so sánh với hướng dẫn mới của các nước, "
    "để bạn hiểu vì sao bác sĩ chọn cách này mà không phải cách khác. Phác đồ của riêng bạn phải do <b>hội chẩn đa chuyên khoa</b> quyết định.</p>",
    box("info", "Điểm mới 2025–2026",
        ul([
            "<b>Miễn dịch quanh mổ</b>: thêm durvalumab vào hóa trị FLOT trước và sau mổ. Sau 2 năm, 67,4% người bệnh chưa tái phát hoặc tiến triển, "
            "so với 58,5% nếu chỉ hóa trị; theo dõi lâu hơn, nguy cơ tử vong giảm khoảng 22% (thử nghiệm MATTERHORN). NCCN 2026 và ESMO 2026 đã đưa vào hướng dẫn.",
            "<b>Bốn dấu ấn nên xét nghiệm</b> khi bệnh tiến xa hoặc di căn: HER2, PD-L1, MMR/MSI và CLDN18.2 (JGCA 2025, ASCO 2026).",
            "<b>Khối u HER2 dương tính</b> đã kháng trastuzumab: thuốc trastuzumab deruxtecan giảm khoảng 30% nguy cơ tử vong so với phác đồ chuẩn trước đây (DESTINY-Gastric04).",
            "<b>Mổ nội soi</b> cắt phần dưới dạ dày được Nhật Bản (JGCA 2025) khuyến cáo mạnh như một lựa chọn chuẩn.",
            "<b>Bộ Y tế ban hành hướng dẫn dinh dưỡng</b> cho người bệnh ung thư (6/2026), trong đó có việc bồi dưỡng trước mổ.",
        ])),
    fig("utdd-giai-doan.svg", "Các giai đoạn 0, I, II, III, IV của ung thư dạ dày", "Các giai đoạn ung thư dạ dày. Đồ họa: Family Doctor, hình sơ họa"),

    h3("nguon-huong-dan", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nơi ban hành", "Hướng dẫn dùng trong bài"], [
        ["<b>Việt Nam</b>", "Bộ Y tế: chẩn đoán và điều trị ung thư dạ dày (2020); dinh dưỡng cho người bệnh ung thư (6/2026)"],
        ["<b>Châu Á</b>", "Nhật Bản (JGCA 2025), Hàn Quốc (2024), Trung Quốc (CSCO 2023)"],
        ["<b>Châu Âu</b>", "MAPS III 2025 về tổn thương sớm; ESMO 2026"],
        ["<b>Hoa Kỳ</b>", "ACG 2025; NCCN 2026 và ASCO 2026 (theo các bài tổng quan năm 2026)"],
    ]),

    h2(1, "cac-buoc-chan-doan", "Các bước chẩn đoán"),
    fig("utdd-chan-doan.svg", "Năm bước chẩn đoán ung thư dạ dày trước khi điều trị", "Các bước từ nghi ngờ đến kế hoạch điều trị. " + GRAPHIC),
    ul([
        "<b>Nội soi và sinh thiết</b>: giải phẫu bệnh là tiêu chuẩn vàng. Bộ Y tế khuyên lấy 6–8 mẫu để đạt độ chính xác trên 95%.",
        "<b>Chụp CT ngực, bụng và chậu</b>: xem khối u ăn lan đến đâu, có hạch, di căn gan, phổi hay dịch ổ bụng không.",
        "<b>Siêu âm nội soi</b>: đo độ sâu của khối u, hữu ích nhất khi u còn nông và đang cân nhắc cắt qua nội soi.",
        "<b>Nội soi ổ bụng</b>: đưa camera vào bụng qua vết rạch nhỏ để tìm các nốt di căn phúc mạc mà CT có thể không thấy. "
        "Nhờ đó tránh được mở bụng thăm dò không cần thiết (Bộ Y tế). Nhật Bản gợi ý làm khi u tiến triển và nghi di căn phúc mạc.",
        "<b>PET-CT</b>: Bộ Y tế nêu vai trò đánh giá giai đoạn và tìm tái phát. Hàn Quốc coi là xét nghiệm bổ sung, Nhật Bản không khuyên làm thường quy. "
        "Vì vậy không phải ai cũng cần chụp.",
        "<b>CEA, CA 19-9, CA 72-4</b>: lấy mốc trước điều trị để theo dõi về sau. Kết quả bình thường không loại trừ ung thư.",
        "<b>Test HP</b> và <b>đánh giá dinh dưỡng</b>: nên làm ngay từ đầu.",
    ]),

    h2(2, "giai-doan", "Hiểu giai đoạn bệnh"),
    "<p>Giai đoạn dựa trên <b>TNM</b>: khối u ăn sâu đến lớp nào của thành dạ dày (T), lan tới bao nhiêu hạch (N) và đã di căn xa chưa (M). "
    "Giai đoạn chính xác nhất thường chỉ có <b>sau mổ</b>.</p>",
    table(["Giai đoạn", "Hiểu đơn giản"], [
        ["<b>0</b>", "Tế bào ung thư chỉ ở lớp bề mặt, chưa xâm nhập"],
        ["<b>I</b>", "U còn ở niêm mạc, dưới niêm mạc hoặc tới lớp cơ; chưa có hạch, hoặc u nông kèm 1–2 hạch"],
        ["<b>II</b>", "U ăn sâu hơn hoặc có nhiều hạch hơn, nhưng chưa nặng cả hai"],
        ["<b>III</b>", "U ăn sâu, thường đã lan nhiều hạch hoặc dính vào cơ quan bên cạnh"],
        ["<b>IV</b>", "Đã di căn xa: gan, phúc mạc, phổi, xương, hạch ở xa"],
    ]),
    "<p>Bạn cũng sẽ nghe đến <b>“ung thư dạ dày sớm”</b>: u mới ở lớp niêm mạc hoặc dưới niêm mạc (T1). "
    "Ung thư sớm được cắt bỏ có tỉ lệ sống trên 5 năm hơn 95% (ACG 2025).</p>",
    h3("ti-le-song", "Tỉ lệ sống: đọc sao cho đúng?"),
    table(["Mức lan rộng (số liệu Hoa Kỳ, ACS)", "Sống ít nhất 5 năm"], [
        ["Còn khu trú trong dạ dày", "<b>Khoảng 75%</b>"],
        ["Lan tới hạch hoặc mô lân cận", "<b>Khoảng 36%</b>"],
        ["Di căn xa", "<b>Khoảng 7%</b>"],
    ]),
    "<p>Hướng dẫn của Bộ Y tế ghi tỉ lệ sống 5 năm chung là <b>20–25%</b>, còn Hàn Quốc đạt <b>77,5%</b>. "
    "Khác biệt chủ yếu đến từ thời điểm phát hiện: ở Hàn Quốc, phần lớn người được mổ còn ở giai đoạn sớm. "
    "Đây là con số trung bình của hàng nghìn người, không phải dự báo cho riêng bạn; các thuốc mới cũng chưa được phản ánh đầy đủ.</p>",
    h3("doc-phieu", "Những chữ thường gặp trên phiếu giải phẫu bệnh"),
    table(["Ghi trên phiếu", "Nghĩa là"], [
        ["Biệt hóa cao, vừa, kém", "Tế bào ung thư còn giống tế bào bình thường nhiều hay ít. Càng kém biệt hóa, bệnh thường càng dễ lan"],
        ["Tế bào nhẫn, kém kết dính, thể lan tỏa", "Loại có xu hướng lan ngầm trong thành dạ dày, khó thấy ranh giới"],
        ["pT1a, pT1b", "U ở lớp niêm mạc; lớp dưới niêm mạc"],
        ["pT2, pT3, pT4", "U tới lớp cơ; sát mặt ngoài dạ dày; ra mặt ngoài hoặc ăn vào cơ quan bên cạnh"],
        ["pN0, pN1, pN2, pN3", "Không có hạch di căn; 1–2 hạch; 3–6 hạch; từ 7 hạch"],
        ["Số hạch lấy được", "Bộ Y tế yêu cầu vét <b>ít nhất 15 hạch</b> để xếp giai đoạn đúng"],
        ["R0", "Không còn tế bào ung thư ở diện cắt"],
        ["HER2, PD-L1 (CPS), dMMR/MSI-H, CLDN18.2", "Các dấu ấn giúp chọn thuốc nhắm đích, thuốc miễn dịch"],
    ]),

    h2(3, "dieu-tri-theo-giai-doan", "Điều trị theo giai đoạn"),
    fig("utdd-dieu-tri.svg", "Điều trị ung thư dạ dày theo giai đoạn từ rất sớm đến di căn", "Điều trị theo giai đoạn. " + GRAPHIC),

    h2(4, "cat-qua-noi-soi", "Ung thư rất sớm: cắt qua nội soi"),
    "<p>Khi u còn rất nông và hầu như không có khả năng lan tới hạch, bác sĩ có thể cắt trọn khối u qua ống nội soi, giữ nguyên dạ dày. "
    "Kỹ thuật hay dùng là <b>ESD</b> (cắt dưới niêm mạc), vì lấy được cả khối thành một mảnh. Tại Hàn Quốc, tỉ lệ sống sau ESD tương đương phẫu thuật ở nhóm đủ tiêu chuẩn.</p>",
    table(["Tiêu chuẩn của Bộ Y tế", "Điều kiện"], [
        ["<b>Chỉ định chắc chắn</b>", "U ở lớp niêm mạc (T1a), biệt hóa cao, <b>không loét, dưới 2 cm</b>"],
        ["<b>Chỉ định mở rộng</b>", "U T1a và một trong ba: biệt hóa cao, không loét, trên 2 cm; biệt hóa cao, có loét, đến 3 cm; kém biệt hóa, không loét, đến 2 cm"],
        ["<b>Coi là đã cắt triệt căn khi</b>", "Lấy được một khối, diện cắt sạch, không xâm nhập mạch máu và mạch bạch huyết"],
    ]),
    "<p>Các tiêu chuẩn này gần như trùng với Nhật Bản, Hàn Quốc, Trung Quốc và châu Âu. "
    "Nếu mẫu cắt cho thấy u ăn sâu hơn dự kiến, có xâm nhập mạch hoặc diện cắt đáy còn tế bào ung thư, "
    "bạn sẽ được khuyên <b>mổ bổ sung</b>: đó không phải thất bại mà là bước an toàn cần thiết.</p>",
    "<p>Rủi ro chính của ESD là chảy máu và thủng, mỗi loại gặp ở khoảng 4–5% trường hợp; phần lớn xử trí được qua nội soi.</p>",
    h3("soi-lai-sau-cat", "Sau cắt qua nội soi: bao lâu soi lại?"),
    "<p>Phần dạ dày còn lại vẫn có thể sinh u mới: ở Hàn Quốc là 5,8–10,9% sau 5 năm. Vì vậy ai cũng cần <b>nội soi theo hẹn</b> và <b>diệt HP</b>, "
    "giúp giảm hơn một nửa nguy cơ này.</p>",
    table(["Hướng dẫn", "Lịch nội soi sau khi cắt trọn"], [
        ["<b>Bộ Y tế</b> 2020", "Nội soi định kỳ <b>2 tháng</b> một lần"],
        ["<b>Trung Quốc</b> (CSCO 2023)", "Mỗi <b>3–6 tháng</b> trong năm đầu, sau đó thưa dần đến mỗi năm một lần"],
        ["<b>Nhật Bản</b> (JGCA 2025)", "<b>Mỗi năm</b> một lần; nhóm nguy cơ cao hơn có thể mỗi 6 tháng, kèm siêu âm hoặc CT"],
        ["<b>Châu Âu</b> (MAPS III 2025)", "Tùy mức viêm teo, chuyển sản ruột của phần dạ dày còn lại"],
    ]),
    "<p>Lịch của Bộ Y tế dày hơn, đặc biệt hữu ích trong thời gian đầu để kiểm tra vết cắt. Hãy hỏi bác sĩ khi nào lịch của bạn được giãn ra.</p>",

    h2(5, "phau-thuat", "Phẫu thuật"),
    "<p>Với ung thư chưa di căn nhưng không còn đủ điều kiện cắt qua nội soi, <b>phẫu thuật là điều trị chính</b>.</p>",
    ul([
        "<b>Cắt bao nhiêu?</b> Bộ Y tế nêu tiêu chuẩn là cắt <b>ít nhất 2/3 dạ dày</b>. U ở phần dưới thường cắt phần xa dạ dày; "
        "u ở phần trên, thể lan tỏa hoặc lan rộng có thể phải cắt toàn bộ. Bác sĩ nối phần còn lại hoặc thực quản với ruột non để bạn ăn uống được.",
        "<b>Vét hạch D2</b>: lấy hạch quanh dạ dày và dọc các mạch máu lớn, ít nhất 15 hạch. U rất sớm chưa có hạch có thể vét ít hơn (D1, D1+).",
        "<b>Diện cắt đủ xa</b>: Bộ Y tế nêu cách bờ trên khối u ít nhất 6 cm; Nhật Bản 3–5 cm tùy dạng u và kiểm tra diện cắt ngay trong mổ khi cần.",
        "<b>Mổ nội soi hay mổ mở?</b> Nhiều thử nghiệm lớn ở Nhật Bản, Hàn Quốc và Trung Quốc cho thấy mổ nội soi cắt phần xa dạ dày cho kết quả lâu dài tương đương mổ mở, "
        "khi do phẫu thuật viên có kinh nghiệm thực hiện. Mổ robot là lựa chọn khác, chi phí cao hơn.",
        "<b>Biến chứng cần biết</b>: chảy máu, nhiễm trùng, viêm phổi, huyết khối và <b>rò miệng nối</b>. Nên mổ ở nơi thường xuyên làm loại phẫu thuật này.",
    ]),
    h3("chuan-bi-truoc-mo", "Chuẩn bị trước mổ: bồi dưỡng là một phần của điều trị"),
    ul([
        "Người bệnh ung thư dạ dày rất dễ sụt cân. Bộ Y tế (6/2026) khuyên người <b>suy dinh dưỡng hoặc albumin dưới 3,0 g/dl</b> "
        "được nuôi dưỡng trung bình <b>10–14 ngày trước mổ</b>, có thể thực hiện tại nhà. Lùi mổ vì lý do này là có chủ đích.",
        "Hỏi bác sĩ về <b>sữa dinh dưỡng năng lượng cao</b> và công thức có dưỡng chất miễn dịch quanh ngày mổ.",
        "<b>Không nhịn đói quá lâu</b>: ở ca mổ theo kế hoạch, thường được ăn nhẹ đến 6 giờ và uống nước trong đến 2 giờ trước gây mê. "
        "Người bị hẹp môn vị có thể phải nhịn lâu hơn, hãy làm đúng giờ bệnh viện dặn.",
        "<b>Bỏ thuốc lá</b>, tập thở, đi bộ mỗi ngày trong lúc chờ mổ.",
    ]),
    f"<p>Ăn uống và theo dõi sau mổ được viết riêng trong bài {a(S6, 'Sau cắt dạ dày')}.</p>",

    h2(6, "hoa-tri-quanh-mo", "Hóa trị trước và sau mổ: ai cần?"),
    ul([
        "<b>Trước mổ</b>: làm khối u nhỏ lại, diệt sớm tế bào đã lan mà mắt thường không thấy. Bộ Y tế nêu cho u tiến triển tại chỗ còn khả năng mổ, "
        "với phác đồ như ECF hoặc <b>FLOT</b>. FLOT thường gồm 4 đợt trước và 4 đợt sau mổ.",
        "<b>Sau mổ</b>: Bộ Y tế khuyên cho <b>giai đoạn II–III</b> đã vét hạch D2. Lựa chọn thường gặp là <b>XELOX (CAPOX)</b> hoặc <b>TS-1</b> uống trong khoảng 1 năm. "
        "Nhật Bản, Hàn Quốc và Trung Quốc cũng khuyến cáo như vậy.",
        "<b>Giai đoạn I</b>: phần lớn không cần hóa trị sau mổ.",
        "<b>Xạ trị</b>: không dùng cho mọi người. Có vai trò khi diện cắt còn tế bào ung thư, khi vét hạch chưa đủ, hoặc để giảm đau, cầm máu.",
    ]),
    "<p>Thời điểm bắt đầu hóa trị sau mổ do bác sĩ quyết định, khi vết mổ đã lành và bạn ăn uống được.</p>",
    h3("tac-dung-phu", "Tác dụng phụ cần báo sớm"),
    ul([
        "<b>Trước khi bắt đầu</b>: Bộ Y tế (6/2026) yêu cầu xét nghiệm <b>viêm gan B</b>. Người có nguy cơ được uống thuốc phòng để vi rút không bùng phát trong lúc hóa trị.",
        "<b>Tê bì, châm chích bàn tay, bàn chân</b> do oxaliplatin hoặc nhóm taxane: báo để được chỉnh liều.",
        "<b>Tiêu chảy, loét miệng, đỏ rát bàn tay bàn chân</b> do 5-FU hoặc capecitabine. Một số ít người thiếu men DPD có thể ngộ độc rất nặng ngay từ đợt đầu; "
        "Cơ quan Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA) khuyên xét nghiệm gen <b>DPYD</b> trước khi dùng. Hãy hỏi bác sĩ nơi có thể làm.",
        "<b>Thuốc miễn dịch</b> có thể gây viêm ruột, viêm phổi, viêm gan, rối loạn tuyến giáp. Tiêu chảy, khó thở hoặc mệt bất thường đều cần báo.",
    ]),
    box("danger", "Đang hóa trị mà có một trong các dấu hiệu sau, đến bệnh viện ngay",
        ul(["Sốt từ 38°C hoặc rét run (có thể là nhiễm trùng nặng khi bạch cầu thấp).", "Nôn ra máu, đi ngoài phân đen.", "Nôn hoặc tiêu chảy nhiều lần, không uống bù được.",
            "Đau bụng dữ dội, bụng cứng.", "Khó thở, đau ngực, sưng đau một bên chân."])
        + "<p>Gọi <strong>115</strong> khi khó thở, lơ mơ hoặc ngất. Nói rõ với nhân viên y tế rằng bạn <strong>đang hóa trị</strong>.</p>"),
    f"<p>Cách chuẩn bị, xử trí từng tác dụng phụ và ăn uống khi đang truyền thuốc được viết riêng trong bài {a(S7, 'Hóa trị ung thư dạ dày: tác dụng phụ và chăm sóc tại nhà')}.</p>",

    h2(7, "giai-doan-4", "Khi ung thư đã di căn (giai đoạn IV)"),
    "<p>Mục tiêu là sống lâu hơn, ít triệu chứng và giữ chất lượng cuộc sống. Theo Bộ Y tế, hóa trị mang lại lợi ích rõ ràng so với chỉ chăm sóc triệu chứng ở người còn đủ sức. "
    "Ngày nay, thuốc được chọn theo dấu ấn của khối u:</p>",
    table(["Dấu ấn của khối u", "Thuốc có thể được dùng cùng hóa trị"], [
        ["<b>HER2 dương tính</b> (khoảng 1/4 trường hợp giai đoạn muộn, theo Bộ Y tế)", "<b>Trastuzumab</b> (Bộ Y tế). Hướng dẫn mới thêm pembrolizumab khi PD-L1 dương tính (KEYNOTE-811)"],
        ["<b>PD-L1 dương tính</b>, HER2 âm tính", "Thuốc miễn dịch như nivolumab, pembrolizumab ngay từ đầu; lợi ích rõ hơn khi PD-L1 càng cao (CheckMate 649)"],
        ["<b>CLDN18.2 dương tính</b>, HER2 âm tính", "<b>Zolbetuximab</b> (thử nghiệm SPOTLIGHT)"],
        ["<b>dMMR hoặc MSI-H</b> (khoảng 3–5%)", "Thuốc miễn dịch, thường có hiệu quả rõ. Hướng dẫn mới (ASCO 2026, Nhật Bản, Hàn Quốc) ủng hộ dùng ngay từ bước đầu; Bộ Y tế 2020 nêu dùng khi hóa trị bước đầu không còn tác dụng"],
        ["Không có dấu ấn nào", "Hóa trị hai thuốc, như oxaliplatin phối hợp capecitabine, 5-FU hoặc TS-1"],
    ]),
    ul([
        "<b>Khi thuốc đầu tiên hết tác dụng</b>: vẫn còn lựa chọn, thường là <b>paclitaxel phối hợp ramucirumab</b> (có trong hướng dẫn của Bộ Y tế); "
        "nếu khối u vẫn còn HER2 dương tính, có thể dùng trastuzumab deruxtecan.",
        "<b>Phẫu thuật cắt dạ dày khi đã di căn</b>: không làm thường quy. Bộ Y tế và các hướng dẫn quốc tế đều dành cho khi khối u <b>chảy máu, gây hẹp hoặc thủng</b>. "
        "Khi hẹp môn vị, có thể nối vị tràng hoặc đặt stent để ăn uống được.",
        "<b>Di căn rất ít ổ và đáp ứng tốt với thuốc</b>: một số người được cân nhắc mổ tại trung tâm chuyên sâu.",
        "<b>Hóa trị nóng trong ổ bụng (HIPEC)</b> và xét nghiệm DNA khối u trong máu (ctDNA): hiện <b>chưa phải</b> cách làm chuẩn trong các hướng dẫn. Hãy hỏi kỹ lợi ích và chi phí nếu được giới thiệu.",
        f"<b>Chăm sóc giảm nhẹ</b>: giảm đau, chống nôn, chọc hút dịch, hỗ trợ dinh dưỡng và tâm lý, nên bắt đầu sớm và song song với điều trị ung thư. "
        f"Xem bài {a(S8, 'Giai đoạn cuối: giảm đau, ăn uống và chăm sóc tại nhà')}.",
    ]),
    "<p>Một số thuốc nêu trên có chi phí rất cao, chưa chắc sẵn có hoặc được bảo hiểm y tế chi trả tại Việt Nam. "
    "Hãy hỏi phòng bảo hiểm y tế của bệnh viện <b>tại thời điểm điều trị</b> về mức chi trả, điều kiện và chương trình hỗ trợ thuốc.</p>",

    h2(8, "bo-y-te-va-the-gioi", "Bộ Y tế và thế giới: giống và khác ở đâu?"),
    "<p>Khung điều trị thống nhất: u rất sớm cắt qua nội soi, u còn mổ được thì cắt dạ dày và vét hạch D2, giai đoạn II–III thêm hóa trị, di căn thì dùng thuốc toàn thân. "
    "Khác biệt chủ yếu vì hướng dẫn của Bộ Y tế ban hành năm 2020, trước khi nhiều nghiên cứu lớn có kết quả.</p>",
    table(["Bộ Y tế (2020)", "Hướng dẫn quốc tế 2023–2026"], [
        ["<b>Hóa trị trước mổ</b>: cho u tiến triển tại chỗ; ECF hoặc FLOT", "Châu Âu, Hoa Kỳ: FLOT, thêm durvalumab nếu có thể. Trung Quốc: khuyến cáo cho giai đoạn III. Hàn Quốc: có thể cân nhắc. Nhật Bản: chưa khuyến cáo thường quy"],
        ["<b>Hóa trị sau mổ</b> giai đoạn II–III", "Giống nhau"],
        ["<b>Hóa xạ trị sau mổ</b>: từ giai đoạn IB", "Hàn Quốc không khuyến cáo khi đã mổ triệt căn; châu Âu, Hoa Kỳ, Trung Quốc chỉ dùng khi vét hạch chưa đủ hoặc diện cắt còn tế bào ung thư"],
        ["<b>Miễn dịch</b>: ở các bước điều trị sau, cho khối u MSI-H hoặc PD-L1 dương tính", "Dùng ngay từ bước đầu cùng hóa trị khi PD-L1 dương tính"],
        ["<b>CLDN18.2</b>: chưa đề cập", "Nên xét nghiệm; có thuốc zolbetuximab"],
        ["<b>PET-CT</b>: đánh giá giai đoạn, tái phát", "Không làm thường quy (Nhật Bản); xét nghiệm bổ sung (Hàn Quốc)"],
        ["<b>Nội soi sau cắt u sớm</b>: mỗi 2 tháng", "Từ mỗi 3–6 tháng đến mỗi năm, tùy nước và nguy cơ"],
    ]),
    "<p>Nếu bác sĩ đề nghị cách điều trị khác với tài liệu bạn đọc được, hãy hỏi lý do. Thể trạng, bệnh kèm theo, khả năng chi trả và điều kiện của bệnh viện đều là lý do chính đáng.</p>",

    h2(9, "cau-hoi-nen-hoi", "Những câu nên hỏi bác sĩ"),
    ul([
        "U của tôi nằm ở đâu, thể gì, giai đoạn mấy? Có cắt qua nội soi được không?",
        "Tôi có cần nội soi ổ bụng trước khi mổ không?",
        "Trường hợp của tôi đã được hội chẩn đa chuyên khoa chưa? Nên hóa trị trước hay mổ trước?",
        "Tôi sẽ cắt một phần hay toàn bộ dạ dày? Mổ nội soi được không?",
        "Khối u đã xét nghiệm HER2, PD-L1, MSI, CLDN18.2 chưa?",
        "Tôi có HP không, điều trị khi nào?",
        "Tôi cần ăn uống, bồi dưỡng thế nào trước mổ? Chi phí và bảo hiểm ra sao?",
        "Người thân của tôi có cần xét nghiệm HP, nội soi hoặc xét nghiệm gen không?",
    ]),
    box("warn", "Đừng bỏ điều trị để theo thuốc truyền miệng",
        "<p>Bỏ hoặc trì hoãn phẫu thuật, hóa trị để dùng thuốc nam, thực phẩm chức năng hoặc nhịn ăn có thể làm mất cơ hội chữa khỏi. "
        "Bộ Y tế (Quyết định 1768/QĐ-BYT, 6/2026) khuyên <strong>không áp dụng chế độ ăn kiêng nghèo năng lượng, kể cả keto</strong>, cho người bệnh ung thư. "
        "Nếu muốn dùng thêm sản phẩm nào, hãy cho bác sĩ biết vì một số loại tương tác với thuốc điều trị.</p>"),
])
F5 = [
    ("Ung thư dạ dày giai đoạn mấy thì còn mổ được?", "Thường là giai đoạn I đến III. U rất sớm có thể chỉ cần cắt qua nội soi. Ở giai đoạn IV, phẫu thuật chủ yếu để xử trí chảy máu, hẹp hoặc thủng; một số ít người di căn rất ít ổ, đáp ứng tốt với thuốc, có thể được cân nhắc mổ."),
    ("Động dao kéo vào có làm ung thư lan nhanh hơn không?", "Không. Phẫu thuật đúng kỹ thuật là cách chính để chữa khỏi ung thư dạ dày chưa di căn. Trì hoãn mổ mới là điều làm bệnh tiến triển."),
    ("Cắt toàn bộ dạ dày rồi có sống bình thường được không?", "Có thể. Thức ăn đi thẳng từ thực quản xuống ruột non, nên cần ăn ít và nhiều bữa, bổ sung vitamin B12 lâu dài và theo dõi thiếu sắt. Nhiều người đi làm, sinh hoạt trở lại sau vài tháng."),
    ("Vì sao tôi hóa trị trước khi mổ, còn người khác mổ ngay?", "Hóa trị trước mổ thường dành cho khối u đã ăn sâu hoặc có hạch, để u nhỏ lại và diệt sớm tế bào đã lan. U nhỏ, hoặc khối u đang chảy máu, gây hẹp, có thể cần mổ trước. Cả hai cách đều có trong hướng dẫn của Bộ Y tế."),
    ("Có nên ra nước ngoài điều trị không?", "Phần lớn các bước chính như cắt qua nội soi, phẫu thuật vét hạch D2 và hóa trị đều có trong hướng dẫn của Bộ Y tế và làm được tại các bệnh viện lớn trong nước. Bạn có thể xin ý kiến thứ hai ở một trung tâm khác trước khi quyết định, nhưng tránh trì hoãn lâu."),
    ("Người nhà tôi có cần đi kiểm tra không?", "Có. Cha mẹ, anh chị em ruột và con của người bệnh nên hỏi bác sĩ về xét nghiệm HP và nội soi dạ dày; Bộ Y tế khuyên nội soi thường xuyên từ 40 tuổi trở lên."),
]

# ================================================================ 6. SAU CẮT DẠ DÀY
B6 = "".join([
    "<p>Sau cắt dạ dày, câu hỏi lớn nhất của người bệnh và gia đình thường là: <b>ăn thế nào đây?</b> "
    "Dạ dày nhỏ lại hoặc không còn, thức ăn xuống ruột nhanh hơn, dễ no, dễ mệt sau ăn và dễ sụt cân. "
    "Tin tốt là cơ thể thích nghi dần trong vài tháng, và phần lớn khó chịu giảm rõ khi thay đổi cách ăn.</p>",
    "<p>Bài viết hướng dẫn từng giai đoạn ăn uống theo Bộ Y tế, cách xử trí hội chứng dumping, những chất dễ thiếu và lịch tái khám. "
    "Lời dặn của bác sĩ trực tiếp phẫu thuật cho bạn luôn được ưu tiên.</p>",
    box("info", "Ba điều nên biết trước",
        ul([
            "<b>Ăn ít mỗi lần, từ 6 bữa mỗi ngày, ăn chậm.</b> Đây là nguyên tắc quan trọng nhất.",
            "<b>Vitamin B12 và sắt</b> gần như chắc chắn sẽ thiếu sau cắt toàn bộ dạ dày nếu không bổ sung, và dễ thiếu sau cắt một phần. Cần kiểm tra định kỳ dù bạn thấy khỏe.",
            "<b>Tái khám đúng hẹn trong ít nhất 5 năm</b>; đi khám sớm khi sụt cân liên tục, nuốt nghẹn, nôn hoặc đi ngoài phân đen.",
        ])),
    fig("scdd-lo-trinh-an.svg", "Lộ trình ăn uống sau cắt dạ dày: từ lỏng, súp xay, cháo đến cơm mềm", "Lộ trình ăn sau cắt dạ dày. " + GRAPHIC),

    h2(1, "trong-benh-vien", "Những ngày đầu trong bệnh viện"),
    ul([
        "<b>Ngồi dậy, tập thở và đi lại sớm</b>: giảm nguy cơ viêm phổi, huyết khối và giúp ruột hoạt động lại.",
        "<b>Ăn lại sớm nhưng từng bước</b>: Bộ Y tế (2026) khuyên phần lớn người bệnh được cho ăn lại trong vòng <b>24 giờ</b> sau mổ, "
        "ca mổ phức tạp có thể trong <b>72 giờ</b>. Tại Nhật Bản, nếu không có trở ngại, người bệnh thường uống từ ngày thứ nhất, ăn đặc dần từ ngày thứ hai và ra viện khoảng ngày 7–10.",
        "<b>Báo khi đau</b>: kiểm soát đau tốt giúp ho, thở sâu và vận động được.",
        "<b>Thuốc ngừa huyết khối</b>: NICE và ASCO khuyên cân nhắc kéo dài đến khoảng <b>4 tuần</b> sau mổ lớn vì ung thư vùng bụng ở người nguy cơ cao. Hãy hỏi bác sĩ bạn có cần không, và đừng tự ngưng khi thấy khỏe.",
    ]),

    h2(2, "lo-trinh-an-uong", "Ăn uống theo từng giai đoạn"),
    "<p>Hướng dẫn của Bộ Y tế (Quyết định 3127/QĐ-BYT) đưa ra lộ trình cụ thể sau cắt dạ dày. Mỗi người nhanh chậm khác nhau: "
    "chuyển bước khi đã ăn ổn ở bước trước, và làm theo hướng dẫn của bệnh viện nếu có khác.</p>",
    table(["Giai đoạn", "Ăn gì?"], [
        ["<b>Bước 1</b>: 3–5 ngày", "Sữa, súp lỏng"],
        ["<b>Bước 2</b>: 3–5 ngày", "Súp xay"],
        ["<b>Bước 3</b>: 5–7 ngày", "Cháo hạt: mỗi suất khoảng 50 g gạo, từ 50 g thịt và rau"],
        ["<b>Bước 4</b>: từ ngày 21–30 sau mổ", "Tập ăn cơm nấu nhừ với rau non; ăn chậm, nhai kỹ"],
        ["<b>Hai tháng đầu</b>", "Hạn chế đồ nhiều xơ dai như măng, rau già"],
    ]),
    h3("cach-an", "Cách ăn quan trọng không kém món ăn"),
    ul([
        "<b>Từ 6 bữa mỗi ngày</b>, mỗi bữa 200–300 ml, tăng dần theo khả năng.",
        "Mỗi lần nuốt một ngụm vừa phải (30–50 ml). Thấy no thì <b>nghỉ 10 phút</b> rồi ăn tiếp; một bữa có thể kéo dài 45–60 phút.",
        "<b>Nhai thật kỹ</b>, vì dạ dày không còn nhào trộn thức ăn như trước.",
        "<b>Uống nước cách bữa ăn ít nhất 30 phút</b> khi đã ăn đặc, để không bị no sớm và không đẩy thức ăn xuống ruột quá nhanh.",
        "Ngồi thẳng khi ăn, không nằm phẳng ngay sau ăn nếu bạn hay trào ngược.",
    ]),
    h3("moi-ngay-can-bao-nhieu", "Mỗi ngày nên đạt bao nhiêu?"),
    "<p>Theo hướng dẫn dinh dưỡng của Bộ Y tế (6/2026), người bệnh ung thư cần <b>25–30 kcal</b> và <b>ít nhất 1,2 g đạm</b> cho mỗi kg cân nặng mỗi ngày. "
    "Khi đã ăn được đa dạng, khẩu phần tham khảo trong hướng dẫn ung thư dạ dày như sau:</p>",
    table(["Thực phẩm", "Lượng mỗi ngày"], [
        ["Thịt, cá, hải sản, đậu (thay đổi theo bữa)", "Từ 200–300 g"],
        ["Rau các loại", "Từ 200 g"],
        ["Gạo", "Từ 150–200 g"],
        ["Dầu ăn", "Từ 10–20 g"],
        ["Quả chín, xay bỏ xơ", "Khoảng 200 ml"],
        ["Sữa", "Khoảng 500 ml, chia hai cốc"],
    ]),
    "<p><b>Nếu uống sữa bị đầy bụng, đau quặn hoặc tiêu chảy</b>: hãy chia nhỏ, uống từng ít một, thử sữa không lactose hoặc sữa chua. "
    "Vẫn không hợp thì hỏi bác sĩ dinh dưỡng để thay bằng nguồn đạm và canxi khác. "
    "Khi ăn không đủ, dùng thêm sữa dinh dưỡng năng lượng cao 1–3 khẩu phần mỗi ngày theo tư vấn.</p>",
    "<p>Hạn chế <b>rượu bia, thuốc lá, cà phê</b>. Không tự ăn kiêng kiểu keto hoặc nhịn ăn để “bỏ đói khối u”.</p>",

    h2(3, "hoi-chung-dumping", "Hội chứng dumping: mệt, vã mồ hôi sau khi ăn"),
    "<p>Dạ dày bình thường giữ thức ăn và đẩy xuống từ từ. Sau mổ, thức ăn, nhất là đồ ngọt, có thể đổ nhanh xuống ruột non và gây ra <b>hội chứng dumping</b>. "
    "Tình trạng này gặp ở tới <b>40%</b> người sau cắt dạ dày và phần lớn kiểm soát được bằng cách thay đổi cách ăn.</p>",
    fig("scdd-dumping.svg", "So sánh dumping sớm và dumping muộn sau cắt dạ dày", "Dumping sớm và dumping muộn. " + GRAPHIC),
    table(["Dumping sớm (trong vòng 1 giờ sau ăn)", "Dumping muộn (1–3 giờ sau ăn)"], [
        ["Đầy bụng, đau quặn, sôi bụng, buồn nôn, tiêu chảy", "Vã mồ hôi, run, đói cồn cào, hoa mắt"],
        ["Mệt lả, muốn nằm, đỏ mặt, tim đập nhanh, chóng mặt", "Lơ mơ, khó tập trung, có thể ngất"],
        ["Do thức ăn đặc, nhiều đường kéo nước vào ruột", "Do <b>đường huyết hạ</b> sau khi tăng nhanh"],
    ]),
    h3("giam-dumping", "Làm gì để đỡ?"),
    "<p>Đồng thuận quốc tế (2020) khuyên thay đổi cách ăn trước tiên, vì có ích cho đa số người bệnh:</p>",
    ul([
        "Chia nhỏ bữa, ăn chậm, nhai kỹ.",
        "<b>Không uống cùng bữa ăn</b>: chờ ít nhất 30 phút.",
        "<b>Tránh đường hấp thu nhanh</b>: nước ngọt, trà sữa, nước mía, bánh kẹo, chè, mật ong.",
        "Tăng <b>đạm và chất xơ</b> phù hợp giai đoạn: thịt, cá, trứng, đậu phụ, rau nấu mềm, yến mạch.",
        "Ghi nhật ký vài ngày: ăn gì, triệu chứng xuất hiện sau bao lâu. Đây là thông tin rất hữu ích cho bác sĩ.",
    ]),
    "<p><b>Khi đang run, vã mồ hôi, hoa mắt</b>: ngồi hoặc nằm xuống, không lái xe; ăn hoặc uống một lượng nhỏ đồ ngọt, sau đó ăn thêm chút đạm và tinh bột. "
    "Nếu tái diễn nhiều lần, hoặc đã đổi cách ăn vài tuần mà không đỡ, hãy đi khám: có thuốc giúp làm chậm hấp thu đường, và các bước điều trị khác.</p>",

    h2(4, "chat-de-thieu", "Những chất dễ thiếu sau cắt dạ dày"),
    "<p>Dạ dày tiết ra acid và một chất cần cho việc hấp thu vitamin B12. Khi cắt dạ dày, cơ thể vẫn khỏe trong một thời gian vì còn dự trữ, "
    "rồi thiếu dần mà không có triệu chứng rõ. Số liệu trong hướng dẫn Hàn Quốc 2024 cho thấy điều này rất phổ biến: sau 3 năm, <b>64,8%</b> người cắt phần dưới dạ dày và <b>90,5%</b> người cắt toàn bộ bị thiếu sắt; sau 4 năm, <b>mọi người</b> cắt toàn bộ dạ dày đều thiếu vitamin B12, so với 15,7% ở người cắt phần dưới.</p>",
    fig("scdd-thieu-chat.svg", "Tỉ lệ thiếu sắt và vitamin B12 sau cắt một phần và cắt toàn bộ dạ dày", "Thiếu sắt và vitamin B12 sau cắt dạ dày. " + GRAPHIC),
    table(["Chất", "Dấu hiệu và cách phòng"], [
        ["<b>Vitamin B12</b>", "Thiếu gây thiếu máu, tê bì tay chân, giảm trí nhớ; tổn thương thần kinh có thể <b>không hồi phục</b>. Sau cắt toàn bộ dạ dày, nên bổ sung lâu dài: "
         "Hàn Quốc ưu tiên tiêm bắp, hoặc uống liều cao mỗi ngày; Nhật Bản cũng gợi ý bổ sung"],
        ["<b>Sắt</b>", "Mệt, xanh xao, rụng tóc, hồi hộp. Bổ sung khi xét nghiệm thấy thiếu; không hợp thuốc uống thì có thể truyền"],
        ["<b>Canxi, vitamin D</b>", "Loãng xương: nguy cơ gãy xương cao hơn khoảng 1,6 lần. Nguy cơ tăng khi lớn tuổi, là nữ, hoặc sụt từ 20% cân nặng. Hỏi về đo mật độ xương"],
    ]),
    "<p>Bộ Y tế khuyên <b>chỉ dùng vi chất liều cao khi đã xác định thiếu hoặc có chỉ định</b>. Vì vậy hãy xét nghiệm trước, đừng tự mua nhiều loại vitamin. "
    "Đa số trung tâm Hàn Quốc kiểm tra dinh dưỡng mỗi <b>3–6 tháng trong năm đầu</b>, mỗi 6 tháng ở năm thứ hai và thứ ba, sau đó mỗi 6–12 tháng.</p>",
    "<p><b>Sỏi túi mật</b> cũng hay gặp hơn sau cắt dạ dày. Hàn Quốc gợi ý có thể uống acid ursodeoxycholic trong 1 năm để giảm nguy cơ; hãy hỏi bác sĩ xem bạn có cần không. "
    "Đau bụng trên bên phải sau ăn, sốt hoặc vàng da thì cần đi khám.</p>",

    h2(5, "thuoc-can-luu-y", "Thuốc cần lưu ý"),
    ul([
        "<b>Luôn báo “tôi đã cắt dạ dày”</b> khi khám bệnh hoặc mua thuốc. Một số viên thuốc, nhất là loại phóng thích chậm, có thể hấp thu kém; bác sĩ hoặc dược sĩ có thể đổi sang dạng lỏng, viên nhai hoặc viên phân tán. Đừng tự nghiền hay bẻ thuốc.",
        "<b>Tránh tự mua thuốc giảm đau, kháng viêm</b> (ibuprofen, diclofenac, naproxen…) và aspirin, vì dễ gây loét chỗ nối. Đang dùng aspirin vì bệnh tim thì hỏi bác sĩ, không tự ngưng.",
        "<b>Thuốc loãng xương dạng uống</b> (nhóm bisphosphonat) và <b>doxycycline</b> dễ kích ứng đường ruột; hướng dẫn quốc tế khuyên tránh sau cắt toàn bộ dạ dày, có thể thay bằng dạng truyền hoặc thuốc khác.",
        "<b>Viên sắt và viên canxi</b> nên uống cách nhau 4–5 giờ để hấp thu tốt hơn.",
        "<b>Viên tránh thai</b> có thể kém hiệu quả sau cắt toàn bộ dạ dày; hãy hỏi bác sĩ về cách tránh thai khác.",
        "<b>Thuốc đái tháo đường và huyết áp</b>: khi ăn ít và sụt cân, liều cũ có thể thành quá mạnh. Đo thường xuyên hơn và tái khám sớm.",
        f"<b>Còn hóa trị sau mổ</b>: xem cách ăn uống, xử trí nôn, tiêu chảy và dấu hiệu phải đi viện ngay trong bài {a(S7, 'Hóa trị ung thư dạ dày')}.",
    ]),

    h2(6, "sinh-hoat-van-dong", "Sinh hoạt và vận động"),
    ul([
        "<b>Đi bộ mỗi ngày</b>, bắt đầu 5–10 phút, tăng dần. Mục tiêu của Bộ Y tế (2026) là ít nhất <b>150 phút mỗi tuần</b>, kèm bài tập sức cơ theo khả năng.",
        "<b>Tránh mang vật nặng</b> trong 6–8 tuần đầu để phòng thoát vị vết mổ.",
        "<b>Cân mỗi tuần một lần</b>, ghi lại. Sụt cân trong những tháng đầu là thường gặp; nếu sụt liên tục nhiều tuần hoặc ăn không đủ, hãy khám dinh dưỡng sớm, đừng chờ đến hẹn.",
        "<b>Nếu mổ có cắt lách</b>, hỏi bác sĩ về tiêm phòng.",
        "<b>Lo âu, buồn chán, ngại ăn cùng người khác</b> rất hay gặp. Gia đình nên chuẩn bị bữa phụ sẵn, không ép ăn nhiều một lúc.",
    ]),

    h2(7, "tai-kham-theo-doi", "Tái khám và theo dõi tái phát"),
    fig("scdd-theo-doi.svg", "Lịch theo dõi sau điều trị ung thư dạ dày theo Bộ Y tế", "Lịch theo dõi theo Bộ Y tế. " + GRAPHIC),
    h3("so-sanh-lich", "Lịch của Bộ Y tế và các nước"),
    table(["Hướng dẫn", "Lịch theo dõi"], [
        ["<b>Bộ Y tế</b> 2020", "<b>Khám, CEA, CA 72-4, CA 19-9</b>: mỗi 3–6 tháng trong 2 năm, sau đó mỗi 6 tháng đến năm thứ 5; người nguy cơ cao có thể 2 tháng một lần.<br>"
         "<b>CT, siêu âm, X-quang</b>: mỗi 3–6 tháng trong 2 năm, sau đó mỗi 6–12 tháng đến năm thứ 5.<br>"
         "<b>Nội soi</b>: mỗi 6–12 tháng. <b>PET-CT</b>: khi nghi tái phát hoặc dấu ấn tăng"],
        ["<b>Trung Quốc</b> (CSCO 2023)", "<b>Khám</b>: mỗi 3–6 tháng trong 2 năm, mỗi 6–12 tháng đến năm thứ 5, sau đó mỗi năm.<br>"
         "<b>CT</b>: mỗi 6–12 tháng trong năm đầu, sau đó mỗi năm. Kiểm tra B12, sắt, HP"],
        ["<b>Hàn Quốc</b> (khảo sát 71 bệnh viện, trong hướng dẫn 2024)", "<b>Giai đoạn I</b>: khám, xét nghiệm và CT chủ yếu mỗi 6 tháng trong 2–3 năm đầu, sau đó thưa dần.<br>"
         "<b>Giai đoạn II–III</b>: khám, xét nghiệm mỗi 3 tháng trong năm đầu, sau đó mỗi 6 tháng đến năm thứ 5.<br>"
         "<b>Nội soi</b>: 1–2 lần trong năm đầu, sau đó mỗi năm, kể cả sau năm thứ 5"],
        ["<b>Nhật Bản</b> (JGCA 2025)", "Theo dõi <b>5 năm</b>, dày hay thưa tùy nguy cơ, gồm CT, CEA, CA 19-9 và nội soi"],
    ]),
    "<p><b>Khám dày hơn có giúp sống lâu hơn không?</b> Hướng dẫn Nhật Bản và Hàn Quốc đều nói thẳng là <b>còn ít bằng chứng</b>. "
    "Lợi ích chắc chắn hơn của tái khám là phát hiện sớm thiếu chất, xử trí triệu chứng và tìm u mới ở phần dạ dày còn lại. "
    "Vì vậy hãy theo lịch bác sĩ đã chọn, không bỏ hẹn, cũng không cần tự đi chụp thêm.</p>",
    ul([
        "<b>Dấu ấn ung thư tăng</b> chưa chắc là tái phát; cần xét nghiệm lại và chụp phim để tìm nguyên nhân.",
        f"<b>Còn một phần dạ dày</b>: hỏi về xét nghiệm và diệt HP (xem bài {a(S2, 'Vi khuẩn HP')}).",
        "Mang theo giấy ra viện, kết quả giải phẫu bệnh, đĩa phim và các kết quả lần trước.",
    ]),

    h2(8, "khi-nao-di-vien", "Khi nào cần đến bệnh viện?"),
    box("danger", "Đến bệnh viện ngay khi có",
        ul(["Sốt từ 38°C, rét run; đau bụng tăng dần, bụng cứng (có thể do rò miệng nối, thường trong 1–2 tuần đầu).",
            "Nôn liên tục, không ăn uống được; nôn ra máu hoặc đi ngoài phân đen.",
            "Vết mổ sưng đỏ, chảy mủ hoặc bung.",
            "Ngất, lơ mơ, co giật sau ăn (có thể do hạ đường huyết nặng).",
            "Vàng da, sốt kèm đau bụng trên bên phải."])
        + "<p>Gọi <strong>115</strong> khi đau ngực, khó thở đột ngột, sưng đau một bên chân kèm khó thở, choáng hoặc ngất.</p>"),
    "<p><b>Hẹn khám sớm trong vài ngày</b> khi sụt cân liên tục, nuốt nghẹn, tiêu chảy kéo dài, tê bì tay chân, mệt và xanh xao, hoặc bụng to dần.</p>",

    h2(9, "nguoi-than", "Người thân cần làm gì?"),
    "<p>Cha mẹ, anh chị em ruột và con của người bệnh nên hỏi bác sĩ về <b>xét nghiệm HP</b> và <b>nội soi dạ dày</b>. Bộ Y tế khuyên nội soi thường xuyên từ 40 tuổi; "
    f"có trường hợp cần sớm hơn (xem bài {a(S4, 'Tầm soát ung thư dạ dày')}). "
    "Trong nhà nên dùng chung cách ăn tốt cho mọi người: ăn nhạt, nhiều rau, ít đồ muối và hun khói, không hút thuốc.</p>",
])
F6 = [
    ("Sau cắt dạ dày bao lâu ăn cơm được?", "Theo hướng dẫn của Bộ Y tế, thường từ ngày 21–30 sau mổ, bắt đầu bằng cơm nấu nhừ, ăn chậm và nhai kỹ. Có người sớm hoặc muộn hơn, tùy loại phẫu thuật và khả năng ăn."),
    ("Cắt dạ dày rồi dạ dày có to lại được không?", "Phần dạ dày còn lại không mọc lại, nhưng có thể giãn ra phần nào và ruột thích nghi dần, nên bạn thường ăn được nhiều hơn sau vài tháng đến một năm."),
    ("Có phải tiêm vitamin B12 suốt đời không?", "Sau cắt toàn bộ dạ dày, bạn cần bổ sung B12 lâu dài, bằng đường tiêm hoặc uống liều cao theo chỉ định. Sau cắt một phần, chỉ bổ sung khi xét nghiệm thấy thiếu hoặc nguy cơ cao, vì vậy cần kiểm tra định kỳ."),
    ("Sau cắt dạ dày có được ăn đồ ngọt, trái cây không?", "Trái cây vẫn nên ăn, chia nhỏ, ăn cùng hoặc sau bữa có đạm. Nên hạn chế nước ngọt, trà sữa, nước mía, bánh kẹo vì dễ gây dumping. Người đang hạ đường huyết sau ăn thì xử trí theo hướng dẫn trong bài và báo bác sĩ."),
    ("Sụt bao nhiêu cân sau cắt dạ dày là bình thường?", "Sụt cân trong vài tháng đầu rất thường gặp, nhiều hơn khi cắt toàn bộ dạ dày. Sụt liên tục nhiều tuần liền, hoặc sụt nhiều (từ 20% cân nặng trước bệnh), là dấu hiệu cần khám dinh dưỡng sớm, vì làm tăng nguy cơ loãng xương và khó chịu đựng điều trị."),
    ("Bao lâu thì được coi là khỏi bệnh?", "Các hướng dẫn thường theo dõi sát nhất trong 2 năm đầu và kéo dài đến 5 năm. Qua mốc 5 năm là dấu hiệu rất tốt, nhưng hướng dẫn Nhật Bản lưu ý vẫn có trường hợp tái phát hoặc có u mới muộn hơn. Vì vậy vẫn nên khám sức khỏe, kiểm tra B12, sắt và nội soi phần dạ dày còn lại theo tư vấn của bác sĩ."),
]


def build():
    out = [
        art(S1, "Ung thư dạ dày: dấu hiệu sớm, nguyên nhân và ai có nguy cơ cao", CAT, B1,
            ["Giai đoạn sớm thường không có triệu chứng, hoặc chỉ đầy hơi, khó tiêu, dễ nhầm với “đau dạ dày”.",
             "Khó tiêu chưa từng được khám ở nữ từ 35, nam từ 40 tuổi nên được nội soi (đồng thuận Việt Nam).",
             "Nuốt nghẹn, sụt cân, thiếu máu, nôn kéo dài, đi ngoài phân đen: cần nội soi ở mọi tuổi.",
             "Vi khuẩn HP làm tăng nguy cơ khoảng 6 lần và điều trị được; phần lớn người nhiễm không bị ung thư.",
             "Có cha mẹ, anh chị em ruột hoặc con mắc bệnh: nội soi thường xuyên từ 40 tuổi (Bộ Y tế).",
             "Ăn nhạt, nhiều rau và trái cây, bỏ thuốc lá, hạn chế rượu bia giúp giảm nguy cơ.",
             "Nôn ra máu, đau bụng dữ dội, phân đen kèm choáng: gọi 115."],
            F1, [R_BYT, R_VNAGE, R_NG12, R_VN24, R_GLOBO, R_EGCVN, R_KR, R_ACG, R_PARK, R_FORD, R_HDGC, R_SALT, R_CEA],
            ("utdd-dau-hieu.svg", "Dấu hiệu cần đi khám sớm và cần cấp cứu trong ung thư dạ dày", "Dấu hiệu cần đi khám. " + GRAPHIC),
            "Ung thư dạ dày: dấu hiệu sớm, nguyên nhân, ai có nguy cơ cao",
            "Dấu hiệu ung thư dạ dày giai đoạn sớm, khi nào đau dạ dày cần nội soi, ai có nguy cơ cao và cách giảm nguy cơ, theo Bộ Y tế và đồng thuận Việt Nam.",
            "Đau dạ dày khi nào cần nghĩ tới ung thư, dấu hiệu nào phải nội soi ngay, ai có nguy cơ cao và làm gì để giảm nguy cơ, ưu tiên hướng dẫn của Bộ Y tế."),
        art(S2, "Vi khuẩn HP và ung thư dạ dày: ai cần xét nghiệm, diệt trừ và kiểm tra lại thế nào?", CAT, B2,
            ["Trong 100 người nhiễm HP, khoảng 10 người bị loét và 1–3 người bị ung thư dạ dày.",
             "Điều trị HP giảm khoảng 36% nguy cơ mắc ung thư dạ dày, lợi ích lớn nhất khi điều trị sớm.",
             "Nên xét nghiệm khi bị loét, khó tiêu kéo dài, viêm teo, hoặc có người thân ruột thịt bị ung thư dạ dày.",
             "Test thở, test nhanh khi nội soi và xét nghiệm phân đáng tin; không dùng xét nghiệm máu để quyết định điều trị.",
             "Lựa chọn đầu tiên ở Việt Nam: phác đồ 4 thuốc có bismuth, uống đủ 14 ngày theo đơn bác sĩ.",
             "Kiểm tra lại ít nhất 4 tuần sau khi hết kháng sinh và 2 tuần sau khi ngưng thuốc giảm acid nhóm PPI."],
            F2, [R_BYTHP, R_BYT, R_VNAGE, R_BKK, R_TAIPEI, R_ACGHP, R_JSGE, R_SOSANHHP, R_NHACA, R_IARC, R_AP26, R_FORD, R_CHOI, R_PAN, R_LEE, R_CNEGC, R_MEDHP],
            ("hp-ai-can-xet-nghiem.svg", "Ai nên xét nghiệm và điều trị vi khuẩn HP theo Bộ Y tế và VNAGE", "Ai nên xét nghiệm vi khuẩn HP. " + GRAPHIC),
            "Vi khuẩn HP: ai cần xét nghiệm, cách diệt và kiểm tra lại",
            "Vi khuẩn HP nguy hiểm thế nào, ai nên xét nghiệm, chọn test nào, phác đồ 4 thuốc 14 ngày theo Bộ Y tế và VNAGE, uống thuốc đúng cách, khi nào kiểm tra lại.",
            "HP dương tính có đáng lo không, ai thật sự cần điều trị, xét nghiệm nào đáng tin và cách uống thuốc để sạch vi khuẩn ngay từ lần đầu."),
        art(S3, "Viêm teo, chuyển sản ruột, loạn sản dạ dày: có phải ung thư, bao lâu soi lại?", CAT, B3,
            ["Viêm teo, chuyển sản ruột (dị sản ruột) và loạn sản đều chưa phải ung thư.",
             "Mỗi năm khoảng 2 trên 1.000 người có chuyển sản ruột tiến triển thành ung thư dạ dày.",
             "Nguy cơ cao hơn khi tổn thương lan rộng, thể không hoàn toàn hoặc có người thân ruột thịt mắc bệnh.",
             "Nhẹ, chỉ ở hang vị, không có yếu tố nguy cơ: thường không cần soi định kỳ.",
             "Nặng, lan rộng hoặc thể không hoàn toàn: soi lại mỗi 1–3 năm (đồng thuận Việt Nam).",
             "Loạn sản: thấy tổn thương thì cắt; không thấy thì soi lại sau 6 tháng (độ cao) hoặc 12 tháng (độ thấp).",
             "Diệt HP, bỏ thuốc lá, ăn nhạt; không tự uống aspirin hay “thuốc tái tạo niêm mạc”."],
            F3, [R_VNAGE, R_BYT, R_MAPS, R_ACG, R_AGA, R_YEOH, R_CAPELLI, R_AP26, R_FORD],
            ("tut-chuoi-tien-trien.svg", "Chuỗi thay đổi của niêm mạc dạ dày: viêm mạn, viêm teo, chuyển sản ruột, loạn sản, ung thư", "Từ viêm mạn đến ung thư dạ dày. Đồ họa: Family Doctor, hình sơ họa"),
            "Viêm teo, chuyển sản ruột dạ dày: có nguy hiểm, bao lâu soi lại?",
            "Đọc phiếu giải phẫu bệnh viêm teo, chuyển sản ruột (dị sản ruột), loạn sản dạ dày: nguy cơ ung thư bao nhiêu và lịch nội soi lại theo VNAGE, MAPS III, ACG 2025.",
            "Phiếu sinh thiết ghi viêm teo, chuyển sản ruột hay loạn sản nghĩa là gì, nguy cơ thành ung thư bao nhiêu và khi nào cần nội soi lại."),
        art(S4, "Tầm soát ung thư dạ dày: nội soi từ mấy tuổi, xét nghiệm máu có đủ không?", CAT, B4,
            ["Bộ Y tế: nội soi từ 40 tuổi nếu có tiền sử gia đình; 45–50 tuổi với người còn lại nếu có điều kiện.",
             "Nội soi là cách tầm soát tin cậy nhất; CEA, siêu âm và CT không phát hiện được ung thư sớm.",
             "Khoảng cách soi lại tùy kết quả lần đầu, tiền sử gia đình và vi khuẩn HP.",
             "Viêm teo, chuyển sản ruột lan rộng: soi lại mỗi 1–3 năm.",
             "Một ca soi tốt: nhịn ăn đúng, có thuốc tan bọt, quan sát ít nhất 7 phút, lấy mẫu đúng vị trí.",
             "Có triệu chứng mới thì đi khám ngay, dù lần soi trước bình thường."],
            F4, [R_BYT, R_VNAGE, R_KR, R_AP26, R_MAPS, R_CAPELLI, R_ACG, R_CNEGC, R_EGCVN, R_YEN, R_CEA],
            ("tsdd-bat-dau.svg", "Tuổi bắt đầu nội soi tầm soát ung thư dạ dày theo mức nguy cơ", "Bắt đầu nội soi dạ dày từ khi nào? " + GRAPHIC),
            "Tầm soát ung thư dạ dày: nội soi từ mấy tuổi, mấy năm một lần",
            "Nội soi dạ dày tầm soát ung thư từ mấy tuổi theo Bộ Y tế, so sánh với Nhật, Hàn, châu Âu; xét nghiệm nào dùng được, chuẩn bị nội soi và khi nào cần soi lại.",
            "Bao nhiêu tuổi nên nội soi dạ dày lần đầu, mấy năm soi lại, xét nghiệm máu có thay được nội soi không và chuẩn bị thế nào cho một ca soi tốt."),
        art(S5, "Ung thư dạ dày: chẩn đoán, các giai đoạn và cách điều trị mới nhất", CAT, B5,
            ["Nội soi và sinh thiết khẳng định ung thư; CT, khi cần thêm nội soi ổ bụng, giúp xác định giai đoạn.",
             "U rất nông, đủ tiêu chuẩn có thể cắt qua nội soi, giữ nguyên dạ dày.",
             "U còn mổ được: cắt dạ dày kèm vét hạch D2, lấy ít nhất 15 hạch (Bộ Y tế).",
             "Giai đoạn II–III nên hóa trị sau mổ; u tiến triển tại chỗ có thể hóa trị trước mổ.",
             "Giai đoạn IV: thuốc được chọn theo HER2, PD-L1, MSI và CLDN18.2.",
             "Người suy dinh dưỡng nên được bồi dưỡng khoảng 10–14 ngày trước mổ (Bộ Y tế 2026).",
             "Đang hóa trị mà sốt từ 38°C: đến bệnh viện ngay."],
            F5, [R_BYT, R_BYTDD, R_1740, R_JGCA, R_KR, R_CSCO, R_CNEGC, R_MAPS, R_CAPELLI, R_ESMO, R_YEN, R_LIX, R_MATTER, R_DG04, R_SPOT, R_KN811, R_CM649, R_ACG, R_ACSSV, R_FDA],
            ("utdd-giai-doan.svg", "Các giai đoạn 0, I, II, III, IV của ung thư dạ dày", "Các giai đoạn ung thư dạ dày. Đồ họa: Family Doctor, hình sơ họa"),
            "Ung thư dạ dày: chẩn đoán, giai đoạn, điều trị (2026)",
            "Các bước chẩn đoán, ý nghĩa giai đoạn I–IV, cắt qua nội soi, phẫu thuật, hóa trị, thuốc nhắm đích và miễn dịch: phác đồ Bộ Y tế so với hướng dẫn quốc tế 2026.",
            "Hiểu các bước chẩn đoán, giai đoạn bệnh và những lựa chọn điều trị ung thư dạ dày theo Bộ Y tế, so sánh với hướng dẫn quốc tế cập nhật 2026."),
        art(S6, "Sau cắt dạ dày: ăn uống, hội chứng dumping, vitamin B12 và theo dõi tái phát", CAT, B6,
            ["Ăn ít mỗi lần, từ 6 bữa mỗi ngày, nhai kỹ, uống nước cách bữa ăn ít nhất 30 phút.",
             "Lộ trình của Bộ Y tế: lỏng, súp xay, cháo, rồi cơm mềm từ ngày 21–30 sau mổ.",
             "Mệt, vã mồ hôi, tim đập nhanh sau ăn có thể là hội chứng dumping; thay đổi cách ăn có ích cho đa số người bệnh.",
             "Sau cắt toàn bộ dạ dày cần bổ sung vitamin B12 lâu dài; kiểm tra sắt, canxi, vitamin D định kỳ.",
             "Báo “tôi đã cắt dạ dày” khi khám hoặc mua thuốc; tránh tự dùng thuốc giảm đau kháng viêm.",
             "Khám và xét nghiệm dấu ấn mỗi 3–6 tháng trong 2 năm đầu, sau đó mỗi 6 tháng đến năm thứ 5 (Bộ Y tế).",
             "Sốt, đau bụng tăng, nôn không ăn uống được, phân đen: đến bệnh viện ngay."],
            F6, [R_BYT, R_BYTDD, R_DUMP, R_KR, R_JGCA, R_CSCO, R_HDGC, R_NG89, R_VTE],
            ("scdd-lo-trinh-an.svg", "Lộ trình ăn uống sau cắt dạ dày: từ lỏng, súp xay, cháo đến cơm mềm", "Lộ trình ăn sau cắt dạ dày. " + GRAPHIC),
            "Sau cắt dạ dày: ăn uống, dumping, vitamin B12, tái khám",
            "Ăn uống sau cắt dạ dày theo từng giai đoạn của Bộ Y tế, xử trí hội chứng dumping, bổ sung vitamin B12, sắt, thuốc cần tránh và lịch theo dõi tái phát.",
            "Sau cắt dạ dày ăn thế nào, vì sao mệt và vã mồ hôi sau ăn, khi nào cần vitamin B12 và lịch tái khám ra sao, theo Bộ Y tế và hướng dẫn quốc tế."),
    ]
    extra = [
        (["Ung thư dạ dày", "Dấu hiệu ung thư", "Vi khuẩn HP", "Nội soi dạ dày"], "ung thư dạ dày"),
        (["Vi khuẩn HP", "Helicobacter pylori", "Ung thư dạ dày", "Test thở"], "vi khuẩn HP"),
        (["Viêm teo dạ dày", "Chuyển sản ruột", "Loạn sản dạ dày", "Nội soi dạ dày"], "chuyển sản ruột"),
        (["Tầm soát ung thư", "Nội soi dạ dày", "Ung thư dạ dày"], "tầm soát ung thư dạ dày"),
        (["Ung thư dạ dày", "Phẫu thuật dạ dày", "Hóa trị", "Giai đoạn ung thư"], "điều trị ung thư dạ dày"),
        (["Sau cắt dạ dày", "Hội chứng dumping", "Vitamin B12", "Dinh dưỡng"], "sau cắt dạ dày"),
    ]
    for i, (x, (tags, kw)) in enumerate(zip(out, extra), 1):
        x["published"] = DAY
        x["modified"] = DAY
        x["tags"] = tags
        x["focus_keyword"] = kw
        x["series"] = SERIES
        x["series_order"] = i
        if x["slug"] in (S2, S5, S6):   # bản nháp giao sáng 23/12 được cập nhật nếu bác sĩ chưa sửa tay
            x["modified"] = DAY2
            x["replaces_modified"] = [DAY]
    return out
