# Kiểm tra sau ra mắt – bacsi115.com

Dùng ngay sau khi DNS đã đổi và SSL đã cài. Thêm `?v=số` vào địa chỉ để bỏ qua bộ nhớ đệm LiteSpeed. Giãn cách khoảng 2 giây giữa các yêu cầu (hosting chặn theo hành vi).

## A. Nền tảng
- [ ] `https://bacsi115.com/` trả 200, `http://` chuyển sang `https://`.
- [ ] `https://www.bacsi115.com/` chuyển về `https://bacsi115.com/`.
- [ ] Chứng chỉ SSL hợp lệ cho cả hai tên.
- [ ] Không còn chuỗi `staging.bacsi115.com` trong mã nguồn trang chủ và một bài.
- [ ] Email bacsi115.com vẫn nhận/gửi (MX, SPF, DKIM, DMARC còn nguyên).

## B. 19 địa chỉ cũ (không được 404)
- [ ] `/`, `/kien-thuc-tieu-hoa/`, 14 bài `/kien-thuc-tieu-hoa/<slug>/`
- [ ] `/chinh-sach-bien-tap/`, `/chinh-sach-bao-mat/`, `/mien-tru-trach-nhiem/`, `/ung-ho/` (noindex)
- [ ] Danh sách đầy đủ ở `URL_INVENTORY.csv`.

## C. SEO kỹ thuật (làm sau khi bỏ “Ngăn công cụ tìm kiếm”)
- [ ] Mỗi bài có thẻ `canonical` đúng địa chỉ chuẩn (`https://bacsi115.com/...`).
- [ ] `robots` là `index, follow` (trừ `/ung-ho/` noindex); `robots.txt` có dòng `Sitemap:` và không chặn `/`.
- [ ] `https://bacsi115.com/sitemap_index.xml` mở được, không chứa bài nháp (bài Sỏi túi mật không có).
- [ ] Mỗi bài có một MedicalWebPage, FAQPage nếu có FAQ, BreadcrumbList; không trùng Article.
- [ ] Ảnh chia sẻ (og:image) và logo dùng địa chỉ `bacsi115.com`.

## D. Nội dung và an toàn y khoa
- [ ] Bài chưa có người duyệt hiện nhãn “Đang chờ duyệt chuyên môn”; không có ngày duyệt giả.
- [ ] Bài Sỏi túi mật vẫn là bản nháp (404 với khách).
- [ ] Trang Chính sách bảo mật có mục Google Analytics 4 và OneShield.
- [ ] 6 trang giới thiệu/chính sách trả 200; chân trang không có liên kết gãy.

## E. Chức năng
- [ ] Ô tìm kiếm, công cụ BMI và huyết áp chạy.
- [ ] Hình hiện đủ, mã QR ủng hộ đúng.
- [ ] GA4 Realtime thấy một lượt truy cập; không thu thập ô tìm kiếm hay số đo.

## F. Quản trị
- [ ] Đăng nhập wp-admin ổn trên iPad; 2FA đã bật lại, mã khôi phục lưu an toàn.
- [ ] Tệp `mu-plugins/tat-2fa-tam.php` đã xóa; mật khẩu ứng dụng `Claude` đã thu hồi.
- [ ] Bản sao lưu thủ công sau ra mắt đã tạo.
- [ ] Search Console: thuộc tính Tên miền, gửi `sitemap_index.xml`, kiểm tra URL trang chủ và 3 bài quan trọng.

## G. Quay lui nếu lỗi nghiêm trọng (5xx/404 > 15 phút)
Đặt lại 4 bản ghi A `@` (185.199.108–111.153) và CNAME `www` → `hxthai2025-blip.github.io` (xem `DNS_TRUOC_RA_MAT.md`). GitHub Pages vẫn nguyên.

---
## Kết quả kiểm tra tự động, 16/12/2026 09:00 (giờ Việt Nam), từ bên ngoài, không đổi gì trên production
Giãn cách ≥4 giây giữa các yêu cầu, thêm `?v=số` để bỏ qua bộ nhớ đệm.

**Đạt**
- A: `http://bacsi115.com` → 301 → `https://bacsi115.com/`; `www` → 301 về `https://bacsi115.com/`; trang chủ và `wp-login.php` trả 200. Không còn chuỗi `staging.bacsi115.com` trong trang chủ, 3 bài và 2 trang chính sách đã kiểm tra.
- B: 20 địa chỉ trong `URL_INVENTORY.csv` (trang chủ, chuyên mục, 14 bài, 4 trang chính sách) đều trả 200. `/404.html` trả 404 (đúng kỳ vọng). `/index.html` và `/README.md` trả 404 (tệp cũ của GitHub Pages, không cần).
- C: trang chủ và 3 bài có `robots` = `follow, index`, `canonical` đúng `https://bacsi115.com/...`; `/ung-ho/` là `noindex`. `robots.txt` không chặn `/` và có dòng `Sitemap: https://bacsi115.com/sitemap_index.xml`. Sơ đồ có 4 mục (post, page, category, local); post-sitemap có 16 địa chỉ, gồm bài Sỏi túi mật (đã đăng). `og:image` dùng `bacsi115.com`.
- Dữ liệu có cấu trúc: trang chủ có Organization, WebSite, CollectionPage; mỗi bài có MedicalWebPage, FAQPage, BreadcrumbList, JSON-LD đọc được, không có Article trùng.
- D: các bài hiện nhãn "chờ duyệt chuyên môn", không có ngày duyệt giả.
- Staging: vẫn trả 200 và có `X-Robots-Tag: noindex, nofollow`.
- Mã GA4 có trong trang chủ, 3 bài và 2 trang chính sách.

**Chưa đạt hoặc cần chú ý**
1. **Header bảo mật còn thiếu:** chỉ có `Content-Security-Policy: upgrade-insecure-requests`. Chưa có `Strict-Transport-Security` (HSTS), `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`. Đề xuất thêm sau khi OneShield hoạt động hoặc nhờ iNET (không gấp, không làm hỏng gì).
2. **Chứng chỉ SSL:** phiên làm việc của tôi đi qua cổng mạng có chứng chỉ riêng nên `openssl` không đọc được chứng chỉ thật. Các yêu cầu HTTPS vẫn thành công, và lúc cấp chứng chỉ (13/12) đã kiểm tra hợp lệ. Hãy bấm biểu tượng ổ khóa trên trình duyệt để xác nhận ngày hết hạn.
3. `/ung-ho/` và trang `chinh-sach-bao-mat` không có JSON-LD loại bài; đúng với trang tĩnh, không phải lỗi.

**Không kiểm tra được từ bên ngoài (cần bạn làm hoặc xác nhận)**
- Email (MX, SPF, DKIM, DMARC), ô tìm kiếm, công cụ BMI và huyết áp, hình và mã QR.
- GA4 Realtime có thấy lượt truy cập.
- Mục F: 2FA bật lại, xóa `tat-2fa-tam.php`, thu hồi mật khẩu ứng dụng `Claude`, sao lưu thủ công, Search Console (lập chỉ mục).
- Theme `familydoctor-v4` (trang chủ mới) chưa cài, nên chưa kiểm tra.
