# Hướng dẫn ra mắt WordPress – bacsi115.com

**Trạng thái:** bản nháp để chủ dự án duyệt. **Chưa thực hiện bước nào trong tài liệu này.** Website thật vẫn chạy trên GitHub Pages.

Nguyên tắc: không đổi DNS cho đến khi tất cả mục ở **Phần 1** được đánh dấu xong. Một số bước phụ thuộc cách OnePanel của iNET hoạt động (mình chưa thấy giao diện đầy đủ), nên được ghi rõ là **cần xác nhận với iNET**.

## Cập nhật 11/12/2026 – kế hoạch ra mắt dự kiến
- **Cửa sổ ra mắt:** sáng thứ Hai **14/12/2026, sau 8h30** (iNET hỗ trợ 1900 9250, thứ Hai–thứ Sáu 8h00–17h30). Không ra mắt cuối tuần.
- **IP hosting đã xác nhận: `202.92.6.37`.** Bảng DNS trước/sau xem `DNS_TRUOC_RA_MAT.md`. Bản ghi `@` để bảo vệ OneShield **Tắt** lúc ra mắt; bật sau khi iNET mở dải IP OneShield.
- **Chặn ra mắt (phải xong trước):** (1) hồ sơ tên miền vẫn “Chờ bổ sung hồ sơ”, cần iNET nói thiếu gì; (2) bản sao lưu thủ công mới khi site tốt; (3) bật lại 2FA (hiện tắt bằng `mu-plugins/tat-2fa-tam.php`); (4) thu hồi mật khẩu ứng dụng `Claude`.
- **Bài “Sỏi túi mật” không lên web khi ra mắt** (vẫn bản nháp, chờ BS. Thái Hoàng duyệt).
- **Lưu ý khôi phục:** không dùng “Khôi phục tất cả” trên site đang chạy (07/12 gây lỗi cơ sở dữ liệu). Hỏi iNET cách khôi phục riêng cơ sở dữ liệu.

## Phần 1. Điều kiện trước ngày ra mắt

| # | Việc | Ai làm | Xong |
|---|---|---|---|
| 0 | **Hoàn tất hồ sơ tên miền `bacsi115.com`** (iNET báo trạng thái “Chờ bổ sung hồ sơ” ngày 04/12). Hỏi iNET: cần hồ sơ gì, hạn chót, và nếu không bổ sung thì tên miền có bị tạm ngưng không. **Ưu tiên cao nhất**: tên miền đang chạy website thật | Chủ dự án + iNET | ☐ |
| 1 | Bản thử `staging.bacsi115.com` được chủ dự án duyệt (giao diện, 14 bài, trang ủng hộ) | Chủ dự án | ☑ (30/11 báo “ổn”) |
| 2 | Sao lưu tự động: bật **Công việc Sao lưu** trong OnePanel, chạy hằng ngày, giữ tối thiểu 7 bản | Chủ dự án | ☐ |
| 3 | **Thử khôi phục** một bản sao lưu trên staging (OnePanel → Backup & Restore). Ghi lại thời gian khôi phục | Chủ dự án | ☐ |
| 4 | Xác nhận vị trí máy chủ với iNET (câu trả lời trong chat bị cắt ở mục này) | Chủ dự án | ☐ |
| 5 | Bật 2FA: tài khoản WordPress, OnePanel, GitHub | Chủ dự án | ☐ |
| 6 | Cài Rank Math, giữ tiêu đề/mô tả SEO của 14 bài, kiểm tra sơ đồ trang | Chủ dự án + Claude | ☐ |
| 7 | Mã GA4 (`G-…`) nhập vào Cài đặt → Family Doctor | Chủ dự án | ☐ |
| 8 | Duyệt nội dung 14 bài (ghi ngày duyệt cho bài đã đồng ý) và phiếu duyệt y khoa | Chủ dự án | ☐ |
| 9 | Cập nhật **Chính sách bảo mật** nêu việc dùng Google Analytics 4 (trước khi bật GA4 trên site công khai) | Chủ dự án + Claude | ☐ |
| 10 | Duyệt nội dung các trang Giới thiệu, Đội ngũ chuyên môn, Quy trình biên tập, Chính sách kiểm duyệt y khoa, Liên hệ, Sử dụng nội dung (hiện là bản nháp khung). Chưa duyệt thì **để nháp**; footer vẫn có liên kết tới các trang này nên cần xử lý trước ra mắt (đăng hoặc gỡ liên kết) | Chủ dự án | ☐ |
| 11 | Logo, favicon, ảnh chia sẻ màu navy: **đã chọn phương án B (02/12)**; còn phải đưa lên bản thử, đặt logo và ảnh chia sẻ mặc định trong Rank Math, và kiểm tra bằng công cụ xem trước chia sẻ | Chủ dự án + Claude | ☐ |
| 11b | **Kiểm tra thẻ canonical** khi site công khai (trên bản thử noindex chưa thấy canonical; địa chỉ chuẩn là điều kiện bắt buộc của nghiệm thu) | Claude | ☐ |
| 12 | Dọn dẹp: xóa `readme.html`, `assets-img.zip` ở thư mục gốc | Chủ dự án | ☐ |
| 13 | Ghi lại bản sao lưu cuối của **website GitHub Pages** (tag `pre-v2-2026-11-28` đã có hướng dẫn; tạo tag trước ngày ra mắt) | Claude | ☐ |

