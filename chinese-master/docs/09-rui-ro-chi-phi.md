# 9. Rủi ro và chi phí

Các bảng tiền do [`tools/chi-phi.mjs`](tools/chi-phi.mjs) tính từ một bộ giả định ghi ngay đầu tệp. Đổi giả định rồi chạy lại là ra bảng mới. Giá tra ngày 24/12/2026, chưa gồm thuế.

## Chi phí hằng tháng

Giả định một ngày học: 12 lượt trò chuyện, 3 phút nói cho máy nhận dạng, 2 phút đánh giá phát âm, một bộ bài tập riêng, hai ngày một bài viết.

<!-- bang:ai-thang -->
| Một người học mỗi ngày (30 ngày) | Mô hình ngôn ngữ nhỏ | Mô hình ngôn ngữ vừa |
| --- | --: | --: |
| Trò chuyện, soát lỗi, tổng kết, bài tập, bài viết | $0,17 | $1,65 |
| Nhận dạng lời nói, 3 phút/ngày | $0,40 | $0,40 |
| Đánh giá phát âm, 2 phút/ngày | $1,00 | $1,00 |
| Giọng đọc câu trả lời, 300 chữ/ngày | $0,29 | $0,29 |
| **Cộng, theo giá niêm yết** | **$1,86** | **$3,34** |
| Cộng, khi nằm trong gói miễn phí giọng nói của Azure | $0,57 | $2,05 |
<!-- /bang -->

Đề nghị đặt **trần 10 USD mỗi tháng** cho bản cá nhân. Chạm trần thì app dừng AI, phần học còn lại vẫn chạy.

<!-- bang:quy-mo -->
| Mỗi tháng | Cá nhân (1 người, 30 ngày học) | 100 người (12 ngày học) | 1.000 người (12 ngày học) |
| --- | --: | --: | --: |
| AI, mô hình nhỏ | $1,86 | $75 | $745 |
| AI, mô hình vừa | $3,34 | $134 | $1.336 |
| Supabase | $0 (Free) | $25 (Pro) | $25 (Pro) |
| Vercel | $0 (Hobby, chỉ dùng cá nhân) | $20 (Pro) | $20 (Pro) |
| Apple Developer ($99/năm) | $0 nếu dùng bản web | $8,25 | $8,25 |
| **Cộng, mô hình nhỏ** | **$1,86** | **$128** | **$798** |
| **Cộng, mô hình vừa** | **$3,34** | **$187** | **$1.390** |
<!-- /bang -->

