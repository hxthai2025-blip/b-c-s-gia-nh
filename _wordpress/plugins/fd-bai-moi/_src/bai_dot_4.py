"""Đợt bài 4 (22/12/2026, bổ sung khuyến cáo 23/12/2026): chuyên đề "Ung thư đại tràng", 5 bài, dành cho người lớn và người nhà.

1. Dấu hiệu, nguyên nhân, ai có nguy cơ      2. Tầm soát      3. Polyp đại tràng
4. Chẩn đoán, giai đoạn, điều trị             5. Sau mổ: ăn uống, hậu môn nhân tạo, vận động, theo dõi

Nguồn đã đọc trực tiếp khi soạn bài:
- NICE NG151 (ung thư đại trực tràng, cập nhật các khuyến cáo thuốc đến 2026) và NICE NG12 mục 1.3 (khi nào nghi ngờ).
- Bản tóm tắt chính thức (Crossref) của: ACS 2026 (tầm soát), ESGE 2020 (theo dõi sau cắt polyp), ASCO 2022 (giai đoạn II),
  NCCN Insights 3.2026, ACS "Colorectal cancer statistics 2026", GLOBOCAN 2024, Fritz 2023.
Đọc qua bản tóm tắt hoặc bài tường thuật (không mở được toàn văn): USPSTF 2021 và tổng quan Lin 2021, USMSTF 2017/2020/2025,
  ACG 2021, ESMO 2020 và bản cập nhật vận động 2026, ASCRS 2021–2022, ERAS 2025, các thử nghiệm CHALLENGE, ATOMIC,
  ALASCCA, CheckMate 8HW, BREAKWATER, NordICC; tài liệu người bệnh của ACS và MedlinePlus.
Bổ sung 23/12/2026:
- Đọc toàn văn: Bộ Y tế QĐ 2549/QĐ-BYT 2018 (chẩn đoán, điều trị ung thư đại trực tràng); Bộ Y tế QĐ 1768/QĐ-BYT 18/6/2026
  (dinh dưỡng người bệnh ung thư, tệp gốc trên kcb.vn); NICE NG12 mục 1.3, NICE NG89 mục 1.14; trang nhãn thuốc FDA về DPD;
  hướng dẫn của ACS cho người đã điều trị ung thư.
- Tóm tắt chính thức (Crossref): ESGE 2024 (cắt polyp), ESGE 2020 (stent), BSG/ACPGBI 2020 và 2022, BSG 2025 (viêm ruột),
  châu Á – Thái Bình Dương 2015, JSCCR 2024, ASCO 2022 (vận động), ASCO 2023 (huyết khối), ASCO 2024 (trực tràng), EHTG/ESCP 2021.
- Qua bài tường thuật hoặc kết quả tìm kiếm: ACP 2023, ESMO di căn 2026, ESMO trực tràng 2025, CSCO 2026, ACG/ASGE 2024, CaPP3 2026, NICHE-2, COLOFOL.
Các điểm cần bác sĩ xác nhận nằm trong _project/PHIEU_NGUON_UNG_THU_DAI_TRANG.md.
Mọi DOI đã đối chiếu Crossref; hai trang NICE đã mở được.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_dot_3 import box, h3, ref, nice

DAY = "2026-12-22"        # ngày soạn
DAY2 = "2026-12-23"       # ngày bổ sung khuyến cáo; nút "Cập nhật bản nháp" dựa vào mốc này
SERIES = "ung-thu-dai-trang"
CAT = "kien-thuc-tieu-hoa"

S1 = "ung-thu-dai-trang-dau-hieu-nguyen-nhan-nguy-co"
S2 = "tam-soat-ung-thu-dai-trang-xet-nghiem-phan-noi-soi"
S3 = "polyp-dai-trang-loai-nguy-co-sau-cat-bao-lau-noi-soi-lai"
S4 = "ung-thu-dai-trang-chan-doan-giai-doan-dieu-tri"
S5 = "sau-mo-ung-thu-dai-trang-an-uong-hau-mon-nhan-tao-theo-doi"


def a(slug, text):
    """Liên kết tới bài cùng chuyên đề (plugin tự bỏ liên kết khi bài đích chưa đăng)."""
    return f'<a href="/{CAT}/{slug}/">{text}</a>'


TRI = '<a href="/kien-thuc-tieu-hoa/dau-hieu-benh-tri-di-ngoai-ra-mau/">Dấu hiệu bệnh trĩ và đi ngoài ra máu</a>'
NGUYHIEM = '<a href="/dau-hieu-nguy-hiem/">trang Dấu hiệu nguy hiểm</a>'

# ---------------------------------------------------------------- tài liệu tham khảo dùng chung
R_NG12 = nice("ng12", "Suspected cancer: recognition and referral")
R_NG151 = nice("ng151", "Colorectal cancer")
R_ACS26 = ref("Wolf AMD, Hoffman RM, Walter LC, et al. Colorectal cancer screening: An update to the American Cancer Society guideline, 2026. CA Cancer J Clin. 2026;76(3):e70083.", doi="10.3322/caac.70083")
R_STAT26 = ref("Siegel RL, Wagle NS, Star J, et al. Colorectal cancer statistics, 2026. CA Cancer J Clin. 2026;76(2):e70067.", doi="10.3322/caac.70067")
R_GLOBO = ref("Sung H, Filho AM, Laversanne M, et al. Global cancer statistics 2024: GLOBOCAN estimates of incidence and mortality worldwide for 34 cancers in 186 countries. CA Cancer J Clin. 2026;76(4):e70090.", doi="10.3322/caac.70090")
R_VN = ref("International Agency for Research on Cancer. GLOBOCAN 2022: Viet Nam fact sheet.", url="https://gco.iarc.who.int/media/globocan/factsheets/populations/704-viet-nam-fact-sheet.pdf")
R_FRITZ = ref("Fritz CDL, Otegbeye EE, Zong X, et al. Red-flag signs and symptoms for earlier diagnosis of early-onset colorectal cancer. J Natl Cancer Inst. 2023;115(8):909–916.", doi="10.1093/jnci/djad068")
R_WCRF = ref("World Cancer Research Fund/American Institute for Cancer Research. Diet, nutrition, physical activity and colorectal cancer. Continuous Update Project, 2018.", url="https://www.wcrf.org/sites/default/files/Colorectal-cancer-report.pdf")
R_USPSTF = ref("US Preventive Services Task Force. Screening for Colorectal Cancer: Recommendation Statement. JAMA. 2021;325(19):1965–1977.", doi="10.1001/jama.2021.6238")
R_LIN = ref("Lin JS, Perdue LA, Henrikson NB, et al. Screening for Colorectal Cancer: Updated Evidence Report and Systematic Review for the US Preventive Services Task Force. JAMA. 2021;325(19):1978–1998.", doi="10.1001/jama.2021.4417")
R_MSTF17 = ref("Rex DK, Boland CR, Dominitz JA, et al. Colorectal Cancer Screening: Recommendations for Physicians and Patients From the U.S. Multi-Society Task Force on Colorectal Cancer. Gastroenterology. 2017;153(1):307–323.", doi="10.1053/j.gastro.2017.05.013")
R_ACG = ref("Shaukat A, Kahi CJ, Burke CA, et al. ACG Clinical Guidelines: Colorectal Cancer Screening 2021. Am J Gastroenterol. 2021;116(3):458–479.", doi="10.14309/ajg.0000000000001122")
R_PREP = ref("Jacobson BC, Anderson JC, Burke CA, et al. Optimizing Bowel Preparation Quality for Colonoscopy: Consensus Recommendations by the US Multi-Society Task Force on Colorectal Cancer. Gastroenterology. 2025;168(4):798–829.", doi="10.1053/j.gastro.2025.02.002")
R_NORD = ref("Bretthauer M, Løberg M, Wieszczy P, et al. Effect of Colonoscopy Screening on Risks of Colorectal Cancer and Related Death. N Engl J Med. 2022;387(17):1547–1556.", doi="10.1056/NEJMoa2208375")
R_MSTF20 = ref("Gupta S, Lieberman D, Anderson JC, et al. Recommendations for Follow-Up After Colonoscopy and Polypectomy: A Consensus Update by the US Multi-Society Task Force on Colorectal Cancer. Gastroenterology. 2020;158(4):1131–1153.", doi="10.1053/j.gastro.2019.10.026")
R_ESGE = ref("Hassan C, Antonelli G, Dumonceau JM, et al. Post-polypectomy colonoscopy surveillance: European Society of Gastrointestinal Endoscopy (ESGE) Guideline – Update 2020. Endoscopy. 2020;52(8):687–700.", doi="10.1055/a-1185-3109")
R_NCCN = ref("Benson AB, Venook AP, Adam M, et al. NCCN Guidelines Insights: Colon Cancer, Version 3.2026. J Natl Compr Canc Netw. 2026;24(11).", doi="10.6004/jnccn.2026.0051")
R_ESMO = ref("Argilés G, Tabernero J, Labianca R, et al. Localised colon cancer: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up. Ann Oncol. 2020;31(10):1291–1305.", doi="10.1016/j.annonc.2020.06.022")
R_ASCO2 = ref("Baxter NN, Kennedy EB, Bergsland E, et al. Adjuvant Therapy for Stage II Colon Cancer: ASCO Guideline Update. J Clin Oncol. 2022;40(8):892–910.", doi="10.1200/JCO.21.02538")
R_ASCRS = ref("Vogel JD, Felder SI, Bhama AR, et al. The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Management of Colon Cancer. Dis Colon Rectum. 2022;65(2):148–177.", doi="10.1097/DCR.0000000000002323")
R_ASCRSF = ref("Hardiman KM, Felder SI, Friedman G, et al. The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for the Surveillance and Survivorship Care of Patients After Curative Treatment of Colon and Rectal Cancer. Dis Colon Rectum. 2021;64(5):517–533.", doi="10.1097/DCR.0000000000001984")
R_OSTOMY = ref("Davis BR, Valente MA, Goldberg JE, et al. The American Society of Colon and Rectal Surgeons Clinical Practice Guidelines for Ostomy Surgery. Dis Colon Rectum. 2022;65(10):1173–1190.", doi="10.1097/DCR.0000000000002498")
R_ERAS = ref("Gustafsson UO, Rockall TA, Wexner S, et al. Guidelines for perioperative care in elective colorectal surgery: Enhanced Recovery After Surgery (ERAS) Society recommendations 2025. Surgery. 2025;184:109397.", doi="10.1016/j.surg.2025.109397")
R_ATOMIC = ref("Sinicrope FA, Ou FS, Arnold D, et al. Atezolizumab plus FOLFOX for Stage III Mismatch Repair–Deficient Colon Cancer. N Engl J Med. 2026;394(12):1155–1166.", doi="10.1056/NEJMoa2507874")
R_ALASCCA = ref("Martling A, Hed Myrberg I, Nilbert M, et al. Low-Dose Aspirin for PI3K-Altered Localized Colorectal Cancer. N Engl J Med. 2025;393(11):1051–1064.", doi="10.1056/NEJMoa2504650")
R_8HW = ref("André T, Elez E, Van Cutsem E, et al. Nivolumab plus Ipilimumab in Microsatellite-Instability–High Metastatic Colorectal Cancer. N Engl J Med. 2024;391(21):2014–2026.", doi="10.1056/NEJMoa2402141")
R_BRAF = ref("Elez E, Yoshino T, Shen L, et al. Encorafenib, Cetuximab, and mFOLFOX6 in BRAF-Mutated Colorectal Cancer. N Engl J Med. 2025;392(24):2425–2437.", doi="10.1056/NEJMoa2501912")
R_CHAL = ref("Courneya KS, Vardy JL, O’Callaghan CJ, et al. Structured Exercise after Adjuvant Chemotherapy for Colon Cancer. N Engl J Med. 2025;393(1):13–25.", doi="10.1056/NEJMoa2502760")
R_ESMOX = ref("Pentheroudakis G, Argilés G, Arnold D, et al. ESMO Clinical Practice Guideline Express Update on the adoption of physical exercise in patients with localised colon cancer. ESMO Open. 2026;11(2):106019.", doi="10.1016/j.esmoop.2025.106019")
R_ACSCOL = ref("American Cancer Society. Colostomy Care.", url="https://www.cancer.org/cancer/supportive-care/ostomies/colostomy/management.html")
R_MEDP = ref("MedlinePlus. Large bowel resection – discharge.", url="https://medlineplus.gov/ency/patientinstructions/000151.htm")
R_BYT = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị ung thư đại – trực tràng, ban hành kèm theo Quyết định số 2549/QĐ-BYT ngày 19/4/2018.", url="https://vnras.com/quyet-dinh-2549-qd-byt-nam-2018/")
R_BYTDD = ref("Bộ Y tế. Hướng dẫn chẩn đoán và điều trị dinh dưỡng cho người bệnh ung thư, ban hành theo Quyết định số 1768/QĐ-BYT ngày 18/6/2026.", url="https://kcb.vn/tin-tuc/huong-dan-chan-doan-va-dieu-tri-dinh-duong-cho-nguoi-benh-ung-thu.html")
R_HCM = ref("Pham DX, Phung AHT, Nguyen HD, et al. Trends in colorectal cancer incidence in Ho Chi Minh City, Vietnam (1996–2015): Joinpoint regression and age-period-cohort analyses. Cancer Epidemiol. 2022;77:102113.", doi="10.1016/j.canep.2022.102113")
R_YOUNG = ref("Sung H, Siegel RL, Laversanne M, et al. Colorectal cancer incidence trends in younger versus older adults: an analysis of population-based cancer registry data. Lancet Oncol. 2025;26(1):51–63.", doi="10.1016/S1470-2045(24)00600-4")
R_BSGIBD = ref("East JE, Gordon M, Nigam GB, et al. British Society of Gastroenterology guidelines on colorectal surveillance in inflammatory bowel disease. Gut. 2026;75(3):442–475.", doi="10.1136/gutjnl-2025-335023")
R_BSGFIT = ref("Monahan KJ, Davies MM, Abulafi M, et al. Faecal immunochemical testing (FIT) in patients with signs or symptoms of suspected colorectal cancer: a joint guideline from the ACPGBI and the BSG. Gut. 2022;71(10):1939–1962.", doi="10.1136/gutjnl-2022-327985")
R_JHER = ref("Tanakaya K, Yamaguchi T, Hirata K, et al. JSCCR guidelines 2024 for the clinical practice of hereditary colorectal cancer. Int J Clin Oncol. 2026;31(1):1–66.", doi="10.1007/s10147-025-02892-1")
R_CAPP3 = ref("Burn J, Borthwick G, Elliott F, et al. Aspirin for cancer prevention in individuals with Lynch syndrome: first results from the CaPP3 multicentre, randomised, double-blind, non-inferiority trial. Lancet Gastroenterol Hepatol. 2026;11(9):760–774.", doi="10.1016/S2468-1253(26)00114-7")
R_EHTG = ref("Seppälä TT, Latchford A, Negoi I, et al. European guidelines from the EHTG and ESCP for Lynch syndrome: an updated third edition of the Mallorca guidelines based on gene and gender. Br J Surg. 2021;108(5):484–498.", doi="10.1002/bjs.11902")
R_ACP = ref("Qaseem A, Harrod CS, Crandall CJ, et al. Screening for Colorectal Cancer in Asymptomatic Average-Risk Adults: A Guidance Statement From the American College of Physicians (Version 2). Ann Intern Med. 2023;176(8):1092–1100.", doi="10.7326/M23-0779")
R_APAC = ref("Sung JJY, Ng SC, Chan FKL, et al. An updated Asia Pacific Consensus Recommendations on colorectal cancer screening. Gut. 2015;64(1):121–132.", doi="10.1136/gutjnl-2013-306503")
R_QI = ref("Rex DK, Anderson JC, Butterly LF, et al. Quality Indicators for Colonoscopy. Am J Gastroenterol. 2024;119(9):1754–1780.", doi="10.14309/ajg.0000000000002972")
R_ESGECUT = ref("Ferlitsch M, Hassan C, Bisschops R, et al. Colorectal polypectomy and endoscopic mucosal resection: European Society of Gastrointestinal Endoscopy (ESGE) Guideline – Update 2024. Endoscopy. 2024;56(7):516–545.", doi="10.1055/a-2304-3219")
R_BSGPOL = ref("Rutter MD, East J, Rees CJ, et al. BSG/ACPGBI/PHE post-polypectomy and post-colorectal cancer resection surveillance guidelines. Gut. 2020;69(2):201–223.", doi="10.1136/gutjnl-2019-319858")
R_PPCS = ref("Tao X, Yao J. Navigating the Terrain of Post-Polypectomy Surveillance: Charting the Complex Landscape of Guidelines and Recurrence Risks. Can J Gastroenterol Hepatol. 2026;2026:2782582.", doi="10.1155/cjgh/2782582")
R_ESMO26 = ref("Cremolini C, Chalabi M, Elez E, et al. Metastatic colorectal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol. 2026;37(6):759–776.", doi="10.1016/j.annonc.2026.03.005")
R_ESMOR = ref("Hofheinz RD, Fokas E, Benhaim L, et al. Localised rectal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol. 2025;36(9):1007–1024.", doi="10.1016/j.annonc.2025.05.528")
R_ASCOR = ref("Scott AJ, Kennedy EB, Berlin J, et al. Management of Locally Advanced Rectal Cancer: ASCO Guideline. J Clin Oncol. 2024;42(28):3355–3375.", doi="10.1200/JCO.24.01160")
R_JSCCR = ref("Kinugasa Y, Uehara K, Yamaguchi K, et al. JSCCR guidelines 2024 for the treatment of colorectal cancer. Int J Clin Oncol. 2025;30(12):2410–2463.", doi="10.1007/s10147-025-02899-8")
R_CSCO = ref("Updates of CSCO guidelines for colorectal cancer version 2026. Chin J Cancer Res. 2026;38(3):329–335.", doi="10.21147/j.issn.1000-9604.2026.03.10")
R_NICHE = ref("Chalabi M, Verschoor YL, Tan PB, et al. Neoadjuvant Immunotherapy in Locally Advanced Mismatch Repair–Deficient Colon Cancer. N Engl J Med. 2024;390(21):1949–1958.", doi="10.1056/NEJMoa2400634")
R_IDEA = ref("André T, Meyerhardt J, Iveson T, et al. Effect of duration of adjuvant chemotherapy for patients with stage III colon cancer (IDEA collaboration). Lancet Oncol. 2020;21(12):1620–1629.", doi="10.1016/S1470-2045(20)30527-1")
R_STENT = ref("van Hooft JE, Veld JV, Arnold D, et al. Self-expandable metal stents for obstructing colonic and extracolonic cancer: ESGE Guideline – Update 2020. Endoscopy. 2020;52(5):389–407.", doi="10.1055/a-1140-3017")
R_FDA = ref("U.S. Food and Drug Administration. Safety labeling update for capecitabine and fluorouracil (5-FU) on risks associated with dihydropyrimidine dehydrogenase (DPD) deficiency.", url="https://www.fda.gov/drugs/resources-information-approved-drugs/safety-labeling-update-capecitabine-and-fluorouracil-5-fu-risks-associated-dihydropyrimidine")
R_NG89 = nice("ng89", "Venous thromboembolism in over 16s: reducing the risk of hospital-acquired deep vein thrombosis or pulmonary embolism")
R_VTE = ref("Key NS, Khorana AA, Kuderer NM, et al. Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: ASCO Guideline Update. J Clin Oncol. 2023;41(16):3063–3071.", doi="10.1200/JCO.23.00294")
R_SURV = ref("Rock CL, Thomson CA, Sullivan KR, et al. American Cancer Society nutrition and physical activity guideline for cancer survivors. CA Cancer J Clin. 2022;72(3):230–262.", doi="10.3322/caac.21719")
R_ASCOEX = ref("Ligibel JA, Bohlke K, May AM, et al. Exercise, Diet, and Weight Management During Cancer Treatment: ASCO Guideline. J Clin Oncol. 2022;40(22):2491–2507.", doi="10.1200/JCO.22.00687")
R_ESPENS = ref("Weimann A, Bezmarevic M, Braga M, et al. ESPEN guideline on clinical nutrition in surgery – Update 2025. Clin Nutr. 2025;53:222–261.", doi="10.1016/j.clnu.2025.08.029")
R_COLO = ref("Wille-Jørgensen P, Syk I, Smedh K, et al. Effect of More vs Less Frequent Follow-up Testing on Overall and Colorectal Cancer–Specific Mortality in Patients With Stage II or III Colorectal Cancer: The COLOFOL Randomized Clinical Trial. JAMA. 2018;319(20):2095–2103.", doi="10.1001/jama.2018.5623")
R_CEA = ref("MedlinePlus. CEA blood test.", url="https://medlineplus.gov/ency/article/003574.htm")

CAPCUU = ul([
    "Đi ngoài ra nhiều máu, máu cục, kèm choáng váng, vã mồ hôi hoặc ngất.",
    "Đau bụng dữ dội, bụng cứng, kèm sốt.",
    "Bụng chướng tăng dần, nôn, không trung tiện và đại tiện được (nghi tắc ruột).",
]) + f"<p>Gọi <strong>115</strong> hoặc đến cơ sở cấp cứu gần nhất. Xem thêm tại {NGUYHIEM}.</p>"

# ================================================================ 1. DẤU HIỆU, NGUY CƠ
B1 = "".join([
    "<p>Ung thư đại trực tràng là một trong những ung thư thường gặp nhất. Theo thống kê toàn cầu GLOBOCAN 2024 (công bố 7/2026), "
    "bệnh đứng <b>thứ ba về số ca mắc mới</b> và <b>thứ hai về số ca tử vong</b> trong các loại ung thư. "
    "Tại Việt Nam, GLOBOCAN 2022 ước tính có khoảng <b>16.800 ca mắc mới</b> và khoảng 8.500 ca tử vong trong một năm. "
    "Riêng tại TP.HCM, tỉ lệ mắc đã tăng từ 10,5 lên 17,9 trên 100.000 dân trong giai đoạn 1996–2015, nhanh nhất ở nhóm 50–64 tuổi.</p>",
    "<p>Điều đáng nói là đây cũng là một trong số ít ung thư <b>có thể ngăn ngừa</b>: phần lớn khối u phát triển chậm từ polyp, "
    "và polyp có thể được phát hiện, cắt bỏ trước khi thành ung thư. Nếu đã thành ung thư mà còn khu trú ở thành ruột, "
    "khoảng <b>91% người bệnh sống ít nhất 5 năm</b> (số liệu Hoa Kỳ, 2026). Bài viết giúp bạn nhận ra dấu hiệu cần đi khám, "
    "biết mình có thuộc nhóm nguy cơ cao không và những việc có thể làm để giảm nguy cơ.</p>",
    box("info", "Ba điều nên biết trước",
        ul([
            "Giai đoạn sớm <b>thường không có triệu chứng</b>. Vì vậy người từ 45 tuổi nên tầm soát dù đang khỏe mạnh.",
            "Phần lớn người đi ngoài ra máu <b>không</b> bị ung thư, nhưng không thể tự phân biệt qua màu máu.",
            "Bệnh đang tăng ở người dưới 50 tuổi tại nhiều nước. Còn trẻ không phải là lý do để bỏ qua triệu chứng.",
        ])),
    fig("utdt-dau-hieu.svg", "Dấu hiệu cần đi khám sớm và cần cấp cứu trong ung thư đại tràng", "Dấu hiệu cần đi khám. " + GRAPHIC),

    h2(1, "dai-trang-va-ung-thu", "Đại tràng và ung thư hình thành như thế nào?"),
    "<p>Đại tràng (ruột già) dài khoảng 1,5 mét, bao quanh ổ bụng như một khung hình chữ U ngược, nhận thức ăn đã tiêu hóa từ ruột non, "
    "hút bớt nước và tạo thành phân. Đoạn cuối, dài khoảng 12–15 cm, là trực tràng, nối với hậu môn. "
    "Ung thư ở hai nơi này có nhiều điểm giống nhau nên thường được gọi chung là <b>ung thư đại trực tràng</b>; "
    "cách điều trị có vài điểm khác.</p>",
    "<p>Hầu hết ung thư đại tràng bắt đầu từ một <b>polyp</b>, tức khối nhỏ mọc lồi trên niêm mạc ruột. "
    "Chỉ một phần nhỏ polyp trở thành ung thư, và quá trình này thường kéo dài <b>khoảng 10–20 năm</b>. "
    f"Khoảng thời gian dài đó chính là cơ hội để phát hiện và cắt polyp (xem bài {a(S3, 'Polyp đại tràng')}).</p>",

    h2(2, "dau-hieu", "Các dấu hiệu cần chú ý"),
    "<p>Khi khối u lớn lên, nó có thể chảy máu, làm hẹp lòng ruột hoặc gây mệt mỏi toàn thân. Những dấu hiệu nên đi khám:</p>",
    ul([
        "<b>Máu trong phân</b>: máu đỏ tươi, máu sẫm, phân đen, hoặc máu lẫn nhầy.",
        "<b>Thay đổi thói quen đại tiện</b> kéo dài: tiêu chảy, táo bón, hoặc hai tình trạng xen kẽ; phân nhỏ dẹt hơn trước.",
        "<b>Thiếu máu thiếu sắt</b>: xanh xao, mệt, hụt hơi khi gắng sức, đôi khi chỉ phát hiện qua xét nghiệm máu. "
        "Đây có thể là dấu hiệu duy nhất, do khối u rỉ máu ít một mà mắt thường không thấy.",
        "<b>Đau bụng</b> âm ỉ hoặc từng cơn kéo dài, hoặc sờ thấy khối ở bụng.",
        "<b>Sụt cân</b> không chủ ý, chán ăn.",
        "<b>Mót rặn</b>, cảm giác đi chưa hết phân, thường gặp khi u ở trực tràng.",
    ]),
    "<p>Triệu chứng còn tùy vị trí khối u. U bên phải thường kín đáo, hay được phát hiện muộn qua thiếu máu; "
    "u bên trái dễ làm hẹp ruột và thay đổi đại tiện hơn.</p>",
    box("info", "Hướng dẫn của Bộ Y tế ghi nhận",
        "<p>Theo Hướng dẫn chẩn đoán và điều trị ung thư đại – trực tràng của Bộ Y tế (Quyết định 2549/QĐ-BYT), "
        "<strong>đi ngoài ra nhầy máu là triệu chứng hay gặp nhất</strong>; người bệnh có thể gầy sút <strong>5–10 kg trong 2–4 tháng</strong>. "
        "Hướng dẫn cũng nhấn mạnh việc thăm trực tràng bằng ngón tay, vì cách khám đơn giản này có thể phát hiện khối u ở trực tràng thấp và giữa.</p>"),
    fig("utdt-vi-tri.svg", "Vị trí khối u ở đại tràng phải, đại tràng trái, trực tràng và triệu chứng hay gặp",
        "Vị trí khối u và triệu chứng thường gặp. Đồ họa: Family Doctor, hình sơ họa"),
    box("danger", "Đi cấp cứu ngay khi có", CAPCUU),

    h2(3, "tri-hay-ung-thu", "Đi ngoài ra máu: trĩ hay ung thư?"),
    "<p>Trĩ là nguyên nhân rất thường gặp của đi ngoài ra máu và <b>trĩ không biến thành ung thư</b>. "
    "Vấn đề là một người có thể vừa bị trĩ vừa có polyp hoặc ung thư. Bảng dưới đây chỉ để tham khảo, không thay được thăm khám:</p>",
    table(["Đặc điểm", "Nghiêng về trĩ", "Cần tìm nguyên nhân khác"], [
        ["Máu", "Đỏ tươi, dính giấy hoặc nhỏ giọt cuối lúc đi", "Sẫm màu, lẫn trong phân, lẫn nhầy"],
        ["Đại tiện", "Vẫn như trước, có thể táo bón", "Thay đổi kéo dài, phân nhỏ dẹt, mót rặn"],
        ["Toàn thân", "Khỏe bình thường", "Mệt, thiếu máu, sụt cân"],
        ["Hoàn cảnh", "Từng được khám và xác định là trĩ", "Từ 45 tuổi chưa từng soi đại tràng, hoặc gia đình có người mắc bệnh"],
    ]),
    f"<p>Khi máu tái diễn, khi bạn từ 45 tuổi trở lên hoặc có thêm bất kỳ dấu hiệu nào ở cột phải, hãy đi khám thay vì tự mua thuốc trĩ. "
    f"Đọc thêm: {TRI}.</p>",

    h2(4, "nguoi-duoi-50-tuoi", "Người dưới 50 tuổi cũng cần cảnh giác"),
    "<p>Theo báo cáo năm 2026 của Hội Ung thư Hoa Kỳ (ACS), tỉ lệ mắc mới ở người lớn từ 20–49 tuổi <b>tăng khoảng 3% mỗi năm</b>, "
    "trong khi giảm ở người từ 65 tuổi. Đây không phải chuyện riêng của Hoa Kỳ: một phân tích trên 50 quốc gia và vùng lãnh thổ "
    "(Lancet Oncology, 2025) thấy tỉ lệ mắc ở người 25–49 tuổi đang tăng tại <b>27 nơi</b>. Người trẻ hay bị chẩn đoán muộn vì cả người bệnh lẫn người thân đều nghĩ "
    "“còn trẻ, chắc chỉ là trĩ hoặc rối loạn tiêu hóa”.</p>",
    "<p>Một nghiên cứu trên 5.075 người mắc bệnh trước 50 tuổi (Fritz và cộng sự, 2023) ghi nhận bốn dấu hiệu xuất hiện từ "
    "3 tháng đến 2 năm trước khi được chẩn đoán: <b>chảy máu trực tràng, thiếu máu thiếu sắt, tiêu chảy và đau bụng</b>. "
    "So với người cùng tuổi, người có một dấu hiệu có nguy cơ cao gần gấp 2 lần, người có từ ba dấu hiệu cao gấp khoảng 6,5 lần. "
    "Nguy cơ của một người trẻ nhìn chung vẫn thấp, nhưng nếu có những dấu hiệu này, nhất là chảy máu hoặc thiếu máu, "
    "nên đi khám sớm.</p>",

    h2(5, "ai-co-nguy-co", "Ai có nguy cơ cao hơn?"),
    fig("utdt-nguy-co.svg", "Yếu tố nguy cơ ung thư đại tràng thay đổi được và không thay đổi được",
        "Các yếu tố làm tăng nguy cơ ung thư đại tràng. " + GRAPHIC),
    h3("tien-su-gia-dinh", "Tiền sử gia đình và bệnh di truyền"),
    "<p>Hãy hỏi người thân bậc một (cha mẹ, anh chị em ruột, con) xem có ai từng bị ung thư đại trực tràng hoặc polyp lớn, "
    "và <b>mắc khi bao nhiêu tuổi</b>. Thông tin này quyết định bạn nên tầm soát từ khi nào. "
    "Nghĩ tới bệnh di truyền khi nhiều người trong nhà mắc ung thư đại trực tràng hoặc ung thư nội mạc tử cung, "
    "hoặc có người mắc trước 50 tuổi. Theo hướng dẫn Nhật Bản 2024 (JSCCR), khoảng <b>5%</b> ung thư đại trực tràng là bệnh di truyền. "
    "Các hội chứng được Bộ Y tế và quốc tế nhắc tới:</p>",
    ul([
        "<b>Hội chứng Lynch</b>: làm tăng nguy cơ ung thư đại tràng, nội mạc tử cung và một số ung thư khác. "
        "Người mang gen được nội soi đại tràng sớm và dày hơn. NICE cho phép cân nhắc uống aspirin hằng ngày trên 2 năm để giảm nguy cơ. "
        "Thử nghiệm CaPP3 (Lancet Gastroenterology & Hepatology, 2026) gợi ý liều thấp 100 mg có hiệu quả gần với liều cao và ít tác dụng phụ hơn, "
        "nhưng thuốc <b>chỉ dùng khi bác sĩ chỉ định</b>.",
        "<b>Bệnh đa polyp tuyến gia đình (FAP)</b>, gồm cả thể <b>Gardner</b>: ruột có hàng trăm polyp từ khi còn trẻ, gần như chắc chắn thành ung thư nếu không điều trị.",
        "<b>Hội chứng Peutz-Jeghers</b>: hiếm gặp, thường có đốm sẫm màu quanh môi, miệng và polyp ở ruột non, đại tràng.",
    ]),
    h3("benh-ruot-man-tinh", "Bệnh viêm ruột mạn tính"),
    "<p>Viêm loét đại tràng và bệnh Crohn ở đại tràng kéo dài nhiều năm làm tăng nguy cơ. Hướng dẫn mới của Hội Tiêu hóa Anh (BSG 2025) khuyên "
    "đánh giá để nội soi theo dõi <b>từ 8 năm sau khi bắt đầu có triệu chứng</b>, rồi lặp lại mỗi 1–3 năm tùy nguy cơ của từng người; "
    "người có kèm <b>viêm xơ đường mật nguyên phát</b> cần nội soi ngay khi được chẩn đoán và mỗi năm sau đó. Lưu ý: <b>hội chứng ruột kích thích</b>, hay được gọi là “viêm đại tràng co thắt”, "
    "là bệnh khác và không làm tăng nguy cơ ung thư.</p>",
    h3("loi-song", "Ăn uống và lối sống"),
    "<p>Theo tổng kết của Quỹ Nghiên cứu Ung thư Thế giới (WCRF/AICR), bằng chứng mạnh cho thấy các yếu tố sau có liên quan:</p>",
    table(["Làm tăng nguy cơ", "Giúp giảm nguy cơ"], [
        ["<b>Thịt chế biến sẵn</b> (xúc xích, thịt hun khói, lạp xưởng): mỗi 50 g ăn hằng ngày làm tăng nguy cơ khoảng 16%",
         "<b>Vận động</b> đều đặn"],
        ["<b>Thịt đỏ</b> ăn nhiều (bò, heo, dê)", "<b>Ngũ cốc nguyên hạt</b>: khoảng 90 g mỗi ngày giảm nguy cơ khoảng 17%"],
        ["<b>Rượu bia</b>, nhất là từ khoảng 2 ly chuẩn mỗi ngày", "Thực phẩm giàu <b>chất xơ</b>"],
        ["<b>Thừa cân</b>, béo bụng", "Sữa và thực phẩm giàu <b>canxi</b>"],
    ]),
    "<p>Hút thuốc lá cũng làm tăng nguy cơ polyp và ung thư đại trực tràng. Bộ Y tế còn lưu ý chế độ ăn nhiều mỡ động vật, ít chất xơ, "
    "và thực phẩm có chứa <b>benzopyren, nitrosamin</b> (có trong đồ nướng cháy, hun khói, thịt ướp muối).</p>",

    h2(6, "di-kham-nhu-the-nao", "Đi khám: bác sĩ sẽ làm gì?"),
    "<p>Bác sĩ hỏi triệu chứng, tiền sử gia đình, thuốc đang dùng, khám bụng và <b>thăm trực tràng bằng ngón tay</b>. "
    "Đây là bước nhanh, ít khó chịu và có thể phát hiện ngay khối u thấp. Các xét nghiệm thường gặp:</p>",
    ul([
        "<b>Công thức máu, ferritin</b> để tìm thiếu máu thiếu sắt.",
        "<b>Xét nghiệm máu ẩn trong phân (FIT)</b>. Tại Anh, NICE cùng Hội Tiêu hóa và Hội Phẫu thuật đại trực tràng (BSG/ACPGBI 2022) dùng FIT "
        "để chọn người cần soi gấp. Kết quả từ <b>10 microgam hemoglobin/gam phân</b> trở lên cần được chuyển khám nghi ngờ ung thư.",
        "<b>Nội soi đại tràng</b>: cách chính xác nhất để thấy tổn thương và lấy mẫu sinh thiết. "
        "Bác sĩ có thể chỉ định nội soi ngay mà không cần FIT, nhất là khi sờ thấy khối u hoặc nghi ngờ nhiều.",
    ]),
    h3("nice-fit", "Theo NICE, ai có triệu chứng nên được làm FIT?"),
    table(["Tuổi", "Triệu chứng"], [
        ["<b>Mọi tuổi</b> (người lớn)", "Khối ở bụng, thay đổi thói quen đại tiện, hoặc thiếu máu thiếu sắt"],
        ["<b>Dưới 50</b>", "Chảy máu trực tràng <b>kèm</b> đau bụng hoặc sụt cân không rõ lý do"],
        ["<b>Từ 40</b>", "Vừa sụt cân vừa đau bụng không rõ lý do"],
        ["<b>Từ 50</b>", "Chỉ cần một trong các dấu hiệu không rõ lý do: chảy máu trực tràng, đau bụng, sụt cân"],
        ["<b>Từ 60</b>", "Thiếu máu, kể cả khi không thiếu sắt"],
    ]),
    "<p>Ở nơi có sẵn nội soi đại tràng, bác sĩ có thể chỉ định nội soi thẳng cho những trường hợp này mà không cần qua FIT. "
    "Nếu sờ thấy khối ở trực tràng hoặc hậu môn thì không cần chờ FIT.</p>",
    box("warn", "FIT âm tính chưa đủ để yên tâm khi còn triệu chứng",
        "<p>NICE lưu ý không được trì hoãn chuyển khám khi vẫn nghi ngờ nhiều, dù FIT thấp. "
        "Nếu triệu chứng còn hoặc nặng thêm, hãy quay lại khám. Xét nghiệm máu <strong>CEA</strong> bình thường cũng không loại trừ được ung thư.</p>"),

    h2(7, "giam-nguy-co", "Bạn có thể làm gì để giảm nguy cơ?"),
    ul([
        f"<b>Tầm soát đúng tuổi</b>: từ 45 tuổi, hoặc sớm hơn nếu gia đình có người mắc bệnh. Đây là việc có ích nhất (xem bài {a(S2, 'Tầm soát ung thư đại tràng')}).",
        "<b>Vận động</b> ít nhất 150 phút mỗi tuần, ngồi ít lại.",
        "<b>Ăn nhiều rau, đậu, trái cây, ngũ cốc nguyên hạt</b>; hạn chế thịt chế biến sẵn, ăn thịt đỏ vừa phải.",
        "<b>Giữ cân nặng hợp lý, bỏ thuốc lá, hạn chế rượu bia</b>.",
        "<b>Không tự uống aspirin</b> để phòng ung thư: thuốc có thể gây chảy máu dạ dày, chảy máu não. Chỉ dùng khi bác sĩ cân nhắc lợi hại cho bạn.",
    ]),
])
F1 = [
    ("Ung thư đại tràng có di truyền không?", "Phần lớn trường hợp không do một gen di truyền cụ thể. Một phần nhỏ liên quan hội chứng Lynch hoặc bệnh đa polyp gia đình. Nếu cha mẹ, anh chị em ruột hoặc con mắc bệnh, bạn nên báo bác sĩ để được tầm soát sớm hơn."),
    ("Đi ngoài ra máu đỏ tươi có phải ung thư không?", "Đa số do trĩ hoặc nứt kẽ hậu môn, nhưng polyp và ung thư ở đoạn thấp cũng có thể gây máu đỏ tươi. Máu tái diễn, tuổi từ 45 trở lên, thiếu máu, sụt cân hoặc thay đổi đại tiện là lý do để đi khám và có thể cần nội soi."),
    ("Viêm đại tràng co thắt có thành ung thư không?", "Không. Hội chứng ruột kích thích không làm tăng nguy cơ ung thư. Tuy vậy, triệu chứng hai bệnh có thể giống nhau; nếu xuất hiện máu trong phân, sụt cân, thiếu máu hoặc triệu chứng mới sau 45 tuổi, cần đi khám lại."),
    ("Xét nghiệm CEA bình thường thì có yên tâm không?", "Không. CEA thường bình thường ở giai đoạn sớm và có thể tăng do hút thuốc, bệnh gan hoặc viêm ruột. Xét nghiệm này dùng để theo dõi sau điều trị, không dùng để tầm soát."),
    ("Ung thư đại tràng có chữa khỏi không?", "Nhiều người được chữa khỏi khi phát hiện sớm. Theo số liệu Hoa Kỳ năm 2026, khoảng 91% người bệnh sống ít nhất 5 năm khi u còn khu trú, so với 13% khi đã di căn xa."),
]

# ================================================================ 2. TẦM SOÁT
B2 = "".join([
    "<p>Tầm soát là làm xét nghiệm <b>khi bạn đang khỏe, chưa có triệu chứng</b>, để tìm polyp hoặc ung thư ở giai đoạn sớm. "
    "Với ung thư đại tràng, tầm soát có hai lợi ích: phát hiện sớm khi dễ chữa, và <b>ngăn ung thư hình thành</b> nhờ cắt polyp.</p>",
    "<p>Nếu bạn <b>đang</b> đi ngoài ra máu, thiếu máu, sụt cân hoặc thay đổi thói quen đại tiện, bạn cần đi khám để chẩn đoán chứ không phải tầm soát, "
    f"ở bất kỳ tuổi nào (xem bài {a(S1, 'Ung thư đại tràng: dấu hiệu, nguyên nhân')}).</p>",
    box("info", "Điểm mới năm 2026",
        ul([
            "Hội Ung thư Hoa Kỳ (ACS) cập nhật hướng dẫn tháng 5/2026: tiếp tục khuyên người nguy cơ trung bình tầm soát <b>từ 45 đến 75 tuổi</b>.",
            "Thêm lựa chọn xét nghiệm phân tìm RNA hoặc DNA thế hệ mới, làm mỗi 3 năm.",
            "<b>Xét nghiệm máu</b> tìm ung thư đại trực tràng <b>chưa phải lựa chọn ưu tiên</b>, vì dễ bỏ sót polyp nguy cơ cao và ung thư giai đoạn I.",
            "Kết quả bất thường ở bất kỳ xét nghiệm nào cũng phải được nội soi đại tràng, <b>tốt nhất trong vòng 6 tháng</b>.",
        ])
        ),
    fig("tsdt-bat-dau.svg", "Tuổi bắt đầu tầm soát ung thư đại tràng theo mức nguy cơ", "Tuổi bắt đầu tầm soát. " + GRAPHIC),

    h2(1, "tu-may-tuoi", "Bắt đầu từ mấy tuổi, đến khi nào thì dừng?"),
    "<p><b>Người nguy cơ trung bình</b> là người không có triệu chứng, chưa từng bị polyp nguy cơ cao hay ung thư đại trực tràng, "
    "không mắc viêm loét đại tràng hoặc bệnh Crohn, và không có người thân bậc một mắc bệnh. Lịch khuyến cáo:</p>",
    table(["Tuổi", "Khuyến cáo"], [
        ["<b>45–75</b>", "Nên tầm soát đều đặn (ACS 2026, USPSTF 2021)"],
        ["<b>76–85</b>", "Quyết định theo từng người: sức khỏe, bệnh kèm, kết quả tầm soát trước đây và mong muốn cá nhân"],
        ["<b>Trên 85</b>, hoặc kỳ vọng sống dưới 10 năm", "Không nên tầm soát nữa vì nguy cơ có thể lớn hơn lợi ích"],
    ]),
    h3("cac-huong-dan", "Các hướng dẫn trên thế giới khuyên thế nào?"),
    "<p>Các tổ chức lớn đều khuyên tầm soát, chỉ khác nhau ở tuổi bắt đầu và xét nghiệm ưu tiên:</p>",
    table(["Hướng dẫn", "Tuổi và cách tầm soát"], [
        ["<b>ACS 2026</b> (Hội Ung thư Hoa Kỳ)", "<b>45–75 tuổi.</b> FIT mỗi năm hoặc nội soi mỗi 10 năm; thêm xét nghiệm phân DNA, RNA mỗi 3 năm"],
        ["<b>USPSTF 2021</b> (Hoa Kỳ)", "<b>45–75 tuổi.</b> Mức khuyến cáo mạnh nhất cho 50–75 tuổi; 45–49 tuổi cũng nên làm"],
        ["<b>ACG 2021</b> (Hội Tiêu hóa Hoa Kỳ)", "<b>45–75 tuổi.</b> Ưu tiên hai cách: nội soi đại tràng hoặc FIT"],
        ["<b>ACP 2023</b> (Hội Bác sĩ Nội khoa Hoa Kỳ)", "<b>50–75 tuổi.</b> FIT mỗi 2 năm hoặc nội soi mỗi 10 năm; ở tuổi 45–49 cần bàn kỹ lợi và hại"],
        ["<b>Châu Á – Thái Bình Dương 2015</b>", "<b>50–75 tuổi.</b> Ưu tiên FIT định lượng; chấm điểm nguy cơ để chọn người nên nội soi ngay"],
    ]),
    "<p><b>Tại Việt Nam</b>, Bộ Y tế đã có hướng dẫn chẩn đoán và điều trị ung thư đại – trực tràng (Quyết định 2549/QĐ-BYT), "
    "nhưng văn bản này chưa có phần tầm soát cho người khỏe mạnh. Bài viết chọn mốc <b>45 tuổi</b> theo các hướng dẫn mới nhất, "
    "vì bệnh đang tăng ở người trẻ. Nếu bạn 45–49 tuổi, khỏe mạnh và còn phân vân, FIT là bước khởi đầu nhẹ nhàng. "
    "Hãy hỏi bác sĩ về lựa chọn phù hợp và phần chi phí được bảo hiểm y tế chi trả.</p>",
    box("info", "Yếu tố khiến bác sĩ khuyên bạn nội soi thay vì chỉ làm FIT",
        "<p>Đồng thuận châu Á – Thái Bình Dương xếp năm yếu tố sau là làm tăng nguy cơ: <strong>tuổi cao, nam giới, gia đình có người mắc bệnh, "
        "hút thuốc lá và béo phì</strong>. Càng nhiều yếu tố, càng nên chọn nội soi đại tràng ngay từ đầu.</p>"),
    "<p><b>Người nguy cơ cao hơn</b> cần bắt đầu sớm hơn hoặc soi dày hơn:</p>",
    ul([
        "<b>Một người thân bậc một mắc ung thư đại trực tràng hoặc polyp nguy cơ cao trước 60 tuổi, hoặc từ hai người thân trở lên</b>: "
        "nội soi từ 40 tuổi, hoặc sớm hơn 10 năm so với tuổi người thân mắc trẻ nhất, tùy mốc nào đến trước; lặp lại mỗi 5 năm. "
        "Ví dụ: cha mắc bệnh lúc 47 tuổi thì con nên soi từ 37 tuổi.",
        "<b>Một người thân bậc một mắc từ 60 tuổi trở lên</b>: bắt đầu từ 40 tuổi, chọn xét nghiệm và khoảng cách như người nguy cơ trung bình.",
        "<b>Hội chứng Lynch</b>: theo dõi tại chuyên khoa, lịch tùy gen đột biến. Hoa Kỳ (USMSTF) khuyên soi từ 20–25 tuổi, mỗi 1–2 năm. "
        "Châu Âu (EHTG/ESCP 2021) khuyên từ 25 tuổi nếu mang gen <i>MLH1, MSH2</i>, từ 35 tuổi nếu mang gen <i>MSH6, PMS2</i>, thường mỗi 2–3 năm.",
        "<b>Viêm loét đại tràng, bệnh Crohn ở đại tràng</b>: từ 8 năm sau khi bắt đầu có triệu chứng, rồi mỗi 1–3 năm tùy nguy cơ (BSG 2025). "
        "Có kèm viêm xơ đường mật nguyên phát: soi ngay khi được chẩn đoán và mỗi năm.",
        f"<b>Đã từng cắt polyp</b>: theo lịch riêng dựa trên kết quả giải phẫu bệnh (xem bài {a(S3, 'Polyp đại tràng')}).",
    ]),

    h2(2, "cac-xet-nghiem", "Có những cách tầm soát nào?"),
    fig("tsdt-lua-chon.svg", "Các xét nghiệm tầm soát ung thư đại tràng và khoảng cách làm lại",
        "Các lựa chọn tầm soát cho người nguy cơ trung bình. " + GRAPHIC),
    h3("fit", "Xét nghiệm máu ẩn trong phân (FIT)"),
    "<p>FIT tìm lượng máu người rất nhỏ trong phân mà mắt thường không thấy. Bạn lấy mẫu tại nhà, không cần nhịn ăn hay kiêng thịt, "
    "không cần uống thuốc xổ. Theo tổng quan cho USPSTF 2021, <b>một lần</b> FIT phát hiện được khoảng <b>74%</b> số ung thư "
    "và cho kết quả đúng là âm tính ở khoảng 94% người không bị ung thư. FIT ít nhạy hơn với polyp, vì polyp không chảy máu liên tục. "
    "Vì vậy phải <b>làm lại mỗi năm</b>; làm một lần rồi thôi thì lợi ích giảm nhiều.</p>",
    "<p>Không lấy mẫu khi đang chảy máu trĩ hoặc đang hành kinh. Nộp mẫu đúng thời hạn ghi trên bộ dụng cụ.</p>",
    h3("dna-rna", "Xét nghiệm DNA hoặc RNA trong phân"),
    "<p>Kết hợp tìm máu ẩn và dấu ấn di truyền của tế bào bất thường. Loại này nhạy hơn FIT "
    "(khoảng 93% với ung thư ở thế hệ đầu) nhưng dương tính giả nhiều hơn, giá cao hơn và chưa phổ biến ở Việt Nam.</p>",
    h3("noi-soi", "Nội soi đại tràng"),
    "<p>Bác sĩ đưa ống soi mềm qua hậu môn, quan sát toàn bộ đại tràng và <b>cắt polyp ngay trong lúc soi</b>. "
    "Nếu ruột sạch và kết quả bình thường, người nguy cơ trung bình 10 năm sau mới cần soi lại. "
    "Nhược điểm: phải uống thuốc làm sạch ruột và có nguy cơ biến chứng, dù hiếm: "
    "theo tổng quan cho USPSTF 2021, cứ 10.000 lần nội soi tầm soát có khoảng <b>3 ca thủng ruột</b> và <b>15 ca chảy máu nặng</b>. "
    "Nguy cơ tăng theo tuổi và khi cắt polyp lớn.</p>",
    "<p>Trong thử nghiệm NordICC (Bắc Âu và Ba Lan, 2022), nhóm được <b>mời</b> nội soi có nguy cơ ung thư đại trực tràng sau 10 năm "
    "là 0,98%, so với 1,20% ở nhóm không được mời, dù chỉ 42% người được mời đi soi. Sau 10 năm, số tử vong giữa hai nhóm chưa khác nhau rõ rệt.</p>",
    h3("ct-sigma", "Chụp CT đại tràng và nội soi đại tràng sigma"),
    "<p>Đều làm mỗi 5 năm. CT đại tràng (nội soi ảo) không cần đưa ống soi sâu nhưng vẫn phải làm sạch ruột, có tia X và không cắt được polyp. "
    "Nội soi đại tràng sigma chỉ xem được đoạn cuối, có thể bỏ sót u bên phải.</p>",
    box("warn", "Cẩn thận với “gói tầm soát ung thư qua máu”",
        "<p><strong>CEA</strong> và các dấu ấn ung thư khác trong máu <strong>không được khuyến cáo để tầm soát</strong>: "
        "CEA có thể bình thường khi đã bị ung thư, và tăng ở người hút thuốc, bệnh gan, viêm ruột. "
        "Xét nghiệm máu tìm DNA khối u thế hệ mới là loại khác, đã được cấp phép ở Hoa Kỳ, nhưng ACS 2026 chỉ khuyên dùng "
        "cho người từ chối hoặc không hoàn thành các cách tầm soát ưu tiên.</p>"),

    h2(3, "chon-cach-nao", "Nên chọn cách nào?"),
    "<p>ACS nhấn mạnh: <b>xét nghiệm tốt nhất là xét nghiệm bạn thực hiện được</b>. Gợi ý để trao đổi với bác sĩ:</p>",
    table(["Nếu bạn…", "Có thể nghĩ tới"], [
        ["Có người thân bậc một mắc bệnh trước 60 tuổi, từng có polyp nguy cơ cao", "<b>Nội soi đại tràng</b>, không dùng FIT thay thế"],
        ["Muốn làm một lần, vừa tìm vừa cắt polyp", "Nội soi đại tràng"],
        ["Ngại nội soi, ngại uống thuốc xổ, ở xa bệnh viện", "FIT <b>mỗi năm</b>, và sẵn sàng nội soi nếu dương tính"],
        ["Đang dùng thuốc chống đông, có bệnh tim phổi nặng", "Hỏi bác sĩ; FIT có thể là bước đầu phù hợp"],
    ]),

    h2(4, "doc-ket-qua", "Kết quả có nghĩa là gì?"),
    ul([
        "<b>FIT dương tính</b> không có nghĩa là bị ung thư: máu có thể do trĩ, viêm hoặc polyp. Nhưng bạn <b>cần nội soi đại tràng</b>, "
        "tốt nhất trong vòng 6 tháng. Không làm lại FIT để “kiểm tra cho chắc” rồi bỏ qua nội soi nếu lần sau âm tính.",
        "<b>FIT âm tính</b>: làm lại sau 1 năm. Nếu có triệu chứng trong thời gian đó, đi khám ngay, không chờ lần tầm soát sau.",
        "<b>Nội soi bình thường</b>, ruột sạch, soi hết đại tràng: 10 năm sau soi lại nếu bạn thuộc nhóm nguy cơ trung bình.",
        "<b>Nội soi khi ruột chưa sạch</b>: có thể phải soi lại sớm, thường trong vòng 1 năm.",
    ]),

    h2(5, "chuan-bi-noi-soi", "Chuẩn bị nội soi đại tràng thế nào cho tốt?"),
    "<p>Ruột sạch quyết định chất lượng cuộc soi. Hướng dẫn 2025 của nhóm chuyên gia đa hội Hoa Kỳ (USMSTF) có vài điểm dễ chịu hơn trước: "
    "chỉ cần ăn ít chất xơ <b>ngày hôm trước</b>, có thể dùng thuốc thể tích ít (khoảng 2 lít trở xuống) nếu không có nguy cơ sạch ruột kém, "
    "và nên <b>chia thuốc làm hai lần</b>.</p>",
    fig("tsdt-chuan-bi.svg", "Năm bước chuẩn bị nội soi đại tràng", "Các bước chuẩn bị nội soi đại tràng. " + GRAPHIC),
    ul([
        "<b>Báo trước mọi thuốc đang dùng</b>, nhất là thuốc chống đông (warfarin, rivaroxaban, apixaban, dabigatran), clopidogrel, "
        "insulin, thuốc nhóm SGLT2, thuốc tiêm giảm cân hoặc đái tháo đường nhóm GLP-1, viên sắt. Không tự ngưng thuốc.",
        "<b>Báo bệnh thận, suy tim, táo bón nặng, từng mổ bụng</b> để bác sĩ chọn loại thuốc xổ và cách chuẩn bị an toàn.",
        "<b>Nước uống trong</b> (nước lọc, nước đường, nước điện giải không màu đỏ hoặc tím) giúp bù nước. Phân cuối cùng nên lỏng, vàng trong như nước tiểu.",
        "Soi buổi chiều có thể uống toàn bộ thuốc trong buổi sáng cùng ngày, nếu bệnh viện hướng dẫn như vậy.",
    ]),

    h2(6, "noi-soi-chat-luong", "Thế nào là một cuộc nội soi chất lượng?"),
    "<p>Hai người cùng đi nội soi có thể nhận được mức bảo vệ khác nhau, tùy cuộc soi có kỹ hay không. "
    "Hội Tiêu hóa và Hội Nội soi Hoa Kỳ (ACG/ASGE 2024) dùng các tiêu chí sau để đánh giá:</p>",
    table(["Tiêu chí", "Ý nghĩa với bạn"], [
        ["<b>Ruột đủ sạch</b>", "Phiếu kết quả nên ghi mức độ sạch. Ruột bẩn che mất polyp, phải soi lại sớm"],
        ["<b>Soi tới manh tràng</b>", "Đã xem hết đại tràng. Phiếu thường có ảnh chụp manh tràng"],
        ["<b>Thời gian rút ống soi</b> trung bình từ 8 phút", "Bác sĩ quan sát chủ yếu lúc rút ống; rút quá nhanh dễ bỏ sót"],
        ["<b>Tỉ lệ phát hiện u tuyến</b> từ 35% ở người trên 45 tuổi", "Chỉ số của bác sĩ hoặc cơ sở nội soi: càng cao, càng ít bỏ sót"],
    ]),
    "<p>Bạn hoàn toàn có thể hỏi: “Ruột của tôi có sạch không? Đã soi tới manh tràng chưa? Khi nào tôi cần soi lại?”. "
    "Hãy giữ phiếu kết quả và hình ảnh cho lần khám sau.</p>",

    h2(7, "sau-noi-soi", "Trong và sau khi nội soi"),
    "<p>Cuộc soi thường kéo dài 30–60 phút. Bạn có thể được tiêm thuốc an thần hoặc gây mê nhẹ nên ít đau; "
    "sau soi hay đầy hơi, đau quặn nhẹ vài giờ. Nếu dùng thuốc an thần, cần có người đưa về, không lái xe và không làm việc nguy hiểm trong ngày.</p>",
    box("danger", "Đến bệnh viện ngay sau nội soi nếu có",
        ul(["Đau bụng tăng dần hoặc bụng cứng, chướng.", "Sốt, rét run.", "Đi ngoài ra máu nhiều hoặc máu cục; chảy máu có thể xảy ra trong vòng khoảng 2 tuần sau cắt polyp.",
            "Khó thở, choáng, ngất."]) + "<p>Gọi <strong>115</strong> khi choáng, ngất hoặc chảy máu nhiều.</p>"),
])
F2 = [
    ("Nội soi đại tràng có đau không?", "Thường chỉ căng tức, đau quặn nhẹ. Có thể dùng thuốc an thần hoặc gây mê để dễ chịu hơn. Nhiều người thấy việc uống thuốc xổ khó chịu hơn lúc soi."),
    ("Làm FIT mỗi năm có thay được nội soi không?", "Có, với người nguy cơ trung bình, miễn là làm đều mỗi năm và chịu nội soi khi kết quả dương tính. Người có người thân mắc bệnh sớm, từng có polyp nguy cơ cao hoặc đang có triệu chứng thì cần nội soi."),
    ("Vì sao nơi khuyên tầm soát từ 45 tuổi, nơi khuyên từ 50 tuổi?", "Vì các tổ chức cân nhắc khác nhau giữa lợi ích và bất lợi ở tuổi 45–49. ACS, USPSTF và ACG chọn 45 tuổi do bệnh đang tăng ở người trẻ. ACP và đồng thuận châu Á – Thái Bình Dương chọn 50 tuổi. Từ 50 đến 75 tuổi thì tất cả đều khuyên tầm soát."),
    ("Đang bị trĩ có nội soi đại tràng được không?", "Được. Trĩ thông thường không cản trở nội soi. Nếu đang đau nhiều do trĩ tắc mạch hoặc nứt kẽ hậu môn, bác sĩ có thể hẹn sau khi đỡ đau."),
    ("Có cần tầm soát sau 75 tuổi không?", "Từ 76 đến 85 tuổi, quyết định dựa trên sức khỏe chung và việc trước đây đã tầm soát hay chưa. Trên 85 tuổi, các hướng dẫn khuyên không tầm soát nữa."),
    ("Xét nghiệm máu CEA có tầm soát được ung thư đại tràng không?", "Không. CEA bỏ sót nhiều ung thư giai đoạn sớm và có thể tăng do hút thuốc, bệnh gan, viêm ruột. Hãy dùng FIT, nội soi hoặc các cách đã được khuyến cáo."),
]

# ================================================================ 3. POLYP
B3 = "".join([
    "<p>“Bác sĩ nói tôi có polyp đại tràng, có phải sắp bị ung thư không?” Đây là câu hỏi rất thường gặp sau nội soi. "
    "Câu trả lời ngắn gọn: <b>phần lớn polyp không thành ung thư</b>, và cắt polyp là cách ngăn ung thư hiệu quả. "
    "Điều quan trọng là biết polyp của mình thuộc loại nào và soi lại đúng lịch.</p>",
    fig("polyp-tien-trien.svg", "Quá trình từ polyp nhỏ đến ung thư đại tràng kéo dài nhiều năm", "Từ polyp đến ung thư. Đồ họa: Family Doctor, hình sơ họa"),

    h2(1, "polyp-la-gi", "Polyp đại tràng là gì?"),
    "<p>Polyp là khối nhỏ lồi lên từ niêm mạc đại tràng, có thể có cuống như cây nấm hoặc dẹt sát thành ruột. "
    "Kích thước từ vài milimét đến vài centimét. Polyp rất thường gặp, càng lớn tuổi càng nhiều.</p>",
    "<p>Đa số polyp <b>không gây triệu chứng</b> và chỉ được phát hiện khi nội soi. Polyp lớn đôi khi gây đi ngoài ra máu, "
    "thiếu máu thiếu sắt, đi ngoài ra nhầy hoặc thay đổi thói quen đại tiện.</p>",

    h2(2, "cac-loai-polyp", "Loại nào dễ thành ung thư?"),
    "<p>Bác sĩ nội soi có thể đoán được phần nào khi nhìn, nhưng <b>kết quả giải phẫu bệnh</b> mới cho biết chính xác loại polyp:</p>",
    table(["Loại polyp", "Nguy cơ thành ung thư", "Ghi chú"], [
        ["<b>U tuyến</b> (adenoma): dạng ống, ống – nhung mao, nhung mao", "Có. Dạng có thành phần nhung mao nguy cơ cao hơn", "Loại tiền ung thư thường gặp nhất"],
        ["<b>Tổn thương răng cưa không cuống</b> (SSL)", "Có, nhất là khi từ 10 mm hoặc có loạn sản", "Thường dẹt, ở đại tràng phải, dễ bỏ sót nếu ruột không sạch"],
        ["<b>U tuyến răng cưa truyền thống</b> (TSA)", "Có", "Hiếm gặp"],
        ["<b>Polyp tăng sản</b> nhỏ ở trực tràng, đại tràng sigma", "Hầu như không", "Rất thường gặp"],
        ["<b>Polyp viêm</b>", "Bản thân polyp không", "Gặp ở người viêm loét đại tràng, Crohn; bệnh nền cần được theo dõi"],
    ]),
    "<p>Ba đặc điểm khiến một u tuyến được coi là <b>nguy cơ cao</b>: kích thước <b>từ 10 mm</b>, có <b>loạn sản độ cao</b>, "
    "hoặc có <b>thành phần nhung mao</b>. Có nhiều u tuyến cùng lúc cũng làm tăng nguy cơ.</p>",

    h2(3, "cat-polyp", "Cắt polyp như thế nào?"),
    "<p>Hầu hết polyp được cắt ngay trong lúc nội soi. Niêm mạc đại tràng không có cảm giác đau khi cắt nên thủ thuật này không đau.</p>",
    "<p>Hội Nội soi Tiêu hóa châu Âu (ESGE) cập nhật năm 2024 cách cắt theo kích thước. Nguyên tắc chung là cắt trọn polyp kèm một viền niêm mạc lành:</p>",
    fig("polyp-cach-cat.svg", "Cách cắt polyp đại tràng theo kích thước, từ 5 mm trở xuống đến trên 20 mm", "Cách cắt polyp theo kích thước. " + GRAPHIC),
    ul([
        "<b>Dưới 10 mm</b>: cắt bằng <b>thòng lọng lạnh</b> (không dùng điện), lấy thêm viền lành 1–2 mm, thường về trong ngày. "
        "ESGE khuyên không dùng kìm sinh thiết để cắt vì hay bỏ sót mô polyp.",
        "<b>10–19 mm, không cuống</b>: cắt bằng thòng lọng có dòng điện.",
        "<b>Từ 20 mm, dẹt</b>: tiêm nâng niêm mạc rồi cắt (EMR), sau đó đốt viền vết cắt để giảm mọc lại; "
        "một số trường hợp cắt tách dưới niêm mạc (ESD) tại trung tâm có kinh nghiệm. Đôi khi cần nằm viện.",
        "<b>Nghi ung thư xâm lấn sâu</b>: có thể phải phẫu thuật.",
    ]),
    "<p><b>Biến chứng</b> ít gặp, gồm chảy máu (ngay sau cắt hoặc muộn trong khoảng 2 tuần) và thủng ruột. "
    "Nguy cơ cao hơn khi polyp lớn hoặc đang dùng thuốc chống đông. Hãy báo đầy đủ thuốc đang dùng, hỏi rõ khi nào được uống lại, "
    "và tránh đi xa trong những ngày đầu nếu vừa cắt polyp lớn.</p>",
    box("danger", "Sau cắt polyp, đến bệnh viện ngay nếu có",
        ul(["Đi ngoài ra máu nhiều, máu cục hoặc phân đen.", "Đau bụng tăng dần, bụng cứng.", "Sốt, rét run, choáng, ngất (gọi <strong>115</strong>)."])),

    h2(4, "doc-ket-qua-giai-phau-benh", "Đọc kết quả giải phẫu bệnh"),
    "<p>Kết quả thường có sau vài ngày đến một, hai tuần. <b>Đừng quên quay lại lấy kết quả</b>: tờ giấy này quyết định lịch soi lại của bạn.</p>",
    table(["Trên phiếu ghi", "Nghĩa là"], [
        ["Polyp tăng sản, không loạn sản", "Lành tính, hầu như không có nguy cơ"],
        ["U tuyến ống, loạn sản độ thấp", "Tiền ung thư nguy cơ thấp nếu nhỏ và ít; đã cắt thì tốt"],
        ["U tuyến ống – nhung mao hoặc nhung mao", "Nguy cơ cao hơn, lịch theo dõi có thể gần hơn"],
        ["Loạn sản độ cao", "Tế bào rất bất thường nhưng <b>chưa phải ung thư xâm lấn</b>. Cần chắc chắn đã cắt trọn và soi lại đúng hẹn"],
        ["Ung thư biểu mô tuyến xâm lấn lớp dưới niêm mạc (pT1)", "Ung thư rất sớm trong polyp. Có khi cắt qua nội soi là đủ, có khi cần phẫu thuật thêm; bác sĩ sẽ hội chẩn dựa vào độ sâu, diện cắt và mức biệt hóa"],
        ["Diện cắt còn tổn thương hoặc không đánh giá được", "Có thể cần soi lại sớm"],
    ]),

    h3("ung-thu-trong-polyp", "Khi phiếu ghi có ung thư trong polyp"),
    "<p>Đừng vội hoảng sợ: nhiều trường hợp cắt qua nội soi là đủ. Theo hướng dẫn của Bộ Y tế (Quyết định 2549/QĐ-BYT), bác sĩ xem các đặc điểm sau:</p>",
    table(["Nguy cơ thấp: thường không cần mổ thêm", "Nguy cơ cao: thường nên phẫu thuật"], [
        ["Đã cắt trọn (R0)", "Diện cắt cách mô ung thư dưới 1 mm"],
        ["Tế bào biệt hóa tốt hoặc vừa (G1, G2)", "Biệt hóa kém (trên G2)"],
        ["Chưa xâm lấn mạch bạch huyết. Nguy cơ di căn hạch dưới 4%", "Đã xâm lấn tĩnh mạch hoặc mạch bạch huyết"],
        ["Polyp có cuống, ung thư chỉ ở phần đầu polyp", "Polyp không cuống có ung thư xâm lấn"],
    ]),
    "<p>Hãy mang phiếu giải phẫu bệnh tới bác sĩ ngoại tiêu hóa hoặc ung bướu để được hội chẩn. "
    f"Đọc thêm: {a(S4, 'Ung thư đại tràng: chẩn đoán và điều trị')}.</p>",

    h2(5, "bao-lau-soi-lai", "Sau cắt polyp bao lâu nội soi lại?"),
    "<p>Lịch phụ thuộc số lượng, kích thước và loại polyp. Hai hướng dẫn được dùng nhiều nhất là của Hoa Kỳ (USMSTF 2020) "
    "và châu Âu (ESGE 2020). Hai bên giống nhau ở nhóm nguy cơ cao, nhưng <b>châu Âu nhẹ hơn với polyp nhỏ</b>: "
    "từ 1 đến 4 u tuyến dưới 10 mm, loạn sản độ thấp thì không cần theo dõi riêng.</p>",
    fig("polyp-theo-doi.svg", "Lịch nội soi lại sau cắt polyp đại tràng theo hướng dẫn Hoa Kỳ và châu Âu", "Lịch nội soi lại sau cắt polyp. " + GRAPHIC),
    "<p>Với <b>tổn thương răng cưa không cuống dưới 10 mm</b>, không loạn sản, hướng dẫn Hoa Kỳ hẹn 5–10 năm nếu có 1–2 tổn thương, "
    "3–5 năm nếu có 3–4 và 3 năm nếu có 5–10; châu Âu không yêu cầu theo dõi riêng. "
    "Sau lần soi kiểm tra đầu tiên, nếu không còn polyp cần theo dõi, ESGE gợi ý lần tiếp theo sau 5 năm.</p>",
    h3("huong-dan-khac", "Vì sao mỗi nơi hẹn một khác?"),
    table(["Hướng dẫn", "Ai cần soi lại sau 3 năm?"], [
        ["<b>Hoa Kỳ</b> (USMSTF 2020)", "Có 5–10 u tuyến; hoặc một u tuyến từ 10 mm, có nhung mao hay loạn sản độ cao. Nhóm 3–4 u tuyến nhỏ: 3–5 năm"],
        ["<b>Châu Âu</b> (ESGE 2020)", "Có từ 5 u tuyến; hoặc một u tuyến từ 10 mm hay loạn sản độ cao; hoặc polyp răng cưa từ 10 mm hay có loạn sản"],
        ["<b>Anh</b> (BSG/ACPGBI 2020)", "Có từ 2 polyp tiền ung thư, trong đó ít nhất một polyp nguy cơ cao; hoặc từ 5 polyp tiền ung thư. "
         "Còn lại quay về chương trình tầm soát"],
    ]),
    "<p>Các hướng dẫn đều đồng ý ở điểm quan trọng nhất: <b>polyp từ 20 mm cắt thành nhiều mảnh phải soi kiểm tra vết cắt trong vòng khoảng 6 tháng</b>. "
    "Với polyp nhỏ, khác biệt là do mỗi nước cân nhắc khác nhau giữa lợi ích và nguồn lực. "
    "Người lớn tuổi có thể dừng theo dõi khi nguy cơ của nội soi lớn hơn lợi ích; ESGE gợi ý khoảng <b>80 tuổi</b>, "
    "hoặc sớm hơn nếu có bệnh nặng kèm theo.</p>",
    "<p>Lịch này chỉ đúng khi lần soi trước <b>đạt chất lượng</b>: ruột sạch, soi tới manh tràng, cắt hết polyp. "
    "Nếu không, bác sĩ sẽ hẹn sớm hơn. Người có hội chứng Lynch, đa polyp gia đình, viêm loét đại tràng hoặc bệnh Crohn theo lịch riêng.</p>",
    box("warn", "Soi sớm hơn không phải lúc nào cũng tốt hơn",
        "<p>Nội soi quá dày làm tăng nguy cơ biến chứng, tốn kém mà không tăng lợi ích. Ngược lại, bỏ hẹn khi có polyp nguy cơ cao là nguy hiểm. "
        "Hãy giữ kết quả nội soi và giải phẫu bệnh, chụp ảnh lại và mang theo mỗi lần khám.</p>"),

    h2(6, "giam-polyp-moi", "Làm gì để giảm polyp mới?"),
    ul([
        "Ăn nhiều rau, đậu, ngũ cốc nguyên hạt; hạn chế thịt chế biến sẵn và thịt đỏ.",
        "Bỏ thuốc lá, hạn chế rượu bia, vận động đều, giữ cân nặng hợp lý.",
        "<b>Không có thuốc hay thực phẩm chức năng nào làm tan polyp.</b> Không tự uống aspirin để ngừa polyp.",
        "<b>Báo cho người thân</b>: nếu bạn có polyp nguy cơ cao, cha mẹ, anh chị em ruột và con của bạn có thể cần nội soi từ 40 tuổi hoặc sớm hơn "
        f"(xem bài {a(S2, 'Tầm soát ung thư đại tràng')}).",
    ]),
])
F3 = [
    ("Polyp đại tràng có tự hết không?", "Một số polyp rất nhỏ có thể không lớn thêm, nhưng không thể trông chờ polyp tự mất. Với u tuyến và tổn thương răng cưa, cách xử trí là cắt qua nội soi."),
    ("Polyp 5 mm có cần cắt không?", "Hầu hết u tuyến dù nhỏ đều được cắt vì thủ thuật đơn giản. Polyp tăng sản tí hon ở trực tràng có thể không cần cắt; bác sĩ nội soi quyết định theo hình ảnh."),
    ("Cắt polyp rồi có mọc lại không?", "Polyp đã cắt trọn hiếm khi mọc lại tại chỗ, trừ polyp lớn phải cắt thành nhiều mảnh. Tuy vậy, polyp mới có thể xuất hiện ở nơi khác, nên cần soi lại đúng lịch."),
    ("Sau cắt polyp cần kiêng ăn gì?", "Thường ăn uống lại trong ngày với món mềm, dễ tiêu. Nếu cắt polyp lớn, bác sĩ có thể dặn ăn mềm, tránh rượu bia và vận động nặng vài ngày. Không cần kiêng lâu dài."),
    ("Loạn sản độ cao có phải ung thư không?", "Chưa phải ung thư xâm lấn. Đây là thay đổi tiền ung thư ở mức nặng. Nếu polyp được cắt trọn thì thường không cần phẫu thuật, nhưng cần nội soi lại, thường sau 3 năm hoặc sớm hơn theo chỉ định."),
]

# ================================================================ 4. CHẨN ĐOÁN, GIAI ĐOẠN, ĐIỀU TRỊ
B4 = "".join([
    "<p>Nhận kết quả “ung thư đại tràng” là cú sốc với bất kỳ ai. Trước hết, hãy biết rằng bệnh này <b>điều trị được ở mọi giai đoạn</b>, "
    "và nhiều người ở giai đoạn sớm được chữa khỏi. Vài ngày đến vài tuần để hoàn tất xét nghiệm và hội chẩn thường không làm mất cơ hội điều trị, "
    "trừ khi có tắc ruột, thủng ruột hoặc chảy máu nặng.</p>",
    "<p>Bài viết giúp bạn và gia đình hiểu các bước chẩn đoán, cách đọc giai đoạn bệnh và những lựa chọn điều trị theo hướng dẫn mới nhất, "
    "để trao đổi tốt hơn với bác sĩ điều trị. Phác đồ cụ thể phải do <b>hội chẩn đa chuyên khoa</b> quyết định.</p>",
    box("info", "Điểm mới 2025–2026",
        ul([
            "Người bệnh giai đoạn III có khối u <b>thiếu hụt MMR</b> (dMMR/MSI-H): thêm thuốc miễn dịch <b>atezolizumab</b> vào hóa trị giúp giảm tái phát (thử nghiệm ATOMIC, NCCN 2026).",
            "Người có khối u mang đột biến đường <b>PI3K</b>: aspirin liều thấp trong 3 năm sau mổ giảm tái phát (thử nghiệm ALASCCA). Phải xét nghiệm khối u trước, <b>không tự uống</b>.",
            "Khối u dMMR đã ăn lan tại chỗ: có thể dùng <b>thuốc miễn dịch trước mổ</b> (NCCN 2026). Trong thử nghiệm NICHE-2, 98% khối u đáp ứng "
            "và 68% không còn tế bào ung thư sống khi mổ ra.",
            "Nên <b>xét nghiệm gen DPYD</b> trước khi dùng 5-FU hoặc capecitabine để tránh ngộ độc nặng: NCCN 2026 khuyên làm, "
            "và Cơ quan Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA) đã đưa vào <b>cảnh báo đóng khung</b>, mức cao nhất, trên nhãn thuốc.",
            "Châu Âu có <b>hướng dẫn mới cho giai đoạn di căn</b> (ESMO 2026): chọn thuốc theo đặc điểm gen của khối u ngay từ đầu.",
            f"<b>Tập thể dục có kế hoạch</b> sau hóa trị giúp giảm tái phát (thử nghiệm CHALLENGE, ESMO 2026); xem bài {a(S5, 'Sau mổ ung thư đại tràng')}.",
        ])),
    fig("utdt-giai-doan.svg", "Các giai đoạn 0, I, II, III, IV của ung thư đại tràng", "Các giai đoạn ung thư đại tràng. Đồ họa: Family Doctor, hình sơ họa"),

    h3("nguon-huong-dan", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nơi ban hành", "Hướng dẫn dùng trong bài"], [
        ["<b>Việt Nam</b>", "Bộ Y tế: chẩn đoán và điều trị ung thư đại – trực tràng (2018); dinh dưỡng cho người bệnh ung thư (6/2026)"],
        ["<b>Hoa Kỳ</b>", "NCCN 2026, ASCO, ASCRS"],
        ["<b>Châu Âu và Anh</b>", "ESMO 2020, 2025, 2026; NICE NG151; ESGE 2020"],
        ["<b>Châu Á</b>", "Nhật Bản (JSCCR 2024), Trung Quốc (CSCO 2026)"],
    ]),
    "<p>Các hướng dẫn này thống nhất ở những điểm lớn. Chỗ nào khác nhau, bài sẽ nói rõ để bạn dễ trao đổi với bác sĩ.</p>",

    h2(1, "cac-buoc-chan-doan", "Các bước chẩn đoán"),
    fig("utdt-chan-doan.svg", "Năm bước chẩn đoán ung thư đại tràng trước khi điều trị", "Các bước từ nghi ngờ đến kế hoạch điều trị. " + GRAPHIC),
    ul([
        "<b>Nội soi toàn bộ đại tràng và sinh thiết</b>. Kết quả giải phẫu bệnh khẳng định ung thư. Cần soi hết đại tràng vì có thể có polyp hoặc u thứ hai; "
        "nếu khối u làm hẹp ruột không soi qua được, bác sĩ hẹn soi lại sau mổ 3–6 tháng.",
        "<b>Xét nghiệm MMR hoặc MSI</b> trên mẫu u: nên làm cho mọi người bệnh, vì giúp chọn thuốc và phát hiện hội chứng Lynch.",
        "<b>Chụp CT ngực, bụng và chậu</b> có tiêm thuốc cản quang để xem hạch, gan, phổi. MRI giúp xem rõ hơn các đốm nghi ngờ ở gan.",
        "<b>PET-CT</b> không làm thường quy. Bộ Y tế khuyên dùng khi CEA tăng, nghi tái phát hoặc di căn mà các phim khác không thấy tổn thương.",
        "<b>CEA trong máu</b> trước mổ để có mốc so sánh. CEA có thể bình thường dù đang bị ung thư, "
        "và có thể tăng do hút thuốc, bệnh gan, viêm ruột, nên không dùng một mình để kết luận.",
    ]),

    h2(2, "giai-doan", "Hiểu giai đoạn bệnh"),
    "<p>Giai đoạn dựa trên ba yếu tố, gọi là <b>TNM</b>: khối u ăn sâu đến đâu (T), có lan tới hạch không (N), có di căn xa không (M). "
    "Giai đoạn chính xác nhất thường chỉ có <b>sau mổ</b>, khi khối u và hạch được xét nghiệm. "
    "Tỉ lệ sống 5 năm dưới đây là số liệu Hoa Kỳ của người được chẩn đoán năm 2015–2021 (ACS 2026):</p>",
    table(["Mức lan rộng", "Tương ứng gần đúng", "Sống ít nhất 5 năm"], [
        ["Khu trú ở thành ruột", "Giai đoạn I và phần lớn giai đoạn II", "<b>Khoảng 91%</b>"],
        ["Lan tới hạch hoặc mô lân cận", "Giai đoạn III và một phần giai đoạn II", "<b>Khoảng 74%</b>"],
        ["Di căn xa (gan, phổi…)", "Giai đoạn IV", "<b>Khoảng 13%</b>"],
    ]),
    "<p>Đây là con số trung bình của hàng nghìn người, không phải dự báo cho riêng bạn. Tuổi, sức khỏe, đặc điểm khối u và đáp ứng điều trị đều ảnh hưởng, "
    "và các thuốc mới hơn chưa được phản ánh đầy đủ trong số liệu này.</p>",
    "<p>Hướng dẫn của Bộ Y tế (2018) đưa ra bức tranh tương tự: tỉ lệ sống 5 năm <b>trên 90%</b> ở giai đoạn I, <b>trên 60%</b> ở giai đoạn II, "
    "và dưới 5% ở giai đoạn IV; đồng thời xếp ung thư đại tràng vào nhóm <b>ưu tiên chữa khỏi</b> trong các ung thư đường tiêu hóa.</p>",
    h3("doc-phieu", "Những chữ thường gặp trên phiếu giải phẫu bệnh sau mổ"),
    table(["Ghi trên phiếu", "Nghĩa là"], [
        ["pT1, pT2, pT3, pT4", "Độ sâu khối u: từ lớp dưới niêm mạc (pT1) đến xuyên qua mặt ngoài ruột hoặc ăn vào cơ quan bên cạnh (pT4)"],
        ["pN0, pN1, pN2", "Không có hạch di căn; 1–3 hạch; từ 4 hạch trở lên"],
        ["Số hạch lấy được", "Nên xét nghiệm <b>ít nhất 12 hạch</b> để xếp giai đoạn tin cậy"],
        ["R0", "Không còn tế bào ung thư ở diện cắt"],
        ["dMMR / MSI-H", "Khối u thiếu hụt sửa chữa DNA: có thể hợp với thuốc miễn dịch, cần kiểm tra hội chứng Lynch"],
        ["RAS, BRAF V600E, HER2", "Đột biến hoặc dấu ấn giúp chọn thuốc nhắm đích, chủ yếu khi bệnh di căn"],
    ]),

    h2(3, "dieu-tri-theo-giai-doan", "Điều trị theo giai đoạn"),
    fig("utdt-dieu-tri.svg", "Điều trị ung thư đại tràng theo giai đoạn 0 đến IV", "Điều trị theo giai đoạn. " + GRAPHIC),

    h2(4, "phau-thuat", "Phẫu thuật"),
    "<p>Phẫu thuật là điều trị chính cho ung thư đại tràng chưa di căn. Bác sĩ cắt đoạn ruột có khối u cùng mạch máu và hạch đi kèm, "
    "rồi nối hai đầu ruột lại. Tùy vị trí có thể cắt đại tràng phải, đại tràng trái hoặc đại tràng sigma.</p>",
    ul([
        "<b>Mổ nội soi ổ bụng hay mổ mở?</b> NICE khuyến cáo mổ nội soi là lựa chọn thay thế mổ mở khi cả hai đều phù hợp. "
        "Mổ nội soi có vết mổ nhỏ, thường ít đau và hồi phục nhanh hơn. Mổ mở vẫn cần khi u lớn, dính nhiều hoặc mổ cấp cứu; đôi khi đang mổ nội soi phải chuyển sang mổ mở để an toàn.",
        "<b>Có phải mang hậu môn nhân tạo không?</b> Phần lớn người mổ ung thư đại tràng theo kế hoạch <b>không cần</b>. "
        "Khả năng này cao hơn khi mổ cấp cứu vì tắc ruột, thủng ruột, hoặc khi u ở trực tràng thấp; nhiều trường hợp chỉ tạm thời.",
        "<b>Nguy cơ của phẫu thuật</b>: nhiễm trùng, chảy máu, huyết khối, liệt ruột, và quan trọng nhất là <b>rò miệng nối</b> (chỗ nối ruột bị hở), thường cần xử trí gấp.",
        "<b>Khi tắc ruột do u bên phải</b>: nếu đến sớm, thường cắt u và nối ruột ngay trong một lần mổ (Bộ Y tế).",
        "<b>Khi tắc ruột do u bên trái</b>: có hai hướng. Mổ cấp cứu cắt u và đưa ruột ra da, nối lại ở lần mổ sau; hoặc đặt <b>stent</b> làm rộng chỗ hẹp "
        "rồi mổ theo kế hoạch, ESGE gợi ý sau khoảng 2 tuần. Chọn cách nào tùy tình trạng người bệnh và trang thiết bị.",
        "<b>Khối u ăn lan nhiều (T4)</b>: có thể được cân nhắc hóa trị trước mổ. Nếu khối u dMMR, thuốc miễn dịch trước mổ là lựa chọn mới rất hứa hẹn.",
    ]),
    h3("chuan-bi-truoc-mo", "Chuẩn bị trước mổ: ăn uống quan trọng hơn nhiều người nghĩ"),
    "<p>Hướng dẫn dinh dưỡng của Bộ Y tế (6/2026) coi suy dinh dưỡng trước mổ là yếu tố nguy cơ độc lập của nhiễm trùng, rò miệng nối và nằm viện lâu. "
    "Hội Dinh dưỡng lâm sàng châu Âu (ESPEN 2025) cũng khuyên đánh giá thể trạng, khối cơ và chuẩn bị sức khỏe trước mổ. Vì vậy:</p>",
    ul([
        "Mọi người bệnh nên được <b>đánh giá dinh dưỡng ngay từ khi chẩn đoán</b>. Hãy báo nếu bạn sụt cân hoặc ăn ít hơn trước.",
        "Người suy dinh dưỡng hoặc có nguy cơ có thể được bồi dưỡng <b>khoảng 10–14 ngày trước mổ</b>, thường thực hiện tại nhà. "
        "Lùi mổ vì lý do này là có chủ đích, không phải chậm trễ.",
        "<b>Không nhịn đói quá lâu trước mổ.</b> Ở ca mổ theo kế hoạch, thường được ăn nhẹ đến 6 giờ và uống nước trong đến 2 giờ trước gây mê; "
        "làm đúng giờ bệnh viện dặn, vì người bị hẹp ruột có thể phải nhịn lâu hơn.",
    ]),
    "<p>Nhiều bệnh viện áp dụng chương trình <b>hồi phục sớm sau mổ (ERAS)</b>: chuẩn bị dinh dưỡng, giảm đau nhiều phương pháp, "
    "ăn uống và đi lại sớm. Bỏ thuốc lá trước mổ, dù chỉ vài tuần, giúp giảm biến chứng.</p>",

    h2(5, "hoa-tri-sau-mo", "Hóa trị sau mổ: ai cần?"),
    ul([
        "<b>Giai đoạn I</b>: thường không cần.",
        "<b>Giai đoạn II</b>: không làm thường quy. ASCO 2022 khuyên đề nghị hóa trị khi khối u <b>T4</b>; có thể cân nhắc khi lấy dưới 12 hạch, "
        "u thủng hoặc gây tắc ruột, kém biệt hóa, xâm lấn mạch máu hay thần kinh. Khối u dMMR thường <b>không</b> cần hóa trị ở giai đoạn này.",
        "<b>Giai đoạn III</b>: nên hóa trị để giảm tái phát. NICE khuyên <b>CAPOX trong 3 tháng</b>; nếu không phù hợp thì FOLFOX 3–6 tháng, "
        "hoặc một thuốc (như capecitabine) trong 6 tháng. Lựa chọn dựa vào T, N, sức khỏe, tuổi và mong muốn của bạn.",
        "<b>Vì sao có nơi hóa trị 3 tháng, có nơi 6 tháng?</b> Hướng dẫn 2018 của Bộ Y tế nêu 6 tháng. Sau đó, phân tích gộp IDEA trên sáu thử nghiệm "
        "cho thấy ở nhiều người, nhất là khi dùng CAPOX và nguy cơ thấp, 3 tháng cho kết quả gần tương đương mà ít tê bì tay chân hơn. "
        "Người nguy cơ cao (T4 hoặc N2) vẫn có thể cần 6 tháng.",
        "<b>Khi nào bắt đầu?</b> Càng sớm càng tốt khi đã hồi phục, theo Bộ Y tế là <b>từ tuần thứ 3 đến tuần thứ 12</b> sau mổ.",
        "<b>Giai đoạn III, khối u dMMR</b>: trong thử nghiệm ATOMIC, sau 3 năm có 86,3% người dùng thêm atezolizumab chưa tái phát, "
        "so với 76,2% ở nhóm chỉ hóa trị; đổi lại, tác dụng phụ nặng nhiều hơn (84% so với 72%). "
        "Cả NCCN 2026 và CSCO 2026 (Trung Quốc) đã đưa phối hợp này vào hướng dẫn.",
    ]),
    box("info", "Xét nghiệm DNA khối u trong máu (ctDNA) sau mổ: đã nên dùng chưa?",
        "<p>Xét nghiệm này tìm mảnh DNA khối u còn sót trong máu và giúp tiên đoán nguy cơ tái phát. Tuy vậy, NCCN 2026 "
        "<strong>chưa khuyên dùng thường quy</strong> để quyết định hóa trị hoặc bỏ hóa trị ngoài thử nghiệm lâm sàng. "
        "Nếu được giới thiệu, hãy hỏi rõ kết quả sẽ thay đổi điều trị của bạn như thế nào.</p>"),
    h3("tac-dung-phu", "Tác dụng phụ cần báo sớm"),
    ul([
        "<b>Tê bì, châm chích bàn tay, bàn chân</b> do oxaliplatin: báo ngay để bác sĩ chỉnh liều, tránh tổn thương thần kinh vĩnh viễn.",
        "<b>Tiêu chảy, loét miệng, đỏ rát bàn tay bàn chân</b> do 5-FU hoặc capecitabine. Người thiếu men DPD có thể ngộ độc rất nặng ngay từ đợt đầu. "
        "FDA khuyên xét nghiệm gen <b>DPYD</b> trước khi bắt đầu, trừ khi phải điều trị ngay: người thiếu hoàn toàn men này nên tránh thuốc, "
        "người thiếu một phần cần chỉnh liều. Hãy hỏi bác sĩ nơi có thể làm xét nghiệm.",
        "<b>Thuốc miễn dịch</b> có thể gây viêm ruột, viêm phổi, viêm gan, rối loạn tuyến giáp. Tiêu chảy, khó thở hoặc mệt bất thường đều cần báo bác sĩ.",
    ]),
    box("danger", "Đang hóa trị mà có một trong các dấu hiệu sau, đến bệnh viện ngay",
        ul(["Sốt từ 38°C hoặc rét run (có thể là nhiễm trùng nặng khi bạch cầu thấp).", "Tiêu chảy nhiều lần, không uống bù được.", "Khó thở, đau ngực.",
            "Chảy máu không cầm, đi ngoài phân đen.", "Đau bụng dữ dội, nôn liên tục, không trung đại tiện được."])
        + "<p>Gọi <strong>115</strong> khi khó thở, lơ mơ hoặc ngất. Nói rõ với nhân viên y tế rằng bạn <strong>đang hóa trị</strong>.</p>"),

    h2(6, "giai-doan-4", "Khi ung thư đã di căn (giai đoạn IV)"),
    "<p>Mục tiêu là kéo dài cuộc sống với chất lượng tốt, và ở một số người vẫn có thể hướng tới chữa khỏi. "
    "NICE khuyên xét nghiệm <b>RAS và BRAF V600E</b> cho mọi người bệnh di căn có thể điều trị bằng thuốc. "
    "Hướng dẫn ESMO 2026 chọn thuốc dựa trên MMR/MSI, thể trạng, vị trí khối u (bên phải hay bên trái) và các dấu ấn RAS, BRAF, HER2, KRAS G12C:</p>",
    table(["Đặc điểm khối u", "Thuốc có thể được dùng"], [
        ["dMMR hoặc MSI-H", "Thuốc miễn dịch: pembrolizumab, hoặc nivolumab phối hợp ipilimumab. Trong CheckMate 8HW, sau 2 năm có 72% người dùng phối hợp chưa tiến triển, so với 14% ở nhóm hóa trị"],
        ["RAS bình thường (không đột biến)", "Hóa trị phối hợp cetuximab hoặc panitumumab, thường hiệu quả hơn khi u ở bên trái"],
        ["Đột biến BRAF V600E", "Encorafenib và cetuximab cùng hóa trị FOLFOX ngay từ đầu, theo thử nghiệm BREAKWATER (2025) và ESMO 2026"],
        ["HER2 tăng cao hoặc đột biến KRAS G12C", "Có thuốc nhắm đích riêng, thường dùng ở các bước điều trị sau"],
        ["Các trường hợp khác", "Hóa trị, có thể thêm bevacizumab"],
    ]),
    ul([
        "<b>Di căn gan hoặc phổi ít ổ</b>: một số người có thể mổ cắt hoặc đốt ổ di căn. Nên được hội chẩn tại trung tâm có kinh nghiệm trước khi kết luận “không mổ được”. "
        "Khi phần gan còn lại quá nhỏ, có thể nút tĩnh mạch cửa để gan phát triển thêm trước mổ. "
        "Với một số rất ít người chỉ di căn gan và không cắt được, ESMO 2026 nhắc tới ghép gan theo tiêu chuẩn chọn lọc nghiêm ngặt.",
        "<b>Khối u ở ruột chưa gây triệu chứng</b>: mổ hay không cần bàn kỹ. Theo NICE, khoảng 5/100 người mổ bị biến chứng nặng, "
        "còn nếu không mổ, khoảng 20/100 người sau này có triệu chứng cần phẫu thuật.",
        "<b>Chăm sóc giảm nhẹ</b> giúp giảm đau, buồn nôn, mệt mỏi, lo âu và <b>nên bắt đầu sớm</b>, song song với điều trị ung thư, không phải chỉ dành cho giai đoạn cuối.",
    ]),
    "<p>Một số thuốc nêu trên có chi phí rất cao và không phải thuốc nào cũng sẵn có hoặc được bảo hiểm y tế chi trả tại Việt Nam. "
    "Danh mục thuốc bảo hiểm y tế đang được Bộ Y tế xem xét mở rộng, nên hãy hỏi phòng bảo hiểm y tế của bệnh viện <b>tại thời điểm điều trị</b> "
    "về mức chi trả, điều kiện và chương trình hỗ trợ thuốc.</p>",
    box("info", "Ung thư trực tràng điều trị khác ở điểm nào?",
        "<p>Trực tràng nằm sâu trong khung chậu nên thường cần chụp MRI vùng chậu. NICE khuyên <strong>xạ trị hoặc hóa xạ trị trước mổ</strong> "
        "khi u từ T3 trở lên hoặc có hạch. Khả năng mang hậu môn nhân tạo tạm thời hoặc vĩnh viễn cũng cao hơn ung thư đại tràng.</p>"
        "<p>Hai thay đổi lớn trong các hướng dẫn gần đây (ASCO 2024, ESMO 2025):</p>"
        + ul(["<strong>Điều trị trọn vẹn trước mổ</strong>: hóa trị và xạ trị đều làm trước mổ khi u thấp hoặc nguy cơ cao. "
              "Nếu khối u biến mất hoàn toàn, có thể bàn về việc <strong>chưa mổ và theo dõi sát</strong> tại trung tâm có kinh nghiệm.",
              "<strong>Khối u dMMR</strong>: thuốc miễn dịch là lựa chọn đầu tiên; một số người không cần xạ trị và phẫu thuật."])),

    h2(7, "cau-hoi-nen-hoi", "Những câu nên hỏi bác sĩ"),
    ul([
        "Ung thư của tôi ở vị trí nào, giai đoạn mấy? Đã soi hết đại tràng chưa?",
        "Khối u đã được xét nghiệm MMR/MSI chưa? Tôi có cần xét nghiệm RAS, BRAF, PIK3CA không?",
        "Trường hợp của tôi đã được hội chẩn đa chuyên khoa chưa? Mục tiêu điều trị là gì?",
        "Mổ nội soi được không? Khả năng phải mang hậu môn nhân tạo là bao nhiêu, tạm thời hay lâu dài?",
        "Tôi có cần hóa trị không, lợi ích thêm là bao nhiêu? Có nên xét nghiệm DPYD trước không?",
        "Tôi cần chuẩn bị gì về ăn uống, thuốc đang dùng, công việc và chi phí?",
        "Người thân của tôi có cần tầm soát sớm không?",
    ]),
    box("warn", "Đừng bỏ điều trị để theo thuốc truyền miệng",
        "<p>Bỏ hoặc trì hoãn phẫu thuật, hóa trị để dùng thuốc nam, thực phẩm chức năng hoặc nhịn ăn có thể làm mất cơ hội chữa khỏi. "
        "Bộ Y tế (Quyết định 1768/QĐ-BYT, 6/2026) nêu rõ: <strong>không áp dụng chế độ ăn kiêng nghèo năng lượng, kể cả keto</strong>, cho người bệnh ung thư, "
        "vì chưa được chứng minh hiệu quả và có thể gây nguy hiểm. "
        "Nếu muốn dùng thêm sản phẩm nào, hãy cho bác sĩ biết vì một số loại tương tác với thuốc điều trị.</p>"),
])
F4 = [
    ("Mổ ung thư đại tràng có phải mang hậu môn nhân tạo không?", "Phần lớn người mổ theo kế hoạch không cần. Khả năng cao hơn khi mổ cấp cứu do tắc hoặc thủng ruột, hay khi u ở trực tràng thấp. Nhiều trường hợp chỉ mang tạm vài tháng rồi đóng lại."),
    ("Động dao kéo vào có làm ung thư lan nhanh hơn không?", "Không. Phẫu thuật đúng kỹ thuật là cách chính để chữa khỏi ung thư đại tràng. Trì hoãn mổ mới là điều làm bệnh tiến triển."),
    ("Ung thư đại tràng giai đoạn III có chữa khỏi không?", "Có thể. Nhiều người giai đoạn III sống khỏe lâu dài sau mổ và hóa trị. Ở Hoa Kỳ, khoảng 74% người có bệnh lan tới hạch hoặc mô lân cận sống ít nhất 5 năm."),
    ("Hóa trị ung thư đại tràng có rụng tóc không?", "Các phác đồ CAPOX và FOLFOX thường chỉ làm tóc thưa đi. Phác đồ có irinotecan dễ rụng tóc hơn. Tóc thường mọc lại sau điều trị."),
    ("Ăn đường có nuôi khối u không? Có cần nhịn ăn không?", "Không có bằng chứng rằng kiêng hẳn đường hoặc nhịn ăn làm khối u teo lại. Hướng dẫn của Bộ Y tế năm 2026 khuyên không ăn kiêng nghèo năng lượng, kể cả keto, vì dễ suy dinh dưỡng và khó chịu đựng điều trị. Nên ăn đủ chất, đủ đạm và hạn chế nước ngọt như người khỏe mạnh."),
    ("Người nhà tôi có cần đi tầm soát không?", "Có. Cha mẹ, anh chị em ruột và con của người bệnh nên hỏi bác sĩ về tầm soát từ 40 tuổi, hoặc sớm hơn 10 năm so với tuổi người bệnh khi được chẩn đoán."),
]

# ================================================================ 5. SAU MỔ
B5 = "".join([
    "<p>Ra viện sau mổ ung thư đại tràng, người bệnh và gia đình thường có hàng loạt câu hỏi: ăn gì, kiêng gì, bao giờ đi làm lại, "
    "khi nào tái khám, làm sao biết bệnh có tái phát không. Bài viết trả lời những câu hỏi đó theo các hướng dẫn mới nhất. "
    "Lời dặn của bác sĩ trực tiếp phẫu thuật cho bạn luôn được ưu tiên.</p>",
    box("info", "Điểm mới 2025–2026",
        ul([
            "<b>Tập thể dục có kế hoạch là một phần của điều trị</b>, không chỉ là lời khuyên chung: ESMO đưa vào hướng dẫn tháng 1/2026 "
            "sau thử nghiệm CHALLENGE trên 889 người bệnh.",
            "<b>Bộ Y tế ban hành hướng dẫn dinh dưỡng cho người bệnh ung thư</b> (Quyết định 1768/QĐ-BYT, 18/6/2026): nêu rõ cần bao nhiêu năng lượng, "
            "bao nhiêu đạm, và khuyên không ăn kiêng kiểu keto.",
            "<b>Hướng dẫn ERAS 2025</b> tiếp tục nhấn mạnh ăn uống sớm, đi lại sớm và giảm đau bằng nhiều phương pháp phối hợp.",
            "<b>Aspirin liều thấp</b> có lợi cho nhóm khối u có đột biến đường PI3K, theo chỉ định của bác sĩ.",
        ])),
    fig("smdt-hoi-phuc.svg", "Các mốc hồi phục sau phẫu thuật ung thư đại tràng", "Các mốc hồi phục sau mổ. " + GRAPHIC),

    h2(1, "trong-benh-vien", "Những ngày đầu trong bệnh viện"),
    ul([
        "<b>Ngồi dậy và tập đi sớm</b>, thường ngay trong ngày đầu: giảm nguy cơ huyết khối, viêm phổi và giúp ruột hoạt động lại.",
        "<b>Uống và ăn lại sớm</b>: thường không phải chờ đến khi trung tiện. Theo Bộ Y tế (2026), phần lớn người bệnh nên được cho ăn lại "
        "<b>trong 24 giờ đầu</b>, ca mổ phức tạp có thể trong 72 giờ: bắt đầu bằng nước đường, nước cháo, súp trong 1–2 ngày, rồi cháo đặc và cơm mềm.",
        "<b>Báo khi đau</b>: kiểm soát đau tốt giúp thở sâu, ho và vận động được.",
        "<b>Thuốc ngừa huyết khối</b>: NICE khuyên cân nhắc kéo dài đến <b>28 ngày sau mổ</b> ở người mổ lớn vì ung thư vùng bụng. "
        "Thường là thuốc tiêm dưới da; ASCO 2023 bổ sung lựa chọn thuốc uống apixaban hoặc rivaroxaban. Đừng tự ngưng khi thấy khỏe.",
    ]),

    h2(2, "ve-nha", "Về nhà: sinh hoạt thế nào?"),
    table(["Việc", "Gợi ý"], [
        ["Đi bộ", "Mỗi ngày, bắt đầu bằng quãng ngắn và tăng dần"],
        ["Mang vật nặng", "Tránh nhấc vật nặng (trên khoảng 4–5 kg) trong 6–8 tuần để phòng thoát vị vết mổ"],
        ["Tắm", "Tắm vòi sen khi bác sĩ cho phép; thấm khô vết mổ; chưa ngâm bồn, bơi khi vết mổ chưa lành hẳn"],
        ["Lái xe", "Khi không còn dùng thuốc giảm đau gây buồn ngủ và phanh gấp được mà không đau, thường sau 3–6 tuần"],
        ["Đi làm lại", "Việc nhẹ thường sau 2–6 tuần; việc nặng có thể cần 2–3 tháng"],
        ["Quan hệ tình dục", "Khi thấy thoải mái. Nếu gặp khó khăn kéo dài, hãy nói với bác sĩ; đây là vấn đề thường gặp và có thể hỗ trợ được"],
    ]),
    box("danger", "Liên hệ bệnh viện ngay khi có",
        ul(["Sốt từ 38°C, rét run.", "Đau bụng tăng dần thay vì giảm, bụng chướng cứng (có thể do rò miệng nối, thường trong 1–2 tuần đầu).",
            "Nôn nhiều, không trung tiện, không đại tiện được.", "Vết mổ sưng đỏ, chảy mủ hoặc bung.", "Đi ngoài ra máu nhiều."])
        + "<p>Gọi <strong>115</strong> khi đau ngực, khó thở đột ngột, sưng đau một bên bắp chân kèm khó thở, choáng hoặc ngất.</p>"),

    h2(3, "an-uong", "Ăn uống sau mổ đại tràng"),
    "<p>Đại tràng có nhiệm vụ hút nước. Khi bị cắt bớt, phân có thể lỏng và đi nhiều lần hơn, nhất là sau cắt đại tràng phải. "
    "Phần còn lại sẽ thích nghi dần trong vài tuần đến vài tháng.</p>",
    h3("nhu-cau", "Mỗi ngày cần bao nhiêu?"),
    "<p>Hướng dẫn dinh dưỡng của Bộ Y tế (2026) đưa ra con số cụ thể theo cân nặng:</p>",
    fig("smdt-dinh-duong.svg", "Nhu cầu năng lượng, chất đạm và nước mỗi ngày của người bệnh ung thư, ví dụ người nặng 50 kg và 60 kg",
        "Nhu cầu dinh dưỡng mỗi ngày. " + GRAPHIC),
    ul([
        "<b>Năng lượng</b>: 25–30 kcal cho mỗi kg cân nặng.",
        "<b>Chất đạm</b>: ít nhất 1,2 g cho mỗi kg, có thể tới 1,5 g nếu suy dinh dưỡng nặng hoặc mất nhiều cơ. "
        "Để dễ hình dung: 100 g thịt nạc hoặc cá có khoảng 20 g đạm, một quả trứng khoảng 6–7 g, một bìa đậu phụ 100 g khoảng 8–10 g, một ly sữa 200 ml khoảng 6–7 g.",
        "<b>Nước</b>: 30–40 ml cho mỗi kg, nhiều hơn khi tiêu chảy hoặc nôn. Người suy tim, suy thận hỏi bác sĩ lượng nước và lượng đạm phù hợp.",
        "<b>Khi ăn không đủ</b>: dùng thêm sữa dinh dưỡng năng lượng cao, đạm cao, 1–3 khẩu phần mỗi ngày theo tư vấn. "
        "Không chỉ uống riêng bột đạm hoặc viên dầu cá trong khi vẫn thiếu năng lượng.",
        "<b>Vitamin</b>: liều như người bình thường. Không dùng vitamin, khoáng chất liều cao khi chưa xác định bị thiếu.",
    ]),
    box("warn", "Không nhịn ăn, không theo chế độ keto để “bỏ đói khối u”",
        "<p>Bộ Y tế khuyên <strong>không áp dụng bất kỳ chế độ ăn kiêng nghèo năng lượng nào, kể cả keto</strong>, cho người bệnh ung thư. "
        "Các chế độ này chưa được chứng minh hiệu quả và có thể gây nguy hiểm, nhất là khi đang suy dinh dưỡng. "
        "ASCO 2022 cũng không khuyên chế độ ăn “kiêng vi khuẩn” khi hóa trị; điều cần làm là ăn chín, uống sôi và rửa tay sạch.</p>"),
    h3("tuan-dau", "2–4 tuần đầu: mềm, ít chất xơ"),
    ul([
        "Chia <b>5–6 bữa nhỏ</b> mỗi ngày, nhai kỹ, ăn chậm.",
        "Chọn món mềm, dễ tiêu: cháo, cơm mềm, bún, phở, khoai nghiền, trứng, cá, thịt nạc băm, đậu phụ, sữa chua; rau củ nấu chín kỹ, bỏ vỏ và hạt.",
        "<b>Ăn đủ đạm</b> trong mỗi bữa để vết mổ mau lành. Không cần kiêng thịt gà, trứng, cá, hải sản nếu trước đây bạn ăn bình thường.",
        "Tạm tránh: rau sống, măng, ngô, các loại hạt, đồ chiên nhiều dầu, đồ quá cay, rượu bia.",
    ]),
    h3("ve-sau", "Từ khoảng tuần thứ 4–6: trở lại ăn bình thường"),
    "<p>Thêm lại <b>từng món một</b>, lượng nhỏ, cách nhau vài ngày để biết món nào không hợp. Tăng dần rau, trái cây, ngũ cốc nguyên hạt. "
    "Về lâu dài, chế độ ăn tốt cho người từng bị ung thư đại tràng cũng là chế độ ăn phòng bệnh: nhiều rau, đậu, ngũ cốc nguyên hạt; "
    "ít thịt chế biến sẵn và thịt đỏ; hạn chế rượu bia và nước ngọt.</p>",
    table(["Khó chịu", "Có thể thử"], [
        ["Tiêu chảy, đi nhiều lần", "Chuối, cơm trắng, khoai, bánh mì; bớt cà phê, sữa, đồ ngọt, đồ béo; uống bù nước điện giải. Kéo dài trên vài ngày thì đi khám"],
        ["Táo bón", "Uống đủ nước, đi bộ, tăng dần chất xơ. Hỏi bác sĩ trước khi dùng thuốc xổ hoặc thụt tháo"],
        ["Đầy hơi", "Ăn chậm; bớt đồ có ga, đậu nguyên hạt, bắp cải, hành"],
        ["Ăn kém, sụt cân", "Bữa phụ giàu năng lượng, sữa dinh dưỡng; nhờ bác sĩ dinh dưỡng đánh giá"],
    ]),
    "<p>Nếu bạn <b>có hậu môn nhân tạo hoặc từng bị bán tắc ruột</b>, đừng tự tăng nhanh rau sống, măng, bắp và các loại hạt để chữa táo bón: "
    "Bộ Y tế khuyên hạn chế chất xơ không tan trong trường hợp này để tránh tắc ruột. "
    "Hãy <b>cân mỗi tuần một lần</b>, ghi lại, và đi khám dinh dưỡng khi sụt cân liên tục hoặc ăn không đủ trong nhiều ngày.</p>",

    h2(4, "hau-mon-nhan-tao", "Nếu bạn có hậu môn nhân tạo"),
    "<p>Hậu môn nhân tạo là một đoạn ruột được đưa ra thành bụng để phân thoát vào túi. Có thể mang tạm thời để chỗ nối ruột lành, hoặc lâu dài. "
    "Người mang hậu môn nhân tạo vẫn có thể ăn uống, đi làm, tắm, tập thể dục và sinh hoạt vợ chồng.</p>",
    fig("smdt-hau-mon-nhan-tao.svg", "Hậu môn nhân tạo bình thường và dấu hiệu cần liên hệ bệnh viện", "Theo dõi hậu môn nhân tạo. " + GRAPHIC),
    ul([
        "<b>Cách thay túi</b>: gỡ nhẹ từ trên xuống, rửa da bằng nước ấm, lau thật khô, đo lại miệng hậu môn nhân tạo, khoét lỗ đế vừa sát, dán và ấn nhẹ vài phút. "
        "Tránh kem dưỡng da có dầu vì đế khó dính.",
        "<b>Khi nào thay</b>: thường 1–2 lần mỗi tuần; thay ngay khi rò hoặc rát da. Không dán băng chồng lên chỗ rò.",
        "<b>Nếu là hồi tràng ra da</b> (ruột non): phân lỏng, dễ mất nước. Uống đủ nước và dung dịch bù điện giải; "
        "đi khám ngay khi phân ra quá nhiều, khát, tiểu ít, chóng mặt, chuột rút.",
        "<b>Phòng thoát vị quanh hậu môn nhân tạo</b>: tránh mang nặng trong những tuần đầu, giữ cân nặng hợp lý; hỏi điều dưỡng về đai nâng bụng.",
    ]),
    "<p>Trước mổ, nên được nhân viên có kinh nghiệm hướng dẫn và <b>đánh dấu vị trí</b> thuận tiện cho việc dán túi, tránh nếp gấp và cạp quần.</p>",

    h2(5, "van-dong", "Vận động: một phần của điều trị"),
    "<p>Trong thử nghiệm <b>CHALLENGE</b> (New England Journal of Medicine, 2025), 889 người bệnh giai đoạn III hoặc giai đoạn II nguy cơ cao, "
    "đã xong hóa trị, được chia ngẫu nhiên: một nhóm tập theo chương trình có huấn luyện viên trong 3 năm, một nhóm chỉ nhận tài liệu hướng dẫn. Kết quả:</p>",
    table(["", "Tập có kế hoạch", "Chỉ nhận tài liệu"], [
        ["Sống không tái phát sau 5 năm", "<b>80,3%</b>", "73,9%"],
        ["Còn sống sau 8 năm", "<b>Khoảng 90%</b>", "Khoảng 83%"],
    ]),
    "<p>Mức tập tăng thêm tương đương khoảng <b>đi bộ nhanh 45–60 phút, 3–4 buổi mỗi tuần</b>. Bạn không cần đạt ngay: "
    "hãy bắt đầu từ 10–15 phút mỗi ngày và tăng dần trong vài tháng.</p>",
    h3("tap-bao-nhieu", "Các hướng dẫn khuyên tập bao nhiêu?"),
    table(["Hướng dẫn", "Khuyến cáo"], [
        ["<b>Bộ Y tế</b> 2026", "Ít nhất 150 phút mỗi tuần, kết hợp bài tập sức bền và kháng lực theo khả năng; ngủ 7–8 giờ mỗi ngày"],
        ["<b>NCCN</b> 2026", "Từ 150 phút mỗi tuần, mức vừa đến mạnh, có chương trình, sau khi xong hóa trị"],
        ["<b>ESMO</b> 2026", "Đưa vận động có kế hoạch vào chăm sóc người ung thư đại tràng còn khu trú sau hóa trị"],
        ["<b>ACS</b> 2022", "150–300 phút mức vừa hoặc 75–150 phút mức mạnh mỗi tuần; tập sức cơ ít nhất 2 ngày"],
        ["<b>ASCO</b> 2022", "Tập đều cả sức bền và sức cơ <b>ngay trong thời gian điều trị</b> để bớt mệt mỏi, giữ sức"],
    ]),
    "<p>Mức vừa là khi bạn còn nói chuyện được nhưng không hát được, như đi bộ nhanh.</p>",
    ul([
        "Hỏi bác sĩ trước khi tập nặng, nhất là khi có bệnh tim phổi, thiếu máu, tê bì bàn chân hoặc hậu môn nhân tạo.",
        "Thêm bài tập sức cơ nhẹ 2 buổi mỗi tuần khi vết mổ đã lành.",
        "Dừng tập và đi khám nếu đau ngực, khó thở bất thường, choáng.",
    ]),

    h2(6, "theo-doi-tai-phat", "Tái khám và theo dõi tái phát"),
    "<p>Phần lớn trường hợp tái phát xảy ra trong vài năm đầu. Theo dõi giúp phát hiện sớm, khi còn có thể mổ hoặc điều trị hiệu quả, "
    "và tìm polyp mới.</p>",
    fig("smdt-theo-doi.svg", "Lịch theo dõi sau điều trị ung thư đại tràng: khám, CEA, CT và nội soi", "Lịch theo dõi sau điều trị giai đoạn II và III. " + GRAPHIC),
    h3("so-sanh-lich", "Lịch của Bộ Y tế và quốc tế"),
    table(["Hướng dẫn", "Lịch theo dõi"], [
        ["<b>Bộ Y tế</b> 2018", "<b>Khám, CEA</b>: mỗi 3–6 tháng trong 2 năm, sau đó mỗi 6 tháng đến năm thứ 5.<br>"
         "<b>CT ngực, bụng, chậu</b>: mỗi 3–6 tháng trong 2 năm, sau đó mỗi 6–12 tháng đến năm thứ 5.<br>"
         "<b>Nội soi</b>: sau 1 năm; nếu không có u tuyến nguy cơ cao thì sau 3 năm, rồi mỗi 5 năm"],
        ["<b>NCCN</b> (Hoa Kỳ)", "<b>Khám, CEA</b>: như trên.<br><b>CT</b>: mỗi 6–12 tháng trong 5 năm.<br><b>Nội soi</b>: sau 1 năm, sau 3 năm, rồi mỗi 5 năm"],
        ["<b>NICE</b> (Anh)", "<b>CEA và CT ngực, bụng, chậu</b> trong 3 năm đầu"],
    ]),
    "<p><b>Khám dày hơn có tốt hơn không?</b> Chưa chắc. Thử nghiệm COLOFOL (JAMA, 2018) trên 2.509 người bệnh giai đoạn II–III so sánh "
    "chụp CT và thử CEA 5 lần với 2 lần trong 3 năm đầu: tỉ lệ sống sau 5 năm <b>không khác nhau rõ rệt</b>. "
    "Điều quan trọng là theo đúng lịch bác sĩ đã chọn cho bạn, không bỏ hẹn, cũng không cần tự đi chụp thêm. "
    "Người giai đoạn I thường chỉ cần nội soi đại tràng.</p>",
    ul([
        "<b>CEA tăng</b> chưa chắc là tái phát; cần xét nghiệm lại và chụp phim để tìm nguyên nhân.",
        "<b>Đi khám sớm, không chờ đến hẹn</b> khi có máu trong phân, đau bụng mới, sụt cân, ho kéo dài, vàng da, hoặc mệt nhiều.",
        "Mang theo kết quả giải phẫu bệnh, giấy ra viện, đĩa phim và kết quả CEA các lần trước.",
    ]),

    h2(7, "thuoc-va-tac-dung-lau-dai", "Aspirin, tác dụng phụ kéo dài và sức khỏe tinh thần"),
    ul([
        "<b>Aspirin</b>: NCCN 2026 khuyên 100–162 mg mỗi ngày trong 3 năm cho người giai đoạn II–III có đột biến đường <b>PI3K</b> ở khối u, bắt đầu khi đã hồi phục sau mổ. "
        "Trong ALASCCA, tỉ lệ tái phát sau 3 năm là 7,7% so với 14,1% ở một nhóm. Người không có đột biến này hoặc dễ chảy máu <b>không nên tự dùng</b>.",
        "<b>Tê bì tay chân</b> sau oxaliplatin có thể kéo dài nhiều tháng. Đi giày dép kín, cẩn thận khi cầm vật nóng, lạnh; báo bác sĩ nếu đau hoặc hay vấp ngã.",
        "<b>Đi tiêu gấp, nhiều lần, són phân</b> sau mổ trực tràng (hội chứng sau cắt trước thấp): điều chỉnh ăn uống, thuốc, tập cơ sàn chậu có thể giúp. Đừng ngại nói ra.",
        "<b>Lo âu, buồn chán, mất ngủ, sợ tái phát</b> rất thường gặp. Nếu kéo dài trên 2 tuần hoặc ảnh hưởng sinh hoạt, hãy tìm hỗ trợ tâm lý.",
        "<b>Bỏ thuốc lá, hạn chế rượu bia</b>. Kiểm tra huyết áp, đường huyết, mỡ máu đều đặn: sau điều trị ung thư, bệnh tim mạch vẫn cần được phòng ngừa.",
    ]),
    "<p><b>Đừng quên người thân.</b> Cha mẹ, anh chị em ruột và con của bạn nên hỏi bác sĩ về tầm soát sớm "
    f"(xem bài {a(S2, 'Tầm soát ung thư đại tràng')}).</p>",
])
F5 = [
    ("Sau mổ đại tràng bao lâu thì ăn uống bình thường?", "Thường ăn mềm, ít chất xơ trong 2–4 tuần đầu, rồi thêm dần từng món. Nhiều người ăn gần như bình thường sau 4–6 tuần. Nếu có hậu môn nhân tạo hoặc đang hóa trị, thời gian có thể lâu hơn."),
    ("Sau mổ ung thư đại tràng có cần kiêng thịt, kiêng hải sản không?", "Không cần kiêng hẳn. Cơ thể cần đạm để lành vết mổ. Nên hạn chế thịt chế biến sẵn và ăn thịt đỏ vừa phải; cá, thịt gia cầm, trứng, đậu phụ là lựa chọn tốt."),
    ("Bao lâu sau mổ thì hóa trị?", "Thường trong khoảng 4–8 tuần sau mổ, khi vết mổ đã lành và cơ thể hồi phục đủ. Hướng dẫn của Bộ Y tế cho ung thư đại tràng nêu khoảng từ tuần thứ 3 đến tuần thứ 12. Nếu quá 12 tuần, bác sĩ sẽ cân nhắc lại lợi ích và tác dụng phụ cho từng người."),
    ("Người nặng 50 kg cần ăn bao nhiêu đạm mỗi ngày?", "Theo hướng dẫn của Bộ Y tế năm 2026, ít nhất 1,2 g cho mỗi kg, tức khoảng 60 g đạm mỗi ngày. Có thể đạt được bằng khoảng 150 g thịt nạc hoặc cá, 1 quả trứng, 1 bìa đậu phụ, 1 ly sữa cùng cơm trong ngày. Người suy thận cần hỏi bác sĩ trước."),
    ("Khi nào đóng hậu môn nhân tạo tạm thời?", "Thường sau vài tháng, tùy tình trạng miệng nối, sức khỏe và việc hóa trị. Bác sĩ sẽ kiểm tra chỗ nối trước khi đóng."),
    ("Bao lâu thì được coi là khỏi bệnh?", "Sau 5 năm không tái phát, khả năng tái phát rất thấp và lịch theo dõi thường thưa đi. Bạn vẫn cần nội soi đại tràng định kỳ vì có thể có polyp mới."),
]


def build():
    out = [
        art(S1, "Ung thư đại tràng: dấu hiệu, nguyên nhân và ai có nguy cơ cao", CAT, B1,
            ["Giai đoạn sớm thường không có triệu chứng; người từ 45 tuổi nên tầm soát dù đang khỏe.",
             "Đi khám khi có máu trong phân, thay đổi đại tiện kéo dài, thiếu máu thiếu sắt, sụt cân hoặc đau bụng kéo dài.",
             "Trĩ không thành ung thư, nhưng người bị trĩ vẫn có thể có polyp hoặc ung thư.",
             "Cha mẹ, anh chị em ruột hoặc con mắc bệnh: cần tầm soát sớm hơn.",
             "Ít thịt chế biến sẵn và rượu bia, nhiều rau, vận động đều, không hút thuốc giúp giảm nguy cơ.",
             "Ra nhiều máu, bụng chướng kèm nôn, đau bụng dữ dội: đi cấp cứu, gọi 115."],
            F1, [R_BYT, R_NG12, R_BSGFIT, R_GLOBO, R_VN, R_HCM, R_STAT26, R_YOUNG, R_FRITZ, R_WCRF, R_ACS26, R_MSTF17, R_NG151, R_JHER, R_CAPP3, R_BSGIBD, R_CEA],
            ("utdt-dau-hieu.svg", "Dấu hiệu cần đi khám sớm và cần cấp cứu trong ung thư đại tràng", "Dấu hiệu cần đi khám. " + GRAPHIC),
            "Ung thư đại tràng: dấu hiệu, nguyên nhân, ai có nguy cơ cao",
            "Dấu hiệu ung thư đại tràng, phân biệt với trĩ, ai có nguy cơ cao, khi nào cần xét nghiệm phân hoặc nội soi và cách giảm nguy cơ, theo NICE và ACS 2026.",
            "Đi ngoài ra máu, thay đổi đại tiện, thiếu máu, sụt cân: khi nào nghĩ tới ung thư đại tràng, ai có nguy cơ cao và làm gì để giảm nguy cơ."),
        art(S2, "Tầm soát ung thư đại tràng: từ mấy tuổi, xét nghiệm phân hay nội soi?", CAT, B2,
            ["Người nguy cơ trung bình nên tầm soát từ 45 đến 75 tuổi (ACS 2026).",
             "Có người thân bậc một mắc bệnh trước 60 tuổi: nội soi từ 40 tuổi hoặc sớm hơn 10 năm so với tuổi người thân mắc bệnh.",
             "Lựa chọn thường dùng: xét nghiệm phân FIT mỗi năm, hoặc nội soi đại tràng mỗi 10 năm.",
             "Kết quả FIT dương tính phải nội soi, tốt nhất trong vòng 6 tháng.",
             "CEA và “gói tầm soát ung thư qua máu” không thay được FIT hoặc nội soi.",
             "Sau nội soi, hãy hỏi: ruột có sạch không, đã soi tới manh tràng chưa, khi nào cần soi lại.",
             "Ruột sạch giúp ít bỏ sót polyp: ăn ít chất xơ ngày trước, chia thuốc xổ làm hai lần."],
            F2, [R_ACS26, R_USPSTF, R_LIN, R_ACG, R_ACP, R_APAC, R_BYT, R_MSTF17, R_EHTG, R_BSGIBD, R_PREP, R_QI, R_NORD, R_CEA],
            ("tsdt-bat-dau.svg", "Tuổi bắt đầu tầm soát ung thư đại tràng theo mức nguy cơ", "Tuổi bắt đầu tầm soát. " + GRAPHIC),
            "Tầm soát ung thư đại tràng: từ mấy tuổi, FIT hay nội soi (2026)",
            "Tầm soát ung thư đại tràng từ 45 tuổi theo ACS 2026: so sánh xét nghiệm phân FIT và nội soi, ai cần tầm soát sớm hơn, đọc kết quả và chuẩn bị nội soi đại tràng.",
            "Bắt đầu tầm soát từ mấy tuổi, chọn xét nghiệm phân hay nội soi, kết quả dương tính phải làm gì và chuẩn bị nội soi ra sao, theo hướng dẫn mới nhất năm 2026."),
        art(S3, "Polyp đại tràng: loại nào dễ thành ung thư, sau cắt bao lâu soi lại?", CAT, B3,
            ["Phần lớn polyp không thành ung thư; quá trình chuyển thành ung thư thường mất khoảng 10–20 năm.",
             "Cần chú ý u tuyến và tổn thương răng cưa, nhất là khi từ 10 mm hoặc có loạn sản độ cao.",
             "Cắt polyp qua nội soi thường không đau; theo dõi chảy máu trong khoảng 2 tuần.",
             "Có ung thư rất sớm trong polyp: nhiều trường hợp cắt trọn qua nội soi là đủ, cần hội chẩn theo phiếu giải phẫu bệnh.",
             "Luôn lấy kết quả giải phẫu bệnh: đây là căn cứ hẹn lịch soi lại.",
             "Polyp nguy cơ cao: soi lại sau 3 năm; 1–2 u tuyến nhỏ: 7–10 năm.",
             "Không có thuốc làm tan polyp."],
            F3, [R_ESGECUT, R_MSTF20, R_ESGE, R_BSGPOL, R_PPCS, R_BYT, R_ACS26, R_MSTF17, R_LIN, R_WCRF],
            ("polyp-tien-trien.svg", "Quá trình từ polyp nhỏ đến ung thư đại tràng kéo dài nhiều năm", "Từ polyp đến ung thư. Đồ họa: Family Doctor, hình sơ họa"),
            "Polyp đại tràng: loại nguy cơ, cắt polyp, bao lâu soi lại",
            "Polyp đại tràng có nguy hiểm không, loại nào dễ thành ung thư, đọc kết quả giải phẫu bệnh và lịch nội soi lại sau cắt polyp theo USMSTF và ESGE 2020.",
            "Có polyp đại tràng có đáng lo không, loại nào dễ thành ung thư, đọc kết quả giải phẫu bệnh thế nào và sau cắt bao lâu cần nội soi lại."),
        art(S4, "Ung thư đại tràng: chẩn đoán, các giai đoạn và cách điều trị mới nhất", CAT, B4,
            ["Sinh thiết qua nội soi khẳng định ung thư; CT ngực, bụng, chậu giúp xác định giai đoạn.",
             "Mọi khối u nên được xét nghiệm MMR hoặc MSI để chọn thuốc và tìm hội chứng Lynch.",
             "Phẫu thuật là điều trị chính khi chưa di căn; phần lớn người mổ theo kế hoạch không cần hậu môn nhân tạo.",
             "Giai đoạn III nên hóa trị 3–6 tháng, bắt đầu trong tuần thứ 3 đến 12 sau mổ; giai đoạn II chỉ khi nguy cơ tái phát cao.",
             "Trước hóa trị có 5-FU hoặc capecitabine, hỏi bác sĩ về xét nghiệm gen DPYD.",
             "Giai đoạn IV vẫn điều trị được nhờ hóa trị, thuốc nhắm đích, miễn dịch; một số người mổ được ổ di căn.",
             "Đang hóa trị mà sốt từ 38°C: đến bệnh viện ngay."],
            F4, [R_BYT, R_BYTDD, R_NG151, R_NCCN, R_ESMO, R_ESMO26, R_ESMOR, R_ASCRS, R_ASCO2, R_ASCOR, R_JSCCR, R_CSCO, R_STENT, R_ESPENS, R_FDA,
                 R_IDEA, R_ATOMIC, R_NICHE, R_ALASCCA, R_8HW, R_BRAF, R_STAT26, R_CEA],
            ("utdt-giai-doan.svg", "Các giai đoạn 0, I, II, III, IV của ung thư đại tràng", "Các giai đoạn ung thư đại tràng. Đồ họa: Family Doctor, hình sơ họa"),
            "Ung thư đại tràng: chẩn đoán, giai đoạn, điều trị (2026)",
            "Các bước chẩn đoán, ý nghĩa giai đoạn I–IV, đọc kết quả giải phẫu bệnh, phẫu thuật, hóa trị, thuốc nhắm đích, miễn dịch theo Bộ Y tế, NCCN và ESMO 2026.",
            "Hiểu các bước chẩn đoán, giai đoạn bệnh, kết quả giải phẫu bệnh và những lựa chọn điều trị ung thư đại tràng theo hướng dẫn cập nhật 2026."),
        art(S5, "Sau mổ ung thư đại tràng: ăn uống, hậu môn nhân tạo, vận động và theo dõi tái phát", CAT, B5,
            ["2–4 tuần đầu ăn mềm, ít chất xơ, chia nhỏ bữa, đủ đạm; sau đó thêm dần từng món.",
             "Mỗi ngày cần 25–30 kcal và ít nhất 1,2 g đạm cho mỗi kg cân nặng; không nhịn ăn, không theo chế độ keto (Bộ Y tế 2026).",
             "Đi bộ mỗi ngày; tránh mang vật nặng trong 6–8 tuần.",
             "Sốt, đau bụng tăng, nôn nhiều, vết mổ chảy mủ: liên hệ bệnh viện ngay.",
             "Tập thể dục có kế hoạch sau hóa trị giúp giảm tái phát và sống lâu hơn (CHALLENGE 2025).",
             "Giai đoạn II–III: khám và CEA mỗi 3–6 tháng trong 2 năm đầu, CT định kỳ, nội soi đại tràng sau 1 năm.",
             "Không tự uống aspirin; chỉ dùng khi khối u có đột biến phù hợp và bác sĩ chỉ định."],
            F5, [R_BYTDD, R_BYT, R_NG151, R_ERAS, R_ESPENS, R_NG89, R_VTE, R_ASCRSF, R_OSTOMY, R_NCCN, R_ESMOX, R_CHAL, R_SURV, R_ASCOEX, R_COLO, R_ALASCCA, R_ACSCOL, R_MEDP],
            ("smdt-hoi-phuc.svg", "Các mốc hồi phục sau phẫu thuật ung thư đại tràng", "Các mốc hồi phục sau mổ. " + GRAPHIC),
            "Sau mổ ung thư đại tràng: ăn gì, tập gì, tái khám khi nào",
            "Sau mổ ung thư đại tràng nên ăn gì, sinh hoạt ra sao, chăm sóc hậu môn nhân tạo, tập thể dục giảm tái phát và lịch khám, CEA, CT, nội soi theo hướng dẫn 2026.",
            "Hướng dẫn cho người bệnh và gia đình: ăn uống từng giai đoạn, chăm sóc hậu môn nhân tạo, vận động, dấu hiệu cần đi viện và lịch theo dõi tái phát."),
    ]
    extra = [
        (["ung thư đại tràng", "ung thư đại trực tràng", "đi ngoài ra máu", "hội chứng Lynch", "thiếu máu thiếu sắt"], "ung thư đại tràng"),
        (["tầm soát ung thư đại tràng", "nội soi đại tràng", "xét nghiệm máu ẩn trong phân", "FIT", "ung thư đại trực tràng"], "tầm soát ung thư đại tràng"),
        (["polyp đại tràng", "cắt polyp", "nội soi đại tràng", "u tuyến đại tràng", "loạn sản"], "polyp đại tràng"),
        (["điều trị ung thư đại tràng", "giai đoạn ung thư", "hóa trị", "phẫu thuật đại tràng", "ung thư đại trực tràng", "MSI"], "điều trị ung thư đại tràng"),
        (["sau mổ ung thư đại tràng", "hậu môn nhân tạo", "ăn uống sau mổ", "CEA", "ung thư đại trực tràng"], "sau mổ ung thư đại tràng"),
    ]
    for i, (x, (tags, kw)) in enumerate(zip(out, extra), 1):
        x["published"] = DAY
        x["modified"] = DAY2
        x["replaces_modified"] = [DAY]
        x["tags"] = tags
        x["focus_keyword"] = kw
        x["series"] = SERIES
        x["series_order"] = i
    return out
