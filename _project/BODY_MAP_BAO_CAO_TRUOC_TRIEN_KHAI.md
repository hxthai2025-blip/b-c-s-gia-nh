# Body Map – Báo cáo trước khi triển khai (16/12/2026)

Theo chỉ thị mục 14: đây là báo cáo 6 phần, **chưa triển khai gì**. Chờ bạn thống nhất các điểm ở mục 7.

> **Thiếu hình tham khảo.** Bản yêu cầu nói "hình ảnh thiết kế đính kèm", nhưng tôi chỉ nhận được phần chữ. Cần bạn gửi lại hình trước khi tôi dựng mockup. Phần 6 bên dưới là phác thảo bố cục từ chữ, chưa phải thiết kế cuối.

## 1. Kiến trúc hiện tại (đã đọc mã nguồn)
| Lớp | Hiện trạng |
|---|---|
| Nền tảng | WordPress trên iNET OnePanel. **staging.bacsi115.com và bacsi115.com dùng chung một bản WordPress và một CSDL.** Mọi theme/plugin cài ở staging cũng nằm trên production (chỉ khác việc đã kích hoạt hay chưa). |
| Theme | `familydoctor` (PHP, CSS thuần, JS thuần, không framework, phông Be Vietnam Pro tự lưu). Trang chủ ở `front-page.php`. |
| Plugin | `family-doctor-core`: loại nội dung `benh_ly` (có REST), taxonomy `chuyen_de` (series) và `trieu_chung`, trường meta `fdc_*` (tóm tắt, tham khảo, FAQ, người duyệt, ngày duyệt…), JSON-LD, trang tác giả `/bac-si/…`. |
| Chuyên mục (category) | 8: `kien-thuc-tieu-hoa`, `gan-mat-tuy`, `tim-mach`, `noi-tiet`, `ho-hap`, `than-kinh`, `co-xuong-khop`, `suc-khoe-gia-dinh`. |
| URL | `/%category%/%postname%/`. Phải giữ nguyên URL hiện có. |
| Tìm kiếm | Tìm kiếm mặc định của WordPress (`?s=`), **chưa có gợi ý tự động**. Có thông báo "chưa có bài" khi không thấy. |
| SEO | Rank Math (sitemap, canonical, robots) + JSON-LD do plugin tạo. |
| Hình người trên site | Chưa có. Bản "bản đồ bụng" tôi làm trước đó chỉ là phác thảo, chưa cài. |

## 2. Phương án tích hợp (đề xuất)
Nguyên tắc: **không đổi kiến trúc, không đổi URL, không tạo bài trùng, dữ liệu lấy từ WordPress, không viết cứng nội dung bệnh lý trong mã giao diện.**

1. **Tầng "nhóm chuyên đề" nằm trên các chuyên mục hiện có.** Taxonomy mới `nhom_chuyen_de` (không công khai, không có URL riêng), 8 mục. Mỗi mục có trường: biểu tượng, màu, thứ tự, trạng thái (đang biên soạn / đã có bài), đường dẫn đích (chỉ điền khi trang đích có thật), danh sách chuyên mục và chuyên đề con thuộc nhóm. Số bài **tính thực tế** từ bài đã đăng, không nhập tay.
2. **Ánh xạ tới dữ liệu có sẵn, không nhân bản:**
   - MedicalCategory → nhóm trên (taxonomy mới).
   - MedicalTopic → `chuyen_de` (GERD, Hậu môn – trực tràng…) và chuyên mục con.
   - Disease → loại nội dung `benh_ly` có sẵn. Thêm trường `icd10` để trống; **chỉ điền khi có nguồn xác minh**, trống thì không hiển thị. Tôi không tự điền mã ICD-10.
   - Article → bài viết (`post`) có sẵn, lấy tác giả và người duyệt từ trường `fdc_*`.
