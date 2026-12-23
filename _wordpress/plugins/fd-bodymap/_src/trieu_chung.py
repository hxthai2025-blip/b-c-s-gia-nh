# -*- coding: utf-8 -*-
"""Nguồn dữ liệu công cụ "Tra cứu theo triệu chứng". Chạy để sinh data/trieu-chung.json.
Mỗi bệnh cảnh chỉ mô tả biểu hiện thường gặp; không chẩn đoán. Tài liệu tham khảo: chỉ dùng mã trong REFS (đã kiểm tra tồn tại)."""
import json, pathlib

REFS = {
 "ng51":  ("NICE NG51 – Suspected sepsis: recognition, diagnosis and early management", "https://www.nice.org.uk/guidance/ng51"),
 "ng143": ("NICE NG143 – Fever in under 5s: assessment and initial management", "https://www.nice.org.uk/guidance/ng143"),
 "ng240": ("NICE NG240 – Meningitis (bacterial) and meningococcal disease", "https://www.nice.org.uk/guidance/ng240"),
 "ng128": ("NICE NG128 – Stroke and transient ischaemic attack in over 16s", "https://www.nice.org.uk/guidance/ng128"),
 "cg95":  ("NICE CG95 – Recent-onset chest pain of suspected cardiac origin", "https://www.nice.org.uk/guidance/cg95"),
 "ng185": ("NICE NG185 – Acute coronary syndromes", "https://www.nice.org.uk/guidance/ng185"),
 "cg187": ("NICE CG187 – Acute heart failure: diagnosis and management", "https://www.nice.org.uk/guidance/cg187"),
 "ng245": ("BTS/NICE/SIGN NG245 – Asthma: diagnosis, monitoring and chronic asthma management", "https://www.nice.org.uk/guidance/ng245"),
 "ng120": ("NICE NG120 – Cough (acute): antimicrobial prescribing", "https://www.nice.org.uk/guidance/ng120"),
 "ng138": ("NICE NG138 – Pneumonia (community-acquired): antimicrobial prescribing", "https://www.nice.org.uk/guidance/ng138"),
 "ng84":  ("NICE NG84 – Sore throat (acute): antimicrobial prescribing", "https://www.nice.org.uk/guidance/ng84"),
 "ng79":  ("NICE NG79 – Sinusitis (acute): antimicrobial prescribing", "https://www.nice.org.uk/guidance/ng79"),
 "cg150": ("NICE CG150 – Headaches in over 12s: diagnosis and management", "https://www.nice.org.uk/guidance/cg150"),
 "cg109": ("NICE CG109 – Transient loss of consciousness ('blackouts') in over 16s", "https://www.nice.org.uk/guidance/cg109"),
 "cg184": ("NICE CG184 – Gastro-oesophageal reflux disease and dyspepsia in adults", "https://www.nice.org.uk/guidance/cg184"),
 "cg61":  ("NICE CG61 – Irritable bowel syndrome in adults", "https://www.nice.org.uk/guidance/cg61"),
 "cg141": ("NICE CG141 – Acute upper gastrointestinal bleeding in over 16s", "https://www.nice.org.uk/guidance/cg141"),
 "vnage": ("Đồng thuận Hội Khoa học Tiêu hóa Việt Nam (VNAGE) 2022 về xử trí nhiễm Helicobacter pylori – Front Med 2023;9:1065045", "https://doi.org/10.3389/fmed.2022.1065045"),
 "ng12":  ("NICE NG12 – Suspected cancer: recognition and referral", "https://www.nice.org.uk/guidance/ng12"),
 "cg84":  ("NICE CG84 – Diarrhoea and vomiting caused by gastroenteritis in under 5s", "https://www.nice.org.uk/guidance/cg84"),
 "ng126": ("NICE NG126 – Ectopic pregnancy and miscarriage", "https://www.nice.org.uk/guidance/ng126"),
 "ng109": ("NICE NG109 – Urinary tract infection (lower): antimicrobial prescribing", "https://www.nice.org.uk/guidance/ng109"),
 "ng59":  ("NICE NG59 – Low back pain and sciatica in over 16s", "https://www.nice.org.uk/guidance/ng59"),
 "ng226": ("NICE NG226 – Osteoarthritis in over 16s", "https://www.nice.org.uk/guidance/ng226"),
 "ng219": ("NICE NG219 – Gout: diagnosis and management", "https://www.nice.org.uk/guidance/ng219"),
 "ng100": ("NICE NG100 – Rheumatoid arthritis in adults: management", "https://www.nice.org.uk/guidance/ng100"),
 "cg57":  ("NICE CG57 – Atopic eczema in under 12s", "https://www.nice.org.uk/guidance/cg57"),
 "cg134": ("NICE CG134 – Anaphylaxis: assessment and referral after emergency treatment", "https://www.nice.org.uk/guidance/cg134"),
 "who-dengue": ("WHO (2009) – Dengue: guidelines for diagnosis, treatment, prevention and control", None),
}

LEVELS = {
 "115": "Gọi 115 hoặc đến cấp cứu ngay",
 "24h": "Đi khám trong ngày (trong 24 giờ)",
 "hen": "Đặt lịch khám trong vài ngày",
 "nha": "Có thể tự chăm sóc tại nhà, theo dõi",
}

def F(id, label, red=False):
    d = {"id": id, "label": label}
    if red: d["red"] = True
    return d

def C(name, match, desc, level, advice, link=None):
    d = {"name": name, "match": match, "desc": desc, "level": level, "advice": advice}
    if link: d["link"] = link
    return d

S = []

