# Trạng thái dự án – bacsi115.com V2.0

**Cập nhật:** 29/11/2026
**Giai đoạn hiện tại:** Tuần 1 – Thiết kế và kiến trúc. **Chờ chủ dự án duyệt bản phác thảo và mua hosting.**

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

## Không làm (đúng quy tắc)

- Chưa sửa website thật. Chưa cài WordPress. Chưa mua dịch vụ nào.
- Không tự thêm học vị, chức danh hay tài liệu tham khảo.

## Đang bị chặn bởi

1. **Hosting WordPress:** chủ dự án chọn và mua theo yêu cầu ở mục 2 của `WORDPRESS_ARCHITECTURE.md`.
2. **Duyệt bản phác thảo** (bố cục, màu navy, 7 mục menu).
3. **GA4 Measurement ID.**
4. **Phiếu duyệt y khoa** đã điền (có thể gửi từng phần).
5. **Enforce HTTPS** trên GitHub Pages (vẫn cần cho đến ngày chuyển sang WordPress).

## Ghi chú kỹ thuật

- Môi trường Claude Code có PHP 8.3 và Composer, nhưng **chưa truy cập được wordpress.org**. Khi bắt đầu làm theme sẽ xin mở mạng tới `wordpress.org` và `downloads.wordpress.org`.
- Tài liệu nằm trong `_project/`, không xuất bản lên web.
