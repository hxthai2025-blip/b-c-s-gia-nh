# Chinese Master

Ứng dụng học tiếng Trung cho người Việt, từ Pinyin tới HSK 7–9, trên iOS, Android và web.

**Trạng thái:** đã xong phần phân tích và thiết kế. Chưa viết mã ứng dụng. Đang chờ chủ dự án xác nhận để bắt đầu [Mốc 1](08-lo-trinh.md#mốc-1-kiến-trúc).

## Đọc gì trước

| Tài liệu | Trả lời câu hỏi |
| --- | --- |
| [00. Đề bài gốc](00-de-bai.md) | Yêu cầu nguyên văn là gì? |
| [01. Phân tích yêu cầu](01-phan-tich-yeu-cau.md) | Hiểu đề bài thế nào, 16 mô-đun khi nào coi là xong? |
| [02. Kiến trúc](02-kien-truc.md) | Các phần ghép với nhau ra sao, vì sao chọn vậy? |
| [03. Cơ sở dữ liệu](03-co-so-du-lieu.md) | Lưu gì, ai được đọc, luật nào không thể phá? |
| [04. Cấu trúc thư mục](04-cau-truc-thu-muc.md) | Mã nào nằm ở đâu? |
| [05. Danh sách API](05-api.md) | Máy người học gọi những gì? |
| [06. Danh sách màn hình](06-man-hinh.md) | App có những trang nào, dùng thế nào? |
| [07. Kiến trúc AI](07-kien-truc-ai.md) | AI Tutor và giọng nói hoạt động, được kiểm định ra sao? |
| [08. Lộ trình](08-lo-trinh.md) | Làm theo thứ tự nào, khi nào dùng được? |
| [09. Rủi ro và chi phí](09-rui-ro-chi-phi.md) | Tốn bao nhiêu, dễ hỏng ở đâu? |
| [10. Giáo trình](10-giao-trinh.md) | Dạy gì, theo thứ tự nào, ai duyệt? |

Ít thời gian thì đọc bảng quyết định dưới đây, rồi [08](08-lo-trinh.md) và [09](09-rui-ro-chi-phi.md).

## Tóm tắt thiết kế

- **Web Next.js, mobile Expo, chung mọi thứ trừ phần vẽ màn hình.** Bài học, ôn tập, nghe, đọc, viết chữ chạy từ kho trên máy nên học được khi mất mạng.
- **Supabase** giữ tài khoản, dữ liệu và tệp. **Vercel** chạy web và API. Khóa AI chỉ nằm ở máy chủ.
- **AI đi qua một cổng chung:** hội thoại, nhận dạng lời nói, đánh giá phát âm, giọng đọc là bốn dịch vụ tách rời, đổi nhà cung cấp mà không sửa app.
- **Giáo trình theo đại cương HSK 2025:** 529 bài, 11.000 từ. Bài chưa có giáo viên duyệt luôn mang nhãn "Bản thử".
- **Không tuyên bố quá sự thật:** chưa kiểm định thì không chấm thanh điệu. Luật này nằm trong cơ sở dữ liệu, không chỉ trong lời hứa.

## Cần chủ dự án quyết định

| # | Việc | Đề nghị | Cần trước |
| --- | --- | --- | --- |
| 1 | Duyệt kiến trúc và lộ trình | Làm theo bộ tài liệu này | Mốc 1 |
| 2 | Kho mã riêng | Tạo kho **riêng tư** tên `chinese-master`; thư mục này chuyển nguyên sang đó. Riêng tư vì giáo trình là phần giá trị nhất: mở công khai lúc nào cũng được, còn đã công khai thì không rút lại được | Mốc 1 |
| 3 | Trần chi phí AI mỗi tháng | 10 USD, chạm trần thì dừng | Mốc 5 |
| 4 | Người duyệt nội dung | Một giáo viên tiếng Trung, thử trước 5 bài | Mốc 4 |

Chưa có câu trả lời cho mục 3 và 4 vẫn bắt đầu Mốc 1 được.

## Đã kiểm chứng tới đâu

| Đã chạy thật | Mới là thiết kế |
| --- | --- |
| Toàn bộ SQL trên PostgreSQL 16: 70 phép kiểm tra về phân quyền, duyệt nội dung, ngân sách, đồng bộ, xóa tài khoản | Chạy trên Supabase thật |
| Hai máy ghi cùng lúc không mất dữ liệu; lịch ôn không phụ thuộc thứ tự gửi | Đồng bộ qua mạng thật trên điện thoại |
| Đếm và đối chiếu danh sách từ của đại cương; phân bổ đủ 300 từ HSK 1 vào 25 bài | Nội dung từng bài |
| Bảng chi phí tính lại được bằng công cụ | Chi phí thật khi dùng |
| | Chất lượng AI Tutor, độ tin của điểm phát âm |

Soát lại sau khi sửa tài liệu: `node tools/kiem-tra.mjs`. Sửa giả định chi phí trong `tools/chi-phi.mjs` rồi chạy `node tools/chi-phi.mjs --write`.
