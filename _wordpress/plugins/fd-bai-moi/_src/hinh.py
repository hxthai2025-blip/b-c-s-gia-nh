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
        ("Tăng", "120–129", "và dưới 80", "#9ACD32", "#F3F9E6"),
        ("Tăng huyết áp|độ 1", "130–139", "hoặc 80–89", "#F79009", "#FFF4E5"),
        ("Tăng huyết áp|độ 2", "Từ 140", "hoặc từ 90", "#E5484D", "#FFECEE"),
        ("Tăng huyết áp|nặng", "Trên 180", "và/hoặc trên 120", "#9F1239", "#FDE7EF")]
b = head(W, "Huyết áp bao nhiêu là cao?", "Đo tại phòng khám, người lớn, đơn vị mmHg (AHA/ACC 2025)")
b += t(330, 150, "Tâm thu (số trên)", 18, 700, MUTED) + t(530, 150, "Tâm trương (số dưới)", 18, 700, MUTED)
for i, (n, s, d, c, bg) in enumerate(rows):
    y = 170 + i * 92
    b += f'<rect x="40" y="{y}" width="680" height="78" rx="16" fill="{bg}"/><rect x="40" y="{y}" width="10" height="78" rx="5" fill="{c}"/>'
    b += lines(66, y + 34, n.split("|"), 19, 24, 700, INK) + t(330, y + 49, s, 26, 800, c) + t(530, y + 48, d, 21, 600, INK)
b += f'<rect x="40" y="640" width="680" height="70" rx="16" fill="#fff" stroke="#D7E6F2"/>'
b += lines(60, 668, ["Hướng dẫn châu Âu ESC 2024 chẩn đoán tăng huyết áp từ 140/90 mmHg.", "Chẩn đoán cần dựa trên nhiều lần đo, tốt nhất có thêm đo tại nhà."], 17, 26)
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
b += f'<rect x="40" y="842" width="680" height="34" rx="10" fill="#E6F3FC"/>' + t(380, 866, "Trung bình đo tại nhà từ 135/85 mmHg trở lên: nên đi khám (ESC 2024)", 17, 600, NAVY, "middle")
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


# ======================= ĐỢT 4 (22/12/2026): chuyên đề Ung thư đại tràng =======================
DRED = "#B42318"

def dots(x, y, arr, c, size=18, gap=42, w=600):
    s = ""
    for i, it in enumerate(arr):
        yy = y + i * gap
        s += f'<circle cx="{x}" cy="{yy-6}" r="6" fill="{c}"/>' + t(x + 18, yy, it, size, w, INK)
    return s

def band(y, h, arr, bg="#E6F3FC", fill=NAVY, size=18, gap=28, w=700):
    y0 = y + h / 2 - (len(arr) - 1) * gap / 2 + size * 0.36
    return f'<rect x="40" y="{y}" width="680" height="{h}" rx="16" fill="{bg}"/>' + lines(380, y0, arr, size, gap, w, fill, "middle")

def src(h, s):
    return t(380, h - 22, s, 15, 400, SRC, "middle")

# ---- 42. Dấu hiệu cần đi khám (hình đầu bài 1) ----
W, H = 760, 830
b = head(W, "Ung thư đại tràng: khi nào cần đi khám?", "Giai đoạn sớm thường không có triệu chứng", 31)
b += panel(40, 130, 680, 336, ORG, "#FFF4E5", "ĐI KHÁM SỚM")
b += dots(70, 226, ["Có máu trong phân, dù chỉ một vài lần", "Thay đổi thói quen đại tiện kéo dài (táo bón, tiêu chảy)", "Thiếu máu thiếu sắt, xanh xao, mệt không rõ lý do",
                    "Sụt cân không chủ ý", "Đau bụng kéo dài, hoặc sờ thấy khối ở bụng", "Mót rặn, cảm giác đi chưa hết phân"], ORG, 19, 42)
b += panel(40, 486, 680, 216, RED, "#FFECEE", "ĐI CẤP CỨU NGAY")
b += dots(70, 580, ["Đi ngoài ra nhiều máu, máu cục, choáng váng hoặc ngất", "Bụng chướng tăng dần, nôn, không trung đại tiện được", "Đau bụng dữ dội, bụng cứng, kèm sốt"], RED, 19, 42)
b += band(720, 56, ["Các dấu hiệu này không chắc là ung thư, nhưng cần tìm nguyên nhân."], size=17)
b += src(H, "Tổng hợp theo NICE NG12 và NICE NG151")
files["utdt-dau-hieu.svg"] = svg(W, H, b, "Dấu hiệu cần đi khám sớm và cần cấp cứu trong ung thư đại tràng")

