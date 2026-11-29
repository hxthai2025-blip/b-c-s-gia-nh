# Hệ thiết kế – Family Doctor V2.0 “Modern Medical Editorial”

**Trạng thái:** đề xuất theo quyết định màu **xanh navy** (29/11/2026). Chờ duyệt bản phác thảo trong `_project/mockups/`.

## 1. Màu

### 1.1. Bảng màu (theo spec, mục 5.2)

| Token | Mã | Dùng cho |
|---|---|---|
| `--navy` (primary) | `#123D68` | Logo, tiêu đề, nút chính, menu đang chọn, chân trang |
| `--navy-700` | `#0D2E4F` | Nút chính khi rê chuột |
| `--blue` (medical blue) | `#2385B8` | **Chỉ dùng cho** biểu tượng, đường viền nhấn, chữ lớn từ 24 px |
| `--blue-text` | `#1B6F9A` | Liên kết và chữ nhấn cỡ nhỏ (bản đậm hơn của medical blue, đủ tương phản) |
| `--blue-50` (light blue) | `#E9F4F9` | Nền khối nhấn: tóm tắt, thẻ biểu tượng, nhãn chuyên mục |
| `--bg` | `#FFFFFF` | Nền trang |
| `--bg-soft` | `#F5F9FC` | Nền xen kẽ giữa các khối (dùng tiết chế) |
| `--text` | `#1F2937` | Chữ nội dung |
| `--muted` | `#5B6B80` (spec: `#64748B`) | Chữ phụ. Đã tối hơn một chút so với spec để đạt tương phản ≥ 4,5 cả trên nền nhạt |
| `--border` | `#E2E8F0` | Viền, đường kẻ |
| `--danger` / `--danger-50` | `#B42318` / `#FEF3F2` | Cấp cứu, dấu hiệu nguy hiểm (giữ nguyên từ hệ cũ) |
| `--warn` / `--warn-50` | `#B54708` / `#FFFAEB` | Lưu ý |

### 1.2. Kiểm tra độ tương phản (WCAG 2.1, tính bằng công thức chuẩn)

| Cặp màu | Tỉ lệ | Chữ thường (≥ 4,5) | Chữ lớn (≥ 3) |
|---|---|---|---|
| Navy `#123D68` trên trắng | 11,09 | Đạt | Đạt |
| Navy trên light blue `#E9F4F9` | 9,92 | Đạt | Đạt |
| Chữ `#1F2937` trên trắng | 14,68 | Đạt | Đạt |
| Muted `#64748B` trên trắng | 4,76 | Đạt | Đạt |
| Muted trên light blue | 4,25 | **Không đạt** | Đạt |
| Medical blue `#2385B8` trên trắng | 4,10 | **Không đạt** | Đạt |
| Chữ trắng trên medical blue | 4,10 | **Không đạt** | Đạt |
| `#1B6F9A` trên trắng | 5,55 | Đạt | Đạt |
| `#1B6F9A` trên light blue | 4,96 | Đạt | Đạt |
| Chữ trắng trên navy | 11,09 | Đạt | Đạt |

**Quy tắc rút ra:**
- Nút chính dùng nền navy, chữ trắng.
- Medical blue không dùng cho chữ nhỏ hay nền nút.
- Liên kết dùng `#1B6F9A`.
- Chữ phụ trên nền light blue dùng navy, không dùng muted.

## 2. Chữ

- **Phông:** Be Vietnam Pro (tự host, đã có bộ ký tự tiếng Việt). Phương án dự phòng: Inter.
- **Cỡ chữ:**

| Cấp | Máy tính | Điện thoại | Độ đậm | Line-height |
|---|---|---|---|---|
| H1 | 38 px | 30 px | 700 | 1,25 |
| H2 | 28 px | 24 px | 700 | 1,3 |
| H3 | 21 px | 19 px | 600 | 1,4 |
| Nội dung bài | 18 px | 17 px | 400 | 1,75 |
| Nội dung chung | 16 px | 16 px | 400 | 1,65 |
| Chữ phụ, chú thích | 14 px | 14 px | 400–500 | 1,5 |
| Nhãn (kicker, chuyên mục) | 13 px, chữ hoa, giãn chữ 0,06em | | 600 | |

- **Độ rộng dòng tối đa của bài:** 70 ký tự (khoảng 680 px).

## 3. Khoảng cách, bo góc, đổ bóng

- **Lưới 4 px:** 4, 8, 12, 16, 24, 32, 48, 64.
- **Lề hai bên trên điện thoại:** 16 px.
- **Khoảng cách giữa các khối trang chủ:** 48 px trên điện thoại, 72 px trên máy tính.
- **Bo góc:** 8 px (nút, ô nhập), 12 px (thẻ), 16 px (khối lớn).
- **Đổ bóng:** chỉ một mức nhẹ cho thẻ khi rê chuột. Phong cách biên tập ưu tiên đường kẻ hơn bóng.
- **Hiệu ứng:** tối đa 150 ms, không dùng hiệu ứng chuyển động trang trí. Tôn trọng `prefers-reduced-motion`.

## 4. Thành phần dùng chung (mục 5.4 của spec)

| Thành phần | Mô tả ngắn | Trạng thái cần có |
|---|---|---|
| Header | Logo, 7 mục menu, nút Tìm kiếm, nút Hỏi bác sĩ. Dải cấp cứu 115 phía trên. | Menu mở trên điện thoại, mục đang chọn, focus bàn phím |
| Navigation | Menu thả xuống trên máy tính, ngăn kéo trên điện thoại | |
| Search bar | Ô lớn ở trang chủ, ô gọn trên header | Trống, đang gõ, không có kết quả |
| Breadcrumb | Có dữ liệu BreadcrumbList | |
| Category card | Biểu tượng, tên chuyên khoa, số bài hoặc “Đang biên soạn” | Bình thường, rê chuột, tắt |
| Article card | Ảnh 16:9, nhãn chuyên mục, tiêu đề, tác giả, ngày cập nhật | |
| Featured article | Thẻ lớn, ảnh rộng | |
| Author profile | Ảnh hoặc biểu tượng, tên, chức danh đã xác minh, khoa, bệnh viện | |
| Medical reviewer profile | Như trên, kèm ngày duyệt. Gộp với tác giả khi là cùng người. | |
| Table of contents | Thu gọn trên điện thoại | |
| Article summary | Nền light blue, 3–5 ý | |
| Warning & emergency notice | 3 mức: thông tin (xanh), lưu ý (cam), cấp cứu (đỏ, có nút gọi 115) | |
| Reference list | Đánh số, có DOI hoặc liên kết | |
| Related articles | 3 thẻ | |
| Footer | Nền navy, chữ trắng | |
| Pagination | Số trang, trước/sau | |

## 5. Thương hiệu cần làm lại khi đổi sang navy

- Logo SVG và PNG 512 px, favicon (svg, ico, apple-touch-icon), ảnh OG mặc định 1200×630.
- Hình minh họa SVG hiện có dùng tông màu y khoa trung tính, **không bắt buộc vẽ lại**.
- Chủ dự án cần duyệt logo mới trước khi thay.