3. **Ngoại khoa** là nhóm xuyên suốt: dùng một nhãn riêng do **bác sĩ gán** cho từng bài, không gán theo vùng cơ thể. **Da liễu và bệnh lý khác** cũng gán theo nhãn.
4. **Giao diện:** hình người là một SVG nội tuyến; mỗi vùng có `id` riêng, là phần tử bấm được (có nút thật, bàn phím, đọc màn hình). Thẻ chuyên đề và vùng hình thể cùng điều khiển một trạng thái. Danh sách chuyên đề và bài viết vẫn có trong HTML (Google đọc được); phần tương tác chỉ là lớp nâng cao.
5. **Tìm kiếm nhanh:** điểm cuối REST `GET /wp-json/fdc/v1/search?q=` chỉ tìm bài và bệnh lý **đã đăng** (tên, chuyên đề, từ khóa, triệu chứng có gán trong dữ liệu). Có gợi ý tự động, trạng thái đang tải, thông báo không có kết quả. **Không suy luận bệnh từ triệu chứng.**
6. **Đóng gói tách riêng:** plugin mới `fd-bodymap` (không sửa gì trong plugin hiện có) và template trong theme con. Vì staging và production dùng chung, Body Map chỉ hiện ở một **trang nháp riêng** (`/ban-do-suc-khoe-xem-thu/`, cần đăng nhập quản trị mới thấy) cho tới khi nghiệm thu. Mã được cài nhưng khách không thấy gì.
7. **Vị trí hiển thị (cần bạn chọn, mục 7).**