# ---- 43. Vị trí khối u và triệu chứng ----
W, H = 760, 1010
b = head(W, "Vị trí khối u ảnh hưởng đến triệu chứng", "Hình nhìn từ phía trước: bên phải người bệnh ở phía trái hình", 31)
b += '<rect x="40" y="126" width="680" height="480" rx="22" fill="#fff" stroke="#D7E6F2"/>'
RC, LC, RT = "#F2994A", "#2D9CDB", "#8E6BD8"
seg = lambda d, c: (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="54" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".34" stroke-width="54" stroke-dasharray="3 25" stroke-linejoin="round"/>')
b += seg("M385 510 L385 566", RT)
b += seg("M500 216 C520 280 516 360 508 424 C500 480 470 470 440 462 C404 452 385 470 385 508", LC)
b += seg("M262 470 C256 400 256 300 268 232 C300 196 340 226 380 230 C424 234 470 196 500 214", RC)
b += f'<path d="M266 492 q-6 34 14 44" fill="none" stroke="{RC}" stroke-width="13" stroke-linecap="round"/>'
def tag(x, y, arr, c, anchor):
    return lines(x, y, arr, 18, 24, 800, c, anchor)
b += tag(214, 330, ["Đại tràng", "phải"], "#B45309", "end") + tag(548, 330, ["Đại tràng", "trái"], "#1B6FA8", "start")
b += tag(380, 178, ["Đại tràng ngang"], "#B45309", "middle") + tag(500, 516, ["Đại tràng sigma"], "#1B6FA8", "start") + tag(424, 580, ["Trực tràng"], "#6B4BC2", "start")
b += t(214, 484, "Manh tràng", 17, 600, MUTED, "end") + t(248, 552, "Ruột thừa", 17, 600, MUTED, "end")
for x, c, ti, de in [(40, RC, "Bên phải", ["Phân còn lỏng, lòng ruột rộng", "→ ít gây tắc, dễ bị bỏ sót", "Hay gặp: thiếu máu, mệt,", "sụt cân, đau âm ỉ, sờ thấy khối"]),
                     (390, LC, "Bên trái", ["Phân đặc hơn, lòng ruột hẹp", "→ dễ hẹp và tắc ruột", "Hay gặp: thay đổi đại tiện,", "máu trong phân, đau quặn"])]:
    b += f'<rect x="{x}" y="626" width="330" height="210" rx="20" fill="#fff" stroke="#D7E6F2"/><rect x="{x}" y="626" width="330" height="10" rx="5" fill="{c}"/>'
    b += t(x + 24, 676, ti, 24, 800, INK) + lines(x + 24, 712, de, 19, 32, 500, MUTED)
b += f'<rect x="40" y="854" width="680" height="106" rx="16" fill="#F1ECFB"/>' + lines(64, 892, ["Trực tràng: đi ngoài ra máu, mót rặn, cảm giác đi chưa hết,", "phân nhỏ dẹt. Dễ nhầm với bệnh trĩ."], 20, 32, 600, INK)
b += src(H, "Hình sơ họa, không theo tỉ lệ")
files["utdt-vi-tri.svg"] = svg(W, H, b, "Vị trí khối u ở đại tràng phải, đại tràng trái, trực tràng và triệu chứng hay gặp")

# ---- 44. Yếu tố nguy cơ ----
W, H = 760, 740
b = head(W, "Yếu tố làm tăng nguy cơ", "Có yếu tố nguy cơ không có nghĩa là chắc chắn mắc bệnh")
A = [["Tuổi tăng dần, nhất là từ 45"], ["Từng có polyp hoặc ung thư", "đại trực tràng"], ["Cha mẹ, anh chị em ruột, con", "mắc ung thư đại trực tràng"], ["Hội chứng di truyền: Lynch,", "đa polyp gia đình (FAP)"],
     ["Viêm loét đại tràng, bệnh Crohn", "ở đại tràng nhiều năm"]]
B = [["Ăn nhiều thịt chế biến sẵn:", "xúc xích, thịt hun khói, lạp xưởng"], ["Ăn nhiều thịt đỏ, ít rau và", "ngũ cốc nguyên hạt"], ["Rượu bia"], ["Hút thuốc lá"], ["Thừa cân, béo bụng"], ["Ít vận động, ngồi nhiều"]]
b += column(40, 130, 330, 440, NAVY, "#E6F3FC", "KHÔNG THAY ĐỔI ĐƯỢC", A, 18, 26, 26) + column(390, 130, 330, 440, GRN, "#E8F8F0", "CÓ THỂ THAY ĐỔI", B, 18, 26, 26)
b += band(590, 92, ["Người có yếu tố ở cột trái có thể cần tầm soát sớm hơn", "và nội soi thường xuyên hơn."], size=19, gap=30)
b += src(H, "Theo ACS 2026, WCRF/AICR và USMSTF 2017")
files["utdt-nguy-co.svg"] = svg(W, H, b, "Yếu tố nguy cơ ung thư đại tràng thay đổi được và không thay đổi được")

# ---- 45. Bắt đầu tầm soát từ khi nào (hình đầu bài 2) ----
W, H = 760, 950
b = head(W, "Tầm soát từ bao nhiêu tuổi?", "Tùy mức nguy cơ của từng người")
rows = [(GRN, ["45", "tuổi"], "Nguy cơ trung bình", ["Không triệu chứng, không có người thân mắc bệnh.", "Tầm soát đều đến 75 tuổi; 76–85 tuổi hỏi bác sĩ."]),
        (BLU, ["40", "tuổi"], "Một người thân ruột thịt mắc bệnh từ 60 tuổi", ["Các lựa chọn xét nghiệm và khoảng cách giống", "người nguy cơ trung bình, nhưng bắt đầu sớm hơn."]),
        (ORG, ["40", "hoặc", "sớm hơn"], "Người thân mắc trước 60 tuổi, hoặc từ 2 người", ["Từ 40 tuổi, hoặc sớm hơn 10 năm so với tuổi người", "thân mắc trẻ nhất. Nội soi mỗi 5 năm."]),
        (RED, ["Theo", "chuyên", "khoa"], "Nguy cơ rất cao", ["Lynch: nội soi từ 20–25 tuổi, mỗi 1–2 năm.", "Viêm loét đại tràng, Crohn: từ 8 năm sau triệu chứng đầu."])]
for i, (c, lab, ti, de) in enumerate(rows):
    y = 130 + i * 158
    b += f'<rect x="40" y="{y}" width="680" height="142" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="132" height="142" rx="18" fill="{c}"/><rect x="154" y="{y}" width="18" height="142" fill="{c}"/>'
    if lab[0].isdigit():
        b += t(106, y + (78 if len(lab) == 2 else 60), lab[0], 44, 800, "#fff", "middle") + lines(106, y + (108 if len(lab) == 2 else 90), lab[1:], 19, 24, 700, "#fff", "middle")
    else:
        b += lines(106, y + 50, lab, 20, 28, 800, "#fff", "middle")
    b += t(192, y + 46, ti, 20, 800, INK) + lines(192, y + 82, de, 18, 30, 500, MUTED)
b += band(772, 116, ["Đã có triệu chứng như đi ngoài ra máu, thiếu máu, sụt cân:", "đi khám ngay ở mọi lứa tuổi, không chờ đến tuổi tầm soát."], "#FFECEE", DRED, 19, 32)
b += src(H, "Theo ACS 2026, USPSTF 2021, USMSTF 2017 và ACG 2021")
files["tsdt-bat-dau.svg"] = svg(W, H, b, "Tuổi bắt đầu tầm soát ung thư đại tràng theo mức nguy cơ")

# ---- 46. Các xét nghiệm tầm soát ----
W, H = 760, 960
b = head(W, "Các cách tầm soát và khoảng cách", "Xét nghiệm tốt nhất là xét nghiệm bạn thực hiện đều")
rows = [("Xét nghiệm phân", NAVY, [(BLU, "Tìm máu ẩn (FIT)", "Lấy mẫu tại nhà, không cần làm sạch ruột", "1 năm"),
                                   (BLU, "DNA hoặc RNA trong phân", "Nhạy hơn FIT nhưng dễ dương tính giả hơn", "3 năm")]),
        ("Nội soi và hình ảnh", NAVY, [(GRN, "Nội soi đại tràng toàn bộ", "Thấy và cắt được polyp ngay trong lúc soi", "10 năm"),
                                       (GRN, "Chụp CT đại tràng", "Vẫn cần làm sạch ruột; có tia X", "5 năm"),
                                       (GRN, "Nội soi đại tràng sigma", "Chỉ xem được phần cuối đại tràng", "5 năm")])]
y = 130
for ti, c, its in rows:
    b += t(40, y + 22, ti, 21, 800, c) + (t(720, y + 22, "Làm lại sau", 17, 700, MUTED, "end") if y == 130 else "")
    y += 38
    for cc, n, de, k in its:
        b += card(40, y, 680, 92, cc) + t(72, y + 40, n, 21, 800, INK) + t(72, y + 70, de, 17, 500, MUTED)
        b += f'<rect x="586" y="{y+22}" width="114" height="48" rx="24" fill="{cc}"/>' + t(643, y + 53, k, 20, 800, "#fff", "middle")
        y += 104
    y += 10
b += f'<rect x="40" y="{y+4}" width="680" height="84" rx="16" fill="#FFF4E5"/>'
b += lines(380, y + 38, ["Xét nghiệm máu tìm ung thư: chưa phải lựa chọn ưu tiên,", "chỉ dành cho người từ chối các cách trên."], 18, 28, 700, "#9A4B00", "middle")
b += band(y + 102, 60, ["Kết quả bất thường: cần nội soi đại tràng, tốt nhất trong 6 tháng."], "#FFECEE", DRED, 18)
H = y + 102 + 60 + 52
b += src(H, "Theo Hội Ung thư Hoa Kỳ (ACS) 2026, người nguy cơ trung bình")
files["tsdt-lua-chon.svg"] = svg(W, H, b, "Các xét nghiệm tầm soát ung thư đại tràng và khoảng cách làm lại")

# ---- 47. Chuẩn bị nội soi đại tràng ----
W, H = 760, 940
b = head(W, "Chuẩn bị nội soi đại tràng", "Ruột càng sạch, càng ít bỏ sót polyp")
b += steps([(PUR, "Trước 1 tuần: báo thuốc đang dùng", ["Thuốc chống đông, thuốc đái tháo đường, viên sắt.", "Không tự ngưng thuốc khi chưa hỏi bác sĩ."]),
            (GRN, "Ngày trước: ăn ít chất xơ", ["Cháo, cơm trắng, trứng, thịt nạc, cá.", "Tránh rau, trái cây có hạt, các loại hạt, đồ uống màu đỏ."]),
            (BLU, "Thuốc làm sạch ruột: chia 2 lần", ["Một nửa vào tối hôm trước, một nửa vào ngày soi.", "Uống đủ nước theo hướng dẫn."]),
            (ORG, "Ngừng uống đúng giờ bệnh viện dặn", ["Liều cuối thường bắt đầu 4–6 giờ trước khi soi", "và xong ít nhất 2 giờ trước khi soi."]),
            (NAVY, "Sau khi soi", ["Cần người đưa về nếu có tiêm thuốc an thần;", "không lái xe, không ký giấy tờ quan trọng trong ngày."])], y0=130, step=144, h=128, size=18)
b += band(852, 50, ["Đau bụng tăng, sốt, ra nhiều máu sau soi: đến bệnh viện ngay."], "#FFECEE", DRED, 18)
b += t(380, 926, "Theo USMSTF 2025. Bệnh viện có thể có hướng dẫn riêng.", 15, 400, SRC, "middle")
files["tsdt-chuan-bi.svg"] = svg(W, H, b, "Năm bước chuẩn bị nội soi đại tràng")

# ---- 48. Từ polyp đến ung thư (hình đầu bài 3) ----
W, H = 760, 700
b = head(W, "Từ polyp đến ung thư: nhiều năm", "Cắt polyp sớm là cách ngăn ung thư hình thành")
b += '<rect x="40" y="130" width="680" height="292" rx="20" fill="#fff" stroke="#D7E6F2"/>'
b += '<rect x="40" y="318" width="680" height="34" fill="#F7B7A8"/><rect x="40" y="352" width="680" height="24" fill="#EFA08E"/><rect x="40" y="376" width="680" height="26" fill="#D9826F"/>'
def poly(cx, rx, ry, stem, c):
    return f'<rect x="{cx-stem/2}" y="{318-ry*0.6}" width="{stem}" height="{ry*0.6+6}" fill="#F7B7A8"/><ellipse cx="{cx}" cy="{318-ry*1.25}" rx="{rx}" ry="{ry}" fill="{c}"/>'
b += poly(300, 17, 14, 13, "#F08A75") + poly(465, 38, 32, 24, "#D95F4A")
b += '<path d="M576 330 C566 270 590 236 622 246 C640 222 688 236 684 276 C704 300 694 330 690 340 C694 372 672 392 640 388 C606 398 584 372 576 330 Z" fill="#8E1F2F"/>'
b += '<circle cx="616" cy="282" r="9" fill="#B5384A"/><circle cx="652" cy="270" r="12" fill="#B5384A"/><circle cx="650" cy="320" r="10" fill="#B5384A"/>'
for x, a in [(125, ["Niêm mạc", "bình thường"]), (300, ["Polyp nhỏ", "dưới 10 mm"]), (465, ["Polyp lớn,", "loạn sản nặng"]), (635, ["Ung thư", "xâm lấn"])]:
    b += lines(x, 166, a, 18, 25, 800, INK, "middle")
b += f'<path d="M60 466 L690 466" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/><path d="M684 452 L708 466 L684 480 Z" fill="{NAVY}"/>'
b += t(380, 510, "Thường mất khoảng 10–20 năm", 24, 800, NAVY, "middle")
b += band(534, 104, ["Chỉ một phần nhỏ polyp thành ung thư. Polyp càng lớn, nguy cơ càng cao.", "Phần lớn polyp không gây triệu chứng, chỉ thấy khi nội soi."], size=18, gap=34)
b += src(H, "Hình sơ họa. Mốc thời gian theo Hội Ung thư Hoa Kỳ (ACS)")
files["polyp-tien-trien.svg"] = svg(W, H, b, "Quá trình từ polyp nhỏ đến ung thư đại tràng kéo dài nhiều năm")

# ---- 49. Lịch nội soi lại sau cắt polyp ----
W, H = 760, 1010
b = head(W, "Sau cắt polyp: bao lâu soi lại?", "Khi lần soi trước sạch ruột, soi hết đại tràng, cắt hết polyp")
b += f'<rect x="40" y="128" width="680" height="54" rx="12" fill="{NAVY}"/>' + t(60, 162, "Kết quả lần này", 18, 800, "#fff") + t(488, 162, "Hoa Kỳ 2020", 18, 800, "#fff", "middle") + t(642, 162, "Châu Âu 2020", 18, 800, "#fff", "middle")
rows = [(["Không có polyp"], "10 năm", "10 năm*", GRN, GRN),
        (["1–2 u tuyến ống", "dưới 10 mm"], "7–10 năm", "10 năm*", GRN, GRN),
        (["3–4 u tuyến ống", "dưới 10 mm"], "3–5 năm", "10 năm*", BLU, GRN),
        (["5–10 u tuyến dưới 10 mm"], "3 năm", "3 năm", ORG, ORG),
        (["U tuyến từ 10 mm, hoặc", "loạn sản độ cao"], "3 năm", "3 năm", ORG, ORG),
        (["Polyp răng cưa từ 10 mm", "hoặc có loạn sản"], "3 năm", "3 năm", ORG, ORG),
        (["Trên 10 u tuyến"], "1 năm", "3 năm", RED, ORG),
        (["Polyp từ 20 mm, cắt", "thành nhiều mảnh"], "6 tháng", "3–6 tháng", RED, RED)]
for i, (n, u, eu, c1, c2) in enumerate(rows):
    y = 192 + i * 80
    b += f'<rect x="40" y="{y}" width="680" height="72" rx="14" fill="#fff" stroke="#D7E6F2"/>' + lines(60, y + (42 if len(n) == 1 else 32), n, 19, 25, 700, INK)
    for cx, v, c in ((488, u, c1), (642, eu, c2)):
        b += f'<rect x="{cx-66}" y="{y+14}" width="132" height="44" rx="22" fill="{c}"/>' + t(cx, y + 43, v, 19, 800, "#fff", "middle")
b += lines(40, 860, ["* Không cần lịch theo dõi riêng: quay lại tầm soát như bình thường, hoặc soi", "lại sau 10 năm nếu không có chương trình tầm soát."], 17, 26, 500, MUTED)
b += band(902, 62, ["Bác sĩ nội soi chọn lịch dựa trên kết quả giải phẫu bệnh."], size=19)
b += src(H, "Theo USMSTF 2020 (Hoa Kỳ) và ESGE 2020 (châu Âu)")
files["polyp-theo-doi.svg"] = svg(W, H, b, "Lịch nội soi lại sau cắt polyp đại tràng theo hướng dẫn Hoa Kỳ và châu Âu")

# ---- 50. Các giai đoạn (hình đầu bài 4) ----
W, H = 760, 900
b = head(W, "Các giai đoạn ung thư đại tràng", "Dựa trên độ sâu của u, hạch và di căn")
L = [("Niêm mạc", "#FBD5CB", 46), ("Dưới niêm mạc", "#F7B7A8", 34), ("Lớp cơ", "#E58E7B", 54), ("Thanh mạc", "#C96A58", 20)]
y = 220
b += '<rect x="40" y="130" width="680" height="352" rx="20" fill="#fff" stroke="#D7E6F2"/>'
for n, c, h in L:
    b += f'<rect x="196" y="{y}" width="508" height="{h}" fill="{c}"/>' + t(184, y + h / 2 + 6, n, 17, 700, MUTED, "end")
    y += h
b += t(184, 420, "Hạch", 17, 700, MUTED, "end")
xs = [246, 348, 450, 552, 654]
deep = [30, 96, 152, 140, 152]
for x, d, n in zip(xs, deep, ["0", "I", "II", "III", "IV"]):
    b += f'<path d="M{x-34} 214 Q{x} {186} {x+34} 214 L{x+26} {220+d*0.7} Q{x} {220+d*1.12} {x-26} {220+d*0.7} Z" fill="#7A1B2C"/>'
    b += t(x, 172, n, 26, 800, NAVY, "middle")
    for k in (-20, 14):
        hot = n in ("III", "IV")
        b += f'<circle cx="{x+k}" cy="{414 + (8 if k > 0 else 0)}" r="11" fill="{"#7A1B2C" if hot else "#BFE3C8"}" stroke="#fff" stroke-width="2"/>'
b += f'<path d="M654 436 L654 456" stroke="{RED}" stroke-width="4"/><path d="M645 452 L654 468 L663 452 Z" fill="{RED}"/>'
b += t(632, 470, "gan, phổi…", 16, 700, DRED, "end")
rows = [("0", "Tế bào ung thư chỉ ở lớp niêm mạc"), ("I", "Vào lớp dưới niêm mạc hoặc lớp cơ, chưa tới hạch"), ("II", "Vượt qua lớp cơ, có thể qua thanh mạc; chưa tới hạch"),
        ("III", "Đã lan tới hạch bạch huyết gần khối u"), ("IV", "Đã di căn tới cơ quan xa: gan, phổi, phúc mạc…")]
for i, (n, de) in enumerate(rows):
    y = 500 + i * 66
    c = [GRN, GRN, BLU, ORG, RED][i]
    b += f'<rect x="40" y="{y}" width="680" height="56" rx="14" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="76" height="56" rx="14" fill="{c}"/>'
    b += t(78, y + 37, n, 24, 800, "#fff", "middle") + t(136, y + 36, de, 19, 600, INK)
b += t(380, 864, "Hình sơ họa, theo hệ thống phân giai đoạn TNM", 15, 400, SRC, "middle")
files["utdt-giai-doan.svg"] = svg(W, H, b, "Các giai đoạn 0, I, II, III, IV của ung thư đại tràng")

# ---- 51. Các bước chẩn đoán ----
W, H = 760, 930
b = head(W, "Từ nghi ngờ đến kế hoạch điều trị", "Các bước thường gặp")
b += steps([(BLU, "Nội soi đại tràng và sinh thiết", ["Nhìn thấy khối u, lấy mẫu nhỏ để xét nghiệm.", "Sinh thiết là bước khẳng định ung thư."]),
            (PUR, "Xét nghiệm mẫu u: MMR hoặc MSI", ["Làm cho mọi người bệnh: giúp chọn thuốc", "và tìm hội chứng Lynch di truyền."]),
            (NAVY, "Chụp CT ngực, bụng, chậu", ["Xem khối u, hạch, gan, phổi", "để xác định giai đoạn trước mổ."]),
            (ORG, "Xét nghiệm máu, gồm CEA", ["CEA làm mốc để theo dõi sau mổ,", "không dùng để chẩn đoán hay tầm soát."]),
            (GRN, "Hội chẩn đa chuyên khoa", ["Phẫu thuật, ung bướu, nội soi, chẩn đoán hình ảnh,", "giải phẫu bệnh cùng thống nhất kế hoạch."])], y0=130, step=146, h=130, size=18)
b += src(H, "Theo ESMO 2020, ASCRS 2022 và NICE NG151")
files["utdt-chan-doan.svg"] = svg(W, H, b, "Năm bước chẩn đoán ung thư đại tràng trước khi điều trị")

# ---- 52. Điều trị theo giai đoạn ----
W, H = 760, 980
b = head(W, "Điều trị theo giai đoạn", "Kế hoạch cụ thể do hội chẩn quyết định cho từng người")
rows = [("0", GRN, "Cắt qua nội soi", ["Thường không cần phẫu thuật nếu đã cắt trọn."]),
        ("I", GRN, "Phẫu thuật", ["Cắt đoạn ruột có u và hạch vùng. Một số u rất sớm có", "thể cắt qua nội soi. Thường không cần hóa trị."]),
        ("II", BLU, "Phẫu thuật, có thể thêm hóa trị", ["Hóa trị khi nguy cơ tái phát cao: u T4, thủng, tắc ruột,", "lấy dưới 12 hạch… Theo dõi nếu nguy cơ thấp."]),
        ("III", ORG, "Phẫu thuật, sau đó hóa trị 3–6 tháng", ["Giảm nguy cơ tái phát. U có thiếu hụt MMR: có thể thêm", "thuốc miễn dịch atezolizumab (NCCN 2026)."]),
        ("IV", RED, "Thuốc toàn thân theo đặc điểm khối u", ["Hóa trị, thuốc nhắm đích, thuốc miễn dịch. Mổ hoặc đốt", "ổ di căn gan, phổi ở người phù hợp; chăm sóc giảm nhẹ."])]
y = 130
for n, c, ti, de in rows:
    h = 104 if len(de) == 1 else 134
    b += f'<rect x="40" y="{y}" width="680" height="{h}" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="92" height="{h}" rx="18" fill="{c}"/><rect x="114" y="{y}" width="18" height="{h}" fill="{c}"/>'
    b += t(86, y + h / 2 + 11, n, 32, 800, "#fff", "middle") + t(152, y + 44, ti, 22, 800, INK) + lines(152, y + 78, de, 18, 30, 500, MUTED)
    y += h + 14
b += band(y + 6, 92, ["Mọi giai đoạn: vận động phù hợp, dinh dưỡng, bỏ thuốc lá,", "kiểm soát đau và hỗ trợ tâm lý."], size=19, gap=32)
H = y + 6 + 92 + 50
b += src(H, "Theo NICE NG151, ASCO 2022, ESMO và NCCN 2026")
files["utdt-dieu-tri.svg"] = svg(W, H, b, "Điều trị ung thư đại tràng theo giai đoạn 0 đến IV")

# ---- 53. Hồi phục sau mổ (hình đầu bài 5) ----
W, H = 760, 930
b = head(W, "Hồi phục sau mổ đại tràng", "Mốc thời gian tham khảo, thay đổi theo từng người")
st = [(BLU, ["Trong viện", "vài ngày"], "Ngồi dậy, tập đi sớm", ["Uống và ăn nhẹ lại sớm khi bác sĩ cho phép;", "tập thở, tập đi, kiểm soát đau."]),
      (GRN, ["2–4 tuần", "đầu"], "Ăn mềm, ít chất xơ, chia nhỏ bữa", ["Đi bộ mỗi ngày, tăng dần.", "Đại tiện có thể thất thường trong giai đoạn này."]),
      (ORG, ["Đến", "6–8 tuần"], "Tránh mang vật nặng", ["Không nhấc vật nặng để phòng thoát vị vết mổ.", "Thêm dần rau và chất xơ."]),
      (PUR, ["Khoảng", "4–8 tuần"], "Hóa trị (nếu cần)", ["Bác sĩ ung bướu chọn thời điểm khi vết mổ đã lành", "và cơ thể hồi phục đủ."]),
      (NAVY, ["Những", "năm sau"], "Vận động đều, tái khám đúng hẹn", ["Tập thể dục có kế hoạch giúp giảm tái phát", "ở người giai đoạn III hoặc II nguy cơ cao."])]
for i, (c, tm, ti, de) in enumerate(st):
    y = 130 + i * 132
    b += f'<rect x="40" y="{y}" width="680" height="118" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="150" height="118" rx="18" fill="{c}"/><rect x="172" y="{y}" width="18" height="118" fill="{c}"/>'
    b += lines(115, y + 54, tm, 20, 28, 800, "#fff", "middle") + t(210, y + 38, ti, 21, 800, INK) + lines(210, y + 70, de, 18, 28, 500, MUTED)
b += band(796, 82, ["Sốt, đau bụng tăng, nôn nhiều, vết mổ chảy mủ:", "liên hệ bệnh viện ngay."], "#FFECEE", DRED, 19, 30)
b += src(H, "Theo ERAS Society 2025, NICE NG151 và ESMO 2026")
files["smdt-hoi-phuc.svg"] = svg(W, H, b, "Các mốc hồi phục sau phẫu thuật ung thư đại tràng")

# ---- 54. Hậu môn nhân tạo ----
W, H = 760, 790
b = head(W, "Hậu môn nhân tạo: bình thường hay không?", "Quan sát mỗi lần thay túi", 31)
A = [["Màu hồng hoặc đỏ, ẩm"], ["Hơi sưng trong những tuần đầu,", "nhỏ lại dần"], ["Rớm chút máu khi lau"], ["Không đau khi chạm vào"], ["Da xung quanh lành, không rát"]]
B = [["Màu tím, xanh hoặc đen"], ["Chảy máu nhiều, không cầm"], ["Không ra phân, không ra hơi", "kèm đau bụng, nôn"], ["Tụt vào trong hoặc sa ra", "nhiều hơn trước"], ["Da quanh đỏ rát, loét, túi hay rò"], ["Phân lỏng rất nhiều, khát, tiểu ít"]]
b += column(40, 130, 330, 450, GRN, "#E8F8F0", "BÌNH THƯỜNG", A, 18, 26, 28) + column(390, 130, 330, 450, RED, "#FFECEE", "LIÊN HỆ BỆNH VIỆN", B, 18, 26, 28)
b += band(602, 124, ["Thay túi: thường 1–2 lần mỗi tuần, hoặc ngay khi rò.", "Xả túi khi đầy khoảng 1/3 đến 1/2.", "Khoét lỗ đế vừa sát miệng để phân không chạm da."], size=18, gap=32)
b += src(H, "Tổng hợp theo ASCRS 2022 và tài liệu cho người bệnh của ACS")
files["smdt-hau-mon-nhan-tao.svg"] = svg(W, H, b, "Hậu môn nhân tạo bình thường và dấu hiệu cần liên hệ bệnh viện")

# ---- 55. Lịch theo dõi ----
W, H = 760, 760
b = head(W, "Lịch theo dõi sau điều trị", "Thường áp dụng cho giai đoạn II và III, trong 5 năm")
b += f'<rect x="40" y="128" width="680" height="54" rx="12" fill="{NAVY}"/>' + t(60, 162, "Kiểm tra", 18, 800, "#fff") + t(440, 162, "Năm 1–2", 18, 800, "#fff", "middle") + t(620, 162, "Năm 3–5", 18, 800, "#fff", "middle")
rows = [(["Khám và xét", "nghiệm CEA"], ["Mỗi 3–6", "tháng"], ["Mỗi", "6 tháng"], BLU), (["CT ngực,", "bụng, chậu"], ["Mỗi 6–12", "tháng"], ["Mỗi 6–12", "tháng"], PUR)]
for i, (n, a1, a2, c) in enumerate(rows):
    y = 194 + i * 114
    b += f'<rect x="40" y="{y}" width="680" height="102" rx="16" fill="#fff" stroke="#D7E6F2"/>' + lines(60, y + 46, n, 21, 30, 800, INK)
    for cx, v in ((440, a1), (620, a2)):
        b += f'<rect x="{cx-82}" y="{y+14}" width="164" height="74" rx="16" fill="{c}"/>' + lines(cx, y + 45, v, 19, 26, 800, "#fff", "middle")
b += '<rect x="40" y="422" width="680" height="160" rx="16" fill="#fff" stroke="#D7E6F2"/>' + t(60, 462, "Nội soi đại tràng", 21, 800, INK)
b += f'<path d="M90 512 L670 512" stroke="#CFE0F0" stroke-width="6" stroke-linecap="round"/>'
for x, a in ((180, "1 năm"), (380, "3 năm sau đó"), (580, "mỗi 5 năm")):
    b += f'<circle cx="{x}" cy="512" r="14" fill="{GRN}" stroke="#fff" stroke-width="4"/>' + t(x, 556, a, 19, 800, INK, "middle")
b += band(600, 96, ["Soi sớm hơn (3–6 tháng) nếu trước mổ chưa soi hết đại tràng.", "Có thể dày hơn khi phát hiện polyp mới."], size=18, gap=32)
b += src(H, "Theo NCCN và ASCRS; NICE khuyên theo dõi CEA và CT trong 3 năm đầu")
files["smdt-theo-doi.svg"] = svg(W, H, b, "Lịch theo dõi sau điều trị ung thư đại tràng: khám, CEA, CT và nội soi")

# ---- 56. Cách cắt polyp theo kích thước ----
W, H = 760, 800
b = head(W, "Cắt polyp: kích thước nào, cách nào?", "Nguyên tắc: cắt trọn polyp kèm một viền niêm mạc lành")
rows = [("Dưới 10 mm", GRN, 13, "Thòng lọng lạnh, không dùng điện", ["Lấy thêm viền lành 1–2 mm.", "Thường về trong ngày."]),
        ("10–19 mm", BLU, 22, "Thòng lọng có dòng điện", ["Dành cho polyp không cuống.", "Theo dõi chảy máu trong khoảng 2 tuần."]),
        ("Từ 20 mm", ORG, 34, "Tiêm nâng niêm mạc rồi cắt (EMR)", ["Đốt viền vết cắt để giảm mọc lại.", "Cắt nhiều mảnh: soi kiểm tra trong khoảng 6 tháng."]),
        ("Nghi ung thư sâu", RED, 40, "Hội chẩn, có thể cần phẫu thuật", ["Một số trường hợp chọn lọc cắt tách dưới", "niêm mạc (ESD) tại trung tâm có kinh nghiệm."])]
for i, (n, c, r, ti, de) in enumerate(rows):
    y = 130 + i * 142
    b += f'<rect x="40" y="{y}" width="680" height="128" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="190" height="128" rx="18" fill="#F1F6FB"/>'
    b += f'<path d="M62 {y+88} L208 {y+88}" stroke="#E58E7B" stroke-width="8" stroke-linecap="round"/><path d="M{135-r} {y+84} A{r} {r} 0 0 1 {135+r} {y+84} Z" fill="{c}"/>'
    b += t(135, y + 116, n, 19, 800, INK, "middle") + t(250, y + 44, ti, 21, 800, INK) + lines(250, y + 76, de, 18, 28, 500, MUTED)
b += band(702, 56, ["Không dùng kìm sinh thiết để cắt polyp vì dễ bỏ sót mô."], size=18)
b += src(H, "Theo ESGE 2024 (Hội Nội soi Tiêu hóa châu Âu)")
files["polyp-cach-cat.svg"] = svg(W, H, b, "Cách cắt polyp đại tràng theo kích thước, từ dưới 10 mm đến trên 20 mm")

# ---- 57. Nhu cầu dinh dưỡng mỗi ngày ----
W, H = 760, 860
b = head(W, "Mỗi ngày cần ăn uống bao nhiêu?", "Tính theo cân nặng của người bệnh ung thư đã ổn định sau mổ", 32)
b += f'<rect x="40" y="128" width="680" height="54" rx="12" fill="{NAVY}"/>' + t(60, 162, "Nhu cầu", 18, 800, "#fff") + t(484, 162, "Nặng 50 kg", 18, 800, "#fff", "middle") + t(636, 162, "Nặng 60 kg", 18, 800, "#fff", "middle")
rows = [("Năng lượng", "25–30 kcal cho mỗi kg", ["1.250–1.500", "kcal"], ["1.500–1.800", "kcal"], ORG),
        ("Chất đạm", "Ít nhất 1,2 g cho mỗi kg", ["Ít nhất", "60 g"], ["Ít nhất", "72 g"], GRN),
        ("Nước", "30–40 ml cho mỗi kg", ["1,5–2 lít"], ["1,8–2,4 lít"], BLU)]
for i, (n, d, a1, a2, c) in enumerate(rows):
    y = 194 + i * 108
    b += f'<rect x="40" y="{y}" width="680" height="96" rx="16" fill="#fff" stroke="#D7E6F2"/>' + t(60, y + 42, n, 22, 800, INK) + t(60, y + 72, d, 18, 500, MUTED)
    for cx, v in ((484, a1), (636, a2)):
        b += f'<rect x="{cx-70}" y="{y+12}" width="140" height="72" rx="16" fill="{c}"/>' + lines(cx, y + (55 if len(v) == 1 else 43), v, 19, 26, 800, "#fff", "middle")
b += '<rect x="40" y="530" width="680" height="182" rx="16" fill="#E8F8F0"/>' + t(64, 568, "60 g đạm có thể đến từ (ước tính)", 20, 800, "#067647")
b += dots(74, 606, ["150 g thịt nạc hoặc cá: khoảng 30 g", "1 quả trứng và 1 ly sữa 200 ml: khoảng 13 g", "100 g đậu phụ và cơm trong ngày: khoảng 20 g"], GRN, 19, 38)
b += band(728, 82, ["Không nhịn ăn, không theo chế độ keto.", "Suy tim, suy thận: hỏi bác sĩ lượng nước và đạm phù hợp."], "#FFECEE", DRED, 18, 30)
b += src(H, "Theo Bộ Y tế, Quyết định 1768/QĐ-BYT ngày 18/6/2026")
files["smdt-dinh-duong.svg"] = svg(W, H, b, "Nhu cầu năng lượng, chất đạm và nước mỗi ngày của người bệnh ung thư")

# ======================= ĐỢT 5 (23/12/2026): chuyên đề Ung thư dạ dày =======================
def pill(cx, cy, s, c, w=150, h=44, size=18):
    return f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{h/2}" fill="{c}"/>' + t(cx, round(cy + size * 0.36, 1), s, size, 800, "#fff", "middle")

# ---- 58. Dấu hiệu cần đi khám (hình đầu bài 1) ----
W, H = 760, 932
b = head(W, "Ung thư dạ dày: khi nào cần đi khám?", "Giai đoạn sớm thường không có triệu chứng", 32)
b += panel(40, 130, 680, 378, ORG, "#FFF4E5", "ĐI KHÁM VÀ NỘI SOI SỚM")
b += dots(70, 226, ["Khó tiêu mới xuất hiện: nữ từ 35, nam từ 40 tuổi", "Khó tiêu không đỡ khi uống thuốc, hoặc hay tái phát", "Nuốt nghẹn tăng dần",
                    "Sụt cân không chủ ý", "Thiếu máu, xanh xao, mệt không rõ lý do", "Nôn tái diễn, nôn ra thức ăn cũ", "Sờ thấy khối ở vùng bụng trên"], ORG, 19, 42)
b += panel(40, 528, 680, 260, RED, "#FFECEE", "ĐI CẤP CỨU NGAY")
b += dots(70, 622, ["Nôn ra máu, hoặc chất sẫm như bã cà phê", "Phân đen như nhựa đường, kèm choáng, vã mồ hôi", "Đau bụng dữ dội, đột ngột, bụng cứng", "Nôn liên tục, hoặc nghẹn không nuốt được cả nước"], RED, 19, 42)
b += band(808, 72, ["Các dấu hiệu này không chắc là ung thư,", "nhưng cần nội soi để tìm nguyên nhân."], size=18, gap=27)
b += src(H, "Theo Bộ Y tế (QĐ 3127) và đồng thuận VNAGE 2022")
files["utdd-dau-hieu.svg"] = svg(W, H, b, "Dấu hiệu cần đi khám sớm và cần cấp cứu trong ung thư dạ dày")

# ---- 59. Vị trí khối u và triệu chứng gợi ý ----
W, H = 760, 950
b = head(W, "Ung thư hay nằm ở đâu trong dạ dày?", "Hình nhìn từ phía trước: bên trái người bệnh ở phía phải hình", 31)
b += '<rect x="40" y="126" width="680" height="484" rx="22" fill="#fff" stroke="#D7E6F2"/>'
DD = "M372 236 C376 300 408 342 398 396 C390 436 336 444 286 446 L286 500 C330 510 356 566 432 566 C546 560 616 470 616 344 C616 246 574 186 504 186 C454 186 420 208 414 236 Z"
b += f'<clipPath id="ddvt"><path d="{DD}"/></clipPath>'
b += '<path d="M393 140 L393 246" stroke="#F3C6BA" stroke-width="42" fill="none"/>'
b += '<path d="M290 473 C232 470 192 484 188 520 L188 590" stroke="#E9D5A8" stroke-width="46" fill="none" stroke-linejoin="round"/>'
b += '<g clip-path="url(#ddvt)"><path d="M260 170 H640 V580 H260 Z" fill="#F7B7A8"/><path d="M360 170 H640 V262 H360 Z" fill="#F9CFC4"/><path d="M260 400 L402 400 L490 580 L260 580 Z" fill="#C4472F"/></g>'
b += f'<path d="{DD}" fill="none" stroke="#B5543F" stroke-width="5"/>'
b += '<path d="M380 250 C388 304 414 342 402 398" fill="none" stroke="#B42318" stroke-width="13" stroke-linecap="round"/>'
b += '<path d="M286 442 V504" stroke="#7A1B2C" stroke-width="12" stroke-linecap="round"/>'
b += t(346, 176, "Thực quản", 18, 600, MUTED, "end") + t(512, 226, "Đáy vị", 19, 700, INK, "middle") + t(512, 250, "12%", 19, 700, INK, "middle") + t(516, 366, "Thân vị", 20, 700, INK, "middle")
b += t(352, 236, "Tâm vị 9%", 19, 700, INK, "end")
b += lines(366, 318, ["Bờ cong nhỏ", "18–30%"], 22, 30, 800, DRED, "end")
b += t(368, 490, "Hang môn vị", 20, 800, "#fff", "middle") + t(394, 526, "60–70%", 28, 800, "#fff", "middle")
b += t(266, 536, "Môn vị", 18, 700, "#7A1B2C", "middle") + t(222, 584, "Tá tràng", 18, 600, MUTED)
b += lines(628, 486, ["Bờ cong", "lớn 3%"], 18, 24, 600, MUTED)
for i, (c, ti, de) in enumerate([("#C4472F", "Hang môn vị", "Mau no; u gây hẹp thì nôn ra thức ăn cũ"),
                                 ("#F2994A", "Thân vị, bờ cong", "Kín đáo: đau âm ỉ, chán ăn, thiếu máu"),
                                 ("#2D9CDB", "Gần thực quản", "Nuốt nghẹn tăng dần, từ đồ đặc đến đồ lỏng")]):
    y = 626 + i * 66
    b += f'<rect x="40" y="{y}" width="680" height="56" rx="14" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="12" height="56" rx="6" fill="{c}"/>'
    b += t(70, y + 36, ti, 20, 800, INK) + t(256, y + 36, de, 18, 500, MUTED)
b += band(834, 56, ["Triệu chứng chỉ gợi ý. Muốn biết chắc cần nội soi và sinh thiết."], size=18)
b += src(H, "Tỉ lệ theo Bộ Y tế (QĐ 3127). Hình sơ họa, không theo tỉ lệ thật")
files["utdd-vi-tri.svg"] = svg(W, H, b, "Các vùng của dạ dày, nơi ung thư hay gặp và triệu chứng gợi ý")

# ---- 60. Yếu tố nguy cơ ----
W, H = 760, 790
b = head(W, "Yếu tố làm tăng nguy cơ", "Có yếu tố nguy cơ không có nghĩa là chắc chắn mắc bệnh")
A = [["Tuổi tăng dần; nam mắc nhiều", "gấp 2–4 lần nữ"], ["Cha mẹ, anh chị em ruột, con", "bị ung thư dạ dày"], ["Viêm teo, chuyển sản ruột,", "loạn sản dạ dày"], ["Từng cắt một phần dạ dày"], ["Viêm dạ dày tự miễn"], ["Đột biến gen CDH1 (hiếm)"]]
B = [["Nhiễm vi khuẩn HP:", "nguy cơ gấp khoảng 6 lần,", "nhưng điều trị được"], ["Ăn mặn, đồ muối, đồ khô,", "đồ hun khói"], ["Ít rau, ít trái cây tươi"], ["Hút thuốc lá"], ["Rượu bia"], ["Thức ăn để lâu, không giữ lạnh"]]
b += column(40, 130, 330, 490, NAVY, "#E6F3FC", "KHÔNG THAY ĐỔI ĐƯỢC", A, 18, 26, 26) + column(390, 130, 330, 490, GRN, "#E8F8F0", "CÓ THỂ THAY ĐỔI", B, 18, 26, 26)
b += band(640, 92, ["Có yếu tố ở cột trái: hỏi bác sĩ về nội soi định kỳ.", "Cột phải: những việc bạn làm được ngay hôm nay."], size=19, gap=30)
b += src(H, "Theo Bộ Y tế (QĐ 3127) và ACG 2025")
files["utdd-nguy-co.svg"] = svg(W, H, b, "Yếu tố nguy cơ ung thư dạ dày thay đổi được và không thay đổi được")

# ---- 61. Ai nên xét nghiệm HP (hình đầu bài 2) ----
W, H = 760, 900
b = head(W, "Ai nên xét nghiệm vi khuẩn HP?", "Đã xét nghiệm và dương tính thì nên điều trị")
b += panel(40, 130, 680, 336, GRN, "#E8F8F0", "NÊN XÉT NGHIỆM")
b += dots(70, 226, ["Loét dạ dày, loét hành tá tràng (đang hoặc từng bị)", "Khó tiêu kéo dài", "Cha mẹ, anh chị em ruột, con bị ung thư dạ dày",
                    "Viêm teo, chuyển sản ruột, loạn sản dạ dày", "Đã cắt ung thư dạ dày qua nội soi hoặc phẫu thuật", "Đã cắt u tuyến, polyp tăng sản của dạ dày"], GRN, 19, 42)
b += panel(40, 486, 680, 252, ORG, "#FFF4E5", "NÊN CÂN NHẮC VỚI BÁC SĨ")
b += dots(70, 582, ["Uống lâu dài aspirin hoặc thuốc kháng viêm", "Cần thuốc giảm acid (PPI) kéo dài vì trào ngược", "Thiếu máu thiếu sắt chưa rõ nguyên nhân", "Khỏe mạnh nhưng lo ung thư dạ dày"], ORG, 19, 42)
b += band(758, 82, ["Việt Nam chưa khuyến cáo xét nghiệm hàng loạt cho mọi người.", "Đừng tự xét nghiệm rồi tự mua kháng sinh."], size=18, gap=30)
b += src(H, "Theo Bộ Y tế (QĐ 708) và đồng thuận VNAGE 2022")
files["hp-ai-can-xet-nghiem.svg"] = svg(W, H, b, "Ai nên xét nghiệm và điều trị vi khuẩn HP theo Bộ Y tế và VNAGE")

# ---- 62. 100 người nhiễm HP ----
W, H = 760, 700
b = head(W, "Trong 100 người nhiễm HP", "Mỗi hình là một người; theo dõi suốt đời")
b += '<rect x="40" y="126" width="680" height="444" rx="22" fill="#fff" stroke="#D7E6F2"/>'
def nguoi(x, y, c):
    return f'<circle cx="{x}" cy="{y}" r="8.5" fill="{c}"/><path d="M{x-12} {y+27} v-7 a12 9 0 0 1 24 0 v7 Z" fill="{c}"/>'
for k in range(100):
    r, q = divmod(k, 10)
    c = RED if k < 3 else (ORG if k < 13 else "#B9CFE2")
    b += nguoi(84 + q * 35, 158 + r * 40, c)
for y, c, so, de in [(206, RED, "1–3 người", ["bị ung thư dạ dày,", "thường sau nhiều năm"]), (328, ORG, "Khoảng 10 người", ["bị loét dạ dày", "hoặc tá tràng"]), (450, "#7FA3C2", "Phần lớn còn lại", ["viêm dạ dày nhẹ,", "không có biến chứng nặng"])]:
    b += f'<rect x="444" y="{y-28}" width="10" height="92" rx="5" fill="{c}"/>' + t(470, y, so, 24, 800, INK) + lines(470, y + 32, de, 18, 26, 500, MUTED)
b += band(588, 56, ["Diệt HP giảm khoảng 36% nguy cơ mắc ung thư dạ dày."], "#E8F8F0", DGRN, 19)
b += src(H, "Theo VNAGE 2022 và phân tích gộp Ford 2025. Màu đỏ vẽ ở mức cao nhất (3 người)")
files["hp-100-nguoi.svg"] = svg(W, H, b, "Trong 100 người nhiễm vi khuẩn HP: khoảng 10 người bị loét, 1 đến 3 người bị ung thư dạ dày")

# ---- 63. Các xét nghiệm tìm HP ----
W, H = 760, 860
b = head(W, "Nên chọn xét nghiệm HP nào?", "Mục tiêu: biết vi khuẩn có đang hoạt động hay không")
rows = [("Test thở", GRN, "NÊN DÙNG", ["Thổi hơi, không cần nội soi.", "Dùng để chẩn đoán và kiểm tra sau điều trị."]),
        ("Test nhanh khi nội soi", GRN, "NÊN DÙNG", ["Làm trên mẫu sinh thiết.", "Thuận tiện nhất nếu bạn đã cần nội soi."]),
        ("Tìm kháng nguyên trong phân", BLU, "THAY THẾ", ["Không cần nội soi, dùng nhiều trên thế giới;", "dữ liệu ở người lớn Việt Nam còn ít."]),
        ("Xét nghiệm máu (kháng thể)", RED, "KHÔNG NÊN", ["Có thể còn dương tính rất lâu", "sau khi vi khuẩn đã hết."])]
for i, (n, c, p, de) in enumerate(rows):
    y = 130 + i * 134
    b += card(40, y, 680, 120, c) + t(72, y + 42, n, 22, 800, INK) + lines(72, y + 74, de, 18, 28, 500, MUTED) + pill(617, y + 34, p, c, 158, 40, 17)
b += '<rect x="40" y="672" width="680" height="128" rx="16" fill="#FFF4E5"/>' + t(64, 710, "Để kết quả không bị sai, trước khi làm test:", 20, 800, "#9A4B00")
b += dots(74, 746, ["Ngưng kháng sinh và bismuth ít nhất 4 tuần", "Ngưng thuốc giảm acid nhóm PPI ít nhất 2 tuần (hỏi bác sĩ trước)"], ORG, 18, 34)
b += src(H, "Theo đồng thuận VNAGE 2022")
files["hp-xet-nghiem.svg"] = svg(W, H, b, "So sánh test thở, test nhanh khi nội soi, xét nghiệm phân và xét nghiệm máu tìm HP")

# ---- 64. Uống thuốc diệt HP đúng cách ----
W, H = 760, 950
b = head(W, "Uống thuốc diệt HP cho đúng", "Lần đầu tiên là lần dễ thành công nhất")
b += steps([(GRN, "Đủ 4 thuốc, đủ 14 ngày", ["Không tự bỏ thuốc khi thấy đỡ đau."]),
            (BLU, "Thuốc giảm acid: trước bữa ăn 30 phút", ["Bữa sáng và bữa tối. Kháng sinh uống cùng bữa ăn."]),
            (PUR, "Uống với một ly nước đầy", ["Tránh sữa, đồ nhiều canxi: uống trước 1 giờ hoặc sau 2 giờ."]),
            (RED, "Không rượu bia, không thuốc lá", ["Kiêng rượu bia thêm ít nhất 3 ngày sau khi hết thuốc."]),
            (ORG, "Phân sẫm màu do bismuth là bình thường", ["Phân đen như nhựa đường, dính, hôi: đi khám ngay."]),
            (NAVY, "Kiểm tra lại sau ít nhất 4 tuần", ["Hết đau không có nghĩa là đã hết vi khuẩn."])], y0=130, step=122, h=108, title_size=21, size=18)
b += t(380, 890, "Tê bì, phát ban: ngưng thuốc và báo bác sĩ. Khó thở: gọi 115.", 18, 700, DRED, "middle")
b += src(H, "Theo đồng thuận VNAGE 2022 và thông tin thuốc MedlinePlus")
files["hp-uong-thuoc.svg"] = svg(W, H, b, "Sáu lưu ý khi uống thuốc diệt HP bốn thuốc có bismuth")

# ---- 65. Từ viêm mạn đến ung thư (hình đầu bài 3) ----
W, H = 760, 900
b = head(W, "Từ viêm mạn đến ung thư dạ dày", "Nhiều năm, nhiều bước; phần lớn không đi hết con đường này", 32)
b += '<rect x="40" y="126" width="680" height="318" rx="20" fill="#fff" stroke="#D7E6F2"/>'
def tuyen(x, y0, w, h, c, lum="#FFFFFF"):
    return f'<path d="M{x-w/2} {y0} v{h-w/2} a{w/2} {w/2} 0 0 0 {w} 0 v-{h-w/2} Z" fill="{c}"/><path d="M{x} {y0+5} v{h-w-2}" stroke="{lum}" stroke-width="4" stroke-linecap="round"/>'
# các lớp của thành dạ dày; bề mặt niêm mạc mỏng đi ở đoạn viêm teo
b += '<path d="M56 350 V238 H176 C198 238 196 286 218 286 H300 C322 286 318 256 340 256 H444 C458 256 458 242 472 242 H606 V350 Z" fill="#FCE3DB"/>'
b += '<path d="M56 350 H704 V364 H56 Z" fill="#E9A693"/><path d="M56 364 H704 V400 H56 Z" fill="#F6CFC3"/><path d="M56 400 H704 V430 H56 Z" fill="#D9826F"/>'
for n, x in [("Viêm mạn", 118), ("Viêm teo", 258), ("Chuyển sản|ruột", 394), ("Loạn sản", 530), ("Ung thư", 656)]:
    a = n.split("|")
    b += lines(x, 166 if len(a) == 2 else 178, a, 19, 24, 800, INK, "middle")
for x in (70, 94, 118, 142, 166):
    b += tuyen(x, 238, 15, 98, "#F08A75")
for x, y in ((82, 268), (106, 292), (130, 262), (154, 300), (82, 312), (130, 318), (106, 338), (154, 336), (82, 342), (178, 286), (178, 326)):
    b += f'<circle cx="{x}" cy="{y}" r="4" fill="#6A4FBF"/>'
for x in (226, 260, 294):
    b += tuyen(x, 286, 15, 48, "#F08A75")
for x, y in ((243, 306), (277, 316), (243, 334), (277, 338), (310, 322), (210, 324)):
    b += f'<circle cx="{x}" cy="{y}" r="4" fill="#6A4FBF"/>'
for x in (350, 379, 408, 437):
    b += tuyen(x, 256, 22, 84, "#4C93C3")
    for yy in (272, 290, 308):
        b += f'<circle cx="{x-6}" cy="{yy}" r="4.5" fill="#fff"/><circle cx="{x+6}" cy="{yy+9}" r="4.5" fill="#fff"/>'
for x, h in ((482, 92), (500, 100), (518, 86), (536, 101), (554, 90), (572, 99), (590, 88)):
    b += tuyen(x, 242, 17, h, "#8E5AA8", "#E4D3EE")
b += '<path d="M604 256 C612 222 636 238 652 222 C674 208 702 222 700 254 C706 292 694 330 702 372 C698 418 670 412 654 424 C630 428 614 402 610 374 C598 342 612 302 604 256 Z" fill="#7A1B2C"/>'
for x, y, r in ((634, 268, 11), (670, 250, 9), (680, 304, 12), (640, 322, 10), (664, 372, 11), (632, 378, 7)):
    b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#B5384A"/>'
b += f'<path d="M60 474 L690 474" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/><path d="M684 460 L708 474 L684 488 Z" fill="{NAVY}"/>'
b += f'<rect x="246" y="454" width="268" height="40" rx="20" fill="{NAVY}"/>' + t(380, 481, "Thường kéo dài nhiều năm", 18, 800, "#fff", "middle")
rows = [(GRN, "Viêm teo, chuyển sản ruột", ["Chưa phải ung thư. Khoảng 2 trên 1.000 người có chuyển", "sản ruột tiến triển thành ung thư mỗi năm."]),
        (ORG, "Loạn sản", ["Chưa xâm lấn, nhưng gần ung thư nhất. Cần đánh giá lại", "sớm; thấy tổn thương thì cắt qua nội soi."]),
        (BLU, "Có thể làm chậm lại", ["Diệt HP, bỏ thuốc lá, ăn nhạt, và soi lại đúng hẹn", "nếu thuộc nhóm nguy cơ cao."])]
for i, (c, ti, de) in enumerate(rows):
    y = 510 + i * 118
    b += card(40, y, 680, 106, c) + t(72, y + 36, ti, 21, 800, INK) + lines(72, y + 65, de, 18, 25, 500, MUTED)
b += src(H, "Hình sơ họa. Số liệu theo AGA 2020 và ACG 2025")
files["tut-chuoi-tien-trien.svg"] = svg(W, H, b, "Chuỗi thay đổi của niêm mạc dạ dày: viêm mạn, viêm teo, chuyển sản ruột, loạn sản, ung thư")

# ---- 66. Bao lâu nội soi lại ----
W, H = 760, 890
b = head(W, "Bao lâu cần nội soi lại?", "Sau khi đã điều trị vi khuẩn HP (nếu có)")
b += f'<rect x="40" y="128" width="680" height="54" rx="12" fill="{NAVY}"/>' + t(60, 162, "Kết quả nội soi và sinh thiết", 18, 800, "#fff") + t(618, 162, "Soi lại", 18, 800, "#fff", "middle")
rows = [(["Viêm teo hoặc chuyển sản ruột nhẹ, chỉ ở", "hang vị, không có yếu tố nguy cơ"], ["Không cần", "định kỳ"], GRN),
        (["Nhẹ, nhưng có người thân ruột thịt bị ung thư", "dạ dày, hoặc HP chưa sạch"], ["3 năm"], BLU),
        (["Nặng, lan rộng (OLGA, OLGIM III–IV), hoặc", "chuyển sản ruột thể không hoàn toàn"], ["1–3 năm"], ORG),
        (["Loạn sản độ thấp, soi kỹ không thấy", "tổn thương"], ["12 tháng"], RED),
        (["Loạn sản độ cao, soi kỹ không thấy", "tổn thương"], ["6 tháng"], RED),
        (["Loạn sản và nhìn thấy tổn thương", "khi nội soi"], ["Cắt qua", "nội soi"], "#9F1239")]
for i, (n, v, c) in enumerate(rows):
    y = 194 + i * 96
    b += f'<rect x="40" y="{y}" width="680" height="84" rx="14" fill="#fff" stroke="#D7E6F2"/>' + lines(60, y + 36, n, 19, 27, 700, INK)
    b += f'<rect x="534" y="{y+10}" width="168" height="64" rx="{16 if len(v) == 2 else 32}" fill="{c}"/>' + lines(618, y + (49 if len(v) == 1 else 37), v, 21 if len(v) == 1 else 18, 25, 800, "#fff", "middle")
b += band(782, 62, ["Soi kỹ một lần, lấy đủ mẫu, quan trọng hơn soi thật nhiều lần."], size=18)
b += src(H, "Theo đồng thuận VNAGE 2022 và MAPS III 2025 (châu Âu)")
files["tut-lich-soi-lai.svg"] = svg(W, H, b, "Lịch nội soi lại theo mức độ viêm teo, chuyển sản ruột và loạn sản")

# ---- 67. Tầm soát từ mấy tuổi (hình đầu bài 4) ----
W, H = 760, 960
b = head(W, "Nội soi dạ dày từ mấy tuổi?", "Dành cho người chưa có triệu chứng")
rows = [(GRN, ["45–50", "tuổi"], "Không có yếu tố nguy cơ đặc biệt", ["Nội soi kiểm tra nếu có điều kiện (Bộ Y tế).", "Lần sau tùy kết quả lần soi đầu."]),
        (BLU, ["40", "tuổi"], "Cha mẹ, anh chị em ruột hoặc con mắc bệnh", ["Nội soi thường xuyên từ 40 tuổi (Bộ Y tế); sớm hơn", "nếu người thân mắc bệnh khi còn trẻ."]),
        (ORG, ["1–3", "năm một lần"], "Đã có viêm teo, chuyển sản ruột lan rộng", ["Soi lại định kỳ theo mức nguy cơ, không tính", "theo tuổi (VNAGE 2022)."]),
        (RED, ["Theo", "chuyên", "khoa"], "Nghi ung thư dạ dày di truyền", ["Nhiều người trong nhà mắc bệnh, hoặc có người mắc", "thể lan tỏa trước 50 tuổi: tư vấn di truyền."])]
for i, (c, lab, ti, de) in enumerate(rows):
    y = 130 + i * 158
    b += f'<rect x="40" y="{y}" width="680" height="142" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="132" height="142" rx="18" fill="{c}"/><rect x="154" y="{y}" width="18" height="142" fill="{c}"/>'
    if lab[0][0].isdigit():
        b += t(106, y + 76, lab[0], 36 if len(lab[0]) > 3 else 44, 800, "#fff", "middle") + t(106, y + 106, lab[1], 19 if len(lab[1]) < 6 else 18, 700, "#fff", "middle")
    else:
        b += lines(106, y + 50, lab, 20, 28, 800, "#fff", "middle")
    b += t(192, y + 46, ti, 20, 800, INK) + lines(192, y + 82, de, 18, 30, 500, MUTED)
b += band(776, 122, ["Đang sụt cân, nuốt nghẹn, nôn kéo dài, thiếu máu,", "đi ngoài phân đen hoặc khó tiêu kéo dài:", "đi khám ngay, không chờ đến tuổi tầm soát."], "#FFECEE", DRED, 19, 32)
b += src(H, "Theo Bộ Y tế (QĐ 3127), VNAGE 2022 và MAPS III 2025")
files["tsdd-bat-dau.svg"] = svg(W, H, b, "Tuổi bắt đầu nội soi tầm soát ung thư dạ dày theo mức nguy cơ")

# ---- 68. Xét nghiệm nào dùng được ----
W, H = 760, 890
b = head(W, "Xét nghiệm nào tìm được ung thư sớm?", "Khi tầm soát ở người chưa có triệu chứng", 32)
rows = [("Nội soi dạ dày", GRN, "TIN CẬY NHẤT", "Thấy tổn thương nhỏ và lấy được sinh thiết"),
        ("Test tìm vi khuẩn HP", BLU, "NÊN LÀM KÈM", "Không tìm ung thư, mà tìm nguyên nhân chữa được"),
        ("Pepsinogen trong máu", ORG, "CHỈ GỢI Ý", "Cho biết niêm mạc có thể bị teo, không thay nội soi"),
        ("X-quang dạ dày có cản quang", ORG, "ÍT DÙNG", "Kết quả bất thường vẫn phải nội soi"),
        ("CEA, CA 72-4, CA 19-9", RED, "KHÔNG DÙNG", "Thường bình thường ở giai đoạn sớm"),
        ("Siêu âm bụng, chụp CT", RED, "KHÔNG DÙNG", "Không thấy được ung thư giai đoạn sớm")]
for i, (n, c, p, de) in enumerate(rows):
    y = 130 + i * 106
    b += card(40, y, 680, 94, c) + t(72, y + 40, n, 22, 800, INK) + t(72, y + 72, de, 18, 500, MUTED) + pill(618, y + 33, p, c, 176, 38, 17)
b += band(774, 72, ["Gói khám chỉ có xét nghiệm máu và siêu âm", "chưa phải là tầm soát ung thư dạ dày."], "#FFF4E5", "#9A4B00", 18, 28)
b += src(H, "Theo Bộ Y tế (QĐ 3127), ACG 2025 và hướng dẫn Nhật Bản")
files["tsdd-lua-chon.svg"] = svg(W, H, b, "So sánh giá trị của nội soi, test HP, xét nghiệm máu, siêu âm trong tầm soát ung thư dạ dày")

# ---- 69. Chuẩn bị nội soi dạ dày ----
W, H = 760, 940
b = head(W, "Chuẩn bị nội soi dạ dày", "Dạ dày càng sạch, càng ít bỏ sót tổn thương nhỏ")
b += steps([(PUR, "Báo thuốc đang dùng", ["Thuốc chống đông, thuốc đái tháo đường, thuốc tiêm", "giảm cân. Không tự ngưng khi chưa hỏi bác sĩ."]),
            (ORG, "Hỏi trước nếu có làm test HP", ["Thường ngưng thuốc giảm acid PPI 2 tuần,", "kháng sinh và bismuth 4 tuần."]),
            (BLU, "Nhịn ăn, thường ít nhất 6 giờ", ["Nơi soi sẽ dặn giờ ngừng uống nước,", "nhất là khi có tiêm thuốc an thần."]),
            (GRN, "Uống thuốc tan bọt khi được đưa", ["Giúp bác sĩ nhìn rõ niêm mạc."]),
            (NAVY, "Sau khi soi", ["Hết tê họng mới ăn uống. Có tiêm an thần: cần người", "đưa về, không lái xe trong ngày."])], y0=130, step=144, h=128, size=18)
b += band(852, 50, ["Đau bụng dữ dội, nôn ra máu, phân đen: đến bệnh viện ngay."], "#FFECEE", DRED, 18)
b += t(380, 926, "Nơi nội soi có thể có hướng dẫn riêng, hãy làm theo.", 15, 400, SRC, "middle")
files["tsdd-chuan-bi.svg"] = svg(W, H, b, "Năm bước chuẩn bị nội soi dạ dày")

# ---- 70. Các giai đoạn ung thư dạ dày (hình đầu bài 5) ----
W, H = 760, 930
b = head(W, "Các giai đoạn ung thư dạ dày", "Dựa trên độ sâu của u, số hạch và di căn")
L = [("Niêm mạc", "#FBD5CB", 46), ("Dưới niêm mạc", "#F7B7A8", 34), ("Lớp cơ", "#E58E7B", 54), ("Thanh mạc", "#C96A58", 20)]
y = 220
b += '<rect x="40" y="130" width="680" height="352" rx="20" fill="#fff" stroke="#D7E6F2"/>'
for n, c, h in L:
    b += f'<rect x="196" y="{y}" width="508" height="{h}" fill="{c}"/>' + t(184, y + h / 2 + 6, n, 17, 700, MUTED, "end")
    y += h
b += t(184, 420, "Hạch", 17, 700, MUTED, "end")
xs = [246, 348, 450, 552, 654]
for x, d, n, hot in zip(xs, [28, 74, 128, 148, 152], ["0", "I", "II", "III", "IV"], [0, 0, 1, 3, 3]):
    b += f'<path d="M{x-34} 214 Q{x} {186} {x+34} 214 L{x+26} {220+d*0.7} Q{x} {220+d*1.12} {x-26} {220+d*0.7} Z" fill="#7A1B2C"/>'
    b += t(x, 172, n, 26, 800, NAVY, "middle")
    for j, k in enumerate((-28, -2, 24)):
        b += f'<circle cx="{x+k}" cy="{414 + (9 if j == 1 else 0)}" r="10" fill="{"#7A1B2C" if j < hot else "#BFE3C8"}" stroke="#fff" stroke-width="2"/>'
b += f'<path d="M654 438 L654 456" stroke="{RED}" stroke-width="4"/><path d="M645 452 L654 468 L663 452 Z" fill="{RED}"/>'
b += t(632, 470, "gan, phúc mạc, phổi…", 16, 700, DRED, "end")
rows = [("0", "Tế bào ung thư chỉ ở lớp bề mặt, chưa xâm nhập"), ("I", "Còn nông: tới dưới niêm mạc hoặc lớp cơ; ít hoặc chưa có hạch"), ("II", "Ăn sâu hơn, hoặc nhiều hạch hơn"),
        ("III", "Ăn sâu, thường đã lan nhiều hạch"), ("IV", "Di căn xa: gan, phúc mạc, phổi, xương, hạch ở xa")]
for i, (n, de) in enumerate(rows):
    y = 500 + i * 66
    c = [GRN, GRN, BLU, ORG, RED][i]
    b += f'<rect x="40" y="{y}" width="680" height="56" rx="14" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="76" height="56" rx="14" fill="{c}"/>'
    b += t(78, y + 37, n, 24, 800, "#fff", "middle") + t(136, y + 36, de, 18, 600, INK)
b += band(834, 48, ["“Ung thư dạ dày sớm”: u chưa vượt quá lớp dưới niêm mạc."], "#E8F8F0", DGRN, 18)
b += t(380, 910, "Hình sơ họa, theo hệ thống TNM (AJCC 8) trong hướng dẫn của Bộ Y tế", 15, 400, SRC, "middle")
files["utdd-giai-doan.svg"] = svg(W, H, b, "Các giai đoạn 0, I, II, III, IV của ung thư dạ dày")

# ---- 71. Các bước chẩn đoán ----
W, H = 760, 930
b = head(W, "Từ nghi ngờ đến kế hoạch điều trị", "Các bước thường gặp")
b += steps([(BLU, "Nội soi dạ dày và sinh thiết", ["Lấy 6–8 mẫu; giải phẫu bệnh khẳng định ung thư.", "Kết hợp tìm vi khuẩn HP."]),
            (NAVY, "Chụp CT ngực, bụng, chậu", ["Xem khối u, hạch, gan, phổi, dịch ổ bụng", "để xác định giai đoạn."]),
            (ORG, "Khi cần: siêu âm nội soi, nội soi ổ bụng", ["Đo độ sâu của u còn nông; tìm nốt di căn phúc mạc", "mà CT có thể không thấy."]),
            (PUR, "Xét nghiệm dấu ấn của khối u", ["HER2, PD-L1, MMR/MSI, CLDN18.2 khi bệnh tiến xa:", "giúp chọn thuốc phù hợp."]),
            (GRN, "Đánh giá dinh dưỡng và hội chẩn", ["Phẫu thuật, ung bướu, nội soi, hình ảnh, giải phẫu", "bệnh cùng thống nhất kế hoạch."])], y0=130, step=146, h=130, size=18)
b += src(H, "Theo Bộ Y tế (QĐ 3127), JGCA 2025 và ASCO 2026")
files["utdd-chan-doan.svg"] = svg(W, H, b, "Năm bước chẩn đoán ung thư dạ dày trước khi điều trị")

# ---- 72. Điều trị theo giai đoạn ----
W, H = 760, 900
b = head(W, "Điều trị theo giai đoạn", "Kế hoạch cụ thể do hội chẩn quyết định cho từng người")
rows = [(["Rất", "sớm"], GRN, "Cắt qua nội soi (ESD)", ["U còn ở lớp niêm mạc, nhỏ, đủ tiêu chuẩn. Giữ được", "dạ dày; sau đó diệt HP và nội soi theo hẹn."]),
        (["I"], BLU, "Phẫu thuật", ["Cắt dạ dày và vét hạch.", "Phần lớn không cần hóa trị sau mổ."]),
        (["II–III"], ORG, "Phẫu thuật kết hợp hóa trị", ["Vét hạch D2, ít nhất 15 hạch. Hóa trị sau mổ;", "u tiến triển tại chỗ có thể hóa trị trước mổ."]),
        (["IV"], RED, "Thuốc toàn thân theo dấu ấn khối u", ["Hóa trị, thuốc nhắm đích, thuốc miễn dịch. Mổ khi", "chảy máu, hẹp, thủng; chăm sóc giảm nhẹ sớm."])]
for i, (lab, c, ti, de) in enumerate(rows):
    y = 130 + i * 152
    b += f'<rect x="40" y="{y}" width="680" height="138" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="110" height="138" rx="18" fill="{c}"/><rect x="132" y="{y}" width="18" height="138" fill="{c}"/>'
    b += (t(95, y + 80, lab[0], 32, 800, "#fff", "middle") if len(lab) == 1 else lines(95, y + 63, lab, 24, 32, 800, "#fff", "middle"))
    b += t(170, y + 46, ti, 22, 800, INK) + lines(170, y + 80, de, 18, 30, 500, MUTED)
b += band(744, 92, ["Mọi giai đoạn: bồi dưỡng dinh dưỡng, bỏ thuốc lá,", "kiểm soát đau và hỗ trợ tâm lý."], size=19, gap=32)
b += src(H, "Theo Bộ Y tế (QĐ 3127), JGCA 2025, Hàn Quốc 2024 và ASCO 2026")
files["utdd-dieu-tri.svg"] = svg(W, H, b, "Điều trị ung thư dạ dày theo giai đoạn từ rất sớm đến di căn")

# ---- 73. Lộ trình ăn sau cắt dạ dày (hình đầu bài 6) ----
W, H = 760, 940
b = head(W, "Ăn lại sau cắt dạ dày", "Từng bước một; bước sau khi bước trước đã ổn")
st = [(BLU, ["Bước 1", "3–5 ngày"], "Sữa, súp lỏng", ["Từng ngụm 30–50 ml, tăng dần mỗi ngày."]),
      (GRN, ["Bước 2", "3–5 ngày"], "Súp xay", ["Từ 6 bữa mỗi ngày, mỗi bữa 200–300 ml."]),
      (ORG, ["Bước 3", "5–7 ngày"], "Cháo hạt với thịt và rau", ["Mỗi suất khoảng 50 g gạo và từ 50 g thịt."]),
      (PUR, ["Bước 4", "ngày 21–30"], "Cơm nấu nhừ, rau non", ["Tập ăn từng ít một, ăn chậm, nhai kỹ."]),
      (NAVY, ["Hai tháng", "đầu"], "Hạn chế đồ nhiều xơ dai", ["Như măng, rau già, dễ gây đầy bụng, khó tiêu."])]
for i, (c, tm, ti, de) in enumerate(st):
    y = 130 + i * 116
    b += f'<rect x="40" y="{y}" width="680" height="102" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="150" height="102" rx="18" fill="{c}"/><rect x="172" y="{y}" width="18" height="102" fill="{c}"/>'
    b += lines(115, y + 46, tm, 20, 28, 800, "#fff", "middle") + t(212, y + 44, ti, 22, 800, INK) + lines(212, y + 76, de, 18, 28, 500, MUTED)
b += '<rect x="40" y="714" width="680" height="112" rx="16" fill="#E8F8F0"/>' + dots(70, 752, ["Thấy no: nghỉ 10 phút rồi ăn tiếp; mỗi bữa 45–60 phút", "Uống nước cách bữa ăn ít nhất 30 phút khi đã ăn đặc"], GRN, 19, 40)
b += band(840, 50, ["Bệnh viện của bạn dặn khác? Hãy theo lời dặn của bác sĩ."], size=18)
b += src(H, "Theo Bộ Y tế (QĐ 3127) và đồng thuận về dumping 2020")
files["scdd-lo-trinh-an.svg"] = svg(W, H, b, "Lộ trình ăn uống sau cắt dạ dày: từ lỏng, súp xay, cháo đến cơm mềm")

# ---- 74. Dumping sớm và muộn ----
W, H = 760, 900
b = head(W, "Mệt, vã mồ hôi sau khi ăn?", "Hai kiểu hội chứng dumping sau cắt dạ dày")
b += '<rect x="40" y="126" width="680" height="104" rx="18" fill="#fff" stroke="#D7E6F2"/>'
b += f'<path d="M90 170 L670 170" stroke="#CFE0F0" stroke-width="8" stroke-linecap="round"/><path d="M90 170 L283 170" stroke="{ORG}" stroke-width="12" stroke-linecap="round"/><path d="M290 170 L670 170" stroke="{PUR}" stroke-width="12" stroke-linecap="round"/>'
for x, a in ((90, "Ăn xong"), (287, "1 giờ"), (670, "3 giờ")):
    b += f'<circle cx="{x}" cy="170" r="11" fill="#fff" stroke="{NAVY}" stroke-width="5"/>' + t(x if x < 600 else 686, 210, a, 18, 800, INK, "middle" if x < 600 else "end")
A = [["Đầy bụng, đau quặn, sôi bụng"], ["Buồn nôn, tiêu chảy"], ["Tim đập nhanh, đỏ mặt"], ["Mệt lả, muốn nằm xuống"]]
B = [["Run, vã mồ hôi"], ["Đói cồn cào, hoa mắt"], ["Khó tập trung, lơ mơ"], ["Nặng có thể ngất"]]
b += column(40, 248, 330, 330, ORG, "#FFF4E5", "SỚM: TRONG 1 GIỜ", A, 18, 26, 20) + column(390, 248, 330, 330, PUR, "#F1ECFB", "MUỘN: 1–3 GIỜ", B, 18, 26, 20)
b += lines(62, 530, ["Do thức ăn xuống ruột quá nhanh,", "kéo nước vào ruột"], 17, 25, 700, "#9A4B00") + lines(412, 530, ["Do đường huyết hạ", "sau khi tăng nhanh"], 17, 25, 700, "#5B3FA8")
b += '<rect x="40" y="596" width="680" height="180" rx="16" fill="#E8F8F0"/>' + t(64, 634, "Cách giảm", 21, 800, DGRN)
b += dots(74, 670, ["Ăn ít, chia nhiều bữa, nhai kỹ", "Uống nước cách bữa ăn ít nhất 30 phút", "Tránh nước ngọt, trà sữa, bánh kẹo; ăn đủ đạm"], GRN, 19, 38)
b += band(792, 54, ["Tái diễn nhiều lần, hoặc ngất sau ăn: đi khám."], "#FFECEE", DRED, 19)
b += src(H, "Theo đồng thuận quốc tế về hội chứng dumping 2020")
files["scdd-dumping.svg"] = svg(W, H, b, "So sánh dumping sớm và dumping muộn sau cắt dạ dày")

# ---- 75. Thiếu sắt và vitamin B12 ----
W, H = 760, 630
b = head(W, "Thiếu chất sau cắt dạ dày rất hay gặp", "Tỉ lệ người bệnh bị thiếu, theo dõi tại Hàn Quốc", 32)
C1, C2 = "#2D7FC1", "#C2410C"
def thanh(x, y, v, c, dai=530, cao=24):
    w = round(dai * v / 100)
    return (f'<path d="M{x} {y} H{x+dai} V{y+cao} H{x} Z" fill="#EEF4FA"/>'
            f'<path d="M{x} {y} H{x+w-4} a4 4 0 0 1 4 4 V{y+cao-4} a4 4 0 0 1 -4 4 H{x} Z" fill="{c}"/>')
b += f'<path d="M40 128 h20 v20 h-20 Z" fill="{C1}"/>' + t(70, 145, "Cắt phần dưới dạ dày", 18, 700, INK) + f'<path d="M300 128 h20 v20 h-20 Z" fill="{C2}"/>' + t(330, 145, "Cắt toàn bộ dạ dày", 18, 700, INK)
for i, (ti, sub, v1, l1, v2, l2) in enumerate([("Thiếu sắt", "sau 3 năm", 64.8, "64,8%", 90.5, "90,5%"), ("Thiếu vitamin B12", "sau 4 năm", 15.7, "15,7%", 100, "100%")]):
    y = 168 + i * 170
    b += f'<rect x="40" y="{y}" width="680" height="156" rx="18" fill="#fff" stroke="#D7E6F2"/>' + t(64, y + 42, ti, 22, 800, INK) + t(696, y + 42, sub, 18, 600, MUTED, "end")
    for k, (v, l, c) in enumerate(((v1, l1, C1), (v2, l2, C2))):
        yy = y + 64 + k * 42
        b += thanh(64, yy, v, c) + t(696, yy + 20, l, 22, 800, INK, "end")
b += band(508, 72, ["Thiếu B12 kéo dài có thể gây tổn thương thần kinh không hồi phục:", "cần kiểm tra và bổ sung đều."], "#FFF4E5", "#9A4B00", 18, 28)
b += src(H, "Theo hướng dẫn ung thư dạ dày Hàn Quốc 2024")
files["scdd-thieu-chat.svg"] = svg(W, H, b, "Tỉ lệ thiếu sắt và vitamin B12 sau cắt một phần và cắt toàn bộ dạ dày")

# ---- 76. Lịch theo dõi sau điều trị ----
W, H = 760, 820
b = head(W, "Lịch theo dõi sau điều trị", "Theo Bộ Y tế; bác sĩ có thể điều chỉnh cho từng người")
b += f'<rect x="40" y="128" width="680" height="54" rx="12" fill="{NAVY}"/>' + t(60, 162, "Kiểm tra", 18, 800, "#fff") + t(440, 162, "Năm 1–2", 18, 800, "#fff", "middle") + t(620, 162, "Năm 3–5", 18, 800, "#fff", "middle")
rows = [(["Khám, CEA,", "CA 72-4, CA 19-9"], ["Mỗi 3–6", "tháng"], ["Mỗi", "6 tháng"], BLU),
        (["CT, siêu âm,", "X-quang"], ["Mỗi 3–6", "tháng"], ["Mỗi 6–12", "tháng"], PUR),
        (["Nội soi", "dạ dày"], ["Mỗi 6–12", "tháng"], ["Mỗi 6–12", "tháng"], GRN)]
for i, (n, a1, a2, c) in enumerate(rows):
    y = 194 + i * 114
    b += f'<rect x="40" y="{y}" width="680" height="102" rx="16" fill="#fff" stroke="#D7E6F2"/>' + lines(60, y + 46, n, 21, 30, 800, INK)
    for cx, v in ((440, a1), (620, a2)):
        b += f'<rect x="{cx-82}" y="{y+14}" width="164" height="74" rx="16" fill="{c}"/>' + lines(cx, y + 45, v, 19, 26, 800, "#fff", "middle")
b += '<rect x="40" y="536" width="680" height="128" rx="16" fill="#FFF4E5"/>' + t(64, 574, "Đừng quên dinh dưỡng", 21, 800, "#9A4B00")
b += dots(74, 610, ["Cân nặng, vitamin B12, sắt: mỗi 3–6 tháng trong năm đầu,"], ORG, 18, 34) + t(92, 638, "sau đó thưa dần đến mỗi 6–12 tháng (Hàn Quốc 2024)", 18, 600, INK)
b += band(680, 84, ["PET-CT: chỉ khi nghi tái phát hoặc dấu ấn ung thư tăng.", "Có triệu chứng mới thì khám ngay, không chờ đến hẹn."], size=18, gap=32)
b += src(H, "Theo Bộ Y tế (QĐ 3127)")
files["scdd-theo-doi.svg"] = svg(W, H, b, "Lịch theo dõi sau điều trị ung thư dạ dày theo Bộ Y tế: khám, dấu ấn, CT và nội soi")

# ================ Bổ sung chuyên đề Ung thư dạ dày: bài 7 (hóa trị) và bài 8 (giai đoạn muộn) ================
def dang_nguoi(cx, y, c="#DCE9F5"):
    """Dáng người nhìn từ phía trước, cao khoảng 640; cx là trục giữa, y là đỉnh đầu."""
    g = lambda d, w: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    s = f'<circle cx="{cx}" cy="{y+46}" r="44" fill="{c}"/><rect x="{cx-17}" y="{y+82}" width="34" height="36" fill="{c}"/>'
    s += f'<path d="M{cx-84} {y+150} Q{cx-82} {y+112} {cx-40} {y+108} H{cx+40} Q{cx+82} {y+112} {cx+84} {y+150} L{cx+66} {y+300} L{cx+70} {y+396} H{cx-70} L{cx-66} {y+300} Z" fill="{c}"/>'
    s += g(f"M{cx-72} {y+142} L{cx-104} {y+262} L{cx-118} {y+372}", 32) + g(f"M{cx+72} {y+142} L{cx+104} {y+262} L{cx+118} {y+372}", 32)
    s += g(f"M{cx-36} {y+392} L{cx-40} {y+520} L{cx-40} {y+628}", 54) + g(f"M{cx+36} {y+392} L{cx+40} {y+520} L{cx+40} {y+628}", 54)
    s += f'<ellipse cx="{cx-120}" cy="{y+396}" rx="17" ry="24" fill="{c}"/><ellipse cx="{cx+120}" cy="{y+396}" rx="17" ry="24" fill="{c}"/>'
    s += f'<ellipse cx="{cx-46}" cy="{y+654}" rx="32" ry="15" fill="{c}"/><ellipse cx="{cx+46}" cy="{y+654}" rx="32" ry="15" fill="{c}"/>'
    return s

def phoi(cx, y, c="#F3B6A6"):
    return (f'<path d="M{cx-8} {y+4} C{cx-20} {y-8} {cx-46} {y+10} {cx-52} {y+58} C{cx-54} {y+82} {cx-40} {y+86} {cx-12} {y+76} Z" fill="{c}"/>'
            f'<path d="M{cx+8} {y+4} C{cx+20} {y-8} {cx+46} {y+10} {cx+52} {y+58} C{cx+54} {y+82} {cx+40} {y+86} {cx+12} {y+76} Z" fill="{c}"/>')

def noi(x1, y1, x2, y2, c):
    """Đường dẫn từ chú thích tới điểm trên cơ thể."""
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="2.5" fill="none"/><circle cx="{x2}" cy="{y2}" r="6" fill="{c}" stroke="#fff" stroke-width="2"/>'

def noi2(x1, y1, xe, x2, y2, c):
    """Đường dẫn gấp khúc: đi ngang qua hết phần chữ rồi mới tới điểm trên cơ thể."""
    return f'<path d="M{x1} {y1} H{xe} L{x2} {y2}" stroke="{c}" stroke-width="2.5" fill="none" stroke-linejoin="round"/><circle cx="{x2}" cy="{y2}" r="6" fill="{c}" stroke="#fff" stroke-width="2"/>'

# ---- 77. Ba mức xử trí khi hóa trị (hình đầu bài 7) ----
W, H = 760, 1010
b = head(W, "Đang hóa trị: khi nào cần đi viện?", "Ba mức xử trí cho người bệnh và gia đình")
def muc(y, h, c, bg, title, items, size=19, gap=36):
    return panel(40, y, 680, h, c, bg, title) + dots(72, y + 92, items, c, size, gap, 600)
b += muc(126, 216, GRN, "#E8F8F0", "TỰ CHĂM SÓC TẠI NHÀ", ["Buồn nôn nhẹ, chán ăn, thay đổi mùi vị", "Mệt nhưng vẫn đi lại, ăn uống được", "Rụng tóc, khô da tay chân, táo bón nhẹ"], gap=40)
b += muc(358, 246, ORG, "#FFF4E5", "GỌI KHOA ĐIỀU TRỊ TRONG NGÀY", ["Vẫn nôn dù đã uống thuốc; tiêu chảy nhiều hơn hẳn", "Loét miệng khó ăn uống; tay chân đỏ rát, tê tăng", "Ho mới, mau hụt hơi khi gắng sức", "Dưới 38°C nhưng thấy không khỏe"], gap=39)
b += muc(620, 284, RED, "#FFECEE", "ĐẾN BỆNH VIỆN NGAY, KỂ CẢ BAN ĐÊM", ["Sốt từ 38°C hoặc rét run; mệt lả, lơ mơ", "Khó thở, đau ngực, sưng đau một bên chân", "Nôn ra máu, phân đen, chảy máu không cầm", "Nôn, tiêu chảy liên tục, không giữ được nước", "Đau bụng dữ dội, bụng cứng"], gap=39)
b += band(918, 48, ["Nói ngay: “Tôi đang hóa trị”. Khó thở, lơ mơ, ngất: gọi 115."], "#E6F3FC", NAVY, 19)
b += src(H, "Theo Bộ Y tế (QĐ 1514, QĐ 1768), NICE CG151 và SITC 2021")
files["htdd-ba-muc.svg"] = svg(W, H, b, "Ba mức xử trí khi đang hóa trị: tự chăm sóc tại nhà, gọi khoa điều trị trong ngày, đến bệnh viện ngay")

# ---- 78. Chuẩn bị trước lần truyền đầu tiên ----
W, H = 760, 1000
b = head(W, "Trước lần truyền đầu tiên", "Sáu việc nên làm xong từ sớm")
b += steps([(RED, "Xét nghiệm viêm gan B", ["Bắt buộc theo Bộ Y tế 2026. Cần uống thuốc phòng", "thì bắt đầu trước hóa trị 2 tuần."]),
            (BLU, "Xét nghiệm khác, tùy thuốc", ["Công thức máu, gan, thận; có thể thêm tuyến giáp,", "siêu âm tim hoặc CT ngực."]),
            (PUR, "Khám răng", ["Chữa răng sâu, viêm nướu để giảm nguy cơ", "nhiễm trùng từ miệng."]),
            (ORG, "Ghi danh sách thuốc đang dùng", ["Kể cả thuốc nam, vitamin, thực phẩm chức năng,", "thuốc chống đông, đái tháo đường."]),
            (NAVY, "Lập thẻ hóa trị để trong ví", ["Tên thuốc, ngày truyền gần nhất, bệnh kèm theo,", "số điện thoại gọi ban đêm."]),
            (GRN, "Chuẩn bị đồ dùng và người đi cùng", ["Nhiệt kế, oresol, bàn chải mềm, kem dưỡng ẩm,", "găng tay, sổ ghi triệu chứng."])], y0=126, step=138, h=126, size=18)
b += src(H, "Theo Bộ Y tế (QĐ 1740/2026), NICE CG151, MASCC/ISOO 2020 và SITC 2021")
files["htdd-chuan-bi.svg"] = svg(W, H, b, "Sáu việc cần chuẩn bị trước lần hóa trị đầu tiên")

# ---- 79. Tác dụng phụ theo vị trí ----
W, H = 760, 930
b = head(W, "Thuốc nào hay gây khó chịu ở đâu?", "Không phải ai cũng gặp; báo sớm để được chỉnh thuốc")
b += '<rect x="40" y="126" width="680" height="726" rx="22" fill="#fff" stroke="#D7E6F2"/>'
Y0 = 150
b += dang_nguoi(380, Y0)
b += f'<path d="M336 {Y0+46} A44 44 0 0 1 424 {Y0+46} C414 {Y0+24} 398 {Y0+18} 380 {Y0+18} C362 {Y0+18} 346 {Y0+24} 336 {Y0+46} Z" fill="#6B4A3A"/>'
b += f'<path d="M366 {Y0+68} Q380 {Y0+76} 394 {Y0+68}" stroke="#B5543F" stroke-width="5" fill="none" stroke-linecap="round"/>'
b += phoi(380, Y0 + 134) + f'<path d="M386 {Y0+190} C374 {Y0+176} 356 {Y0+190} 372 {Y0+208} L386 {Y0+222} L400 {Y0+208} C416 {Y0+190} 398 {Y0+176} 386 {Y0+190} Z" fill="#C4472F"/>'
b += f'<path d="M392 {Y0+240} C420 {Y0+232} 430 {Y0+262} 412 {Y0+284} C398 {Y0+300} 372 {Y0+302} 362 {Y0+290} C380 {Y0+286} 392 {Y0+268} 392 {Y0+240} Z" fill="#E58E7B"/>'
b += f'<path d="M340 {Y0+318} h76 a11 11 0 0 1 0 22 h-68 a11 11 0 0 0 0 22 h72" fill="none" stroke="#E0B27A" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
trai = [(176, "Rụng tóc", ["Paclitaxel, docetaxel,", "irinotecan"], PUR, 346, Y0 + 26, 166, 250),
        (300, "Loét miệng", ["5-FU, capecitabine,", "TS-1"], RED, 370, Y0 + 72, 188, 250),
        (424, "Buồn nôn, nôn", ["Cisplatin, zolbetuximab;", "oxaliplatin: mức vừa"], ORG, 374, Y0 + 290, 218, 268),
        (548, "Đỏ rát tay, chân", ["Capecitabine"], RED, 262, Y0 + 398, 230, 240),
        (672, "Tê bì, sợ lạnh", ["Oxaliplatin; tê bì còn", "do cisplatin, paclitaxel"], BLU, 336, Y0 + 648, 206, 254)]
phai = [(176, "Tuyến giáp", ["Thuốc miễn dịch"], GRN, 382, Y0 + 104),
        (300, "Phổi: ho, khó thở", ["T-DXd,", "thuốc miễn dịch"], RED, 424, Y0 + 184),
        (424, "Tim", ["Trastuzumab:", "cần siêu âm tim"], DRED, 392, Y0 + 204),
        (548, "Tiêu chảy", ["Irinotecan, 5-FU; thuốc", "miễn dịch gây viêm ruột"], ORG, 420, Y0 + 350),
        (672, "Bạch cầu thấp", ["Docetaxel, paclitaxel,", "irinotecan: đề phòng sốt"], NAVY, 418, Y0 + 520)]
for y, ti, de, c, px, py, x1, xe in trai:
    b += noi2(x1, y + 2, xe, px, py, c) + f'<rect x="52" y="{y-14}" width="8" height="{44+len(de)*24}" rx="4" fill="{c}"/>' + t(70, y + 8, ti, 19, 800, INK) + lines(70, y + 34, de, 15.5, 22, 500, MUTED)
for y, ti, de, c, px, py in phai:
    b += noi(516, y + 10, px, py, c) + f'<rect x="514" y="{y-14}" width="8" height="{44+len(de)*24}" rx="4" fill="{c}"/>' + t(532, y + 8, ti, 19, 800, INK) + lines(532, y + 34, de, 15.5, 22, 500, MUTED)
b += src(H, "T-DXd: trastuzumab deruxtecan. Theo MASCC/ESMO 2023, SITC 2021 và các tổng quan")
files["htdd-tac-dung-phu.svg"] = svg(W, H, b, "Các tác dụng phụ thường gặp của thuốc điều trị ung thư dạ dày theo vị trí trên cơ thể và thuốc hay gây ra")

# ---- 80. Thời điểm tác dụng phụ của thuốc miễn dịch ----
W, H = 760, 660
b = head(W, "Tác dụng phụ thường đến khi nào?", "Thuốc miễn dịch; số tuần kể từ khi bắt đầu dùng thuốc")
b += '<rect x="40" y="126" width="680" height="388" rx="20" fill="#fff" stroke="#D7E6F2"/>'
X = lambda w: 268 + w * 26
for w in (0, 4, 8, 12, 16):
    b += f'<path d="M{X(w)} 176 V492" stroke="#E3ECF5" stroke-width="2"/>' + t(X(w), 162, "Bắt đầu" if w == 0 else ("Tuần 4" if w == 4 else str(w)), 17, 600, MUTED, "middle")
rows = [("Da", "ban đỏ, ngứa", 3, 4, "tuần 3–4"), ("Ruột", "tiêu chảy", 5, 10, "tuần 5–10"), ("Gan", "men gan tăng", 1, 15, "tuần 1–15"), ("Phổi, tuyến giáp,", "tim, thần kinh", 0, 16, "bất cứ lúc nào")]
for i, (n, de, a1, a2, nh) in enumerate(rows):
    y = 192 + i * 76
    c = "#2D7FC1" if i < 3 else "#8A5A00"
    b += t(62, y + 24, n, 20, 800, INK) + t(62, y + 50, de, 17, 500, MUTED)
    b += f'<rect x="{X(a1)}" y="{y+16}" width="{(a2-a1)*26}" height="24" rx="4" fill="{c}"/>'
    if i == 3:
        b += f'<path d="M{X(16)-2} {y+8} L{X(16)+20} {y+28} L{X(16)-2} {y+48} Z" fill="{c}"/>'
    b += (t(X(a2) + 10, y + 35, nh, 17, 700, INK) if a2 < 12 else t(X(a1) + 14, y + 34, nh, 17, 800, "#fff"))
b += band(530, 82, ["Có thể xuất hiện cả sau khi ngưng thuốc trên 6–12 tháng.", "Khi khám bệnh, luôn nói bạn từng dùng thuốc miễn dịch."], "#FFF4E5", "#7A4A00", 18, 30)
b += src(H, "Theo Hội Trị liệu miễn dịch ung thư Hoa Kỳ (SITC 2021)")
files["htdd-mien-dich.svg"] = svg(W, H, b, "Thời điểm thường xuất hiện tác dụng phụ của thuốc miễn dịch: da tuần 3 đến 4, ruột tuần 5 đến 10, gan tuần 1 đến 15, và có thể sau khi ngưng thuốc")

# ---- 81. Chăm sóc giảm nhẹ đi cùng điều trị (hình đầu bài 8) ----
W, H = 760, 850
b = head(W, "Chăm sóc giảm nhẹ: bắt đầu sớm", "Đi song song với điều trị, không đợi đến những ngày cuối")
b += '<clipPath id="gndd1"><rect x="40" y="132" width="680" height="270" rx="20"/></clipPath><g clip-path="url(#gndd1)">'
b += f'<rect x="40" y="132" width="680" height="270" fill="{NAVY}"/><path d="M40 364 C240 352 420 318 560 200 C590 174 606 150 616 132 H720 V402 H40 Z" fill="#12A066"/></g>'
b += lines(70, 184, ["Điều trị ung thư"], 25, 30, 800, "#fff") + lines(70, 218, ["phẫu thuật, hóa trị, thuốc nhắm đích,", "miễn dịch, xạ trị"], 18, 26, 500, "#D9E8F6")
b += lines(694, 330, ["Chăm sóc giảm nhẹ"], 25, 30, 800, "#fff", "end") + lines(694, 362, ["giảm đau, ăn uống, tinh thần, gia đình"], 18, 26, 600, "#E3F7EC", "end")
for x, a, anc in ((40, "Lúc chẩn đoán", "start"), (380, "Bệnh tiến triển", "middle"), (720, "Những ngày cuối", "end")):
    b += t(x, 434, a, 18, 700, INK, anc)
b += f'<path d="M190 428 H296" stroke="#9FB6CC" stroke-width="3"/><path d="M292 420 L306 428 L292 436 Z" fill="#9FB6CC"/><path d="M464 428 H556" stroke="#9FB6CC" stroke-width="3"/><path d="M552 420 L566 428 L552 436 Z" fill="#9FB6CC"/>'
o = [(RED, "Giảm đau", "và khó thở, nôn, mất ngủ"), (ORG, "Ăn uống", "theo sức, theo sở thích"), (PUR, "Tinh thần", "lắng nghe, bớt lo âu"), (BLU, "Quyết định", "chăm sóc ở đâu, thế nào"), (GRN, "Gia đình", "hướng dẫn, san sẻ việc"), (NAVY, "Chi phí, thủ tục", "công tác xã hội, trạm y tế")]
for i, (c, ti, de) in enumerate(o):
    x, y = 40 + (i % 2) * 346, 462 + (i // 2) * 98
    b += f'<rect x="{x}" y="{y}" width="334" height="86" rx="16" fill="#fff" stroke="#D7E6F2"/><rect x="{x}" y="{y}" width="12" height="86" rx="6" fill="{c}"/>' + t(x + 32, y + 38, ti, 21, 800, INK) + t(x + 32, y + 66, de, 17, 500, MUTED)
b += band(764, 44, ["Hỏi bác sĩ: “Bệnh viện mình có khoa chăm sóc giảm nhẹ không?”"], size=18)
b += src(H, "Hình sơ họa. Theo Bộ Y tế (QĐ 1768/2026, QĐ 3127) và ESMO 2021")
files["gndd-giam-nhe.svg"] = svg(W, H, b, "Chăm sóc giảm nhẹ bắt đầu từ sớm, song song với điều trị ung thư, và tăng dần khi bệnh tiến triển")

# ---- 82. Thang đau và nhóm thuốc ----
W, H = 760, 880
b = head(W, "Bạn đau mấy điểm?", "Thang đau 0–10 và nhóm thuốc theo Bộ Y tế")
mau = ["#12B76A"] + ["#6CBF4B"] * 4 + ["#F2A32B"] * 3 + ["#DE4A4F"] * 3
for i, c in enumerate(mau):
    x = 40 + i * 62
    b += f'<rect x="{x}" y="132" width="58" height="66" rx="12" fill="{c}"/>' + t(x + 29, 176, str(i), 27, 800, "#fff" if i in (0, 8, 9, 10) else INK, "middle")
b += t(69, 226, "Không đau", 16, 700, MUTED, "start").replace('x="69"', 'x="40"') + t(720, 226, "Đau nhất có thể", 16, 700, MUTED, "end")
rows = [("1–4", "Nhẹ", "#4B9A2C", "Thuốc không gây nghiện", ["Ví dụ paracetamol, theo đơn bác sĩ"]),
        ("5–7", "Vừa", "#C77700", "Opioid yếu", ["Ví dụ tramadol, codein, thường phối hợp paracetamol"]),
        ("8–10", "Nặng", "#C9353B", "Opioid mạnh", ["Ví dụ morphin, oxycodone, miếng dán fentanyl"])]
for i, (d, n, c, ti, de) in enumerate(rows):
    y = 250 + i * 108
    b += f'<rect x="40" y="{y}" width="680" height="96" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="126" height="96" rx="18" fill="{c}"/><rect x="148" y="{y}" width="18" height="96" fill="{c}"/>'
    b += t(103, y + 46, d, 30, 800, "#fff", "middle") + t(103, y + 76, n, 19, 700, "#fff", "middle") + t(188, y + 42, ti, 22, 800, INK) + lines(188, y + 74, de, 18, 26, 500, MUTED)
b += f'<rect x="40" y="574" width="680" height="72" rx="16" fill="#F1ECFB"/>' + lines(62, 604, ["Đau rát bỏng, như điện giật: có thể thêm thuốc giảm đau thần kinh.", "Mức đau vừa và nặng có thể được dùng opioid ngay (WHO 2018)."], 17.5, 28, 600, "#4A2F96")
b += '<rect x="40" y="660" width="680" height="122" rx="16" fill="#E8F8F0"/>' + dots(70, 694, ["Uống đúng giờ, không đợi đau mới uống", "Ghi điểm đau mỗi ngày, mang theo khi tái khám", "Dùng opioid: phòng táo bón ngay từ đầu"], GRN, 18.5, 36)
b += band(796, 44, ["Không tự mua ibuprofen, diclofenac: dễ chảy máu dạ dày."], "#FFECEE", DRED, 18)
b += src(H, "Theo Bộ Y tế (QĐ 1514), WHO 2018 và NICE CG140")
files["gndd-thang-dau.svg"] = svg(W, H, b, "Thang đau từ 0 đến 10 và nhóm thuốc giảm đau tương ứng theo Bộ Y tế")

# ---- 83. Nhận thuốc giảm đau gây nghiện ----
W, H = 760, 930
b = head(W, "Nhận thuốc giảm đau gây nghiện", "Năm bước theo Thông tư 26/2025/TT-BYT")
b += steps([(NAVY, "Lập hồ sơ và viết cam kết", ["Bệnh viện lập hồ sơ ngoại trú; người bệnh hoặc", "người đại diện viết cam kết theo mẫu."]),
            (BLU, "Nhận đơn tối đa 30 ngày", ["Chia thành 3 đợt liên tiếp,", "mỗi đợt không quá 10 ngày."]),
            (GRN, "Lĩnh thuốc trong 5 ngày", ["Tính từ ngày kê đơn.", "Hỏi rõ ngày nhận đợt 2 và đợt 3."]),
            (ORG, "Người bệnh không đi khám được?", ["Xin giấy xác nhận của trạm y tế xã, phường (mỗi lần", "kê đơn một giấy), kèm tóm tắt bệnh án."]),
            (RED, "Không dùng hết: trả lại", ["Trả nơi đã cấp hoặc bán để hủy; không bán, cho, tặng.", "Cất thuốc trong tủ có khóa."])], y0=126, step=144, h=130, size=18)
b += band(848, 40, ["Quy định có thể thay đổi: gọi hỏi khoa dược trước khi đi."], size=18)
b += src(H, "Theo Điều 7, 8 và 12 của Thông tư 26/2025/TT-BYT (Bộ Y tế)")
files["gndd-nhan-thuoc.svg"] = svg(W, H, b, "Các bước nhận thuốc giảm đau gây nghiện cho người bệnh ung thư theo Thông tư 26/2025/TT-BYT")

# ---- 84. Vấn đề hay gặp ở giai đoạn muộn ----
W, H = 760, 836
b = head(W, "Khó chịu nào cũng có cách giúp", "Các vấn đề hay gặp khi ung thư dạ dày tiến triển")
b += '<rect x="40" y="126" width="680" height="576" rx="22" fill="#fff" stroke="#D7E6F2"/>'
Y0 = 146
b += '<clipPath id="gndd2"><rect x="40" y="126" width="680" height="575" rx="22"/></clipPath><g clip-path="url(#gndd2)">' + dang_nguoi(380, Y0) + '</g>'
b += phoi(380, Y0 + 134)
b += f'<path d="M318 {Y0+306} Q380 {Y0+286} 442 {Y0+306} L446 {Y0+388} H314 Z" fill="#CFE6F7"/>'
b += f'<path d="M340 {Y0+322} h76 a11 11 0 0 1 0 22 h-68 a11 11 0 0 0 0 22 h72" fill="none" stroke="#E0B27A" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
b += f'<path d="M392 {Y0+232} C424 {Y0+222} 436 {Y0+258} 414 {Y0+282} C398 {Y0+298} 370 {Y0+300} 358 {Y0+288} C380 {Y0+284} 392 {Y0+262} 392 {Y0+232} Z" fill="#E58E7B"/><circle cx="372" cy="{Y0+288}" r="11" fill="#7A1B2C"/>'
b += "".join(f'<rect x="374" y="{Y0+126+k*17}" width="12" height="11" rx="3" fill="#8FA7BE"/>' for k in range(6))
trai = [(184, "Khó thở", ["Ngồi tựa cao, quạt nhẹ", "hướng về mặt; thuốc", "theo đơn"], BLU, 336, Y0 + 184, 160, 264),
        (378, "Hẹp lối ra dạ dày", ["Nôn thức ăn cũ: đặt", "stent hoặc nối vị tràng"], ORG, 366, Y0 + 288, 240, 264),
        (560, "Dịch ổ bụng", ["Chọc hút tại bệnh viện", "giúp bớt căng tức"], BLU, 326, Y0 + 372, 200, 264)]
phai = [(184, "Đau xương, lưng", ["Thuốc giảm đau, xạ trị;", "yếu chân, bí tiểu: đi", "viện ngay"], PUR, 384, Y0 + 170),
        (378, "Khối u chảy máu", ["Nôn máu, phân đen:", "cấp cứu, cầm máu"], RED, 420, Y0 + 256),
        (560, "Tắc ruột", ["Bụng chướng, nôn: đến", "bệnh viện, không uống", "thuốc xổ"], RED, 424, Y0 + 344)]
for y, ti, de, c, px, py, x1, xe in trai:
    b += noi2(x1, y, xe, px, py, c) + f'<rect x="54" y="{y-16}" width="8" height="{40+len(de)*25}" rx="4" fill="{c}"/>' + t(74, y + 6, ti, 19, 800, INK) + lines(74, y + 33, de, 16, 24, 500, MUTED)
for y, ti, de, c, px, py in phai:
    b += noi(510, y + 6, px, py, c) + f'<rect x="508" y="{y-16}" width="8" height="{40+len(de)*25}" rx="4" fill="{c}"/>' + t(528, y + 6, ti, 19, 800, INK) + lines(528, y + 33, de, 16, 24, 500, MUTED)
b += band(718, 72, ["Báo sớm khi mới có dấu hiệu: xử trí dễ hơn", "và người bệnh đỡ phải chịu đựng."], size=18.5, gap=29)
b += src(H, "Hình sơ họa. Theo Bộ Y tế (QĐ 1514, 3127), ESMO 2021 và MASCC 2022")
files["gndd-van-de.svg"] = svg(W, H, b, "Các vấn đề hay gặp ở ung thư dạ dày giai đoạn muộn: hẹp môn vị, dịch ổ bụng, chảy máu, tắc ruột, khó thở, đau xương")

# ---- 85. Những ngày cuối: nên và không nên ----
W, H = 760, 800
b = head(W, "Những ngày cuối: giữ cho dễ chịu", "Những việc nhỏ gia đình có thể làm")
A = [["Lau miệng, làm ẩm môi,", "nhấp ngụm nhỏ nếu nuốt được"], ["Tiếp tục thuốc giảm đau", "theo đơn"], ["Đổi tư thế nhẹ nhàng; nằm", "nghiêng khi thở khò khè"], ["Nói chuyện, nắm tay, giữ", "phòng yên và dịu sáng"], ["Có sẵn số điện thoại bác sĩ,", "trạm y tế"]]
B = [["Ép ăn, ép uống:", "dễ sặc"], ["Truyền dịch để đỡ khát:", "không có tác dụng đó"], ["Hút đờm nhiều lần:", "dễ làm nặng hơn"], ["Ngưng thuốc giảm đau", "đột ngột"], ["Xoa bóp, chà mạnh lên", "vùng da đỏ"]]
b += column(40, 126, 334, 500, GRN, "#E8F8F0", "NÊN", A, 18.5, 27, 26) + column(386, 126, 334, 500, RED, "#FFECEE", "KHÔNG NÊN", B, 18.5, 27, 26)
b += band(642, 100, ["Ngủ nhiều, ít nói, tay chân lạnh, thở không đều là những", "thay đổi thường gặp. Bứt rứt nhiều: gọi bác sĩ để tìm", "nguyên nhân như đau hoặc bí tiểu."], size=18, gap=28)
b += src(H, "Theo Bộ Y tế (QĐ 1768/2026), ESMO 2021 và NICE NG31, CG179")
files["gndd-ngay-cuoi.svg"] = svg(W, H, b, "Nên và không nên làm trong những ngày cuối của người bệnh ung thư")

# ======================= CHUYÊN ĐỀ KHÁM SỨC KHỎE VÀ TẦM SOÁT =======================
def nhom_tuoi(y, h, c, a, a2, items, size=19, gap=35):
    """Thẻ có cột màu bên trái ghi nhóm tuổi, bên phải là các việc cần làm."""
    s = f'<rect x="40" y="{y}" width="680" height="{h}" rx="20" fill="#fff" stroke="#D7E6F2"/>'
    s += f'<path d="M60 {y} H176 V{y+h} H60 a20 20 0 0 1 -20 -20 V{y+20} a20 20 0 0 1 20 -20 Z" fill="{c}"/>'
    s += t(108, y + h / 2 + (0 if a2 else 9), a, 28 if len(a) < 6 else 25, 800, "#fff", "middle") + (t(108, y + h / 2 + 29, a2, 19, 700, "#fff", "middle") if a2 else "")
    return s + dots(202, y + (h - (len(items) - 1) * gap) / 2 + 6, items, c, size, gap, 600)

# ---- 86. Khám gì theo độ tuổi (hình đầu bài 1) ----
W, H = 760, 1010
b = head(W, "Khám định kỳ: nên kiểm tra gì?", "Người lớn chưa có triệu chứng, theo từng độ tuổi", 33)
b += nhom_tuoi(128, 156, "#0E7C66", "Mọi", "tuổi", ["Huyết áp, cân nặng, BMI, vòng eo", "Thuốc lá, rượu bia, ăn uống, vận động, tâm trạng", "Viêm gan B: thử máu nếu chưa từng thử"])
b += nhom_tuoi(300, 156, "#3A8FCB", "18–39", "tuổi", ["Đường huyết: khi thừa cân kèm yếu tố nguy cơ", "Nữ: tầm soát cổ tử cung từ 21–25 tuổi", "Nữ: tự khám vú mỗi tháng từ 25 tuổi"])
b += nhom_tuoi(472, 192, "#2270AB", "40–59", "tuổi", ["Đường huyết, thổi hơi đo phổi, điện tim", "Mỡ máu và nguy cơ tim mạch", "Nữ: khám và chụp X-quang vú mỗi năm", "Đại trực tràng từ 45 tuổi; dạ dày nếu có điều kiện"])
b += nhom_tuoi(680, 192, "#154A7C", "Từ 60", "tuổi", ["Như tuổi 40–59, thêm thử đạm trong nước tiểu", "Trí nhớ, đi lại, ăn uống, nhìn, nghe", "Té ngã, loãng xương, thuốc đang uống", "Vắc xin cúm, phế cầu, zona"])
b += band(888, 72, ["Có triệu chứng thì đi khám ngay,", "không chờ đến kỳ khám định kỳ."], "#FFECEE", "#9F1239", 19, 27)
b += src(H, "Theo Bộ Y tế 2020–2026, USPSTF và WHO")
files["ksk-theo-tuoi.svg"] = svg(W, H, b, "Các việc nên kiểm tra khi khám sức khỏe định kỳ theo nhóm tuổi 18–39, 40–59 và từ 60 tuổi")

# ---- 87. Sáu bước của buổi khám ----
W, H = 760, 1116
b = head(W, "Một buổi khám gồm sáu bước", "Khám phát hiện sớm tại cộng đồng, từ 18 tuổi trở lên", 33)
b += steps([(BLU, "Điền phiếu từ hôm trước", ["Bệnh cũ, thói quen, triệu chứng. Nhịn ăn ít nhất", "8 giờ trước khi khám, vẫn uống nước lọc."]),
            (BLU, "Nhân viên y tế rà soát phiếu", ["Từ 40 tuổi: hỏi thêm dấu hiệu bệnh phổi,", "bệnh thận và một số ung thư."]),
            (BLU, "Đo các chỉ số", ["Chiều cao, cân nặng, vòng eo, huyết áp;", "tính BMI."]),
            (BLU, "Bác sĩ khám", ["Tim, phổi, bụng, phù. Phụ nữ: khám phụ khoa", "(21–65 tuổi), khám vú (40–59 tuổi)."]),
            (BLU, "Xét nghiệm nhanh theo tuổi", ["Từ 40 tuổi: đường huyết, thổi hơi, điện tim.", "Từ 60 tuổi: thêm đạm trong nước tiểu."]),
            (GRN, "Kết luận, tư vấn", ["Chuyển tuyến nếu cần. Kết quả được ghi vào", "hồ sơ sức khỏe điện tử để theo dõi."])], 126, 146, 132, 23, 18.5)
b += band(1006, 62, ["Bạn chuẩn bị bước 1 ở nhà, các bước còn lại do cơ sở y tế làm."], size=18.5)
b += src(H, "Theo Bộ Y tế (Quyết định 1983, 7/2026)")
files["ksk-sau-buoc.svg"] = svg(W, H, b, "Sáu bước khám phát hiện sớm bệnh không lây nhiễm: điền phiếu, rà soát phiếu, đo chỉ số, khám, xét nghiệm nhanh, kết luận")

# ---- 88. Đọc một dòng trên phiếu (hình đầu bài 2) ----
W, H = 760, 1024
b = head(W, "Đọc một dòng trên phiếu xét nghiệm", "Ví dụ ở nam giới; mốc trên phiếu của bạn có thể khác", 32)
b += f'<rect x="40" y="130" width="680" height="150" rx="18" fill="#fff" stroke="#D7E6F2"/><path d="M58 130 H702 a18 18 0 0 1 18 18 V178 H40 V148 a18 18 0 0 1 18 -18 Z" fill="{NAVY}"/>'
cot = [(132, "Xét nghiệm", "Creatinin"), (292, "Kết quả", "112"), (470, "Khoảng tham chiếu", "62–106"), (642, "Đơn vị", "µmol/L")]
for i, (x, a, v) in enumerate(cot):
    b += t(x, 161, a, 18, 700, "#fff", "middle") + t(x - (22 if i == 1 else 0), 238, v, 27, 800 if i == 1 else 600, INK, "middle")
b += f'<rect x="306" y="212" width="38" height="36" rx="9" fill="#C2410C"/>' + t(325, 239, "H", 23, 800, "#fff", "middle")
for i, (x, a, v) in enumerate(cot):
    b += f'<path d="M{x} 262 V300" stroke="#9DB7CE" stroke-width="2"/>' + num(x, 316, i + 1, BLU, 19, 21)
gt = [("Tên xét nghiệm", "Hỏi bác sĩ: nó cho biết điều gì về cơ thể?"),
      ("Kết quả của bạn", "H là cao hơn, L là thấp hơn khoảng tham chiếu."),
      ("Khoảng của chính phòng xét nghiệm này", "Máy và hóa chất mỗi nơi một khác."),
      ("Đơn vị", "Chỉ so hai kết quả khi cùng đơn vị.")]
b += f'<rect x="40" y="352" width="680" height="268" rx="18" fill="#fff" stroke="#D7E6F2"/>'
for i, (a, d) in enumerate(gt):
    y = 372 + i * 62
    b += num(78, y + 22, i + 1, BLU, 19, 21) + t(114, y + 17, a, 20, 800, INK) + t(114, y + 43, d, 18, 400, MUTED)
# đường cong minh họa: phần giữa 95%, hai đuôi 2,5%
import math
def duong(z0, z1, n=40):
    return " L".join(f"{380 + 78 * z:.1f} {846 - 150 * math.exp(-z * z / 2):.1f}" for z in [z0 + (z1 - z0) * k / n for k in range(n + 1)])
b += f'<rect x="40" y="636" width="680" height="256" rx="18" fill="#fff" stroke="#D7E6F2"/>' + t(380, 672, "Khoảng tham chiếu được tính từ người khỏe", 21, 800, INK, "middle")
b += f'<path d="M{380-78*1.96:.1f} 846 L{duong(-1.96, 1.96)} L{380+78*1.96:.1f} 846 Z" fill="#BFE3D3"/>'
b += f'<path d="M{380-78*3.4:.1f} 846 L{duong(-3.4, -1.96, 16)} L{380-78*1.96:.1f} 846 Z" fill="#F2A65A"/><path d="M{380+78*1.96:.1f} 846 L{duong(1.96, 3.4, 16)} L{380+78*3.4:.1f} 846 Z" fill="#F2A65A"/>'
b += f'<path d="M96 846 H664" stroke="#9DB7CE" stroke-width="2"/>'
b += t(380, 800, "95%", 34, 800, INK, "middle") + t(380, 828, "nằm trong khoảng", 18, 600, INK, "middle")
b += t(130, 806, "2,5%", 22, 800, INK, "middle") + t(130, 830, "thấp hơn", 17, 600, MUTED, "middle") + t(630, 806, "2,5%", 22, 800, INK, "middle") + t(630, 830, "cao hơn", 17, 600, MUTED, "middle")
b += t(380, 876, "Hình minh họa", 15, 400, SRC, "middle")
b += band(908, 66, ["Cứ 20 người khỏe có khoảng 1 người nằm ngoài khoảng này.", "Lệch nhẹ chưa phải là bệnh: hãy xem xu hướng."], size=18.5, gap=27)
b += src(H, "Mốc creatinin ở nam theo Bộ Y tế (Quyết định 320, 2014)")
files["xn-mot-dong.svg"] = svg(W, H, b, "Cách đọc một dòng trên phiếu xét nghiệm và ý nghĩa của khoảng tham chiếu")

# ---- 89. Bộ ba xét nghiệm viêm gan B ----
W, H = 760, 914
b = head(W, "Viêm gan B: đọc bộ ba xét nghiệm", "HBsAg, anti-HBc và anti-HBs (mIU/mL)", 33)
b += f'<rect x="40" y="128" width="680" height="56" rx="14" fill="{NAVY}"/>'
for x, s in ((100, "HBsAg"), (212, "Anti-HBc"), (326, "Anti-HBs")):
    b += t(x, 163, s, 19, 800, "#fff", "middle")
b += t(396, 163, "Nghĩa là gì, làm gì tiếp?", 19, 800, "#fff")
XAM, CAM, DO, LUC = "#5B7083", "#B45309", "#C62F35", "#0B7A4B"
hang = [("Dương", DO, "Dương", CAM, "Bất kỳ", XAM, "Đang nhiễm viêm gan B", ["Khám chuyên khoa gan,", "theo dõi suốt đời"], "#FFF1F2"),
        ("Âm", XAM, "Dương", CAM, "Từ 10", LUC, "Đã nhiễm, đã hồi phục", ["Không cần tiêm. Báo bác sĩ", "trước khi hóa trị"], "#fff"),
        ("Âm", XAM, "Dương", CAM, "Dưới 10", XAM, "Có thể đã nhiễm", ["Hỏi bác sĩ, có thể cần", "thử thêm HBV DNA"], "#fff"),
        ("Âm", XAM, "Âm", XAM, "Từ 10", LUC, "Có miễn dịch nhờ vắc xin", ["Tiêm nốt nếu chưa đủ mũi"], "#fff"),
        ("Âm", XAM, "Âm", XAM, "Dưới 10", XAM, "Chưa nhiễm, chưa miễn dịch", ["Nên tiêm đủ liều vắc xin"], "#EFFAF4")]
for i, (a, ca, c2, cc, d, cd, ti, de, bg) in enumerate(hang):
    y = 196 + i * 122
    b += f'<rect x="40" y="{y}" width="680" height="110" rx="16" fill="{bg}" stroke="#D7E6F2"/>'
    for x, s, c in ((100, a, ca), (212, c2, cc), (326, d, cd)):
        b += pill(x, y + 55, s, c, 102, 42, 18.5)
    b += t(396, y + (36 if len(de) == 2 else 48), ti, 20.5, 800, INK) + lines(396, y + (65 if len(de) == 2 else 78), de, 18.5, 26, 500, MUTED)
b += band(812, 48, ["Nếu chỉ làm được một xét nghiệm, tối thiểu phải có HBsAg."], size=18.5)
b += src(H, "Theo Bộ Y tế (Quyết định 1740, 6/2026)")
files["xn-viem-gan-b.svg"] = svg(W, H, b, "Bảng đọc kết quả viêm gan B theo HBsAg, anti-HBc và anti-HBs")

# ---- 90. Năm bước khi kết quả lệch ----
W, H = 760, 986
b = head(W, "Kết quả lệch: đi theo năm bước", "Trước khi lo, và trước khi mua thuốc", 33)
b += steps([(RED, "Tôi có triệu chứng không?", ["Có (sốt, sụt cân, vàng da, tiểu ra máu…):", "đi khám ngay, không chờ thử lại."]),
            (BLU, "So với lần trước", ["Lệch nhẹ và giống năm ngoái thường", "ít đáng lo hơn thay đổi mới."]),
            (BLU, "Có gì làm sai kết quả không?", ["Ăn sáng, tập nặng, đang ốm, hành kinh,", "thuốc, viên có biotin."]),
            (BLU, "Thử lại đúng cách", ["Theo hẹn của bác sĩ, tốt nhất", "cùng một phòng xét nghiệm."]),
            (GRN, "Khám với một bác sĩ theo dõi lâu dài", ["Mang theo mọi kết quả cũ để tránh", "xét nghiệm lặp và thuốc thừa."])], 126, 146, 132, 23, 19)
b += band(862, 76, ["Đừng tự mua thuốc “hạ men gan”, viên sắt hay", "kháng sinh chỉ vì một dòng in đậm."], "#FFF4E5", "#9A4B00", 19, 28)
b += src(H, "Tổng hợp từ các hướng dẫn trong bài")
files["xn-nam-buoc.svg"] = svg(W, H, b, "Năm bước xử trí khi kết quả xét nghiệm lệch khỏi khoảng tham chiếu")

# ---- 91. Ba nhóm tầm soát ung thư (hình đầu bài 3) ----
def nhom(y, h, c, bg, title, items, size=19, gap=38, them=()):
    """Khung có tiêu đề màu; mỗi dòng gồm tên (đậm) và phần giải thích."""
    s = f'<rect x="40" y="{y}" width="680" height="{h}" rx="20" fill="{bg}"/><path d="M60 {y} H700 a20 20 0 0 1 20 20 V{y+54} H40 V{y+20} a20 20 0 0 1 20 -20 Z" fill="{c}"/>'
    s += t(66, y + 36, title, 21, 800, "#fff")
    for i, (a, d) in enumerate(items):
        yy = y + 94 + i * gap
        s += f'<circle cx="72" cy="{yy-6}" r="6" fill="{c}"/>' + t(90, yy, a, size, 800, INK) + (t(272, yy, d, size, 500, INK) if d else "")
    return s + lines(66, y + 94 + len(items) * gap + 2, them, 18, 26, 600, MUTED)
W, H = 760, 1072
b = head(W, "Tầm soát ung thư: ba nhóm", "Dành cho người lớn chưa có triệu chứng", 34)
b += nhom(126, 298, "#0E7C66", "#EAF7F1", "NÊN LÀM, ĐÚNG TUỔI", [("Cổ tử cung", "Phụ nữ 21–65 tuổi"), ("Vú", "Phụ nữ 40–70 tuổi, mỗi năm"), ("Đại trực tràng", "Nam và nữ 45–75 tuổi"), ("Dạ dày", "Từ 45–50 tuổi, nếu có điều kiện")],
          them=["Bắt đầu sớm hơn nếu có người thân ruột mắc ung thư vú,", "đại trực tràng hoặc dạ dày."])
b += nhom(440, 162, "#1F7FB8", "#E8F4FC", "NÊN LÀM KHI CÓ NGUY CƠ", [("Gan", "Viêm gan B, C mạn, xơ gan"), ("Phổi", "50–80 tuổi, hút từ 20 gói-năm")])
b += nhom(618, 124, "#B45309", "#FFF4E5", "BÀN VỚI BÁC SĨ TRƯỚC KHI LÀM", [("Tuyến tiền liệt", "Nam từ 50 tuổi, thử PSA")])
b += nhom(758, 198, "#5B7083", "#EEF2F6", "CHƯA CẦN KHI ĐANG KHỎE", [("Tuyến giáp", "Siêu âm tìm ung thư"), ("Buồng trứng, tuyến tụy", ""), ("Gói “một ống máu tìm nhiều loại ung thư”", "")])
b += band(972, 58, ["Đã có triệu chứng: đi khám ngay, không chờ tầm soát."], "#FFECEE", "#9F1239", 19)
b += src(H, "Theo Bộ Y tế 2020–2026, WHO, USPSTF và Hội Ung thư Hoa Kỳ")
files["tsut-ba-nhom.svg"] = svg(W, H, b, "Ba nhóm tầm soát ung thư: nên làm đúng tuổi hoặc khi có nguy cơ, cần bàn với bác sĩ, chưa cần làm ở người khỏe")

# ---- 92. Ung thư tại Việt Nam 2024: mắc mới và tử vong ----
W, H = 760, 912
b = head(W, "Ung thư tại Việt Nam năm 2024", "Số ca mắc mới và số ca tử vong ước tính trong một năm", 33)
b += f'<rect x="40" y="126" width="680" height="650" rx="20" fill="#fff" stroke="#D7E6F2"/>'
b += f'<path d="M64 150 h20 v20 h-20 Z" fill="{C1}"/>' + t(94, 167, "Mắc mới", 19, 700, INK) + f'<path d="M212 150 h20 v20 h-20 Z" fill="{C2}"/>' + t(242, 167, "Tử vong", 19, 700, INK)
def cot_ngang(x, y, v, c, cao=20, dai=400, tran=26000):
    w = max(8, round(dai * v / tran, 1))
    return f'<path d="M{x} {y} H{x+w-4:.1f} a4 4 0 0 1 4 4 V{y+cao-4} a4 4 0 0 1 -4 4 H{x} Z" fill="{c}"/>' + t(x + w + 10, y + cao - 3, f"{v:,}".replace(",", "."), 18, 700, INK)
so = [(["Vú"], 25711, 10609), (["Phổi"], 23085, 21340), (["Đại trực tràng"], 22584, 10990), (["Gan"], 14591, 13664), (["Dạ dày"], 12373, 10280),
      (["Tuyến giáp"], 12223, 743), (["Cổ tử cung"], 8274, 4110), (["Tuyến", "tiền liệt"], 2045, 924)]
b += f'<path d="M220 192 V756" stroke="#C9D8E6" stroke-width="2"/>'
for i, (ten, m, c_) in enumerate(so):
    y = 200 + i * 70
    b += lines(204, y + (29 if len(ten) == 1 else 17), ten, 19, 24, 700, INK, "end") + cot_ngang(222, y, m, C1) + cot_ngang(222, y + 22, c_, C2)
b += band(792, 74, ["Phổi, gan: số tử vong gần bằng số mắc mới.", "Tuyến giáp: mắc nhiều nhưng ít tử vong."], size=19, gap=28)
b += src(H, "GLOBOCAN 2024, Cơ quan Nghiên cứu Ung thư Quốc tế (IARC)")
files["tsut-viet-nam.svg"] = svg(W, H, b, "Biểu đồ số ca mắc mới và tử vong của tám loại ung thư tại Việt Nam năm 2024")

# ---- 93. Chín yếu tố nguy cơ tim mạch (hình đầu bài 4) ----
def bieu_tuong(k, cx, cy, c):
    """Biểu tượng nét đơn giản, khung khoảng 48×48, tâm (cx, cy)."""
    g = f'<g transform="translate({cx-24} {cy-24})" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">'
    P = {
        "tuoi": '<rect x="6" y="9" width="36" height="33" rx="6"/><path d="M6 19 H42 M15 4 V12 M33 4 V12"/><path d="M15 27 h.1 M24 27 h.1 M33 27 h.1 M15 34 h.1 M24 34 h.1" stroke-width="5"/>',
        "thuoc": '<rect x="3" y="28" width="42" height="10" rx="2"/><path d="M34 28 V38"/><path d="M38 21 c5 -5 -4 -8 1 -14 M29 21 c5 -5 -4 -8 1 -14"/>',
        "ruou": '<path d="M10 17 V39 a4 4 0 0 0 4 4 H28 a4 4 0 0 0 4 -4 V17 Z"/><path d="M32 22 H37 a5 5 0 0 1 5 5 V31 a5 5 0 0 1 -5 5 H32"/><path d="M17 24 V36 M25 24 V36"/><path d="M9 17 a6 6 0 0 1 6 -8 a8 8 0 0 1 13 1 a5 5 0 0 1 5 7"/>',
        "ngoi": '<circle cx="19" cy="8" r="5"/><path d="M19 17 V30 H31 V43"/><path d="M19 22 H29"/><path d="M10 15 V37 H25 M12 37 V43 M23 37 V43"/>',
        "muoi": '<path d="M14 17 L10 42 H38 L34 17 Z"/><path d="M14 17 a10 11 0 0 1 20 0"/><path d="M20 11 h.1 M24 9 h.1 M28 11 h.1" stroke-width="4"/><path d="M19 27 H29 L19 35 H29" stroke-width="3"/>',
        "eo": '<path d="M16 4 C16 14 6 18 6 28 C6 36 11 40 12 44 M32 4 C32 14 42 18 42 28 C42 36 37 40 36 44"/><path d="M7 26 C16 32 32 32 41 26 M7 33 C16 39 32 39 41 33"/><path d="M18 31 V35 M24 32 V37 M30 31 V35" stroke-width="2.4"/>',
        "duong": '<path d="M24 5 C24 5 9 21 9 30 a15 15 0 0 0 30 0 C39 21 24 5 24 5 Z"/><path d="M17 31 a7 7 0 0 0 7 7"/>',
        "mo": '<circle cx="24" cy="24" r="19"/><path d="M9.5 36 C12 26 22 32 25 25 C27 19 37 22 42 18"/><path d="M17 17 h.1 M27 13 h.1 M22 22 h.1" stroke-width="5"/>',
        "nha": '<circle cx="16" cy="13" r="6"/><circle cx="33" cy="15" r="5"/><path d="M5 40 V32 a11 9 0 0 1 22 0 V40 M27 30 a8.500 8 0 0 1 16 3 V40"/>',
    }
    return g + P[k] + '</g>'
W, H = 760, 1020
b = head(W, "Đếm 9 yếu tố nguy cơ tim mạch", "Mỗi ô đúng với bạn tính 1 điểm", 33)
o = [("tuoi", "Tuổi", ["Nam trên 55,", "nữ trên 65"], 0), ("thuoc", "Thuốc lá", ["Đang hút, kể cả", "thuốc lào"], 1), ("ruou", "Rượu bia", ["Nam trên 2, nữ trên", "1 đơn vị mỗi ngày"], 1),
     ("ngoi", "Ít vận động", ["Dưới 30 phút", "mỗi ngày"], 1), ("muoi", "Ăn mặn, ít rau", ["Rau, trái cây dưới", "400 g mỗi ngày"], 1), ("eo", "Béo bụng, thừa cân", ["Eo nam trên 90 cm,", "nữ trên 80 cm"], 1),
     ("duong", "Đái tháo đường", ["Đường huyết đói", "trên 7,0 mmol/L"], 1), ("mo", "Rối loạn mỡ máu", ["Đã chẩn đoán hoặc", "đang điều trị"], 1), ("nha", "Gia đình", ["Cha, anh em trai trước", "55 tuổi; mẹ, chị em gái", "trước 65 tuổi"], 0)]
TIM, XANH = "#5B7083", "#1F7FB8"
for i, (k, ti, de, doi) in enumerate(o):
    x, y = 40 + (i % 3) * 232, 126 + (i // 3) * 240
    c = XANH if doi else TIM
    b += f'<rect x="{x}" y="{y}" width="216" height="228" rx="20" fill="#fff" stroke="#D7E6F2"/>'
    b += f'<circle cx="{x+108}" cy="{y+58}" r="40" fill="{"#E8F4FC" if doi else "#EEF2F6"}"/>' + bieu_tuong(k, x + 108, y + 58, c) + num(x + 28, y + 28, i + 1, c, 17, 19)
    b += t(x + 108, y + 134, ti, 20 if len(ti) < 17 else 18.5, 800, INK, "middle") + lines(x + 108, y + 163, de, 18, 25, 500, MUTED, "middle")
b += f'<circle cx="60" cy="866" r="10" fill="{XANH}"/>' + t(80, 873, "Có thể thay đổi hoặc điều trị được", 19, 700, INK) + f'<circle cx="430" cy="866" r="10" fill="{TIM}"/>' + t(450, 873, "Không thay đổi được", 19, 700, INK)
b += band(892, 82, ["Từ 3 yếu tố trở lên, hoặc có đái tháo đường:", "nên đi khám dù huyết áp chỉ hơi cao."], "#FFF4E5", "#9A4B00", 20, 29)
b += src(H, "Theo Bộ Y tế (Quyết định 1983, 7/2026). BMI trên 23 cũng tính là thừa cân.")
files["tm-chin-yeu-to.svg"] = svg(W, H, b, "Chín yếu tố nguy cơ tim mạch chính theo Bộ Y tế, mỗi yếu tố tính 1 điểm")

# ---- 94. Bảng nguy cơ tim mạch của Bộ Y tế ----
W, H = 760, 868
b = head(W, "Tra bảng nguy cơ tim mạch", "Chọn hàng theo số yếu tố, chọn cột theo huyết áp (mmHg)", 34)
MUC = {"T": ("#CDEFDD", INK, ["Thấp"]), "B": ("#FFE59A", INK, ["Trung", "bình"]), "C": ("#FFB46B", INK, ["Cao"]), "R": ("#C62F35", "#fff", ["Rất", "cao"]), "-": ("#EEF2F6", MUTED, ["–"])}
hc = [("120–129", "80–84"), ("130–139", "85–89"), ("140–159", "90–99"), ("160–179", "100–109"), ("Từ 180", "từ 110")]
b += f'<rect x="40" y="126" width="680" height="82" rx="16" fill="{NAVY}"/>' + lines(56, 161, ["Bạn có bao", "nhiêu yếu tố?"], 18, 25, 700, "#fff")
for j, (a, d) in enumerate(hc):
    b += t(248 + j * 105.5, 161, a, 19, 800, "#fff", "middle") + t(248 + j * 105.5, 188, d, 18, 600, "#D6E6F4", "middle")
hg = [(["Không có", "yếu tố nào"], "--TBC"), (["1–2 yếu tố"], "TTBBR"), (["Từ 3 yếu tố,", "hoặc đái", "tháo đường"], "BCCCR"), (["Đã có bệnh", "tim mạch"], "RRRRR")]
for i, (ten, m) in enumerate(hg):
    y = 218 + i * 112
    b += f'<rect x="40" y="{y}" width="150" height="104" rx="14" fill="#fff" stroke="#D7E6F2"/>' + lines(54, y + 58 - (len(ten) - 1) * 13, ten, 18, 26, 700, INK)
    for j, k in enumerate(m):
        f, tx, ch = MUC[k]
        x = 198 + j * 105.5
        b += f'<rect x="{x}" y="{y}" width="100" height="104" rx="12" fill="{f}"/>' + lines(x + 50, y + (59 if len(ch) == 1 else 46), ch, 20, 26, 800, tx, "middle")
b += f'<rect x="305.500" y="444" width="96" height="100" rx="11" fill="none" stroke="{NAVY}" stroke-width="5"/>'
b += f'<rect x="40" y="672" width="680" height="82" rx="16" fill="#fff" stroke="#D7E6F2"/><rect x="58" y="696" width="34" height="34" rx="8" fill="#FFB46B" stroke="{NAVY}" stroke-width="4"/>'
b += lines(110, 706, ["Ví dụ: nam 58 tuổi, hút thuốc, béo bụng (3 yếu tố),", "huyết áp 134/86: nguy cơ cao."], 19, 28, 600, INK)
b += band(768, 58, ["Hai số huyết áp ở hai cột khác nhau: lấy cột cao hơn."], size=19)
b += src(H, "Theo Bộ Y tế (Quyết định 1983, 7/2026)")
files["tm-bang-nguy-co.svg"] = svg(W, H, b, "Bảng nguy cơ tim mạch của Bộ Y tế theo số yếu tố nguy cơ và mức huyết áp")

# ---- 95. Cơ thể hồi phục sau khi bỏ thuốc lá ----
W, H = 760, 960
b = head(W, "Bỏ thuốc lá: cơ thể hồi phục", "Tính từ điếu thuốc cuối cùng", 34)
moc = [("20 phút", ["Nhịp tim và huyết áp giảm"]), ("12 giờ", ["Khí độc CO trong máu về bình thường"]), ("2–12 tuần", ["Tuần hoàn và chức năng phổi tốt lên"]), ("1–9 tháng", ["Bớt ho, bớt khó thở"]),
       ("1 năm", ["Nguy cơ bệnh mạch vành còn khoảng một nửa"]), ("5–15 năm", ["Nguy cơ đột quỵ về như người không hút"]), ("10 năm", ["Nguy cơ ung thư phổi còn khoảng một nửa"]), ("15 năm", ["Nguy cơ bệnh mạch vành về như", "người không hút"])]
b += f'<path d="M206 163 V765" stroke="#BFD3E4" stroke-width="5"/>'
MOC = ["#7FB8DE", "#6AABD7", "#559ED0", "#4191C8", "#2D7FC1", "#256CA8", "#1D5A8F", "#154976"]
for i, (a, d) in enumerate(moc):
    y = 126 + i * 86
    b += t(178, y + 45, a, 21, 800, INK, "end") + f'<circle cx="206" cy="{y+37}" r="15" fill="{MOC[i]}" stroke="#F5F9FD" stroke-width="4"/>'
    b += f'<rect x="238" y="{y}" width="482" height="74" rx="16" fill="#fff" stroke="#D7E6F2"/>' + lines(258, y + (44 if len(d) == 1 else 31), d, 19.5, 27, 600, INK)
b += band(826, 82, ["“Một nửa” là so với người vẫn tiếp tục hút.", "Bỏ thuốc ở tuổi nào cũng có lợi."], size=20, gap=29)
b += src(H, "Theo Tổ chức Y tế Thế giới (WHO)")
files["tm-bo-thuoc.svg"] = svg(W, H, b, "Các mốc cơ thể hồi phục sau khi bỏ thuốc lá, từ 20 phút đến 15 năm")

# ---- 96. Vắc xin theo độ tuổi (hình đầu bài 5) ----
W, H = 760, 1000
b = head(W, "Vắc xin cho người lớn theo tuổi", "Dành cho người chưa tiêm đủ và không mang thai", 34)
NEN, KHI = "#BFE8D1", "#FFE09A"
b += f'<rect x="40" y="124" width="24" height="24" rx="6" fill="{NEN}" stroke="#0E7C66" stroke-width="1.500"/>' + t(74, 143, "Nên tiêm", 19, 700, INK)
b += f'<rect x="196" y="124" width="24" height="24" rx="6" fill="{KHI}" stroke="#B45309" stroke-width="1.500"/>' + t(230, 143, "Khi có bệnh nền, nguy cơ hoặc sau khi hỏi bác sĩ", 19, 700, INK)
b += f'<rect x="40" y="164" width="680" height="54" rx="14" fill="{NAVY}"/>' + t(58, 198, "Vắc xin", 20, 800, "#fff")
CX = (208, 376, 544)
for x, s in zip(CX, ("19–49 tuổi", "50–59 tuổi", "Từ 60 tuổi")):
    b += t(x + 80, 198, s, 20, 800, "#fff", "middle")
hang = [(["Cúm"], [(0, 3, NEN, "Mỗi năm 1 mũi")]),
        (["Uốn ván, bạch", "hầu, ho gà"], [(0, 3, NEN, "Nhắc lại mỗi 10 năm")]),
        (["Viêm gan B"], [(0, 3, KHI, "3 mũi, nếu thử máu thấy cần")]),
        (["Zona"], [(0, 1, KHI, "Nguy cơ cao"), (1, 2, NEN, "2 mũi, cách 2–6 tháng")]),
        (["Phế cầu"], [(0, 2, KHI, "Khi có bệnh nền"), (2, 1, NEN, "1 mũi")]),
        (["RSV"], [(1, 1, KHI, "Có bệnh nền"), (2, 1, NEN, "1 mũi")]),
        (["Sốt xuất huyết"], [(0, 2, NEN, "2 mũi, cách 3 tháng"), (2, 1, KHI, "Hỏi bác sĩ")]),
        (["HPV"], [(0, 1, NEN, "Đến 45 tuổi")])]
for i, (ten, ds) in enumerate(hang):
    y = 226 + i * 76
    b += f'<rect x="40" y="{y}" width="680" height="68" rx="14" fill="{"#fff" if i % 2 == 0 else "#EEF5FB"}"/>' + lines(56, y + (41 if len(ten) == 1 else 29), ten, 19, 24, 700, INK)
    for j, n, c, s in ds:
        w = 168 * n - 8
        b += f'<rect x="{CX[j]}" y="{y+10}" width="{w}" height="48" rx="12" fill="{c}" stroke="{"#0E7C66" if c == NEN else "#B45309"}" stroke-width="1.500"/>' + t(CX[j] + w / 2, y + 41, s, 19, 700, INK, "middle")
    for j in range(3):
        if not any(a <= j < a + n for a, n, _, _ in ds):
            b += t(CX[j] + 80, y + 41, "–", 22, 600, MUTED, "middle")
b += band(846, 100, ["Sởi, quai bị, rubella, thủy đậu: hỏi bác sĩ nếu chưa mắc", "và chưa tiêm. Suy giảm miễn dịch: không tiêm vắc xin sống;", "hỏi bác sĩ điều trị trước."], size=18.5, gap=28)
b += src(H, "Theo Hội Y học dự phòng Việt Nam (2026)")
files["vx-theo-tuoi.svg"] = svg(W, H, b, "Vắc xin nên tiêm cho người lớn theo nhóm tuổi 19–49, 50–59 và từ 60 tuổi")

# ---- 97. Theo dõi sau khi tiêm ----
W, H = 760, 944
b = head(W, "Sau khi tiêm: theo dõi những gì?", "Phần lớn phản ứng nhẹ và tự hết", 34)
def the_gio(y, h, c, a, a2, ti, de):
    s = f'<rect x="40" y="{y}" width="680" height="{h}" rx="20" fill="#fff" stroke="#D7E6F2"/>'
    s += f'<path d="M60 {y} H200 V{y+h} H60 a20 20 0 0 1 -20 -20 V{y+20} a20 20 0 0 1 20 -20 Z" fill="{c}"/>'
    s += t(120, y + h / 2 + 2, a, 27, 800, "#fff", "middle") + t(120, y + h / 2 + 31, a2, 19, 700, "#fff", "middle")
    return s + t(224, y + 42, ti, 21.5, 800, INK) + lines(224, y + 76, de, 19, 28, 500, MUTED)
b += the_gio(126, 148, "#3A8FCB", "30 phút", "đầu tiên", "Ngồi lại tại điểm tiêm", ["Phản ứng dị ứng nặng rất hiếm", "nhưng có thể xảy ra rất nhanh."])
b += the_gio(290, 176, "#2270AB", "24 giờ", "hoặc lâu hơn", "Tự theo dõi ở nhà", ["Nhiệt độ, nhịp thở, tinh thần, chỗ tiêm.", "Uống nhiều nước, không đắp gì lên chỗ tiêm.", "Người cao tuổi nên có người ở cùng."])
b += the_gio(482, 148, "#154A7C", "Vài ngày", "đến 1 tuần", "Phản ứng nhẹ rồi hết", ["Sốt dưới 38,5°C, đau hoặc sưng nhẹ", "chỗ tiêm, mệt."])
b += panel(40, 650, 680, 236, RED, "#FFECEE", "GỌI 115 HOẶC ĐẾN BỆNH VIỆN NGAY")
b += dots(68, 744, ["Nổi mày đay, sưng mặt hoặc môi", "Khó thở, tức ngực, đau bụng, nôn", "Choáng, ngất, co giật, lơ mơ, tím tái", "Sốt trên 39°C hoặc phản ứng nặng dần"], RED, 19.5, 37)
b += src(H, "Theo Hội Y học dự phòng Việt Nam (2026) và Thông tư 13/2026/TT-BYT")
files["vx-sau-tiem.svg"] = svg(W, H, b, "Theo dõi sau khi tiêm vắc xin: 30 phút, ít nhất 24 giờ, vài ngày đến một tuần và dấu hiệu cần cấp cứu")

# ---- 98. Bảng kiểm trước khi đi khám (hình đầu bài 6) ----
def kiem(y, h, c, title, items, size=19.5, gap=38):
    s = f'<rect x="40" y="{y}" width="680" height="{h}" rx="20" fill="#fff" stroke="#D7E6F2"/><path d="M60 {y} H700 a20 20 0 0 1 20 20 V{y+50} H40 V{y+20} a20 20 0 0 1 20 -20 Z" fill="{c}"/>'
    s += t(66, y + 34, title, 21, 800, "#fff")
    for i, it in enumerate(items):
        yy = y + 87 + i * gap
        s += f'<rect x="64" y="{yy-18}" width="22" height="22" rx="5" fill="#fff" stroke="{c}" stroke-width="2.600"/><path d="M69 {yy-7} l5 5 l9 -11" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' + t(100, yy, it, size, 600, INK)
    return s
W, H = 760, 990
b = head(W, "Chuẩn bị đi khám: bảng kiểm", "Đánh dấu từng việc trước khi ra khỏi nhà", 34)
b += kiem(126, 182, "#3A8FCB", "KHI ĐẶT LỊCH", ["Hỏi có cần nhịn ăn, nhịn tiểu không", "Hỏi thuốc nào chờ lấy máu xong mới uống", "Đái tháo đường: xin giờ lấy máu sớm nhất"])
b += kiem(324, 182, "#2270AB", "TỐI HÔM TRƯỚC", ["Điền phiếu khám, ghi giờ ăn xong", "Xếp sẵn thuốc, giấy tờ, kết quả cũ", "Viết ba câu muốn hỏi bác sĩ"])
b += kiem(522, 182, "#154A7C", "SÁNG HÔM KHÁM", ["Uống nước lọc; uống thuốc theo lời dặn", "Mặc áo dễ xắn tay", "Đến sớm, ngồi nghỉ 15 phút"])
b += kiem(720, 220, "#0E7C66", "MANG THEO", ["Căn cước hoặc VNeID, thẻ bảo hiểm y tế", "Tất cả thuốc đang dùng, kể cả thuốc nam", "Bữa sáng; thêm kẹo nếu bị đái tháo đường", "Một người thân nếu được"])
b += src(H, "Tổng hợp từ các hướng dẫn trong bài")
files["dk-chuan-bi.svg"] = svg(W, H, b, "Bảng kiểm chuẩn bị đi khám: khi đặt lịch, tối hôm trước, sáng hôm khám và những thứ cần mang theo")

# ---- 99. Thuốc buổi sáng hôm lấy máu ----
W, H = 760, 900
b = head(W, "Sáng hôm lấy máu: thuốc nào uống?", "Hãy xác nhận từng thuốc với nơi khám khi đặt lịch", 33)
b += nhom(126, 130, "#0E7C66", "#EAF7F1", "THƯỜNG UỐNG NHƯ MỌI NGÀY", [("Thuốc huyết áp, thuốc tim: uống với nước lọc", "")], 19.5)
b += nhom(272, 246, "#B45309", "#FFF4E5", "THƯỜNG CHỜ LẤY MÁU XONG", [("Thuốc đái tháo đường, insulin trước bữa ăn", ""), ("Warfarin, acenocoumarol, khi thử INR", ""), ("Levothyroxine, khi thử tuyến giáp", ""), ("Thuốc cần đo nồng độ trong máu", "")], 19.5, 40)
b += nhom(534, 206, "#1F7FB8", "#E8F4FC", "BÁO TRƯỚC KHI LẤY MÁU", [("Viên có biotin (đẹp tóc, móng)", ""), ("Viên sắt đã uống trong 10 ngày qua", ""), ("Thuốc nam, thực phẩm chức năng", "")], 19.5, 40)
b += band(758, 86, ["Không tự ngưng thuốc, không tự bỏ mũi insulin.", "Run tay, vã mồ hôi, đói cồn cào: dừng nhịn, uống nước đường."], "#FFECEE", "#9F1239", 19, 30)
b += src(H, "Tổng hợp từ các hướng dẫn trong bài; quy định mỗi nơi có thể khác")
files["dk-thuoc-sang.svg"] = svg(W, H, b, "Thuốc thường uống như mọi ngày, thuốc thường chờ lấy máu xong và thứ cần báo trước khi lấy máu")

# ================= Hậu môn nhân tạo =================
NM, NMD, DA = "#E8786F", "#C9524B", "#F6D9C3"   # niêm mạc, viền niêm mạc, da

def mieng(cx, cy, r=26, c=NM, v=NMD, lo=True):
    """Miệng hậu môn nhân tạo nhìn thẳng."""
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="{v}" stroke-width="3"/>'
    s += "".join(f'<path d="M{cx+dx*r*.42:.1f} {cy+dy*r*.42:.1f} L{cx+dx*r*.78:.1f} {cy+dy*r*.78:.1f}" stroke="{v}" stroke-opacity=".55" stroke-width="2.4" stroke-linecap="round"/>' for dx, dy in ((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87)))
    return s + (f'<ellipse cx="{cx}" cy="{cy}" rx="{r*.26:.1f}" ry="{r*.2:.1f}" fill="#7C2320"/>' if lo else "")

def so(cx, cy, n, c, r=19):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="#fff" stroke-width="3"/>' + t(cx, cy + 7, n, 20, 800, "#fff", "middle")

# ---- 100. Các loại hậu môn nhân tạo (hình đầu bài) ----
W, H = 760, 1112
b = head(W, "Hậu môn nhân tạo ở đâu, phân thế nào?", "Hình nhìn từ phía trước: bên phải người bệnh ở phía trái hình", 33)
b += '<rect x="40" y="126" width="680" height="448" rx="22" fill="#fff" stroke="#D7E6F2"/>'
b += '<path d="M190 150 C206 230 214 300 200 380 C190 440 176 500 182 552 H578 C584 500 570 440 560 380 C546 300 554 230 570 150 Z" fill="#FBEDE2"/>'
seg2 = lambda d, c, w: (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
                        f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="{w}" stroke-dasharray="3 21" stroke-linejoin="round"/>')
b += seg2("M382 486 L382 530", "#D9B7AC", 38)
b += seg2("M486 214 C504 270 500 336 494 392 C486 442 462 436 436 430 C404 422 384 438 382 482", "#E9B7A6", 38)
b += seg2("M276 436 C270 370 270 286 280 226 C308 196 342 220 380 224 C420 228 460 196 486 212", "#E9B7A6", 38)
b += '<path d="M276 440 C312 452 340 420 322 396 C304 372 336 350 360 366 C384 384 352 410 372 400 C410 380 424 350 398 326 C372 304 330 312 322 336" fill="none" stroke="#DE9484" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>'
VT = [("1", 252, 462, BLU), ("2", 404, 188, ORG), ("3", 536, 322, PUR), ("4", 508, 470, GRN)]
for n, x, y, c in VT:
    b += mieng(x, y, 25)
b += so(212, 462, "1", "#1F7FB8") + so(446, 188, "2", "#B45309") + so(576, 322, "3", "#6B4BC2") + so(548, 470, "4", "#0E7C66")
b += '<circle cx="380" cy="272" r="5" fill="#C9A48D"/>' + t(380, 262, "rốn", 15, 600, "#8A6A55", "middle")
DS = [("1", "Hồi tràng (ruột non)", "Bụng dưới bên phải", "Phân lỏng đến sệt, ra gần như cả ngày.", "Dễ mất nước, dễ rát da: cần theo dõi kỹ nhất.", "#1F7FB8"),
      ("2", "Đại tràng ngang", "Bụng trên", "Phân sệt đến mềm.", "Thường là kiểu quai, tạm thời; dễ bị sa nhất.", "#B45309"),
      ("3", "Đại tràng xuống", "Bụng bên trái", "Phân mềm đến thành khuôn.", "Ít mất nước hơn hồi tràng.", "#6B4BC2"),
      ("4", "Đại tràng sigma", "Bụng dưới bên trái", "Phân thành khuôn, gần giống trước khi mổ.", "Hay gặp táo bón và thoát vị quanh miệng.", "#0E7C66")]
for i, (n, ten, vt, ph, gh, c) in enumerate(DS):
    y = 594 + i * 118
    b += f'<rect x="40" y="{y}" width="680" height="106" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="40" y="{y}" width="10" height="106" rx="5" fill="{c}"/>'
    b += so(88, y + 53, n, c, 22) + t(126, y + 36, ten, 21, 800, INK) + t(700, y + 36, vt, 18, 700, c, "end") + t(126, y + 65, ph, 18, 600, INK) + t(126, y + 91, gh, 18, 500, MUTED)
b += src(H, "Hình sơ họa, không theo tỉ lệ. Vị trí thật do bác sĩ phẫu thuật chọn.")
files["hmnt-cac-loai.svg"] = svg(W, H, b, "Bốn vị trí hậu môn nhân tạo: hồi tràng, đại tràng ngang, đại tràng xuống, đại tràng sigma và đặc điểm phân của mỗi loại")

# ---- 101. Đầu tận và kiểu quai ----
W, H = 760, 700
b = head(W, "Kiểu một miệng và kiểu quai", "Hỏi bác sĩ xem mình thuộc kiểu nào", 34)
for x, c, ti in ((40, "#0E7C66", "Đầu tận: một miệng"), (390, "#1F7FB8", "Kiểu quai: hai miệng")):
    b += f'<rect x="{x}" y="128" width="330" height="500" rx="22" fill="#fff" stroke="#D7E6F2"/><rect x="{x}" y="128" width="330" height="10" rx="5" fill="{c}"/>' + t(x + 165, 180, ti, 22, 800, INK, "middle")
    b += f'<rect x="{x+18}" y="292" width="294" height="34" fill="{DA}"/><rect x="{x+18}" y="326" width="294" height="16" fill="#EDB59E"/>' + t(x + 26, 316, "da bụng", 15, 600, "#8A5A40")
b += f'<path d="M206 440 V268" stroke="{NM}" stroke-width="46"/><path d="M206 440 V268" stroke="#fff" stroke-opacity=".3" stroke-width="46" stroke-dasharray="3 20"/><path d="M179 292 V262 a27 16 0 0 1 54 0 V292 Z" fill="{NM}" stroke="{NMD}" stroke-width="3"/><ellipse cx="206" cy="257" rx="12" ry="5.500" fill="#7C2320"/>'
b += '<path d="M206 246 V214 m-9 10 l9 -11 l9 11" fill="none" stroke="#8B5E3C" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' + t(232, 226, "phân ra", 18, 700, "#8B5E3C")
b += f'<path d="M522 440 V284 q0 -34 34 -34 q34 0 34 34 V440" fill="none" stroke="{NM}" stroke-width="40"/><path d="M522 440 V284 q0 -34 34 -34 q34 0 34 34 V440" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="40" stroke-dasharray="3 20"/>'
b += f'<ellipse cx="528" cy="243" rx="13" ry="8" fill="#7C2320"/><ellipse cx="586" cy="243" rx="10" ry="6" fill="#7C2320"/><rect x="486" y="280" width="140" height="10" rx="5" fill="#5B7186"/>' + t(634, 283, "que đỡ", 16, 700, "#41566B")
b += '<path d="M526 228 V204 m-9 10 l9 -11 l9 11" fill="none" stroke="#8B5E3C" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' + t(508, 226, "phân", 18, 700, "#8B5E3C", "end")
b += '<path d="M588 228 V208 m-7 8 l7 -9 l7 9" fill="none" stroke="#6E8AA3" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' + t(604, 224, "chất nhầy", 18, 700, "#41566B")
b += lines(64, 480, ["Ruột đi ra hẳn một đầu.", "Thường gặp sau mổ Hartmann,", "cắt trực tràng. Có thể tạm", "thời hoặc vĩnh viễn."], 18.5, 31, 500, INK)
b += lines(414, 480, ["Một quai ruột kéo ra, mở mặt", "trước: một lỗ ra phân, một lỗ", "ra nhầy. Thường tạm thời, để", "bảo vệ chỗ nối bên dưới."], 18.5, 31, 500, INK)
b += src(H, "Hình sơ họa. Que đỡ, nếu có, do nhân viên y tế rút sau mổ.")
files["hmnt-kieu.svg"] = svg(W, H, b, "So sánh hậu môn nhân tạo đầu tận một miệng và kiểu quai hai miệng")

# ---- 102. Thay túi ----
W, H = 760, 1060
b = head(W, "Thay túi hậu môn nhân tạo: 6 bước", "Chọn lúc ruột ít hoạt động, thường là sáng sớm trước khi ăn", 32)
BT = [("Chuẩn bị và rửa tay", ["Túi mới, kéo, thước đo, khăn giấy mềm,", "nước ấm, túi rác. Xả hết phân trong túi cũ."]),
      ("Gỡ túi từ trên xuống", ["Một tay ấn giữ da, một tay gỡ chậm.", "Không giật mạnh vì dễ trầy da."]),
      ("Rửa bằng nước ấm, thấm khô", ["Không dùng cồn, ô xy già, khăn ướt có dầu.", "Rớm chút máu khi lau là bình thường."]),
      ("Nhìn da, nhìn miệng, đo lại", ["Miệng phải hồng đỏ, ẩm. Đo lại kích thước,", "nhất là trong những tuần đầu."]),
      ("Cắt lỗ đế rộng hơn miệng 1–2 mm", ["Rộng quá: phân chạm da gây rát.", "Chật quá: đế siết và làm trầy miệng."]),
      ("Dán, ấn từ trong ra ngoài", ["Úp lòng bàn tay giữ vài phút cho ấm keo.", "Kẹp kín đáy túi, ghi ngày thay."])]
MB = ["#1F7FB8", "#1F7FB8", "#0E7C66", "#0E7C66", "#B45309", "#B45309"]
for i, (ti, de) in enumerate(BT):
    y = 128 + i * 134
    b += f'<rect x="40" y="{y}" width="680" height="120" rx="20" fill="#fff" stroke="#D7E6F2"/>' + so(92, y + 60, str(i + 1), MB[i], 30).replace('font-size="20"', 'font-size="28"').replace(f'y="{y+67}"', f'y="{y+70}"')
    b += t(142, y + 42, ti, 22, 800, INK) + lines(142, y + 74, de, 18.5, 27, 500, MUTED)
b += band(938, 78, ["Xả túi khi đầy 1/3 đến 1/2. Thay ngay khi rò, ngứa hoặc rát da.", "Không dán băng chồng lên chỗ rò."], size=18, gap=30)
b += src(H, "Tổng hợp theo các khuyến cáo trích dẫn trong bài")
files["hmnt-thay-tui.svg"] = svg(W, H, b, "Sáu bước thay túi hậu môn nhân tạo: chuẩn bị, gỡ túi, rửa, đo, cắt lỗ đế và dán túi mới")

# ---- 103. Tám biến chứng nhìn thấy được ----
W, H = 760, 1250
b = head(W, "Tám biến chứng có thể nhìn thấy", "Soi gương hoặc nhờ người nhà nhìn mỗi lần thay túi", 34)
def da_bung(x, y, d="", h=16):
    """Dải da bụng nhìn ngang, d là phần gồ lên."""
    p = d or f"M{x} {y} H{x+294}"
    return f'<path d="{p} V{y+44} H{x} Z" fill="{DA}"/><path d="{p}" fill="none" stroke="#DDA68A" stroke-width="3"/>'
def ruot(x, y0, y1, w=44, c=NM, v=NMD):
    return (f'<path d="M{x-w/2} {y1} V{y0+10} a{w/2} 12 0 0 1 {w} 0 V{y1} Z" fill="{c}" stroke="{v}" stroke-width="3"/><ellipse cx="{x}" cy="{y0+7}" rx="{w*.24:.1f}" ry="4.500" fill="#4A1512"/>')
def hinh_bc(k, x, y):
    m = x + 147; d = y + 82      # d: mặt da
    if k == "hoaitu":
        return da_bung(x, d) + ruot(m, d - 34, d + 44, c="#4A2B4D", v="#2B1830")
    if k == "tach":
        return da_bung(x, d) + f'<path d="M{m-42} {d-1} L{m-22} {d+30} H{m+22} L{m+42} {d-1} Z" fill="#C93A3F"/>' + ruot(m, d - 30, d + 44)
    if k == "rat":
        return da_bung(x, d) + "".join(f'<ellipse cx="{m+a}" cy="{d+3}" rx="{q}" ry="6" fill="#E5484D" opacity=".85"/>' for a, q in ((-66, 16), (-40, 11), (42, 12), (72, 18))) + ruot(m, d - 30, d + 44)
    if k == "tut":
        return da_bung(x, d, f"M{x} {d} H{m-62} Q{m-34} {d} {m-24} {d+26} H{m+24} Q{m+34} {d} {m+62} {d} H{x+294}") + f'<path d="M{m-22} {d+44} V{d+26} a22 9 0 0 1 44 0 V{d+44} Z" fill="{NM}" stroke="{NMD}" stroke-width="3"/><ellipse cx="{m}" cy="{d+24}" rx="9" ry="4" fill="#4A1512"/>'
    if k == "sa":
        return da_bung(x, d) + f'<path d="M{m-22} {d+44} V{d-28} C{m-22} {d-72} {m+18} {d-78} {m+58} {d-62} L{m+72} {d-38} C{m+40} {d-46} {m+22} {d-42} {m+22} {d-14} V{d+44} Z" fill="{NM}" stroke="{NMD}" stroke-width="3" stroke-linejoin="round"/><ellipse cx="{m+65}" cy="{d-50}" rx="6" ry="11" transform="rotate(-28 {m+65} {d-50})" fill="#4A1512"/>' + "".join(f'<path d="M{m-20} {d-q} q20 9 40 0" fill="none" stroke="{NMD}" stroke-opacity=".5" stroke-width="2.400"/>' for q in (2, 16, 30))
    if k == "thoatvi":
        return da_bung(x, d, f"M{x} {d} H{x+34} C{x+70} {d} {x+78} {d-44} {m} {d-44} C{m+70} {d-44} {m+76} {d} {m+112} {d} H{x+294}") + f'<path d="M{m-52} {d+30} C{m-60} {d-4} {m-40} {d-26} {m-26} {d-4} C{m-20} {d+12} {m-32} {d+24} {m-30} {d+34} M{m+30} {d+34} C{m+30} {d+10} {m+36} {d-26} {m+56} {d-6} C{m+66} {d+8} {m+56} {d+22} {m+58} {d+34}" fill="none" stroke="#DE9484" stroke-width="13" stroke-linecap="round"/>' + ruot(m, d - 66, d + 44, 38)
    if k == "hep":
        return da_bung(x, d) + f'<path d="M{m-24} {d+44} V{d+26} C{m-24} {d+8} {m-9} {d+6} {m-9} {d-12} a9 5 0 0 1 18 0 C{m+9} {d+6} {m+24} {d+8} {m+24} {d+26} V{d+44} Z" fill="{NM}" stroke="{NMD}" stroke-width="3"/><ellipse cx="{m}" cy="{d-14}" rx="3.500" ry="2.200" fill="#4A1512"/><path d="M{m} {d-26} V{d-50} m-6 7 l6 -8 l6 8" fill="none" stroke="#8B5E3C" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    # apxe
    return da_bung(x, d, f"M{x} {d} H{m+26} C{m+44} {d} {m+48} {d-24} {m+74} {d-24} C{m+100} {d-24} {m+104} {d} {m+122} {d} H{x+294}") + f'<ellipse cx="{m+74}" cy="{d+6}" rx="34" ry="21" fill="#E5484D" opacity=".55"/><ellipse cx="{m+74}" cy="{d+6}" rx="19" ry="12" fill="#F4D35E"/>' + ruot(m - 10, d - 30, d + 44)
BC = [("hoaitu", "Hoại tử", ["Tím, đen, khô, lạnh.", "Hay gặp vài ngày đầu."], RED, "Cấp cứu"),
      ("tach", "Tách mép", ["Hở giữa miệng và da,", "thường trong 1–3 tuần."], ORG, "Trong ngày"),
      ("apxe", "Áp xe", ["Quanh miệng sưng đỏ, đau,", "sốt, từ ngày thứ 5–6."], ORG, "Trong ngày"),
      ("rat", "Rát, loét da", ["Đỏ, rỉ nước, xót khi dán túi.", "Hay gặp nhất."], ORG, "Trong tuần"),
      ("tut", "Tụt", ["Miệng lõm dưới mặt da,", "túi hay rò."], ORG, "Trong ngày"),
      ("sa", "Sa ruột", ["Ruột thò dài hơn trước.", "Hay gặp ở đại tràng ngang."], ORG, "Trong ngày"),
      ("thoatvi", "Thoát vị", ["Bụng phồng quanh miệng khi", "đứng, ho; xẹp khi nằm."], ORG, "Hẹn khám"),
      ("hep", "Hẹp", ["Phân nhỏ như sợi, ra khó,", "hơi kêu to."], ORG, "Hẹn khám")]
MN = {"Cấp cứu": "#B42318", "Trong ngày": "#B45309", "Trong tuần": "#1F6FA3", "Hẹn khám": "#1F6FA3"}
for i, (k, ten, de, c, lv) in enumerate(BC):
    x, y = 40 + (i % 2) * 350, 126 + (i // 2) * 258
    b += f'<rect x="{x}" y="{y}" width="330" height="246" rx="20" fill="#fff" stroke="#D7E6F2"/>' + hinh_bc(k, x + 18, y + 8)
    b += t(x + 20, y + 166, ten, 21, 800, INK) + f'<rect x="{x+330-20-124}" y="{y+145}" width="124" height="30" rx="15" fill="{MN[lv]}"/>' + t(x + 330 - 82, y + 166, lv, 16, 800, "#fff", "middle")
    b += lines(x + 20, y + 198, de, 18, 27, 500, MUTED)
b += band(1160, 48, ["Kèm đau bụng dữ dội, nôn, không ra phân và hơi: đi cấp cứu ngay."], "#FFECEE", DRED, 18.5)
b += src(H, "Hình sơ họa nhìn ngang, theo QĐ 4491/QĐ-BYT và đồng thuận MISSTO–WSES 2023")
files["hmnt-bien-chung.svg"] = svg(W, H, b, "Tám biến chứng nhìn thấy được của hậu môn nhân tạo: hoại tử, tách mép, áp xe, rát da, tụt, sa ruột, thoát vị, hẹp")

# ---- 104. Lượng phân mỗi ngày của hậu môn nhân tạo hồi tràng ----
W, H = 760, 800
b = head(W, "Hồi tràng ra da: ra bao nhiêu là nhiều?", "Cộng lượng mỗi lần xả túi trong 24 giờ (dùng ca có vạch chia)", 32)
b += '<rect x="40" y="126" width="680" height="330" rx="22" fill="#fff" stroke="#D7E6F2"/>'
X = lambda v: 76 + v / 2500 * 608
for v0, v1, c in ((0, 1000, "#D6F0E3"), (1000, 1500, "#FFE9C7"), (1500, 2500, "#FFD6D8")):
    b += f'<rect x="{X(v0):.1f}" y="164" width="{X(v1)-X(v0):.1f}" height="212" fill="{c}"/>'
b += t((X(0) + X(1000)) / 2, 192, "Thường gặp", 18, 800, "#0B5D46", "middle") + t((X(1000) + X(1500)) / 2, 192, "Theo dõi sát", 18, 800, "#8A4B08", "middle") + t((X(1500) + X(2500)) / 2, 192, "Quá nhiều", 18, 800, DRED, "middle")
for y, v0, v1, c, ten in ((232, 500, 2000, "#1F7FB8", "Mới mổ, ruột chưa quen"), (308, 300, 700, "#0E7C66", "Sau vài tuần đến vài tháng")):
    b += f'<rect x="{X(v0):.1f}" y="{y}" width="{X(v1)-X(v0):.1f}" height="22" rx="11" fill="{c}"/>' + t(X(v0), y - 8, ten, 18, 700, INK) + t((X(v0) + X(v1)) / 2, y + 42, f"{v0}–{v1:,} ml".replace(",", "."), 18, 700, c, "middle")
for v in (0, 500, 1000, 1500, 2000, 2500):
    b += f'<path d="M{X(v):.1f} 376 v8" stroke="#6E8AA3" stroke-width="2"/>' + t(X(v), 408, f"{v:,}".replace(",", "."), 18, 600, MUTED, "middle")
b += t(380, 438, "ml trong 24 giờ", 18, 500, MUTED, "middle")
b += muc(476, 188, "#B42318", "#FFECEE", "ĐI KHÁM TRONG NGÀY KHI", ["Trên 1.500 ml trong 24 giờ, hoặc phân như nước", "Xả hoặc thay túi nhiều hơn hẳn ngày thường", "Khát, chóng mặt khi đứng, tiểu ít và sậm màu"], gap=39)
b += band(680, 62, ["Lượng ra chưa cao vẫn có thể thiếu nước: hãy nhìn cả triệu chứng."], size=18.5)
b += src(H, "Theo Tsujinaka 2020, Harbaugh 2026, ASCN (Anh) và UOAA (Hoa Kỳ)")
files["hmnt-luong-phan.svg"] = svg(W, H, b, "Lượng phân mỗi ngày của hậu môn nhân tạo hồi tràng: 300–700 ml khi ổn định, trên 1.500 ml là quá nhiều")

# ---- 105. Uống gì khi phân ra quá nhiều ----
W, H = 760, 800
b = head(W, "Phân ra nhiều: uống gì cho đúng?", "Hậu môn nhân tạo hồi tràng, trong lúc thu xếp đi khám", 33)
b += column(40, 128, 330, 400, "#0E7C66", "#E8F8F0", "NÊN", [["Oresol (ORS), pha đúng", "lượng nước ghi trên gói"], ["Uống từng ngụm nhỏ, rải đều", "trong ngày"], ["Ăn mặn hơn một chút nếu", "bác sĩ không cấm muối"], ["Cơm trắng, chuối, khoai tây", "bỏ vỏ giúp phân đặc hơn"]], 18.5, 28, 18)
b += column(390, 128, 330, 400, "#B42318", "#FFECEE", "HẠN CHẾ", [["Uống thật nhiều nước lọc,", "trà, cà phê"], ["Nước ngọt, nước trái cây ngọt,", "kẹo không đường (sorbitol)"], ["Rượu bia"], ["Vừa ăn vừa uống nhiều nước:", "nên uống cách bữa 30 phút"]], 18.5, 28, 18)
b += band(546, 112, ["Vì sao không chỉ uống nước lọc?", "Nước lọc kéo muối từ máu vào ruột: càng uống,", "phân càng nhiều và càng khát."], size=18.5, gap=30)
b += band(674, 74, ["Người suy tim, bệnh thận, tăng huyết áp: hỏi bác sĩ", "trước khi thêm muối hoặc uống nhiều oresol."], "#FFF4E5", "#8A4B08", 18, 28)
b += src(H, "Theo Harbaugh 2026, Hoeg 2026 và tổng hợp chứng cứ dinh dưỡng 2025")
files["hmnt-uong-gi.svg"] = svg(W, H, b, "Nên uống oresol từng ngụm và hạn chế nước lọc, nước ngọt, rượu bia khi phân qua hậu môn nhân tạo ra quá nhiều")

# ---- 106. Khi nào đi khám, khi nào cấp cứu ----
W, H = 760, 1129
b = head(W, "Khi nào chờ, khi nào đi ngay?", "Dành cho mọi loại hậu môn nhân tạo", 35)
b += muc(126, 252, "#1F6FA3", "#E8F4FC", "HẸN KHÁM TRONG TUẦN", ["Da quanh miệng đỏ, ngứa, rát quá 2 ngày", "Túi rò nhiều lần dù đã đo và cắt lại đế", "Chỗ phồng quanh miệng, không đau, nằm thì xẹp", "Phân nhỏ dần, hơi ra kêu to"], gap=39)
b += muc(394, 292, "#B45309", "#FFF4E5", "ĐI KHÁM TRONG NGÀY", ["Hồi tràng: trên 1.500 ml mỗi ngày, khát, tiểu ít", "Miệng tụt hẳn, sa dài hơn trước nhưng vẫn hồng", "Hở mép giữa miệng và da; mụn, vết loét rất đau", "Sốt từ 38°C; sưng đỏ, chảy mủ quanh miệng", "Đại tràng: không ra phân lâu hơn thường lệ, bụng căng"], gap=39)
b += muc(702, 331, "#B42318", "#FFECEE", "CẤP CỨU NGAY, GỌI 115", ["Miệng tím sậm, xanh hoặc đen", "Đau bụng dữ dội, nôn, bụng chướng, túi trống", "Hồi tràng: không ra gì 4–6 giờ, đau quặn, buồn nôn", "Khối sa hoặc phồng cứng, đau, không đẩy lên được", "Chảy máu nhiều, hoặc ấn 10 phút không cầm", "Lơ mơ, ngất, lả người, gần như không có nước tiểu"], gap=39)
b += band(1047, 36, ["Mang theo: giấy ra viện, danh sách thuốc, một bộ túi mới."], size=18)
b += src(H, "Tổng hợp theo Bộ Y tế và các khuyến cáo trích dẫn trong bài")
files["hmnt-khi-nao.svg"] = svg(W, H, b, "Ba mức xử trí khi có hậu môn nhân tạo: hẹn khám trong tuần, đi khám trong ngày, cấp cứu ngay")

# ================= Chuyên đề Hậu môn nhân tạo: 7 bài =================
# ---- 107. Đánh dấu vị trí trước mổ ----
W, H = 760, 1010
b = head(W, "Chọn vị trí trước khi mổ", "Xin được đánh dấu lúc nằm, ngồi, đứng và cúi", 35)
b += '<rect x="40" y="126" width="680" height="430" rx="22" fill="#fff" stroke="#D7E6F2"/>'
b += '<path d="M190 146 C206 220 214 280 200 352 C190 410 176 470 182 536 H578 C584 470 570 410 560 352 C546 280 554 220 570 146 Z" fill="#FBEDE2" stroke="#E7C4AB" stroke-width="2"/>'
b += '<path d="M222 196 C290 150 330 160 380 206 C430 160 470 150 538 196" fill="none" stroke="#CDA98F" stroke-width="7" stroke-linecap="round"/>'   # bờ sườn
b += '<path d="M206 470 C224 436 250 430 262 446 M554 470 C536 436 510 430 498 446" fill="none" stroke="#CDA98F" stroke-width="7" stroke-linecap="round"/>'  # xương hông
b += '<path d="M326 206 V500 M434 206 V500" stroke="#CFE0EE" stroke-width="3" stroke-dasharray="7 8"/>'
b += '<path d="M189 420 H571" stroke="#8CA3B8" stroke-width="10" stroke-opacity=".55"/>'
b += '<path d="M380 366 V500 m-8 -118 h16 m-16 22 h16 m-16 22 h16 m-16 22 h16 m-16 22 h16" stroke="#C93A3F" stroke-width="3.500" fill="none"/>'
b += '<path d="M240 330 C290 346 470 346 520 330" fill="none" stroke="#D59A7C" stroke-width="4"/><circle cx="380" cy="322" r="7" fill="#C9A48D"/>'
for x, y in ((302, 384), (458, 384)):
    b += f'<circle cx="{x}" cy="{y}" r="23" fill="#0E7C66" fill-opacity=".16" stroke="#0E7C66" stroke-width="4"/><path d="M{x-9} {y-9} l18 18 m0 -18 l-18 18" stroke="#0E7C66" stroke-width="4.500" stroke-linecap="round"/>'
def nhan(x, y, s, x1, y1, c="#9F1239", a="start"):
    return f'<path d="M{x1} {y1} L{x + (-8 if a == "start" else 8)} {y-6}" stroke="{c}" stroke-width="2"/><circle cx="{x1}" cy="{y1}" r="4" fill="{c}"/>' + t(x, y, s, 18, 700, c, a)
b += nhan(606, 190, "bờ sườn", 536, 194) + nhan(606, 300, "rốn", 388, 320) + nhan(606, 348, "nếp gấp", 516, 333) + nhan(606, 414, "cạp quần", 562, 420) + nhan(606, 474, "xương hông", 551, 462)
b += nhan(154, 484, "vết sẹo", 380, 478, a="end") + nhan(154, 366, "chỗ tốt", 279, 384, "#0B5D46", "end")
b += kiem(576, 256, "#0E7C66", "CHỖ TỐT", ["Phẳng khi nằm, ngồi, đứng và cúi", "Bạn tự nhìn thấy và với tay tới được", "Nằm trên cơ thẳng bụng, đủ rộng để dán đế", "Không vướng cạp quần, dây an toàn", "Hợp với việc làm và thói quen của bạn"], 19.5, 37)
b += band(850, 82, ["Mổ cấp cứu vẫn nên cố gắng đánh dấu.", "Hãy hỏi: “Tôi sẽ được đánh dấu vị trí chưa?”"], size=19, gap=30)
b += src(H, "Theo tuyên bố chung của Canada (CSCRS và NSWOCC, 2022). Hình sơ họa.")
files["hmnt-danh-dau.svg"] = svg(W, H, b, "Đánh dấu vị trí hậu môn nhân tạo trước mổ: chọn chỗ phẳng, nhìn thấy được, tránh sẹo, nếp gấp, rốn, xương và cạp quần")

# ---- 108. Lỗ đế thế nào là vừa ----
W, H = 760, 690
b = head(W, "Lỗ đế thế nào là vừa?", "Nhìn thẳng từ trước: miệng (đỏ) nằm trong lỗ của miếng đế", 35)
KD = [("Vừa", "#0E7C66", 41, "Hở đều 1–2 mm", ["Da được che kín,", "miệng không bị siết."]),
      ("Rộng quá", "#B42318", 62, "Lộ nhiều da", ["Phân nằm trên da,", "gây đỏ, rát, rỉ nước."]),
      ("Chật quá", "#B45309", 30, "Đế đè lên miệng", ["Miệng sưng, trầy;", "phân luồn dưới đế."])]
for i, (ten, c, lo, y1, de) in enumerate(KD):
    x = 40 + i * 232; m = x + 108
    b += f'<rect x="{x}" y="126" width="216" height="388" rx="20" fill="#fff" stroke="#D7E6F2"/><path d="M{x+20} 126 H{x+196} a20 20 0 0 1 20 20 V178 H{x} V146 a20 20 0 0 1 20 -20 Z" fill="{c}"/>' + t(m, 161, ten, 22, 800, "#fff", "middle")
    b += f'<rect x="{x+16}" y="196" width="184" height="184" rx="16" fill="{DA}"/>'
    if i == 2:
        b += mieng(m, 288, 40) + f'<path fill-rule="evenodd" d="M{m} 208 a80 80 0 1 0 .01 0 Z M{m} 258 a30 30 0 1 1 -.01 0 Z" fill="#D9C08F" fill-opacity=".82" stroke="#B4935A" stroke-width="2.500"/>'
    else:
        if i == 1:
            b += "".join(f'<ellipse cx="{m+a}" cy="{288+q}" rx="{r1}" ry="{r2}" fill="#E5484D" opacity=".5"/>' for a, q, r1, r2 in ((-48, 6, 10, 18), (46, -14, 11, 17), (2, 50, 20, 9), (-20, -47, 16, 9)))
        b += f'<path fill-rule="evenodd" d="M{m} 208 a80 80 0 1 0 .01 0 Z M{m} {288-lo} a{lo} {lo} 0 1 1 -.01 0 Z" fill="#D9C08F" stroke="#B4935A" stroke-width="2.500"/>' + mieng(m, 288, 37)
        if i == 1:
            b += f'<path d="M{m+4} 292 C{m+10} 320 {m-6} 328 {m+4} 344 C{m+16} 346 {m+22} 334 {m+16} 324 C{m+12} 312 {m+12} 300 {m+8} 290 Z" fill="#8B5E3C"/>'
    b += t(m, 414, y1, 19, 800, INK, "middle") + lines(m, 448, de, 18, 28, 500, MUTED, "middle")
b += band(532, 96, ["Đo lại mỗi tuần trong 6–8 tuần đầu vì miệng còn nhỏ dần.", "Sau đó đo lại khi tăng, sụt cân hoặc hay bị rò."], size=19, gap=31)
b += src(H, "Theo ASCN (Anh) và UOAA (Hoa Kỳ). Khoảng hở được vẽ to hơn thật cho dễ nhìn.")
files["hmnt-do-mieng.svg"] = svg(W, H, b, "Ba kiểu lỗ đế: rộng hơn miệng 1–2 mm là vừa, quá rộng làm phân chạm da, quá chật làm siết và trầy miệng")

# ---- 109. Vị trí vết đỏ gợi ý nguyên nhân ----
W, H = 760, 1040
b = head(W, "Da đỏ ở đâu? Nhìn để đoán nguyên nhân", "Khung nét đứt là chỗ miếng đế đã dán", 32)
import math as _m
def da_do(k, x, y):
    m, d = x + 165, y + 100
    s = f'<rect x="{x+18}" y="{y+16}" width="294" height="168" rx="14" fill="{DA}"/>'
    if k == "phan":
        s += f'<path d="M{m} {d-50} C{m+34} {d-56} {m+56} {d-26} {m+48} {d+8} C{m+52} {d+40} {m+18} {d+58} {m-10} {d+50} C{m-44} {d+50} {m-56} {d+18} {m-46} {d-12} C{m-44} {d-40} {m-22} {d-50} {m} {d-50} Z" fill="#E5484D" opacity=".62"/>'
    if k == "boc":
        s += f'<path d="M{m-74} {d-66} L{m+74} {d-66} L{m+66} {d-48} L{m+30} {d-54} L{m-8} {d-46} L{m-44} {d-55} L{m-68} {d-46} Z M{m+74} {d-60} L{m+74} {d+34} L{m+58} {d+22} L{m+64} {d-12} L{m+56} {d-40} Z" fill="#E5484D" opacity=".62"/>'
    if k == "diung":
        s += f'<rect x="{m-76}" y="{d-70}" width="152" height="140" rx="22" fill="#E5484D" opacity=".42"/>' + "".join(f'<circle cx="{m+a}" cy="{d+q}" r="4" fill="#fff" stroke="#B42318" stroke-width="1.800"/>' for a, q in ((-60, -50), (-50, 40), (56, -44), (48, 46), (-62, 2), (62, 8), (-20, -56), (18, 58)))
    if k == "nam":
        s += f'<circle cx="{m}" cy="{d}" r="54" fill="#E5484D" opacity=".5"/>' + "".join(f'<circle cx="{m+r*_m.cos(g):.1f}" cy="{d+r*.78*_m.sin(g):.1f}" r="{q}" fill="#D6363B" opacity=".75"/>' for r, g, q in ((70, .2, 5), (78, .9, 4), (72, 1.6, 5), (84, 2.3, 4), (74, 3.0, 5), (88, 3.7, 4), (76, 4.4, 4), (86, 5.1, 5), (80, 5.8, 4), (100, .5, 3.4), (104, 2.7, 3.4), (100, 4.0, 3.4), (102, 5.5, 3.4)))
    s += f'<rect x="{m-76}" y="{d-70}" width="152" height="140" rx="22" fill="none" stroke="#5B7186" stroke-width="2.500" stroke-dasharray="7 6"/>'
    return s + mieng(m, d, 27)
KR = [("phan", "Sát quanh miệng", ["Phân chạm da.", "Đo lại, cắt đúng cỡ lỗ đế."]),
      ("boc", "Ở chỗ vừa bóc đế", ["Bóc mạnh hoặc bóc quá dày.", "Giữ da, bóc chậm."]),
      ("diung", "Đúng hình miếng đế", ["Dị ứng keo, có mụn nước.", "Đổi loại đế, đi khám."]),
      ("nam", "Chấm nhỏ lan ra rìa", ["Nhiễm nấm, ngứa nhiều.", "Đi khám để kê thuốc."])]
for i, (k, ten, de) in enumerate(KR):
    x, y = 40 + (i % 2) * 350, 126 + (i // 2) * 332
    b += f'<rect x="{x}" y="{y}" width="330" height="318" rx="20" fill="#fff" stroke="#D7E6F2"/>' + da_do(k, x, y)
    b += t(x + 20, y + 222, ten, 21, 800, INK) + lines(x + 20, y + 256, de, 18.5, 30, 500, MUTED)
b += band(790, 82, ["Mỗi kiểu có thể chồng lên nhau.", "Không đỡ sau khoảng 2 ngày sửa đúng cỡ đế: đi khám trong tuần."], size=18.5, gap=30)
b += band(886, 82, ["Loét rất đau, bờ tím, lan nhanh, hoặc có mủ, sốt:", "đi khám trong ngày."], "#FFECEE", DRED, 18.5, 30)
b += src(H, "Hình sơ họa, theo ASCN (Anh), hướng dẫn New Zealand và đồng thuận 2025")
files["hmnt-rat-da.svg"] = svg(W, H, b, "Bốn kiểu tổn thương da quanh hậu môn nhân tạo theo vị trí: sát miệng, chỗ bóc đế, đúng hình miếng đế, chấm lan ra ngoài")

# ---- 110. Ba giai đoạn ăn uống ----
W, H = 760, 768
b = head(W, "Ăn uống sau mổ: ba giai đoạn", "Tăng dần theo sức mình và lời dặn của bác sĩ", 35)
b += the_gio(126, 172, "#3A8FCB", "4–6", "tuần đầu", "Ăn mềm, ít xơ", ["Cơm mềm, cháo, bún, cá, thịt băm, trứng.", "Chia 5–6 bữa nhỏ, nhai thật kỹ, uống đủ nước.", "Tạm tránh rau sống, măng, nấm, bắp, hạt."])
b += the_gio(314, 172, "#2270AB", "Sau đó", "tăng dần", "Thử lại từng món", ["Mỗi lần một món mới, lượng nhỏ.", "Theo dõi 2–3 ngày, ghi nhật ký ăn uống.", "Không hợp thì ngưng, vài tuần sau thử lại."])
b += the_gio(502, 146, "#154A7C", "Lâu dài", "mỗi ngày", "Ăn gần như trước khi mổ", ["Hồi tràng: món dễ nghẹt ăn ít, nhai kỹ.", "Đại tràng: đủ rau, đủ nước để tránh táo bón."])
b += band(664, 54, ["Đừng kiêng quá mức. Sụt cân, ăn kém kéo dài: báo bác sĩ."], size=19)
b += src(H, "Theo UOAA (Hoa Kỳ), hướng dẫn New Zealand và tổng hợp chứng cứ dinh dưỡng 2025")
files["hmnt-an-uong.svg"] = svg(W, H, b, "Ba giai đoạn ăn uống khi có hậu môn nhân tạo: 4–6 tuần đầu ăn mềm ít xơ, sau đó thử lại từng món, rồi ăn gần như thường")

# ---- 111. Nghi nghẹt thức ăn ----
W, H = 760, 912
b = head(W, "Nghi nghẹt thức ăn: làm gì?", "Dành cho người có hồi tràng ra da", 35)
b += muc(126, 252, "#0E7C66", "#EAF7F1", "ĐAU NHẸ, CHƯA NÔN: LÀM THỬ", ["Ngưng thức ăn đặc, uống từng ngụm ấm", "Miệng sưng: thay đế có lỗ rộng hơn", "Chườm ấm nhẹ, đi bộ chậm, nằm co gối", "Xoa nhẹ bụng quanh miệng"], gap=39)
b += muc(394, 174, "#B45309", "#FFF4E5", "KHÔNG LÀM", ["Không uống thuốc nhuận tràng", "Không đưa bất cứ thứ gì vào miệng ruột"], gap=39)
b += muc(584, 212, "#B42318", "#FFECEE", "ĐI CẤP CỨU NGAY", ["Không ra gì 4–6 giờ, đau quặn hoặc buồn nôn", "Nôn, bụng căng, đau dữ dội", "Miệng sưng to hoặc sẫm màu"], gap=39)
b += band(812, 48, ["Khi đi cấp cứu: ngưng cả ăn và uống, không tự lái xe."], size=18.5)
b += src(H, "Theo UOAA (Hoa Kỳ) và Ostomy Canada Society")
files["hmnt-nghet.svg"] = svg(W, H, b, "Nghi nghẹt thức ăn ở hồi tràng ra da: việc làm được khi đau nhẹ và dấu hiệu phải đi cấp cứu")

# ---- 112. Vòng xoắn mất nước ----
W, H = 760, 850
b = head(W, "Vì sao càng uống nước lọc càng khát?", "Vòng xoắn mất nước ở người có hồi tràng ra da", 33)
b += '<rect x="40" y="126" width="680" height="470" rx="22" fill="#fff" stroke="#D7E6F2"/>'
O = [(380, 190, ["Phân ra", "quá nhiều"], "#B42318"), (610, 361, ["Mất nước", "và muối"], "#B45309"), (380, 532, ["Khát nhiều"], "#B45309"), (150, 361, ["Uống thật nhiều", "nước lọc, trà"], "#1F7FB8")]
for d in ("M490 208 Q582 230 604 300", "M604 424 Q582 494 494 518", "M270 518 Q178 494 156 424", "M156 300 Q178 230 266 208"):
    b += f'<path d="{d}" fill="none" stroke="#8CA3B8" stroke-width="6" stroke-linecap="round" marker-end="url(#mt)"/>'
b = '<defs><marker id="mt" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#8CA3B8"/></marker></defs>' + b
for x, y, s, c in O:
    b += f'<rect x="{x-102}" y="{y-42}" width="204" height="84" rx="20" fill="{c}"/>' + lines(x, y + (7 if len(s) == 1 else -7), s, 20.5, 29, 800, "#fff", "middle")
b += lines(380, 340, ["Nước lọc có rất ít muối.", "Ruột đẩy thêm muối ra,", "nước đi theo ra túi."], 18.5, 30, 600, INK, "middle")
b += muc(616, 174, "#0E7C66", "#EAF7F1", "CẮT VÒNG XOẮN", ["Uống oresol pha đúng, từng ngụm; bớt nước lọc, trà", "Trên 1.500 ml trong 24 giờ, tiểu ít: khám trong ngày"], gap=39)
b += src(H, "Theo ASCN (Anh), Harbaugh 2026 và Wen 2026")
files["hmnt-vong-xoan.svg"] = svg(W, H, b, "Vòng xoắn mất nước: phân ra nhiều gây khát, uống nhiều nước lọc kéo thêm muối ra ruột, phân càng nhiều; oresol cắt vòng xoắn này")

# ---- 113. Màu của miệng ----
W, H = 760, 780
b = head(W, "Đọc màu của miệng", "Nhìn dưới ánh sáng trắng, mỗi lần thay túi", 36)
MS = [("#E8786F", "#C9524B", "Hồng đến đỏ, bóng, ẩm", ["Bình thường. Giống niêm mạc trong miệng."], "Bình thường", "#0E7C66"),
      ("#F1D3CB", "#D3A79C", "Nhợt hẳn so với hôm trước", ["Có thể thiếu máu hoặc máu nuôi kém.", "Báo bác sĩ trong ngày."], "Khám trong ngày", "#B45309"),
      ("#7D3F6B", "#552549", "Tím, xanh hoặc đỏ sẫm dần", ["Ruột đang thiếu máu nuôi.", "Không chờ đến sáng."], "Cấp cứu", "#B42318"),
      ("#3A2A2C", "#1D1315", "Nâu đen, khô, lạnh", ["Ruột đã hoại tử.", "Đi bệnh viện ngay."], "Cấp cứu", "#B42318")]
for i, (c, v, ten, de, lv, cl) in enumerate(MS):
    y = 126 + i * 136
    b += f'<rect x="40" y="{y}" width="680" height="122" rx="20" fill="#fff" stroke="#D7E6F2"/><circle cx="112" cy="{y+61}" r="50" fill="{DA}"/>' + mieng(112, y + 61, 36, c, v)
    b += t(186, y + 42, ten, 21, 800, INK) + lines(186, y + 73, de, 18.5, 29, 500, MUTED)
    w = 28 + len(lv) * 10.2
    b += f'<rect x="{700-w:.1f}" y="{y+18}" width="{w:.1f}" height="32" rx="16" fill="{cl}"/>' + t(round(700 - w / 2, 1), y + 40, lv, 16.5, 800, "#fff", "middle")
b += band(676, 54, ["Chụp ảnh cùng một góc mỗi ngày trong tuần đầu để so sánh."], size=19)
b += src(H, "Màu minh họa. Theo Bộ Y tế (QĐ 4491) và các hướng dẫn trích trong bài")
files["hmnt-mau-sac.svg"] = svg(W, H, b, "Màu của miệng hậu môn nhân tạo: hồng đỏ ẩm là bình thường, nhợt cần báo bác sĩ, tím sậm và đen là cấp cứu")

# ---- 114. Thoát vị và sa ruột ----
W, H = 760, 850
b = head(W, "Thoát vị và sa ruột khác nhau thế nào?", "Hai tình trạng dễ nhầm, có thể gặp cùng lúc", 33)
for x, k, c, ti, de in ((40, "thoatvi", "#1F6FA3", "THOÁT VỊ", ["Ruột đẩy ra dưới da,", "bụng phồng quanh miệng.", "Rõ khi đứng, ho; nằm thì xẹp."]),
                        (390, "sa", "#B45309", "SA RUỘT", ["Ruột lộn ra ngoài qua miệng,", "dài hơn trước như ống tay áo.", "Hay gặp ở đại tràng ngang."])):
    b += f'<rect x="{x}" y="126" width="330" height="352" rx="20" fill="#fff" stroke="#D7E6F2"/><path d="M{x+20} 126 H{x+310} a20 20 0 0 1 20 20 V180 H{x} V146 a20 20 0 0 1 20 -20 Z" fill="{c}"/>' + t(x + 165, 162, ti, 21, 800, "#fff", "middle")
    b += hinh_bc(k, x + 18, 212) + lines(x + 20, 382, de, 18.5, 31, 600, INK)
b += t(56, 516, "Làm gì trước?", 21, 800, NAVY)
b += f'<rect x="40" y="530" width="330" height="142" rx="18" fill="#E8F4FC"/>' + lines(60, 566, ["Đo lại miệng khi đứng, dùng", "đế mềm, đai nâng bụng.", "Hẹn khám trong tuần."], 18.5, 31, 600, INK)
b += f'<rect x="390" y="530" width="330" height="142" rx="18" fill="#FFF4E5"/>' + lines(410, 566, ["Nằm ngửa, thả lỏng, đắp gạc", "lạnh ẩm vài phút.", "Mới bị lần đầu: khám trong ngày."], 18.5, 31, 600, INK)
b += band(690, 108, ["Cả hai: đi cấp cứu ngay", "nếu khối cứng, đau, không đẩy vào được,", "ruột tím, nôn hoặc không ra phân."], "#FFECEE", DRED, 19, 30)
b += src(H, "Hình sơ họa nhìn ngang. Theo MISSTO–WSES 2023, ASCRS 2022, ASCN")
files["hmnt-thoat-vi.svg"] = svg(W, H, b, "Phân biệt thoát vị quanh miệng (ruột đẩy ra dưới da làm bụng phồng) và sa ruột (ruột lộn ra ngoài qua miệng)")

# ---- 115. Mốc vận động ----
W, H = 760, 930
b = head(W, "Vận động sau mổ: từng mốc một", "Mốc chung; hãy hỏi bác sĩ mốc của riêng bạn", 35)
b += the_gio(126, 148, "#5AA7DB", "Vài ngày", "đầu tiên", "Ngồi dậy, đi quanh giường", ["Tập cơ bụng nhẹ từ ngày 3–4", "nếu bác sĩ đồng ý."])
b += the_gio(290, 176, "#3A8FCB", "Tuần", "1 đến 6", "Đi bộ là chính", ["Từ 5–10 phút mỗi ngày, tăng dần đến", "30–45 phút. Không mang vác nặng,", "không gập bụng."])
b += the_gio(482, 148, "#2270AB", "Tuần", "6 đến 12", "Thêm việc vừa sức", ["Việc nhà nhẹ, đạp xe nhẹ, bơi khi vết mổ", "đã lành. Vẫn tránh gập bụng, plank."])
b += the_gio(646, 148, "#154A7C", "Sau", "tuần 12", "Trở lại vận động đều", ["Tăng mức nặng từ từ. Nâng tạ, thể thao", "đối kháng: hỏi bác sĩ trước."])
b += band(812, 66, ["Đau, phồng quanh miệng hoặc chảy máu khi tập: dừng và báo bác sĩ."], "#FFECEE", DRED, 18)
b += src(H, "Theo ASCN (Anh) và hướng dẫn quốc gia New Zealand")
files["hmnt-van-dong.svg"] = svg(W, H, b, "Mốc vận động sau mổ làm hậu môn nhân tạo: tuần đầu đi bộ ngắn, 6 tuần đi bộ 30–45 phút, sau 12 tuần vận động mạnh dần")

# ---- 116. Bốn bài tập cơ bụng ----
W, H = 760, 960
b = head(W, "Bốn bài tập cơ bụng nhẹ", "Thở đều, không nín thở. Mỗi động tác khoảng 5 lần mỗi ngày.", 35)
AO, QU, TOC, DM = "#3A8FCB", "#154A7C", "#3B2F2B", "#F0C6A6"
def chi(d, c, w):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def mui(d, c="#0E7C66"):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#mx)"/>'
def nguoi_nam(x, y, nang=0):
    """Người nằm ngửa, gối gập; x,y là góc trái dưới của thảm."""
    h = y - 24
    s = f'<rect x="{x}" y="{y-6}" width="286" height="10" rx="5" fill="#CFE0EE"/>'
    s += f'<rect x="{x+4}" y="{y-20}" width="54" height="14" rx="7" fill="#E3EDF6"/><circle cx="{x+36}" cy="{h-14}" r="19" fill="{DM}"/><path d="M{x+18} {h-12} a19 19 0 0 1 24 -20 q-14 8 -14 24 q-6 6 -10 -4 Z" fill="{TOC}"/>'
    s += chi(f"M{x+76} {h} L{x+150} {h-nang}", AO, 36)
    s += chi(f"M{x+160} {h-nang} L{x+206} {h-58} L{x+232} {h+6}", QU, 25) + chi(f"M{x+232} {h+8} h22", "#41566B", 15)
    return s + chi(f"M{x+80} {h+6} L{x+132} {h+8}", DM, 13)
b = '<defs><marker id="mx" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="3.600" markerHeight="3.600" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#0E7C66"/></marker></defs>' + b
BT4 = [("Hóp bụng khi nằm", ["Thở ra, hóp nhẹ rốn về", "phía lưng, giữ 3 giây."]), ("Nghiêng chậu", ["Ép thắt lưng xuống giường,", "nhấc nhẹ mông, giữ 3 giây."]),
       ("Nghiêng gối", ["Hạ hai gối sang một bên vừa", "sức, về giữa, đổi bên."]), ("Hóp bụng khi đứng", ["Tựa lưng vào tường, hóp", "bụng, giữ 3 giây."])]
for i, (ten, de) in enumerate(BT4):
    x, y = 40 + (i % 2) * 350, 126 + (i // 2) * 334
    b += f'<rect x="{x}" y="{y}" width="330" height="320" rx="20" fill="#fff" stroke="#D7E6F2"/><rect x="{x+12}" y="{y+12}" width="306" height="180" rx="14" fill="#F1F7FC"/>'
    g = y + 178
    if i == 0:
        b += nguoi_nam(x + 22, g) + mui(f"M{x+136} {g-104} V{g-58}")
    if i == 1:
        b += nguoi_nam(x + 22, g, 16) + mui(f"M{x+176} {g-122} C{x+150} {g-120} {x+142} {g-96} {x+146} {g-72}")
    if i == 2:   # nhìn từ trên xuống: hai gối hạ sang một bên
        m, h = x + 165, y + 42
        b += f'<rect x="{m-46}" y="{y+20}" width="92" height="164" rx="12" fill="#DDE9F4"/><rect x="{m-30}" y="{y+24}" width="60" height="34" rx="9" fill="#fff"/>'
        b += chi(f"M{m-16} {h+36} L{m-62} {h+50}", DM, 11) + chi(f"M{m+16} {h+36} L{m+62} {h+50}", DM, 11)
        b += chi(f"M{m-8} {h+82} L{m-52} {h+98} L{m-24} {h+126}", "#B9CDDF", 19)
        b += chi(f"M{m+8} {h+88} L{m+66} {h+92} L{m+38} {h+128}", "#0D3459", 19) + chi(f"M{m-6} {h+84} L{m+54} {h+104} L{m+22} {h+130}", QU, 19)
        b += chi(f"M{m} {h+38} L{m} {h+72}", AO, 40) + f'<circle cx="{m}" cy="{h}" r="17" fill="{DM}"/><path d="M{m-17} {h} a17 17 0 0 1 34 0 q-17 -9 -34 0 Z" fill="{TOC}"/>'
        b += mui(f"M{m+84} {h+62} Q{m+108} {h+80} {m+98} {h+104}") + mui(f"M{m-84} {h+62} Q{m-108} {h+80} {m-98} {h+104}")
    if i == 3:
        m = x + 150
        b += f'<rect x="{m-44}" y="{y+22}" width="12" height="160" rx="4" fill="#B9CDDF"/><rect x="{m-44}" y="{g}" width="150" height="6" rx="3" fill="#B9CDDF"/>'
        b += f'<circle cx="{m-6}" cy="{y+44}" r="17" fill="{DM}"/><path d="M{m-22} {y+50} a17 17 0 0 1 28 -18 q-14 0 -18 14 q-2 10 -10 4 Z" fill="{TOC}"/>' + chi(f"M{m-8} {y+82} L{m-8} {y+112}", AO, 32) + chi(f"M{m-8} {y+128} L{m+4} {y+150} L{m+10} {y+172}", QU, 21) + chi(f"M{m+12} {y+174} h14", "#41566B", 11) + chi(f"M{m-2} {y+80} L{m+2} {y+116}", DM, 11)
        b += mui(f"M{m+72} {y+104} H{m+26}")
    b += t(x + 20, y + 228, ten, 21, 800, INK) + lines(x + 20, y + 262, de, 18.5, 30, 500, MUTED)
b += band(796, 104, ["Bắt đầu từ ngày 3–4 sau mổ nếu bác sĩ đồng ý, tập đến 12 tuần.", "Không được đau. Không gập bụng, không plank.", "Mũi tên xanh chỉ hướng chuyển động."], size=18, gap=30)
b += src(H, "Theo hướng dẫn của điều dưỡng hậu môn nhân tạo Anh (ASCN). Hình sơ họa.")
files["hmnt-bai-tap.svg"] = svg(W, H, b, "Bốn bài tập cơ bụng nhẹ sau mổ: hóp bụng khi nằm, nâng nhẹ chậu, nghiêng gối hai bên, hóp bụng khi đứng tựa tường")

# ---- 117. Đi xa ----
W, H = 760, 850
b = head(W, "Túi đồ khi đi xa", "Chia làm hai nơi, luôn có một bộ bên mình", 36)
b += kiem(126, 334, "#1F7FB8", "MANG THEO NGƯỜI", ["Túi và đế: gấp đôi số dự tính", "Đế đã cắt sẵn lỗ, mẫu giấy đo miệng", "Khăn giấy, túi rác, chai nước nhỏ", "Đồ lót và quần để thay", "Oresol, thuốc đang uống", "Giấy tóm tắt bệnh, số điện thoại nơi mổ", "Thẻ bảo hiểm y tế, giấy tờ tùy thân"], 19.5, 37)
b += kiem(476, 220, "#0E7C66", "TRƯỚC VÀ TRONG KHI ĐI", ["Xả túi trước khi lên xe, lên máy bay", "Ăn món quen, uống nước an toàn", "Ngồi gần lối đi, biết trước chỗ có nhà vệ sinh", "Dây an toàn không đè thẳng lên miệng"], 19.5, 37)
b += band(712, 82, ["Không để túi trong cốp xe hay nơi nắng chiếu.", "Kéo cắt có thể không được mang lên máy bay."], size=18.5, gap=30)
b += src(H, "Tổng hợp theo UOAA (Hoa Kỳ) và ASCN (Anh)")
files["hmnt-di-xa.svg"] = svg(W, H, b, "Danh sách đồ mang theo khi đi xa: gấp đôi số túi, đế cắt sẵn lỗ, khăn và túi rác, oresol, thuốc, giấy tóm tắt bệnh")

# ---- 118. Bốn chặng khi đóng ----
W, H = 760, 850
b = head(W, "Đóng hậu môn nhân tạo: bốn chặng", "Thường sau khoảng 3–6 tháng, tùy từng người", 34)
for i, (c, ti, de) in enumerate([("#5AA7DB", "Kiểm tra", ["Khám hậu môn trực tràng, soi đại tràng.", "Chỗ nối đã lành? Bệnh chính đã ổn? Cơ thắt còn tốt?"]),
                                 ("#3A8FCB", "Chuẩn bị", ["Ăn đủ đạm, bỏ thuốc lá, chăm da quanh miệng.", "Tập cơ sàn chậu, đưa bác sĩ danh sách thuốc."]),
                                 ("#2270AB", "Mổ đóng", ["Nối hai đầu ruột, đưa trở lại vào trong bụng.", "Kiểu quai thường mổ qua chính chỗ cũ."]),
                                 ("#154A7C", "Tập lại thói quen đi ngoài", ["Lúc đầu có thể đi nhiều lần, gấp, lắt nhắt.", "Thường đỡ dần trong 6–12 tháng, có cách điều trị."])]):
    y = 126 + i * 142
    b += f'<rect x="40" y="{y}" width="680" height="126" rx="20" fill="#fff" stroke="#D7E6F2"/>' + num(94, y + 63, i + 1, c, 30, 28) + t(146, y + 44, ti, 22, 800, INK) + lines(146, y + 78, de, 18.5, 29, 500, MUTED)
b += band(700, 88, ["Quá 6 tháng mà chưa có kế hoạch? Hãy chủ động hỏi bác sĩ.", "Khoảng 16–26% loại dự kiến tạm thời không đóng lại được."], size=18.5, gap=31)
b += src(H, "Theo Bộ Y tế (QĐ 4491), MISSTO 2025 và dự án MANUEL 2021")
files["hmnt-dong.svg"] = svg(W, H, b, "Bốn chặng của việc đóng hậu môn nhân tạo: kiểm tra chỗ nối, chuẩn bị, mổ đóng, tập lại thói quen đi ngoài")

# ---- 119. Chờ càng lâu, biến chứng càng nhiều ----
W, H = 760, 620
b = head(W, "Đóng muộn: biến chứng nhiều hơn", "Tỉ lệ có biến chứng sau đóng hồi tràng ra da, theo thời gian chờ", 34)
b += '<rect x="40" y="126" width="680" height="334" rx="22" fill="#fff" stroke="#D7E6F2"/>'
for i, (ten, v) in enumerate([("Trong 90 ngày", 8), ("3 đến 12 tháng", 20), ("1 đến 2 năm", 28), ("Trên 2 năm", 54)]):
    y = 158 + i * 74
    b += t(64, y + 26, ten, 19.5, 700, INK) + thanh(236, y + 2, v, "#2270AB", 390, 34) + t(696, y + 27, f"{v}%", 22, 800, INK, "end")
b += band(478, 82, ["Người phải chờ lâu thường bệnh nặng hơn, nên đây là mối liên quan,", "chưa chắc là nguyên nhân duy nhất."], size=18, gap=29)
b += src(H, "Turner và cộng sự, New Zealand, 2022")
files["hmnt-cho-lau.svg"] = svg(W, H, b, "Tỉ lệ biến chứng sau đóng hồi tràng ra da theo thời gian chờ: 8% trong 90 ngày, 20% từ 3 đến 12 tháng, 28% từ 1 đến 2 năm, 54% trên 2 năm")

# ---- 120. Rối loạn đi ngoài sau đóng ----
W, H = 760, 760
b = head(W, "Đi ngoài sau đóng: năm dấu hiệu", "Hay gặp sau mổ trực tràng thấp. Đánh dấu điều bạn đang có.", 34)
for i, (a, d) in enumerate([("Đi nhiều lần", "Số lần trong ngày tăng hẳn so với trước mổ"), ("Đi gấp", "Vừa mót là phải chạy ngay vào nhà vệ sinh"), ("Đi lắt nhắt", "Vừa đi xong lại phải quay lại trong vòng một giờ"),
                            ("Cảm giác chưa hết", "Đi xong vẫn thấy còn, ngồi lâu"), ("Khó phân biệt hơi và phân", "Sợ trung tiện vì có thể són phân")]):
    y = 126 + i * 94
    b += f'<rect x="40" y="{y}" width="680" height="82" rx="18" fill="#fff" stroke="#D7E6F2"/><rect x="64" y="{y+27}" width="28" height="28" rx="6" fill="#fff" stroke="#2270AB" stroke-width="3"/>' + t(114, y + 36, a, 21, 800, INK) + t(114, y + 64, d, 18.5, 500, MUTED)
b += band(606, 92, ["Có dấu hiệu nào làm bạn ngại ra khỏi nhà: hãy đi khám.", "Đây là tình trạng điều trị được."], size=19, gap=31)
b += src(H, "Theo NICE NG151 (Anh) và dự án MANUEL 2021 (châu Âu)")
files["hmnt-di-ngoai.svg"] = svg(W, H, b, "Năm dấu hiệu của rối loạn đi ngoài sau mổ trực tràng: đi nhiều lần, gấp, lắt nhắt, cảm giác chưa hết, khó phân biệt hơi và phân")

OUT.mkdir(exist_ok=True)
for k, v in files.items():
    (OUT / k).write_text(v, encoding="utf-8")
print("ok", len(files))
