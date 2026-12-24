# 1. Phân tích yêu cầu

## Người dùng và mục tiêu

- **Người dùng đầu tiên là chính bạn:** người Việt, học từ số 0, học trên điện thoại là chính, muốn nói chuyện được với người bản xứ.
- **Về sau có thể bán:** nhiều người dùng, có gói trả phí, có giáo viên duyệt nội dung. Bản đầu chưa làm thanh toán, nhưng không chọn cách nào khiến sau này phải đập đi.
- **Thước đo thành công của bản đầu:** bạn học được mỗi ngày trên điện thoại kể cả khi mất mạng, và hết HSK 1 thì nói được các tình huống của HSK 1.

## Sáu điều phát hiện khi phân tích, có ảnh hưởng tới thiết kế

| # | Phát hiện | Hệ quả |
| --- | --- | --- |
| 1 | HSK 7–9 chỉ có trong chuẩn HSK 3.0. Đại cương mới (công bố tháng 11/2025) [thi toàn cầu lần đầu ngày 13/12/2026](https://x.com/HSKTestOfficial/status/2097633616931041329), chuẩn cũ dừng. | Xương sống giáo trình là **đại cương HSK 2025**: 11.000 từ, 7 bậc nội dung. Không trộn với số liệu HSK 2.0. |
| 2 | Giọng đọc của OpenAI (`tts-1`, `tts-1-hd`, `gpt-4o-mini-tts`) [ngừng ngày 6/1/2027](https://developers.openai.com/api/docs/deprecations). | Giọng đọc tiếng Trung dùng **Azure Speech**, tạo sẵn thành tệp. Mọi dịch vụ AI đi qua lớp trung gian để đổi được nhà cung cấp. |
| 3 | Chưa thấy nghiên cứu nào công bố độ chính xác khi máy chấm thanh điệu cho người Việt. | Chia năng lực giọng nói thành 5 mức. Chỉ nói "chấm thanh điệu" sau khi kiểm định đạt; cơ sở dữ liệu tự chặn nếu chưa có biên bản. |
| 4 | Trung Quốc [không công bố bảng quy đổi chính thức](https://hskstory.com/guides/what-is-hsk-30) giữa HSK 3.0 và B2–C1. | App ghi bậc HSK và danh sách "tôi có thể…", không gắn nhãn B2, C1 như một chứng nhận. |
| 5 | 11.000 từ tương ứng khoảng 529 bài. Viết bài thì nhanh, **duyệt cho đúng mới là việc lớn**: ước tính 119 giờ giáo viên cho Nhập môn tới HSK 4. | Làm nội dung theo lô, có bước kiểm tra tự động, có trạng thái "bản thử, chưa được giáo viên duyệt". |
| 6 | Học ngoại tuyến và AI kéo về hai phía. | Bài học, ôn tập, nghe, đọc, viết chữ chạy hoàn toàn trên máy. AI Tutor và chấm giọng nói cần mạng và nói rõ điều đó. |

Bản thân việc học hết bài cũng chưa đủ để đạt B2–C1. Các trang tham khảo dẫn số liệu của Viện Ngoại giao Mỹ: khoảng [2.200 giờ học trên lớp](https://quillbot.com/blog/frequently-asked-questions/how-long-does-it-take-to-learn-mandarin/) với người nói tiếng Anh. Người Việt có lợi thế từ Hán Việt, nhưng vẫn cần nói chuyện thật và đọc nhiều ngoài app.

## 16 mô-đun: khi nào coi là xong

Mã màn hình ở [06-man-hinh.md](06-man-hinh.md), API ở [05-api.md](05-api.md), bảng ở [03-co-so-du-lieu.md](03-co-so-du-lieu.md).

| # | Mô-đun | Xong khi | Màn hình | API chính | Bảng chính | Mốc |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Authentication | Đăng nhập bằng email và Google trên cả ba nền tảng, phiên sống qua lần mở sau, xuất và xóa được dữ liệu của mình. | S01, S71 | `GET /me`, `DELETE /me` | `profiles`, `user_devices` | 3 |
| 2 | Onboarding | Dưới 3 phút là vào bài đầu tiên; bỏ qua bước nào cũng được. | S02, S03 | `PUT /me/goal`, `POST /me/consents` | `learning_goals`, `user_consents`, `enrollments` | 4 |
| 3 | Learning Path | Luôn biết hôm nay học gì, đã tới đâu; học lại bài cũ bất cứ lúc nào. | S10, S11, S12 | `GET /content/manifest` | `courses`, `modules`, `units`, `lessons`, `lesson_progress` | 4 |
| 4 | Pronunciation | Nghe đủ bảng âm tiết với 4 thanh, luyện cặp dễ lẫn, thu và so với mẫu. | S14, S43 | `POST /speech/assess` | `audio_assets`, `pronunciation_assessments` | 4, 6 |
| 5 | Vocabulary | Tra bằng chữ Hán, pinyin không dấu hoặc tiếng Việt; mỗi từ có âm thanh và câu ví dụ; lưu từ để ôn. | S22, S23 | `GET /words/search` | `words`, `word_senses`, `saved_words` | 4 |
| 6 | Grammar | Mỗi điểm có công thức, giải thích, chỗ khác tiếng Việt, lỗi hay mắc, bài tập. | S24, S25 | `POST /tutor/explain` | `grammar_points`, `grammar_mistakes` | 4 |
| 7 | Listening | Nghe theo bậc, đổi tốc độ, nghe lại từng câu, chép chính tả, chấm được khi mất mạng. | S26, S27 | `POST /sync/push` | `passages`, `passage_progress` | 4 |
| 8 | Speaking | Nói theo mẫu, đóng vai, trả lời tự do; máy cho biết nghe ra chữ gì. | S13, S43 | `POST /speech/transcribe` | `speaking_tasks`, `speaking_attempts`, `speech_transcripts` | 6 |
| 9 | AI Tutor | Làm đủ 9 khả năng ở mục 4 của đề bài và qua bộ chấm chất lượng ở [07](07-kien-truc-ai.md#kiểm-định-chất-lượng). | S40, S41, S42 | `POST /tutor/sessions/{id}/turns` | `tutor_sessions`, `tutor_turns`, `ai_feedback` | 5 |
| 10 | Reading | Đọc truyện, bài báo theo bậc; chạm vào từ là thấy nghĩa; ẩn hiện pinyin. | S28, S29 | `POST /sync/push` | `passages`, `sentence_tokens` | 4 |
| 11 | Writing | Viết chữ theo đúng thứ tự nét; viết câu, đoạn và được sửa có giải thích. | S30, S31, S32 | `POST /writing/submissions` | `characters`, `writing_submissions` | 4, 5 |
| 12 | Assessment | Kiểm tra đầu vào, kiểm tra bài, chặng, bậc, thi thử theo giờ; đáp án đề thi không lộ xuống máy. | S03, S50, S51, S52 | `POST /assessments/{code}/attempts` | `assessments`, `assessment_attempts` | 7 |
| 13 | Analytics | Thấy thời gian học, từ đã nhớ, kỹ năng yếu, lỗi hay gặp; mỗi con số bấm vào biết tính từ đâu. | S60, S61, S62 | `GET /stats/errors` | `daily_activity`, `skill_mastery`, `learner_errors` | 8 |
| 14 | Spaced Repetition | Lịch ôn theo FSRS; hai máy ôn xen kẽ vẫn ra cùng một lịch. | S21 | `POST /sync/push` | `srs_cards`, `srs_reviews`, `srs_params` | 4 |
| 15 | Offline Learning | Bật chế độ máy bay vẫn học trọn bài đã tải, kể cả âm thanh và chấm bài. | S73 | `GET /content/manifest` | `content_releases`, `content_packs` | 4 |
| 16 | Cross-device Synchronization | Học trên điện thoại, mở máy tính thấy ngay; mất mạng nhiều ngày không mất lượt ôn nào. | mọi màn hình | `POST /sync/push`, `GET /sync/pull` | `learning_events`, `srs_reviews` | 4 |

## Yêu cầu chất lượng đo được

| Mặt | Mức phải đạt | Đo bằng |
| --- | --- | --- |
| Tốc độ | Bấm loa nghe tiếng trong 150 ms với âm đã tải. Chuyển màn hình dưới 300 ms trên điện thoại Android tầm trung. | Đo tự động ở Mốc 4 và 9 |
| AI Tutor | Chữ đầu tiên của câu trả lời hiện trong 2 giây với 9/10 lượt; lượt nói nghe tiếng đáp trong 4 giây với 9/10 lượt. | Nhật ký thời gian từng lượt |
| Ngoại tuyến | Không thao tác học nào báo lỗi khi mất mạng, trừ AI, chấm giọng nói và thi bậc. | Bộ thử tắt mạng |
| Đúng dữ liệu | Không mất, không đếm trùng lượt học khi hai máy đồng bộ. | Kiểm thử đồng thời, đã có bản đầu trong [`sql/test`](sql/test/20_concurrency.sh) |
| Nội dung | Bài "chính thức" có 100% mục được giáo viên duyệt đúng phiên bản. | Cơ sở dữ liệu tự chặn |
| Bảo mật | Không khóa bí mật nào trong mã phía máy người học; người này không đọc được dữ liệu người kia. | Quét gói phát hành; kiểm thử phân quyền |
| Dễ dùng | Chữ co giãn theo cỡ chữ hệ thống, đọc được bằng trình đọc màn hình, vùng chạm từ 44 điểm. | Kiểm thử tự động và thử tay |
| Trung thực | Không màn hình nào báo thành công khi dịch vụ AI lỗi. | Thử ngắt từng nhà cung cấp |

## Chưa làm ở bản đầu

Thanh toán và gói trả phí, bạn bè và bảng xếp hạng, lớp học cho giáo viên, chữ phồn thể, phương ngữ, gọi video với người thật. Thiết kế đã chừa chỗ: xem [mở rộng thành sản phẩm thương mại](02-kien-truc.md#mở-rộng-thành-sản-phẩm-thương-mại).

## Giả định đang dùng

Nếu một giả định sai, bạn chỉ cần nói lại, phần bị ảnh hưởng được ghi bên cạnh.

1. Bản đầu chỉ một người dùng thật, không thu tiền → dùng được gói miễn phí của Vercel và Supabase.
2. Bạn học khoảng 30–45 phút mỗi ngày → số thẻ mới mặc định là 12 mỗi ngày.
3. Giao diện chỉ có tiếng Việt → chưa dịch, nhưng mọi câu chữ nằm ở một chỗ.
4. Người dùng từ 16 tuổi → chưa làm quy trình xin phép cha mẹ.
