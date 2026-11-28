# Kiến trúc hiện tại – bacsi115.com

Ngày kiểm tra: 28/11/2026. Kiểm tra ở chế độ chỉ đọc: không sửa mã nguồn, không sửa dữ liệu trên trang thật.

## 1. Tóm tắt một dòng

Website **tĩnh** (chỉ có tệp HTML, CSS, JS, hình ảnh), **không có backend, không có CMS, không có cơ sở dữ liệu**. Trang được tạo sẵn bằng các script Python trong `_tools/`, rồi đưa lên **GitHub Pages** dưới tên miền bacsi115.com.

## 2. Trả lời 10 câu hỏi của Phase Zero

| # | Hạng mục | Hiện trạng | Bằng chứng |
|---|---|---|---|
| 1 | Frontend framework | **Không dùng framework.** HTML/CSS/JavaScript thuần. Trang chủ là một “ứng dụng một trang” tự viết, chuyển mục theo dấu `#`. | `index.html` (82 KB, ~36 KB JavaScript nội tuyến); không có `package.json` |
| 2 | Backend | **Không có.** Không có máy chủ ứng dụng, API hay xử lý phía máy chủ. | Repo chỉ có tệp tĩnh và script build |
| 3 | CMS và cơ sở dữ liệu | **Không có.** Nội dung nằm trong tệp Word (.docx), tệp Python và mảng JavaScript trong `index.html`. | `_tools/gerd/*.docx`, `_tools/tri_content.py`, `_tools/build_ro.py`, `index.html` |
| 4 | Hosting và triển khai | **GitHub Pages**, kiểu “Deploy from branch” (`main`, thư mục gốc), Jekyll mặc định của GitHub (không có `_config.yml`, không có `.nojekyll`, không có GitHub Actions). CDN Fastly của GitHub, `cache-control: max-age=600`. | Header `server: GitHub.com`, `via: 1.1 varnish`; không có thư mục `.github/` |
| 5 | Tên miền và DNS | Tên miền mua tại iNET. `bacsi115.com` có 4 bản ghi A trỏ về GitHub (185.199.108–111.153). `www.bacsi115.com` là CNAME tới `hxthai2025-blip.github.io`, được chuyển 301 về tên miền chính. **HTTP không bị chuyển sang HTTPS** (tùy chọn “Enforce HTTPS” đang tắt). | Tra DNS; `curl http://bacsi115.com/` trả về 200 |
| 6 | Cấu trúc URL | `/`, `/kien-thuc-tieu-hoa/` (trang tổng quan), `/kien-thuc-tieu-hoa/<slug>/` (14 bài), `/chinh-sach-bien-tap/`, `/chinh-sach-bao-mat/`, `/mien-tru-trach-nhiem/`, `/ung-ho/` (noindex), `404.html`. Các mục khác chỉ là view theo `#` trong trang chủ. | `URL_INVENTORY.csv` |
| 7 | Lưu bài viết và hình ảnh | Hình ảnh nằm trong `assets/img/<chuyên đề>/` (SVG tự vẽ, JPG/WebP từ Wikimedia Commons, infographic PNG/WebP). Bài viết là HTML được sinh ra rồi commit vào Git. | `assets/img/gerd`, `assets/img/tri`, `assets/img/ro-hau-mon` |
| 8 | SEO | Tự xây dựng (không có plugin): title, meta description, canonical, robots, Open Graph/Twitter, JSON-LD (WebSite, Organization, MedicalWebPage, BreadcrumbList, FAQPage), `sitemap.xml` (19 URL), `robots.txt`, favicon, trang 404. | `_tools/layout.py`, `_tools/build_*.py` |
| 9 | Analytics và Search Console | **Không có** Google Analytics, Tag Manager hay Microsoft Clarity. Repo không có thẻ hoặc tệp xác minh Search Console, nên khả năng chủ site đã xác minh bằng bản ghi DNS TXT (cần chủ site xác nhận). | Tìm `gtag`, `googletagmanager`, `clarity`, `google-site-verification`: không có kết quả |
| 10 | Hiệu năng và SEO kỹ thuật | Xem `AUDIT_REPORT.md`, mục 4–5. | Lighthouse, kiểm tra liên kết |

## 3. Sơ đồ luồng xuất bản hiện tại

```
Nguồn nội dung                       Script build (Python 3, chạy thủ công)          Kết quả (commit vào Git)
───────────────                      ───────────────────────────────────             ───────────────────────────
_tools/gerd/*.docx  ──pandoc──►  build_gerd.py ┐                                     kien-thuc-tieu-hoa/<slug>/index.html
_tools/tri_content.py ─────────► build_tri.py  ├─► layout.py (header, footer,   ──►  kien-thuc-tieu-hoa/index.html
_tools/build_ro.py (nội dung) ─► build_ro.py   │   ArticleLayout, SEO, JSON-LD)      chinh-sach-*/, mien-tru-*/, ung-ho/
                                 build_all.py  ┘                                     404.html, sitemap.xml
                                     │                                               index.html (chỉ 4 vùng đánh dấu)
                                     └─ chèn vào index.html các vùng HEAD/HEADER/HOME/FOOTER
                                        (phần còn lại của index.html viết tay: 8 view + dữ liệu bệnh JS)

git commit → nhánh claude/new-session-o0yuxf → Pull Request → squash-merge vào main
→ GitHub Pages tự đưa lên trong 1–2 phút
```

