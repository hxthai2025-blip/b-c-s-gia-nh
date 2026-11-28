# Bước tiếp theo – bacsi115.com V2.0

## A. Chủ dự án cần làm hoặc quyết định (đang chặn tiến độ)

1. [ ] Đọc `AUDIT_REPORT.md`. **Duyệt hoặc chọn phương án kiến trúc** (mục 7): giữ site tĩnh + Decap CMS (đề xuất), hay WordPress.
2. [ ] Chọn **màu thương hiệu**: giữ xanh ngọc hiện tại, hay đổi sang navy `#123D68` / medical blue `#2385B8` theo spec.
3. [ ] Chỉ định **người duyệt y khoa**. Gửi họ tên, chức danh, chuyên khoa, nơi công tác (đã xác minh).
4. [ ] Gửi **hồ sơ tác giả** BS. Thái Hoàng: chức danh, học vị, tiểu sử ngắn, ảnh chân dung (không bắt buộc).
5. [ ] Quyết định với **19 tóm tắt bệnh trong JavaScript**: duyệt lại, viết lại, hay tạm ẩn.
6. [ ] **Bật Enforce HTTPS:** GitHub → repo `b-c-s-gia-nh` → Settings → Pages → tích “Enforce HTTPS”.
7. [ ] Search Console: xác nhận cách đã xác minh. Xuất báo cáo Hiệu suất (3–16 tháng) gửi lại làm mốc.
8. [ ] Đồng ý hoặc không đồng ý dùng **GA4** (và Clarity nếu muốn).
9. [ ] Bật **xác thực 2 lớp (2FA)** cho tài khoản GitHub quản trị.

## B. Claude Code làm sau khi được duyệt (theo thứ tự)

**Đợt 0 – sửa nhanh, không đổi URL:**
- [ ] Sửa độ tương phản (`.kicker`, liên kết trong khung chuyên đề ở thanh bên).
- [ ] Rút gọn 12 tiêu đề SEO quá 60 ký tự; viết lại 7 mô tả trĩ quá ngắn (gửi danh sách để chủ site duyệt trước).
- [ ] Ảnh OG 1200×630 cho các bài đang dùng ảnh SVG.

**Tuần 1:**
- [ ] Tag `pre-v2-2026-11-28` và bản sao lưu zip.
- [ ] Thử nghiệm Decap CMS trên nhánh riêng (đăng nhập GitHub, luồng duyệt, soạn bài trên điện thoại).
- [ ] Thiết kế mô hình nội dung (front matter theo mục 7.4 của spec).
- [ ] `SITEMAP.md`, `DESIGN_SYSTEM.md`, wireframe.

**Tuần 2–4:** theo bảng kế hoạch ở mục 9 của `AUDIT_REPORT.md`.

## C. Rủi ro cần theo dõi
Xem `MIGRATION_RISK_REPORT.md`, đặc biệt:
- **R1:** không đổi URL vì GitHub Pages không có 301.
- **R4:** sai lệch nội dung khi chuyển đổi.
- **R6:** không đăng trang bệnh chưa được duyệt y khoa.
