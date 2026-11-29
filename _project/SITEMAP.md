# Sơ đồ website (Information Architecture) – bacsi115.com V2.0

**Trạng thái:** đề xuất, chờ duyệt (29/11/2026).

**Ký hiệu:**
- ✅ có nội dung ngay khi ra mắt.
- 🕒 có khi đủ nội dung đã duyệt (trước đó ẩn khỏi menu, noindex).
- 🔒 noindex.

## 1. Menu chính (7 mục, theo spec)

| # | Mục | Đích | Menu con |
|---|---|---|---|
| 1 | Trang chủ | `/` | |
| 2 | Tra cứu bệnh lý | `/benh-ly/` | Danh sách A–Z và lọc theo chuyên khoa |
| 3 | Triệu chứng | `/trieu-chung/` | Đau bụng, Sốt, Đau ngực, Đau đầu, Khó thở, Tiêu chảy… |
| 4 | Sức khỏe gia đình | `/suc-khoe-gia-dinh/` | Phòng bệnh và tầm soát, Sức khỏe theo tuổi, Dinh dưỡng và lối sống |
| 5 | Kiến thức y khoa | `/kien-thuc-y-khoa/` (tổng hợp mọi chuyên mục) | Tiêu hóa ✅, Gan mật tụy 🕒, Tim mạch 🕒, Nội tiết 🕒, Hô hấp 🕒, Thần kinh 🕒, Cơ xương khớp 🕒 |
| 6 | Công cụ sức khỏe | `/cong-cu-suc-khoe/` | BMI, Đọc chỉ số huyết áp, Nhật ký huyết áp, Tra triệu chứng |
| 7 | Về Family Doctor | `/gioi-thieu/` | Giới thiệu, Đội ngũ chuyên môn, Quy trình biên tập, Chính sách kiểm duyệt y khoa, Liên hệ |

Nút nổi bật trên đầu trang: **Tìm kiếm** và **Hỏi bác sĩ (Zalo)**. Dải trên cùng giữ thông báo “Cấp cứu: gọi 115”.

## 2. Cây trang

```
/                                            Trang chủ ✅
├── kien-thuc-tieu-hoa/                       Chuyên mục Tiêu hóa ✅ (URL cũ, giữ nguyên)
│   └── <14 bài hiện có>/                     ✅ (URL cũ, giữ nguyên)
├── gan-mat-tuy/ … co-xuong-khop/             Chuyên mục khác 🕒
├── kien-thuc-y-khoa/                         Tổng hợp chuyên mục ✅
├── chuyen-de/
│   ├── gerd/                                 6 bài ✅
│   └── hau-mon-truc-trang/                   8 bài ✅
├── benh-ly/                                  Tra cứu bệnh lý ✅
│   ├── trao-nguoc-da-day-thuc-quan/          ✅ (dẫn tới chuyên đề GERD)
│   ├── benh-tri/                             ✅ (dẫn tới chuyên đề)
│   ├── ro-hau-mon/                           ✅
│   └── <16 bệnh còn lại>/                    🕒 chỉ đăng sau khi được duyệt lại (quyết định 5)
├── trieu-chung/
│   └── dau-bung/, sot/, dau-nguc/ …          🕒 (cần đủ bệnh lý đã duyệt liên kết tới)
├── suc-khoe-gia-dinh/
│   ├── phong-benh-tam-soat/                  🕒 chờ duyệt
│   ├── suc-khoe-theo-tuoi/                   🕒 chờ duyệt
│   └── dinh-duong-loi-song/                  🕒 chờ duyệt
├── cong-cu-suc-khoe/
│   ├── bmi/                                  ✅ (ngưỡng BMI châu Á, cần duyệt)
│   ├── huyet-ap/                             ✅ (đọc chỉ số và nhật ký, cần duyệt ngưỡng)
│   └── tra-trieu-chung/                      🕒
├── bac-si/thai-hoang/                        Trang tác giả ✅ (chỉ thông tin đã xác minh)
├── gioi-thieu/                               ✅ (chủ site duyệt nội dung)
├── doi-ngu-chuyen-mon/                       ✅
├── quy-trinh-bien-tap/                       ✅ (phát triển từ Chính sách biên tập)
├── chinh-sach-kiem-duyet-y-khoa/             ✅
├── tai-lieu-tham-khao/                       ✅ (danh sách nguồn dùng trên site)
├── lien-he/                                  ✅ (Zalo; không thu thập dữ liệu sức khỏe qua biểu mẫu)
├── chinh-sach-bien-tap/                      ✅ (URL cũ, giữ nguyên)
├── chinh-sach-bao-mat/                       ✅ (URL cũ, cập nhật mục GA4)
├── chinh-sach-su-dung-noi-dung/              ✅
├── mien-tru-trach-nhiem/                     ✅ (URL cũ, giữ nguyên)
├── ung-ho/                                   🔒 (URL cũ, giữ nguyên)
└── tim-kiem/ (?s=)                           🔒 Trang kết quả tìm kiếm
```

## 3. Trang chủ (thứ tự khối, theo mục 6.1 của spec)

1. Đầu trang và menu.
2. Hero: thông điệp thương hiệu “Hiểu đúng bệnh. Chăm sóc đúng cách.”
3. Ô tìm kiếm y khoa và các từ khóa hay tìm.
4. Chuyên khoa: 8 chuyên mục. Chuyên mục chưa có bài hiện “Đang biên soạn”, không có liên kết.
5. Bệnh lý nổi bật.
6. Bài mới nhất.
7. Bài đọc nhiều: lấy từ GA4. **Ẩn cho đến khi có đủ dữ liệu**, không tự xếp hạng.
8. Chuyên đề nổi bật.
9. Công cụ sức khỏe.
10. Đội ngũ chuyên môn.
11. Chân trang: chính sách, miễn trừ, ủng hộ, liên hệ, thông báo cấp cứu.

## 4. Trang bài viết (thứ tự, theo mục 6.3 của spec)

1. Breadcrumb.
2. Chuyên mục.
3. Tiêu đề.
4. Tác giả và người duyệt.
5. Ngày đăng, ngày cập nhật, ngày duyệt.
6. Ảnh đại diện.
7. Tóm tắt nhanh.
8. Mục lục.
9. Nội dung.
10. Cảnh báo.
11. Tài liệu tham khảo.
12. Hồ sơ tác giả.
13. Hồ sơ người duyệt (gộp chung khi là cùng một người).
14. Bài liên quan.
15. Miễn trừ trách nhiệm.

## 5. Liên kết nội bộ (cụm chủ đề)

- **Trụ cột GERD:** `/benh-ly/trao-nguoc-da-day-thuc-quan/` ↔ 6 bài chuyên đề GERD.
- **Trụ cột Hậu môn – trực tràng:** `/benh-ly/benh-tri/` và `/benh-ly/ro-hau-mon/` ↔ 8 bài chuyên đề.
- Mỗi bài liên kết về trụ cột, về bài trước và bài sau trong chuyên đề, và tới 3 bài liên quan.
