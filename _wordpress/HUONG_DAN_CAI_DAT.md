# Hướng dẫn cài theme và plugin lên bản thử (staging.bacsi115.com)

Làm theo đúng thứ tự. Mỗi bước mất vài phút. Bạn **không cần gửi mật khẩu** cho ai.

**Các tệp cần có** (trong thư mục `_wordpress/dist/`, hoặc tải từ cuộc trò chuyện):

| Tệp | Dùng để |
|---|---|
| `family-doctor-core.zip` | Plugin: mô hình nội dung, thông tin duyệt chuyên môn, dữ liệu có cấu trúc, công cụ nhập bài |
| `familydoctor-theme.zip` | Giao diện màu xanh navy |
| `assets-img.zip` | Hình minh họa của các bài (thư mục `/assets/img/`) và mã QR ủng hộ. **Đã nằm sẵn trong plugin**, chỉ cần dùng khi cài thủ công |

## Bước 1. Cài plugin

1. Đăng nhập `https://staging.bacsi115.com/wp-admin`.
2. **Plugin → Cài mới → Tải plugin lên** → chọn `family-doctor-core.zip` → **Cài đặt**.
3. Bấm **Kích hoạt**.

Khi kích hoạt, plugin tự làm các việc sau (an toàn, không xóa nội dung của bạn):
- Đặt đường dẫn trang `/%category%/%postname%/` để giữ địa chỉ cũ.
- Đặt tên site Family Doctor, múi giờ Việt Nam, ngày dạng 29/11/2026.
- Tạo 8 chuyên mục (chuyên khoa) và 2 chuyên đề (GERD, Hậu môn – trực tràng).
- Xóa bài “Hello world!” và trang “Sample Page” mặc định.
- Tạo các trang cần có ở trạng thái **bản nháp** (Giới thiệu, Đội ngũ chuyên môn, Quy trình biên tập, Liên hệ…), chỉ có khung, không có nội dung y khoa.

## Bước 2. Cài giao diện

1. **Giao diện → Thêm mới → Tải giao diện lên** → chọn `familydoctor-theme.zip` → **Cài đặt**.
2. Bấm **Kích hoạt**.

## Bước 3. Cài hình minh họa

Các bài dùng hình ở địa chỉ `/assets/img/...` (giống website cũ). **Cách dễ nhất, không cần OnePanel:**

1. **Công cụ → Nhập bài Family Doctor**.
2. Ở **Bước 1. Hình minh họa**, bấm **Cài hình minh họa**. Plugin tự giải nén hình vào thư mục gốc của website.
3. Thấy dòng “✅ Hình minh họa đã có trên máy chủ” là xong.
4. Kiểm tra: mở `https://staging.bacsi115.com/assets/img/ro-hau-mon/ro-giai-phau-duong-ro.svg`. Thấy hình là đúng.

*Cách dự phòng:* nếu nút báo lỗi quyền ghi, dùng OnePanel → Quản lý tệp, tải `assets-img.zip` vào thư mục gốc của staging rồi bấm Giải nén.

## Bước 4. Điền hồ sơ của bạn

Chỉ điền thông tin có thật. Trường để trống sẽ không hiển thị trên website.

1. **Người dùng → Hồ sơ của bạn**.
2. **Tên hiển thị công khai:** `BS. Thái Hoàng`.
3. Kéo xuống phần **Hồ sơ chuyên môn (Family Doctor)**:
   - **Khoa / chuyên khoa:** `Khoa Ngoại tổng hợp`
   - **Nơi công tác:** `Bệnh viện Nhân dân 115`
   - **Chức danh / học vị:** để trống (theo quyết định bỏ qua của bạn).
4. Bấm **Cập nhật hồ sơ**.

## Bước 5. Cài đặt Family Doctor

1. **Cài đặt → Family Doctor**.
2. **Người duyệt chuyên môn mặc định:** chọn chính bạn.
3. **Số Zalo:** `0935498866`.
4. **Mã GA4:** để trống cho đến khi có mã (và chỉ nạp khi website công khai).
5. Bấm **Lưu thay đổi**.

## Bước 6. Nhập 14 bài và 4 trang

1. **Công cụ → Nhập bài Family Doctor**.
2. Vì bản thử đang ngăn Google, sẽ có ô **“Đăng ngay thay vì bản nháp”**. Tích ô này nếu bạn muốn xem giao diện ngay. Không tích thì bài được nhập thành **bản nháp** và bạn đăng từng bài sau.
3. Bấm **Nhập các bài**. Bảng kết quả hiện từng bài. Bấm lại lần nữa cũng không tạo trùng.

> Bài nhập vào **chưa có ngày duyệt chuyên môn**, nên mỗi bài hiện nhãn “Đang chờ duyệt chuyên môn”. Khi bạn đọc và đồng ý một bài, mở bài, kéo xuống hộp **Thông tin y khoa**, nhập **Ngày duyệt chuyên môn** rồi **Cập nhật**. Nhãn sẽ đổi thành “Duyệt chuyên môn ngày …”.

## Bước 7. Kiểm tra nhanh

Mở các địa chỉ sau trên điện thoại và máy tính:

- `https://staging.bacsi115.com/`
- `https://staging.bacsi115.com/kien-thuc-tieu-hoa/`
- `https://staging.bacsi115.com/kien-thuc-tieu-hoa/ro-hau-mon-mach-luon/`
- `https://staging.bacsi115.com/cong-cu-suc-khoe/`
- `https://staging.bacsi115.com/ung-ho/`

Chụp màn hình gửi Claude Code nếu có chỗ nào khác với bản phác thảo.

## Gặp sự cố?

| Hiện tượng | Cách xử lý |
|---|---|
| Bài mở ra trang 404 | **Cài đặt → Đường dẫn tĩnh**: không đổi gì, bấm **Lưu thay đổi** một lần để làm mới. |
| Không thấy hình trong bài | Làm lại Bước 3 và kiểm tra địa chỉ hình ở mục 4. |
| Tải plugin lên báo “tệp quá lớn” | Hai tệp .zip của plugin và giao diện rất nhỏ (dưới 250 KB). Nếu vẫn lỗi, tải qua OnePanel → Quản lý tệp vào `wp-content/plugins/` rồi giải nén. |
| Giao diện hiện cảnh báo “cần plugin Family Doctor Core” | Kích hoạt plugin ở Bước 1. |
| Không thấy mục Công cụ → Nhập bài Family Doctor | Kiểm tra bạn đăng nhập bằng tài khoản **Quản trị viên**. |

## Những việc chưa có trong bản này

- Plugin **Rank Math** (SEO, sơ đồ trang, chuyển hướng 301), sao lưu bổ sung, 2FA: sẽ cài sau khi bạn duyệt bản thử.
- **Logo, favicon và ảnh chia sẻ** đang là bản tạm màu navy. Cần bạn duyệt trước khi dùng chính thức.
- Trang **Giới thiệu, Đội ngũ chuyên môn, Quy trình biên tập, Chính sách kiểm duyệt y khoa, Liên hệ, Sử dụng nội dung**: chỉ là bản nháp có khung. Nội dung do chủ website cung cấp.
- Trang bệnh lý riêng (loại nội dung “Bệnh lý”) chỉ tạo khi nội dung đã được duyệt theo phiếu duyệt.
