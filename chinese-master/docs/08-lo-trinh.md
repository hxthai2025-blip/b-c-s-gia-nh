# 8. Lộ trình

Đi đúng 10 mốc trong đề bài, lần lượt từng mốc. Hết một mốc thì có báo cáo và bạn xác nhận mới sang mốc sau. Nội dung bài học là một luồng riêng chạy song song từ Mốc 4.

| Mốc | Xong thì bạn có gì | Mình làm trong | Cần ở bạn |
| --- | --- | --- | --- |
| 1. Kiến trúc | Bộ khung chạy được trên web và điện thoại, có kiểm tra tự động | ~45 phút | Xác nhận tài liệu này; tạo kho mã riêng tư; nối kho với Vercel (miễn phí) |
| 2. Giao diện | Bấm thử được giao diện thật với một bài mẫu | ~1,5 giờ | Xem trên điện thoại và góp ý |
| 3. Cơ sở dữ liệu | Đăng nhập, xuất và xóa dữ liệu của mình | ~1 giờ | Tạo dự án Supabase miễn phí |
| 4. Học cốt lõi | **Học được hằng ngày**: Nhập môn và HSK 1, ôn tập, ngoại tuyến, đồng bộ | ~4 giờ | Tài khoản Azure để tạo giọng đọc; tìm giáo viên |
| 5. AI Tutor | Trò chuyện bằng chữ, được sửa lỗi, chấm bài viết | ~2 giờ | Khóa OpenAI có đặt trần chi; giáo viên xác nhận bộ câu chuẩn (~7 giờ) |
| 6. Giọng nói | Nói với AI, nghe đáp lại, xem phát âm | ~2 giờ | Thu khoảng 50 câu; tài khoản thử các bên chấm phát âm |
| 7. Kiểm tra | Kiểm tra đầu vào, kiểm tra chặng, thi thử | ~1 giờ | – |
| 8. Thống kê | Tiến độ, kỹ năng yếu, lỗi hay gặp | ~45 phút | – |
| 9. Kiểm thử | Bản ổn định | ~2 giờ | Dùng thật một tuần |
| 10. Phát hành | Có trên web chính thức và cửa hàng ứng dụng nếu muốn | ~1,5 giờ | Tài khoản Apple ($99/năm), Google Play ($25) |

Cột "Mình làm trong" là thời gian máy viết mã và chạy kiểm thử, ước từ lượng mã phải viết, có thể lệch nhiều. Cộng lại khoảng 16–17 giờ, chia ra nhiều phiên. Nó **chưa tính** thời gian chờ bạn xem, chờ giáo viên duyệt và chờ cửa hàng ứng dụng.

Muốn dùng sớm trên iPhone mà chưa có tài khoản Apple: cài bản web lên màn hình chính từ Mốc 4. Android thì cài thẳng tệp ứng dụng.

**Quyền truy cập.** Môi trường mình làm việc chỉ mở được một số địa chỉ mạng. Tới mốc cần dịch vụ nào, mình xin đúng địa chỉ đó bằng một thẻ để bạn bấm đồng ý: Supabase ở Mốc 3; Azure và trang đại cương HSK gốc ở Mốc 4; OpenAI ở Mốc 5; Expo ở Mốc 10. Khóa bí mật nhập vào ô bảo mật trên thẻ hoặc trong cài đặt của Vercel, **không dán vào khung chat, không ghi vào kho mã**.

## Chi tiết từng mốc

### Mốc 1. Kiến trúc

