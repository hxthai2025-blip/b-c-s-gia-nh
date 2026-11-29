# Báo cáo kiểm tra (Audit) – bacsi115.com

**Phạm vi:** Phase Zero – Technical Discovery theo *Project Specification V2.0*
**Ngày:** 28/11/2026
**Chế độ:** chỉ đọc. Không sửa mã nguồn website, không sửa dữ liệu trên trang thật, không triển khai.
**Tài liệu kèm theo:** `CURRENT_ARCHITECTURE.md`, `URL_INVENTORY.csv`, `CONTENT_INVENTORY.csv`, `MIGRATION_RISK_REPORT.md`

---

## 1. Tóm tắt cho chủ dự án

1. **Nền tảng hiện tại là website tĩnh trên GitHub Pages**, không có WordPress, không có Next.js, không có CMS hay cơ sở dữ liệu. Chi phí hạ tầng hiện là 0 đồng (chỉ trả tiền tên miền).
2. **Website đang chạy ổn định.** 21 trang, 14 bài chuyên đề, 0 liên kết nội bộ hỏng (đã kiểm 2.017 liên kết). Lighthouse SEO 100/100 và Best Practices 100/100 trên cả 4 trang đã đo.
3. **Điểm yếu lớn nhất không nằm ở công nghệ mà ở quy trình:**
   - Chủ site **không tự thêm hoặc sửa bài được**. Mọi thay đổi đều phải sửa mã nguồn.
   - Chưa có **người duyệt chuyên môn** nào được ghi nhận cho bất kỳ bài nào.
   - Chưa có **công cụ thống kê** (GA4 hoặc Clarity).
4. **Lỗi kỹ thuật cần sửa sớm, rẻ, không rủi ro:**
   - Bật “Enforce HTTPS” trên GitHub. Hiện `http://bacsi115.com` vẫn mở được mà không chuyển sang `https`.
   - 16 bài bệnh lý ngắn và 7 mục chỉ nằm trong JavaScript (đường dẫn dạng `#...`), nên **Google không lập chỉ mục riêng được**.
   - Tiêu đề SEO của 12/14 bài dài hơn 60 ký tự.
5. **Khuyến nghị kiến trúc (chi tiết ở mục 7):** **giữ GitHub Pages và mã nguồn tĩnh hiện có**, không chuyển sang WordPress hay Next.js. Bổ sung ba thứ:
   - Nội dung bài viết chuyển sang tệp Markdown có trường thông tin (front matter).
   - Một **CMS dựa trên Git, mã nguồn mở, miễn phí** (đề xuất Decap CMS) để bác sĩ soạn bài trong trình duyệt, có bản nháp, xem trước và luồng duyệt.
   - **GitHub Actions** để tự build và đăng sau khi bài được duyệt.

   Phương án này giữ nguyên toàn bộ URL đang có, chi phí hạ tầng gần như bằng 0, rủi ro SEO thấp nhất.

> Không có thay đổi nào được thực hiện trên website. Mọi đề xuất dưới đây cần chủ dự án duyệt trước khi triển khai.

---

## 2. Hiện trạng công nghệ

Xem chi tiết trong `CURRENT_ARCHITECTURE.md`. Tóm tắt:

| Hạng mục | Hiện trạng |
|---|---|
| Frontend | HTML/CSS/JS thuần, không framework. Trang chủ là ứng dụng một trang tự viết (8 view theo `#`). |
| Backend, CMS, CSDL | Không có |
| Tạo trang | Script Python `_tools/build_all.py` (~1.550 dòng Python), cần pandoc, bs4, Pillow. Build tái lập được 100%. |
| Hosting | GitHub Pages (nhánh `main`), CDN Fastly, cache 10 phút |
| Tên miền | bacsi115.com (iNET). Bản ghi A trỏ về GitHub; `www` chuyển 301 về tên miền chính. |
| HTTPS | Có chứng chỉ. **Chưa bắt buộc HTTPS** (HTTP vẫn trả 200). |
| SEO | Tự xây: canonical, meta, OG, JSON-LD, sitemap, robots |
| Analytics | Không có |
| Search Console | Không có dấu xác minh trong mã. Có thể đã xác minh bằng DNS (cần chủ site xác nhận). |
| Bảo mật | Không có bí mật hay khóa API trong repo (đã quét). Không cookie, không thu thập dữ liệu cá nhân. |

