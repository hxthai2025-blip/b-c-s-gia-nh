# 3. Cơ sở dữ liệu

Bản thiết kế là mã SQL thật, chạy được, nằm trong [`sql/`](sql/):

| Tệp | Nội dung |
| --- | --- |
| [`01_base.sql`](sql/01_base.sql) | Kiểu dữ liệu, hồ sơ, quyền, đồng bộ, bật tắt tính năng, việc nền |
| [`02_content.sql`](sql/02_content.sql) | Giáo trình, từ, chữ, câu, ngữ pháp, âm thanh, bài tập, đề thi, duyệt và phát hành |
| [`03_learner.sql`](sql/03_learner.sql) | Cài đặt, mục tiêu, tiến độ, nhật ký học, ôn tập, bài thi, bài viết |
| [`04_ai_speech.sql`](sql/04_ai_speech.sql) | AI Tutor, giọng nói, phát âm, lỗi, trí nhớ, sổ chi phí |
| [`05_functions.sql`](sql/05_functions.sql) | Trigger và hàm: cổng duyệt, đồng bộ, tra từ, ngân sách |
| [`06_rls.sql`](sql/06_rls.sql) | Quyền truy cập từng bảng, từng cột, kho tệp |
| [`seed.sql`](sql/seed.sql) | Bậc học, nguồn, mã lỗi, trần chi phí, khung khóa học, một bài mẫu đủ chín phần |
| [`test/`](sql/test/) | Kiểm tra tự động |

**Đã chạy thật** trên PostgreSQL 16: 75 bảng, 137 khóa ngoại, 136 ràng buộc kiểm tra, 92 chính sách truy cập, 70 phép kiểm tra đều đạt. Chưa chạy trên Supabase thật (dùng PostgreSQL 17); việc đó thuộc Mốc 3.

## Đối chiếu với danh sách trong đề bài

| Đề bài | Bảng |
| --- | --- |
| Users | `profiles`, `user_settings`, `user_devices`, `user_consents`, `private.user_access` |
| Learning goals | `learning_goals`, `enrollments` |
| Courses, Levels, Modules, Units, Lessons | `courses`, `levels`, `modules`, `units`, `lessons` và 7 bảng con của bài học |
| Vocabulary | `words`, `word_senses`, `characters`, `word_characters`, `word_examples`, `sentences`, `sentence_tokens` |
| Grammar | `grammar_points`, `grammar_examples`, `grammar_mistakes` |
| Audio | `audio_assets` |
| Exercises | `exercises`, `exercise_keys`, `exercise_targets`, `exercise_attempts`, `generated_exercises` |
| Assessments | `assessments`, `assessment_items`, `assessment_attempts`, `assessment_answers` |
| User progress | `lesson_progress`, `passage_progress`, `skill_mastery`, `daily_activity` |
| SRS | `srs_cards`, `srs_reviews`, `srs_params` |
| Speaking sessions | `tutor_sessions`, `tutor_turns`, `speaking_attempts` |
| Pronunciation records | `speech_recordings`, `speech_transcripts`, `pronunciation_assessments`, `pronunciation_syllables`, `speech_validations` |
| AI feedback | `ai_feedback`, `learner_errors`, `learner_memory` |
| Learning history | `learning_events` |

## Sơ đồ nội dung

```mermaid
erDiagram
  courses ||--o{ modules : gồm
  levels ||--o{ modules : thuộc
  modules ||--o{ units : gồm
  units ||--o{ lessons : gồm
  lessons ||--o{ lesson_objectives : "1 mục tiêu"
  lessons ||--o{ lesson_words : "2 từ vựng"
  lessons ||--o{ lesson_sentences : "3 ví dụ"
  lessons ||--o{ lesson_grammar : "4 ngữ pháp"
  lessons ||--o{ lesson_passages : "5 hội thoại, bài nghe"
  lessons ||--o{ exercises : "6 bài tập"
  lessons ||--o{ speaking_tasks : "7 bài nói"
  lessons ||--o{ lesson_review_items : "8 ôn bài cũ"
  lessons ||--o{ assessments : "9 kiểm tra"
  lesson_words }o--|| words : ""
  lesson_sentences }o--|| sentences : ""
  words ||--o{ word_senses : nghĩa
  sentences ||--o{ sentence_tokens : "tách từ"
  words ||--o{ audio_assets : ""
  sentences ||--o{ audio_assets : ""
  exercises ||--|| exercise_keys : "đáp án"
```

## Sơ đồ người học và AI