S.append({"id": "sot", "name": "Sốt (người lớn)", "icon": "thermo", "area": "Toàn thân",
 "intro": "Sốt là khi nhiệt độ đo ở nách hoặc miệng từ 38°C trở lên. Phần lớn do nhiễm virus và tự khỏi sau vài ngày, nhưng sốt kèm dấu hiệu bất thường có thể là nhiễm khuẩn nặng.",
 "features": [F("ho", "Ho, sổ mũi, đau họng"), F("dau-minh", "Đau mỏi cơ, đau đầu, mệt"), F("tieu-buot", "Tiểu buốt, tiểu rắt, đau hông lưng"),
  F("sot-3", "Sốt cao liên tục 2–7 ngày, đau sau hốc mắt, mùa mưa"), F("tieu-chay", "Tiêu chảy, nôn"), F("kho-tho", "Khó thở, thở nhanh"),
  F("lu-lan", "Lú lẫn, lơ mơ, nói khó hiểu", True), F("cung-gay", "Đau đầu dữ dội kèm cứng gáy hoặc sợ ánh sáng", True),
  F("ban-xh", "Nốt ban đỏ tím không mất khi ấn ly thủy tinh lên", True), F("da-tim", "Da tái, tím, nổi vân; không đi tiểu cả ngày", True),
  F("chay-mau", "Chảy máu chân răng, chảy máu mũi, đau bụng nhiều hoặc nôn liên tục khi đã hết sốt", True)],
 "conditions": [
  C("Cảm lạnh, cúm mùa", ["ho", "dau-minh"], "Sốt kèm sổ mũi, đau họng, ho, đau mỏi người; thường đỡ dần sau 3–7 ngày.", "nha",
    "Nghỉ ngơi, uống đủ nước, hạ sốt bằng paracetamol đúng liều. Đi khám nếu sốt quá 3 ngày, khó thở hoặc người có bệnh mạn tính, người cao tuổi, phụ nữ mang thai."),
  C("Sốt xuất huyết Dengue", ["sot-3", "dau-minh", "chay-mau"], "Sốt cao đột ngột 2–7 ngày, đau đầu, đau sau hốc mắt, đau cơ khớp, có thể nổi ban. Giai đoạn nguy hiểm thường là lúc hết sốt (ngày 3–7).", "24h",
    "Đi khám để xét nghiệm máu và theo dõi. Chỉ hạ sốt bằng paracetamol, không dùng aspirin hoặc ibuprofen. Đến viện ngay nếu đau bụng, nôn nhiều, chảy máu, lừ đừ, tiểu ít."),
  C("Nhiễm khuẩn đường tiết niệu, viêm thận – bể thận", ["tieu-buot"], "Sốt kèm tiểu buốt, tiểu rắt; nếu có đau hông lưng, rét run thì nghĩ tới nhiễm khuẩn lan lên thận.", "24h",
    "Đi khám trong ngày để xét nghiệm nước tiểu và dùng kháng sinh phù hợp."),
  C("Viêm phổi", ["ho", "kho-tho"], "Sốt, ho có đờm, đau ngực khi hít sâu, thở nhanh hoặc khó thở; người cao tuổi có thể chỉ thấy mệt, lú lẫn.", "24h",
    "Đi khám trong ngày. Gọi 115 nếu khó thở nặng, môi tím hoặc lơ mơ."),
  C("Nhiễm trùng tiêu hóa", ["tieu-chay"], "Sốt kèm tiêu chảy, nôn, đau quặn bụng, thường sau ăn đồ không đảm bảo.", "nha",
    "Uống bù nước (oresol). Đi khám nếu phân có máu, mất nước, sốt cao kéo dài trên 2 ngày."),
  C("Nhiễm khuẩn huyết, viêm màng não", ["lu-lan", "cung-gay", "ban-xh", "da-tim", "kho-tho"], "Sốt hoặc hạ thân nhiệt kèm lú lẫn, thở nhanh, da tái tím, ban xuất huyết hoặc cứng gáy. Đây là cấp cứu.", "115",
    "Gọi 115 ngay. Không chờ thuốc hạ sốt có tác dụng."),
 ],
 "refs": ["ng51", "ng240", "who-dengue", "ng138", "ng109"]})

S.append({"id": "sot-tre-em", "name": "Sốt ở trẻ em", "icon": "child", "area": "Trẻ em",
 "intro": "Trẻ dưới 5 tuổi sốt rất thường gặp, đa số do virus. Điều quan trọng là nhận ra các dấu hiệu nguy hiểm theo bảng phân loại của NICE.",
 "features": [F("so-mui", "Sổ mũi, ho, đau họng"), F("keo-tai", "Kéo tai, quấy khóc, đau tai"), F("tieu-chay", "Tiêu chảy, nôn"), F("ban-phong", "Phát ban, bóng nước ở tay chân miệng"),
  F("sot-5", "Sốt từ 5 ngày trở lên"), F("bo-bu", "Bú kém hoặc ăn uống kém, tiểu ít hơn bình thường"),
  F("duoi-3t", "Trẻ dưới 3 tháng tuổi sốt từ 38°C", True), F("li-bi", "Li bì, khó đánh thức, khóc yếu hoặc khóc thét bất thường", True),
  F("tho-nhanh", "Thở rên, thở nhanh, rút lõm ngực", True), F("tim-tai", "Da, môi tái hoặc tím, nổi bông", True),
  F("ban-xh", "Ban đỏ tím không mất khi ấn ly thủy tinh", True), F("co-giat", "Co giật, cứng cổ, thóp phồng", True)],
 "conditions": [
  C("Nhiễm virus đường hô hấp trên", ["so-mui"], "Sốt kèm sổ mũi, ho, đau họng; trẻ vẫn chơi, bú, uống được.", "nha",
    "Cho trẻ uống đủ nước, bú nhiều lần; hạ sốt khi trẻ khó chịu (paracetamol hoặc ibuprofen theo cân nặng). Không lau nước lạnh, không ủ ấm."),
  C("Viêm tai giữa cấp", ["keo-tai", "so-mui"], "Sốt, quấy, kéo tai, có thể chảy dịch tai sau đợt sổ mũi.", "hen",
    "Đi khám trong vài ngày; khám sớm hơn nếu chảy mủ tai, sưng sau tai hoặc trẻ dưới 2 tuổi đau cả hai tai."),
  C("Tay chân miệng", ["ban-phong"], "Sốt, loét miệng, bóng nước ở lòng bàn tay, bàn chân, mông.", "24h",
    "Đi khám để đánh giá mức độ. Đến viện ngay nếu trẻ giật mình chới với, sốt cao khó hạ, nôn nhiều, run chi, đi loạng choạng."),
  C("Tiêu chảy cấp, mất nước", ["tieu-chay", "bo-bu"], "Sốt kèm tiêu chảy, nôn; mất nước khi trẻ khát nhiều, môi khô, tiểu ít, mắt trũng.", "24h",
    "Cho uống oresol từng thìa nhỏ, tiếp tục cho bú. Đi khám nếu nôn hết mọi thứ, phân có máu hoặc trẻ lừ đừ."),
  C("Bệnh cần đánh giá sớm (ví dụ bệnh Kawasaki, nhiễm khuẩn tiết niệu)", ["sot-5", "bo-bu"], "Sốt kéo dài từ 5 ngày hoặc sốt không rõ nguyên nhân cần khám để tìm ổ nhiễm khuẩn.", "24h",
    "Đi khám trong ngày."),
  C("Nhiễm khuẩn nặng (nhiễm khuẩn huyết, viêm màng não, viêm phổi nặng)", ["duoi-3t", "li-bi", "tho-nhanh", "tim-tai", "ban-xh", "co-giat"], "Một trong các dấu hiệu “đỏ” theo NICE NG143. Đây là cấp cứu.", "115",
    "Gọi 115 hoặc đưa trẻ đến cấp cứu ngay."),
 ],
 "refs": ["ng143", "cg84", "ng240"]})