---

## 3. Kiểm kê URL và nội dung

Chi tiết từng dòng: `URL_INVENTORY.csv` (49 dòng) và `CONTENT_INVENTORY.csv` (44 dòng).

| Nhóm | Số lượng | Lập chỉ mục được? |
|---|---|---|
| Trang chủ | 1 | Có |
| Trang tổng quan `/kien-thuc-tieu-hoa/` | 1 | Có |
| Bài chuyên đề `/kien-thuc-tieu-hoa/<slug>/` | 14 (GERD 6, Hậu môn – trực tràng 8) | Có, đều có trong sitemap |
| Trang chính sách | 3 | Có |
| `/ung-ho/` | 1 | Không (cố ý noindex) |
| 404 | 1 | Không (đúng) |
| View theo `#` trong trang chủ | 7 | **Không** |
| Tóm tắt bệnh chỉ có trong JavaScript (`#bai-<id>`) | 16 | **Không** |
| Biến thể URL (http, www, github.io, index.html, README.md) | 5 | Xem ghi chú trong CSV |

**Thông tin xuất bản của 14 bài:**
- Ngày đăng thật trên website: GERD 17/11/2026, trĩ 23/11/2026, rò hậu môn 28/11/2026.
- Tác giả hiển thị: BS. Thái Hoàng (Khoa Ngoại tổng hợp, Bệnh viện Nhân dân 115), theo thông tin chủ site cung cấp.
- Người duyệt chuyên môn: **chưa có ở bài nào**.
- Mỗi bài có 3–4 tài liệu tham khảo (lấy nguyên từ tài liệu chủ site cung cấp), 3–5 câu hỏi thường gặp và 1–6 hình.

**19 tóm tắt bệnh trong JavaScript:**
- Có từ phiên bản đầu (tệp `Family_Doctor.html`).
- **Không có tài liệu tham khảo, không ghi tác giả, không ghi ngày, không có người duyệt.** Ví dụ: lịch tầm soát, ngưỡng đường huyết, liều lượng muối. Đây là phần có rủi ro chính xác y khoa cao nhất trên site.

---

## 4. SEO kỹ thuật

### 4.1. Đạt

- Mỗi trang có `title`, `meta description`, `canonical` trùng đúng URL, `robots` index/follow (trừ `/ung-ho/` và 404).
- `sitemap.xml` hợp lệ (19 URL, có `lastmod`), `robots.txt` cho phép thu thập và khai báo sitemap.
- `www` → tên miền chính bằng 301. Thiếu dấu `/` cuối thì 301 sang URL có `/`. URL không tồn tại trả 404 đúng.
- JSON-LD hợp lệ cú pháp trên mọi trang (0 lỗi): WebSite, Organization, MedicalWebPage (có author Person, datePublished, dateModified), BreadcrumbList, FAQPage.
- Bài viết: đúng 1 thẻ H1, H2/H3 theo thứ tự, mục lục có neo, liên kết nội bộ giữa các bài trong chuyên đề (bài trước/sau, bài liên quan).
- Ảnh có `alt`, `width/height`, lazy-load. Có bản WebP cho JPG/PNG. Phông tự host, không gọi dịch vụ ngoài.
- `lang="vi"`, Open Graph và Twitter Card đầy đủ.

### 4.2. Vấn đề (xếp theo mức ưu tiên)