```mermaid
erDiagram
  profiles ||--o{ learning_goals : ""
  profiles ||--o{ srs_cards : ""
  srs_cards ||--o{ srs_reviews : "nhật ký ôn"
  profiles ||--o{ learning_events : "nhật ký học"
  profiles ||--o{ lesson_progress : "tính từ nhật ký"
  profiles ||--o{ tutor_sessions : ""
  tutor_sessions ||--o{ tutor_turns : ""
  tutor_turns ||--o{ ai_feedback : ""
  ai_feedback ||--o{ learner_errors : ""
  profiles ||--o{ speaking_attempts : ""
  speaking_attempts ||--o| speech_recordings : "chỉ khi đồng ý lưu"
  speaking_attempts ||--o{ speech_transcripts : "nghe ra chữ gì"
  speaking_attempts ||--o{ pronunciation_assessments : "phát âm thế nào"
  pronunciation_assessments ||--o{ pronunciation_syllables : ""
  speech_validations |o--o{ pronunciation_assessments : "biên bản kiểm định"
```

## Toàn bộ bảng

**Nền.** `profiles` hồ sơ · `feature_flags` bật tắt tính năng · `private.user_access` vai trò, kênh nội dung, gói · `private.sync_state` bộ đếm đồng bộ · `private.jobs` việc nền làm lại được.

**Nội dung.**

| Bảng | Giữ gì |
| --- | --- |
| `content_sources` | Nguồn, giấy phép, có được dùng thương mại không |
| `levels` | 8 bậc: nhập môn, HSK 1–6, HSK 7–9, kèm số từ và số chữ |
| `courses`, `modules`, `units`, `lessons` | Khung giáo trình |
| `lesson_objectives`, `lesson_words`, `lesson_sentences`, `lesson_grammar`, `lesson_passages`, `speaking_tasks`, `lesson_review_items` | Các phần của một bài học |
| `characters` | Chữ: âm đọc, Hán Việt, số nét, bậc đọc, bậc viết |
| `words`, `word_senses`, `word_characters`, `word_examples` | Từ, nghĩa, chữ cấu thành, câu ví dụ |
| `sentences`, `sentence_tokens` | Câu, và từng từ trong câu kèm pinyin |
| `grammar_points`, `grammar_examples`, `grammar_mistakes` | Ngữ pháp, quy tắc biến điệu, lỗi người Việt hay mắc |
| `passages`, `passage_lines` | Hội thoại, truyện, bài báo, bài nghe |
| `audio_assets` | Tệp âm thanh; mỗi tệp thuộc đúng một từ, câu, bài hoặc âm tiết |
| `exercises`, `exercise_keys`, `exercise_targets` | Câu hỏi, đáp án để riêng, câu đó đo từ hay ngữ pháp nào |
| `tutor_scenarios`, `writing_prompts` | Tình huống cho AI Tutor, đề viết |
| `assessments`, `assessment_items` | Bài kiểm tra và câu hỏi của nó |
| `content_reviews`, `content_releases`, `content_packs` | Ai duyệt phiên bản nào, đợt phát hành, gói tải về |

**Người học.**

| Bảng | Giữ gì |
| --- | --- |
| `user_settings`, `user_devices`, `user_consents` | Cài đặt, thiết bị, nhật ký đồng ý |
| `learning_goals`, `enrollments` | Mục tiêu đang theo, vị trí trong khóa |
| `learning_events`, `exercise_attempts` | Nhật ký học và làm bài, chỉ thêm |
| `lesson_progress`, `passage_progress`, `daily_activity`, `skill_mastery` | Kết quả tính ra từ nhật ký |
| `saved_words` | Từ tự lưu |
| `srs_cards`, `srs_reviews`, `srs_params` | Thẻ ôn, từng lượt ôn, tham số riêng |
| `assessment_attempts`, `assessment_answers`, `writing_submissions` | Bài thi, bài viết |

**AI và giọng nói.**

| Bảng | Giữ gì |
| --- | --- |
| `tutor_sessions`, `tutor_turns` | Buổi trò chuyện, từng lượt |
| `speaking_attempts`, `speech_recordings`, `speech_transcripts` | Lượt nói, tệp ghi âm nếu cho lưu, chữ máy nghe được |
| `pronunciation_assessments`, `pronunciation_syllables`, `speech_validations` | Đánh giá phát âm, từng âm tiết, biên bản kiểm định |
| `ai_feedback`, `error_types`, `learner_errors` | Nhận xét, bảng mã lỗi, lỗi của từng người |
| `learner_memory`, `generated_exercises` | Điều Tutor nhớ, bài tập soạn riêng |
| `private.ai_limits`, `private.ai_usage`, `private.ai_requests` | Trần chi phí, đã dùng bao nhiêu, từng lần gọi |

