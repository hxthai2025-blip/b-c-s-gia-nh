# Trạng thái dự án – bacsi115.com V2.0

**Cập nhật:** 29/11/2026
**Giai đoạn hiện tại:** Tuần 2 – Theme và plugin WordPress đã làm xong và kiểm thử cục bộ. **Chờ chủ dự án cài lên bản thử (staging.bacsi115.com) và duyệt.**

## Nhật ký quyết định

| Ngày | # | Quyết định của chủ dự án | Hệ quả |
|---|---|---|---|
| 29/11/2026 | 1 | **Dùng WordPress** (không theo đề xuất giữ site tĩnh + Decap CMS) | Cần hosting trả phí. Có chuyển hướng 301 thật. Kế hoạch chi tiết trong `WORDPRESS_ARCHITECTURE.md`. |
| 29/11/2026 | 2 | **Màu xanh navy** theo spec (`#123D68`, `#2385B8`) | Hệ màu trong `DESIGN_SYSTEM.md`. Logo, favicon, ảnh OG phải làm lại. |
| 29/11/2026 | 3 | **Người duyệt chuyên môn: BS. Thái Hoàng**, Khoa Ngoại tổng hợp, Bệnh viện Nhân dân 115 | Cùng người với tác giả. Trang ghi “Tác giả và duyệt chuyên môn”. Ngày duyệt chỉ hiện khi bác sĩ xác nhận từng bài. |
| 29/11/2026 | 4 | **Bỏ qua** bổ sung hồ sơ tác giả (học vị, tiểu sử, ảnh) | Trang tác giả chỉ ghi thông tin đã có: họ tên, khoa, bệnh viện, danh sách bài. Không tự thêm thông tin. |
| 29/11/2026 | 5 | **Duyệt lại** 19 tóm tắt bệnh | Đã soạn `PHIEU_DUYET_NOI_DUNG_Y_KHOA.xlsx`. Trang bệnh lý riêng chỉ tạo cho mục đã duyệt. |
| 29/11/2026 | 6 | Search Console **chưa có dữ liệu đánh giá** | Không có số liệu nền để so sánh. Dùng thuộc tính Tên miền (DNS) để giữ nguyên khi đổi hosting. |
| 29/11/2026 | 7 | **Dùng GA4** | Cần Measurement ID (G-…). Đề xuất gắn sớm lên site hiện tại để có số liệu nền trước khi chuyển. |

## Đã hoàn thành

