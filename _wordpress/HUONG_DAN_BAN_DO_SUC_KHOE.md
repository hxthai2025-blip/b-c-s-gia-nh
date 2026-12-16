# Hướng dẫn cài plugin “Bản đồ sức khỏe” (fd-bodymap 1.0.0)

Plugin gồm 3 phần:

1. **Bản đồ sức khỏe trên trang chủ.** Có 7 nhóm chuyên đề, hình người vẽ theo từng cơ quan, đường nối, ô tìm nhanh và khung 115.
2. **Trang “Dấu hiệu nguy hiểm: khi nào cần gọi cấp cứu 115?”** tại `/dau-hieu-nguy-hiem/`. Trang được đăng ngay khi kích hoạt plugin, theo yêu cầu.
3. **Công cụ “Tra cứu theo triệu chứng”** tại `/cong-cu-suc-khoe/tra-cuu-theo-trieu-chung/`. Công cụ có 16 triệu chứng và 90 bệnh cảnh. Mỗi bệnh cảnh ghi mức độ cần đi khám. Nếu người dùng đánh dấu một dấu hiệu nguy hiểm, trang hiện cảnh báo gọi 115.

## Các tệp cần tải lên (trong `_wordpress/dist/`)

| Tệp | Cách cài |
|---|---|
| `familydoctor-theme.zip` (1.1.0) | Giao diện → Thêm mới → Tải lên → chọn **“Thay thế bản hiện tại bằng bản tải lên”** |
| `fd-bodymap.zip` | Plugin → Cài mới → Tải lên → Kích hoạt |

Theme 1.1.0 thay đổi hai điểm so với bản đang chạy:
- Thêm một “móc” để plugin thay khối hero bằng bản đồ.
- Sửa lỗi header ở màn hình khoảng 1180–1560 px. Lỗi cũ là logo đè lên “Trang chủ” và nút “Hỏi bác sĩ” bị xuống 3 dòng. Lỗi này đang có trên website thật.

## Thứ tự an toàn

**Lưu ý:** staging và website thật dùng chung một WordPress, nên làm ở staging cũng là làm trên website thật.

1. Sao lưu trước, bằng OnePanel hoặc UpdraftPlus.
2. Tải theme 1.1.0 lên và thay bản cũ. Trang chủ của khách **không đổi gì**, chỉ header được sửa.
3. Cài và kích hoạt plugin `fd-bodymap`. Khi đó:
   - Hai trang mới được đăng: Dấu hiệu nguy hiểm và Tra cứu theo triệu chứng.
   - Bản đồ trên trang chủ ở chế độ **“Chỉ quản trị viên xem thử”**. Bạn đăng nhập thì thấy bản đồ, khách vẫn thấy trang chủ cũ.
4. Mở trang chủ khi đang đăng nhập và kiểm tra trên máy tính lẫn điện thoại.
5. Khi đã ưng ý, vào **Cài đặt → Bản đồ sức khỏe**, chọn **“Bật cho mọi người”** rồi bấm Lưu.
6. Xóa bộ nhớ đệm LiteSpeed (LiteSpeed Cache → Purge All), nếu có dùng.

**Quay lại như cũ:** chọn “Tắt” trong Cài đặt → Bản đồ sức khỏe, hoặc vô hiệu hóa plugin. Hai trang đã tạo **không bị xóa**. Nếu muốn gỡ trang, bạn chuyển trang về Bản nháp.

## Dữ liệu trên bản đồ

- Mọi liên kết đều lấy từ nội dung **đã đăng**: chuyên mục, chuyên đề và bài viết. Plugin không tự tạo URL.
- Nhóm chưa có bài hiện “Đang biên soạn” và không có liên kết. Khi đăng bài vào chuyên mục tương ứng (`tim-mach`, `ho-hap`, `noi-tiet`, `than-kinh`, `co-xuong-khop`), nhóm tự chuyển sang hiển thị số bài và nút “Xem tất cả”.
- Nhóm Tiêu hóa – Gan mật tụy trỏ tới `/kien-thuc-tieu-hoa/`.
- Đã bỏ nhóm Ngoại khoa và bệnh thủy đậu, theo quyết định của bạn.
- Ô tìm nhanh tìm trên bài, chuyên mục, chuyên đề đã đăng và 16 mục của công cụ tra cứu. Nhấn Enter khi không chọn gợi ý thì chuyển sang trang tìm kiếm của WordPress.

## Nội dung y khoa: nguồn và cách sửa

- Trang Dấu hiệu nguy hiểm và công cụ tra cứu biên soạn theo các hướng dẫn NICE, bao gồm NG51, NG143, NG240, NG128, CG95, NG185, NG245, CG134, CG150, CG109, CG141, NG232, NG225, NG126, NG133, NG17, NG136, CG187, NG12 và các hướng dẫn khác. Ngày 16/12/2026 đã kiểm tra từng đường dẫn, đều mở được. Riêng mục sốt xuất huyết theo WHO (2009). Danh sách đầy đủ nằm cuối mỗi trang.
- Các trang **không ghi tên người duyệt hay ngày duyệt**, vì chưa có bác sĩ duyệt. Khi BS. Thái Hoàng đọc xong, có thể thêm dòng “Người duyệt” vào trang.
- **Sửa trang Dấu hiệu nguy hiểm:** sửa thẳng trong trình soạn thảo (Trang → Dấu hiệu nguy hiểm).
- **Sửa công cụ tra cứu:** sửa `_wordpress/plugins/fd-bodymap/_src/trieu_chung.py`, chạy `python3 _src/trieu_chung.py` để sinh lại `data/trieu-chung.json`, đóng gói lại rồi tải plugin lên.