| # | Mức | Vấn đề | Ảnh hưởng | Đề xuất |
|---|---|---|---|---|
| S1 | **Cao** | HTTP không chuyển sang HTTPS (Enforce HTTPS đang tắt). Địa chỉ `github.io` chuyển về `http://bacsi115.com/`. | Trùng lặp http/https, cảnh báo “không an toàn”, kém tin cậy | Bật **Settings → Pages → Enforce HTTPS** (thao tác 1 phút, không đổi URL) |
| S2 | **Cao** | 16 bài bệnh lý ngắn và 7 mục (Bệnh thường gặp, Triệu chứng, Phòng bệnh…) chỉ tồn tại dưới dạng `#...` trong trang chủ | Google không lập chỉ mục riêng, mất cơ hội tìm kiếm | Tạo trang tĩnh riêng cho từng mục. Đây là URL **mới** nên không cần chuyển hướng 301, chỉ giữ liên kết `#` cũ dẫn sang URL mới. |
| S3 | Trung bình | Trang chủ có 8 thẻ H1 (mỗi view một H1) | Cấu trúc tiêu đề không chuẩn | Hết khi làm S2 |
| S4 | Trung bình | Tiêu đề SEO của 12/14 bài dài 61–79 ký tự (gồm cả đuôi “\| Family Doctor”) | Google cắt bớt tiêu đề | Rút gọn, bỏ hoặc làm ngắn đuôi thương hiệu trong bài |
| S5 | Trung bình | Mô tả của 7 bài trĩ chỉ dài 79–94 ký tự | Ít thông tin trên kết quả tìm kiếm | Viết lại dài 120–155 ký tự |
| S6 | Trung bình | Ô tìm kiếm chỉ tìm trong 19 tóm tắt bệnh, **không tìm trong 14 bài chuyên đề** (ví dụ “Barrett”, “PPI”, “Longo” không ra kết quả) | Trải nghiệm tìm kiếm kém, trái mục 6.4 của spec | Tạo chỉ mục tìm kiếm tĩnh (JSON) gồm toàn bộ bài |
| S7 | Thấp | `https://bacsi115.com/README.md` và `/index.html` truy cập được | Trùng lặp nhỏ (canonical đã xử lý) | Chuyển README khỏi gốc hoặc chấp nhận |
| S8 | Thấp | Google đã giới hạn kết quả FAQ dạng mở rộng cho phần lớn website từ 2023 | FAQPage gần như không tạo kết quả mở rộng | Giữ (vô hại, nội dung hiển thị thật) nhưng không kỳ vọng kết quả mở rộng |
| S9 | Thấp | Ảnh đại diện SVG không dùng được cho Google hay mạng xã hội, nên một số bài dùng ảnh OG mặc định | Chia sẻ kém hấp dẫn | Xuất PNG/JPG 1200×630 cho mỗi bài |

---

## 5. Hiệu năng và Core Web Vitals

**Cách đo:**
- Lighthouse 12, chế độ di động mô phỏng (giới hạn CPU và mạng mặc định).
- Chạy trên **máy chủ cục bộ** (`python -m http.server`), không nén gzip, không cache. Vì vậy các mục “text compression” và “cache TTL” bị báo lỗi do môi trường đo, không phải do GitHub Pages: GitHub có nén gzip (trang chủ 82 KB còn 24 KB khi nén).
- **Đây là số liệu phòng thí nghiệm (lab). Chưa có dữ liệu người dùng thật (field data)** vì site chưa có analytics và chưa đủ lượt truy cập để có trong CrUX.

| Trang | Performance | Accessibility | Best Practices | SEO | LCP | CLS | TBT | Dung lượng |
|---|---|---|---|---|---|---|---|---|
| Trang chủ | 91 | 96 | 100 | 100 | 2,9 s | 0,017 | 0 ms | 398 KiB |
| /kien-thuc-tieu-hoa/ | 94 | 100 | 100 | 100 | 2,9 s | 0 | 0 ms | 348 KiB |
| Bài rò hậu môn | 95 | 100 | 100 | 100 | 2,6 s | 0,003 | 0 ms | 529 KiB |
| Bài GERD 1 | 93 | 96 | 100 | 100 | 2,9 s | 0,005 | 0 ms | 315 KiB |