- Lệnh build: `python3 _tools/build_all.py`. Cần pandoc, BeautifulSoup (bs4) và Pillow.
- Đã kiểm chứng: clone repo sạch, chạy build, kết quả **trùng 100%** với tệp đã commit (0 tệp khác). Build tái lập được.
- Hiện chỉ có thể sửa hoặc thêm bài bằng cách sửa mã nguồn. Chủ site không tự làm được nếu không có lập trình viên hoặc Claude Code.

## 4. Thành phần dùng chung (đã có)

| Thành phần | Vị trí | Ghi chú |
|---|---|---|
| Design tokens (màu, chữ, bo góc, đổ bóng, dark mode) | `assets/style.css` (41 KB, một tệp) | Màu chủ đạo hiện tại: xanh ngọc `#087E83` |
| Phông Be Vietnam Pro tự host | `assets/fonts/` (12 tệp woff2, ~190 KB nếu tải hết) | Có bộ ký tự `vietnamese` |
| Bộ biểu tượng SVG | `assets/icons.svg` (43 biểu tượng) | |
| Header, menu, tìm kiếm, footer, breadcrumb | `_tools/layout.py` | Sinh vào mọi trang |
| ArticleLayout (thứ tự: breadcrumb → chuyên mục → H1 → tác giả → ngày → ảnh → tóm tắt → mục lục → nội dung → FAQ → tài liệu → bài liên quan → hộp tác giả → miễn trừ) | `layout.article_page()` | Khối “người duyệt chuyên môn” đã có sẵn nhưng đang tắt (`REVIEWER = None`) |
| Thẻ bài viết, thẻ chuyên khoa, thẻ triệu chứng, công cụ | `_tools/build_all.py` | |
| Công cụ: BMI, đọc huyết áp, nhật ký huyết áp (lưu `localStorage`), tra triệu chứng | JavaScript trong `index.html` | Không gửi dữ liệu đi đâu |

## 5. Kho nội dung

| Loại | Số lượng | Nơi lưu | Có URL riêng? |
|---|---|---|---|
| Bài chuyên đề GERD | 6 | `.docx` → HTML | Có |
| Bài chuyên đề Hậu môn – trực tràng (7 bài trĩ + rò hậu môn) | 8 | `tri_content.py`, `build_ro.py` | Có |
| Trang chính sách | 3 | `build_all.py` | Có |
| Trang tổng quan Kiến thức tiêu hóa, Ủng hộ, 404 | 3 | `build_all.py` | Có |
| Tóm tắt bệnh trong JavaScript (DISEASES 14 + CHRONIC 5) | 19, trong đó 3 có bài đầy đủ | `index.html` | **Không**, 16 mục chỉ có `#bai-<id>` |
| View trong trang chủ (Bệnh thường gặp, Triệu chứng, Phòng bệnh, Sức khỏe theo tuổi, Bệnh mạn tính, Dinh dưỡng, Hỏi bác sĩ) | 7 | `index.html` | **Không**, chỉ có `#<view>` |

## 6. Bên thứ ba

- Liên kết ra ngoài: `commons.wikimedia.org`, `creativecommons.org` (ghi nguồn ảnh), `www.nhs.uk` (tài liệu tham khảo), `zalo.me` (liên hệ).
- Không tải script, phông hay CSS từ bên thứ ba. Mọi tài nguyên đều tự host.
- Không có cookie và không có tracking.

## 7. Giới hạn của nền tảng hiện tại (GitHub Pages)

- **Không tạo được chuyển hướng 301 thật.** Chỉ dùng được meta refresh hoặc JavaScript. Đây là rủi ro lớn nếu muốn đổi URL (xem `MIGRATION_RISK_REPORT.md`).
- Không tự đặt được header HTTP: cache cố định 10 phút, không có HSTS, không tự thêm được CSP.
- Không có xử lý phía máy chủ: tìm kiếm phải chạy ở trình duyệt, biểu mẫu phải dùng dịch vụ ngoài (hiện chuyển sang Zalo).
- Giới hạn mềm của GitHub Pages: site tối đa 1 GB, băng thông khoảng 100 GB/tháng. Repo hiện khoảng 7 MB, còn rất xa giới hạn.
- Quản trị = tài khoản GitHub của chủ repo. Không có phân quyền vai trò (biên tập viên, người duyệt) ngoài quyền cộng tác viên trên GitHub.