## Phần 2. Cài và cấu hình Rank Math

1. **Plugins → Add Plugin**, tìm **Rank Math SEO**, bấm **Install Now** rồi **Activate**.
2. Trình hướng dẫn (Setup Wizard): chọn chế độ **Easy** hoặc **Advanced** đều được.
   - Nếu hỏi **kết nối tài khoản Rank Math**, bấm **Skip now** (không bắt buộc).
   - **Loại website:** Blog hoặc Personal Blog.
   - **Import dữ liệu từ plugin khác:** bỏ qua (chưa có).
3. Mục **Modules** (Rank Math SEO → Dashboard): để **bật** `Sitemap`, `Redirections`, `404 Monitor`, `Schema`. **Tắt** `Analytics`, `Local SEO`, `WooCommerce`, `bbPress`, `AMP` và các module không dùng.
4. **Rank Math SEO → Sitemap Settings:** bật sitemap cho **Bài viết** và **Trang**; **tắt** sitemap cho Thẻ (Tags) và Media.
5. **Rank Math SEO → General Settings → Links:** **KHÔNG bật** “Strip Category Base”. Plugin Family Doctor Core đã xử lý việc này.
6. **Rank Math SEO → Titles & Meta → Posts:** loại Schema mặc định để **None** (website tự xuất MedicalWebPage và FAQPage; xuất thêm Article sẽ bị trùng).
7. **Rank Math SEO → Titles & Meta → Local SEO:** chọn **Person or Company = Company (Organization)**, tên `Family Doctor`. Logo để trống cho đến khi có logo navy được duyệt.
8. Báo Claude Code “đã cài Rank Math”. Mình sẽ kiểm tra từ bên ngoài:
   - tiêu đề và mô tả của 14 bài còn nguyên,
   - chỉ có một khai báo bài viết cho mỗi trang,
   - bản thử vẫn `noindex`.

## Phần 3. Ngày ra mắt (ước tính 1–2 giờ; chọn khung giờ ít người đọc)

> iNET đã trả lời (04/12) cách đổi tên miền chính và cài SSL: xem mục 3.2. **Vẫn chờ xác nhận:** vị trí máy chủ, tường lửa/giới hạn yêu cầu, vị trí lưu bản sao lưu.

### 3.1. Một ngày trước
1. Ở iNET, vào quản lý DNS của `bacsi115.com`. **Hạ TTL** của các bản ghi `@` và `www` xuống **300 giây** (5 phút). Việc này giúp đổi và quay lui nhanh.
2. Chụp màn hình toàn bộ bản ghi DNS hiện tại (lưu để khôi phục).
3. Gắn tag Git `pre-wordpress-launch` trên nhánh `main` của repo.
4. Sao lưu thủ công bản WordPress (OnePanel → Backup & Restore).