GitHub miễn phí: kho riêng tư có [2.000 phút kiểm tra tự động mỗi tháng](https://docs.github.com/en/billing/concepts/product-billing/github-actions), đủ cho một người làm.

Cột 100 và 1.000 người dùng giá niêm yết, mỗi người học 12 ngày mỗi tháng. Chưa gồm cổng gửi email, tên miền, hoa hồng cửa hàng ứng dụng, lương giáo viên. Từ cỡ này nên thương lượng giá giọng nói, vì nó lớn hơn tiền mô hình ngôn ngữ nhỏ.

### Theo lượt hay thời gian thực

<!-- bang:thoi-gian-thuc -->
| 10 phút hội thoại, mỗi bên nói một nửa | Chi phí | Học mỗi ngày, một tháng |
| --- | --: | --: |
| Từng lượt: nhận dạng → mô hình nhỏ → giọng đọc | $0,05 | $1,35 |
| Thời gian thực, loại nhỏ | $0,18 | $5,31 |
<!-- /bang -->

## Chi phí một lần

<!-- bang:am-thanh -->
| Tạo sẵn âm thanh (một giọng) | Nhập môn và HSK 1–4 | Toàn bộ |
| --- | --: | --: |
| Số câu | 6.544 | 30.464 |
| Ký tự tính tiền (chữ Hán × 2) | 139.280 | 1.038.200 |
| Chi phí giọng đọc ($16/1 triệu ký tự) | $2,23 | $17 |
| Nghe lại bằng nhận dạng để bắt lỗi đọc sai | $1,47 | $6,85 |
| Dung lượng | 106 MB | 500 MB |
<!-- /bang -->

| Khoản khác | Số tiền | Khi nào |
| --- | --: | --- |
| Google Play | $25 | Mốc 10, nếu lên cửa hàng |
| Apple Developer | $99 mỗi năm | Mốc 10, nếu lên App Store |
| Kiểm định thanh điệu | Chưa ước được | Khi muốn mở mức 4: cần 30 người nói và 2 giáo viên |

### Giáo viên duyệt nội dung

<!-- bang:duyet -->
| Giáo viên duyệt nội dung | Số bài | Giờ duyệt | Ví dụ với 200.000 đ/giờ |
| --- | --: | --: | --: |
| Nhập môn và HSK 1 | 37 | 22 | 4,3 triệu đ |
| Nhập môn và HSK 1–4 | 159 | 119 | 24 triệu đ |
| Toàn bộ | 529 | 706 | 141 triệu đ |
| Bộ câu chuẩn cho AI Tutor (Mốc 5) | – | 7 | 1,4 triệu đ |
<!-- /bang -->

Giờ duyệt bài = tổng phút học của các bài × 1,5. Bộ câu chuẩn gồm 200 câu, 40 hội thoại, 50 câu hỏi, tính 1–3 phút mỗi mục. Mức 200.000 đ/giờ chỉ là số ví dụ, chưa khảo giá. Với bản cá nhân, đây là khoản lớn nhất, hơn mọi chi phí máy móc. Cách giảm: duyệt thử 5 bài để có số thật; kiểm tra tự động bắt lỗi trước; chỉ duyệt bậc bạn sắp học tới.

## Rủi ro kỹ thuật và sản phẩm

| # | Rủi ro | Khả năng | Ảnh hưởng | Cách giảm | Biết sớm nhờ |
| --- | --- | --- | --- | --- | --- |
| 1 | Nội dung sai mà học theo | Vừa | Rất lớn | Nhãn bản thử, kiểm tra tự động, giáo viên duyệt đúng phiên bản, nút báo lỗi ở mọi câu | Tỉ lệ mục bị trả lại khi duyệt 5 bài đầu |
| 2 | Không tìm được giáo viên | Vừa | Lớn | Vẫn học bản thử; đối chiếu nhiều từ điển; ưu tiên duyệt bậc đang học | Trước Mốc 4 |
| 3 | AI sửa nhầm câu đúng | Vừa | Lớn | Hai lời gọi tách nhau, mã kiểm tra lại, ngưỡng 5%, nút báo sai | Bộ câu chuẩn ở Mốc 5 |
| 4 | Không bên nào chấm phát âm đủ tin | Cao | Vừa | Thiết kế 5 mức, dừng ở mức 2–3 mà app vẫn đủ dùng | Việc đầu tiên của Mốc 6 |
| 5 | Ghi âm PCM trên điện thoại | Vừa | Vừa | `expo-audio` [chưa có luồng PCM](https://expo.canny.io/feature-requests/p/expo-audio-add-real-time-pcm-buffer-streaming-support-for-microphone-recording). Thử `react-native-audio-api`; không được thì viết một mô-đun gốc nhỏ | Việc đầu tiên của Mốc 6 |
| 6 | Đồng bộ mất hoặc trùng dữ liệu | Thấp | Rất lớn | Nhật ký chỉ thêm, mã do máy sinh, thử hai máy cùng ghi | Kiểm thử tự động mỗi lần đổi mã |
| 7 | Nhà cung cấp đổi giá hoặc ngừng dịch vụ | Cao | Vừa | Lớp trung gian, có dự phòng đã kiểm định, âm thanh lưu thành tệp | Lịch ngừng dịch vụ bên dưới |
| 8 | Chi phí AI tăng đột biến | Thấp | Vừa | Giữ chỗ trước khi gọi, trần theo người và toàn hệ thống | Cảnh báo ở 50% và 80% |
| 9 | Phạm vi quá rộng, làm mãi không dùng được | Vừa | Lớn | Dùng được từ Mốc 4; cổng từng mốc; danh sách chưa làm ở [01](01-phan-tich-yeu-cau.md#chưa-làm-ở-bản-đầu) | Báo cáo từng mốc |
| 10 | Hai giao diện lệch nhau | Vừa | Vừa | Dùng chung hook và câu chữ, cùng kịch bản kiểm thử | Mốc 2 |
| 11 | Supabase Free [tạm dừng sau một tuần không dùng](https://supabase.com/pricing) | Thấp | Vừa | Học hằng ngày thì không dừng; dữ liệu học vẫn có trên máy | Việc nền kiểm tra mỗi ngày |
| 12 | Cửa hàng ứng dụng từ chối | Vừa | Vừa | Xóa tài khoản trong app, xin đồng ý trước khi gửi cho AI, đăng nhập Apple | Rà theo danh sách ở Mốc 10 |
| 13 | Vercel miễn phí không dựng bản cập nhật từ kho riêng tư | Vừa | Thấp | Ba lối đi khác ở [02](02-kien-truc.md#môi-trường-và-phát-hành) | Thử ngay ở Mốc 1 |

## Rủi ro pháp lý

Phần này dựa trên nguồn thứ cấp, không phải tư vấn luật. Dùng cá nhân thì ít vướng; **trước khi bán cần luật sư xem lại**.

| Việc | Điều đã biết | Cần làm |
| --- | --- | --- |
| Dữ liệu cá nhân | [Luật 91/2025/QH15](https://phapluat.gov.vn/legal-documents/179252) có hiệu lực từ 1/1/2026; chuyển dữ liệu ra nước ngoài cần [hồ sơ đánh giá tác động](https://justix.vn/bai-viet/doanh-nghiep-nao-phai-lap-ho-so-danh-gia-tac-dong-xu-ly-du-lieu-ca-nhan-2) | Máy chủ ở Singapore và AI ở nước ngoài đều là chuyển ra ngoài: hỏi luật sư trước khi có người dùng khác |
| Ghi âm giọng nói | Chưa rõ có bị coi là dữ liệu sinh trắc không | Mặc định không lưu; lưu thì hỏi riêng, tự xóa sau 30 ngày |
| Danh mục từ HSK | Dùng số liệu và danh sách từ, không chép bài thi hay sách | Tự viết mọi câu, bài đọc, đề thi |
| CC-CEDICT | [CC BY-SA](https://cc-cedict.org/wiki/): phải ghi nguồn, phần dẫn xuất phải cùng giấy phép | Chỉ để đối chiếu, không sao nghĩa vào sản phẩm |
| Dữ liệu nét chữ | Arphic Public License | Ghi nguồn, giữ kèm giấy phép |
| Tên "HSK" | Của đơn vị tổ chức thi | Ghi rõ app không liên kết với đơn vị này |

## Các mốc thời gian cần nhớ

| Ngày | Chuyện gì | Ảnh hưởng |
| --- | --- | --- |
| 6/1/2027 | OpenAI [ngừng các mô hình giọng đọc](https://developers.openai.com/api/docs/deprecations) | Đã chọn Azure thay thế |
| Đầu năm 2027, dự kiến | Expo SDK 59 [đang thử](https://expo.dev/changelog/sdk-59-beta), sắp ra bản chính thức | Nâng cấp giữa hai mốc, không nâng giữa chừng |
| Đầu năm 2027 | Supabase [ngừng khóa API kiểu cũ](https://supabase.com/docs/guides/getting-started/migrating-to-new-api-keys) | Dùng khóa kiểu mới ngay từ đầu |
| 26/2/2027 | OpenAI ngừng `whisper-1` | Dùng `gpt-transcribe` |

## Nguồn giá và độ chắc

| Khoản | Giá đã dùng | Nguồn | Độ chắc |
| --- | --- | --- | --- |
| OpenAI, mô hình nhỏ và vừa | $0,10/$0,50 và $1/$5 mỗi 1 triệu token vào/ra | [openai.com](https://developers.openai.com/api/docs/pricing) | Trang chính thức |
| Nhận dạng `gpt-transcribe` | $0,0045/phút | [openai.com](https://developers.openai.com/api/docs/pricing) | Trang chính thức |
| Giọng đọc Azure | $16 mỗi 1 triệu ký tự, chữ Hán tính 2; miễn phí 0,5 triệu mỗi tháng | [azure.com](https://azure.microsoft.com/en-us/pricing/details/speech/) | Các nguồn lệch nhau $15–16 |
| Đánh giá phát âm Azure | Khoảng $1/giờ; miễn phí 5 giờ nhận dạng mỗi tháng | Mức giá từ bên thứ ba; gói miễn phí từ [azure.com](https://azure.microsoft.com/en-us/pricing/details/speech/) | **Thấp**: chưa rõ giá đúng, chưa rõ 5 giờ miễn phí có gồm đánh giá phát âm. Kiểm lại khi mở tài khoản |
| Thời gian thực, loại nhỏ | $10 vào, $20 ra mỗi 1 triệu token âm thanh; 10 token/giây vào, 20 token/giây ra | [openai.com](https://developers.openai.com/api/docs/guides/realtime-costs) | Trang chính thức |
| Supabase, Vercel | $25 và $20 mỗi tháng | [supabase.com](https://supabase.com/pricing), [vercel.com](https://vercel.com/docs/plans/pro-plan) | Trang chính thức |
| Apple, Google | $99/năm, $25 một lần | [apple.com](https://developer.apple.com/programs/whats-included/), [google.com](https://support.google.com/googleplay/android-developer/answer/6112435) | Trang chính thức |

Mình đọc các trang này qua công cụ tìm kiếm chứ không mở trực tiếp được từ môi trường làm việc, nên trước khi trả tiền cho dịch vụ nào thì xem lại giá trên trang của họ.