| Ngày | Việc | Kết quả | Kiểm chứng |
|---|---|---|---|
| 28/11 | Phase Zero (audit) | 5 tài liệu audit | Xem `CHANGELOG.md` |
| 29/11 | Kiến trúc WordPress | `WORDPRESS_ARCHITECTURE.md`: hosting, theme, plugin, mô hình nội dung, **bảng giữ nguyên 19 URL**, phân quyền, bảo mật, ra mắt và quay lui | Đối chiếu với `URL_INVENTORY.csv` |
| 29/11 | Sơ đồ website | `SITEMAP.md`: 7 mục menu theo spec, cây trang, thứ tự khối trang chủ và trang bài | |
| 29/11 | Hệ thiết kế navy | `DESIGN_SYSTEM.md`: token màu, **bảng tương phản WCAG đã tính**, cỡ chữ, thành phần | Tính tỉ lệ tương phản bằng công thức WCAG 2.1 |
| 29/11 | Bản phác thảo giao diện | `mockups/trang-chu.html`, `mockups/bai-viet.html` + ảnh chụp máy tính và điện thoại | Playwright: 0 lỗi JS, 0 tài nguyên lỗi, không tràn ngang ở 1280 px và 390 px |
| 29/11 | Phiếu duyệt y khoa | `PHIEU_DUYET_NOI_DUNG_Y_KHOA.xlsx` (và `.csv`): 165 dòng gồm 19 tóm tắt bệnh, lịch tầm soát, phòng bệnh, sức khỏe theo tuổi, lối sống, ngưỡng công cụ, 14 bài. 37 dòng có gợi ý cần đối chiếu. | Sinh tự động từ dữ liệu đang có trên site |
| 29/11 | Hosting + bản thử | Chủ dự án mua gói WordPress ở iNET; `staging.bacsi115.com` chạy WordPress 7.1.5, HTTPS, đã ngăn công cụ tìm kiếm (noindex xác nhận từ bên ngoài). Cần đặt lại đường dẫn tĩnh. | `curl` kiểm tra tiêu đề, robots, HSTS |
| 29/11 | **Plugin `family-doctor-core`** | Loại nội dung Bệnh lý, chuyên đề, triệu chứng; trường tóm tắt/FAQ/tài liệu/người duyệt/ngày duyệt; JSON-LD MedicalWebPage + FAQPage; GA4 an toàn (bỏ chuỗi truy vấn); URL không có `/category/`; thiết lập khi kích hoạt; **công cụ nhập 14 bài + 4 trang (mặc định bản nháp)**; chuyển hướng liên kết `#` cũ; làm cứng bảo mật nhẹ | Chạy thật trên WordPress 7.1.5 + SQLite |
| 29/11 | **Theme `familydoctor`** | Header 7 mục, trang chủ 11 khối, chuyên mục, chuyên đề, bài viết (thứ tự theo đặc tả), bệnh lý, triệu chứng, tìm kiếm có trạng thái rỗng, tác giả, công cụ BMI/huyết áp, trang ủng hộ, 404; navy; phông tự host; không jQuery | Playwright 15 mẫu trang × máy tính/điện thoại: 0 lỗi JS, 0 tràn ngang |
| 29/11 | Đóng gói | `_wordpress/dist/`: `family-doctor-core.zip` (51 KB), `familydoctor-theme.zip` (222 KB), `assets-img.zip` (2,9 MB) + `_wordpress/HUONG_DAN_CAI_DAT.md` | Cài sạch từ zip trên WordPress mới: kích hoạt, nhập, chạy lại không trùng |
| 29/11 | Đối chiếu 19 URL cũ | **19/19 trả 200** trên bản cài sạch; canonical đúng; số mục H2, FAQ, tài liệu tham khảo khớp bài cũ; 1 đoạn khác biệt có chủ đích (dòng vai trò “Bác sĩ phụ trách nội dung…”, không hiển thị nữa vì chưa có dữ liệu xác minh) | Script so sánh với HTML của site cũ |
| 29/11 | Lighthouse cục bộ (WordPress, không nén, không cache) | Trang chủ: Perf 94, A11y 100, BP 100; Bài: Perf 93, A11y 96 (sau đó đã chỉnh độ tương phản chữ phụ, **chưa đo lại**), BP 100; **SEO 63–66 là do bản thử đang noindex** (kỳ vọng). LCP 2,6–2,8 s: **chưa đạt ≤ 2,5 s** trong lab, cần cache và nén trên host thật | Lighthouse 12 |

## Không làm (đúng quy tắc)

- Chưa sửa website thật (bacsi115.com vẫn là GitHub Pages). Chưa đổi DNS gốc. Bản thử WordPress chưa được cài theme/plugin (chờ chủ dự án).
- Không tự thêm học vị, chức danh hay tài liệu tham khảo.

## Đang bị chặn bởi

1. **Cài theme và plugin lên bản thử** theo `_wordpress/HUONG_DAN_CAI_DAT.md`, rồi báo kết quả.
2. **Hỏi iNET:** backup giữ bao nhiêu ngày và tự khôi phục được không; máy chủ đặt ở đâu.
3. **GA4 Measurement ID.**
4. **Phiếu duyệt y khoa** đã điền (có thể gửi từng phần).
5. **Duyệt logo** màu navy (hiện là bản tạm) và nội dung các trang Giới thiệu, Đội ngũ chuyên môn, Quy trình biên tập, Liên hệ…
6. **Enforce HTTPS** trên GitHub Pages (vẫn cần cho đến ngày chuyển sang WordPress).

## Ghi chú kỹ thuật

- Môi trường Claude Code đã được mở mạng tới `wordpress.org`, `downloads.wordpress.org`, `api.wordpress.org` và `staging.bacsi115.com` để kiểm thử. WordPress thử chạy cục bộ bằng SQLite (chỉ để kiểm thử, **không phải** cấu hình của host).
- **Chưa kiểm thử với MySQL/MariaDB và LiteSpeed của iNET**, và chưa kiểm thử với plugin Rank Math (chỉ đã chuẩn bị khóa meta và bộ lọc). Cần kiểm tra trên bản thử thật.
- Tài liệu nằm trong `_project/`, không xuất bản lên web.