**So với mục tiêu của spec:**
- **LCP ≤ 2,5 s: CHƯA ĐẠT** trong lab (2,6–2,9 s). Phần tử LCP là đoạn chữ, bị chặn bởi `style.css` (41 KB) và `fonts.css`.
- **CLS ≤ 0,1: đạt.**
- **INP ≤ 200 ms:** không đo được trong lab. TBT = 0 ms cho thấy ít rủi ro.

**Đề xuất cải thiện:**
- Nhúng CSS quan trọng vào trang và tải phần còn lại sau.
- Rút gọn CSS (minify).
- Chỉ preload 1–2 tệp phông tiếng Việt cần cho màn hình đầu.
- Tạo ảnh nhiều kích cỡ (`srcset`). Infographic WebP 268 KB đang hiển thị ở khoảng 800 px nên dư khoảng 220 KB.

**Khả năng truy cập:** độ tương phản chưa đạt ở chữ nhỏ trên nền xanh bạc hà (nhãn `.kicker` trên trang chủ, liên kết trong khung chuyên đề ở thanh bên của bài GERD).

---

## 6. Nội dung y khoa và biên tập (so với mục 7 của spec)

| Yêu cầu | Hiện trạng | Đánh giá |
|---|---|---|
| Cấu trúc bài chuẩn | 14 bài có tóm tắt, mục lục, nội dung theo mục, FAQ, tài liệu tham khảo, hộp tác giả, miễn trừ | Đạt về khung |
| Trích dẫn nguồn | 3–4 tài liệu mỗi bài (ACG, ASCRS, AGA, NHS…), lấy từ tài liệu chủ site cung cấp. **Chưa ghi nguồn ngay cạnh từng nhận định lâm sàng quan trọng.** | Đạt một phần |
| Người duyệt y khoa | **Không có** | Không đạt. Cần chủ site chỉ định người duyệt có chuyên môn, cung cấp thông tin đã xác minh. |
| Quy trình Research → Draft → Review → SEO → Image → Publish | Chưa có quy trình được ghi lại. Bài được đăng khi chủ site nói “đăng”. | Không đạt |
| Trang hồ sơ tác giả và người duyệt | Chỉ có hộp tác giả cuối bài, chưa có trang riêng | Không đạt |
| 19 tóm tắt bệnh trong JavaScript | Không nguồn, không tác giả, không ngày | **Rủi ro cao nhất.** Cần duyệt lại hoặc viết lại theo chuẩn mới. |
| Ảnh | SVG tự vẽ (có ghi “Hình vẽ: Family Doctor”), ảnh Wikimedia (ghi tác giả và giấy phép CC), infographic do chủ site cung cấp | Đạt. Infographic nên được bác sĩ duyệt. |

**Thông tin chưa có, cần chủ site cung cấp (không được tự tạo):**
- Học hàm, học vị, chức danh, chứng chỉ hành nghề, tiểu sử của tác giả.
- Danh tính người duyệt.
- Ảnh chân dung thật.

---

## 7. Đề xuất kiến trúc

Spec yêu cầu chọn kiến trúc dựa trên audit. Site **không dùng WordPress hay Next.js**, nên phương án A và B nguyên văn không áp dụng. Dưới đây là ba hướng khả thi.

