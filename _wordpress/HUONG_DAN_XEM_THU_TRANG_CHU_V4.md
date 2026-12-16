# Xem thử trang chủ v4 trên staging (chưa bật cho khách)

> **Lưu ý 16/12/2026:** bản v4 chỉ nói về bụng và tiêu hóa, chưa đúng định hướng y học gia đình. Đừng cài gói v4. Bản v5 (định hướng y học gia đình) đang chờ bạn duyệt phác thảo trước khi làm lại theme.

**Cần biết trước:** `staging.bacsi115.com` và `bacsi115.com` dùng chung một bản WordPress và một cơ sở dữ liệu.
Nếu bấm **Kích hoạt** theme mới, trang chủ bacsi115.com đổi theo ngay. Vì vậy hướng dẫn này chỉ **cài và xem thử**, không kích hoạt.

Gói: `_wordpress/dist/familydoctor-v4-theme.zip` (253 KB). Đây là *giao diện con* của theme "Family Doctor":
- chỉ đổi **trang chủ** và đầu trang chủ; mọi trang khác vẫn chạy bằng theme gốc;
- cần theme "Family Doctor" và plugin "Family Doctor Core" đã cài (đang có sẵn);
- phông Newsreader được lưu sẵn trong gói, không gọi Google Fonts.

## Các bước (khoảng 5 phút)
1. Vào `https://staging.bacsi115.com/wp-admin` → **Giao diện → Giao diện → Thêm mới → Tải giao diện lên**.
2. Chọn `familydoctor-v4-theme.zip` → **Cài đặt ngay**.
3. **Không bấm "Kích hoạt".** Bấm **Quay lại trang Giao diện**.
4. Trong danh sách, tìm thẻ **Family Doctor – Trang chủ v4** → rê chuột → **Xem trước trực tiếp** (Live Preview).
5. Trong khung xem thử (chỉ bạn thấy, khách không thấy), kiểm tra bảng bên dưới. Chụp màn hình nếu thấy chỗ lạ.
6. Thoát xem thử bằng dấu **×** ở góc trên trái. Không bấm **Kích hoạt & Xuất bản**.

## Bảng kiểm tra
| Việc cần xem | Mong đợi |
|---|---|
| Đầu trang | Nền xanh đêm, logo trắng, nút đỏ "Cấp cứu 115" bấm gọi được trên điện thoại |
| Hình bụng | Vẽ ra một lần khi vào trang; "Hạ sườn phải" sáng sẵn |
| Chạm "Thượng vị" | Hiện 3 bài về trào ngược, mỗi bài có liên kết mở được |
| Chạm "Hố chậu phải" | Báo chưa có bài và nhắc gọi 115 |
| Ba chuyên đề | Có ảnh minh họa, số bài đúng với số bài đã đăng |
| Mục "Mới đăng" | Ngày hiển thị đúng với ngày đăng trong WordPress |
| Điện thoại | Không bị tràn ngang; bấm "Menu" mở được |
| Trang khác (ví dụ trang bài sỏi túi mật) | Giống hệt trước, vì vẫn dùng theme gốc |

## Mục "Những lúc không nên chờ" (dải đỏ 115)
Danh sách dấu hiệu cấp cứu **chưa được bác sĩ xác nhận**, nên theme chỉ hiện cho quản trị viên đã đăng nhập (có nhãn vàng). Khách không thấy.
Khi BS. Thái Hoàng đồng ý, thêm vào theme: `add_filter( 'fd4_show_urgent', '__return_true' );` (nhờ tôi làm).

## Quay lui
- Đang xem thử: chỉ cần thoát (×). Không có gì thay đổi với khách.
- Muốn gỡ: **Giao diện → Family Doctor – Trang chủ v4 → Xóa**. Theme gốc không bị ảnh hưởng.
- Nếu một ngày đã kích hoạt rồi muốn quay lại: **Giao diện → Family Doctor → Kích hoạt**.

## Trước khi bật thật (cho bacsi115.com)
- [ ] BS. Thái Hoàng xem bản xem thử và đồng ý.
- [ ] Danh sách dấu hiệu 115 được bác sĩ xác nhận (xem trên).
- [ ] Câu "Chưa có bài cho vùng này. Nếu bạn đau dữ dội hoặc đột ngột, hãy gọi 115…" được bác sĩ đồng ý.
- [ ] Chọn thời điểm ít người truy cập; tôi hướng dẫn từng bước và kiểm tra lại sau khi bật.
