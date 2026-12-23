#!/usr/bin/env python3
"""Soạn nhạc nền cho video (100 nhịp/phút, 30 giây) thành tệp MIDI. Giai điệu và hòa âm tự viết; điểm nhấn trùng nhịp hình.
Chạy:  python3 nhac.py nhac.mid
Phối tiếng: fluidsynth với bộ tiếng FluidR3 GM (giấy phép MIT)."""
import random
import struct
import sys

random.seed(7)
PPQ, S = 480, 0.6                                   # một nhịp = 0,6 giây
KENH = {}                                           # kênh → danh sách (giây, thứ tự, bytes)
DAN = {"piano": (0, 0, 92, 58), "day": (1, 48, 74, 64), "bass": (2, 33, 88, 64), "marimba": (3, 12, 74, 84), "chuong": (4, 9, 66, 44), "guitar": (5, 24, 70, 40), "trong": (9, 0, 70, 64), "em": (6, 89, 58, 64)}
N = {n: i for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())}


def so(x):
    return N[x[:-1]] + 12 * (int(x[-1]) + 1)


def not_(dan, t, x, dai, luc, lech=0.006):
    """Một nốt: t và dai tính bằng giây."""
    k = DAN[dan][0]
    p = x if isinstance(x, int) else so(x)
    t = max(0, t + random.uniform(-lech, lech))
    v = max(1, min(127, int(luc + random.uniform(-4, 4))))
    KENH.setdefault(k, []).append((t, 1, bytes([0x90 | k, p, v])))
    KENH[k].append((t + dai, 0, bytes([0x80 | k, p, 0])))


def day_len(dan, t, hop, dai, luc):
    for x in hop.split():
        not_(dan, t, x, dai, luc, 0.012)


# ── Cảnh 1 (0–4,8): câu hỏi, chỉ có piano và dây rất nhẹ
for t, hop, trai in ((0, "E4 G4 C5", "A2"), (2.4, "A3 C4 E4", "F2")):
    not_("piano", t, trai, 2.3, 52)
    for i, x in enumerate(hop.split() * 2 + [hop.split()[0]]):
        not_("piano", t + 0.3 * i, x, 0.9, 50 - (i % 3) * 4)
day_len("em", 0, "A3 E4", 2.5, 46)
day_len("em", 2.4, "F3 C4", 2.4, 50)
not_("marimba", 1.2, "E5", .3, 54); not_("marimba", 1.27, "A5", .4, 48)       # tin nhắn của mẹ
not_("marimba", 3.0, "G5", .3, 56); not_("marimba", 3.07, "C6", .4, 50)       # tin nhắn trả lời

# ── Cảnh 2 (4,8–7,2): logo hiện ra
day_len("day", 4.5, "G3 C4 D4 G4", 2.8, 66)
not_("bass", 4.8, "G1", 2.3, 60)
for i, x in enumerate("G4 C5 D5 G5 A5 D6".split()):
    not_("piano", 4.8 + .15 * i, x, 1.2, 58 + 3 * i)
not_("chuong", 5.55, "G6", 1, 74); not_("chuong", 5.7, "C7", 1.2, 78)
for i in range(4):
    not_("trong", 6.6 + .15 * i, 42, .1, 34 + 8 * i)

# ── Cảnh 3 đến 6 (7,2–25,2): nhịp đều, vui vừa phải
VONG = [(7.2, "C", "C2", "C4 E4 G4", "G4 C5 E5"), (9.6, "G", "B1", "B3 D4 G4", "G4 B4 D5"), (12.0, "Am", "A1", "C4 E4 A4", "A4 C5 E5"), (14.4, "F", "F1", "C4 F4 A4", "A4 C5 F5"),
        (16.8, "C", "C2", "C4 E4 G4", "G4 C5 E5"), (19.2, "G", "G1", "B3 D4 G4", "G4 B4 D5"), (21.6, "F", "F1", "C4 F4 A4", "A4 C5 F5"), (24.0, "G", "G1", "B3 D4 G4", "G4 B4 D5")]
for t, _, b, giua, cao in VONG:
    dai = 1.2 if t == 24.0 else 2.4
    g, c = giua.split(), cao.split()
    day_len("day", t - .05, giua, dai + .15, 50 if t < 16 else 58)
    for i in range(int(dai / .3)):                  # guitar rải đều từng nửa nhịp
        mau = [g[0], g[2], c[1], g[2], c[2], g[2], c[1], g[1]]
        not_("guitar", t + .3 * i, mau[i % 8], .5, 62 - (i % 2) * 10)
        not_("trong", t + .3 * i, 82, .1, 40 if i % 2 else 28)
    for i, (u, v) in enumerate(((0, 78), (.9, 60), (1.2, 72), (2.1, 58))):
        if u < dai:
            not_("bass", t + u, b, .5 if i % 2 else .8, v)
    for u in (0, 1.2):
        if u < dai:
            not_("trong", t + u, 36, .2, 66)
            not_("trong", t + u + .6, 37, .1, 38)
    day_len("piano", t, giua, dai * .9, 46)
