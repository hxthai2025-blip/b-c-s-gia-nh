# Kiến trúc WordPress – bacsi115.com V2.0

**Trạng thái:** đề xuất chi tiết sau quyết định ngày 29/11/2026 (chủ dự án chọn WordPress). Chờ duyệt trước khi bắt tay làm.

## 1. Nguyên tắc

1. **Không đổi URL đang có.** 19 URL trong sitemap phải giữ nguyên từng ký tự (xem mục 5).
2. **Ít plugin, chỉ dùng plugin miễn phí, phổ biến, còn được bảo trì.** Không dùng page builder (Elementor, WPBakery…) vì nặng và khó bảo trì.
3. **Theme tự viết, nhẹ.** Bố cục cố định bằng PHP, phần thân bài soạn bằng trình soạn thảo khối Gutenberg có sẵn mẫu (pattern) y khoa.
4. **Không bài y khoa nào được tự động đăng.** Mọi bản nháp, kể cả bản do Claude Code chuẩn bị, đều vào trạng thái “Bản nháp” hoặc “Chờ duyệt”. Chỉ tài khoản có vai trò duyệt mới bấm Đăng.
5. **Không chia sẻ mật khẩu trong chat.** Claude Code giao theme, plugin và dữ liệu nội dung dưới dạng tệp .zip hoặc .xml để chủ site tự tải lên trong trang quản trị. Nếu sau này cần triển khai tự động, khóa truy cập được lưu trong GitHub Secrets, không lưu trong mã.

## 2. Hosting (chủ dự án mua, Claude Code không mua)

Yêu cầu tối thiểu khi chọn gói:

| Hạng mục | Yêu cầu |
|---|---|
| PHP | 8.2 trở lên (khuyến nghị 8.3) |
| CSDL | MySQL 8.0+ hoặc MariaDB 10.6+ |
| SSL | Miễn phí (Let’s Encrypt), tự gia hạn |
| Sao lưu | **Tự động hằng ngày, giữ ít nhất 7–14 ngày, tự khôi phục được** trong bảng điều khiển |
| Vị trí máy chủ | Việt Nam hoặc Singapore |
| Bộ nhớ đệm | Máy chủ LiteSpeed (dùng plugin LiteSpeed Cache miễn phí) hoặc Nginx có page cache |
| Truy cập | Có SSH và WP-CLI (để kiểm tra, sao lưu, khôi phục). Có tạo được tên miền phụ cho bản thử (staging). |
| Dung lượng | 5 GB trở lên là đủ. Website hiện chỉ khoảng 10 MB nội dung. |

Nên lấy báo giá 2–3 nhà cung cấp. Đây là khoản chi định kỳ duy nhất ngoài tên miền.

## 3. Thành phần

| Thành phần | Lựa chọn | Lý do |
|---|---|---|
| WordPress | Bản mới nhất, bật tự cập nhật bản vá | Ổn định, quen thuộc với người không chuyên kỹ thuật |
| Theme | **`familydoctor`**, theme cổ điển tự viết (PHP templates) + CSS từ hệ thiết kế navy | Nhẹ, nhất quán. Bác sĩ không lỡ tay phá bố cục. |
| Plugin riêng | **`family-doctor-core`** (tự viết, lưu trong Git) | Trường dữ liệu y khoa, loại nội dung Bệnh lý, mẫu khối, JSON-LD MedicalWebPage, chuyển `#...` cũ sang URL mới |
| SEO | **Rank Math SEO (bản miễn phí)** | Gom nhiều việc vào một plugin: title, mô tả, sitemap, breadcrumb, schema, **chuyển hướng 301**, bỏ tiền tố `/category/`, theo dõi lỗi 404. Phương án thay thế: Yoast SEO + Redirection. |
| Cache | LiteSpeed Cache (nếu host dùng LiteSpeed) hoặc cache của host | Đạt LCP ≤ 2,5 s |
| Bảo mật | Two-Factor (plugin do nhóm WordPress phát triển), giới hạn đăng nhập sai (của host hoặc Limit Login Attempts Reloaded) | 2FA cho mọi tài khoản quản trị |
| Sao lưu bổ sung | UpdraftPlus (miễn phí), sao lưu hằng tuần lên Google Drive của chủ site | Thêm một bản ngoài host |
| Thống kê | GA4 (gắn trực tiếp trong theme bằng Measurement ID) + Search Console | Nhẹ hơn plugin Site Kit |
| Nhập dữ liệu | WordPress Importer (chỉ dùng một lần) | Nhập 14 bài và trang từ tệp WXR do Claude Code tạo |