| Tiêu chí | **Đề xuất: Giữ site tĩnh + CMS Git (Decap CMS) + GitHub Actions** | Chuyển sang WordPress | Chuyển sang Next.js/Astro + headless CMS |
|---|---|---|---|
| Giữ URL hiện tại | Giữ 100% | Làm được, nhưng phải cấu hình permalink cho từng bài | Làm được |
| Chuyển hướng 301 thật | Không có (giới hạn GitHub Pages). Chỉ cần nếu đổi URL, mà phương án này không đổi URL. | Có | Có (tùy hosting) |
| Bác sĩ tự soạn bài trong trình duyệt | Có: trình soạn thảo, nháp, xem trước, tải ảnh, luồng “Nháp → Đang duyệt → Sẵn sàng” | Có, quen thuộc nhất | Có |
| Hẹn giờ đăng | Làm bằng GitHub Actions chạy hằng ngày + trường ngày đăng | Có sẵn | Tùy CMS |
| Phân quyền | Theo quyền trên GitHub (người viết đề xuất, người duyệt chấp thuận Pull Request) | Có sẵn (vai trò) | Tùy CMS |
| Chi phí hạ tầng/năm | ~0 đồng (GitHub Pages, Decap CMS mã nguồn mở, máy chủ đăng nhập miễn phí như Cloudflare Workers) | Có phí hosting, chứng chỉ, sao lưu, có thể có plugin trả phí | Thường có phí hosting/CMS khi vượt gói miễn phí |
| Bảo trì, bảo mật | Rất thấp: không có máy chủ để bị tấn công | Cao: cập nhật lõi, plugin, chống mã độc | Trung bình |
| Hiệu năng | Cao nhất (HTML tĩnh qua CDN) | Phụ thuộc hosting và cache | Cao |
| Sao lưu | Git là bản sao lưu đầy đủ, có lịch sử từng thay đổi | Phải tự cấu hình | Tùy |
| Rủi ro SEO khi chuyển | **Thấp nhất** (không đổi URL, không đổi máy chủ) | Trung bình–cao | Trung bình |
| Công sức trong ngân sách 10–20 triệu, 30 ngày | Phù hợp | Phù hợp nhưng tốn phí duy trì lâu dài | Rủi ro vượt thời gian |

**Khuyến nghị: phương án “giữ site tĩnh + Decap CMS”**, cụ thể:

1. **Chuẩn hóa nội dung:**
   - Mỗi bài là một tệp `content/bai-viet/<slug>.md`, đầu tệp ghi đủ trường thông tin của mục 7.4 trong spec: tiêu đề SEO, mô tả, slug, từ khóa, chuyên mục, tác giả, người duyệt, ngày đăng, ngày cập nhật, ảnh đại diện và alt, tài liệu tham khảo, bài liên quan, trạng thái.
   - Tác giả và người duyệt khai báo trong tệp dữ liệu riêng (`content/nhan-su/*.yml`) để dùng chung.
2. **Tái sử dụng bộ tạo trang Python hiện có** (`layout.py` đã có ArticleLayout, SEO, JSON-LD), chỉ đổi đầu vào từ docx/py sang Markdown. Không viết lại từ đầu.
3. **Decap CMS tại `/admin/`:** đăng nhập bằng GitHub, bật luồng duyệt (editorial workflow).
   - Bài mới tạo ra một nhánh hoặc Pull Request.
   - Người duyệt y khoa bấm duyệt, rồi bài mới được đưa lên.
   - Như vậy “không tự động đăng bài y khoa” được bảo đảm về kỹ thuật.
4. **GitHub Actions:** tự build khi `main` thay đổi và đưa lên Pages. Chạy hằng ngày để đăng các bài hẹn giờ. Kiểm tra liên kết hỏng, JSON-LD và sitemap trước mỗi lần đăng.
5. **Tạo trang tĩnh cho 16 bệnh và 7 mục đang nằm trong JavaScript**, theo quy ước URL mới của spec (`/benh-ly/<slug>/`, `/trieu-chung/...`, `/cong-cu-suc-khoe/bmi/`…).
   - Đây là URL **mới**, không thay URL đang có trong sitemap, nên không cần chuyển hướng 301.
   - Liên kết `#...` cũ được trang chủ chuyển tiếp bằng JavaScript.
   - **14 bài hiện có giữ nguyên địa chỉ `/kien-thuc-tieu-hoa/<slug>/`.**
