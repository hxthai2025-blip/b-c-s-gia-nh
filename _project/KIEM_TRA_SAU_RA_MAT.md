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
