# Bước tiếp theo – bacsi115.com V2.0

**Cập nhật:** 29/11/2026

## 0. Cập nhật 02/12/2026
- Bản thử đã duyệt giao diện (“ổn”). Hồ sơ tác giả đúng: BS. Thái Hoàng, Khoa Ngoại tổng hợp, Bệnh viện Nhân dân 115.
- iNET trả lời qua chat: **không có số ngày backup mặc định**, bạn tự đặt ở **Công việc Sao lưu** (bật Trạng thái, Biểu thức cron, Số lần lưu trữ tối đa); khôi phục được trong **Backup & Restore** (ghi đè dữ liệu hiện tại). **Vị trí máy chủ: câu trả lời bị cắt, cần hỏi lại.**
- Việc kế tiếp và danh sách kiểm tra ra mắt: xem `HUONG_DAN_RA_MAT.md`.
- GA4: chưa làm được; không chặn việc bản thử, nhưng cần trước ngày ra mắt (và nên có sớm để lấy số liệu nền).

## A. Chủ dự án cần làm (đang chặn tiến độ)

0. [ ] **Cài theme và plugin lên staging** theo `_wordpress/HUONG_DAN_CAI_DAT.md` (7 bước, các tệp .zip nằm trong `_wordpress/dist/`), rồi báo kết quả và gửi ảnh chụp nếu có chỗ khác bản phác thảo.
1. [ ] **Xem và duyệt bản phác thảo:** `mockups/trang-chu-*.jpg`, `mockups/bai-viet-*.jpg`. Góp ý bố cục, màu, menu 7 mục.
2. [x] ~~Mua hosting WordPress~~ (đã mua ở iNET ngày 29/11). Còn cần hỏi iNET: backup giữ bao nhiêu ngày, tự khôi phục được không, máy chủ đặt ở đâu. Yêu cầu ban đầu:
   - PHP 8.2+, MySQL 8 hoặc MariaDB 10.6+.
   - SSL miễn phí, sao lưu tự động hằng ngày.
   - Máy chủ ở Việt Nam hoặc Singapore, LiteSpeed.
   - Có SSH và WP-CLI, tạo được tên miền phụ.

   Báo cho Claude Code biết tên nhà cung cấp. **Không gửi mật khẩu trong chat.**
3. [ ] **Tạo GA4:** analytics.google.com → Quản trị → Tạo thuộc tính “bacsi115.com” → Luồng dữ liệu Web `https://bacsi115.com`. Gửi lại mã **Measurement ID** (dạng `G-XXXXXXXXXX`; mã này không phải bí mật).
4. [ ] **Điền phiếu duyệt** `PHIEU_DUYET_NOI_DUNG_Y_KHOA.xlsx`. Có thể làm từng nhóm, nên bắt đầu với nhóm F (14 bài) và nhóm E (ngưỡng công cụ).
5. [ ] **Bật Enforce HTTPS** trên GitHub Pages: repo `b-c-s-gia-nh` → Settings → Pages.
6. [ ] **Search Console:** nếu chưa có, tạo thuộc tính loại **Tên miền** `bacsi115.com` và xác minh bằng bản ghi TXT tại iNET.
7. [ ] **Bật 2FA** cho tài khoản GitHub, và sau này cho tài khoản WordPress.

## B. Claude Code làm khi có đủ điều kiện

**Ngay khi có GA4 ID (trên site hiện tại, cần chủ site nói “đăng”):**
- [ ] Gắn GA4. Không gửi ô tìm kiếm, triệu chứng đã chọn hay số đo.
- [ ] Cập nhật Chính sách bảo mật.

**Tuần 2 – theme và plugin (sau khi duyệt bản phác thảo):**
- [ ] Xin mở mạng tới wordpress.org, dựng WordPress thử trong phiên làm việc.
- [ ] Theme `familydoctor`: header 7 mục, trang chủ 11 khối, trang chuyên mục, trang bài, trang tìm kiếm, trang tác giả, trang 404.
- [ ] Plugin `family-doctor-core`:
  - Loại nội dung Bệnh lý; taxonomy Chuyên đề và Triệu chứng.
  - Trường Người duyệt, Ngày duyệt, Tóm tắt.
  - Mẫu khối y khoa; JSON-LD MedicalWebPage.
  - Chuyển hướng liên kết `#...` cũ.
- [ ] Logo, favicon, ảnh OG phiên bản navy (gửi duyệt trước khi dùng).

**Tuần 3 – nội dung và SEO:**
- [ ] Tệp nhập WXR cho 14 bài và các trang (giữ slug, ngày đăng, tác giả).
- [ ] Bảng kiểm tra 19 URL trên staging.
- [ ] Rank Math: sitemap, chuyển hướng `/tieu-hoa/`, `/index.html`.
- [ ] Trang bệnh lý cho các mục đã duyệt ở phiếu.

**Tuần 4 – QA và ra mắt (cần chủ site duyệt):**
- [ ] Lighthouse, kiểm tra liên kết, JSON-LD.
- [ ] Viết `QA_REPORT.md`, `DEPLOYMENT_GUIDE.md`, `BACKUP_AND_ROLLBACK.md`, `HUONG_DAN_SOAN_BAI.md`.
- [ ] Đổi DNS. Theo dõi 2–4 tuần.

## C. Rủi ro cần theo dõi

Xem `MIGRATION_RISK_REPORT.md`, nhất là:
- **R4:** sai lệch nội dung khi chuyển.
- **R6:** không đăng mục chưa duyệt.
- **R16–R21:** rủi ro riêng của WordPress.