S.append({"id": "ho", "name": "Ho", "icon": "lungs", "area": "Hô hấp",
 "intro": "Ho cấp tính sau cảm lạnh thường kéo dài 2–3 tuần và tự khỏi. Ho kèm khó thở, ho ra máu hoặc ho kéo dài trên 3 tuần cần được khám.",
 "features": [F("so-mui", "Sổ mũi, đau họng, mới bị cảm"), F("dom", "Ho đờm đặc, sốt"), F("kho-khe", "Khò khè, nặng ngực, ho về đêm hoặc khi gắng sức"),
  F("o-nong", "Ợ nóng, ợ chua, ho khi nằm hoặc sau ăn"), F("3-tuan", "Ho kéo dài trên 3 tuần"), F("sut-can", "Sụt cân, sốt về chiều, ra mồ hôi đêm"), F("hut-thuoc", "Hút thuốc lá lâu năm"),
  F("ho-mau", "Ho ra máu", True), F("kho-tho-nang", "Khó thở nặng, không nói trọn câu, môi tím", True)],
 "conditions": [
  C("Viêm đường hô hấp trên, viêm phế quản cấp", ["so-mui"], "Ho sau cảm lạnh, có thể có đờm trong hoặc vàng; thường khỏi trong 3 tuần. Đa số không cần kháng sinh.", "nha",
    "Uống nước ấm, mật ong (trẻ trên 1 tuổi), nghỉ ngơi. Đi khám nếu sốt cao, khó thở, ho trên 3 tuần."),
  C("Viêm phổi", ["dom", "kho-tho-nang"], "Ho đờm, sốt, đau ngực khi hít sâu, thở nhanh.", "24h", "Đi khám trong ngày."),
  C("Hen phế quản", ["kho-khe"], "Ho, khò khè, nặng ngực từng đợt, hay về đêm, khi gắng sức hoặc tiếp xúc dị nguyên.", "hen",
    "Đi khám để đo chức năng hô hấp. Nếu đã có thuốc cắt cơn mà không đỡ: gọi 115."),
  C("Ho do trào ngược dạ dày – thực quản", ["o-nong"], "Ho khan kéo dài, nặng hơn sau ăn hoặc khi nằm, kèm ợ nóng.", "hen",
    "Ăn tối sớm, kê cao đầu giường, đi khám nếu kéo dài.", "/chuyen-de/gerd/"),
  C("Lao phổi, ung thư phổi, COPD", ["3-tuan", "sut-can", "hut-thuoc", "ho-mau"], "Ho kéo dài trên 3 tuần, nhất là kèm sụt cân, sốt về chiều, ho ra máu hoặc ở người hút thuốc.", "24h",
    "Đi khám sớm để chụp X-quang phổi và xét nghiệm đờm."),
 ],
 "refs": ["ng120", "ng138", "ng245", "ng12", "cg184"]})

S.append({"id": "dau-hong", "name": "Đau họng", "icon": "throat", "area": "Hô hấp",
 "intro": "Đa số đau họng do virus, tự khỏi sau khoảng 1 tuần và không cần kháng sinh.",
 "features": [F("so-mui", "Sổ mũi, ho, khàn tiếng"), F("mu", "Sốt, có mủ trắng trên amidan, hạch cổ sưng đau, không ho"), F("nghet-mui", "Nghẹt mũi, chảy mũi đặc, đau nhức vùng mặt trên 10 ngày"),
  F("o-chua", "Ợ chua, đau rát họng buổi sáng"), F("kho-nuot", "Không nuốt được nước bọt, chảy dãi, há miệng hạn chế", True), F("kho-tho", "Khó thở, thở rít", True)],
 "conditions": [
  C("Viêm họng do virus", ["so-mui"], "Đau họng kèm sổ mũi, ho, khàn tiếng.", "nha", "Súc họng nước muối, uống ấm, giảm đau bằng paracetamol."),
  C("Viêm họng do liên cầu khuẩn", ["mu"], "Sốt, amidan có mủ, hạch cổ sưng đau, không ho (tiêu chí FeverPAIN/Centor).", "hen",
    "Đi khám để bác sĩ quyết định có cần kháng sinh hay không."),
  C("Viêm xoang cấp", ["nghet-mui"], "Nghẹt mũi, chảy mũi đặc, đau nhức vùng mặt kéo dài trên 10 ngày hoặc nặng lên sau khi đã đỡ.", "hen", "Rửa mũi nước muối; đi khám nếu kéo dài."),
  C("Trào ngược họng – thanh quản", ["o-chua"], "Rát họng, hắng giọng, nặng hơn buổi sáng, kèm ợ chua.", "hen", "Điều chỉnh ăn uống; đi khám nếu kéo dài trên 3 tuần.", "/chuyen-de/gerd/"),
  C("Áp xe quanh amidan, viêm nắp thanh quản", ["kho-nuot", "kho-tho"], "Đau họng dữ dội một bên, không nuốt được, khó há miệng, thở rít.", "115", "Gọi 115 hoặc đến cấp cứu ngay."),
 ],
 "refs": ["ng84", "ng79"]})

