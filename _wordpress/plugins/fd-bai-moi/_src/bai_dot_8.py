"""Đợt bài 8 (31/12/2026): chuyên đề "Hậu môn nhân tạo", 7 bài cho người lớn và gia đình.

Tệp này giữ tài liệu tham khảo dùng chung và bài 1 (tổng quan). Bài 2 đến 7 nằm trong bai_dot_9.py.
Phải khớp với mục hậu môn nhân tạo trong bài "Sau mổ ung thư đại tràng" (bai_dot_4, bài 5, đã đăng, không sửa).
Nguyên tắc: văn bản Bộ Y tế làm khung, sau đó so sánh với quốc tế.
Đọc trực tiếp toàn văn: QĐ 4491/QĐ-BYT 2016 (làm và đóng hậu môn nhân tạo), QĐ 3338/QĐ-BYT 2013, quy trình Ung bướu (chăm sóc người có hậu môn nhân tạo đang hóa trị), QĐ 1768/QĐ-BYT 2026 (dinh dưỡng);
  Cần Thơ 2025 và 2023, Chợ Rẫy 2025, Nhân dân Gia Định 2026;
  ASCN (Anh) 2016, NZNOCSTN (New Zealand), UOAA (Hoa Kỳ) 2020-2024, Ostomy Canada, NIDDK (Hoa Kỳ), RUH Bath (Anh) 2024, NICE NG151;
  Canada 2022 (đánh dấu vị trí), MANUEL 2021 (rối loạn đại tiện), ASCRS/SAGES 2022 (hồi phục sớm), MISSTO-WSES 2023, EHS 2023 và các bài truy cập mở được trích dẫn.
Đọc qua tóm tắt: ASCRS 2022 (phẫu thuật mở thông ruột). RNAO, WOCN, WCET chỉ biết qua các bài tổng hợp chứng cứ (Feng, Qin, Zeng, Zhong, Liu 2025-2026), không trích dẫn trực tiếp.
Các điểm cần bác sĩ xác nhận nằm trong _project/PHIEU_NGUON_HAU_MON_NHAN_TAO.md. Mọi DOI đã đối chiếu Crossref.
"""
from bai_viet import art, fig, ul, h2, table, GRAPHIC
from bai_dot_3 import box, h3, ref
from bai_dot_4 import R_OSTOMY, R_BYT, R_BYTDD, R_NG151

DAY = "2026-12-31"
CAT = "kien-thuc-tieu-hoa"
SLUG = "cham-soc-hau-mon-nhan-tao-theo-doi-bien-chung"
SAUMO = "/kien-thuc-tieu-hoa/sau-mo-ung-thu-dai-trang-an-uong-hau-mon-nhan-tao-theo-doi/"
POLYP = "/kien-thuc-tieu-hoa/polyp-dai-trang-loai-nguy-co-sau-cat-bao-lau-noi-soi-lai/"


SERIES = "hau-mon-nhan-tao"
B2 = "thay-tui-hau-mon-nhan-tao-cham-soc-da"
B3 = "hau-mon-nhan-tao-nen-an-gi-kieng-gi"
B4 = "hoi-trang-ra-da-phong-mat-nuoc-dung-thuoc"
B5 = "bien-chung-hau-mon-nhan-tao-nhan-biet-xu-tri"
B6 = "song-voi-hau-mon-nhan-tao-van-dong-di-lam-tam-ly"
B7 = "dong-hau-mon-nhan-tao-khi-nao-chuan-bi-sau-dong"


def lk(url, text):
    return f'<a href="{url}">{text}</a>'


def bai(slug, text, neo=""):
    """Liên kết trong chuyên đề; plugin tự đổi thành chữ thường khi bài đích chưa đăng."""
    return lk(f"/{CAT}/{slug}/{neo}", text)


NGUYHIEM = lk("/dau-hieu-nguy-hiem/", "trang Dấu hiệu nguy hiểm")
JW = "J Wound Ostomy Continence Nurs."