6. **Nếu sau này thật sự cần chuyển hướng 301** (ví dụ đổi URL bài), đặt Cloudflare gói miễn phí trước GitHub Pages để dùng Redirect Rules. Chỉ làm khi có nhu cầu.

**Những điểm cần kiểm chứng bằng bản thử nghiệm (spike) ở tuần 1, trước khi cam kết:**
- Cách đăng nhập Decap CMS với GitHub: cần một dịch vụ OAuth nhỏ.
- Hoạt động của luồng duyệt.
- Trải nghiệm soạn bài tiếng Việt trên điện thoại.

Nếu bản thử nghiệm không đạt yêu cầu “dễ dùng cho bác sĩ”, phương án dự phòng là WordPress.

---

## 8. Khoảng cách so với spec V2.0

| Mục spec | Hiện có | Còn thiếu |
|---|---|---|
| 3.3 Quản lý nội dung | Không | CMS, nháp, xem trước, đăng hoặc gỡ, hẹn giờ, trường SEO, tác giả, người duyệt |
| 4 Menu chính (7 mục) | Trang chủ, Bệnh thường gặp, Triệu chứng, Chuyên đề, Sống khỏe, Hỏi bác sĩ | Sắp xếp lại theo spec: Tra cứu bệnh lý, Sức khỏe gia đình, Kiến thức y khoa, Công cụ, Về Family Doctor |
| 4 Trang phụ | Chính sách biên tập, Bảo mật, Miễn trừ | Giới thiệu, Đội ngũ chuyên môn, Quy trình biên tập, Chính sách kiểm duyệt y khoa, Tài liệu tham khảo, Liên hệ, Chính sách sử dụng nội dung |
| 4 Chuyên mục | Chỉ Tiêu hóa có bài đầy đủ | Gan mật tụy: 0 bài. Các chuyên mục khác chỉ có tóm tắt trong JS. **Không nên tạo trang chuyên mục rỗng** (thin content). |
| 5.2 Màu thương hiệu | Xanh ngọc `#087E83` (logo cũng màu này) | Spec đề xuất navy `#123D68` + medical blue `#2385B8`. **Cần chủ dự án quyết định** vì sẽ đổi cả logo và ảnh OG. |
| 5.3 Chữ | Be Vietnam Pro, body 17 px, line-height 1,8 | Đạt |
| 6.2 Trang chuyên mục | 1 trang tổng quan, chưa phân trang | Bài mới nhất, bài phổ biến (cần analytics), phân trang khi > 12 bài |
| 6.4 Trang tìm kiếm | Chỉ tìm trong 19 tóm tắt bệnh | Tìm trong toàn bộ bài, có trang kết quả riêng |
| 6.5 Trang tác giả và người duyệt | Không | Cần dữ liệu đã xác minh |
| 7.3 Duyệt y khoa | Không | Người duyệt và quy trình |
| 10 Analytics | Không | GA4, Search Console (đã có?), Clarity (cân nhắc) |
| 11 Sao lưu, phục hồi | Lịch sử Git | Quy trình sao lưu định kỳ (bản zip, repo dự phòng), thử khôi phục, bật 2FA tài khoản GitHub |
| 12 Tài liệu | Không | `QA_REPORT.md`, `DEPLOYMENT_GUIDE.md`, `BACKUP_AND_ROLLBACK.md` |

---

## 9. Kế hoạch triển khai theo giai đoạn (đề xuất, chờ duyệt)