S.append({"id": "kho-tho", "name": "Khó thở", "icon": "lungs", "area": "Hô hấp – Tim mạch",
 "intro": "Khó thở xuất hiện đột ngột hoặc nặng dần đều cần được đánh giá. Khó thở khi nghỉ là dấu hiệu nặng.",
 "features": [F("kho-khe", "Khò khè, có tiền sử hen hoặc dị ứng"), F("phu", "Phù chân, khó thở khi nằm phải kê cao gối, tăng cân nhanh"), F("sot-ho", "Sốt, ho đờm"),
  F("hut-thuoc", "Hút thuốc lâu năm, khó thở tăng dần khi gắng sức"), F("lo-au", "Hồi hộp, tê tay, xuất hiện khi căng thẳng"),
  F("dot-ngot", "Khó thở đột ngột kèm đau ngực", True), F("noi-kho", "Không nói trọn câu, môi tím, li bì", True), F("phu-moi", "Sưng môi, lưỡi, họng hoặc nổi mề đay sau ăn, thuốc, côn trùng đốt", True)],
 "conditions": [
  C("Cơn hen phế quản, đợt cấp COPD", ["kho-khe", "hut-thuoc"], "Khò khè, nặng ngực, ho; nặng lên khi cảm cúm hoặc tiếp xúc khói bụi.", "24h",
    "Dùng thuốc cắt cơn theo đơn. Gọi 115 nếu không đỡ hoặc không nói trọn câu."),
  C("Suy tim", ["phu"], "Khó thở khi gắng sức, khi nằm, phù chân, mệt.", "24h", "Đi khám trong ngày; gọi 115 nếu khó thở khi nghỉ."),
  C("Viêm phổi", ["sot-ho"], "Sốt, ho đờm, thở nhanh.", "24h", "Đi khám trong ngày."),
  C("Rối loạn lo âu, tăng thông khí", ["lo-au"], "Thở nhanh, hồi hộp, tê quanh miệng, tay khi căng thẳng. Chỉ nghĩ tới sau khi đã loại trừ nguyên nhân thực thể.", "hen", "Đi khám để loại trừ bệnh tim phổi."),
  C("Nhồi máu cơ tim, thuyên tắc phổi, phản vệ", ["dot-ngot", "noi-kho", "phu-moi"], "Khó thở đột ngột, đau ngực, tím tái hoặc sưng môi lưỡi sau tiếp xúc dị nguyên.", "115", "Gọi 115 ngay."),
 ],
 "refs": ["ng245", "cg187", "ng138", "cg134"]})

S.append({"id": "dau-nguc", "name": "Đau ngực", "icon": "heart", "area": "Tim mạch",
 "intro": "Đau ngực có nhiều nguyên nhân, từ cơ thành ngực đến tim mạch. Đau ngực kiểu bóp nghẹt kéo dài là cấp cứu.",
 "features": [F("o-nong", "Nóng rát sau xương ức, ợ chua, liên quan bữa ăn"), F("an-dau", "Đau tăng khi ấn vào ngực, khi xoay người"), F("ho-sot", "Đau khi hít sâu, kèm sốt, ho"),
  F("gang-suc", "Đau khi gắng sức, đỡ khi nghỉ vài phút"), F("lo-au", "Hồi hộp, run tay, xảy ra khi lo lắng"),
  F("bop-nghet", "Đau bóp nghẹt, đè nặng giữa ngực trên 15 phút", True), F("lan", "Đau lan tay trái, cổ, hàm, lưng; vã mồ hôi, buồn nôn", True), F("kho-tho", "Khó thở, ngất, tim đập rất nhanh", True)],
 "conditions": [
  C("Trào ngược dạ dày – thực quản", ["o-nong"], "Nóng rát sau xương ức, ợ chua, nặng hơn khi nằm hoặc sau ăn no.", "hen", "Đi khám nếu thường xuyên; lần đầu đau ngực cần loại trừ bệnh tim.", "/chuyen-de/gerd/"),
  C("Đau cơ – sụn thành ngực", ["an-dau"], "Đau chói khu trú, tăng khi ấn hoặc cử động.", "nha", "Nghỉ ngơi, chườm ấm; đi khám nếu không đỡ."),
  C("Viêm phổi, viêm màng phổi", ["ho-sot"], "Đau khi hít sâu, sốt, ho.", "24h", "Đi khám trong ngày."),
  C("Đau thắt ngực ổn định", ["gang-suc"], "Đau, nặng ngực khi gắng sức, đỡ khi nghỉ.", "24h", "Đi khám tim mạch sớm. Nếu đau kéo dài trên 15 phút khi nghỉ: gọi 115."),
  C("Rối loạn lo âu", ["lo-au"], "Đau nhói, hồi hộp khi căng thẳng; chỉ kết luận sau khi đã loại trừ bệnh tim.", "hen", "Đi khám."),
  C("Hội chứng vành cấp (nhồi máu cơ tim)", ["bop-nghet", "lan", "kho-tho"], "Đau bóp nghẹt giữa ngực, lan tay trái, hàm, kèm vã mồ hôi, khó thở.", "115", "Gọi 115 ngay, ngồi nghỉ, không tự lái xe đến viện."),
 ],
 "refs": ["cg95", "ng185", "cg184"]})

S.append({"id": "dau-dau", "name": "Đau đầu", "icon": "brain", "area": "Thần kinh",
 "intro": "Phần lớn đau đầu là đau đầu nguyên phát (căng thẳng, migraine). Đau đầu dữ dội đột ngột hoặc kèm dấu thần kinh là cấp cứu.",
 "features": [F("that-chat", "Đau như đội mũ chật, hai bên, khi căng thẳng, thiếu ngủ"), F("mot-ben", "Đau giật một bên, buồn nôn, sợ ánh sáng, tiếng ồn"),
  F("nghet-mui", "Nghẹt mũi, đau vùng trán – má"), F("thuoc", "Dùng thuốc giảm đau trên 10–15 ngày mỗi tháng"), F("huyet-ap", "Huyết áp đo được từ 180/120 mmHg trở lên"),
  F("set-danh", "Đau dữ dội đột ngột như sét đánh, đạt đỉnh trong vài giây đến 1 phút", True), F("sot-cung", "Sốt, cứng gáy, nôn vọt", True),
  F("yeu-liet", "Yếu liệt, méo miệng, nói khó, nhìn mờ đột ngột", True), F("chan-thuong", "Sau chấn thương đầu, lơ mơ, nôn nhiều", True)],
 "conditions": [
  C("Đau đầu do căng thẳng", ["that-chat"], "Đau âm ỉ hai bên như bó chặt, không buồn nôn.", "nha", "Ngủ đủ, thư giãn, giảm đau đơn giản; tránh dùng thuốc giảm đau quá thường xuyên."),
  C("Migraine (đau nửa đầu)", ["mot-ben"], "Đau giật một bên, buồn nôn, sợ ánh sáng, có thể có tiền triệu nhìn thấy chớp sáng.", "hen", "Đi khám để có kế hoạch điều trị và phòng cơn."),
  C("Viêm xoang", ["nghet-mui"], "Đau trán, má, tăng khi cúi, kèm nghẹt mũi.", "hen", "Rửa mũi; đi khám nếu kéo dài."),
  C("Đau đầu do lạm dụng thuốc", ["thuoc"], "Đau đầu gần như hằng ngày ở người dùng thuốc giảm đau thường xuyên.", "hen", "Đi khám để được hướng dẫn ngừng thuốc an toàn."),
  C("Tăng huyết áp nặng", ["huyet-ap"], "Huyết áp ≥180/120 mmHg kèm đau đầu.", "24h", "Đi khám trong ngày; gọi 115 nếu kèm đau ngực, khó thở, yếu liệt, nhìn mờ."),
  C("Xuất huyết não, đột quỵ, viêm màng não", ["set-danh", "sot-cung", "yeu-liet", "chan-thuong"], "Đau đầu dữ dội đột ngột, hoặc kèm sốt cứng gáy, yếu liệt, lơ mơ.", "115", "Gọi 115 ngay, ghi lại giờ bắt đầu triệu chứng."),
 ],
 "refs": ["cg150", "ng128", "ng240"]})