# ---------------------------------------------------------------- tài liệu tham khảo
R_4491 = ref("Bộ Y tế. Hướng dẫn quy trình kỹ thuật Ngoại khoa, chuyên khoa Phẫu thuật Tiêu hóa, ban hành kèm theo Quyết định số 4491/QĐ-BYT ngày 19/8/2016.", url="https://kcb.vn/quy-trinh/quyet-dinh-so-4491-qd-byt-ngay-19-8-2016-ve-viec-ban-hanh-ta.html")
R_3338 = ref("Bộ Y tế. Hướng dẫn quy trình kỹ thuật khám bệnh, chữa bệnh chuyên ngành Ung bướu, ban hành kèm theo Quyết định số 3338/QĐ-BYT ngày 9/9/2013.", url="https://kcb.vn/quy-trinh/quy-trinh-ky-thuat-kham-benh-chua-benh-chuyen-nganh-ung-buou.html")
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

JM = "J Multidiscip Healthc. 2026;19"
R_CR = ref("Nguyễn Thị Ngọc Điệp, Võ Nguyên Trung, Phùng Thanh Phong. Hiệu quả của giáo dục sức khỏe bằng video cho thân nhân người bệnh có hậu môn nhân tạo tại Bệnh viện Chợ Rẫy. Tạp chí Y học Việt Nam. 2025;555(3).", url="https://vnras.com/wp-content/uploads/2026/01/vmj-pdf-34332.pdf")
R_CTKT = ref("Ngo TD, Hawks M, Nguyen TTT, et al. Self-care knowledge in patients with intestinal stomas in a selected hospital in the south of Viet Nam: A descriptive cross-sectional study. Belitung Nurs J. 2023;9(4):331–338.", doi="10.33546/bnj.2711")
R_GD = ref("Tran LH, Nguyen HV, Nguyen AT, et al. Quality of Life of Vietnamese Ostomy Patients: A Multidimensional Assessment Using the City of Hope Quality of Life-Ostomy Questionnaire (CoH-QoL-OQ). Cureus. 2026.", doi="10.7759/cureus.109936")
R_ERAS = ref("Irani JL, Hedrick TL, Miller TE, et al. Clinical Practice Guidelines for Enhanced Recovery After Colon and Rectal Surgery From the American Society of Colon and Rectal Surgeons and the Society of American Gastrointestinal and Endoscopic Surgeons. Dis Colon Rectum. 2023;66(1):15–40.", doi="10.1097/DCR.0000000000002650")
R_PREOP = ref(f"Zhong M, Shi Y, Huang L, et al. Best Evidence Summary of Preoperative Management for Patients Undergoing Intestinal Stoma Surgery. {JM}:1–14.", doi="10.2147/JMDH.S591748")
R_WEN = ref(f"Wen A, Jiao Y, Wang N, et al. Strategies for Managing Fluids and Electrolytes in High-Output Stomas: A Systematic Review and Evidence Summary. {JM}:1–15.", doi="10.2147/JMDH.S564953")
R_SOLI = ref("Solitano V, Vuyyuru SK, Yuan Y, et al. Management of complications in patients with an ileostomy: an umbrella review of systematic reviews for the EndOTrial Consortium. Int J Colorectal Dis. 2024;39(1):147.", doi="10.1007/s00384-024-04714-8")
R_NMA = ref("Martín-Arévalo J, López-Callejon VA, Moro-Valdezate D, et al. Comparing the effectiveness of prophylactic strategies for parastomal hernia prevention: a network meta-analysis. Tech Coloproctol. 2025;29(1):169.", doi="10.1007/s10151-025-03211-6")
R_NONOP = ref("Malaibari Z, Christoffersen MW, Krogsgaard M, et al. Non-Operative Considerations in Relation to Parastomal Hernia. J Abdom Wall Surg. 2025;4:15473.", doi="10.3389/jaws.2025.15473")
R_HALT = ref("Munro J, Goodman W, Oliphant R, et al. Hernia Active Living Trial (HALT): a feasibility study of a physical activity intervention for people with a bowel stoma who have a parastomal hernia/bulge. Pilot Feasibility Stud. 2023;9(1):111.", doi="10.1186/s40814-023-01329-8")
R_CARE = ref("Liu Y, Zhang Y, Li A, et al. Optimization strategies for care-giving behaviors of family caregivers for patients with enterostomy: An evidence summary. PLoS One. 2026;21(9):e0356569.", doi="10.1371/journal.pone.0356569")
R_STIG = ref("Dong J, Cheng H, Jiao X, et al. Best evidence summary of screening and management of stigma in patients with colorectal cancer and stomas. Front Oncol. 2026;16:1841569.", doi="10.3389/fonc.2026.1841569")
R_WORK = ref("Liu J, Ye H, Tian J, et al. Construction and validation of a predictive model for the return to work of patients with permanent colorectal stoma: a cross-sectional study. BMC Gastroenterol. 2024;24(1):352.", doi="10.1186/s12876-024-03437-y")
R_MANUEL = ref("Christensen P, Baeten CIM, Espín-Basany E, et al. Management guidelines for low anterior resection syndrome – the MANUEL project. Colorectal Dis. 2021;23(2):461–475.", doi="10.1111/codi.15517")
R_LARSU = ref("Liu T, Jiao X, Hu C, et al. Therapeutic strategies for low anterior resection syndrome: an umbrella review of systematic reviews. Int J Colorectal Dis. 2025;40(1):171.", doi="10.1007/s00384-025-04965-z")
R_VERK = ref("Verkuijl SJ, Jonker JE, Furnée EJB, et al. The Effect of a Temporary Stoma on Long-term Functional Outcomes Following Surgery for Rectal Cancer. Dis Colon Rectum. 2024;67(2):291–301.", doi="10.1097/DCR.0000000000003009")
R_RIZZO = ref("Rizzo G, Ferrara F, Parini D, et al. Timing and morbidity of loop ileostomy closure after rectal cancer resection: a prospective observational multicentre snapshot study from Multidisciplinary Italian Study group for STOmas (MISSTO). Int J Colorectal Dis. 2025;40(1):43.", doi="10.1007/s00384-025-04827-8")
R_TAN = ref("Tan YS, Fujino S, Chan MEH, et al. Delayed Loop Ileostomy Reversal Increases the Risk of Colitis and Clostridium difficile Infection. ANZ J Surg. 2026;96(9):2658–2664.", doi="10.1111/ans.70838")
R_OSUL = ref("O’Sullivan NJ, Temperley HC, Nugent TS, et al. Early vs. standard reversal ileostomy: a systematic review and meta-analysis. Tech Coloproctol. 2022;26(11):851–862.", doi="10.1007/s10151-022-02629-6")