### 3.2. Trình tự ra mắt theo cách (a): dùng chung thư mục với staging (cập nhật 11/12/2026)

**Hiện trạng đã xác nhận (iNET, 11/12 22:58):** gói `wphosting_WPH_1` (IP `202.92.6.37`, PHP 8.5) có hai addon `bacsi115.com` và `staging.bacsi115.com`; **cả hai cùng trỏ thư mục `/home/vxyklorphosting/domains/staging.bacsi115.com`**. DNS chưa đổi; website thật vẫn ở GitHub Pages. Cách này **không cần đổi tên miền chính**, không cài lại WordPress, giữ nguyên dữ liệu.

**Địa chỉ site theo tên miền (đã làm, 11/12):** địa chỉ lưu trong CSDL là `https://staging.bacsi115.com`. `wp-config.php` bị OnePanel ẩn và iNET không hỗ trợ sửa, nên **không đụng `wp-config.php`**. Thay vào đó đã tạo mu-plugin `wp-content/mu-plugins/fd-dia-chi-ra-mat.php`: khi khách vào bằng `bacsi115.com`/`www` thì WordPress dùng `https://bacsi115.com`; vào bằng staging thì giữ địa chỉ cũ và có tiêu đề noindex. Đã kiểm tra staging vẫn 200, đăng nhập 200, có `X-Robots-Tag: noindex`.

**Cửa sổ:** thứ Hai **14/12/2026, sau 8h30**, trong giờ hỗ trợ iNET (1900 9250, T2–T6 8h00–17h30). Gọi hotline trước khi bắt đầu. Cần 1–2 giờ liền.

**Điều kiện bắt buộc trước khi bắt đầu:** tên miền `Đang hoạt động` (xong, iNET xác nhận đủ hồ sơ); bản sao lưu thủ công mới; 2FA bật lại và đăng nhập được; mật khẩu ứng dụng `Claude` đã thu hồi; ảnh DNS lưu (`DNS_TRUOC_RA_MAT.md`).

1. **Sao lưu** (OnePanel → Sao lưu và khôi phục → tạo bản thủ công). Không bấm “Khôi phục tất cả” trong cả quá trình.
2. Chắc chắn trang đăng nhập hiện tại vào được (`https://staging.bacsi115.com/wp-login.php`).
3. (Đã xong) Tệp `mu-plugins/fd-dia-chi-ra-mat.php` đã có; không cần sửa `wp-config.php`.
4. **DNS tại iNET (OneShield → Bản ghi DNS):** xóa 4 bản ghi A của `@` (185.199.108–111.153); thêm **1 bản ghi A `@` → `202.92.6.37`**, bảo vệ OneShield **Tắt**, TTL 5 phút. `www`: CNAME → `bacsi115.com` (bảo vệ Tắt). **Giữ nguyên** MX, SPF, DKIM, DMARC, TXT Google và `staging`.
5. **Cài SSL:** hosting → Cài đặt SSL → Let's Encrypt cho `bacsi115.com` (bật **Include WWW**); chờ “Đã cài đặt”. Chỉ cấp được khi DNS đã trỏ về hosting; dự phòng 15–60 phút có thể thấy cảnh báo chứng chỉ.
6. Kiểm tra `https://bacsi115.com` bằng mạng 4G, đăng nhập `https://bacsi115.com/wp-admin`, `http` → `https`, `www` → gốc.
7. Chạy `KIEM_TRA_SAU_RA_MAT.md` (Claude kiểm tra từ bên ngoài). Chỉ sau đó mới làm mục 3.5 (bỏ “Ngăn công cụ tìm kiếm”).
8. Sau khi ổn định: nhờ iNET mở dải IP OneShield trên máy chủ gốc, rồi bật bảo vệ cho `@`. Không bật sớm (nguy cơ lỗi 5xx).

> **Sau ra mắt `staging.bacsi115.com` vẫn vào được** (cùng một site, không chuyển hướng), luôn có noindex; không phải bản thử riêng, mọi chỉnh sửa ảnh hưởng cả hai. Muốn có bản thử thật: tạo site mới ở addon riêng + nhập lại bằng công cụ nhập.