## 3. Tệp cần sửa
| Tệp | Sửa gì |
|---|---|
| `_wordpress/themes/familydoctor/front-page.php` | Chèn Body Map vào trang chủ (chỉ khi bạn chọn đặt ở trang chủ). |
| `_wordpress/themes/familydoctor/functions.php` | Nạp CSS/JS của Body Map ở trang cần dùng. |
| `_wordpress/themes/familydoctor/assets/css/main.css` | Thêm màu xanh lá phụ trợ (`--ok` đã có #067647). |
| `_wordpress/build_zips.py`, `_wordpress/HUONG_DAN_CAI_DAT.md` | Đóng gói và hướng dẫn cài plugin mới. |
| `_project/SITEMAP.md`, `_project/CHANGELOG.md`, `_project/PROJECT_STATUS.md` | Ghi lại. |
Không sửa: URL, bài viết hiện có, cấu hình Rank Math, DNS, wp-config.

## 4. Tệp cần tạo
| Tệp | Mục đích |
|---|---|
| `_wordpress/plugins/fd-bodymap/fd-bodymap.php` | Khởi tạo module. |
| `…/includes/data.php` | Taxonomy `nhom_chuyen_de`, trường meta, bộ khởi tạo 8 nhóm (chỉ tên, biểu tượng, màu, thứ tự; không có nội dung y khoa). |
| `…/includes/rest.php` | `/fdc/v1/bodymap` (dữ liệu nhóm, chuyên đề, bệnh lý, số bài) và `/fdc/v1/search`. |
| `…/includes/render.php` | Mã HTML phía máy chủ (đọc được khi tắt JS) và dữ liệu có cấu trúc `ItemList`. |
| `…/assets/bodymap.svg.php` | Hình người SVG, vùng có `id` riêng. |
| `…/assets/bodymap.css`, `bodymap.js` | Giao diện, chuyển động nhẹ, tương tác, tìm kiếm. |
| `_project/mockups/bodymap/…` | Mockup desktop và mobile (sau khi có hình tham khảo). |

## 5. Ánh xạ 8 chuyên đề với nội dung hiện có (số liệu thật)
Chỉ tính bài **đã đăng** trên bacsi115.com.

| # | Nhóm chuyên đề | Bài đã đăng | Chuyên đề con có sẵn | Ghi chú |
|---|---|---|---|---|
| 1 | Tiêu hóa – Gan mật tụy | **15** (14 tiêu hóa + 1 sỏi túi mật) | GERD (6), Hậu môn – trực tràng (8), Sỏi mật (1) | Hai chuyên mục cũ `kien-thuc-tieu-hoa` và `gan-mat-tuy` gộp thành một nhóm trên Body Map; **URL hai chuyên mục giữ nguyên**. Đích bấm của nhóm: cần chọn (mục 7). |
| 2 | Tim mạch | 0 | – | Chờ duyệt: tóm tắt "Tăng huyết áp"; có công cụ "Đọc chỉ số huyết áp". |
| 3 | Hô hấp | 0 | – | Chờ duyệt: cúm, viêm họng, viêm mũi dị ứng, hen. |
| 4 | Nội tiết – Chuyển hóa | 0 | – | Chờ duyệt: đái tháo đường type 2, rối loạn mỡ máu (gút: bác sĩ quyết định xếp nhóm 4 hay 5). |
| 5 | Cơ xương khớp | 0 | – | Chờ duyệt: đau thắt lưng cấp, gút. |
| 6 | Ngoại khoa | Chưa gán | – | Ứng viên từ bài hiện có (**bác sĩ chọn**): sỏi túi mật, các bài trĩ và rò hậu môn, phẫu thuật chống trào ngược. Bài cắt túi mật nội soi đang là bản nháp. |
| 7 | Thần kinh | 0 | – | Chờ duyệt: đau đầu do căng thẳng. |
| 8 | Da liễu và bệnh lý khác | 0 | – | Chờ duyệt (nhóm "khác"): thủy đậu, tay chân miệng, sốt xuất huyết, đau mắt đỏ. Chưa có bài da liễu nào trong kế hoạch. |

Các tóm tắt "chờ duyệt" nằm trong kết quả rà soát của dự án (16 bệnh); theo quyết định đã có, **chỉ đăng sau khi BS. Thái Hoàng duyệt lại**.

**Đối chiếu danh sách "Bệnh lý phổ biến" ở mục 6 của yêu cầu:**
| Bệnh lý | Có bài thật? |
|---|---|
| GERD và trào ngược dạ dày | Có (6 bài) |
| Bệnh trĩ và rò hậu môn | Có (8 bài) |
| Sỏi túi mật | Có (1 bài) |
| Tăng huyết áp, Đái tháo đường | Chưa (chờ duyệt) |
| Thoát vị đĩa đệm, Viêm phổi, Viêm đại tràng | **Không có trong dữ liệu và kế hoạch hiện tại** |
Theo yêu cầu "không tạo URL giả", 5 mục chưa có bài sẽ không có liên kết: hoặc ẩn, hoặc hiện nhãn "Đang biên soạn" (bạn chọn).

**Hệ quả:** khi ra mắt, **chỉ 1 trong 8 nhóm có bài (nhóm 1)**. Bảy nhóm còn lại sẽ hiện "Đang biên soạn", không có đích bấm.

## 6. Thiết kế UI (phác thảo bố cục, chờ hình tham khảo)
**Desktop (≥1100 px)**
```
┌ Logo | Trang chủ | Tra cứu bệnh lý | Chuyên khoa | Kiến thức y khoa | Công cụ | [tìm kiếm] | Cấp cứu 115 ┐
│  BẢN ĐỒ SỨC KHỎE – TRA CỨU BỆNH LÝ THEO CHUYÊN ĐỀ                                                 │
│  Chọn chuyên đề để khám phá bệnh lý, triệu chứng, chẩn đoán, điều trị và cách phòng bệnh.          │
│ ┌ thẻ Tiêu hóa – Gan mật tụy ┐        ┌ thẻ Cơ xương khớp ┐        ┌ Tìm nhanh [______] ┐       │
│ ┌ thẻ Tim mạch ┐        (hình người       ┌ thẻ Ngoại khoa ┐        │ Chuyên đề phổ biến │       │
│ ┌ thẻ Hô hấp ┐          các vùng màu,     ┌ thẻ Thần kinh ┐         │ Bệnh lý thường gặp │       │
│ ┌ thẻ Nội tiết ┐        đường nối)        ┌ thẻ Da liễu và khác ┐   └────────────────────┘       │
│  [panel chi tiết dưới/bên: mô tả, chuyên đề con, bệnh lý nổi bật, bài liên quan, "Xem tất cả"]     │
│  Phòng bệnh | Sức khỏe theo tuổi | Bệnh mạn tính | Dinh dưỡng và lối sống                          │
│  ⚠ Dấu hiệu nguy hiểm: gọi 115.   Thông tin chỉ mang tính tham khảo, không thay thế bác sĩ.       │
```
**Mobile (≤700 px, một tay)**: logo + tiêu đề → ô tìm kiếm → hình người (gọn, vùng bấm lớn ≥44 px) → 8 thẻ chuyên đề dạng lưới 2 cột (có nhãn số bài hoặc "Đang biên soạn") → bệnh lý phổ biến (cuộn ngang) → nội dung sống khỏe → thanh 115 cố định dưới đáy. Không thu nhỏ bố cục desktop.

**Màu:** xanh navy thương hiệu + xanh lá phụ trợ (`#067647`), nền trắng và xanh nhạt, thẻ bo góc, chuyển động chỉ khi người dùng bấm (không hoạt cảnh tự chạy).

## 7. Cần bạn quyết định trước khi triển khai
1. **Gửi lại hình tham khảo** (không thấy hình đính kèm).
2. **Đặt Body Map ở đâu:** (a) thay phần đầu trang chủ, (b) một trang riêng `/ban-do-suc-khoe/` (URL mới, không trùng nội dung), hoặc (c) cả hai.
3. **Nhóm 1 bấm đi đâu:** `/kien-thuc-tieu-hoa/`? Hay tạo trang tổng hợp mới cho "Tiêu hóa – Gan mật tụy" (thêm một URL)? Nhóm chưa có bài thì không có đích bấm.
4. **Thanh trên cùng:** giữ 7 mục đã duyệt (Trang chủ, Tra cứu bệnh lý, Triệu chứng, Sức khỏe gia đình, Kiến thức y khoa, Công cụ, Về chúng tôi) hay đổi theo yêu cầu (có "Chuyên khoa" và "Dịch vụ")? Hiện **chưa có nội dung "Dịch vụ"**, nên đề xuất không thêm.
5. **Bác sĩ chọn bài nào thuộc Ngoại khoa** và xếp nhóm cho gút, thủy đậu…
6. **Mục "Bệnh lý phổ biến":** 5 mục chưa có bài thì ẩn hay hiện "Đang biên soạn"? (Đề xuất: hiện "Đang biên soạn" để thấy hướng phát triển, không liên kết.)
7. **Bản đồ bụng ở trang chủ v5 (đã gửi trước):** thay bằng Body Map này (đề xuất), vì yêu cầu mới nói rõ vùng màu "không biểu thị vị trí bệnh chính xác" và "không suy luận từ vị trí".
8. **Triển khai staging:** vì dùng chung với production, chỉ cài plugin và để **trang xem thử nháp**; chỉ bật cho khách sau khi nghiệm thu và bác sĩ duyệt nội dung hiển thị (câu cảnh báo, danh sách dấu hiệu 115).

## 8. Lộ trình sau khi thống nhất (theo 4 giai đoạn của yêu cầu)
1. Mockup desktop/mobile + hình người SVG có vùng bấm (gửi ảnh duyệt).
2. Tương tác 8 nhóm, panel chi tiết, trạng thái "Đang biên soạn".
3. Taxonomy/REST/tìm kiếm, dữ liệu từ WordPress, SEO (ItemList, breadcrumb, canonical, sitemap không thêm URL trùng).
4. Kiểm thử (responsive, bàn phím, tốc độ), gói cài đặt, hướng dẫn xem thử trên staging, bảng nghiệm thu.