## 4. Mô hình nội dung

### 4.1. Loại nội dung

| Loại | Dùng cho | URL |
|---|---|---|
| **Bài viết** (post) | Bài kiến thức, chuyên đề | `/<chuyên-mục>/<slug>/`. Tiêu hóa giữ `/kien-thuc-tieu-hoa/<slug>/`. |
| **Bệnh lý** (loại nội dung riêng `benh-ly`) | Trang bệnh có cấu trúc: tóm tắt, dấu hiệu, tự chăm sóc, khi nào đi khám, phòng bệnh. Lấy từ 19 tóm tắt sau khi được duyệt. | `/benh-ly/<slug>/` |
| **Trang** (page) | Giới thiệu, đội ngũ, chính sách, ủng hộ, công cụ | `/<slug>/` |

### 4.2. Phân loại

| Phân loại | Ví dụ | URL |
|---|---|---|
| **Chuyên mục** (category = chuyên khoa) | Tiêu hóa (slug giữ là `kien-thuc-tieu-hoa`), Gan mật tụy, Tim mạch, Nội tiết, Hô hấp, Thần kinh, Cơ xương khớp, Sức khỏe gia đình | `/kien-thuc-tieu-hoa/`, `/gan-mat-tuy/`… (bỏ tiền tố `/category/`) |
| **Chuyên đề** (taxonomy `chuyen-de`, có số thứ tự bài) | GERD, Hậu môn – trực tràng | `/chuyen-de/<slug>/` |
| **Triệu chứng** (taxonomy `trieu-chung`) | Đau bụng, Sốt, Đau ngực… | `/trieu-chung/<slug>/` |

Chuyên mục chưa có bài thì **không hiện trong menu và được gắn noindex** (tránh trang mỏng).

### 4.3. Trường dữ liệu của mỗi bài (đáp ứng mục 7.4 của spec)

| Trường | Nơi nhập | Ghi chú |
|---|---|---|
| Tiêu đề, slug, nội dung, ảnh đại diện + alt, chuyên mục, thẻ | Có sẵn trong WordPress | |
| SEO title, meta description, từ khóa chính và phụ | Rank Math | |
| Tác giả | Người dùng WordPress | Hiện có: BS. Thái Hoàng |
| **Người duyệt chuyên môn** | `family-doctor-core` (chọn người dùng) | |
| **Ngày duyệt chuyên môn** | `family-doctor-core` | **Chỉ hiển thị dòng “Đã duyệt chuyên môn” khi đã nhập ngày này** |
| Ngày đăng, ngày cập nhật | WordPress | Ngày đăng của 14 bài cũ được giữ nguyên khi nhập |
| Tóm tắt nhanh (3–5 ý) | `family-doctor-core` | |
| Tài liệu tham khảo | Khối “Tài liệu tham khảo” | |
| FAQ | Khối “Câu hỏi thường gặp” | Hiển thị thật trên trang |
| Bài liên quan | Tự động theo chuyên đề hoặc chuyên mục, có thể chọn tay | |

### 4.4. Mẫu khối (pattern) cho bác sĩ chèn nhanh

- Tóm tắt nhanh.
- Hộp cảnh báo, gồm cả hộp “Gọi 115 ngay”.
- Khi nào cần đi khám.
- Hình có chú thích và nguồn.
- Bảng so sánh.
- Câu hỏi thường gặp.
- Tài liệu tham khảo.

## 5. Giữ nguyên URL