| Tuần | Việc chính | Đầu ra | Cổng duyệt |
|---|---|---|---|
| 0 (ngay khi duyệt, 1 giờ) | Sửa nhanh không rủi ro: bật Enforce HTTPS (chủ site bấm trên GitHub), sửa độ tương phản, rút gọn tiêu đề và mô tả quá dài | Site an toàn hơn, URL không đổi | Chủ site duyệt danh sách thay đổi |
| 1 | Thử nghiệm Decap CMS trên một nhánh; thiết kế mô hình nội dung (front matter); `SITEMAP.md`, `DESIGN_SYSTEM.md`; wireframe trang chủ, chuyên mục, bài viết theo spec | Bản thử CMS chạy được, tài liệu thiết kế | **Duyệt kiến trúc và hướng thiết kế (màu, menu)** |
| 2 | Chuyển 14 bài sang Markdown (giữ nguyên nội dung, ngày, URL); bộ build đọc Markdown; GitHub Actions; trang tác giả, người duyệt (khi có dữ liệu); menu mới; trang chuyên mục | Bản staging (nhánh riêng, xem trước) | Duyệt giao diện máy tính và điện thoại |
| 3 | Tạo trang tĩnh cho 16 bệnh và 7 mục (sau khi nội dung được duyệt y khoa); tìm kiếm toàn site; GA4 và Search Console; tối ưu LCP (CSS quan trọng, ảnh `srcset`); kiểm tra liên kết tự động | So sánh URL trước và sau: không mất URL nào | Duyệt nội dung và URL |
| 4 | QA toàn bộ, đo Lighthouse lại, kiểm tra JSON-LD, sao lưu, kế hoạch quay lui, đưa lên khi được duyệt | `QA_REPORT.md`, `DEPLOYMENT_GUIDE.md`, `BACKUP_AND_ROLLBACK.md` | **Chủ site duyệt ra mắt** |

**Ngân sách:** với phương án đề xuất, chi phí hạ tầng gần như bằng 0. Ngân sách 10–20 triệu nên dành cho:
- **Duyệt chuyên môn** nội dung.
- Ảnh thật có bản quyền (chân dung bác sĩ, ảnh chuyên khoa).
- Thời gian biên tập.

Không cần mua plugin hay dịch vụ trả phí. Các con số trong spec chỉ là ước tính lập kế hoạch, chưa phải báo giá.

---

## 10. Quyết định cần chủ dự án đưa ra

> **Đã có quyết định ngày 29/11/2026:** chọn WordPress, màu xanh navy, người duyệt là BS. Thái Hoàng, dùng GA4… Xem nhật ký quyết định trong `PROJECT_STATUS.md` và kế hoạch mới trong `WORDPRESS_ARCHITECTURE.md`.

1. **Duyệt phương án kiến trúc** ở mục 7 (giữ site tĩnh + Decap CMS), hay muốn WordPress?
2. **Màu thương hiệu:** giữ xanh ngọc hiện tại hay đổi sang navy/medical blue như spec (đổi cả logo)?
3. **Người duyệt y khoa:** ai sẽ là người duyệt? Cần họ tên, chức danh, chuyên khoa, nơi công tác đã xác minh.
4. **Hồ sơ tác giả:** cung cấp chức danh, học vị, tiểu sử và ảnh chân dung (nếu muốn hiển thị) của BS. Thái Hoàng.
5. **19 tóm tắt bệnh trong JavaScript:** duyệt lại và giữ, viết lại theo chuẩn mới, hay tạm ẩn những mục chưa được duyệt?
6. **Search Console:** xác nhận đã xác minh theo cách nào (DNS hay URL prefix). Xuất báo cáo Hiệu suất hiện có trước khi thay đổi lớn.
7. **Analytics:** đồng ý dùng GA4? Có dùng Microsoft Clarity không? Clarity ghi lại phiên truy cập nên cần cân nhắc với một website sức khỏe; nếu dùng phải che toàn bộ ô nhập liệu.
8. **Bật Enforce HTTPS:** chủ site tự bấm trong GitHub → Settings → Pages (Claude Code không có quyền thay đổi cài đặt này).
