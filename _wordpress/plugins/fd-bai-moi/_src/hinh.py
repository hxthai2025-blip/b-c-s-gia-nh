# -*- coding: utf-8 -*-
"""Sinh hình minh họa SVG cho bài mới (tự vẽ, không dùng ảnh có bản quyền). Chạy: python3 _src/hinh.py"""
import pathlib
from html import escape as e
OUT = pathlib.Path(__file__).resolve().parents[1] / "img"
FONT = "'Be Vietnam Pro','Segoe UI',Roboto,Arial,sans-serif"
NAVY, INK, MUTED = "#123D68", "#0D2E4F", "#4A5C70"

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{e(title)}" font-family="{FONT}">'
            f'<title>{e(title)}</title><rect width="{w}" height="{h}" rx="28" fill="#F5F9FD"/>{body}</svg>')

def t(x, y, s, size=24, w=400, fill=INK, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{e(s)}</text>'

def lines(x, y, arr, size=22, gap=30, w=400, fill=MUTED, anchor="start"):
    return "".join(t(x, y + i * gap, s, size, w, fill, anchor) for i, s in enumerate(arr))

def head(w, title, sub, size=32):
    return t(40, 66, title, size, 800, NAVY) + (t(40, 102, sub, 20, 400, MUTED) if sub else "")

def foot(w, h, src):
    return t(40, h - 26, src, 16, 400, "#7A8A9B")

files = {}

# ---------- 1. Phân loại huyết áp ----------
W, H = 760, 760
rows = [("Bình thường", "Dưới 120", "và dưới 80", "#12B76A", "#E8F8F0"),
        ("Huyết áp tăng", "120–129", "và dưới 80", "#9ACD32", "#F3F9E6"),
        ("Tăng huyết áp|độ 1", "130–139", "hoặc 80–89", "#F79009", "#FFF4E5"),
        ("Tăng huyết áp|độ 2", "Từ 140", "hoặc từ 90", "#E5484D", "#FFECEE"),
        ("Tăng huyết áp|nặng", "Trên 180", "và/hoặc trên 120", "#9F1239", "#FDE7EF")]
b = head(W, "Huyết áp bao nhiêu là cao?", "Đo tại phòng khám, người lớn, đơn vị mmHg (AHA/ACC 2025)")
b += t(330, 150, "Tâm thu (số trên)", 18, 700, MUTED) + t(530, 150, "Tâm trương (số dưới)", 18, 700, MUTED)
for i, (n, s, d, c, bg) in enumerate(rows):
    y = 170 + i * 92
    b += f'<rect x="40" y="{y}" width="680" height="78" rx="16" fill="{bg}"/><rect x="40" y="{y}" width="10" height="78" rx="5" fill="{c}"/>'
    b += lines(66, y + (34 if "|" in n else 46), n.split("|"), 19, 24, 700, INK) + t(330, y + 49, s, 26, 800, c) + t(530, y + 48, d, 21, 600, INK)
b += f'<rect x="40" y="640" width="680" height="70" rx="16" fill="#fff" stroke="#D7E6F2"/>'
b += lines(60, 668, ["Hai số thuộc hai mức khác nhau: lấy mức cao hơn.", "Chẩn đoán cần dựa trên nhiều lần đo, tốt nhất có thêm đo tại nhà."], 17, 26)
files["ha-phan-loai.svg"] = svg(W, H, b + foot(W, H + 0, ""), "Bảng phân loại huyết áp ở người lớn")

# ---------- 2. Đo huyết áp tại nhà ----------
W, H = 760, 900
steps = [("1", "Chuẩn bị", ["Không cà phê, thuốc lá, tập thể dục", "trong 30 phút trước khi đo; đi tiểu trước."]),
         ("2", "Ngồi nghỉ 5 phút", ["Lưng tựa ghế, hai bàn chân chạm sàn,", "không bắt chéo chân, không nói chuyện."]),
         ("3", "Tay đặt ngang tim", ["Đặt cánh tay lên bàn, quấn băng đo vào", "cánh tay trần, mép dưới trên khuỷu 2–3 cm."]),
         ("4", "Đo 2 lần, cách 1 phút", ["Ghi cả hai kết quả. Dùng máy đo bắp tay", "đã được kiểm định, không dùng máy cổ tay."]),
         ("5", "Sáng và tối, 7 ngày", ["Buổi sáng đo trước khi uống thuốc và ăn sáng.", "Mang bảng ghi cho bác sĩ xem."])]
b = head(W, "Đo huyết áp tại nhà đúng cách", "5 bước giúp kết quả chính xác")
for i, (n, ti, de) in enumerate(steps):
    y = 140 + i * 140
    b += f'<rect x="40" y="{y}" width="680" height="120" rx="20" fill="#fff" stroke="#D7E6F2"/>'
    b += f'<circle cx="98" cy="{y+60}" r="34" fill="{NAVY}"/>' + t(98, y + 72, n, 32, 800, "#fff", "middle")
    b += t(156, y + 46, ti, 25, 800, INK) + lines(156, y + 78, de, 19, 26)
b += f'<rect x="40" y="842" width="680" height="34" rx="10" fill="#E6F3FC"/>' + t(380, 866, "Trung bình đo tại nhà từ 130/80 mmHg trở lên: nên đi khám (AHA/ACC 2025)", 17, 600, NAVY, "middle")
files["ha-do-tai-nha.svg"] = svg(W, H + 10, b, "Năm bước đo huyết áp tại nhà")

# ---------- 3. Lối sống hạ huyết áp ----------
W, H = 760, 820
items = [("#E5484D", "Ăn nhạt", ["Muối dưới 5 g/ngày (khoảng 1 thìa cà phê),", "tính cả nước mắm, bột canh, mì gói, đồ hộp."]),
         ("#12B76A", "Nhiều rau, trái cây, ngũ cốc nguyên hạt", ["Kiểu ăn DASH; người bệnh thận hỏi bác sĩ", "trước khi tăng thực phẩm nhiều kali."]),
         ("#2D9CDB", "Vận động 150 phút mỗi tuần", ["Đi bộ nhanh, đạp xe, bơi; thêm bài tập", "sức bền 2–3 buổi mỗi tuần."]),
         ("#8E6BD8", "Giữ cân nặng hợp lý", ["Giảm cân nếu thừa cân; vòng eo", "nam dưới 90 cm, nữ dưới 80 cm."]),
         ("#F79009", "Hạn chế rượu bia, bỏ thuốc lá", ["Tốt nhất là không uống rượu bia;", "bỏ thuốc lá để giảm nguy cơ tim mạch."]),
         ("#4F6BED", "Ngủ đủ, giảm căng thẳng", ["Ngủ 7–9 giờ; ngáy to, ngưng thở khi ngủ", "nên đi khám."])]
b = head(W, "6 thay đổi lối sống giúp hạ huyết áp", "Áp dụng cho mọi người, kể cả khi đang uống thuốc")
for i, (c, ti, de) in enumerate(items):
    y = 140 + i * 110
    b += f'<rect x="40" y="{y}" width="680" height="96" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="12" height="96" rx="6" fill="{c}"/>'
    b += f'<circle cx="100" cy="{y+48}" r="24" fill="{c}" opacity=".15"/><circle cx="100" cy="{y+48}" r="10" fill="{c}"/>'
    b += t(140, y + 40, ti, 22, 800, INK) + lines(140, y + 68, de, 18, 22)
files["ha-loi-song.svg"] = svg(W, H, b, "Sáu thay đổi lối sống giúp hạ huyết áp")

# ---------- 4. Chẩn đoán đái tháo đường ----------
W, H = 760, 700
b = head(W, "Chỉ số chẩn đoán đái tháo đường", "Theo Hiệp hội Đái tháo đường Hoa Kỳ (ADA), Standards of Care 2027")
cols = [("Bình thường", "#12B76A"), ("Tiền đái tháo đường", "#F79009"), ("Đái tháo đường", "#E5484D")]
for j, (n, c) in enumerate(cols):
    x = 290 + j * 145
    b += f'<rect x="{x}" y="132" width="138" height="56" rx="12" fill="{c}"/>'
    b += lines(x + 69, 156, n.split(" ", 1) if len(n) > 12 else [n], 16, 20, 700, "#fff", "middle") if len(n) > 12 else t(x + 69, 167, n, 17, 700, "#fff", "middle")
tests = [("Đường huyết đói", "(nhịn ăn ≥ 8 giờ)", ["Dưới 100 mg/dL", "100–125", "Từ 126"], ["< 5,6 mmol/L", "5,6–6,9", "≥ 7,0"]),
         ("HbA1c", "(trung bình 3 tháng)", ["Dưới 5,7%", "5,7–6,4%", "Từ 6,5%"], ["", "", ""]),
         ("Nghiệm pháp 75 g", "(2 giờ sau uống glucose)", ["Dưới 140 mg/dL", "140–199", "Từ 200"], ["< 7,8 mmol/L", "7,8–11,0", "≥ 11,1"])]
for i, (n, sub, v, m) in enumerate(tests):
    y = 206 + i * 120
    b += f'<rect x="40" y="{y}" width="680" height="106" rx="16" fill="#fff" stroke="#D7E6F2"/>'
    b += t(58, y + 44, n, 19, 800, INK) + t(58, y + 72, sub, 15, 400, MUTED)
    for j in range(3):
        x = 290 + j * 145 + 69
        b += t(x, y + 50, v[j], 19, 700, cols[j][1], "middle") + (t(x, y + 78, m[j], 15, 400, MUTED, "middle") if m[j] else "")
b += f'<rect x="40" y="572" width="680" height="96" rx="16" fill="#FFF4E5"/>'
b += lines(60, 604, ["Đường huyết bất kỳ từ 200 mg/dL (11,1 mmol/L) kèm khát nhiều, tiểu nhiều,", "sụt cân cũng đủ để chẩn đoán. Các trường hợp khác cần xét nghiệm lại", "lần hai để khẳng định."], 17, 24, 400, INK)
files["dtd-chan-doan.svg"] = svg(W, H, b, "Bảng chỉ số chẩn đoán đái tháo đường và tiền đái tháo đường")

# ---------- 5. Đĩa ăn ----------
W, H = 760, 640
b = head(W, "Phương pháp “đĩa ăn”", "Cho người đái tháo đường: đĩa khoảng 23 cm, mỗi bữa chính")
cx, cy, r = 225, 370, 170
b += f'<circle cx="{cx}" cy="{cy}" r="{r+14}" fill="#fff" stroke="#D7E6F2" stroke-width="3"/>'
b += f'<path d="M{cx} {cy} L{cx} {cy-r} A{r} {r} 0 0 0 {cx} {cy+r} Z" fill="#3FA34D"/>'
b += f'<path d="M{cx} {cy} L{cx} {cy-r} A{r} {r} 0 0 1 {cx+r} {cy} Z" fill="#E5484D"/>'
b += f'<path d="M{cx} {cy} L{cx+r} {cy} A{r} {r} 0 0 1 {cx} {cy+r} Z" fill="#F0A52B"/>'
b += t(cx - 95, cy + 6, "1/2", 40, 800, "#fff", "middle") + t(cx + 75, cy - 62, "1/4", 32, 800, "#fff", "middle") + t(cx + 75, cy + 84, "1/4", 32, 800, "#fff", "middle")
b += f'<rect x="460" y="180" width="26" height="26" rx="6" fill="#3FA34D"/>' + t(496, 200, "Rau không chứa tinh bột", 19, 800, INK) + lines(496, 228, ["rau xanh, bắp cải, cà chua,", "dưa leo, bí xanh, nấm"], 16, 22)
b += f'<rect x="460" y="300" width="26" height="26" rx="6" fill="#E5484D"/>' + t(496, 320, "Chất đạm", 19, 800, INK) + lines(496, 348, ["cá, thịt nạc, trứng,", "đậu phụ, các loại đậu"], 16, 22)
b += f'<rect x="460" y="420" width="26" height="26" rx="6" fill="#F0A52B"/>' + t(496, 440, "Tinh bột", 19, 800, INK) + lines(496, 468, ["ưu tiên gạo lứt, khoai,", "bánh mì nguyên cám"], 16, 22)
b += f'<rect x="40" y="588" width="680" height="36" rx="10" fill="#E6F3FC"/>' + t(380, 612, "Uống nước lọc thay nước ngọt; trái cây ăn cả miếng, không ép lấy nước.", 16, 600, NAVY, "middle")
files["dtd-dia-an.svg"] = svg(W, H, b, "Phương pháp đĩa ăn: một nửa rau, một phần tư đạm, một phần tư tinh bột")

# ---------- 6. Kiểm tra định kỳ ----------
W, H = 760, 700
items = [("#E5484D", "Mỗi 3–6 tháng", ["HbA1c (3 tháng nếu chưa đạt mục tiêu)", "Huyết áp mỗi lần khám, mục tiêu dưới 130/80"]),
         ("#2D9CDB", "Mắt: mỗi năm", ["Khám đáy mắt để phát hiện sớm bệnh võng mạc", "(có thể 1–2 năm/lần nếu nhiều lần bình thường)"]),
         ("#3FA34D", "Thận: mỗi năm", ["Xét nghiệm albumin niệu và chức năng thận (eGFR)", ""]),
         ("#8E6BD8", "Bàn chân: mỗi năm", ["Kiểm tra cảm giác, mạch, vết loét", "Tự xem bàn chân mỗi ngày ở nhà"]),
         ("#F79009", "Mỡ máu: lúc chẩn đoán và định kỳ", ["Nhiều người cần thuốc statin", "để bảo vệ tim mạch"])]
b = head(W, "Lịch kiểm tra cho người đái tháo đường type 2", "Phát hiện sớm biến chứng ở mắt, thận, bàn chân, tim mạch")
for i, (c, ti, de) in enumerate(items):
    y = 140 + i * 108
    b += f'<rect x="40" y="{y}" width="680" height="94" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="12" height="94" rx="6" fill="{c}"/>'
    b += t(72, y + 38, ti, 22, 800, INK) + lines(72, y + 66, [d for d in de if d], 17, 22)
files["dtd-kiem-tra.svg"] = svg(W, H, b, "Lịch kiểm tra định kỳ cho người đái tháo đường type 2")

# ---------- 7. Cúm hay cảm lạnh ----------
W, H = 760, 700
rows = [("Khởi phát", "Đột ngột, vài giờ", "Từ từ"), ("Sốt", "Thường sốt cao 38–40°C", "Ít khi, sốt nhẹ"),
        ("Đau nhức cơ, mệt", "Nhiều, rõ rệt", "Nhẹ"), ("Ớn lạnh, đau đầu", "Thường gặp", "Ít gặp"),
        ("Hắt hơi, nghẹt mũi", "Có thể có", "Thường gặp"), ("Ho, đau họng", "Thường gặp", "Thường gặp"),
        ("Biến chứng nặng", "Có thể (viêm phổi…)", "Hiếm")]
b = head(W, "Cúm hay cảm lạnh?", "Hai bệnh đều do virus, nhưng cúm thường nặng hơn")
b += f'<rect x="300" y="128" width="200" height="50" rx="12" fill="#E5484D"/>' + t(400, 161, "Cúm", 22, 800, "#fff", "middle")
b += f'<rect x="520" y="128" width="200" height="50" rx="12" fill="#2D9CDB"/>' + t(620, 161, "Cảm lạnh", 22, 800, "#fff", "middle")
for i, (a, x1, x2) in enumerate(rows):
    y = 190 + i * 66
    b += f'<rect x="40" y="{y}" width="680" height="56" rx="12" fill="{"#fff" if i % 2 == 0 else "#EEF5FB"}"/>'
    b += t(58, y + 36, a, 19, 700, INK) + t(400, y + 36, x1, 18, 600, "#B42318", "middle") + t(620, y + 36, x2, 18, 400, INK, "middle")
b += t(40, 680, "Chỉ xét nghiệm mới phân biệt chắc chắn; bảng chỉ để tham khảo.", 16, 400, "#7A8A9B")
files["cum-so-sanh.svg"] = svg(W, H, b, "Bảng so sánh cúm và cảm lạnh")

# ---------- 8. Nhóm nguy cơ cao ----------
W, H = 760, 660
grp = [("#E5484D", "Người từ 65 tuổi"), ("#F79009", "Trẻ dưới 5 tuổi, nhất là dưới 2 tuổi"), ("#D63384", "Phụ nữ mang thai và 2 tuần sau sinh"),
       ("#2D9CDB", "Bệnh mạn tính: hen, COPD, tim, thận, gan, đái tháo đường"), ("#3FA34D", "Suy giảm miễn dịch, đang hóa trị"), ("#8E6BD8", "Béo phì nặng (BMI từ 40)"), ("#4F6BED", "Người sống ở viện dưỡng lão")]
b = head(W, "Ai dễ bị cúm nặng?", "Nhóm này nên đi khám sớm khi có triệu chứng và tiêm vắc xin hằng năm")
for i, (c, n) in enumerate(grp):
    y = 136 + i * 68
    b += f'<rect x="40" y="{y}" width="680" height="56" rx="14" fill="#fff" stroke="#D7E6F2"/><circle cx="76" cy="{y+28}" r="14" fill="{c}"/>'
    b += t(106, y + 36, n, 19, 600, INK)
b += t(40, 640, "Theo IDSA 2018 (Uyeki và cộng sự).", 16, 400, "#7A8A9B")
files["cum-nguy-co.svg"] = svg(W, H, b, "Các nhóm người dễ bị cúm nặng")

# ---------- 9. Dấu hiệu cần đi viện ----------
W, H = 760, 760
ad = ["Khó thở, thở nhanh", "Đau hoặc tức ngực kéo dài", "Lú lẫn, lơ mơ, co giật", "Sốt cao trên 3 ngày hoặc sốt lại sau khi đã đỡ", "Bệnh mạn tính nặng lên", "Không đi tiểu, chóng mặt khi đứng"]
ch = ["Thở nhanh, rút lõm lồng ngực, môi tím", "Không chịu uống, không bú, không đi tiểu 8 giờ", "Li bì, khó đánh thức, quấy khóc không dỗ được", "Co giật", "Sốt kèm phát ban", "Trẻ dưới 3 tháng tuổi sốt từ 38°C"]
b = head(W, "Khi bị cúm, đi viện ngay nếu có", "Gọi 115 hoặc đến cơ sở y tế gần nhất")
b += f'<rect x="40" y="132" width="330" height="560" rx="20" fill="#fff" stroke="#F7B4AE"/>' + f'<rect x="40" y="132" width="330" height="56" rx="20" fill="#E5484D"/>' + t(205, 169, "Người lớn", 22, 800, "#fff", "middle")
b += f'<rect x="390" y="132" width="330" height="560" rx="20" fill="#fff" stroke="#F7B4AE"/>' + f'<rect x="390" y="132" width="330" height="56" rx="20" fill="#E5484D"/>' + t(555, 169, "Trẻ em", 22, 800, "#fff", "middle")
import textwrap
def block(x, arr):
    out, y = "", 222
    for s in arr:
        ws = textwrap.wrap(s, 26)
        out += f'<circle cx="{x+20}" cy="{y-6}" r="6" fill="#E5484D"/>' + lines(x + 36, y, ws, 18, 24, 600, INK)
        y += 24 * len(ws) + 26
    return out
b += block(52, ad) + block(402, ch)
b += t(40, 730, "Danh sách đầy đủ: bacsi115.com/dau-hieu-nguy-hiem/", 16, 600, NAVY)
files["cum-dau-hieu-nguy-hiem.svg"] = svg(W, H, b, "Dấu hiệu nguy hiểm khi bị cúm ở người lớn và trẻ em")


# ---------- 10. Bậc thang điều trị thoái hóa khớp gối (tóm tắt mục 6–8 của bài) ----------
W, H = 760, 760
tiers = [  # từ đỉnh xuống đáy
    ("#9F1239", "#FDE7EF", "Phẫu thuật thay khớp gối", ["Khi đau, hạn chế vận động nặng và điều trị", "không phẫu thuật không còn hiệu quả"]),
    ("#F79009", "#FFF4E5", "Tiêm nội khớp", ["Chỉ cân nhắc ở một số trường hợp,", "không phải điều trị đầu tay"]),
    ("#2D9CDB", "#E6F3FC", "Thuốc", ["Ưu tiên NSAID dạng bôi; NSAID uống khi cần,", "cân nhắc nguy cơ dạ dày, thận, tim mạch"]),
    ("#12B76A", "#E8F8F0", "Nền tảng cho mọi người bệnh", ["Hiểu bệnh và tự quản lý · Tập luyện, phục hồi chức năng", "Kiểm soát cân nặng · Dụng cụ hỗ trợ khi cần"]),
]
b = head(W, "Các bậc điều trị thoái hóa khớp gối", "Đi từ nền tảng lên; bậc trên không thay thế bậc dưới")
for i, (c, bg, ti, de) in enumerate(tiers):
    inset = (3 - i) * 46
    x, y, w = 40 + inset, 140 + i * 132, 680 - 2 * inset
    b += f'<rect x="{x}" y="{y}" width="{w}" height="116" rx="18" fill="{bg}" stroke="{c}" stroke-opacity=".35"/>'
    b += f'<rect x="{x}" y="{y}" width="12" height="116" rx="6" fill="{c}"/>'
    b += t(380, y + 42, ti, 23, 800, c if i < 3 else "#0B7A47", "middle") + lines(380, y + 72, de, 17, 24, 400, INK, "middle")
b += f'<rect x="40" y="680" width="680" height="44" rx="12" fill="#fff" stroke="#D7E6F2"/>'
b += t(380, 708, "Kế hoạch điều trị cần cá thể hóa, trao đổi với bác sĩ", 17, 600, NAVY, "middle")
files["thkg-bac-dieu-tri.svg"] = svg(W, H, b, "Các bậc điều trị thoái hóa khớp gối")


# ======================= ĐỢT 2: mỡ máu, hen, đột quỵ, viêm phổi =======================
RED, ORG, GRN, BLU, PUR = "#E5484D", "#F79009", "#12B76A", "#2D9CDB", "#8E6BD8"

def card(x, y, w, h, c, bg="#fff"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{bg}" stroke="#D7E6F2"/><rect x="{x}" y="{y}" width="12" height="{h}" rx="6" fill="{c}"/>'

# ---- 11. Đọc kết quả mỡ máu ----
W, H = 760, 860
rows = [(NAVY, "LDL-C", "“cholesterol xấu”", ["Mục tiêu chính của điều trị.", "Càng thấp, nguy cơ xơ vữa càng giảm."]),
        (GRN, "HDL-C", "“cholesterol tốt”", ["Cao thường có lợi, nhưng không dùng", "thuốc chỉ để nâng HDL."]),
        (ORG, "Triglycerid (TG)", "", ["Tăng do đường, tinh bột, rượu bia, béo bụng.", "Từ 500 mg/dL (5,6 mmol/L): nguy cơ viêm tụy."]),
        (BLU, "Non-HDL-C", "= Cholesterol toàn phần − HDL", ["Gồm mọi hạt gây xơ vữa;", "hữu ích khi triglycerid cao."]),
        (PUR, "Lp(a)", "lipoprotein(a)", ["Chủ yếu do di truyền, ít thay đổi theo lối sống.", "Nên đo ít nhất một lần trong đời."])]
b = head(W, "Đọc kết quả xét nghiệm mỡ máu", "Các chỉ số thường gặp và ý nghĩa")
for i, (c, n, sub, de) in enumerate(rows):
    y = 130 + i * 122
    b += card(40, y, 680, 108, c) + t(70, y + 44, n, 24, 800, c) + t(70, y + 74, sub, 16, 400, MUTED)
    b += lines(330, y + 46, de, 18, 26, 400, INK)
b += f'<rect x="40" y="748" width="680" height="76" rx="14" fill="#E6F3FC"/>'
b += lines(380, 778, ["Đổi đơn vị: LDL/HDL/cholesterol (mmol/L) × 38,67 = mg/dL", "Triglycerid (mmol/L) × 88,5 = mg/dL"], 17, 26, 600, NAVY, "middle")
files["mm-chi-so.svg"] = svg(W, H, b, "Các chỉ số trong xét nghiệm mỡ máu")

# ---- 12. Mục tiêu LDL-C theo nguy cơ (ESC/EAS) ----
W, H = 760, 800
tiers = [(RED, "#FFECEE", "Nguy cơ rất cao", "Dưới 1,4 mmol/L", "(dưới 55 mg/dL) và giảm ≥ 50%", ["Đã có bệnh tim mạch do xơ vữa:", "nhồi máu cơ tim, đột quỵ nhồi máu", "não, bệnh động mạch ngoại biên…"]),
         (ORG, "#FFF4E5", "Nguy cơ cao", "Dưới 1,8 mmol/L", "(dưới 70 mg/dL) và giảm ≥ 50%", ["Ví dụ: tăng cholesterol gia đình,", "đái tháo đường lâu năm hoặc kèm", "yếu tố nguy cơ, bệnh thận mạn vừa"]),
         (BLU, "#E6F3FC", "Nguy cơ trung bình", "Dưới 2,6 mmol/L", "(dưới 100 mg/dL)", ["Ví dụ: người trẻ mới mắc đái tháo", "đường, không có yếu tố nguy cơ khác"]),
         (GRN, "#E8F8F0", "Nguy cơ thấp", "Dưới 3,0 mmol/L", "(dưới 116 mg/dL)", ["Nguy cơ tim mạch 10 năm thấp", "theo thang điểm của bác sĩ"])]
b = head(W, "Mục tiêu LDL-C theo mức nguy cơ", "Theo Hội Tim mạch châu Âu và Hội Xơ vữa động mạch châu Âu (ESC/EAS)")
for i, (c, bg, n, v, v2, de) in enumerate(tiers):
    y = 130 + i * 146
    b += card(40, y, 680, 132, c, bg) + t(70, y + 40, n, 22, 800, c) + t(70, y + 76, v, 24, 800, INK) + t(70, y + 104, v2, 16, 600, MUTED)
    b += lines(372, y + 42, de, 16, 24, 400, INK)
b += t(380, 740, "Mức nguy cơ do bác sĩ đánh giá; không tự xếp loại để bỏ thuốc.", 17, 600, NAVY, "middle")
b += t(380, 768, "ESC/EAS 2019, cập nhật 2025", 15, 400, "#7A8A9B", "middle")
files["mm-muc-tieu-ldl.svg"] = svg(W, H, b, "Mục tiêu LDL-C theo mức nguy cơ tim mạch")

# ---- 13. Các bước điều trị hạ LDL-C ----
W, H = 760, 720
steps = [(GRN, "Nền tảng: lối sống", ["Ăn ít mỡ bão hòa, đồ chiên, thịt chế biến; nhiều rau, cá, đậu, hạt;", "vận động đều; bỏ thuốc lá; giữ cân nặng; hạn chế rượu bia"]),
         (BLU, "Statin", ["Thuốc hàng đầu, giảm biến cố tim mạch đã được chứng minh;", "liều theo mức nguy cơ và mức LDL-C cần giảm"]),
         (PUR, "Thêm ezetimibe", ["Khi chưa đạt mục tiêu dù đã dùng statin liều dung nạp tối đa;", "có thể phối hợp sớm ở người nguy cơ rất cao"]),
         (RED, "Thuốc nhóm PCSK9 hoặc acid bempedoic", ["Kháng thể PCSK9, inclisiran khi vẫn chưa đạt mục tiêu;", "acid bempedoic cho người không dung nạp statin"])]
b = head(W, "Các bước điều trị hạ LDL-C", "Bác sĩ chọn bước khởi đầu tùy mức nguy cơ")
for i, (c, n, de) in enumerate(steps):
    y = 130 + i * 132
    b += card(40, y, 680, 116, c) + f'<circle cx="92" cy="{y+58}" r="26" fill="{c}"/>' + t(92, y + 68, str(i + 1), 26, 800, "#fff", "middle")
    b += t(136, y + 44, n, 22, 800, INK) + lines(136, y + 74, de, 16, 22, 400, MUTED)
b += f'<rect x="40" y="664" width="680" height="40" rx="12" fill="#E6F3FC"/>' + t(380, 690, "Lối sống vẫn cần duy trì ở mọi bước; không tự ngưng thuốc khi chỉ số đã đẹp.", 16, 600, NAVY, "middle")
files["mm-bac-dieu-tri.svg"] = svg(W, H, b, "Các bước điều trị hạ LDL-C")

# ---- 14. Kế hoạch hành động hen 3 vùng ----
W, H = 760, 800
zones = [(GRN, "#E8F8F0", "VÙNG XANH: kiểm soát tốt", ["Không thức giấc vì ho, khò khè; sinh hoạt, vận động bình thường;", "ít hoặc không cần thuốc cắt cơn"], "Dùng thuốc dự phòng đều như đã kê."),
         (ORG, "#FFF4E5", "VÙNG VÀNG: hen đang nặng lên", ["Ho, khò khè, nặng ngực tăng; thức giấc ban đêm;", "dùng thuốc cắt cơn nhiều hơn thường lệ; đang cảm cúm"], "Làm theo kế hoạch bác sĩ đã ghi; liên hệ bác sĩ sớm."),
         (RED, "#FFECEE", "VÙNG ĐỎ: cơn hen nặng", ["Khó thở nhiều, nói không thành câu; co kéo lồng ngực;", "môi tím, lơ mơ; thuốc cắt cơn không đỡ hoặc đỡ rất ngắn"], "Dùng thuốc cắt cơn theo kế hoạch và GỌI 115 NGAY.")]
b = head(W, "Kế hoạch hành động cho người bị hen", "Mỗi người nên có một bản viết riêng, do bác sĩ ghi tên thuốc và liều")
for i, (c, bg, n, de, act) in enumerate(zones):
    y = 130 + i * 206
    b += card(40, y, 680, 190, c, bg) + t(70, y + 42, n, 22, 800, c)
    b += lines(70, y + 78, de, 17, 26, 400, INK)
    b += f'<rect x="70" y="{y+120}" width="620" height="48" rx="12" fill="#fff"/>' + t(90, y + 151, "→ " + act, 18, 700, c if i else "#0B7A47")
files["hen-ke-hoach.svg"] = svg(W, H, b, "Kế hoạch hành động hen ba vùng xanh, vàng, đỏ")

# ---- 15. Dùng bình xịt định liều với buồng đệm ----
W, H = 760, 900
st = [("Lắc bình, mở nắp", ["Gắn bình xịt vào buồng đệm. Bình mới hoặc lâu không dùng:", "xịt bỏ vài nhát ra ngoài theo hướng dẫn trên hộp."]),
      ("Thở ra hết", ["Ngồi thẳng hoặc đứng, thở ra nhẹ nhàng,", "không thở vào buồng đệm."]),
      ("Ngậm kín đầu buồng đệm", ["Môi khép kín quanh đầu ngậm;", "trẻ nhỏ dùng loại có mặt nạ úp kín mũi miệng."]),
      ("Xịt 1 nhát, rồi hít vào", ["Hít chậm và sâu, hoặc thở bình thường 4–6 nhịp", "qua buồng đệm. Mỗi lần chỉ xịt 1 nhát."]),
      ("Nín thở khoảng 10 giây", ["Nếu cần nhát thứ hai, chờ khoảng 30 giây", "rồi lặp lại từ bước 1."]),
      ("Súc miệng sau thuốc có corticoid", ["Súc miệng, nhổ ra để giảm nấm miệng, khàn tiếng.", "Mang bình theo khi tái khám để bác sĩ xem cách dùng."])]
b = head(W, "Dùng bình xịt định liều với buồng đệm", "Sai kỹ thuật hít là lý do hay gặp khiến hen khó kiểm soát")
for i, (n, de) in enumerate(st):
    y = 140 + i * 122
    b += f'<rect x="40" y="{y}" width="680" height="108" rx="18" fill="#fff" stroke="#D7E6F2"/>'
    b += f'<circle cx="94" cy="{y+54}" r="28" fill="{NAVY}"/>' + t(94, y + 64, str(i + 1), 26, 800, "#fff", "middle")
    b += t(140, y + 42, n, 22, 800, INK) + lines(140, y + 70, de, 16, 22)
files["hen-binh-xit.svg"] = svg(W, H, b, "Sáu bước dùng bình xịt định liều với buồng đệm")

# ---- 16. Thuốc cắt cơn và thuốc dự phòng ----
W, H = 760, 700
b = head(W, "Thuốc cắt cơn và thuốc dự phòng", "Hai vai trò khác nhau; hướng dẫn mới ưu tiên thuốc có corticoid hít")
for j, (c, bg, n, items) in enumerate([
        (BLU, "#E6F3FC", "Thuốc dự phòng (kiểm soát)", ["Corticoid dạng hít (ICS), đơn độc", "hoặc phối hợp thuốc giãn phế quản", "kéo dài", "", "Giảm viêm đường thở, giảm cơn nặng", "", "Dùng đều theo kê đơn, kể cả khi", "đang khỏe"]),
        (ORG, "#FFF4E5", "Thuốc cắt cơn (giảm triệu chứng)", ["Ưu tiên: ICS-formoterol dùng khi cần", "(ví dụ budesonid-formoterol)", "", "Thuốc giãn phế quản tác dụng ngắn", "(salbutamol) không nên dùng đơn độc", "kéo dài mà không có corticoid hít", "", "Phải dùng thường xuyên: báo bác sĩ"])]):
    x = 40 + j * 350
    b += f'<rect x="{x}" y="130" width="330" height="470" rx="20" fill="{bg}"/><rect x="{x}" y="130" width="330" height="60" rx="20" fill="{c}"/>'
    b += t(x + 165, 168, n, 18, 800, "#fff", "middle") + lines(x + 24, 230, items, 17, 30, 500, INK)
b += f'<rect x="40" y="620" width="680" height="52" rx="14" fill="#fff" stroke="#D7E6F2"/>'
b += t(380, 652, "Theo GINA và hướng dẫn NICE/BTS/SIGN 2024 (NG245)", 16, 600, NAVY, "middle")
files["hen-thuoc.svg"] = svg(W, H, b, "So sánh thuốc cắt cơn và thuốc dự phòng hen")

# ---- 17. BE-FAST ----
W, H = 760, 860
bf = [("B", "Balance – Thăng bằng", "Đột ngột chóng mặt, mất thăng bằng, đi loạng choạng"),
      ("E", "Eyes – Mắt", "Đột ngột nhìn mờ, mất thị lực một hoặc hai mắt, nhìn đôi"),
      ("F", "Face – Mặt", "Méo miệng, một bên mặt xệ xuống khi cười"),
      ("A", "Arm – Tay", "Yếu hoặc tê một tay, một chân; giơ hai tay thì một tay rơi xuống"),
      ("S", "Speech – Lời nói", "Nói khó, nói ngọng, nói không rõ hoặc không hiểu lời người khác"),
      ("T", "Time – Thời gian", "Gọi 115 ngay; ghi lại giờ người bệnh còn bình thường lần cuối")]
b = head(W, "Nhận biết đột quỵ: BE-FAST", "Chỉ cần MỘT dấu hiệu xuất hiện đột ngột là phải gọi cấp cứu")
for i, (L, n, de) in enumerate(bf):
    y = 130 + i * 112
    c = RED if L == "T" else NAVY
    b += f'<rect x="40" y="{y}" width="680" height="98" rx="18" fill="{"#FFECEE" if L == "T" else "#fff"}" stroke="#D7E6F2"/>'
    b += f'<rect x="56" y="{y+14}" width="70" height="70" rx="16" fill="{c}"/>' + t(91, y + 64, L, 40, 800, "#fff", "middle")
    b += t(146, y + 42, n, 22, 800, c) + t(146, y + 74, de, 17, 400, INK)
b += t(380, 830, "Aroor S, et al. Stroke 2017 · Gọi 115", 15, 400, "#7A8A9B", "middle")
files["dq-be-fast.svg"] = svg(W, H, b, "Các dấu hiệu đột quỵ theo BE-FAST")

# ---- 18. Nên và không nên khi chờ cấp cứu ----
W, H = 760, 760
b = head(W, "Trong lúc chờ xe cấp cứu", "Những việc nên làm và không nên làm khi nghi đột quỵ")
do = ["Gọi 115, nói rõ “nghi đột quỵ”, địa chỉ", "Ghi giờ người bệnh còn bình", "thường lần cuối", "Cho nằm nghiêng nếu nôn, lơ mơ", "Nới lỏng quần áo, giữ thông thoáng", "Chuẩn bị danh sách thuốc đang dùng,", "nhất là thuốc chống đông", "Ở bên cạnh, theo dõi nhịp thở"]
dont = ["Không cho ăn, uống, kể cả nước", "Không tự cho uống aspirin hay thuốc", "hạ áp (có thể là xuất huyết não)", "Không cạo gió, chích máu ngón tay", "Không tự chở xe máy nếu chờ được xe", "cấp cứu có người hỗ trợ", "Không chờ xem có tự hết hay không"]
for j, (c, bg, n, items) in enumerate([(GRN, "#E8F8F0", "NÊN", do), (RED, "#FFECEE", "KHÔNG NÊN", dont)]):
    x = 40 + j * 350
    b += f'<rect x="{x}" y="130" width="330" height="580" rx="20" fill="{bg}"/><rect x="{x}" y="130" width="330" height="60" rx="20" fill="{c}"/>'
    b += t(x + 165, 170, n, 22, 800, "#fff", "middle") + lines(x + 22, 232, items, 17, 36, 500, INK)
files["dq-trong-luc-cho.svg"] = svg(W, H, b, "Việc nên và không nên làm khi chờ cấp cứu đột quỵ")

# ---- 19. Giờ vàng ----
W, H = 760, 600
b = head(W, "“Giờ vàng” trong đột quỵ nhồi máu não", "Mốc tính từ lúc người bệnh còn bình thường lần cuối")
b += '<rect x="60" y="250" width="640" height="16" rx="8" fill="#E3ECF5"/>'
b += '<rect x="60" y="250" width="140" height="16" rx="8" fill="#E5484D"/><rect x="200" y="250" width="500" height="16" rx="0" fill="#F79009" opacity=".55"/>'
for x, lab, sub, c in [(60, "0 giờ", "Khởi phát", NAVY), (200, "4,5 giờ", "Thuốc tiêu sợi huyết", RED), (700, "24 giờ", "Lấy huyết khối", ORG)]:
    b += f'<circle cx="{x}" cy="258" r="14" fill="{c}"/>' + t(x, 222, lab, 20, 800, c, "middle") + t(x, 306, sub, 16, 600, INK, "middle")
b += card(40, 346, 680, 214, BLU)
b += lines(70, 384, ["• Thuốc tiêu sợi huyết tĩnh mạch (tenecteplase hoặc alteplase):",
                     "  trong 4,5 giờ ở người đủ điều kiện.",
                     "• Đến muộn hơn hoặc đột quỵ lúc ngủ: một số người vẫn được",
                     "  dùng thuốc nếu hình ảnh não cho thấy còn vùng cứu được.",
                     "• Lấy huyết khối khi tắc mạch lớn: tới 24 giờ ở người được chọn.",
                     "• Đều cần chụp CT/MRI trước. Đến càng sớm, cơ hội càng lớn."], 17, 30, 400, INK)
files["dq-gio-vang.svg"] = svg(W, H, b, "Các mốc thời gian điều trị đột quỵ nhồi máu não")

# ---- 20. CRB-65 ----
W, H = 760, 840
b = head(W, "Thang điểm CRB-65", "Đánh giá mức độ viêm phổi ở cộng đồng; mỗi mục 1 điểm")
items = [("C", "Confusion", "Lú lẫn mới xuất hiện"), ("R", "Respiratory rate", "Nhịp thở từ 30 lần/phút trở lên"),
         ("B", "Blood pressure", "HA tâm thu < 90 hoặc tâm trương ≤ 60 mmHg"), ("65", "Tuổi", "Từ 65 tuổi trở lên")]
for i, (L, en, vi) in enumerate(items):
    y = 130 + i * 96
    b += f'<rect x="40" y="{y}" width="680" height="82" rx="16" fill="#fff" stroke="#D7E6F2"/>'
    b += f'<rect x="56" y="{y+12}" width="76" height="58" rx="14" fill="{NAVY}"/>' + t(94, y + 52, L, 28, 800, "#fff", "middle")
    b += t(150, y + 34, en, 16, 600, MUTED) + t(150, y + 62, vi, 19, 700, INK)
res = [(GRN, "#E8F8F0", "0 điểm", "Tử vong 30 ngày < 1%", "Thường điều trị ngoại trú, có hẹn theo dõi"),
       (ORG, "#FFF4E5", "1 điểm", "Tử vong 1–10%", "Ngoại trú có theo dõi sát, hoặc chuyển viện"),
       (RED, "#FFECEE", "2–4 điểm", "Từ 2 điểm: cân nhắc chuyển bệnh viện", "3–4 điểm: nguy cơ cao (tử vong > 10%)")]
for i, (c, bg, sc, de, de2) in enumerate(res):
    y = 520 + i * 90
    b += f'<rect x="40" y="{y}" width="680" height="78" rx="14" fill="{bg}"/>' + t(64, y + 48, sc, 22, 800, c)
    b += t(190, y + 33, de, 18, 700, INK) + t(190, y + 60, de2, 16, 400, MUTED)
b += t(380, 812, "Theo NICE NG250 (2025); luôn kết hợp đánh giá lâm sàng của bác sĩ", 15, 400, "#7A8A9B", "middle")
files["vp-crb65.svg"] = svg(W, H, b, "Thang điểm CRB-65 đánh giá mức độ viêm phổi")

# ---- 21. Thời gian hồi phục ----
W, H = 760, 712
b = head(W, "Viêm phổi hồi phục trong bao lâu?", "Mốc thường gặp sau khi được điều trị đúng")
tl = [("1 tuần", "Hết sốt", GRN), ("4 tuần", "Đỡ đau ngực, giảm đờm rõ", BLU), ("6 tuần", "Đỡ ho và khó thở", PUR),
      ("3 tháng", "Hầu hết triệu chứng hết, có thể còn mệt", ORG), ("6 tháng", "Đa số cảm thấy trở lại bình thường", NAVY)]
b += '<rect x="96" y="150" width="6" height="470" rx="3" fill="#D7E6F2"/>'
for i, (m, de, c) in enumerate(tl):
    y = 150 + i * 112
    b += f'<circle cx="99" cy="{y+20}" r="18" fill="{c}"/>' + t(140, y + 16, m, 22, 800, c) + t(140, y + 46, de, 19, 500, INK)
b += t(380, 684, "Theo NICE CG191. Người cao tuổi, có bệnh nền có thể hồi phục chậm hơn.", 15, 400, "#7A8A9B", "middle")
files["vp-hoi-phuc.svg"] = svg(W, H, b, "Các mốc hồi phục sau viêm phổi")


# ======================= ĐỢT 2 (viết lại 21/12/2026): hình bổ sung =======================
# ---- 22. So sánh mục tiêu LDL-C ----
W, H = 760, 820
b = head(W, "Mục tiêu LDL-C: châu Âu và Hoa Kỳ", "ESC/EAS 2019 (cập nhật 2025) so với ACC/AHA 2026")
b += f'<rect x="40" y="126" width="680" height="52" rx="12" fill="{NAVY}"/>'
b += t(60, 159, "Nhóm người bệnh", 17, 800, "#fff") + t(330, 159, "ESC/EAS", 17, 800, "#fff") + t(530, 159, "ACC/AHA 2026", 17, 800, "#fff")
rows = [(RED, "#FFECEE", ["Bệnh tim mạch xơ vữa,", "nguy cơ rất cao"], ["< 1,4 mmol/L", "(< 55 mg/dL), giảm ≥ 50%"], ["< 55 mg/dL", "(< 1,4 mmol/L)"]),
        (ORG, "#FFF4E5", ["Bệnh tim mạch xơ vữa", "khác / nguy cơ cao"], ["< 1,8 mmol/L", "(< 70 mg/dL), giảm ≥ 50%"], ["< 70 mg/dL", "(< 1,8 mmol/L)"]),
        (BLU, "#E6F3FC", ["Nguy cơ trung bình", "(chưa có bệnh)"], ["< 2,6 mmol/L", "(< 100 mg/dL)"], ["< 100 mg/dL", "(< 2,6 mmol/L)"]),
        (GRN, "#E8F8F0", ["Nguy cơ thấp"], ["< 3,0 mmol/L", "(< 116 mg/dL)"], ["Ưu tiên lối sống;", "thuốc tùy trường hợp"])]
for i, (c, bg, g, eu, a2) in enumerate(rows):
    y = 190 + i * 118
    b += f'<rect x="40" y="{y}" width="680" height="106" rx="14" fill="{bg}"/><rect x="40" y="{y}" width="10" height="106" rx="5" fill="{c}"/>'
    b += lines(64, y + 44, g, 17, 26, 800, c)
    b += t(330, y + 46, eu[0], 20, 800, INK) + t(330, y + 74, eu[1], 14, 600, MUTED)
    b += t(530, y + 46, a2[0], 20 if a2[0].startswith("<") else 16, 800, INK) + t(530, y + 74, a2[1], 14, 600, MUTED)
b += f'<rect x="40" y="672" width="680" height="110" rx="14" fill="#fff" stroke="#D7E6F2"/>'
b += lines(64, 706, ["• Hoa Kỳ ước tính nguy cơ bằng thang PREVENT (30–79 tuổi); châu Âu dùng SCORE2.",
                     "• Cả hai khuyên đo Lp(a) ít nhất một lần trong đời.",
                     "• Nhóm nguy cơ do bác sĩ xếp loại; cách chia nhóm hai bên không hoàn toàn giống nhau."], 15, 26, 400, INK)
files["mm-so-sanh.svg"] = svg(W, H, b, "So sánh mục tiêu LDL-C theo ESC/EAS và ACC/AHA 2026")

# ---- 23. Ăn uống khi mỡ máu cao ----
W, H = 760, 800
b = head(W, "Ăn uống khi mỡ máu cao", "Thay đổi loại chất béo quan trọng hơn kiêng tuyệt đối một món")
uu = [["Cá, ưu tiên cá béo,", "ít nhất 2 lần mỗi tuần"], ["Đậu hũ, đậu nành, các loại đậu"], ["Rau xanh, trái cây ít ngọt"], ["Gạo lứt, yến mạch,", "ngũ cốc nguyên hạt"], ["Dầu đậu nành, ô liu, mè, hạt cải"], ["Một nắm nhỏ hạt mỗi ngày", "(đậu phộng, óc chó, hạnh nhân)"], ["Sữa ít béo, không đường"]]
han = [["Mỡ heo, da gà, da vịt,", "lòng, óc, nội tạng"], ["Xúc xích, lạp xưởng, chả,", "thịt xông khói"], ["Đồ chiên ngập dầu, mì gói"], ["Bánh quy, bánh ngọt công nghiệp"], ["Nước cốt dừa, dầu cọ, bơ"], ["Nước ngọt, trà sữa, bánh kẹo"], ["Rượu bia (làm tăng triglycerid)"]]
for j, (c, bg, n, items) in enumerate([(GRN, "#E8F8F0", "NÊN ƯU TIÊN", uu), (RED, "#FFECEE", "NÊN HẠN CHẾ", han)]):
    x = 40 + j * 350
    b += f'<rect x="{x}" y="130" width="330" height="560" rx="20" fill="{bg}"/><rect x="{x}" y="130" width="330" height="60" rx="20" fill="{c}"/>'
    b += t(x + 165, 170, n, 22, 800, "#fff", "middle")
    y = 232
    for it in items:
        b += f'<circle cx="{x+28}" cy="{y-6}" r="5" fill="{c}"/>' + lines(x + 42, y, it, 17, 24, 500, INK)
        y += 24 * len(it) + 30
b += t(380, 730, "Triglycerid cao: giảm đường, tinh bột tinh chế và rượu bia là quan trọng nhất.", 16, 600, NAVY, "middle")
b += t(380, 760, "Thực phẩm chức năng không thay thế được thuốc đã được chứng minh.", 15, 400, "#7A8A9B", "middle")
files["mm-an-uong.svg"] = svg(W, H, b, "Thực phẩm nên ưu tiên và nên hạn chế khi mỡ máu cao")

# ---- 24. Các bậc điều trị hen (từ 12 tuổi, NICE NG245) ----
W, H = 760, 900
b = head(W, "Các bước điều trị hen từ 12 tuổi", "Theo BTS/NICE/SIGN 2024; GINA 2025 tương tự (“Lộ trình 1”)")
st = [(GRN, "Mới chẩn đoán: AIR", ["Một bình ICS-formoterol liều thấp, chỉ hít khi có triệu chứng."]),
      (BLU, "MART liều thấp", ["Hít ICS-formoterol đều mỗi ngày, và hít thêm", "chính bình đó khi có triệu chứng."]),
      (PUR, "MART liều trung bình", ["Tăng liều duy trì nếu vẫn chưa kiểm soát."]),
      (ORG, "Đo FeNO và bạch cầu ái toan", ["Tăng: chuyển chuyên khoa hen.", "Không tăng: thử thêm LTRA hoặc LAMA trong 8–12 tuần."]),
      (RED, "Chuyên khoa hen nặng", ["Đánh giá kiểu viêm, cân nhắc thuốc sinh học."])]
for i, (c, n, de) in enumerate(st):
    y = 130 + i * 128
    b += card(40, y, 680, 112, c) + f'<circle cx="92" cy="{y+56}" r="26" fill="{c}"/>' + t(92, y + 66, str(i + 1), 26, 800, "#fff", "middle")
    b += t(136, y + 42, n, 22, 800, INK) + lines(136, y + 72, de, 16, 24, 400, MUTED)
b += f'<rect x="40" y="782" width="680" height="96" rx="14" fill="#FFECEE"/>'
b += lines(380, 816, ["Không dùng salbutamol đơn độc mà không có corticoid hít.", "Trước khi tăng bậc: kiểm tra kỹ thuật hít, việc dùng thuốc đều,", "hút thuốc và các yếu tố kích phát."], 15, 24, 600, "#B42318", "middle")
files["hen-bac-dieu-tri.svg"] = svg(W, H, b, "Các bước điều trị hen phế quản từ 12 tuổi")

# ---- 25. Phòng đột quỵ tái phát ----
W, H = 760, 820
b = head(W, "Phòng đột quỵ tái phát", "Những mục tiêu bác sĩ thường đặt ra sau đột quỵ nhồi máu não hoặc TIA")
goals = [(RED, "Huyết áp", "Thường dưới 130/80 mmHg", "Đo tại nhà, uống thuốc đều"),
         (ORG, "LDL-C", "Thường dưới 1,8 mmol/L (70 mg/dL)", "Có thể thấp hơn nữa theo nguy cơ"),
         (PUR, "Thuốc chống huyết khối", "Chống kết tập tiểu cầu hoặc chống đông", "Uống mỗi ngày, không tự ngưng"),
         (BLU, "Đường huyết", "Theo mục tiêu riêng (thường HbA1c ~7%)", "Nếu có đái tháo đường"),
         (GRN, "Lối sống", "Bỏ thuốc lá; hạn chế rượu bia", "Vận động 150 phút/tuần; ăn nhạt")]
for i, (c, n, v, de) in enumerate(goals):
    y = 130 + i * 128
    b += card(40, y, 680, 112, c) + t(70, y + 42, n, 22, 800, c) + t(70, y + 74, v, 19, 700, INK) + t(70, y + 98, de, 15, 400, MUTED)
b += t(380, 790, "Mục tiêu cụ thể do bác sĩ đặt cho từng người.", 15, 600, NAVY, "middle")
files["dq-phong-tai-phat.svg"] = svg(W, H, b, "Các mục tiêu phòng đột quỵ tái phát")

# ---- 26. Dấu hiệu ổn định khi điều trị viêm phổi ----
W, H = 760, 760
b = head(W, "Khi nào viêm phổi được xem là “ổn định”?", "Bác sĩ dựa vào các dấu hiệu này để quyết định thời gian dùng kháng sinh")
sig = [("Không sốt", "trong 48 giờ gần nhất"), ("Huyết áp tâm thu", "từ 90 mmHg trở lên"), ("Mạch", "không quá 100 lần/phút"),
       ("Nhịp thở", "không quá 24 lần/phút"), ("SpO₂", "từ 90% trở lên khi thở khí trời")]
for i, (n, de) in enumerate(sig):
    y = 130 + i * 92
    b += f'<rect x="40" y="{y}" width="680" height="78" rx="16" fill="#fff" stroke="#D7E6F2"/>'
    b += f'<circle cx="86" cy="{y+39}" r="20" fill="{GRN}"/>' + t(86, y + 47, "✓", 22, 800, "#fff", "middle")
    b += t(124, y + 47, n, 21, 800, INK) + t(400, y + 47, de, 18, 500, MUTED)
b += f'<rect x="40" y="606" width="680" height="120" rx="14" fill="#E6F3FC"/>'
b += lines(380, 642, ["NICE 2025: ngưng kháng sinh sau 5 ngày nếu đã ổn định.", "ATS 2025: ca không nặng có thể ngắn hơn (tối thiểu 3 ngày).", "Không tự ngưng hay tự kéo dài: bác sĩ quyết định."], 16, 28, 600, NAVY, "middle")
files["vp-on-dinh.svg"] = svg(W, H, b, "Các dấu hiệu viêm phổi đã ổn định")

# ======================= ĐỢT 3 (21/12/2026): đau lưng, gút, tuyến giáp, thận mạn =======================
YEL, DGRN = "#F5B700", "#067647"
SRC = "#7A8A9B"

def num(cx, cy, n, c, r=26, size=24):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>' + t(cx, cy + round(size * 0.36), str(n), size, 800, "#fff", "middle")

def column(x, y, w, h, c, bg, title, items, size=16, gap=24, sep=16):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{bg}"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="20" fill="{c}"/><rect x="{x}" y="{y+38}" width="{w}" height="20" fill="{c}"/>')
    s += t(x + w / 2, y + 38, title, 20, 800, "#fff", "middle")
    yy = y + 96
    for it in items:
        s += f'<circle cx="{x+26}" cy="{yy-6}" r="5" fill="{c}"/>' + lines(x + 40, yy, it, size, gap, 500, INK)
        yy += gap * len(it) + sep
    return s

def panel(x, y, w, h, c, bg, title):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{bg}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="56" rx="20" fill="{c}"/><rect x="{x}" y="{y+36}" width="{w}" height="20" fill="{c}"/>'
            + t(x + w / 2, y + 37, title, 21, 800, "#fff", "middle"))

def steps(items, y0=130, step=150, h=134, title_size=22, size=16):
    s = ""
    for i, (c, ti, de) in enumerate(items):
        y = y0 + i * step
        s += card(40, y, 680, h, c) + num(98, y + h // 2, i + 1, c, 28, 26)
        s += t(146, y + 48, ti, title_size, 800, INK) + lines(146, y + 82, de, size, 26, 400, MUTED)
    return s

# ---- 27. Đau thắt lưng: diễn tiến và xử trí (hình đầu bài) ----
W, H = 760, 880
b = head(W, "Đau thắt lưng cấp: diễn tiến và xử trí", "Đa số đỡ nhiều sau vài tuần; mỗi giai đoạn có việc nên làm", 30)
st = [(GRN, ["Tuần đầu"], "Tự chăm sóc", ["Giữ vận động nhẹ, sinh hoạt gần như bình thường;", "chườm ấm; thuốc kháng viêm ngắn ngày nếu an toàn."]),
      (BLU, ["Sau 1–2 tuần", "chưa đỡ"], "Khám lại, phối hợp điều trị", ["Tập luyện, vật lý trị liệu, xoa bóp, nắn chỉnh,", "châm cứu; chỉnh thuốc giảm đau theo đơn."]),
      (ORG, ["4–6 tuần", "vẫn đau"], "Đánh giá lại", ["Bác sĩ tìm nguyên nhân khác; cân nhắc chụp phim nếu", "kết quả giúp thay đổi cách điều trị."]),
      (PUR, ["Trên", "3 tháng"], "Đau thắt lưng mạn", ["Chương trình tập luyện có hướng dẫn, hỗ trợ tâm lý,", "kế hoạch trở lại làm việc; tránh opioid kéo dài."])]
for i, (c, tm, ti, de) in enumerate(st):
    y = 130 + i * 150
    b += f'<rect x="40" y="{y}" width="680" height="134" rx="18" fill="#fff" stroke="#D7E6F2"/>'
    b += f'<rect x="40" y="{y}" width="150" height="134" rx="18" fill="{c}"/><rect x="172" y="{y}" width="18" height="134" fill="{c}"/>'
    b += lines(115, y + (74 if len(tm) == 1 else 62), tm, 20, 28, 800, "#fff", "middle")
    b += t(212, y + 46, ti, 22, 800, INK) + lines(212, y + 80, de, 16, 26, 400, MUTED)
b += f'<rect x="40" y="736" width="680" height="92" rx="16" fill="#FFECEE"/>'
b += lines(380, 772, ["Tê vùng hậu môn – sinh dục, bí tiểu, yếu chân tăng nhanh:", "đi cấp cứu ngay, ở bất kỳ giai đoạn nào."], 17, 28, 700, "#B42318", "middle")
b += t(380, 860, "Theo hướng dẫn đau lưng cấp Hoa Kỳ 2026 và NICE NG59 (cập nhật 2026)", 14, 400, SRC, "middle")
files["dl-dien-tien.svg"] = svg(W, H, b, "Diễn tiến và cách xử trí đau thắt lưng cấp theo từng giai đoạn")

# ---- 28. Dấu hiệu cờ đỏ ----
W, H = 760, 830
b = head(W, "Đau lưng: khi nào cần đi khám ngay?", "Hiếm gặp nhưng không được bỏ qua", 30)
A = ["Tê bì vùng hậu môn, bộ phận sinh dục, mặt trong đùi", "Bí tiểu, tiểu không tự chủ hoặc mất tự chủ đại tiện", "Yếu chân tăng nhanh, hoặc tê yếu cả hai chân"]
B = ["Sốt, ớn lạnh kèm đau lưng", "Đang hoặc từng bị ung thư; sụt cân không rõ lý do", "Sau ngã, tai nạn; loãng xương, dùng corticoid lâu ngày",
     "Đau liên tục, nặng về đêm, nằm nghỉ không đỡ", "Cứng lưng buổi sáng kéo dài, đỡ khi vận động", "Tê, yếu một chân ngày càng tăng"]
b += panel(40, 130, 680, 216, RED, "#FFECEE", "ĐI CẤP CỨU NGAY")
for i, s in enumerate(A):
    y = 222 + i * 42
    b += f'<circle cx="68" cy="{y-6}" r="6" fill="{RED}"/>' + t(86, y, s, 18, 600, INK)
b += panel(40, 366, 680, 344, ORG, "#FFF4E5", "KHÁM SỚM TRONG VÀI NGÀY")
for i, s in enumerate(B):
    y = 458 + i * 42
    b += f'<circle cx="68" cy="{y-6}" r="6" fill="{ORG}"/>' + t(86, y, s, 17, 500, INK)
b += t(380, 752, "Đây là dấu hiệu gợi ý; bác sĩ sẽ khám và quyết định xét nghiệm, chụp phim.", 15, 600, NAVY, "middle")
b += t(380, 800, "Theo NICE NG59 và khung đánh giá dấu hiệu cờ đỏ quốc tế (Finucane 2020)", 14, 400, SRC, "middle")
files["dl-co-do.svg"] = svg(W, H, b, "Dấu hiệu cờ đỏ của đau lưng cần đi khám ngay")

# ---- 29. Hình ảnh MRI ở người không đau lưng ----
W, H = 760, 720
b = head(W, "MRI: “thoái hóa” rất thường gặp", "Tỉ lệ ở người KHÔNG đau lưng, theo tuổi (Brinjikji 2015)")
grp = [("Thoái hóa đĩa đệm", 37, 96), ("Phình đĩa đệm", 30, 84), ("Lồi đĩa đệm", 29, 43)]
for i, (n, a20, a80) in enumerate(grp):
    y = 150 + i * 150
    b += t(40, y + 20, n, 21, 800, INK)
    for j, (lab, v, c) in enumerate([("20 tuổi", a20, BLU), ("80 tuổi", a80, NAVY)]):
        yy = y + 40 + j * 46
        b += t(40, yy + 24, lab, 17, 600, MUTED)
        b += f'<rect x="150" y="{yy}" width="500" height="32" rx="8" fill="#E3ECF5"/><rect x="150" y="{yy}" width="{v*5}" height="32" rx="8" fill="{c}"/>'
        b += t(150 + v * 5 + 10, yy + 24, f"{v}%", 19, 800, c)
b += f'<rect x="40" y="602" width="680" height="84" rx="14" fill="#E6F3FC"/>'
b += lines(380, 636, ["Kết quả MRI cần được đối chiếu với triệu chứng và thăm khám.", "Chỉ chụp khi nghi bệnh nặng hoặc khi cần quyết định như phẫu thuật."], 16, 28, 600, NAVY, "middle")
files["dl-mri.svg"] = svg(W, H, b, "Tỉ lệ hình ảnh thoái hóa cột sống trên MRI ở người không đau lưng")

# ---- 30. Nên và không nên ----
W, H = 760, 790
b = head(W, "Đau thắt lưng: nên và không nên", "Tổng hợp từ NICE 2026, WHO 2023 và hướng dẫn Hoa Kỳ 2026")
nen = [["Duy trì vận động, sinh hoạt;", "đi làm lại sớm khi có thể"], ["Chườm ấm"], ["Tập luyện có hướng dẫn"], ["Thuốc kháng viêm không", "steroid ngắn ngày, nếu an toàn"],
       ["Xoa bóp, nắn chỉnh cột sống", "(kèm tập luyện)"], ["Hỗ trợ tâm lý khi đau kéo dài"]]
khong = [["Nằm nghỉ tại giường nhiều ngày"], ["Chụp X-quang, MRI sớm khi", "không có dấu hiệu cờ đỏ"], ["Đai, nẹp lưng; kéo giãn", "cột sống"], ["Máy TENS, siêu âm trị liệu"],
         ["Opioid (thuốc giảm đau gây", "nghiện) dùng thường quy"], ["Gabapentin, pregabalin cho", "đau thần kinh tọa"], ["Tiêm thuốc vào cột sống khi", "chỉ đau lưng đơn thuần"]]
b += column(40, 130, 330, 470, GRN, "#E8F8F0", "NÊN", nen) + column(390, 130, 330, 470, RED, "#FFECEE", "KHÔNG NÊN THƯỜNG QUY", khong)
b += f'<rect x="40" y="622" width="680" height="120" rx="14" fill="#fff" stroke="#D7E6F2"/>'
b += lines(380, 658, ["Châm cứu: WHO 2023 và hướng dẫn Hoa Kỳ 2026 cho phép cân nhắc; NICE không.", "Paracetamol đơn độc: NICE không khuyến cáo cho đau lưng.",
                      "Lựa chọn cụ thể tùy từng người: hãy trao đổi với bác sĩ."], 15, 28, 500, INK, "middle")
files["dl-nen-khong-nen.svg"] = svg(W, H, b, "Những việc nên và không nên khi bị đau thắt lưng")

# ---- 31. Gút: mục tiêu acid uric (hình đầu bài) ----
W, H = 760, 770
b = head(W, "Gút: mục tiêu acid uric máu", "Hạ acid uric đủ thấp để tinh thể urat tan dần")
rows = [(RED, "#FFECEE", "Từ 405 µmol/L", "(6,8 mg/dL)", ["Tăng acid uric máu: urat dễ kết tinh", "trong khớp và mô quanh khớp"]),
        (ORG, "#FFF4E5", "360–405 µmol/L", "(6–6,8 mg/dL)", ["Chưa đạt mục tiêu điều trị"]),
        (GRN, "#E8F8F0", "Dưới 360 µmol/L", "(6 mg/dL)", ["MỤC TIÊU CHUNG khi dùng", "thuốc hạ acid uric"]),
        (DGRN, "#DDF5E8", "Dưới 300 µmol/L", "(5 mg/dL)", ["Mục tiêu thấp hơn nếu có hạt tophi,", "viêm khớp gút mạn hoặc vẫn còn cơn"])]
for i, (c, bg, v, v2, de) in enumerate(rows):
    y = 140 + i * 118
    b += f'<rect x="40" y="{y}" width="680" height="104" rx="16" fill="{bg}"/><rect x="40" y="{y}" width="12" height="104" rx="6" fill="{c}"/>'
    b += t(72, y + 48, v, 24, 800, c) + t(72, y + 80, v2, 17, 600, MUTED)
    b += lines(330, y + (60 if len(de) == 1 else 46), de, 17, 26, 600, INK)
b += f'<rect x="40" y="630" width="680" height="86" rx="14" fill="#E6F3FC"/>'
b += lines(380, 664, ["Tăng acid uric nhưng chưa từng lên cơn gút:", "thường không cần thuốc hạ acid uric (ACR 2020)."], 16, 28, 600, NAVY, "middle")
b += t(380, 748, "Theo NICE NG219 (2022) và ACR 2020 · 1 mg/dL ≈ 59,5 µmol/L", 14, 400, SRC, "middle")
files["gut-muc-tieu.svg"] = svg(W, H, b, "Mục tiêu acid uric máu khi điều trị bệnh gút")

# ---- 32. Xử trí cơn gút cấp ----
W, H = 760, 790
b = head(W, "Khi lên cơn gút cấp", "Điều trị càng sớm, cơn càng mau dịu")
b += steps([(BLU, "Chườm lạnh, nghỉ khớp", ["Chườm đá bọc trong khăn mỏng lên khớp đau;", "để khớp được nghỉ ngơi."]),
            (PUR, "Dùng thuốc chống viêm sớm", ["Colchicine liều thấp, hoặc thuốc kháng viêm không steroid,", "hoặc corticoid uống ngắn ngày: theo đơn bác sĩ."]),
            (ORG, "Không tự ngưng thuốc hạ acid uric", ["Đang dùng allopurinol hay febuxostat: hỏi bác sĩ", "trước khi ngưng; thuốc này thường dùng lâu dài."]),
            (RED, "Đi khám ngay nếu", ["Sốt, ớn lạnh, mệt lả: cần loại trừ nhiễm trùng khớp.", "Cơn đầu tiên: nên khám để chẩn đoán chắc chắn."])])
b += t(380, 764, "Theo NICE NG219 (2022) và ACR 2020", 14, 400, SRC, "middle")
files["gut-con-cap.svg"] = svg(W, H, b, "Các bước xử trí khi lên cơn gút cấp")

# ---- 33. Lộ trình hạ acid uric theo mục tiêu ----
W, H = 760, 890
b = head(W, "Hạ acid uric theo mục tiêu", "Thuốc thường dùng lâu dài, có khi suốt đời")
b += steps([(BLU, "Bắt đầu liều thấp", ["Allopurinol từ 100 mg/ngày trở xuống (thấp hơn nếu", "bệnh thận), hoặc febuxostat từ 40 mg/ngày trở xuống."]),
            (PUR, "Xét nghiệm acid uric", ["Thường mỗi tháng; lặp lại bước 2 và 3", "cho đến khi đạt mục tiêu."]),
            (ORG, "Tăng liều từng bước", ["Đến khi acid uric dưới mục tiêu (thường dưới", "360 µmol/L, tức 6 mg/dL)."]),
            (GRN, "Duy trì lâu dài", ["Đạt mục tiêu: tiếp tục dùng thuốc;", "kiểm tra acid uric mỗi năm."])], y0=130, step=136, h=120)
b += f'<rect x="40" y="680" width="680" height="86" rx="14" fill="#E6F3FC"/>'
b += lines(380, 714, ["3–6 tháng đầu: thường dùng kèm thuốc phòng cơn (như colchicine", "liều thấp), vì cơn gút có thể tăng khi acid uric bắt đầu giảm."], 16, 28, 600, NAVY, "middle")
b += f'<rect x="40" y="780" width="680" height="70" rx="14" fill="#FFF4E5"/>'
b += lines(380, 808, ["Người gốc Đông Nam Á: hỏi bác sĩ về xét nghiệm gen HLA-B*58:01", "trước khi dùng allopurinol (ACR 2020)."], 16, 26, 600, "#B54708", "middle")
b += t(380, 874, "Theo NICE NG219 (2022) và ACR 2020", 14, 400, SRC, "middle")
files["gut-lo-trinh.svg"] = svg(W, H, b, "Lộ trình điều trị hạ acid uric theo mục tiêu")

# ---- 34. Ăn uống, lối sống khi bị gút ----
W, H = 760, 610
b = head(W, "Ăn uống, lối sống khi bị gút", "Hỗ trợ điều trị, không thay được thuốc hạ acid uric")
nen = [["Ăn uống cân bằng, đa dạng"], ["Giảm cân nếu thừa cân, béo phì"], ["Kiểm soát huyết áp, đường", "huyết, mỡ máu"], ["Báo bác sĩ các thuốc đang", "dùng (một số thuốc lợi tiểu", "làm tăng acid uric)"]]
han = [["Rượu, bia"], ["Nội tạng, thịt đỏ, hải sản", "(nhiều purin)"], ["Nước ngọt, đồ uống nhiều", "đường fructose"], ["Không cần uống thêm", "vitamin C"]]
b += column(40, 130, 330, 340, GRN, "#E8F8F0", "NÊN", nen) + column(390, 130, 330, 340, RED, "#FFECEE", "NÊN HẠN CHẾ", han)
b += f'<rect x="40" y="490" width="680" height="62" rx="14" fill="#fff" stroke="#D7E6F2"/>'
b += t(380, 528, "NICE: chưa có chế độ ăn riêng nào được chứng minh ngăn được cơn gút.", 16, 600, NAVY, "middle")
b += t(380, 588, "Theo NICE NG219 (2022) và ACR 2020", 14, 400, SRC, "middle")
files["gut-an-uong.svg"] = svg(W, H, b, "Ăn uống và lối sống khi bị bệnh gút")

# ---- 35. Đọc kết quả TSH và FT4 (hình đầu bài) ----
W, H = 760, 830
b = head(W, "Đọc nhanh kết quả TSH và FT4", "TSH là xét nghiệm đầu tiên; FT4 cho biết mức độ")
b += f'<rect x="40" y="126" width="680" height="50" rx="12" fill="{NAVY}"/>'
b += t(115, 158, "TSH", 18, 800, "#fff", "middle") + t(265, 158, "FT4", 18, 800, "#fff", "middle") + t(360, 158, "Thường gợi ý", 18, 800, "#fff")
def chip(cx, y, s, c):
    w = 26 + len(s) * 10
    fg = INK if c == YEL else "#fff"
    return f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="34" rx="17" fill="{c}"/>' + t(cx, y + 23, s, 15, 800, fg, "middle")
rows = [("CAO", RED, "THẤP", BLU, ["Suy giáp"]),
        ("CAO", RED, "BÌNH THƯỜNG", GRN, ["Suy giáp cận lâm sàng (nhẹ)"]),
        ("THẤP", BLU, "CAO", RED, ["Cường giáp"]),
        ("THẤP", BLU, "BÌNH THƯỜNG", GRN, ["Cường giáp cận lâm sàng", "(bác sĩ thường đo thêm FT3)"]),
        ("THẤP", BLU, "THẤP", BLU, ["Có thể do tuyến yên (hiếm):", "cần khám chuyên khoa"])]
for i, (a, ca, f, cf, de) in enumerate(rows):
    y = 188 + i * 92
    b += f'<rect x="40" y="{y}" width="680" height="80" rx="14" fill="#fff" stroke="#D7E6F2"/>'
    b += chip(115, y + 23, a, ca) + chip(265, y + 23, f, cf)
    b += lines(360, y + (48 if len(de) == 1 else 35), de, 18 if len(de) == 1 else 17, 26, 700, INK)
b += f'<rect x="40" y="664" width="680" height="110" rx="14" fill="#E6F3FC"/>'
b += lines(64, 698, ["• Không xét nghiệm lúc đang ốm cấp, trừ khi nghi bệnh do tuyến giáp.", "• Đang uống biotin: báo bác sĩ; ngưng 2–3 ngày trước khi lấy máu.",
                     "• Mỗi phòng xét nghiệm có khoảng tham chiếu riêng."], 16, 28, 500, NAVY)
b += t(380, 808, "Theo NICE NG145 và Hiệp hội Tuyến giáp Hoa Kỳ (ATA)", 14, 400, SRC, "middle")
files["tg-xet-nghiem.svg"] = svg(W, H, b, "Cách đọc nhanh kết quả xét nghiệm TSH và FT4")

# ---- 36. Triệu chứng suy giáp và cường giáp ----
W, H = 760, 740
b = head(W, "Suy giáp và cường giáp", "Triệu chứng thường gặp; chỉ xét nghiệm máu mới khẳng định")
suy = [["Mệt mỏi"], ["Sợ lạnh"], ["Da khô"], ["Táo bón"], ["Buồn chán, chán nản"], ["Hay quên"]]
cuong = [["Đổ mồ hôi, sợ nóng"], ["Tim đập nhanh, không đều"], ["Run tay"], ["Lo âu, bồn chồn, dễ cáu"], ["Sụt cân dù ăn ngon"], ["Đi ngoài nhiều lần"], ["Khó ngủ"], ["Mắt lồi, cộm (bệnh Basedow)"]]
b += column(40, 130, 330, 440, BLU, "#E6F3FC", "SUY GIÁP: cơ thể chậm lại", suy, 17, 24, 18)
b += column(390, 130, 330, 440, RED, "#FFECEE", "CƯỜNG GIÁP: cơ thể tăng tốc", cuong, 17, 24, 18)
b += f'<rect x="40" y="590" width="680" height="94" rx="14" fill="#fff" stroke="#D7E6F2"/>'
b += lines(380, 626, ["Nhiều bệnh khác cũng gây các triệu chứng này: hãy để bác sĩ đánh giá.", "Bướu cổ lớn nhanh, khàn tiếng, khó nuốt, khó thở: đi khám sớm."], 16, 30, 600, NAVY, "middle")
b += t(380, 716, "Theo tài liệu cho người bệnh của ATA và NICE NG145", 14, 400, SRC, "middle")
files["tg-trieu-chung.svg"] = svg(W, H, b, "Triệu chứng thường gặp của suy giáp và cường giáp")

# ---- 37. Uống levothyroxine đúng cách ----
W, H = 760, 880
b = head(W, "Uống levothyroxine đúng cách", "Hormon tuyến giáp dạng viên, thường dùng lâu dài")
b += steps([(BLU, "Mỗi ngày một lần, đều đặn", ["Tốt nhất lúc bụng đói buổi sáng; hoặc buổi tối trước", "khi ngủ. Quan trọng nhất là ngày nào cũng giống nhau."]),
            (PUR, "Uống cách xa một số thuốc", ["Sắt, canxi, đậu nành, thuốc kháng acid dạ dày làm giảm", "hấp thu: hỏi dược sĩ nên uống cách nhau bao lâu."]),
            (ORG, "Quên một liều", ["Uống ngay khi nhớ ra, hoặc uống gấp đôi vào hôm sau.", "Quên quá 1–2 liều: hỏi bác sĩ."]),
            (GRN, "Kiểm tra TSH định kỳ", ["Khoảng 6 tuần đến 3 tháng sau khi bắt đầu hoặc đổi liều;", "khi đã ổn định: mỗi năm một lần."]),
            (RED, "Có thai hoặc định có thai", ["Báo bác sĩ ngay: thường phải tăng liều khoảng 20–30%", "và xét nghiệm thường xuyên hơn."])], y0=130, step=140, h=124)
b += t(380, 852, "Theo NICE NG145 và tài liệu cho người bệnh của ATA", 14, 400, SRC, "middle")
files["tg-levothyroxine.svg"] = svg(W, H, b, "Cách uống levothyroxine đúng")

# ---- 38. Bảng nguy cơ bệnh thận mạn (hình đầu bài) ----
W, H = 760, 800
b = head(W, "Bệnh thận mạn: bảng nguy cơ", "Xếp loại theo eGFR (mức lọc) và ACR (albumin niệu)")
b += f'<rect x="40" y="130" width="210" height="96" rx="12" fill="#E3ECF5"/>'
b += lines(145, 170, ["Mức lọc cầu thận", "eGFR (mL/phút/1,73 m²)"], 15, 26, 700, INK, "middle")
for j, (a, r1, r2) in enumerate([("A1", "< 3 mg/mmol", "(< 30 mg/g)"), ("A2", "3–30 mg/mmol", "(30–300 mg/g)"), ("A3", "> 30 mg/mmol", "(> 300 mg/g)")]):
    x = 260 + j * 152
    b += f'<rect x="{x}" y="130" width="146" height="96" rx="12" fill="{NAVY}"/>'
    b += t(x + 73, 160, a, 20, 800, "#fff", "middle") + t(x + 73, 186, r1, 14, 600, "#fff", "middle") + t(x + 73, 208, r2, 13, 400, "#CFE0F0", "middle")
RISK = {"L": (GRN, "Thấp"), "M": (YEL, "Trung bình"), "H": (ORG, "Cao"), "V": (RED, "Rất cao")}
grid = [("G1", "≥ 90", "Bình thường hoặc cao", "LMH"), ("G2", "60–89", "Giảm nhẹ", "LMH"), ("G3a", "45–59", "Giảm nhẹ đến vừa", "MHV"),
        ("G3b", "30–44", "Giảm vừa đến nặng", "HVV"), ("G4", "15–29", "Giảm nặng", "VVV"), ("G5", "< 15", "Suy thận", "VVV")]
for i, (g, rng, de, rk) in enumerate(grid):
    y = 234 + i * 64
    b += f'<rect x="40" y="{y}" width="210" height="58" rx="10" fill="#fff" stroke="#D7E6F2"/>'
    b += t(56, y + 26, f"{g} · {rng}", 18, 800, INK) + t(56, y + 47, de, 13, 500, MUTED)
    for j, k in enumerate(rk):
        c, lab = RISK[k]
        x = 260 + j * 152
        lab = lab + ("*" if k == "L" else "")
        b += f'<rect x="{x}" y="{y}" width="146" height="58" rx="10" fill="{c}"/>' + t(x + 73, y + 36, lab, 16, 800, INK if c == YEL else "#fff", "middle")
b += t(40, 654, "Mức nguy cơ:", 15, 800, INK)
for x, k in zip((170, 285, 430, 530), "LMHV"):
    c, lab = RISK[k]
    b += f'<rect x="{x}" y="636" width="22" height="22" rx="6" fill="{c}"/>' + t(x + 32, 654, lab, 15, 600, INK)
b += lines(40, 696, ["* G1–G2 kèm A1 chỉ là bệnh thận mạn khi có dấu hiệu tổn thương thận khác.", "Nguy cơ càng cao càng cần theo dõi sát và điều trị tích cực."], 15, 26, 500, MUTED)
b += t(380, 776, "Theo NICE NG203 và KDIGO 2024", 14, 400, SRC, "middle")
files["tm-phan-do.svg"] = svg(W, H, b, "Bảng phân loại nguy cơ bệnh thận mạn theo eGFR và ACR")

# ---- 39. Ai nên kiểm tra thận ----
W, H = 760, 860
b = head(W, "Ai nên kiểm tra thận?", "Hai xét nghiệm đơn giản: máu (eGFR) và nước tiểu (ACR)")
grp = ["Đái tháo đường", "Tăng huyết áp", "Bệnh tim mạch", "Từng bị tổn thương thận cấp", "Sỏi thận tái phát", "Phì đại tuyến tiền liệt",
       "Bệnh gút", "Lupus, bệnh hệ thống khác", "Gia đình có người suy thận", "Có máu, đạm trong nước tiểu", "Dùng lâu dài lithium, NSAID", "Bất thường cấu trúc thận, tiết niệu"]
for i, s in enumerate(grp):
    x = 40 + (i % 2) * 350
    y = 130 + (i // 2) * 56
    b += f'<rect x="{x}" y="{y}" width="330" height="46" rx="12" fill="#fff" stroke="#D7E6F2"/><circle cx="{x+22}" cy="{y+23}" r="6" fill="{PUR}"/>' + t(x + 38, y + 29, s, 16, 600, INK)
for j, (c, bg, ti, sub, de) in enumerate([(BLU, "#E6F3FC", "XÉT NGHIỆM MÁU", "Creatinine → tính eGFR", ["• Không ăn thịt trong 12 giờ", "  trước khi lấy máu", "• eGFR dưới 60 lần đầu:", "  làm lại trong vòng 2 tuần"]),
                                          (PUR, "#F1ECFB", "XÉT NGHIỆM NƯỚC TIỂU", "Tỉ số albumin/creatinine (ACR)", ["• Dùng ACR, không dùng que", "  thử nước tiểu thông thường", "• ACR 3–70 mg/mmol: làm lại", "  với mẫu nước tiểu sáng sớm"])]):
    x = 40 + j * 350
    b += panel(x, 480, 330, 240, c, bg, ti) + t(x + 24, 568, sub, 16, 800, INK) + lines(x + 24, 606, de, 16, 30, 500, INK)
b += f'<rect x="40" y="740" width="680" height="62" rx="14" fill="#fff" stroke="#D7E6F2"/>'
b += t(380, 778, "Chẩn đoán bệnh thận mạn khi bất thường kéo dài trên 3 tháng.", 16, 700, NAVY, "middle")
b += t(380, 838, "Theo NICE NG203 và KDIGO 2024", 14, 400, SRC, "middle")
files["tm-sang-loc.svg"] = svg(W, H, b, "Những ai nên xét nghiệm kiểm tra bệnh thận mạn")

# ---- 40. Các trụ cột bảo vệ thận ----
W, H = 760, 870
b = head(W, "Các trụ cột bảo vệ thận", "Lối sống và thuốc: làm chậm bệnh, bảo vệ tim mạch")
b += steps([(GRN, "Ăn uống", ["Muối dưới 5 g/ngày; nhiều rau, đậu, ngũ cốc nguyên hạt;", "ít đồ chế biến sẵn. Đạm khoảng 0,8 g/kg/ngày nếu eGFR < 60."]),
            (BLU, "Vận động, cân nặng, thuốc lá", ["Vận động phù hợp sức khỏe; giữ cân nặng hợp lý;", "không dùng thuốc lá dưới mọi hình thức."]),
            (RED, "Huyết áp", ["KDIGO: tâm thu dưới 120 mmHg nếu dung nạp được;", "NICE: dưới 140/90, hoặc dưới 130/80 nếu ACR ≥ 70."]),
            (PUR, "Thuốc bảo vệ thận và tim", ["Ức chế men chuyển hoặc chẹn thụ thể angiotensin,", "thuốc ức chế SGLT2, statin: theo chỉ định bác sĩ."]),
            (ORG, "Dùng thuốc an toàn", ["Tránh tự dùng thuốc giảm đau kháng viêm kéo dài, thuốc", "nam, thực phẩm chức năng; tái khám đúng hẹn."])], y0=130, step=140, h=124)
b += t(380, 846, "Theo KDIGO 2024 và NICE NG203", 14, 400, SRC, "middle")
files["tm-bao-ve-than.svg"] = svg(W, H, b, "Các trụ cột bảo vệ thận ở người bệnh thận mạn")

# ---- 41. Khi bị ốm, mất nước ----
W, H = 760, 716
b = head(W, "Ốm, mất nước: hỏi bác sĩ về thuốc", "Nôn, tiêu chảy, sốt cao làm thận dễ tổn thương cấp")
cards = [(ORG, "Nhận biết", ["Nôn, tiêu chảy, sốt cao,", "ăn uống kém, mất nước."]),
         (BLU, "Xem danh sách thuốc", ["Bác sĩ dặn trước những", "thuốc cần tạm ngưng khi ốm."]),
         (PUR, "Tạm ngưng theo dặn", ["Thường gặp: metformin, thuốc", "ức chế SGLT2, ức chế men", "chuyển, chẹn thụ thể."]),
         (GRN, "Dùng lại khi khỏe", ["Ăn uống bình thường trở lại:", "dùng lại thuốc theo hướng", "dẫn. Đừng quên uống lại!"])]
for i, (c, ti, de) in enumerate(cards):
    x = 40 + (i % 2) * 350
    y = 130 + (i // 2) * 212
    b += f'<rect x="{x}" y="{y}" width="330" height="196" rx="20" fill="#fff" stroke="#D7E6F2"/>' + num(x + 46, y + 50, i + 1, c, 26, 24)
    b += t(x + 86, y + 58, ti, 20, 800, INK) + lines(x + 28, y + 108, de, 16, 28, 500, MUTED)
b += f'<rect x="40" y="556" width="680" height="96" rx="14" fill="#FFECEE"/>'
b += lines(380, 592, ["Tiểu rất ít, khó thở, phù tăng nhanh, lơ mơ: đi khám ngay.", "Không tự dùng thêm thuốc giảm đau kháng viêm khi đang ốm."], 16, 30, 700, "#B42318", "middle")
b += t(380, 692, "Theo KDIGO 2024 (quản lý thuốc trong bệnh thận mạn)", 14, 400, SRC, "middle")
files["tm-ngay-om.svg"] = svg(W, H, b, "Cách xử trí thuốc khi người bệnh thận bị ốm, mất nước")

OUT.mkdir(exist_ok=True)
for k, v in files.items():
    (OUT / k).write_text(v, encoding="utf-8")
print("ok", len(files))
