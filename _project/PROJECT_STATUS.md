# Trạng thái dự án – bacsi115.com V2.0

**Cập nhật:** 28/11/2026
**Giai đoạn hiện tại:** Phase Zero – Technical Discovery (đã xong). **Đang chờ chủ dự án duyệt.**

## Đã hoàn thành trong phiên này

| Việc | Kết quả | Cách kiểm chứng |
|---|---|---|
| Kiểm tra cấu trúc repo, công nghệ, cách build | Site tĩnh, Python build, GitHub Pages | Đọc mã nguồn; clone sạch rồi build lại: 0 tệp khác biệt |
| Kiểm tra trang thật (HTTP, chuyển hướng, header, DNS) | HTTPS có nhưng chưa bắt buộc; `www` 301 đúng; 404 đúng | `curl` 16 URL; tra DNS |
| Kiểm kê URL | 49 dòng (21 trang HTML, 23 view `#`, 5 biến thể) | `URL_INVENTORY.csv` |
| Kiểm kê nội dung | 44 dòng (14 bài, 6 trang, 19 tóm tắt bệnh JS, 5 mục JS) | `CONTENT_INVENTORY.csv` |
| Kiểm tra liên kết nội bộ | 2.017 liên kết, 0 hỏng | Script Python đọc mọi tệp HTML |
| Kiểm tra JSON-LD | 0 lỗi cú pháp | Phân tích JSON từng khối |
| Lighthouse (lab, máy chủ cục bộ, di động mô phỏng) | Perf 91–95, A11y 96–100, BP 100, SEO 100; LCP 2,6–2,9 s (**chưa đạt ≤ 2,5 s**); CLS ≤ 0,017 | Lighthouse 12 trên 4 trang |
| Quét bí mật trong repo | Không có khóa hay mật khẩu | `git grep` |
| Tài liệu | `AUDIT_REPORT.md`, `CURRENT_ARCHITECTURE.md`, `URL_INVENTORY.csv`, `CONTENT_INVENTORY.csv`, `MIGRATION_RISK_REPORT.md` | Thư mục `_project/` |

## Không làm (đúng theo yêu cầu audit)

- Không sửa mã nguồn website.
- Không đổi cài đặt GitHub Pages.
- Không đưa gì lên trang thật.
- Không xóa nội dung.

## Đang bị chặn bởi (cần chủ dự án)

1. Duyệt phương án kiến trúc và hướng thiết kế (màu, menu).
2. Thông tin đã xác minh của người duyệt y khoa và hồ sơ tác giả.
3. Bật Enforce HTTPS trong cài đặt GitHub Pages (Claude Code không có quyền).
4. Xác nhận Search Console và xuất số liệu hiện có.

## Ghi chú

- Tài liệu dự án nằm trong `_project/`. Thư mục bắt đầu bằng `_` nên Jekyll của GitHub Pages **không đưa lên web**: báo cáo nội bộ không bị công khai. Đã kiểm chứng: `/_tools/...` trả 404 trên trang thật.
- Số liệu Lighthouse là số liệu lab, chưa phải dữ liệu người dùng thật.