S.append({"id": "chong-mat", "name": "Chóng mặt, ngất", "icon": "brain", "area": "Thần kinh – Tim mạch",
 "intro": "Chóng mặt có thể là cảm giác quay cuồng (rối loạn tiền đình) hoặc choáng váng sắp ngất. Ngất khi gắng sức hoặc kèm đau ngực là dấu hiệu nguy hiểm.",
 "features": [F("xoay-dau", "Quay cuồng vài chục giây khi xoay đầu, trở mình"), F("dung-day", "Choáng váng khi đứng dậy nhanh, đứng lâu, nơi nóng"), F("u-tai", "Ù tai, giảm nghe, buồn nôn"),
  F("thuoc", "Mới dùng thuốc huyết áp, thuốc tiểu đường"), F("doi", "Bỏ bữa, vã mồ hôi, run tay"),
  F("gang-suc", "Ngất khi đang gắng sức hoặc kèm đau ngực, hồi hộp", True), F("than-kinh", "Kèm nói khó, nhìn đôi, yếu tay chân, đi loạng choạng", True)],
 "conditions": [
  C("Chóng mặt tư thế kịch phát lành tính", ["xoay-dau"], "Quay cuồng ngắn khi thay đổi tư thế đầu.", "hen", "Đi khám; bác sĩ có thể hướng dẫn nghiệm pháp tái định vị."),
  C("Ngất phản xạ, hạ huyết áp tư thế", ["dung-day", "thuoc"], "Choáng, tối sầm mắt khi đứng lâu hoặc đứng dậy nhanh; có thể do thuốc.", "hen", "Ngồi hoặc nằm xuống ngay khi choáng; đi khám để rà soát thuốc."),
  C("Bệnh Ménière, viêm thần kinh tiền đình", ["u-tai"], "Chóng mặt kéo dài hàng giờ, ù tai, buồn nôn.", "24h", "Đi khám trong ngày."),
  C("Hạ đường huyết", ["doi", "thuoc"], "Run, vã mồ hôi, đói, choáng, nhất là người dùng thuốc tiểu đường.", "24h", "Ăn uống ngay thứ có đường; gọi 115 nếu lơ mơ, không ăn uống được."),
  C("Rối loạn nhịp tim, đột quỵ", ["gang-suc", "than-kinh"], "Ngất khi gắng sức, kèm đau ngực, hồi hộp; hoặc chóng mặt kèm dấu thần kinh.", "115", "Gọi 115 ngay."),
 ],
 "refs": ["cg109", "ng128"]})

S.append({"id": "dau-bung", "name": "Đau bụng", "icon": "stomach", "area": "Tiêu hóa",
 "intro": "Vị trí và tính chất cơn đau gợi ý nguyên nhân, nhưng đau bụng dữ dội, bụng cứng hoặc kèm sốt, nôn liên tục cần khám ngay.",
 "features": [F("thuong-vi", "Đau, nóng rát vùng thượng vị, liên quan bữa ăn"), F("ha-suon-phai", "Đau hạ sườn phải sau ăn nhiều dầu mỡ, lan ra lưng"), F("ho-chau-phai", "Đau quanh rốn rồi chuyển xuống hố chậu phải, sốt nhẹ"),
  F("di-ngoai", "Đau quặn kèm tiêu chảy hoặc táo bón, đỡ sau đi ngoài"), F("tieu-buot", "Đau hạ vị, tiểu buốt, tiểu rắt"), F("quan-than", "Đau quặn từng cơn vùng hông lưng lan xuống bẹn"),
  F("cham-kinh", "Đang chậm kinh hoặc có thể đang mang thai", True), F("bung-cung", "Đau dữ dội, bụng cứng, không trung tiện, nôn liên tục", True),
  F("vang-da", "Sốt, rét run, vàng da", True), F("non-mau", "Nôn ra máu hoặc đi ngoài phân đen", True)],
 "conditions": [
  C("Khó tiêu, viêm loét dạ dày, GERD", ["thuong-vi"], "Đau, nóng rát thượng vị, đầy bụng, ợ chua.", "hen", "Đi khám nếu kéo dài trên 2–4 tuần, hoặc ngay nếu sụt cân, nôn ra máu, phân đen.", "/chuyen-de/gerd/"),
  C("Sỏi túi mật, viêm túi mật", ["ha-suon-phai", "vang-da"], "Cơn đau hạ sườn phải sau bữa nhiều dầu mỡ; sốt, vàng da gợi ý biến chứng.", "24h", "Đi khám trong ngày; gọi 115 nếu sốt rét run, vàng da.", "/gan-mat-tuy/soi-tui-mat-nguyen-nhan-trieu-chung-dieu-tri/"),
  C("Viêm ruột thừa", ["ho-chau-phai"], "Đau quanh rốn rồi khu trú hố chậu phải, chán ăn, sốt nhẹ.", "115", "Đến cấp cứu ngay; không tự uống thuốc giảm đau, không chườm nóng."),
  C("Hội chứng ruột kích thích, viêm dạ dày – ruột", ["di-ngoai"], "Đau quặn kèm thay đổi đi ngoài, đỡ sau đi ngoài.", "hen", "Đi khám nếu kéo dài hoặc có máu trong phân, sụt cân."),
  C("Nhiễm khuẩn tiết niệu, sỏi thận", ["tieu-buot", "quan-than"], "Đau hạ vị kèm tiểu buốt, hoặc cơn đau quặn thận lan xuống bẹn.", "24h", "Đi khám trong ngày."),
  C("Thai ngoài tử cung", ["cham-kinh"], "Đau bụng dưới, ra máu âm đạo ở người chậm kinh; choáng, ngất, đau vai là dấu hiệu vỡ.", "115", "Gọi 115 hoặc đến cấp cứu sản ngay."),
  C("Thủng tạng rỗng, tắc ruột, xuất huyết tiêu hóa", ["bung-cung", "non-mau"], "Đau dữ dội đột ngột, bụng cứng, nôn liên tục, bí trung đại tiện, nôn ra máu.", "115", "Gọi 115; nhịn ăn uống."),
 ],
 "refs": ["cg184", "cg61", "ng126", "cg141", "ng109"]})