## Những luật do cơ sở dữ liệu tự giữ

| Luật | Cách giữ |
| --- | --- |
| Bài học phải đủ chín phần, có âm thanh, có đáp án | `private.lesson_gaps` liệt kê phần thiếu; trigger không cho phát hành |
| Nội dung chính thức phải được người duyệt đúng phiên bản | Trigger `guard_release`; sửa nội dung đang phát hành buộc phải tăng phiên bản và duyệt lại |
| Không ghi được điểm thanh điệu khi mô hình chưa kiểm định | Khóa ngoại tới `speech_validations` theo đúng mô hình và phiên bản; bảng này chỉ nhận biên bản đạt ngưỡng |
| Đáp án đề thi không xuống máy | RLS chỉ mở bài tập loại luyện tập |
| Không vượt trần tiền AI, kể cả khi gọi dồn dập | `ai_reserve` khóa sổ trước khi gọi. Thử 20 lượt cùng lúc với trần 10 lượt: đúng 10 lượt qua |
| Kết quả AI giả không vào sổ | Nhà cung cấp tên `mock` bị ràng buộc từ chối |
| Ghi âm chỉ lưu khi có bản ghi đồng ý | Khóa ngoại bắt buộc tới `user_consents` |
| Gửi lại không sinh trùng | Mã do máy sinh làm khóa chính; mã thẻ ôn tính từ người học và từ, nên hai máy tạo ra cùng một mã |

## Ai được làm gì

| Nhóm bảng | Chưa đăng nhập | Người học | Người duyệt | Máy chủ |
| --- | --- | --- | --- | --- |
| Nội dung đã phát hành | – | đọc | đọc | ghi |
| Nội dung bản thử | – | đọc, nếu ở kênh thử | đọc | ghi |
| Bản nháp, câu hỏi đề thi | – | – | đọc | ghi |
| Duyệt nội dung | – | – | đọc, thêm | ghi |
| Cài đặt, mục tiêu, từ đã lưu | – | đọc, sửa của mình | như người học | ghi |
| Nhật ký học, lượt ôn | – | đọc, thêm của mình | như người học | ghi |
| Lịch ôn, tiến độ, điểm, kết quả AI | – | đọc của mình | như người học | ghi |
| Trí nhớ của Tutor, buổi trò chuyện | – | đọc, xóa của mình | như người học | ghi |
| Schema `private` | – | – | – | ghi |

Bảng và hàm thêm sau này mặc định đóng, phải mở quyền rõ ràng. Cách này cũng khớp với thay đổi của Supabase [từ 30/10/2026](https://github.com/orgs/supabase/discussions/45329): bảng mới không còn tự mở ra API.

## Tốc độ và dung lượng

Đo trên máy thử với 11.000 từ, 100.000 thẻ ôn, 400.000 lượt ôn ([`30_scale.sql`](sql/test/30_scale.sql)):

| Việc | Thời gian trong cơ sở dữ liệu |
| --- | --: |
| Lấy 50 thẻ đến hạn | 1 ms |
| Kéo 500 thay đổi | 8 ms |
| Đẩy 200 lượt ôn | 16 ms |
| Tra từ bằng pinyin, tiếng Việt hoặc chữ Hán | 13–15 ms |

Một thẻ ôn chiếm khoảng 474 byte, một lượt ôn 222 byte, kể cả chỉ mục. Người học rất chăm với 5.000 thẻ và 20.000 lượt ôn dùng khoảng 7 MB, nên gói Free 500 MB dư cho cá nhân.

## Thay đổi về sau

- Mỗi thay đổi là một tệp mới trong `supabase/migrations`, không sửa tệp đã chạy.
- Thêm trước, chuyển dữ liệu, rồi mới bỏ cũ ở bản sau, để app chưa cập nhật vẫn chạy.
- Trước khi chạy trên bản chính: dựng lại từ đầu, chạy bộ kiểm tra, xuất một bản sao lưu.
- Nội dung không bao giờ bị xóa, chỉ chuyển sang `retired`, vì tiến độ của người học còn trỏ tới nó.

## Tự chạy lại

Cần một PostgreSQL từ bản 15 trở lên, trống, dùng để thử:

```bash
PGHOST=localhost PGUSER=postgres bash chinese-master/docs/sql/test/run.sh
```

Lệnh này xóa và tạo lại cơ sở dữ liệu tên `cm_test`. Tệp `00_supabase_stub.sql` chỉ giả lập phần có sẵn của Supabase để thử, không chạy trên Supabase.