- **Làm:** kho mã theo [04](04-cau-truc-thu-muc.md), web và mobile cùng gọi được `GET /health` và `GET /config` thật, định dạng lỗi chung, OpenAPI tự sinh, kiểm tra biến môi trường, kiểm tra tự động trên GitHub.
- **Kiểm thử:** kiểm kiểu, kiểm mã, luật phụ thuộc giữa các gói, quét khóa bí mật trong gói gửi xuống máy.
- **Cổng qua mốc:** dựng được từ máy trắng bằng một lệnh. Cố tình đặt một khóa giả vào web hoặc gọi sai lớp thì kiểm tra tự động phải báo đỏ. Mở được bản web trên địa chỉ Vercel thật, hoặc đã chọn xong [lối đi khác](02-kien-truc.md#môi-trường-và-phát-hành) nếu Vercel chặn kho riêng tư.

### Mốc 2. Giao diện

- **Làm:** màu, chữ, khoảng cách; bộ thành phần dùng chung cho hai nền tảng; các màn hình chính chạy với bài mẫu và dữ liệu trên máy; đủ bốn trạng thái tải, trống, mất mạng, lỗi.
- **Kiểm thử:** ảnh chụp so sánh ở 3 cỡ màn hình, sáng và tối; trình kiểm tra tiếp cận; chữ phóng to 200%.
- **Cổng qua mốc:** bạn đã xem trên điện thoại. Không có nút nào bấm vào mà không làm gì; màn hình chưa có chức năng thật thì chưa có lối vào.

### Mốc 3. Cơ sở dữ liệu

- **Làm:** chuyển [`sql/`](sql/) thành migration của Supabase, đăng nhập email và Google trên cả ba nền tảng, S01, S71, các API tài khoản, việc nền, sao lưu hằng tuần.
- **Kiểm thử:** 70 phép kiểm tra hiện có chạy trên Supabase thật, thêm thử đăng nhập từ đầu đến cuối.
- **Cổng qua mốc:** đăng ký, dùng, xóa tài khoản thì không còn dòng nào. Phục hồi được từ bản sao lưu.

### Mốc 4. Học cốt lõi

Mốc lớn nhất, chia ba chặng, mỗi chặng có báo cáo riêng:

| Chặng | Làm | Cổng |
| --- | --- | --- |
| 4a. Bài học | Công cụ nội dung, giọng đọc, trình học bài đủ chín phần, các dạng bài tập, 37 bài đầu ở bản thử | Cả 37 bài qua kiểm tra tự động; bấm loa nghe trong 150 ms |
| 4b. Nhớ lâu | FSRS, học ngoại tuyến, tải về máy, đồng bộ | Học trọn một bài ở chế độ máy bay; hai máy ôn xen kẽ ra cùng một lịch |
| 4c. Kỹ năng | Từ vựng, ngữ pháp, nghe, đọc, viết chữ, phát âm mức 0, khu duyệt nội dung S80 | Đi hết luồng duyệt một bài trên web bằng tài khoản người duyệt |

### Mốc 5. AI Tutor

- **Làm:** cổng AI, trò chuyện bằng chữ, soát lỗi, giải thích, trí nhớ, bài tập riêng, chấm bài viết, ngân sách, S40–S42, S32, S72.
- **Kiểm thử:** bộ câu chuẩn ở [07](07-kien-truc-ai.md#kiểm-định-chất-lượng); ngắt nhà cung cấp giữa chừng; gửi dồn dập khi sắp hết ngân sách.
- **Cổng qua mốc:** đạt mọi ngưỡng kiểm định; chưa có giáo viên thì chỉ mở ở kênh thử, kèm nhãn "Bản thử". Không đường nào hiện nội dung giả khi AI lỗi.

### Mốc 6. Giọng nói

- **Làm trước tiên:** thử ghi âm PCM 16 kHz trên iPhone và Android thật; cho các ứng viên chấm phát âm chấm cùng một bộ ghi âm.
- **Làm:** nhận dạng, giọng đọc cho câu của AI, trò chuyện bằng giọng nói, đường cao độ, điểm tham khảo, S43.
- **Cổng qua mốc:** lượt nói nghe tiếng đáp trong 4 giây với 9/10 lượt. Mọi điểm chưa kiểm định đều có nhãn "Tham khảo". Nếu không ứng viên nào đáng tin, mốc vẫn xong với mức 0–2 và báo cáo nói rõ.

### Mốc 7. Kiểm tra

- **Làm:** kiểm tra đầu vào tự điều chỉnh, kiểm tra chặng, bậc, thi thử có giờ, S03, S50–S52. Đề tự soạn theo dạng của HSK 3.0, không chép đề có bản quyền.
- **Cổng qua mốc:** đáp án không xuất hiện trong bất kỳ dữ liệu nào gửi xuống máy; mất mạng giữa giờ thi không mất câu trả lời.

### Mốc 8. Thống kê

- **Làm:** S60–S62, S81; điểm từng kỹ năng kèm số lượt làm mà nó dựa vào.
- **Cổng qua mốc:** mọi con số tính lại bằng tay từ nhật ký ra cùng kết quả. Ít dữ liệu quá thì ghi "chưa đủ dữ liệu", không vẽ biểu đồ cho đẹp.

### Mốc 9. Kiểm thử

- **Làm:** chạy lại toàn bộ trên thiết bị thật, đo tốc độ trên Android tầm trung, rà bảo mật, thử mất mạng nhiều ngày, thử tải, thử phục hồi.
- **Cổng qua mốc:** không còn lỗi nghiêm trọng; một tuần dùng thật không mất dữ liệu.

### Mốc 10. Phát hành

- **Làm:** môi trường chính thức, tên miền, chính sách riêng tư, theo dõi lỗi, hồ sơ cửa hàng, tập quay lui.
- **Cổng qua mốc:** quay về bản trước được trong 5 phút. Tài khoản Google Play cá nhân mới phải [thử kín với ít nhất 12 người trong 14 ngày liền](https://support.google.com/googleplay/android-developer/answer/14151465) trước khi lên cửa hàng.

## Luồng nội dung

<!-- bang:lo -->
| Lô | Nội dung | Số bài | Soạn cùng lúc với | Giờ giáo viên duyệt (ước tính) |
| --- | --- | --: | --- | --: |
| A | Nhập môn và HSK 1 | 37 | Mốc 4 | 22 |
| B | HSK 2 và HSK 3 | 59 | Mốc 5–6 | 42 |
| C | HSK 4 | 63 | Mốc 7–8 | 55 |
| D | HSK 5 và HSK 6 | 170 | Sau Mốc 10 | 213 |
| E | HSK 7–9 | 200 | Sau lô D | 375 |
<!-- /bang -->

Mỗi lô: soạn → kiểm tra tự động → tạo giọng đọc → bản thử → giáo viên duyệt → chính thức. Bạn học được ngay từ bản thử. Trước lô A, duyệt thử 5 bài để đo thời gian thật rồi tính lại cả bảng này.

Việc soạn không phải điểm nghẽn: ước khoảng 3–4 giờ máy cho lô A–C (lô A đã tính trong Mốc 4), 12 giờ cho lô D–E. Điểm nghẽn là giờ giáo viên.

## Thế nào là "xong"

Một mốc chỉ xong khi: mã chạy trên cả web và mobile, kiểm thử qua hết, tài liệu cập nhật, cổng đạt, báo cáo đã gửi. **Lỗi nghiêm trọng** chặn việc sang mốc sau, gồm:

- mất hoặc sai dữ liệu học; lộ dữ liệu hay khóa bí mật;
- không học hết được một bài; app thoát đột ngột ở luồng chính;
- nội dung sai mà gắn nhãn chính thức; báo thành công khi thật ra đã lỗi;
- chi phí AI vượt trần.

### Mẫu báo cáo hoàn thành

```text
Mốc …: đã xong / chưa xong
Làm được gì (kèm cách tự thử):
Kiểm thử: lệnh đã chạy, kết quả, phần chưa thử được và vì sao
Cổng: từng điều kiện, đạt hay không, bằng chứng
Lỗi còn lại, mức độ:
Chi phí đã dùng:
Khác với tài liệu thiết kế ở đâu, vì sao:
Cần bạn quyết định:
```