S.append({"id": "tieu-chay", "name": "Tiêu chảy, nôn", "icon": "stomach", "area": "Tiêu hóa",
 "intro": "Tiêu chảy cấp thường do virus hoặc thức ăn và tự khỏi sau vài ngày. Nguy cơ chính là mất nước, nhất là ở trẻ nhỏ và người cao tuổi.",
 "features": [F("an-uong", "Nhiều người cùng ăn cũng bị, sau ăn đồ lạ"), F("khang-sinh", "Mới dùng kháng sinh"), F("keo-dai", "Kéo dài trên 2 tuần, sụt cân"),
  F("mau", "Phân có máu, sốt cao"), F("mat-nuoc", "Khát nhiều, môi khô, tiểu ít, mệt lả", True), F("non-het", "Nôn hết mọi thứ, không uống được", True), F("li-bi", "Li bì, lơ mơ, trẻ khóc không có nước mắt", True)],
 "conditions": [
  C("Viêm dạ dày – ruột do virus, ngộ độc thức ăn", ["an-uong"], "Nôn, tiêu chảy toàn nước, đau quặn bụng, có thể sốt nhẹ.", "nha", "Uống oresol từng ngụm nhỏ, ăn nhẹ. Không tự dùng thuốc cầm tiêu chảy cho trẻ em."),
  C("Lỵ do vi khuẩn", ["mau"], "Đi ngoài nhiều lần, phân có máu, mũi, sốt, mót rặn.", "24h", "Đi khám trong ngày."),
  C("Tiêu chảy liên quan kháng sinh", ["khang-sinh"], "Tiêu chảy khi đang hoặc sau dùng kháng sinh.", "hen", "Báo bác sĩ kê đơn; khám ngay nếu sốt, đau bụng nhiều, phân có máu."),
  C("Bệnh viêm ruột, kém hấp thu, u đại trực tràng", ["keo-dai"], "Tiêu chảy kéo dài, sụt cân, thiếu máu.", "hen", "Đi khám sớm (trong vòng 2 tuần) để được nội soi nếu cần.", "/kien-thuc-tieu-hoa/ung-thu-dai-trang-dau-hieu-nguyen-nhan-nguy-co/"),
  C("Mất nước nặng", ["mat-nuoc", "non-het", "li-bi"], "Khát nhiều hoặc không uống được, tiểu rất ít, lừ đừ.", "115", "Đến cơ sở y tế ngay để truyền dịch."),
 ],
 "refs": ["cg84", "ng12"]})

S.append({"id": "o-nong", "name": "Ợ nóng, khó tiêu", "icon": "stomach", "area": "Tiêu hóa",
 "intro": "Ợ nóng, ợ chua thường gặp và đa số đáp ứng với thay đổi lối sống và thuốc. Nên đi khám để được nội soi nếu bạn bị khó tiêu và là nữ từ 35 tuổi, nam từ 40 tuổi (đồng thuận VNAGE của Việt Nam), hoặc có dấu hiệu báo động ở bất kỳ tuổi nào.",
 "features": [F("sau-an", "Nóng rát sau xương ức, ợ chua sau ăn hoặc khi nằm"), F("day-bung", "Đầy bụng, no sớm, đau thượng vị"), F("thuoc", "Dùng thuốc giảm đau chống viêm (NSAID), aspirin"),
  F("ko-do", "Đã dùng thuốc 8 tuần không đỡ"), F("nuot-nghen", "Nuốt nghẹn, nuốt đau", True), F("sut-can", "Sụt cân không chủ ý, thiếu máu", True), F("non-mau", "Nôn ra máu, phân đen", True)],
 "conditions": [
  C("Trào ngược dạ dày – thực quản (GERD)", ["sau-an"], "Ợ nóng, ợ chua, có thể ho, khàn tiếng.", "hen", "Xem chuyên đề GERD; đi khám nếu kéo dài.", "/chuyen-de/gerd/"),
  C("Khó tiêu chức năng", ["day-bung"], "Đầy bụng, no sớm, đau thượng vị không có tổn thương khi nội soi.", "hen", "Ăn chậm, chia bữa nhỏ; đi khám nếu kéo dài."),
  C("Viêm loét dạ dày – tá tràng", ["day-bung", "thuoc"], "Đau thượng vị, liên quan bữa ăn, nhất là khi dùng NSAID hoặc nhiễm H. pylori.", "hen", "Đi khám; không tự ý dùng thêm thuốc giảm đau.", "/kien-thuc-tieu-hoa/vi-khuan-hp-ung-thu-da-day-xet-nghiem-diet-tru/"),
  C("GERD kháng trị", ["ko-do"], "Triệu chứng còn dù đã dùng thuốc đúng cách.", "hen", "Đi khám chuyên khoa tiêu hóa.", "/kien-thuc-tieu-hoa/gerd-khang-tri-uong-thuoc-trao-nguoc-khong-khoi/"),
  C("Cần nội soi sớm (loại trừ ung thư, hẹp, chảy máu)", ["nuot-nghen", "sut-can", "non-mau"], "Nuốt nghẹn, sụt cân, thiếu máu, nôn ra máu là dấu hiệu báo động.", "24h", "Đi khám sớm; nôn ra máu hoặc phân đen: gọi 115.", "/kien-thuc-tieu-hoa/ung-thu-da-day-dau-hieu-nguyen-nhan-nguy-co/"),
 ],
 "refs": ["vnage", "cg184", "ng12", "cg141"]})