**Cấu hình:**
- Đường dẫn tĩnh (permalink) là `/%category%/%postname%/`.
- Chuyên mục Tiêu hóa đặt slug `kien-thuc-tieu-hoa`.
- Bỏ tiền tố `/category/` (Rank Math).
- Bài GERD và trĩ chỉ gắn **một** chuyên mục là Tiêu hóa. Việc nhóm bài theo chuyên đề làm bằng taxonomy `chuyen-de`, nên đường dẫn không bị chèn thêm cấp.

| URL hiện tại | Trên WordPress | Cách làm |
|---|---|---|
| `/` | Trang chủ (front page tĩnh) | Giữ nguyên |
| `/kien-thuc-tieu-hoa/` | Trang chuyên mục Tiêu hóa | Giữ nguyên |
| `/kien-thuc-tieu-hoa/<slug>/` (14 bài) | Bài viết, cùng slug | Giữ nguyên |
| `/chinh-sach-bien-tap/`, `/chinh-sach-bao-mat/`, `/mien-tru-trach-nhiem/` | Trang, cùng slug | Giữ nguyên |
| `/ung-ho/` | Trang, noindex | Giữ nguyên |
| `/assets/img/...` (ảnh đang được Google lập chỉ mục, ảnh OG) | Sao chép nguyên thư mục `assets/img/` lên host | Giữ đường dẫn ảnh cũ. Ảnh mới tải lên Thư viện Media. |
| `/#bai-<id>`, `/#<view>` | Trang chủ, JavaScript chuyển sang `/benh-ly/<slug>/`, `/trieu-chung/`… | Giữ liên kết đã chia sẻ |
| `/tieu-hoa/` (quy ước mới của spec) | 301 → `/kien-thuc-tieu-hoa/` | Rank Math Redirections |
| `/index.html`, `/README.md` | 301 → `/` | Rank Math Redirections |
| `http://`, `www` | 301 → `https://bacsi115.com/` | Cấu hình host và WordPress |

**Tắt các trang tự sinh dễ thành trang mỏng:** trang tệp đính kèm (chuyển về bài), lưu trữ theo ngày, lưu trữ thẻ (noindex). Trang tác giả đổi tiền tố thành `/bac-si/<slug>/`.

## 6. Luồng biên tập và phân quyền

```
Bản nháp ──► Chờ duyệt ──► (người duyệt chuyên môn đọc, sửa, nhập Ngày duyệt) ──► Đăng / Hẹn giờ đăng
   ▲                                                                          │
   └──────────────── Gỡ bài (chuyển về Bản nháp) ◄────────────────────────────┘
```

| Vai trò WordPress | Người | Quyền |
|---|---|---|
| Quản trị viên | Chủ site (BS. Thái Hoàng) | Toàn quyền. Bật 2FA. |
| Biên tập viên | Người duyệt chuyên môn. Hiện là BS. Thái Hoàng. | Duyệt, đăng, hẹn giờ, gỡ bài |
| Cộng tác viên (Contributor) | Người viết hoặc trợ lý sau này | Chỉ tạo bản nháp và gửi “Chờ duyệt”, **không đăng được** |

Bản nháp, xem trước, hẹn giờ đăng và gỡ bài đều có sẵn trong WordPress, không cần plugin.

> **Lưu ý về duyệt chuyên môn:** theo quyết định ngày 29/11/2026, người duyệt là BS. Thái Hoàng, cũng là tác giả. Trang web sẽ ghi trung thực **“Tác giả và duyệt chuyên môn: BS. Thái Hoàng”**, không trình bày như hai người khác nhau. Khi có điều kiện, nên mời thêm một bác sĩ duyệt độc lập.

## 7. SEO, dữ liệu có cấu trúc, thống kê

- **Rank Math:** title, mô tả, canonical, sitemap XML, robots.txt, BreadcrumbList, Organization, WebSite.
- **`family-doctor-core`** bổ sung vào cùng khối JSON-LD:
  - `MedicalWebPage` với `author` (Person), `reviewedBy` và `lastReviewed`. Hai trường duyệt chỉ có khi đã nhập ngày duyệt.
  - `FAQPage` khi bài có khối FAQ hiển thị thật trên trang.
