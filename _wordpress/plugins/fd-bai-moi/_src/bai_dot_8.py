"""Đợt bài 8 (31/12/2026): "Hậu môn nhân tạo: chăm sóc, theo dõi và nhận biết biến chứng", 1 bài, dành cho người lớn và gia đình.

Bài này bổ sung cho mục hậu môn nhân tạo ngắn trong bài "Sau mổ ung thư đại tràng" (bai_dot_4, bài 5); số liệu và lời khuyên phải khớp với bài đó.
Nguyên tắc: văn bản Bộ Y tế làm khung, sau đó so sánh với quốc tế.
Đọc trực tiếp toàn văn: QĐ 4491/QĐ-BYT 2016 (làm và đóng hậu môn nhân tạo), QTKT Ung bướu (chăm sóc người có hậu môn nhân tạo đang hóa trị), QĐ 1768/QĐ-BYT 2026 (dinh dưỡng),
  nghiên cứu BVĐK TP Cần Thơ 2025; ASCN (Anh) 2016, NZNOCSTN (New Zealand), UOAA (Hoa Kỳ) 2020–2024, Ostomy Canada, NIDDK (Hoa Kỳ), RUH Bath (Anh) 2024;
  MISSTO–WSES 2023, EHS 2023 và các bài truy cập mở được trích dẫn.
Đọc qua tóm tắt: ASCRS 2022. RNAO, WOCN, WCET chỉ biết qua các bài tổng hợp chứng cứ (Feng 2026, Qin 2025, Zeng 2026, Li 2022), không trích dẫn trực tiếp.
Các điểm cần bác sĩ xác nhận nằm trong _project/PHIEU_NGUON_HAU_MON_NHAN_TAO.md. Mọi DOI đã đối chiếu Crossref.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_dot_3 import box, h3, ref
from bai_dot_4 import R_OSTOMY, R_BYT, R_BYTDD

DAY = "2026-12-31"
CAT = "kien-thuc-tieu-hoa"
SLUG = "cham-soc-hau-mon-nhan-tao-theo-doi-bien-chung"
SAUMO = "/kien-thuc-tieu-hoa/sau-mo-ung-thu-dai-trang-an-uong-hau-mon-nhan-tao-theo-doi/"
POLYP = "/kien-thuc-tieu-hoa/polyp-dai-trang-loai-nguy-co-sau-cat-bao-lau-noi-soi-lai/"


def lk(url, text):
    return f'<a href="{url}">{text}</a>'


NGUYHIEM = lk("/dau-hieu-nguy-hiem/", "trang Dấu hiệu nguy hiểm")
JW = "J Wound Ostomy Continence Nurs."

# ---------------------------------------------------------------- tài liệu tham khảo
R_4491 = ref("Bộ Y tế. Hướng dẫn quy trình kỹ thuật Ngoại khoa, chuyên khoa Phẫu thuật Tiêu hóa, ban hành kèm theo Quyết định số 4491/QĐ-BYT ngày 19/8/2016.", url="https://kcb.vn/quy-trinh/quyet-dinh-so-4491-qd-byt-ngay-19-8-2016-ve-viec-ban-hanh-ta.html")
R_CT = ref("La Văn Phú, Tống Hải Dương. Kết quả phẫu thuật đóng lỗ mở đại tràng, hồi tràng ra da tại Bệnh viện Đa khoa thành phố Cần Thơ. Tạp chí Y học Việt Nam. 2025;550(1).", url="https://vnras.com/wp-content/uploads/2026/01/vmj-pdf-32905.pdf")
R_ASCN = ref("Association of Stoma Care Nurses UK. Stoma Care National Clinical Guidelines; 2016.", url="https://www.sath.nhs.uk/wp-content/uploads/2017/11/Stoma-Care-Guidelines.pdf")
R_NZ = ref("New Zealand Nurses Organisation College of Stomal Therapy Nursing. Stomal Therapy National Clinical Guidelines.", url="https://www.nzno.org.nz/Portals/0/Files/Documents/Groups/Stomal%20Therapy/Resources/NZNOCSTN%20Stomal%20Therapy%20National%20Clinical%20Guidelines_Final%20SCREEN.pdf").replace("Portals/0/Files/Documents/Groups/Stomal%20Therapy/Resources/NZNOCSTN%20Stomal%20Therapy%20National%20Clinical%20Guidelines_Final%20SCREEN.pdf</a>", "…/Guidelines_Final.pdf</a>")
UO = "https://www.ostomy.org/"
R_UILE = ref("United Ostomy Associations of America. Living with an Ileostomy; 2022.", url=UO + "wp-content/uploads/2022/10/UOAA_Living_with_an_Ileostomy_Guide-2022-10.pdf")
R_UCOL = ref("United Ostomy Associations of America. Living with a Colostomy; 2024.", url=UO + "wp-content/uploads/2024/11/UOAA_Living_with_a_Colostomy_Guide-2024-11.pdf")
R_UNEW = ref("United Ostomy Associations of America. New Ostomy Patient Guide; 2024.", url=UO + "wp-content/uploads/2024/04/UOAA-New-Ostomy-Patient-Guide-2024-04.pdf")
R_UBLOCK = ref("United Ostomy Associations of America. How to Treat Ileostomy Blockage; 2020.", url=UO + "wp-content/uploads/2020/10/Ileostomy_Blockage_2020.pdf")
R_UEAT = ref("United Ostomy Associations of America. Eating with an Ostomy; 2022.", url=UO + "wp-content/uploads/2022/02/Eating_with_an_Ostomy_2022-02.pdf")
R_CAN = ref("Ostomy Canada Society. Bowel Obstructions.", url="https://www.ostomycanada.ca/ostomy-care-basics/potential-problems/bowel-obstructions/")
NI = "https://www.niddk.nih.gov/health-information/digestive-diseases/ostomy-surgery-bowel/"
R_NIDDK = ref("National Institute of Diabetes and Digestive and Kidney Diseases. Complications of Ostomy Surgery of the Bowel.", url=NI + "complications")
R_RUH = ref("Royal United Hospitals Bath NHS Foundation Trust. Colostomy: Patient Information; 2024.", url="https://www.ruh.nhs.uk/patients/patient_information/STO001_Colostomy.pdf")
R_RUHN = ref("Royal United Hospitals Bath NHS Foundation Trust. Information Sheet: Rectal Discharge.", url="https://www.ruh.nhs.uk/patients/patient_information/external_leaflets/STO_Ostomy_Rectal_Discharge.pdf")
R_MISSTO = ref("Parini D, Bondurri A, Ferrara F, et al. Surgical management of ostomy complications: a MISSTO–WSES mapping review. World J Emerg Surg. 2023;18:48.", doi="10.1186/s13017-023-00516-5")
R_TSU = ref("Tsujinaka S, Tan KY, Miyakura Y, et al. Current Management of Intestinal Stomas and Their Complications. J Anus Rectum Colon. 2020;4(1):25–33.", doi="10.23922/jarc.2019-032")
R_BABA = ref("Babakhanlou R, Larkin K, Hita AG, et al. Stoma-related complications and emergencies. Int J Emerg Med. 2022;15(1):17.", doi="10.1186/s12245-022-00421-9")
R_HARB = ref("Harbaugh C, Chandhrasekhar D, Monge E, et al. Diagnosing and Managing the High-Output Ileostomy: A Comprehensive Narrative Literature Review. Dig Dis Sci. 2026;71(12):6842–6851.", doi="10.1007/s10620-026-10229-9")
R_CARR = ref(f"Carr M, Caers F, Waugh D, et al. Redefining the High-Output Stoma and Its Bearing on Clinical Practice: Results of an International Consensus Panel. {JW} 2025;52(5):384–391.", doi="10.1097/WON.0000000000001207")
R_HOEG = ref("Hoeg AJ, Jaques J, Johnson R, et al. Oral rehydration solution for the management of fluid and electrolyte disturbances in patients with an ileostomy: A scoping review. JPEN J Parenter Enteral Nutr. 2026;50(3):339–351.", doi="10.1002/jpen.70050")
R_LAMOT = ref("de la Motte L, Nordenvall C, Martling A, et al. Preoperative use of angiotensin-converting enzyme inhibitors, angiotensin II receptor blockers and diuretics increases the risk of dehydration after ileostomy formation: population-based cohort study. BJS Open. 2024;8(3):zrae051.", doi="10.1093/bjsopen/zrae051")
R_VOGEL = ref("Vogel I, Shinkwin M, van der Storm SL, et al. Overall readmissions and readmissions related to dehydration after creation of an ileostomy: a systematic review and meta-analysis. Tech Coloproctol. 2022;26(5):333–349.", doi="10.1007/s10151-022-02580-6")
R_WANG = ref("Wang Y, Peng H, Cui C, et al. Summary of Best Evidence for the Dietary Management in Patients with High-Output Ileostomy. J Multidiscip Healthc. 2025;18:877–888.", doi="10.2147/JMDH.S506561")
R_MIG = ref("Migdanis A, Migdanis I, Koukoulis GD. Nutritional Considerations in Colorectal Surgery in Diverting Ileostomy Patients: A Review. Cureus. 2023;15(11):e48102.", doi="10.7759/cureus.48102")
R_MAGEE = ref("Magee N, Simpson EEA, McCarthy H, et al. Diet and ileostomy: a qualitative comparison of patient and healthcare professional perspectives in the United Kingdom and Australia. Eur J Nutr. 2026;65(5):212.", doi="10.1007/s00394-026-04036-1")
R_BERG = ref("Berger V, Reeh M, Scherer M, et al. Enhancing drug therapy in ostomy patients: Best practice recommendations for medication management. PLoS One. 2024;19(6):e0305047.", doi="10.1371/journal.pone.0305047")
R_REMA = ref("Remane Y, Stolz MA, Heinitz K, et al. Drug dissolution problems in ostomy patients: a chart review and patient interview analysis. Int J Colorectal Dis. 2025;40(1):113.", doi="10.1007/s00384-025-04907-9")
R_FENG = ref("Feng J, Lu F, Zhou B, et al. Evidence-based summary of optimal home self-management for elderly ostomy patients. Front Med (Lausanne). 2026;13:1807235.", doi="10.3389/fmed.2026.1807235")
R_QIN = ref("Qin J, Han L, Lv G, et al. Best evidence summary for self-management of peristomal skin complications in patients with colorectal cancer and a stoma. Asia Pac J Oncol Nurs. 2025;12:100822.", doi="10.1016/j.apjon.2025.100822")
R_ZENG = ref("Zeng X, Jiang Y, Ji X, et al. Best evidence summary for post-discharge follow-up of patients with colorectal cancer and an ostomy. Asia Pac J Oncol Nurs. 2026;13:100979.", doi="10.1016/j.apjon.2026.100979")
R_SHIRA = ref("Shiraishi T, Nishizawa Y, Nakajima M, et al. Prospective Multicenter Study to Clarify the Frequency of Peristomal Skin Disorders and Appropriate Evaluation Time in Patients With Malignant Rectal Tumors. Ann Surg. 2026;283(4):687–696.", doi="10.1097/SLA.0000000000006522")
R_POLI = ref("Poliani A, Marcomini I, Butti P, et al. Stoma Leakage: Prevalence, Associated Factors, and Assessment Tools—A Scoping Review. Nurs Rep. 2026;16(2):46.", doi="10.3390/nursrep16020046")
R_LEBL = ref(f"LeBlanc K, Whiteley I, McNichol L, et al. Peristomal Medical Adhesive-Related Skin Injury. {JW} 2019;46(2):125–136.", doi="10.1097/WON.0000000000000513")
R_LOHN = ref(f"Lohnes K, Carr M, Purnell P, et al. Separating Fact From Fiction, Mucocutaneous Dehiscence and Use of Convexity in the Immediate and Early Postoperative Period. {JW} 2026;53(6):481–487.", doi="10.1097/WON.0000000000001335")
R_LARS = ref("Larsen C, Borglit TB, Leinum LR, et al. Nursing Interventions for the Management of a Stoma Complicated by a Parastomal Hernia or Bulge: A Scoping Review. J Clin Nurs. 2025;34(7):2591–2624.", doi="10.1111/jocn.17671")
R_EHS = ref("Stabilini C, Muysoms FE, Tzanis AA, et al. EHS Rapid Guideline: Evidence-Informed European Recommendations on Parastomal Hernia Prevention—With ESCP and EAES Participation. J Abdom Wall Surg. 2023;2:11549.", doi="10.3389/jaws.2023.11549")
R_SHI = ref("Shi V, McKechnie T, Anant S, et al. The impact of preoperative stoma education on postoperative outcomes for patients with new stomas after colorectal surgery: a systematic review and meta-analysis. Tech Coloproctol. 2025;29(1):183.", doi="10.1007/s10151-025-03213-4")
R_CSITE = ref("Zwiep TM, Helewa RM, Robertson R, et al. Preoperative stoma site marking for fecal diversions (ileostomy and colostomy): position statement of the Canadian Society of Colon and Rectal Surgeons and Nurses Specialized in Wound, Ostomy and Continence Canada. Can J Surg. 2022;65(3):E359–E363.", doi="10.1503/cjs.022320")
R_IRRI = ref("Grant M, McMullen CK, Altschuler A, et al. Irrigation Practices in Long-Term Survivors of Colorectal Cancer With Colostomies. Clin J Oncol Nurs. 2012;16(5):514–519.", doi="10.1188/12.CJON.514-519")
R_DALB = ref("Dal Buono A, Carvello M, Sachar DB, et al. Diversion proctocolitis and the problem of the forgotten rectum in inflammatory bowel diseases: A systematic review. United European Gastroenterol J. 2021;9(10):1157–1167.", doi="10.1002/ueg2.12175")
R_PA = ref("Mena-Jiménez AV, Rodríguez-Suárez CA, González-de la Torre H. Return to Physical Activity in Individuals with Surgical Stomas: A Scoping Review. Sports (Basel). 2024;12(10):273.", doi="10.3390/sports12100273")
R_SEX = ref("García-Rodríguez MT, Barreiro-Trillo A, Seijo-Bestilleiro R, et al. Sexual Dysfunction in Ostomized Patients: A Systematized Review. Healthcare (Basel). 2021;9(5):520.", doi="10.3390/healthcare9050520")
R_BODY = ref("Hanlon E, Hayden L, Karl J, et al. Body Image Following Ostomy Surgery for Cancer: A Systematic Review. Psychooncology. 2026;35(7):e70538.", doi="10.1002/pon.70538")
R_TURN = ref("Turner GA, Clifford KA, Holloway R, et al. The impact of prolonged delay to loop ileostomy closure on postoperative morbidity and hospital stay: A retrospective cohort study. Colorectal Dis. 2022;24(7):854–861.", doi="10.1111/codi.16095")
R_CHAN = ref("Chan DKH, Lau J, Kah-Hwee Tan J, et al. Post-surgical morbidity in early versus late closure of defunctioning ileostomy after rectal cancer surgery: A systematic review and meta-analysis of randomised controlled trials. BMC Gastroenterol. 2025;25(1):491.", doi="10.1186/s12876-025-04090-9")
R_SIER = ref("Sier MF, van Gelder L, Ubbink DT, et al. Factors affecting timing of closure and non-reversal of temporary ileostomies. Int J Colorectal Dis. 2015;30(9):1185–1192.", doi="10.1007/s00384-015-2253-3")
R_CIVIL = ref("Civil O, Sakoglu N, Tekin A, et al. Risk factors for non-reversal of diverting ileostomies: a retrospective analysis of 456 patients. Int J Colorectal Dis. 2026;41(1):21.", doi="10.1007/s00384-025-05059-6")
R_SAND = ref("Sandén G, Hed Myrberg I, Boman SE, et al. The impact of defunctioning ileostomies on postoperative kidney function in rectal cancer surgery. Colorectal Dis. 2025;27(12):e70329.", doi="10.1111/codi.70329")

# ================================================================ NỘI DUNG
B = "".join([
    "<p>Hậu môn nhân tạo là một đoạn ruột được bác sĩ đưa ra da bụng để phân thoát vào túi. "
    "Những ngày đầu, nhiều người bệnh và gia đình lo sợ: miệng ruột đỏ ướt như vậy có sao không, thay túi thế nào, ăn gì, bao lâu thì đóng lại được?</p>",
    "<p>Bài viết hướng dẫn từng việc cần làm ở nhà cho <b>mọi loại hậu môn nhân tạo tiêu hóa ở người lớn</b>, cách nhận ra biến chứng và mốc nào phải đi viện. "
    "Trong bài, chúng tôi gọi phần ruột nhìn thấy trên bụng là “<b>miệng</b>”, và miếng dán giữ túi là “<b>đế</b>”.</p>",
    box("info", "Sáu điều cần nhớ",
        ul([
            "<b>Miệng khỏe có màu hồng đến đỏ, ẩm, không đau.</b> Màu tím, xanh hoặc đen là cấp cứu.",
            "<b>Biết mình mang loại nào.</b> Hồi tràng (ruột non) ra phân lỏng, dễ mất nước; đại tràng ra phân đặc hơn, dễ táo bón.",
            "<b>Xả túi khi đầy 1/3 đến 1/2.</b> Thay đế mỗi 3–4 ngày, và thay ngay khi rò, ngứa hoặc rát.",
            "<b>Cắt lỗ đế rộng hơn miệng 1–2 mm.</b> Lỗ đế sai cỡ là nguyên nhân hay gặp làm da bị rát.",
            "<b>Hồi tràng ra trên 1.500 ml trong 24 giờ</b>, hoặc khát, tiểu ít, chóng mặt: đi khám trong ngày. Uống oresol, đừng chỉ uống nước lọc.",
            "<b>Túi trống kèm đau quặn bụng, nôn, bụng chướng: đi cấp cứu</b>, không uống thuốc nhuận tràng.",
        ])),
    fig("hmnt-cac-loai.svg", "Bốn vị trí hậu môn nhân tạo: hồi tràng, đại tràng ngang, đại tràng xuống, đại tràng sigma và đặc điểm phân của mỗi loại", "Bốn vị trí hậu môn nhân tạo thường gặp. " + GRAPHIC),
    h3("dua-tren", "Bài viết dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 4491 (2016)", "Biến chứng sớm, biến chứng muộn, cách xử trí và thời điểm đóng hậu môn nhân tạo"],
        ["<b>Bộ Y tế</b>: Quyết định 2549 (2018), 1768 (2026)", "Khi nào cần làm hậu môn nhân tạo; ăn uống ở người bệnh ung thư"],
        ["<b>Anh, New Zealand</b>: hướng dẫn quốc gia của điều dưỡng chuyên về hậu môn nhân tạo", "Thay túi, chăm sóc da, phân ra quá nhiều, thoát vị, sa, hẹp, táo bón, thụt rửa"],
        ["<b>Hoa Kỳ, Canada</b>: UOAA, NIDDK, Ostomy Canada", "Sinh hoạt hằng ngày, ăn uống, nghẹt thức ăn, dấu hiệu phải gọi bác sĩ"],
        ["<b>Hội phẫu thuật</b>: MISSTO–WSES 2023 (Ý và quốc tế), EHS 2023 (châu Âu), ASCRS 2022 (Hoa Kỳ)", "Điều trị biến chứng, phòng thoát vị"],
        ["<b>Nghiên cứu ở Việt Nam</b>: Bệnh viện Đa khoa TP Cần Thơ, 2025", "Kết quả phẫu thuật đóng hậu môn nhân tạo"],
    ]),
    "<p>Đến ngày cập nhật bài, chúng tôi <b>chưa tìm thấy hướng dẫn riêng của Bộ Y tế về tự chăm sóc hậu môn nhân tạo tại nhà</b>. "
    "Vì vậy, phần biến chứng và phẫu thuật lấy văn bản Bộ Y tế làm khung; phần chăm sóc hằng ngày dựa trên các hướng dẫn quốc tế.</p>",

    # 1
    h2(1, "cac-loai", "Bạn đang mang loại hậu môn nhân tạo nào?"),
    "<p>Đây là câu đầu tiên cần hỏi bác sĩ, vì cách ăn, uống, dùng thuốc và theo dõi khác nhau theo từng loại.</p>",
    table(["Loại và phân thường gặp", "Cần để ý nhất"], [
        ["<b>Hồi tràng</b> (ruột non), thường ở bụng dưới bên phải<br>Lỏng đến sệt, ra gần như cả ngày; xả túi 5–8 lần mỗi ngày", "Mất nước, mất muối; rát da; nghẹt thức ăn; thuốc hấp thu kém"],
        ["<b>Đại tràng ngang</b>, thường ở bụng trên<br>Sệt đến mềm", "Sa ruột, nhất là kiểu quai; rò túi"],
        ["<b>Đại tràng xuống</b>, bên trái<br>Mềm đến thành khuôn; xả túi 2–5 lần mỗi ngày", "Thoát vị quanh miệng"],
        ["<b>Đại tràng sigma</b>, bụng dưới bên trái<br>Thành khuôn, gần giống trước khi mổ", "Táo bón, thoát vị quanh miệng"],
    ]),
    fig("hmnt-kieu.svg", "So sánh hậu môn nhân tạo đầu tận một miệng và kiểu quai hai miệng", "Kiểu đầu tận và kiểu quai. " + GRAPHIC),
    ul([
        "<b>Kiểu quai</b> có hai lỗ: một lỗ ra phân, một lỗ chỉ ra chất nhầy. Vì vậy, thấy nhầy ở lỗ thứ hai là bình thường.",
        "<b>Tạm thời</b>: để chỗ nối ruột bên dưới lành, hoặc sau mổ cấp cứu. <b>Vĩnh viễn</b>: khi không thể nối lại, ví dụ đã cắt bỏ trực tràng và hậu môn.",
        "<b>Mở bàng quang ra da</b> (túi chứa nước tiểu) là loại khác, có cách chăm sóc riêng, không thuộc bài này.",
    ]),
    box("info", "Hỏi bác sĩ năm câu trước khi ra viện",
        ul([
            "Tôi mang hậu môn nhân tạo ở đoạn ruột nào, kiểu nào?",
            "Tạm thời hay vĩnh viễn? Nếu tạm thời, khi nào kiểm tra để đóng lại?",
            "Ruột non của tôi có bị cắt bớt không, còn lại dài khoảng bao nhiêu?",
            "Thuốc nào tôi đang uống cần đổi loại hoặc tạm ngưng khi phân ra nhiều?",
            "Khi có vấn đề, tôi gọi số nào, tái khám ngày nào, mua túi ở đâu?",
        ])),

    # 2
    h2(2, "binh-thuong", "Thế nào là bình thường?"),
    table(["Bình thường", "Cần báo bác sĩ"], [
        ["<b>Màu</b><br>Hồng đến đỏ, bóng, ẩm, giống niêm mạc trong miệng", "Nhợt, nâu, tím, xanh, đen"],
        ["<b>Kích thước</b><br>Sưng sau mổ, nhỏ dần trong khoảng 6 tuần", "Đột ngột sưng to, dài ra hoặc tụt vào"],
        ["<b>Cảm giác</b><br>Chạm vào không đau, vì niêm mạc ruột không có cảm giác đau như da", "Đau ở miệng, đau quanh miệng hoặc đau bụng"],
        ["<b>Máu</b><br>Rớm vài chấm khi lau, tự hết", "Chảy thành dòng, có máu lẫn trong phân, hoặc chảy máu lặp lại"],
        ["<b>Da xung quanh</b><br>Giống da ở phần bụng bên kia", "Đỏ, ngứa, rỉ nước, nổi mụn, loét"],
        ["<b>Hơi, tiếng kêu</b><br>Nhiều trong những tuần đầu, không điều khiển được", "Kêu to kèm phân nhỏ dần, bụng căng"],
    ]),
    h3("bang-kiem", "Bảng kiểm mỗi ngày"),
    ul([
        "<b>Nhìn màu miệng</b> qua túi trong hoặc khi thay túi.",
        "<b>Nhìn mép đế</b>: có bong, có phân luồn bên dưới không?",
        "<b>Đếm số lần xả túi</b> và độ đặc của phân. Với hồi tràng, những tuần đầu nên đo lượng phân mỗi ngày theo lời dặn của bác sĩ.",
        "<b>Nhìn màu nước tiểu</b>: vàng nhạt là đủ nước.",
        "<b>Sờ bụng</b>: có chỗ phồng mới quanh miệng khi đứng hoặc ho không?",
        "<b>Mỗi lần thay túi</b>: nhìn da, đo lại miệng. Chụp ảnh bằng điện thoại để so sánh và đưa bác sĩ xem.",
    ]),

    # 3
    h2(3, "thay-tui", "Xả túi và thay túi đúng cách"),
    fig("hmnt-thay-tui.svg", "Sáu bước thay túi hậu môn nhân tạo: chuẩn bị, gỡ túi, rửa, đo, cắt lỗ đế và dán túi mới", "Sáu bước thay túi. " + GRAPHIC),
    h3("chon-tui", "Chọn loại túi"),
    ul([
        "<b>Túi xả được đáy</b>: hợp với phân lỏng, hồi tràng, đại tràng ngang và mọi loại trong những tuần đầu.",
        "<b>Túi kín</b>: hợp với phân thành khuôn (đại tràng sigma), thường thay 1–2 lần mỗi ngày.",
        "<b>Loại một mảnh</b> mềm, gọn. <b>Loại hai mảnh</b> thay được túi mà giữ nguyên đế, đỡ bóc da nhiều lần.",
        "<b>Đế lồi</b> dùng khi miệng tụt hoặc nằm sát da. Loại này ép lên da, nên chỉ dùng khi nhân viên y tế đã xem và chọn cỡ.",
    ]),
    h3("bao-lau", "Bao lâu xả, bao lâu thay?"),
    ul([
        "<b>Xả</b> khi túi đầy 1/3 đến 1/2, kể cả khi chỉ có hơi. Túi nặng kéo bong đế.",
        "<b>Thay đế</b> thường mỗi 3–4 ngày, không để quá 7 ngày. Khi mặt sau đế trắng ra, nở hoặc cuộn mép là đã đến lúc thay.",
        "<b>Thay ngay</b> khi rò, ngứa hoặc rát, dù mới dán. Không dán băng dính chồng lên chỗ rò vì phân vẫn nằm trên da bên dưới.",
        "<b>Đo lại miệng</b> mỗi tuần trong 6–8 tuần đầu, và khi tăng hoặc sụt cân, có thoát vị, sa.",
    ]),
    h3("meo", "Những lỗi hay gặp"),
    ul([
        "<b>Lau bằng cồn, ô xy già, xà phòng thơm, khăn ướt có dầu dưỡng.</b> Chỉ cần nước ấm và khăn mềm. Kem, dầu, phấn rôm làm đế không dính.",
        "<b>Dán khi da còn ẩm.</b> Thấm thật khô, ấn đế vài phút bằng lòng bàn tay cho ấm keo.",
        "<b>Cắt lỗ đế theo cỡ cũ.</b> Miệng nhỏ lại mà lỗ vẫn rộng thì phân nằm trên da.",
        "<b>Cạo lông bằng dao lam.</b> Nên cắt ngắn bằng kéo hoặc dùng máy cạo điện, tránh viêm nang lông.",
        "<b>Đựng túi trên xe phơi nắng.</b> Nóng làm chảy keo. Cất nơi khô mát.",
    ]),
    "<p><b>Phân đóng quanh miệng, không rơi xuống đáy túi</b> thường gặp ở đại tràng, làm đế bong từ trên. Cách khắc phục: thổi chút hơi vào túi trước khi dán, "
    "che lỗ lọc hơi, cho vài giọt dầu hoặc gel bôi trơn vào trong túi (không để dính ra đế), uống đủ nước và thêm chất xơ nếu bác sĩ không hạn chế.</p>",
    "<p><b>Rò là chuyện thường gặp</b>: qua các nghiên cứu, hơn một nửa số người từng bị rò túi. Nếu đã đo và cắt lại đúng cỡ mà đế vẫn không giữ kín được quá 2–3 ngày, "
    "hãy đi khám để đổi loại đế, đừng cố chịu.</p>",

    # 4
    h2(4, "cham-soc-da", "Da quanh miệng bị rát: tìm đúng nguyên nhân"),
    "<p>Rát da là biến chứng hay gặp nhất. Vị trí và hình dạng vết đỏ thường cho biết nguyên nhân:</p>",
    table(["Bạn thấy", "Nguyên nhân và việc nên làm"], [
        ["Đỏ, rỉ nước <b>sát quanh miệng</b> hoặc theo đường rò", "<b>Phân chạm da vì lỗ đế rộng, đế bong.</b> Đo lại, cắt lỗ rộng hơn miệng 1–2 mm, bù chỗ lõm bằng vòng hoặc keo chuyên dụng"],
        ["Đỏ, trầy <b>ở chỗ vừa bóc đế</b>", "<b>Giật mạnh, hoặc thay quá thường xuyên.</b> Giữ da, bóc chậm từ trên xuống; dùng dung dịch hoặc khăn gỡ keo"],
        ["Đỏ, ngứa <b>đúng hình miếng đế</b>, có mụn nước", "<b>Dị ứng keo hoặc phụ kiện.</b> Ngưng sản phẩm mới, đổi loại, đi khám"],
        ["Mảng đỏ ngứa, <b>nhiều chấm nhỏ ở rìa</b>", "<b>Nhiễm nấm, hay gặp khi nóng ẩm, dùng kháng sinh, đái tháo đường.</b> Đi khám để được kê thuốc chống nấm dạng không làm bong đế"],
        ["Mụn mủ nhỏ <b>ở chân lông</b>", "<b>Viêm nang lông do cạo.</b> Ngưng cạo sát, dùng máy cạo điện"],
        ["<b>Cục đỏ như hạt sùi</b> ở mép, dễ chảy máu", "<b>U hạt do cọ xát, chỉ khâu.</b> Đi khám; thường được chấm thuốc tại phòng khám"],
        ["<b>Loét rất đau, bờ tím</b>, lan nhanh", "<b>Có thể là viêm da mủ hoại thư, hay gặp ở người bệnh viêm ruột.</b> Khám sớm trong ngày, không tự cắt lọc"],
    ]),
    "<p><b>Khi da đã trợt, rỉ nước</b>, các hướng dẫn khuyên dùng <b>bột dành cho hậu môn nhân tạo</b>: rắc một lớp mỏng lên chỗ ướt, phủi bột thừa, "
    "phủ lớp màng bảo vệ da không cồn, chờ khô rồi mới dán đế. Khi da lành thì ngưng. Sau khi cắt lại đúng cỡ, da thường đỡ trong khoảng 2 ngày. "
    "Nếu không đỡ, hoặc rát ngày càng nhiều, bạn nên đi khám trong tuần.</p>",
    "<p>Không tự bôi thuốc có corticoid, thuốc nam, nghệ hoặc phấn rôm lên vùng dán đế.</p>",
    "<p>Theo dõi đều có ích thật sự: trong một nghiên cứu nhiều bệnh viện ở Nhật Bản, tỉ lệ tổn thương da nặng ở nhóm tái khám theo lịch là 5,9%, so với 19,1% ở nhóm điều trị trước đó.</p>",

    # 5
    h2(5, "an-uong", "Ăn uống theo từng loại"),
    "<p>Trong <b>4–6 tuần đầu</b>, ruột còn phù nề, nên ăn mềm, ít chất xơ, chia 5–6 bữa nhỏ, nhai kỹ. Sau đó thêm lại từng món: mỗi món ăn lượng nhỏ, theo dõi 2–3 ngày rồi mới thử món tiếp theo. "
    "Phần lớn người bệnh trở lại chế độ ăn gần như trước.</p>",
    table(["", "Hồi tràng (ruột non)", "Đại tràng"], [
        ["<b>Chất xơ</b>", "Ăn rau mềm nấu kỹ, trái cây bỏ vỏ, bỏ hạt. Tăng rất chậm", "Sau giai đoạn hồi phục, 20–35 g mỗi ngày để tránh táo bón, nếu bác sĩ không hạn chế"],
        ["<b>Nước</b>", "Chia đều cả ngày, có nước canh, cháo muối, oresol; uống cách bữa ăn khoảng 30 phút khi phân lỏng", "Khoảng 1,5–2 lít mỗi ngày, trừ khi phải hạn chế nước"],
        ["<b>Món dễ làm nghẹt</b>", "Bắp, bắp rang, nấm, cần tây, măng, dừa, các loại hạt, trái cây khô, vỏ nho, vỏ táo: tránh 4–6 tuần đầu, sau đó ăn ít và nhai thật kỹ", "Ít gặp nghẹt hơn"],
        ["<b>Giúp phân đặc hơn</b>", "Cơm trắng, chuối, khoai tây bỏ vỏ, bánh mì trắng, mì", "Dùng khi tiêu chảy; ăn nhiều dễ táo bón"],
        ["<b>Muối</b>", "Thường cần nhiều muối hơn người khác, trừ khi suy tim, bệnh thận, tăng huyết áp: hỏi bác sĩ", "Ăn nhạt như khuyến cáo chung"],
    ]),
    "<p>Hướng dẫn dinh dưỡng của Bộ Y tế (2026) khuyên người bệnh ung thư có hậu môn nhân tạo hoặc có nguy cơ tắc ruột <b>hạn chế chất xơ không tan</b> (rau già, vỏ, hạt). "
    f"Cách ăn từng giai đoạn sau mổ có trong bài {lk(SAUMO, 'Sau mổ ung thư đại tràng')}.</p>",
    h3("mui-hoi", "Bớt mùi, bớt hơi"),
    ul([
        "<b>Sinh hơi</b>: nước ngọt có ga, bia, kẹo cao su, uống bằng ống hút, ăn vội, hành, bắp cải, đậu.",
        "<b>Nặng mùi</b>: mỗi người hợp và không hợp những món khác nhau. Ghi lại món ăn trong 1–2 tuần để tìm ra món làm nặng mùi. Có thể nhỏ dung dịch khử mùi chuyên dụng vào trong túi. Mùi lạ kéo dài trên 1 tuần thì báo bác sĩ.",
        "Túi nguyên vẹn, dán kín thì <b>không lọt mùi</b>. Ngửi thấy mùi khi chưa mở túi nghĩa là đế đang hở.",
        "Đừng kiêng quá mức: nghiên cứu ở Anh và Úc (2026) cho thấy nhiều người kiêng kéo dài hơn mức cần thiết. Ăn thiếu làm chậm lành vết mổ và sụt cân.",
    ]),
    h3("tao-bon", "Táo bón khi có hậu môn nhân tạo đại tràng"),
    "<p>Dấu hiệu: phân cứng từng cục, khó ra, đau quặn từng cơn, bụng đầy, túi trống lâu hơn thường ngày. Hãy uống thêm nước, thêm chất xơ, đi bộ, xoa bụng nhẹ. "
    "Hỏi bác sĩ trước khi dùng thuốc nhuận tràng. <b>Nếu túi trống quá 24 giờ so với nếp thường ngày kèm đau bụng hoặc nôn, đi viện ngay</b> vì có thể là tắc ruột.</p>",
    "<p><b>Người có hồi tràng hoặc đại tràng ngang ra da không tự dùng thuốc nhuận tràng.</b> Không ra phân ở hai loại này thường là do nghẹt hoặc tắc, và thuốc có thể gây mất nước nặng.</p>",
    h3("nghet-thuc-an", "Hồi tràng nghi nghẹt thức ăn: làm gì trước?"),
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
        "Dù không đau, nếu lượng phân thay đổi rõ trong 2–4 giờ, bạn cũng nên gọi cho nơi đã mổ.</p>"),

    # 6
    h2(6, "mat-nuoc", "Hồi tràng ra da: phòng mất nước"),
    "<p>Đại tràng có nhiệm vụ hút lại nước và muối. Khi phân thoát ra ở hồi tràng, bước này bị bỏ qua, nên cơ thể mất cả nước lẫn muối. "
    "Một tổng hợp nhiều nghiên cứu cho thấy khoảng <b>1 trong 5 người</b> phải nhập viện lại trong 30 ngày đầu, và mất nước là một nguyên nhân thường gặp.</p>",
    fig("hmnt-luong-phan.svg", "Lượng phân mỗi ngày của hậu môn nhân tạo hồi tràng: 300–700 ml khi ổn định, trên 1.500 ml là quá nhiều", "Lượng phân mỗi ngày của hậu môn nhân tạo hồi tràng. " + GRAPHIC),
    h3("cach-do", "Đo lượng phân thế nào?"),
    "<p>Xả túi vào ca nhựa có vạch chia dành riêng, ghi lại từng lần rồi cộng trong 24 giờ. Nên đo mỗi ngày trong những tuần đầu, và đo lại mỗi khi phân loãng hơn. "
    "Các hướng dẫn chọn mốc hơi khác nhau: UOAA (Hoa Kỳ) khuyên gọi bác sĩ từ khoảng <b>1.200 ml</b>, hướng dẫn New Zealand cảnh giác từ 1.000 ml, còn hướng dẫn của Anh coi trên <b>1.500 ml</b> là quá nhiều, cần xử trí trong vòng 24 giờ. "
    "Nhóm chuyên gia quốc tế (2025) nhấn mạnh: đừng chỉ nhìn con số, hãy nhìn cả triệu chứng.</p>",
    h3("dau-hieu-mat-nuoc", "Dấu hiệu mất nước"),
    ul([
        "Khát nhiều, khô miệng, tiểu ít, nước tiểu sậm.",
        "Chóng mặt khi đứng dậy, mệt lả, nhức đầu.",
        "Chuột rút, yếu cơ, hồi hộp: có thể đang thiếu muối, kali, magiê.",
        "Sụt cân nhanh trong vài ngày.",
    ]),
    fig("hmnt-uong-gi.svg", "Nên uống oresol từng ngụm và hạn chế nước lọc, nước ngọt, rượu bia khi phân qua hậu môn nhân tạo ra quá nhiều", "Uống gì khi phân ra quá nhiều. " + GRAPHIC),
    "<p>Pha oresol <b>đúng lượng nước ghi trên gói</b>, không pha đặc hoặc loãng hơn, không chia nhỏ gói. Dùng trong 24 giờ sau khi pha. "
    "Trong lúc chờ khám, tạm giảm nước lọc, trà, cà phê, nước ngọt. Đừng nhịn uống hoàn toàn.</p>",
    box("danger", "Ai dễ mất nước nặng?",
        "<p>Người đang uống <strong>thuốc huyết áp nhóm ức chế men chuyển, chẹn thụ thể angiotensin</strong> (tên thường tận cùng là “-pril”, “-sartan”) hoặc <strong>thuốc lợi tiểu</strong>. "
        "Trong nghiên cứu trên 3.252 người ở Thụy Điển, 12,9% người dùng các thuốc này từ trước mổ phải nhập viện lại vì mất nước trong 90 ngày, so với 4,7% ở người không dùng. "
        "Hãy hỏi bác sĩ <strong>trước khi ra viện</strong>: nếu phân ra nhiều thì tạm ngưng thuốc nào? Không tự ngưng khi đang khỏe.</p>"
        "<p>Người cao tuổi, bệnh thận, đái tháo đường, đang hóa trị, đã cắt bớt ruột non cũng cần theo dõi sát hơn.</p>"),
    "<p><b>Đang hóa trị?</b> Bộ Y tế hướng dẫn so sánh lượng phân mỗi ngày với <b>trước khi bắt đầu hóa trị</b> để phát hiện tiêu chảy, và bù bằng oresol hoặc nước cháo muối. "
    "Vì vậy, hãy ghi lại lượng phân của mình trước khi truyền thuốc.</p>",
    "<p>Mang hậu môn nhân tạo hồi tràng lâu ngày, nên thử máu kiểm tra chức năng thận, điện giải; và <b>vitamin B12, công thức máu mỗi năm</b>, nhất là khi đã cắt đoạn cuối ruột non.</p>",

    # 7
    h2(7, "thuoc", "Thuốc: những điều dễ bỏ sót"),
    "<p>Thuốc uống đi qua ruột ngắn hơn nên có thể chưa kịp tan. Trong một khảo sát ở Đức, 22% người mang hậu môn nhân tạo từng thấy viên thuốc còn nguyên trong túi, và hơn 60% chưa từng được dặn về việc này.</p>",
    table(["Tình huống", "Nên làm"], [
        ["<b>Thấy viên thuốc nguyên trong túi</b>", "Chụp ảnh, ghi tên thuốc, báo bác sĩ hoặc dược sĩ. Không tự uống bù"],
        ["<b>Viên phóng thích kéo dài</b> (tên hay có chữ XR, SR, ER, MR, retard) và <b>viên bao tan trong ruột</b>", "Có thể tác dụng kém ở người có hồi tràng ra da. Hỏi đổi sang dạng tan nhanh hoặc dạng nước. <b>Không nghiền, không bẻ</b> hai loại này"],
        ["<b>Thuốc cầm tiêu chảy</b> loperamide", "Chỉ dùng khi bác sĩ kê, sau khi đã loại trừ nhiễm trùng và tắc ruột. Thường uống trước bữa ăn 30–60 phút"],
        ["<b>Thuốc có thể làm phân ra nhiều hơn</b>: nhuận tràng, metformin, metoclopramide, một số kháng sinh, thuốc có magiê", "Báo bác sĩ nếu phân loãng sau khi mới dùng. Không tự bỏ thuốc đái tháo đường"],
        ["<b>Thuốc giảm đau kháng viêm</b> (ibuprofen, diclofenac…)", "Tránh khi phân ra nhiều hoặc đang thiếu nước vì dễ hại thận"],
        ["<b>Thuốc tránh thai uống</b>", "Có thể hấp thu kém khi có hồi tràng ra da. Hỏi bác sĩ về cách ngừa thai khác"],
        ["<b>Thuốc xổ trước nội soi</b>", "Nói rõ mình có hồi tràng hoặc đại tràng ngang ra da. Không uống theo phác đồ thông thường"],
    ]),
    "<p>Mỗi lần khám hoặc mua thuốc, hãy nói câu này trước tiên: “<b>Tôi có hậu môn nhân tạo ở hồi tràng</b>” hoặc “<b>ở đại tràng</b>”.</p>",

    # 8
    h2(8, "bien-chung", "Nhận biết biến chứng"),
    "<p>Biến chứng không hiếm: tùy nghiên cứu, khoảng <b>20–70%</b> người mang hậu môn nhân tạo gặp ít nhất một biến chứng. Phần lớn nhẹ và xử trí được nếu phát hiện sớm. "
    "Nguy cơ cao hơn khi mổ cấp cứu, trên 60 tuổi, béo phì, đái tháo đường, hút thuốc, dùng corticoid, suy dinh dưỡng.</p>",
    fig("hmnt-bien-chung.svg", "Tám biến chứng nhìn thấy được của hậu môn nhân tạo: hoại tử, tách mép, áp xe, rát da, tụt, sa ruột, thoát vị, hẹp", "Tám biến chứng có thể nhìn thấy. " + GRAPHIC),
    h3("bien-chung-som", "Biến chứng sớm: trong khoảng 30 ngày đầu"),
    table(["Biến chứng và dấu hiệu", "Xử trí"], [
        ["<b>Hoại tử</b> (thiếu máu nuôi)<br>Mất màu hồng bóng, nhợt, có chấm đen, rồi tím đen. Hay xuất hiện trong 24 giờ đầu đến vài ngày đầu", "<b>Cấp cứu.</b> Bộ Y tế: phải phát hiện sớm và mổ làm lại"],
        ["<b>Nhiễm khuẩn, áp xe</b><br>Ngày thứ 5–6: da đỏ, sưng, đau, sốt 38–38,5°C", "<b>Khám trong ngày</b> để dẫn lưu mủ"],
        ["<b>Rò phân ra da</b><br>1–2 tuần sau mổ, áp xe vỡ thành lỗ rò cạnh miệng", "<b>Khám trong ngày.</b> Có thể cần rạch rộng hoặc làm lại"],
        ["<b>Tách mép</b> giữa miệng và da<br>Khe hở quanh miệng, thường trong 1–3 tuần", "<b>Khám trong ngày.</b> Đa số lành bằng chăm sóc vết thương, đế phủ kín khe hở"],
        ["<b>Tụt</b><br>Miệng thấp dưới mặt da từ 0,5 cm trở lên, rò liên tục", "<b>Khám trong ngày.</b> Có thể dùng đế lồi và đai; mổ lại khi hẹp, hoại tử hoặc tụt sâu vào bụng"],
        ["<b>Tắc ruột sớm</b><br>2–3 tuần sau mổ, khi hậu môn nhân tạo đã hoạt động tốt: đau quặn, nôn, chướng, không ra phân và hơi", "<b>Cấp cứu</b>"],
        ["<b>Phân ra quá nhiều, mất nước</b><br>Hồi tràng ra trên 1.500 ml trong 24 giờ, khát, tiểu ít", "<b>Khám trong ngày</b>"],
    ]),
    h3("thoat-vi", "Thoát vị quanh miệng"),
    "<p>Ruột đẩy ra dưới da, làm bụng phồng quanh miệng khi đứng hoặc ho. Đây là biến chứng muộn hay gặp nhất: khoảng <b>30% sau 1 năm, 40% sau 2 năm</b> và tăng dần theo thời gian. "
    "Phần lớn chỉ thấy cộm, khó dán túi và <b>không cần mổ</b>.</p>",
    ul([
        "<b>Giảm nguy cơ</b>: giữ cân nặng, bỏ thuốc lá, chữa ho và táo bón, không mang vác nặng, tập cơ bụng nhẹ (phần 10).",
        "<b>Đai hoặc quần nâng bụng</b> giúp dễ chịu và gọn hơn. Bằng chứng về việc phòng thoát vị còn yếu. Đeo khi đang nằm, sau khi nằm nghỉ vài phút cho khối phồng xẹp; chọn loại không khoét lỗ.",
        "<b>Mổ</b> khi đau nhiều, tắc ruột tái diễn hoặc không thể dán túi. Thoát vị có thể tái phát sau mổ.",
        "<b>Lưới dự phòng đặt ngay lúc mổ</b>: Hội Thoát vị châu Âu (2023) khuyến cáo mạnh cho người có nguy cơ cao, và khuyến cáo có điều kiện cho người làm hậu môn nhân tạo đại tràng đầu tận còn sống lâu dài. Hãy hỏi bác sĩ phẫu thuật nếu bạn sắp mổ.",
    ]),
    h3("sa-ruot", "Sa ruột"),
    "<p>Ruột thò dài ra ngoài như ống tay áo lộn trái. Hay gặp nhất ở <b>đại tràng ngang kiểu quai</b> (tới 30%), ít gặp hơn ở đại tràng khác (2–10%) và hồi tràng (2–3%). Nhìn đáng sợ nhưng thường không nguy hiểm nếu <b>vẫn hồng, vẫn ra phân, không đau</b>.</p>",
    ul([
        "<b>Nằm ngửa, thả lỏng.</b> Đắp gạc lạnh, ẩm trong vài phút (bọc đá trong khăn, không để đá chạm thẳng vào ruột). Ruột bớt sưng thường tự co lại.",
        "Nếu đã được hướng dẫn, dùng khăn ẩm và lòng bàn tay ấn nhẹ, đều để đưa ruột vào. Không cố khi thấy đau.",
        "Cắt lỗ đế rộng hơn, dùng túi lớn, bôi trơn trong túi để ruột không bị cọ trầy.",
        "Đi khám trong ngày nếu mới bị lần đầu. <b>Cấp cứu nếu ruột tím sẫm, đau, không ra phân, nôn, hoặc khối sa cứng không đẩy vào được.</b>",
    ]),
    h3("hep", "Hẹp miệng"),
    "<p>Phân ra nhỏ như sợi, đau khi ra phân, hơi kêu to, táo bón rồi ra ồ ạt. Bộ Y tế nêu cách xử trí là <b>nong</b>, không được thì mổ làm lại. "
    "Việc nong bằng ngón tay hoặc que phải do bác sĩ chỉ định và hướng dẫn, vì nong có thể làm xơ sẹo và hẹp nặng hơn. Trong lúc chờ khám, ăn mềm và uống đủ nước. Không ra phân là phải đi cấp cứu.</p>",
    h3("chay-mau", "Chảy máu"),
    ul([
        "<b>Rớm máu khi lau</b>: ấn nhẹ khăn ẩm sạch, thường tự hết.",
        "<b>Chảy thành dòng từ mép miệng</b>: ấn gạc sạch liên tục 10 phút, không mở ra xem. Không cầm thì đi cấp cứu.",
        "<b>Máu từ trong lòng ruột, máu lẫn phân, phân đen</b>: đi khám trong ngày; ra nhiều, chóng mặt thì gọi 115.",
        "<b>Người xơ gan</b> có thể chảy máu nhiều do giãn tĩnh mạch quanh miệng: cần cấp cứu dù đã tạm cầm, vì dễ chảy lại.",
        "Đang uống thuốc chống đông, chống kết tập tiểu cầu: báo bác sĩ, không tự ngưng thuốc.",
    ]),

    # 9
    h2(9, "khi-nao-di-kham", "Khi nào hẹn khám, khi nào cấp cứu?"),
    fig("hmnt-khi-nao.svg", "Ba mức xử trí khi có hậu môn nhân tạo: hẹn khám trong tuần, đi khám trong ngày, cấp cứu ngay", "Ba mức xử trí. " + GRAPHIC),
    box("danger", "Gọi 115 hoặc đến bệnh viện ngay",
        ul([
            "Miệng tím sậm, xanh hoặc đen.",
            "Đau bụng dữ dội, nôn, bụng chướng, túi trống.",
            "Khối sa hoặc khối phồng cứng, đau, không đẩy vào được.",
            "Chảy máu nhiều hoặc ấn 10 phút không cầm.",
            "Lơ mơ, ngất, lả người, gần như không có nước tiểu.",
        ]) + f"<p>Xem thêm tại {NGUYHIEM}.</p>"),

    # 10
    h2(10, "sinh-hoat", "Sống khỏe với hậu môn nhân tạo"),
    table(["Việc", "Lời khuyên"], [
        ["<b>Tắm</b>", "Tắm vòi sen được, có túi hoặc không có túi. Nước không chảy vào ruột. Không xịt mạnh thẳng vào miệng"],
        ["<b>Bơi</b>", "Được khi vết mổ đã lành. Xả túi trước, kiểm tra mép đế; có thể dán thêm viền bảo vệ"],
        ["<b>Quần áo</b>", "Mặc bình thường. Tránh cạp quần, thắt lưng siết ngang miệng"],
        ["<b>Đi bộ, tập nhẹ</b>", "Bắt đầu 5–10 phút mỗi ngày, tăng dần đến 30–45 phút sau khoảng 6 tuần. Vận động mạnh hơn thường từ tuần 12"],
        ["<b>Mang nặng</b>", "Không mang vác nặng trong 6–8 tuần đầu. Cả năm đầu vẫn nên tránh việc quá sức vì dễ thoát vị"],
        ["<b>Đi làm</b>", "Việc nhẹ: khi đủ sức, theo hẹn của bác sĩ. Việc nặng: hỏi về đai và đổi việc tạm thời"],
        ["<b>Lái xe</b>", "Hướng dẫn của Anh: chờ khoảng 4 tuần sau mổ nội soi, 6 tuần sau mổ mở, và khi phanh gấp không đau. Dây an toàn không đè thẳng lên miệng"],
        ["<b>Đi xa</b>", "Mang gấp đôi số túi dự tính, để trong hành lý xách tay, cắt sẵn lỗ đế. Mang oresol và giấy tóm tắt bệnh"],
        ["<b>Thể thao đối kháng</b>", "Hỏi bác sĩ; cần tấm che bảo vệ vì va đập mạnh có thể làm tổn thương miệng"],
    ]),
    "<p><b>Tập cơ bụng nhẹ</b> có thể bắt đầu từ ngày thứ 3–4 sau mổ nếu bác sĩ đồng ý: nằm ngửa, gối gập, hít vào, khi thở ra hóp nhẹ rốn về phía lưng, giữ 3 giây, lặp lại vài lần. "
    "Tránh gập bụng, chống đẩy tư thế plank trong 3 tháng đầu.</p>",
    h3("chuyen-vo-chong", "Chuyện vợ chồng"),
    "<p>Hậu môn nhân tạo không cản trở quan hệ khi cơ thể đã hồi phục. Xả túi trước, dùng túi nhỏ hoặc che bằng vải, chọn tư thế không đè lên miệng. "
    "Không bao giờ đưa vật gì vào miệng ruột. Mổ hoặc xạ trị vùng chậu có thể gây rối loạn cương, khô rát, đau: <b>đây là di chứng điều trị được</b>, hãy nói với bác sĩ.</p>",
    h3("tam-ly", "Tâm lý và người chăm sóc"),
    ul([
        "Buồn, ngại, tránh nhìn miệng trong những tuần đầu là phản ứng thường gặp. Nếu kéo dài trên 2 tuần, mất ngủ, không muốn gặp ai, hãy tìm hỗ trợ tâm lý.",
        "Hãy để người bệnh <b>tự làm từng bước</b> ngay khi có thể: xả túi trước, rồi rửa, rồi thay. Tự làm được là cách lấy lại tự tin nhanh nhất.",
        "Người nhà nên học cùng, nhất là khi người bệnh run tay, mắt kém, hay quên. Dán bảng 6 bước ở nơi thay túi, ghi ngày thay lên lịch.",
        "Khi nhập viện vì bệnh khác, mang theo túi đang dùng và nói rõ loại hậu môn nhân tạo.",
    ]),

    # 11
    h2(11, "hau-mon-cu", "Hậu môn cũ vẫn ra nhầy và việc thụt rửa"),
    h3("ra-nhay", "Vì sao vẫn mót đi ngoài?"),
    "<p>Nếu còn trực tràng, đoạn ruột “nghỉ” vẫn tiết chất nhầy. Bạn có thể ra nhầy trong hoặc vàng, đôi khi lẫn chút phân cũ; nhiều hay ít tùy mỗi người. Đây là bình thường. "
    "Hãy ngồi bồn cầu, rặn thật nhẹ. Nhầy khô thành cục gây tức thì hỏi bác sĩ về viên đặt. Người đã cắt trực tràng vẫn có thể có cảm giác mót “ảo”, dù không còn trực tràng.</p>",
    "<p>Đoạn ruột không có phân đi qua hay bị viêm nhẹ, đa số không gây khó chịu. <b>Đi khám khi nhầy có máu, có mủ, mùi hôi, đau vùng hậu môn hoặc sốt.</b> "
    "Người bệnh viêm ruột hoặc còn giữ trực tràng sau điều trị ung thư vẫn cần soi kiểm tra đoạn này theo hẹn.</p>",
    h3("thut-rua", "Thụt rửa: chỉ cho đại tràng xuống và sigma"),
    "<p>Bơm nước ấm qua miệng để ruột ra phân một lần theo giờ, nhờ đó giữa hai lần gần như không ra phân. Bộ Y tế cũng nhắc tới việc hướng dẫn người bệnh tự thụt tháo khi phân đùn ra không kiểm soát. Cần biết:</p>",
    ul([
        "<b>Phải được bác sĩ đồng ý và nhân viên y tế dạy trực tiếp</b> lần đầu. Hướng dẫn của Anh thường bắt đầu từ khoảng 3 tháng sau mổ.",
        "Dùng <b>đầu nón mềm</b>, không dùng ống cứng vì có thể thủng ruột. Mỗi lần 500–1.500 ml nước ấm, mất khoảng một giờ, mỗi 1–2 ngày.",
        "<b>Không làm</b> khi có hồi tràng hoặc đại tràng ngang ra da, thoát vị, sa, hẹp, viêm ruột đang hoạt động, viêm túi thừa, đang hóa trị hoặc xạ trị vùng bụng, bệnh tim hay bệnh thận chưa ổn.",
    ]),

    # 12
    h2(12, "dong-lai", "Khi nào đóng hậu môn nhân tạo tạm thời?"),
    "<p>Trong hướng dẫn của Bộ Y tế về vết thương trực tràng, thời điểm đóng là <b>khoảng 3–6 tháng sau mổ, và phải soi đại tràng trước khi đóng</b>. Với bệnh khác, bác sĩ quyết định theo ba câu hỏi: "
    "chỗ nối bên dưới đã lành chưa, bệnh chính đã điều trị xong chưa (hóa trị, xạ trị), và sức khỏe có đủ để mổ không.</p>",
    table(["Nguồn", "Cho thấy điều gì"], [
        ["<b>Bộ Y tế</b> 2016", "Đóng sau khoảng 3–6 tháng, soi đại tràng trước (phần vết thương trực tràng)"],
        ["<b>Cần Thơ</b> 2025, 31 người", "Mang hậu môn nhân tạo từ 20 ngày đến 8 tháng, trung bình 2,3 tháng. Sau đóng: nhiễm trùng vết mổ 61,3%, tắc ruột sớm 6,5%, rò chỗ nối 3,2%; kết quả khá và tốt 87,1%"],
        ["<b>Đóng sớm</b> (khoảng 1–4 tuần sau mổ)", "Gộp các thử nghiệm ngẫu nhiên (2025): biến chứng ngoại khoa nhiều hơn. Chỉ cân nhắc ở người được chọn kỹ"],
        ["<b>Để quá lâu</b>, New Zealand 2022", "Biến chứng sau đóng hồi tràng tăng theo thời gian chờ: 8% nếu trong 90 ngày, 20% nếu 3–12 tháng, 28% nếu 1–2 năm, 54% nếu trên 2 năm"],
        ["<b>Không đóng được</b>, Hà Lan 2015, Thổ Nhĩ Kỳ 2026", "Khoảng 20–26% hậu môn nhân tạo “tạm thời” cuối cùng không đóng lại"],
    ]),
    "<p>Vì vậy, đừng để hẹn đóng bị quên. Nếu đã quá 6 tháng mà chưa có kế hoạch, hãy chủ động hỏi bác sĩ.</p>",
    "<p><b>Sau khi đóng</b>, đi ngoài nhiều lần, gấp, lắt nhắt là thường gặp trong vài tháng đầu, nhất là sau mổ trực tràng thấp. Ăn ít xơ lúc đầu, giữ da hậu môn khô, tập cơ sàn chậu. "
    "Đi viện ngay nếu sốt, đau bụng tăng, nôn, bụng chướng, vết mổ chảy mủ.</p>",

    # 13
    h2(13, "tai-kham", "Lịch tái khám và so sánh với quốc tế"),
    table(["Thời điểm", "Cần làm"], [
        ["<b>7–10 ngày sau ra viện</b>", "Gọi điện hoặc nhắn hỏi nơi đã mổ: da, rò, lượng phân, uống đủ không"],
        ["<b>Trong 2 tuần đầu</b>", "Tái khám: xem miệng, vết mổ, đo lại đế. Hồi tràng: thử điện giải, chức năng thận"],
        ["<b>6 tuần</b>", "Miệng gần đạt cỡ ổn định: chọn đế lâu dài, bàn việc tập luyện, trở lại làm việc"],
        ["<b>3, 6 và 12 tháng</b>", "Kiểm tra thoát vị, sa, hẹp, da; bàn kế hoạch đóng nếu tạm thời"],
        ["<b>Mỗi năm</b>", "Khám lại hậu môn nhân tạo; hồi tràng: vitamin B12, công thức máu, thận"],
    ]),
    f"<p>Người bệnh ung thư đại trực tràng cần thêm lịch khám, thử CEA, chụp CT và nội soi: xem bài {lk(SAUMO + '#theo-doi-tai-phat', 'Sau mổ ung thư đại tràng')}. "
    f"Nội soi vẫn làm được qua hậu môn nhân tạo để tìm {lk(POLYP, 'polyp')}.</p>",
    h3("so-sanh", "Bộ Y tế và quốc tế giống, khác nhau ở đâu?"),
    table(["Vấn đề", "Bộ Y tế Việt Nam", "Quốc tế"], [
        ["<b>Tổn thương da</b>", "Do phân hoặc hồ dán: thay dụng cụ, vệ sinh sạch quanh miệng", "Thêm: đo lại, lỗ đế rộng hơn 1–2 mm, bột và màng bảo vệ, tái khám đều"],
        ["<b>Hoại tử</b>", "Phát hiện sớm qua đổi màu, mổ làm lại", "Giống nhau. Nếu chỉ hoại tử nông trên mặt da, có thể theo dõi sát"],
        ["<b>Tụt, hẹp</b>", "Hẹp: nong, không được thì làm lại", "Tụt: thử đế lồi và đai trước. Nong chỉ khi bác sĩ chỉ định"],
        ["<b>Sa</b>", "Vĩnh viễn: cắt bỏ, làm lại. Tạm thời: xử trí cùng lúc mổ bệnh chính", "Thử đẩy vào, túi lớn, đai trước; mổ khi nghẹt hoặc ảnh hưởng nhiều"],
        ["<b>Thoát vị</b>", "Mổ lại, khâu hẹp thành bụng", "Phần lớn theo dõi, đai nâng; mổ khi có triệu chứng"],
        ["<b>Phân lỏng, hóa trị</b>", "So lượng phân với trước điều trị; oresol, nước cháo muối", "Thêm: mốc 1.200–1.500 ml, hạn chế nước lọc, xem lại thuốc"],
        ["<b>Đóng lại</b>", "Khoảng 3–6 tháng, soi đại tràng trước", "Thực tế trung vị khoảng 6 tháng; tránh để kéo dài vì biến chứng sau đóng tăng theo thời gian"],
    ]),
    "<p>Điểm chung quan trọng nhất: <b>đánh dấu vị trí và hướng dẫn chăm sóc từ trước mổ</b>. Người được học trước mổ có tỉ lệ biến chứng da thấp hơn, 9,5% so với 19,4%. "
    "Nếu bạn sắp mổ, hãy xin được đánh dấu vị trí ở cả ba tư thế nằm, ngồi, đứng.</p>",
])
F = [
    ("Hậu môn nhân tạo có đau không?", "Bản thân niêm mạc ruột không đau khi chạm vào. Đau thường đến từ vết mổ, da bị rát hoặc từ trong bụng. Đau mới, đau tăng dần hoặc đau kèm nôn cần được khám sớm."),
    ("Bao lâu thay túi hậu môn nhân tạo một lần?", "Đế thường thay mỗi 3–4 ngày, không quá 7 ngày. Túi kín thay 1–2 lần mỗi ngày. Dù mới dán, hãy thay ngay khi rò, ngứa hoặc rát. Túi xả đáy cần xả khi đầy 1/3 đến 1/2."),
    ("Có tắm được không, có cần che lại không?", "Tắm vòi sen được, có túi hoặc không có túi đều được, nước không chảy vào ruột. Sau khi tắm, lau khô mép đế. Nên tháo túi để tắm vào lúc ruột ít hoạt động, thường là sáng sớm trước khi ăn."),
    ("Hậu môn nhân tạo ra phân lỏng nhiều có nên uống thật nhiều nước lọc?", "Không nên, nếu đó là hồi tràng ra da. Uống quá nhiều nước lọc làm ruột mất thêm muối và phân ra nhiều hơn. Hãy uống oresol pha đúng cách từng ngụm và đi khám trong ngày nếu ra trên 1.500 ml trong 24 giờ, khát, tiểu ít hoặc chóng mặt."),
    ("Không thấy phân ra túi bao lâu thì đáng lo?", "Với hồi tràng: 4–6 giờ không ra gì kèm đau quặn hoặc buồn nôn là phải đi cấp cứu. Với đại tràng: có thể cả ngày mới ra một lần. Nếu quá 24 giờ so với nếp thường ngày kèm đau bụng hoặc nôn, đi viện ngay."),
    ("Bụng phồng quanh hậu môn nhân tạo có phải mổ không?", "Đó thường là thoát vị, phần lớn không cần mổ. Bạn nên khám trong tuần để được đo lại đế và chọn đai. Đi cấp cứu nếu khối phồng cứng, đau, không xẹp khi nằm, kèm nôn hoặc không ra phân."),
    ("Hậu môn nhân tạo tạm thời bao lâu thì đóng được?", "Bộ Y tế nêu khoảng 3–6 tháng, sau khi đã soi đại tràng. Thời gian thật tùy chỗ nối, việc hóa trị và sức khỏe. Khoảng 1 trong 4 đến 5 người cuối cùng không đóng lại được, nên hãy hỏi kế hoạch ngay từ đầu."),
    ("Mang hậu môn nhân tạo vĩnh viễn có sống bình thường được không?", "Được. Hầu hết mọi người trở lại ăn uống, đi làm, đi chơi, bơi, sinh hoạt vợ chồng. Cần giữ cân nặng, tránh mang vác quá sức và khám lại hậu môn nhân tạo mỗi năm."),
]


def build():
    x = art(SLUG, "Hậu môn nhân tạo: cách chăm sóc, theo dõi và nhận biết biến chứng", CAT, B,
            ["Miệng hậu môn nhân tạo khỏe có màu hồng đến đỏ, ẩm, không đau; tím hoặc đen là cấp cứu.",
             "Xả túi khi đầy 1/3 đến 1/2, thay đế mỗi 3–4 ngày, cắt lỗ đế rộng hơn miệng 1–2 mm.",
             "Hồi tràng ra da dễ mất nước: trên 1.500 ml trong 24 giờ, khát, tiểu ít thì đi khám trong ngày.",
             "Phân ra nhiều: uống oresol pha đúng cách, không chỉ uống nước lọc.",
             "Hồi tràng không ra gì 4–6 giờ kèm đau quặn, buồn nôn: đi cấp cứu, không uống thuốc nhuận tràng.",
             "Thoát vị quanh miệng rất hay gặp, phần lớn không cần mổ; giữ cân nặng và tránh mang nặng.",
             "Loại tạm thời thường đóng sau khoảng 3–6 tháng, cần soi đại tràng trước; đừng để quên hẹn."],
            F, [R_4491, R_BYT, R_BYTDD, R_CT, R_ASCN, R_NZ, R_UILE, R_UCOL, R_UNEW, R_UBLOCK, R_UEAT, R_CAN, R_NIDDK, R_RUH, R_RUHN, R_MISSTO, R_EHS, R_OSTOMY, R_CSITE,
                R_TSU, R_BABA, R_HARB, R_CARR, R_HOEG, R_VOGEL, R_LAMOT, R_SAND, R_WANG, R_MIG, R_MAGEE, R_BERG, R_REMA, R_FENG, R_QIN, R_ZENG, R_SHIRA, R_POLI, R_LEBL,
                R_LOHN, R_LARS, R_SHI, R_IRRI, R_DALB, R_PA, R_SEX, R_BODY, R_CHAN, R_TURN, R_SIER, R_CIVIL],
            ("hmnt-cac-loai.svg", "Bốn vị trí hậu môn nhân tạo: hồi tràng, đại tràng ngang, đại tràng xuống, đại tràng sigma và đặc điểm phân của mỗi loại", "Bốn vị trí hậu môn nhân tạo thường gặp. " + GRAPHIC),
            "Hậu môn nhân tạo: chăm sóc, theo dõi, nhận biết biến chứng",
            "Cách thay túi, chăm sóc da, ăn uống khi có hậu môn nhân tạo hồi tràng, đại tràng; dấu hiệu biến chứng, khi nào đi cấp cứu và khi nào đóng lại.",
            "Hướng dẫn từng bước cho người bệnh và gia đình: thay túi, giữ da, ăn uống, phòng mất nước, nhận ra biến chứng và biết khi nào phải đi viện.")
    x["published"] = f"{DAY} 06:00"  # không đặt giờ ở tương lai: WordPress sẽ hẹn giờ thay vì đăng
    x["modified"] = f"{DAY} 06:10"
    x["tags"] = ["Hậu môn nhân tạo", "Hồi tràng ra da", "Chăm sóc sau mổ", "Thoát vị cạnh hậu môn nhân tạo", "Ung thư đại trực tràng"]
    x["focus_keyword"] = "hậu môn nhân tạo"
    return [x]