**Quay lui nếu lỗi nghiêm trọng (5xx/404 > 15 phút):**
- (a) Xóa bản ghi A `@` mới, đặt lại 4 bản ghi A GitHub và CNAME `www` → `hxthai2025-blip.github.io` (xem `DNS_TRUOC_RA_MAT.md`). GitHub Pages vẫn nguyên.
- (b) wp-admin của staging luôn dùng được; muốn gỡ hẳn cách đặt địa chỉ theo tên miền thì xóa tệp `fd-dia-chi-ra-mat.php`.

### 3.2a. Các cách đã cân nhắc (iNET xác nhận 04/12 và 11/12)
| Cách | Mô tả | Kết luận |
|---|---|---|
| **(a) Dùng chung thư mục (đã làm bước chuẩn bị)** | Addon `bacsi115.com` trỏ cùng thư mục WordPress với staging | **Chọn.** Giữ dữ liệu, không đổi tên miền chính |
| Đổi tên miền chính | Đổi tên miền chính của gói sang `bacsi115.com` | Không dùng: ảnh hưởng cả gói |
| Cài WordPress mới ở `bacsi115.com` | Site trắng + nhập lại | Không dùng: công sức lớn, form cài đặt có công tắc “Ghi đè” nguy hiểm |

### 3.2b. Địa chỉ tuyệt đối còn gắn tên miền staging
Một số thiết lập lưu **địa chỉ đầy đủ** có tên miền cũ: logo và ảnh chia sẻ mặc định trong Rank Math (`…/wp-content/uploads/2026/12/logo-512.png`, `og-default.png`), các ảnh đã tải lên Thư viện Media. Sau khi đổi tên miền:
1. Rank Math → Titles & Meta → Local SEO: chọn lại logo và lưu. Global Meta: chọn lại ảnh OpenGraph mặc định và lưu.
2. Kiểm tra mã nguồn trang chủ và một bài: không còn chuỗi `staging.bacsi115.com`.
3. Nếu còn nhiều chỗ, dùng công cụ tìm và thay trong cơ sở dữ liệu (cần sao lưu trước và hỏi Claude Code cách làm an toàn).

### 3.5. Mở cho Google lập chỉ mục (làm sau cùng, khi mọi thứ đã ổn)
1. WordPress → **Cài đặt → Đọc**: **bỏ tích** “Ngăn công cụ tìm kiếm lập chỉ mục trang web này”.
2. Rank Math: kiểm tra bài và trang không còn `noindex` (mở một bài, xem mã nguồn, tìm `robots`).
3. Kiểm tra `https://bacsi115.com/robots.txt` có dòng `Sitemap:` và không chặn `/`.

### 3.5b. Xóa bộ nhớ đệm trước khi kiểm tra
Máy chủ iNET dùng bộ nhớ đệm LiteSpeed: trang vừa sửa có thể còn hiện bản cũ. Sau mỗi thay đổi lớn (đổi ngôn ngữ, bỏ chặn Google, đổi tên miền), xóa bộ nhớ đệm trong OnePanel (mục LiteSpeed/Cache → Purge). Khi kiểm tra từ bên ngoài, thêm `?v=số` sau địa chỉ để bỏ qua bộ nhớ đệm.

### 3.6. Kiểm tra sau ra mắt (bắt buộc)
Mở và kiểm tra:
- [ ] `https://bacsi115.com/`
- [ ] 14 bài ở `/kien-thuc-tieu-hoa/<tên-bài>/` (đúng địa chỉ cũ, không 404)
- [ ] `/kien-thuc-tieu-hoa/`, `/chinh-sach-bien-tap/`, `/chinh-sach-bao-mat/`, `/mien-tru-trach-nhiem/`
- [ ] `/ung-ho/` còn `noindex`
- [ ] `https://www.bacsi115.com/` chuyển về `https://bacsi115.com/`
- [ ] `http://…` chuyển sang `https://…`
- [ ] Hình ảnh hiện đủ, mã QR đúng
- [ ] Ô tìm kiếm, công cụ BMI và huyết áp chạy
- [ ] GA4: mở Realtime, thấy một lượt truy cập của bạn
- [ ] Gửi Claude Code “đã ra mắt” để mình kiểm tra tự động 19 địa chỉ, canonical, `robots`, sơ đồ trang