- **Không khai báo** đánh giá sao, xếp hạng hay thông tin không hiển thị trên trang.
- **GA4:**
  - Gắn bằng Measurement ID, bật ẩn danh mặc định của GA4.
  - **Không gửi** nội dung ô tìm kiếm có thông tin sức khỏe cá nhân, triệu chứng đã chọn, số đo huyết áp hay nội dung câu hỏi.
  - Cập nhật Chính sách bảo mật trước khi bật.
- **Search Console:** dùng thuộc tính **Tên miền** (xác minh bằng bản ghi TXT tại iNET), để còn nguyên khi đổi hosting. Gửi lại sitemap sau khi ra mắt.

## 8. Hiệu năng (mục tiêu LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1)

- Page cache của host hoặc LiteSpeed. Nén Brotli/gzip. Cache trình duyệt dài cho `assets`.
- Theme không nạp jQuery ở giao diện người đọc. CSS quan trọng nhúng trực tiếp. Phông Be Vietnam Pro tự host, chỉ preload bộ tiếng Việt.
- Ảnh WebP hoặc AVIF, có nhiều kích cỡ (`srcset`, WordPress tự tạo), lazy-load ảnh dưới màn hình đầu.
- Đo lại Lighthouse trên staging trước khi ra mắt. Sau ra mắt, theo dõi dữ liệu thật trong Search Console (Core Web Vitals).

## 9. Bảo mật và sao lưu

- 2FA cho mọi tài khoản. Không dùng tên đăng nhập `admin`. Đặt `DISALLOW_FILE_EDIT`. Tắt XML-RPC.
- Tự cập nhật bản vá lõi và plugin. Không dùng plugin hay theme “crack”.
- Thông tin đăng nhập và khóa nằm trong `wp-config.php` trên host, **không đưa vào Git**.
- Sao lưu:
  - Host sao lưu hằng ngày.
  - UpdraftPlus sao lưu hằng tuần lên Google Drive.
  - Git lưu mã theme và plugin.
  - Sao lưu thủ công trước mỗi lần cập nhật lớn.
- **Thử khôi phục** lên staging mỗi quý, ghi kết quả vào `BACKUP_AND_ROLLBACK.md`.

## 10. Môi trường và ra mắt

| Môi trường | Địa chỉ | Ghi chú |
|---|---|---|
| Phát triển | Trong phiên Claude Code (PHP 8.3 có sẵn). Cần mở mạng tới `wordpress.org` và `downloads.wordpress.org` để tải WordPress và plugin; sẽ xin phép khi bắt đầu. | Kiểm thử theme và plugin |
| Staging | `staging.bacsi115.com` trên host mới | Có mật khẩu, noindex, để chủ site duyệt |
| Production hiện tại | GitHub Pages | **Giữ nguyên đến khi nghiệm thu.** Là phương án quay lui. |
| Production mới | `bacsi115.com` trên host mới | Ra mắt bằng cách đổi bản ghi A tại iNET |

**Ra mắt:**
1. Hạ TTL DNS xuống 300 giây trước 1 ngày.
2. Sao lưu và gắn tag Git `pre-v2-2026-11-28`.
3. Đổi bản ghi A sang host mới.
4. Kiểm tra 19 URL cũ, sitemap, HTTPS, GA4.
5. Theo dõi Search Console 2–4 tuần.

**Quay lui:** đổi bản ghi A về GitHub Pages (185.199.108–111.153). Site cũ vẫn nằm nguyên trên GitHub Pages.

## 11. Sản phẩm giao (lưu trong Git)

```
_wordpress/
  themes/familydoctor/              theme (PHP, CSS, JS, phông)
  plugins/family-doctor-core/       loại nội dung, trường y khoa, pattern, JSON-LD, chuyển hướng #...
  import/bacsi115-noi-dung.xml      14 bài + trang (WXR) để nhập
  import/assets-img/                ảnh giữ nguyên đường dẫn /assets/img/
  docs/HUONG_DAN_SOAN_BAI.md        hướng dẫn bác sĩ soạn, duyệt, đăng bài (có ảnh chụp màn hình)
```