# điểm nhấn trùng hình: 5 cơ quan (8,1–9,3), chạm vào tim (10,05), mở bài (10,3)
for t, x in ((8.1, "E5"), (8.4, "G5"), (8.7, "A5"), (9.0, "C6"), (9.3, "D6")):
    not_("marimba", t, x, .3, 84)
not_("chuong", 10.05, "D6", .6, 78); not_("marimba", 10.35, "G5", .3, 74); not_("marimba", 10.5, "B5", .4, 78)
for t, x in ((10.8, "D5"), (11.1, "G5"), (11.4, "B5"), (11.7, "D5")):
    not_("marimba", t, x, .3, 58)
# gõ số huyết áp, bấm Xem, kết quả
for t, x in ((12.75, "A5"), (12.97, "A5"), (13.19, "C6"), (13.5, "A5"), (13.72, "C6")):
    not_("marimba", t, x, .15, 56)
not_("trong", 14.1, 37, .1, 62); not_("chuong", 14.4, "C6", .8, 74); not_("chuong", 14.55, "F6", 1, 70)
for t, x in ((15.0, "A5"), (15.3, "C6"), (15.6, "A5"), (15.9, "F5"), (16.2, "G5"), (16.5, "A5")):
    not_("marimba", t, x, .3, 58)
# bốn mức độ
not_("marimba", 17.4, "E5", .2, 60)
for t, x, y in ((18.0, "E5", "G5"), (18.6, "G5", "C6"), (19.2, "G5", "B5"), (19.8, "B5", "D6")):
    not_("marimba", t, x, .3, 82); not_("marimba", t, y, .3, 78)
for t in (20.4, 21.0):
    not_("chuong", t, "D6", .5, 58)
for t, x in ((21.9, "C6"), (22.2, "A5"), (22.5, "C6"), (22.8, "F5"), (23.1, "A5"), (23.4, "C6"), (23.7, "D6"), (24.0, "B5"), (24.3, "D6"), (24.6, "G5"), (24.9, "B5")):
    not_("marimba", t, x, .3, 62)
for i in range(4):
    not_("trong", 24.6 + .15 * i, 42, .1, 36 + 9 * i)

# ── Cảnh 7 (25,2–30): kết, ngân dài
day_len("day", 25.15, "C3 G3 C4 E4 G4", 4.0, 72)
not_("bass", 25.2, "C2", 3.6, 84); not_("trong", 25.2, 36, .3, 78); not_("trong", 25.2, 49, 2, 38)
for i, x in enumerate("C4 E4 G4 C5 D5 G5".split()):
    not_("piano", 25.2 + .06 * i, x, 3.6, 68)
for t, x in ((25.5, "G5"), (25.8, "C6"), (26.4, "E6"), (26.6, "D6"), (27.0, "G6"), (27.6, "C7")):
    not_("chuong", t, x, 1.4, 66)
for i, x in enumerate("G4 C5 E5 G5".split()):
    not_("piano", 27.6 + .15 * i, x, 2.2, 48)


def vl(n):
    o = [n & 127]
    while n > 127:
        n >>= 7
        o.insert(0, 128 | (n & 127))
    return bytes(o)


tracks = [b"\x00\xff\x51\x03" + struct.pack(">I", int(S * 1e6))[1:] + b"\x00\xff\x2f\x00"]
for ten, (k, ct, am, vang) in DAN.items():
    d = b"".join(b"\x00" + bytes(x) for x in ([0xB0 | k, 7, am], [0xB0 | k, 91, vang], [0xB0 | k, 10, {"guitar": 44, "marimba": 80, "chuong": 88}.get(ten, 64)]))
    if k != 9:
        d += b"\x00" + bytes([0xC0 | k, ct])
    truoc = 0
    for t, _, m in sorted(KENH.get(k, []), key=lambda e: (e[0], e[1])):
        x = int(t / S * PPQ)
        d += vl(x - truoc) + m
        truoc = x
    tracks.append(d + b"\x00\xff\x2f\x00")
with open(sys.argv[1], "wb") as f:
    f.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), PPQ))
    for d in tracks:
        f.write(b"MTrk" + struct.pack(">I", len(d)) + d)