S.append({"id": "di-ngoai-ra-mau", "name": "Đi ngoài ra máu, đau hậu môn", "icon": "stomach", "area": "Hậu môn – trực tràng",
 "intro": "Máu đỏ tươi dính giấy hoặc nhỏ giọt sau đi ngoài thường do trĩ hoặc nứt kẽ hậu môn, nhưng người trên 40–50 tuổi cần được khám để loại trừ ung thư đại trực tràng.",
 "features": [F("nho-giot", "Máu đỏ tươi nhỏ giọt, không đau, có búi lòi ra"), F("dau-rat", "Đau rát dữ dội khi đi ngoài, táo bón"), F("u-cang", "Khối sưng đau, căng, sốt quanh hậu môn"),
  F("chay-dich", "Lỗ rỉ dịch, mủ cạnh hậu môn kéo dài"), F("thay-doi", "Thay đổi thói quen đi ngoài, sụt cân, trên 50 tuổi"), F("nhieu-mau", "Ra nhiều máu, choáng, phân đen", True)],
 "conditions": [
  C("Bệnh trĩ", ["nho-giot"], "Máu đỏ tươi sau đi ngoài, búi trĩ sa; đau khi trĩ tắc mạch.", "hen", "Xem chuyên đề Hậu môn – trực tràng.", "/kien-thuc-tieu-hoa/dau-hieu-benh-tri-di-ngoai-ra-mau/"),
  C("Nứt kẽ hậu môn", ["dau-rat"], "Đau rát như dao cắt khi đi ngoài, ít máu đỏ tươi.", "hen", "Ăn nhiều chất xơ, ngâm nước ấm; đi khám nếu không đỡ."),
  C("Áp xe hậu môn", ["u-cang"], "Khối sưng nóng đỏ đau, sốt.", "24h", "Đi khám ngoại khoa trong ngày để dẫn lưu."),
  C("Rò hậu môn (mạch lươn)", ["chay-dich"], "Lỗ rò cạnh hậu môn rỉ dịch, mủ tái đi tái lại.", "hen", "Đi khám ngoại khoa.", "/kien-thuc-tieu-hoa/ro-hau-mon-mach-luon/"),
  C("Polyp, ung thư đại trực tràng", ["thay-doi"], "Máu lẫn phân, thay đổi thói quen đi ngoài, sụt cân, thiếu máu.", "24h", "Đi khám sớm để được nội soi đại tràng.", "/kien-thuc-tieu-hoa/ung-thu-dai-trang-dau-hieu-nguyen-nhan-nguy-co/"),
  C("Xuất huyết tiêu hóa", ["nhieu-mau"], "Ra nhiều máu, choáng váng, phân đen như bã cà phê.", "115", "Gọi 115."),
 ],
 "refs": ["ng12", "cg141"]})

S.append({"id": "tieu-buot", "name": "Tiểu buốt, tiểu rắt", "icon": "drop", "area": "Tiết niệu",
 "intro": "Ở phụ nữ, tiểu buốt và tiểu rắt thường do viêm bàng quang. Nam giới, người mang thai hoặc có sốt cần đi khám.",
 "features": [F("nu", "Phụ nữ, không sốt, không đau lưng"), F("sot-lung", "Sốt, rét run, đau hông lưng"), F("tieu-mau", "Nước tiểu có máu, đau quặn hông lưng"),
  F("nam-gia", "Nam giới lớn tuổi, tiểu yếu, tiểu đêm"), F("dich", "Tiết dịch bất thường, mới có bạn tình mới"), F("thai", "Đang mang thai")],
 "conditions": [
  C("Viêm bàng quang", ["nu"], "Tiểu buốt, tiểu rắt, đau hạ vị, không sốt.", "hen", "Uống đủ nước, đi khám để xét nghiệm nước tiểu và dùng kháng sinh nếu cần."),
  C("Viêm thận – bể thận", ["sot-lung"], "Sốt, rét run, đau hông lưng, có thể nôn.", "24h", "Đi khám trong ngày; gọi 115 nếu lơ mơ, tụt huyết áp."),
  C("Sỏi tiết niệu", ["tieu-mau"], "Cơn đau quặn thận, tiểu máu.", "24h", "Đi khám trong ngày."),
  C("Phì đại tuyến tiền liệt, viêm tuyến tiền liệt", ["nam-gia"], "Tiểu yếu, tiểu đêm, tiểu không hết.", "hen", "Đi khám tiết niệu; bí tiểu hoàn toàn cần đến cấp cứu."),
  C("Bệnh lây truyền qua đường tình dục", ["dich"], "Tiểu buốt kèm tiết dịch niệu đạo hoặc âm đạo.", "hen", "Đi khám; báo bạn tình cùng khám."),
  C("Nhiễm khuẩn tiết niệu khi mang thai", ["thai"], "Cần điều trị sớm để tránh biến chứng cho mẹ và thai.", "24h", "Đi khám trong ngày."),
 ],
 "refs": ["ng109"]})

S.append({"id": "dau-lung", "name": "Đau lưng", "icon": "bone", "area": "Cơ xương khớp",
 "intro": "Hơn 90% đau thắt lưng cấp là không đặc hiệu, cải thiện trong vài tuần với vận động nhẹ nhàng. Cần nhận ra dấu hiệu chèn ép tủy – chùm đuôi ngựa.",
 "features": [F("mang-vac", "Sau mang vác, cúi người, đau khu trú ở lưng"), F("lan-chan", "Đau lan xuống mông, chân, tê bì"), F("cung-sang", "Cứng lưng buổi sáng trên 30 phút, người trẻ"),
  F("tieu-buot", "Sốt, tiểu buốt, đau hông lưng một bên"), F("ung-thu", "Tiền sử ung thư, sụt cân, đau cả khi nằm nghỉ"),
  F("duoi-ngua", "Tê vùng hậu môn – sinh dục, bí tiểu hoặc tiểu không tự chủ", True), F("yeu-chan", "Yếu hai chân tiến triển", True)],
 "conditions": [
  C("Đau thắt lưng cấp không đặc hiệu", ["mang-vac"], "Đau cơ lưng sau vận động, không lan.", "nha", "Duy trì vận động nhẹ, tránh nằm lâu, giảm đau đơn giản. Đi khám nếu không đỡ sau 2–4 tuần."),
  C("Thoát vị đĩa đệm, đau thần kinh tọa", ["lan-chan"], "Đau lan theo rễ thần kinh xuống chân, tê bì.", "hen", "Đi khám; đa số cải thiện với điều trị bảo tồn."),
  C("Viêm cột sống dính khớp", ["cung-sang"], "Đau, cứng lưng về sáng, đỡ khi vận động, khởi phát trước 45 tuổi.", "hen", "Đi khám cơ xương khớp."),
  C("Viêm thận – bể thận, sỏi thận", ["tieu-buot"], "Đau hông lưng kèm sốt, tiểu buốt.", "24h", "Đi khám trong ngày."),
  C("Bệnh lý nghiêm trọng cột sống (ung thư di căn, nhiễm khuẩn)", ["ung-thu"], "Đau tăng dần, đau đêm, sụt cân, có tiền sử ung thư.", "24h", "Đi khám sớm."),
  C("Hội chứng chùm đuôi ngựa", ["duoi-ngua", "yeu-chan"], "Tê vùng yên ngựa, rối loạn tiểu tiện, yếu chân.", "115", "Đến cấp cứu ngay."),
 ],
 "refs": ["ng59", "ng12"]})