### 3.7. Search Console (sau khi ra mắt)
1. Thuộc tính **Tên miền** `bacsi115.com` (xác minh bằng bản ghi TXT tại iNET, giữ nguyên khi đổi hosting).
2. **Sitemaps:** gửi `https://bacsi115.com/sitemap_index.xml` (Rank Math). Xóa sitemap cũ `sitemap.xml` nếu Search Console báo lỗi (Rank Math có thể chuyển hướng `/sitemap.xml`; kiểm tra, nếu không thì thêm chuyển hướng 301 `sitemap.xml` → `sitemap_index.xml` trong Rank Math → Redirections).
3. **Kiểm tra URL** trang chủ và 3 bài quan trọng, bấm **Yêu cầu lập chỉ mục**.
4. Theo dõi báo cáo **Trang (Pages)** trong 2–4 tuần. Số trang bị loại phải là 0 với 19 địa chỉ cũ.

### 3.8. Dọn GitHub Pages (sau khi ổn định ít nhất 7 ngày)
1. **Không xóa** repo hay nhánh `main`. Chỉ gỡ tên miền riêng khỏi GitHub Pages (Settings → Pages → Custom domain) để tránh GitHub tranh chấp tên miền.
2. Xóa tệp `CNAME` khỏi nhánh chính **chỉ khi** đã gỡ tên miền ở bước trên.
3. Giữ repo làm bản lưu mã và lịch sử.

## Phần 4. Quay lui (nếu có sự cố nghiêm trọng)

**Dấu hiệu cần quay lui:** trang chủ hoặc các bài chính lỗi 5xx/404 kéo dài hơn 15 phút mà chưa sửa được, hoặc mất nội dung.

1. Tại iNET, **khôi phục bản ghi DNS** theo ảnh chụp ở bước 3.1: bốn bản ghi A về `185.199.108.153` … `185.199.111.153`; `www` CNAME về `hxthai2025-blip.github.io`.
2. Chờ 5–15 phút (TTL đã hạ). Website cũ trên GitHub Pages vẫn nguyên vẹn.
3. Nếu `https` báo lỗi: trong GitHub → Settings → Pages, kiểm tra tên miền riêng là `bacsi115.com` và bật **Enforce HTTPS**. Chứng chỉ có thể cần vài phút để cấp lại.
4. Báo Claude Code để cùng tìm nguyên nhân trước khi thử lại.

Không đổi DNS cho tên miền khi chưa có bản sao lưu DNS và bản sao lưu hosting.

## Phần 5. Câu hỏi nên hỏi iNET (gửi nguyên văn)

> 1. Máy chủ hosting của tôi đặt ở đâu (Việt Nam hay nước ngoài)?
> 2. Tôi đang chạy WordPress ở tên miền phụ `staging.bacsi115.com`. Cách nào đưa site này sang tên miền chính `bacsi115.com` (đổi tên miền của site, thêm tên miền mới trỏ cùng thư mục, hay nhân bản site)?
> 3. SSL miễn phí cho `bacsi115.com` có cấp được ngay sau khi tôi đổi DNS không, mất khoảng bao lâu?
> 4. Gói của tôi có giới hạn số yêu cầu mỗi phút hoặc tường lửa nào tự chặn khi có nhiều yêu cầu liên tiếp (tôi từng gặp lỗi 403, 404, 504 tạm thời) không? Có thể thêm danh sách cho phép không?
> 5. Sao lưu: tôi đã đặt Công việc Sao lưu hằng ngày, giữ 7–14 bản. Bản sao lưu nằm ngay trên hosting hay ở nơi khác? Nếu máy chủ hỏng thì bản sao lưu còn không?