# ================================================================ NỘI DUNG BÀI 1
B = "".join([
    "<p>Hậu môn nhân tạo là một đoạn ruột được bác sĩ đưa ra da bụng để phân thoát vào túi. "
    "Những ngày đầu, nhiều người bệnh và gia đình lo sợ: miệng ruột đỏ ướt như vậy có sao không, thay túi thế nào, ăn gì, bao lâu thì đóng lại được?</p>",
    "<p>Đây là bài mở đầu của chuyên đề, dành cho <b>mọi loại hậu môn nhân tạo tiêu hóa ở người lớn</b>. Bài giúp bạn biết mình mang loại nào, thế nào là bình thường, mỗi ngày cần làm gì và mốc nào phải đi viện. "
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
    h3("chuyen-de", "Tìm nhanh trong chuyên đề"),
    table(["Bạn đang cần", "Đọc bài"], [
        ["Thay túi, chọn túi, túi bị rò, da rát", bai(B2, "Thay túi và chăm sóc da")],
        ["Nên ăn gì, kiêng gì, táo bón, đầy hơi, nghẹt thức ăn", bai(B3, "Ăn uống khi có hậu môn nhân tạo")],
        ["Hồi tràng ra da: phân ra nhiều, mất nước, dùng thuốc", bai(B4, "Hồi tràng ra da: phòng mất nước và dùng thuốc")],
        ["Miệng đổi màu, sa, tụt, thoát vị, hẹp, chảy máu", bai(B5, "Biến chứng: nhận biết và xử trí")],
        ["Vận động, đi làm, đi xa, chuyện vợ chồng, tâm lý, người chăm sóc", bai(B6, "Sống với hậu môn nhân tạo")],
        ["Khi nào đóng lại, chuẩn bị gì, đi ngoài sau đóng", bai(B7, "Đóng hậu môn nhân tạo")],
    ]),
    h3("dua-tren", "Chuyên đề dựa trên những hướng dẫn nào?"),
    table(["Nguồn", "Dùng cho phần nào"], [
        ["<b>Bộ Y tế</b>: Quyết định 3338 (2013), 4491 (2016), 2549 (2018), 1768 (2026)", "Khi nào làm và đóng hậu môn nhân tạo, biến chứng sớm và muộn, ăn uống, theo dõi khi hóa trị"],
        ["<b>Anh, New Zealand</b>: hướng dẫn quốc gia của điều dưỡng chuyên về hậu môn nhân tạo; NICE (Anh)", "Thay túi, chăm sóc da, phân ra quá nhiều, thoát vị, sa, hẹp, táo bón, thụt rửa"],
        ["<b>Hoa Kỳ, Canada</b>: UOAA, NIDDK, Ostomy Canada; tuyên bố đánh dấu vị trí của Canada (2022)", "Trước mổ, sinh hoạt hằng ngày, ăn uống, nghẹt thức ăn, dấu hiệu phải gọi bác sĩ"],
        ["<b>Hội phẫu thuật</b>: ASCRS và ASCRS/SAGES 2022 (Hoa Kỳ), MISSTO–WSES 2023 (Ý và quốc tế), EHS 2023, dự án MANUEL 2021 (châu Âu)", "Điều trị biến chứng, phòng thoát vị, phòng mất nước, rối loạn đi ngoài sau đóng"],
        ["<b>Nghiên cứu ở Việt Nam</b>: Cần Thơ (2023, 2025), Chợ Rẫy (2025), Nhân dân Gia Định (2026)", "Kết quả đóng, kiến thức tự chăm sóc, vai trò người nhà, chất lượng sống"],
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
        "<b>Dự kiến tạm thời</b>: để chỗ nối ruột bên dưới lành, hoặc sau mổ cấp cứu. <b>Vĩnh viễn</b>: khi không thể nối lại, ví dụ đã cắt bỏ trực tràng và hậu môn.",
        "<b>Mở bàng quang ra da</b> (túi chứa nước tiểu) là loại khác, có cách chăm sóc riêng, không thuộc chuyên đề này.",
    ]),

    # 2
    h2(2, "truoc-mo", "Nếu bạn sắp mổ: ba việc nên làm trước"),
    "<p>Các hướng dẫn quốc tế thống nhất: phần chuẩn bị trước mổ quyết định rất nhiều đến việc sau này túi có hay rò, da có hay rát hay không.</p>",
    h3("danh-dau", "1. Xin được đánh dấu vị trí"),
    fig("hmnt-danh-dau.svg", "Đánh dấu vị trí hậu môn nhân tạo trước mổ: chọn chỗ phẳng, nhìn thấy được, tránh sẹo, nếp gấp, rốn, xương và cạp quần", "Chọn vị trí trước khi mổ. " + GRAPHIC),
    ul([
        "Hội Phẫu thuật đại trực tràng Canada và điều dưỡng chuyên khoa (2022) đề nghị đánh dấu cho <b>mọi ca mổ có chuẩn bị</b>, và cố gắng làm cả khi mổ cấp cứu.",
        "Người đánh dấu xem bụng bạn khi <b>nằm, ngồi, đứng và cúi</b>. Chỗ tốt là chỗ phẳng, <b>bạn tự nhìn thấy</b>, xa sẹo, nếp gấp, rốn, xương và ngang thắt lưng.",
        "Hãy nói trước: bạn hay mặc cạp quần ở đâu, thuận tay nào, có ngồi xe lăn không, công việc có phải cúi nhiều không.",
    ]),
    h3("hoc-truoc", "2. Học cách chăm sóc từ trước, cùng một người nhà"),
    "<p>Xin xem túi thật, tập mở, đóng và cắt đế. Gộp hai nghiên cứu, người được hướng dẫn trước mổ có tỉ lệ biến chứng da <b>9,5%</b>, so với <b>19,4%</b> ở người không được hướng dẫn.</p>",
    h3("chuan-bi-co-the", "3. Chuẩn bị cơ thể và câu hỏi"),
    ul([
        "Bỏ thuốc lá, ăn đủ đạm, đi bộ mỗi ngày nếu sức khỏe cho phép. Người thừa cân nên hỏi cách giảm cân an toàn, nếu còn thời gian.",
        "Đưa danh sách thuốc đang uống, nhất là <b>thuốc huyết áp, lợi tiểu, đái tháo đường, chống đông</b>.",
        f"Hỏi rõ “tạm thời” nghĩa là gì. Qua nhiều nghiên cứu, khoảng 16–26% hậu môn nhân tạo dự kiến tạm thời cuối cùng không đóng lại. Xem bài {bai(B7, 'Đóng hậu môn nhân tạo')}.",
    ]),

    # 3
    h2(3, "ngay-dau", "Những ngày đầu và trước khi ra viện"),
    ul([
        "<b>Miệng sưng, đỏ, ướt</b> là bình thường. Nó nhỏ dần trong khoảng 6 tuần.",
        "<b>Ruột thường bắt đầu hoạt động trong vài ngày đầu.</b> Hồi tràng lúc đầu có thể ra tới 1.200 ml phân lỏng mỗi ngày, rồi giảm và sệt dần.",
        "<b>Nhiều hơi và tiếng kêu</b> cũng thường gặp trong giai đoạn này.",
    ]),
    box("info", "Trước khi ra viện, bạn hoặc người nhà nên làm được những việc này",
        ul([
            "Tự xả túi và tự thay túi ít nhất một lần, có nhân viên y tế đứng cạnh.",
            "Biết mình mang loại nào, kiểu nào, dự kiến tạm thời hay vĩnh viễn; ruột non có bị cắt bớt không.",
            "Biết đo lượng phân nếu có hồi tràng ra da, và mốc nào phải gọi bác sĩ.",
            "Biết thuốc nào cần đổi loại hoặc tạm ngưng khi phân ra nhiều.",
            "Có đủ túi dùng cho đến lần khám đầu, biết nơi mua thêm.",
            "Có số điện thoại để hỏi, ngày tái khám và giấy hướng dẫn thay túi.",
        ])),
    "<p>Đừng ngại xin tập lại. Tại Bệnh viện Đại học Y Dược Cần Thơ (74 người bệnh, 2021–2022), chỉ 31,1% có kiến thức tốt về nhận biết và xử trí biến chứng. "
    "Tại Bệnh viện Chợ Rẫy (2025), sau khi xem video hướng dẫn, tỉ lệ thân nhân có kiến thức tốt tăng từ 1,5% lên 85,1%. Học bài bản có ích rõ rệt.</p>",

    # 4
    h2(4, "binh-thuong", "Thế nào là bình thường?"),
    table(["Bình thường", "Cần báo bác sĩ"], [
        ["<b>Màu</b><br>Hồng đến đỏ, bóng, ẩm, giống niêm mạc trong miệng", "Nhợt, nâu, tím, xanh, đen"],
        ["<b>Kích thước</b><br>Sưng sau mổ, nhỏ dần trong khoảng 6 tuần", "Đột ngột sưng to, dài ra hoặc tụt vào"],
        ["<b>Cảm giác</b><br>Chạm vào không đau, vì niêm mạc ruột không có cảm giác đau như da", "Đau ở miệng, đau quanh miệng hoặc đau bụng"],
        ["<b>Máu</b><br>Rớm vài chấm khi lau, tự hết", "Chảy thành dòng, có máu lẫn trong phân, hoặc chảy máu lặp lại"],
        ["<b>Da xung quanh</b><br>Giống da ở phần bụng bên kia", "Đỏ, ngứa, rỉ nước, nổi mụn, loét"],
        ["<b>Hơi, tiếng kêu</b><br>Nhiều trong những tuần đầu, không điều khiển được", "Kêu to kèm phân nhỏ dần, bụng căng"],
    ]),
    h3("ra-nhay", "Hậu môn cũ vẫn ra nhầy, vẫn mót đi ngoài"),
    "<p>Nếu còn trực tràng, đoạn ruột “nghỉ” vẫn tiết chất nhầy. Bạn có thể ra nhầy trong hoặc vàng, đôi khi lẫn chút phân cũ; nhiều hay ít tùy mỗi người. Đây là bình thường. "
    "Hãy ngồi bồn cầu, rặn thật nhẹ. Nhầy khô thành cục gây tức thì hỏi bác sĩ về viên đặt. Người đã cắt trực tràng vẫn có thể có cảm giác mót “ảo”, dù không còn trực tràng.</p>",
    "<p>Đoạn ruột không có phân đi qua hay bị viêm nhẹ, đa số không gây khó chịu. <b>Đi khám khi nhầy có máu, có mủ, mùi hôi, đau vùng hậu môn hoặc sốt.</b> "
    "Người bệnh viêm ruột hoặc còn giữ trực tràng sau điều trị ung thư vẫn cần soi kiểm tra đoạn này theo hẹn.</p>",

    # 5
    h2(5, "viec-moi-ngay", "Mỗi ngày cần làm gì?"),
    h3("bang-kiem", "Bảng kiểm mỗi ngày"),
    ul([
        "<b>Nhìn màu miệng</b> qua túi trong hoặc khi thay túi.",
        "<b>Nhìn mép đế</b>: có bong, có phân luồn bên dưới không?",
        "<b>Đếm số lần xả túi</b> và độ đặc của phân. Với hồi tràng, những tuần đầu nên đo lượng phân mỗi ngày theo lời dặn của bác sĩ.",
        "<b>Nhìn màu nước tiểu</b>: vàng nhạt là đủ nước.",
        "<b>Sờ bụng</b>: có chỗ phồng mới quanh miệng khi đứng hoặc ho không?",
        "<b>Mỗi lần thay túi</b>: nhìn da, đo lại miệng. Chụp ảnh bằng điện thoại để so sánh và đưa bác sĩ xem.",
    ]),
    h3("nam-nhom", "Năm nhóm việc chính"),
    table(["Nhóm việc", "Ý chính"], [
        [f"<b>{bai(B2, 'Túi và da')}</b>", "Rửa bằng nước ấm, lau thật khô, cắt lỗ đế rộng hơn miệng 1–2 mm. Rò là thay, không dán băng dính chồng lên"],
        [f"<b>{bai(B3, 'Ăn uống')}</b>", "4–6 tuần đầu ăn mềm, ít xơ, chia bữa nhỏ, nhai kỹ. Sau đó thêm lại từng món"],
        [f"<b>{bai(B4, 'Nước và thuốc')}</b>", "Hồi tràng: đo phân, dùng oresol khi phân ra nhiều, hỏi về thuốc huyết áp, lợi tiểu và viên phóng thích kéo dài"],
        [f"<b>{bai(B6, 'Vận động')}</b>", "Đi bộ từ 5–10 phút mỗi ngày, tập cơ bụng nhẹ, không mang nặng trong 6–8 tuần đầu"],
        [f"<b>{bai(B6, 'Tinh thần', '#tam-ly')}</b>", "Để người bệnh tự làm từng bước. Buồn kéo dài trên 2 tuần thì tìm hỗ trợ"],
    ]),

    # 6
    h2(6, "khi-nao-di-kham", "Khi nào hẹn khám, khi nào cấp cứu?"),
    fig("hmnt-khi-nao.svg", "Ba mức xử trí khi có hậu môn nhân tạo: hẹn khám trong tuần, đi khám trong ngày, cấp cứu ngay", "Ba mức xử trí. " + GRAPHIC),
    box("danger", "Gọi 115 hoặc đến bệnh viện ngay",
        ul([
            "Miệng tím sậm, xanh hoặc đen.",
            "Đau bụng dữ dội, nôn, bụng chướng, túi trống.",
            "Khối sa hoặc khối phồng cứng, đau, không đẩy vào được.",
            "Chảy máu nhiều hoặc ấn 10 phút không cầm.",
            "Lơ mơ, ngất, lả người, gần như không có nước tiểu.",
        ]) + f"<p>Cách nhận ra từng biến chứng có trong bài {bai(B5, 'Biến chứng hậu môn nhân tạo')}. Xem thêm {NGUYHIEM}.</p>"),

    # 7
    h2(7, "tai-kham", "Lịch tái khám"),
    table(["Thời điểm", "Cần làm"], [
        ["<b>7–10 ngày sau ra viện</b>", "Gọi điện hoặc nhắn hỏi nơi đã mổ: da, rò, lượng phân, uống đủ không"],
        ["<b>Trong 2 tuần đầu</b>", "Tái khám: xem miệng, vết mổ, đo lại đế. Hồi tràng: thử điện giải, chức năng thận"],
        ["<b>6 tuần</b>", "Miệng gần đạt cỡ ổn định: chọn đế lâu dài, bàn việc tập luyện, trở lại làm việc"],
        ["<b>3, 6 và 12 tháng</b>", "Kiểm tra thoát vị, sa, hẹp, da; bàn kế hoạch đóng nếu dự kiến tạm thời"],
        ["<b>Mỗi năm</b>", "Khám lại hậu môn nhân tạo; hồi tràng: vitamin B12, công thức máu, thận"],
    ]),
    f"<p>Người bệnh ung thư đại trực tràng cần thêm lịch khám, thử CEA, chụp CT và nội soi: xem bài {lk(SAUMO + '#theo-doi-tai-phat', 'Sau mổ ung thư đại tràng')}. "
    f"Nội soi vẫn làm được qua hậu môn nhân tạo để tìm {lk(POLYP, 'polyp')}.</p>",

    # 8
    h2(8, "so-sanh", "Bộ Y tế và quốc tế giống, khác nhau ở đâu?"),
    table(["Bộ Y tế Việt Nam", "Quốc tế"], [
        ["<b>Tổn thương da</b><br>Do phân hoặc hồ dán: thay dụng cụ, vệ sinh sạch quanh miệng", "Thêm: đo lại, lỗ đế rộng hơn 1–2 mm, bột và màng bảo vệ, tái khám đều"],
        ["<b>Hoại tử</b><br>Phát hiện sớm qua đổi màu, mổ làm lại", "Giống nhau. Nếu chỉ hoại tử nông trên mặt da, có thể theo dõi sát"],
        ["<b>Hẹp</b><br>Nong, không được thì làm lại", "Nong chỉ khi bác sĩ chỉ định, vì có thể làm xơ sẹo thêm"],
        ["<b>Sa</b><br>Vĩnh viễn: cắt bỏ, làm lại. Tạm thời: xử trí cùng lúc mổ bệnh chính", "Thử đẩy vào, túi lớn, đai trước; mổ khi nghẹt hoặc ảnh hưởng nhiều"],
        ["<b>Thoát vị</b><br>Mổ lại, khâu hẹp thành bụng", "Phần lớn theo dõi, đai nâng; mổ khi có triệu chứng"],
        ["<b>Phân lỏng khi hóa trị</b><br>So lượng phân với trước điều trị; oresol, nước cháo muối", "Thêm: mốc 1.200–1.500 ml, hạn chế nước lọc, xem lại thuốc"],
        ["<b>Đóng lại</b><br>Khoảng 3–6 tháng, soi đại tràng trước (QĐ 4491, phần vết thương trực tràng). Văn bản năm 2013 từng nêu 2 tuần với hồi tràng bảo vệ chỗ nối", "Cũng thường 3–6 tháng; tránh để kéo dài vì biến chứng sau đóng tăng theo thời gian"],
    ]),
    "<p>Điểm Bộ Y tế chưa nói kỹ mà quốc tế nhấn mạnh là <b>đánh dấu vị trí và hướng dẫn chăm sóc từ trước mổ</b>. Nếu bạn sắp mổ, hãy chủ động hỏi hai việc này.</p>",
])
F = [
    ("Hậu môn nhân tạo có đau không?", "Bản thân niêm mạc ruột không đau khi chạm vào. Đau thường đến từ vết mổ, da bị rát hoặc từ trong bụng. Đau mới, đau tăng dần hoặc đau kèm nôn cần được khám sớm."),
    ("Bao lâu thay túi hậu môn nhân tạo một lần?", "Đế thường thay mỗi 3–4 ngày, không quá 7 ngày. Túi kín thay 1–2 lần mỗi ngày. Dù mới dán, hãy thay ngay khi rò, ngứa hoặc rát. Túi xả đáy cần xả khi đầy 1/3 đến 1/2."),
    ("Không thấy phân ra túi bao lâu thì đáng lo?", "Với hồi tràng: 4–6 giờ không ra gì kèm đau quặn hoặc buồn nôn là phải đi cấp cứu. Với đại tràng: có thể cả ngày mới ra một lần. Nếu quá 24 giờ so với nếp thường ngày kèm đau bụng hoặc nôn, đi viện ngay."),
    ("Vì sao có hậu môn nhân tạo mà hậu môn cũ vẫn ra nhầy?", "Vì đoạn trực tràng còn lại vẫn tiết nhầy. Nhầy trong hoặc vàng là bình thường. Hãy đi khám nếu nhầy có máu, có mủ, mùi hôi, hoặc kèm đau, sốt."),
    ("Sắp mổ cấp cứu thì có kịp đánh dấu vị trí không?", "Phần lớn trường hợp vẫn làm được nhanh tại giường. Tuyên bố chung của Canada (2022) khuyên cố gắng đánh dấu cả khi mổ cấp cứu. Bạn hoặc người nhà có thể hỏi bác sĩ phẫu thuật."),
    ("Mang hậu môn nhân tạo vĩnh viễn có sống bình thường được không?", "Được. Hầu hết mọi người trở lại ăn uống, đi chơi, bơi, sinh hoạt vợ chồng và nhiều người đi làm lại. Cần giữ cân nặng, tránh mang vác quá sức và khám lại hậu môn nhân tạo mỗi năm."),
]