S.append({"id": "dau-khop", "name": "Đau, sưng khớp", "icon": "bone", "area": "Cơ xương khớp",
 "intro": "Đau khớp ở người lớn tuổi thường do thoái hóa. Sưng nóng đỏ đột ngột một khớp cần khám sớm để loại trừ viêm khớp nhiễm khuẩn.",
 "features": [F("van-dong", "Đau khi vận động, đỡ khi nghỉ, trên 45 tuổi, khớp gối"), F("ngon-cai", "Sưng nóng đỏ đau dữ dội ngón chân cái, sau bữa nhậu"),
  F("doi-xung", "Sưng đau nhiều khớp nhỏ hai bàn tay, cứng khớp buổi sáng trên 30 phút"), F("chan-thuong", "Sau chấn thương, bong gân"),
  F("sot-khop", "Một khớp sưng nóng đỏ kèm sốt", True)],
 "conditions": [
  C("Thoái hóa khớp", ["van-dong"], "Đau tăng khi vận động, cứng khớp sáng ngắn dưới 30 phút.", "hen", "Tập vận động, giảm cân, giảm đau đơn giản; đi khám để được tư vấn."),
  C("Gút (gout)", ["ngon-cai"], "Cơn sưng nóng đỏ đau dữ dội, thường ngón chân cái, khởi phát về đêm.", "24h", "Đi khám để điều trị cơn và xét nghiệm acid uric."),
  C("Viêm khớp dạng thấp", ["doi-xung"], "Viêm nhiều khớp nhỏ đối xứng, cứng khớp buổi sáng kéo dài.", "hen", "Đi khám cơ xương khớp sớm; điều trị sớm giúp tránh biến dạng khớp."),
  C("Chấn thương phần mềm, bong gân", ["chan-thuong"], "Đau sưng sau chấn thương.", "nha", "Nghỉ, chườm lạnh, băng ép, kê cao; đi khám nếu không chịu lực được."),
  C("Viêm khớp nhiễm khuẩn", ["sot-khop"], "Một khớp sưng nóng đỏ, sốt, không cử động được.", "115", "Đến cấp cứu ngay."),
 ],
 "refs": ["ng226", "ng219", "ng100"]})

S.append({"id": "phat-ban", "name": "Phát ban, ngứa", "icon": "skin", "area": "Da liễu",
 "intro": "Đa số phát ban là lành tính, nhưng ban kèm sốt cao, ban xuất huyết hoặc sưng môi lưỡi cần được xử trí ngay.",
 "features": [F("tung-dam", "Sẩn phù từng đám, ngứa, thay đổi trong vài giờ"), F("kho-ngua", "Da khô, ngứa, mảng đỏ ở khuỷu, khoeo, mặt (trẻ em)"), F("tiep-xuc", "Ngứa đỏ đúng chỗ tiếp xúc hóa chất, mỹ phẩm"),
  F("sot-ban", "Sốt rồi nổi ban, mùa mưa"), F("bong-nuoc", "Bóng nước ở tay, chân, miệng (trẻ nhỏ)"),
  F("phu-moi", "Sưng môi, lưỡi, họng, khó thở", True), F("ban-xh", "Ban đỏ tím không mất khi ấn ly thủy tinh, kèm sốt", True), F("bong-da", "Bong tróc da, loét miệng, mắt sau khi dùng thuốc", True)],
 "conditions": [
  C("Mề đay cấp", ["tung-dam"], "Sẩn phù ngứa, mất trong 24 giờ, có thể do thức ăn, thuốc, nhiễm virus.", "nha", "Tránh yếu tố nghi ngờ, thuốc kháng histamin; đi khám nếu tái diễn."),
  C("Viêm da cơ địa (chàm)", ["kho-ngua"], "Da khô, ngứa, mảng đỏ tái phát.", "hen", "Dưỡng ẩm thường xuyên, đi khám để được hướng dẫn thuốc bôi."),
  C("Viêm da tiếp xúc", ["tiep-xuc"], "Ngứa đỏ giới hạn ở vùng tiếp xúc.", "nha", "Tránh chất gây kích ứng; đi khám nếu lan rộng."),
  C("Sốt phát ban, sốt xuất huyết", ["sot-ban"], "Sốt kèm ban; sốt xuất huyết có ban xuất huyết, chảy máu chân răng.", "24h", "Đi khám để xét nghiệm."),
  C("Tay chân miệng", ["bong-nuoc"], "Bóng nước ở lòng bàn tay, bàn chân, loét miệng.", "24h", "Đi khám; theo dõi dấu hiệu thần kinh."),
  C("Phản vệ, nhiễm khuẩn huyết do não mô cầu, phản ứng thuốc nặng", ["phu-moi", "ban-xh", "bong-da"], "Sưng môi lưỡi, khó thở, ban xuất huyết kèm sốt, bong da sau dùng thuốc.", "115", "Gọi 115 ngay."),
 ],
 "refs": ["cg57", "cg134", "ng240", "who-dengue"]})

out = {
 "updated": "2026-12-16",
 "levels": LEVELS,
 "refs": {k: {"title": t, "url": u} for k, (t, u) in REFS.items()},
 "symptoms": S,
}
# kiểm tra: mọi match phải là id đặc điểm có thật; mọi ref có trong REFS
for s in S:
    ids = {f["id"] for f in s["features"]}
    for c in s["conditions"]:
        bad = set(c["match"]) - ids
        assert not bad, (s["id"], c["name"], bad)
        assert c["level"] in LEVELS
    for r in s["refs"]:
        assert r in REFS, r
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "trieu-chung.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", len(S), "triệu chứng", sum(len(s["conditions"]) for s in S), "bệnh cảnh")