def build():
    x = art(SLUG, "Hậu môn nhân tạo: cách chăm sóc, theo dõi và nhận biết biến chứng", CAT, B,
            ["Miệng hậu môn nhân tạo khỏe có màu hồng đến đỏ, ẩm, không đau; tím hoặc đen là cấp cứu.",
             "Biết mình mang loại nào: hồi tràng dễ mất nước, đại tràng dễ táo bón.",
             "Sắp mổ: xin được đánh dấu vị trí và học thay túi trước, cùng một người nhà.",
             "Xả túi khi đầy 1/3 đến 1/2, thay đế mỗi 3–4 ngày, cắt lỗ đế rộng hơn miệng 1–2 mm.",
             "Hồi tràng ra trên 1.500 ml trong 24 giờ, khát, tiểu ít: đi khám trong ngày.",
             "Túi trống kèm đau quặn, nôn, chướng bụng: đi cấp cứu, không uống thuốc nhuận tràng.",
             "Tái khám trong 2 tuần đầu, 6 tuần, 3, 6, 12 tháng rồi mỗi năm."],
            F, [R_4491, R_3338, R_BYT, R_BYTDD, R_CR, R_CTKT, R_GD, R_ASCN, R_NZ, R_UILE, R_UCOL, R_UNEW, R_NIDDK, R_RUHN, R_CSITE, R_PREOP, R_OSTOMY, R_ERAS, R_MISSTO, R_TSU,
                R_SHI, R_ZENG, R_FENG, R_DALB, R_RIZZO, R_SIER, R_CIVIL],
            ("hmnt-cac-loai.svg", "Bốn vị trí hậu môn nhân tạo: hồi tràng, đại tràng ngang, đại tràng xuống, đại tràng sigma và đặc điểm phân của mỗi loại", "Bốn vị trí hậu môn nhân tạo thường gặp. " + GRAPHIC),
            "Hậu môn nhân tạo: chăm sóc, theo dõi, nhận biết biến chứng",
            "Hậu môn nhân tạo loại nào, thế nào là bình thường, mỗi ngày cần làm gì, khi nào đi cấp cứu và lịch tái khám. Dành cho người bệnh và gia đình.",
            "Bài mở đầu chuyên đề: biết mình mang loại nào, chuẩn bị trước mổ, việc cần làm mỗi ngày, dấu hiệu phải đi viện và lịch tái khám.")
    x["tags"] = ["Hậu môn nhân tạo", "Hồi tràng ra da", "Chăm sóc sau mổ", "Thoát vị cạnh hậu môn nhân tạo", "Ung thư đại trực tràng"]
    x["focus_keyword"] = "hậu môn nhân tạo"
    from bai_dot_9 import build6
    ds = [x] + build6()
    for i, a in enumerate(ds):
        a["series"], a["series_order"] = SERIES, i + 1
        a["published"] = f"{DAY} 06:0{7 - i}"  # bài 1 mới nhất để đứng đầu danh sách; không đặt giờ ở tương lai
        a["modified"] = f"{DAY} 06:20"
    x["replaces_modified"] = [f"{DAY} 06:10"]  # bản một bài đã gửi trước đó
    return ds
