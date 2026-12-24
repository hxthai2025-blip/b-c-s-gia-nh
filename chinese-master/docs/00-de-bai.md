# Đề bài gốc

Nguyên văn đề bài của chủ dự án, chỉ xuống dòng lại cho dễ đọc. Mọi tài liệu khác phải khớp với tệp này; khi đổi yêu cầu thì sửa ở đây trước.

> **MASTER PROJECT BRIEF – CHINESE MASTER**
>
> Bạn là Senior Product Architect, Senior Full-stack Engineer, AI Engineer và chuyên gia thiết kế ứng dụng giáo dục ngôn ngữ.
>
> Nhiệm vụ: Xây dựng ứng dụng CHINESE MASTER – hệ thống học tiếng Trung cá nhân từ người mới bắt đầu đến giao tiếp thành thạo.

## 1. Product vision

Xây dựng một ứng dụng học tiếng Trung dành cho người Việt, sử dụng tiếng Việt làm ngôn ngữ giải thích, học tiếng Trung phổ thông bằng chữ giản thể và Pinyin.

Sản phẩm ưu tiên sử dụng cá nhân, nhưng kiến trúc phải cho phép mở rộng thành sản phẩm thương mại trong tương lai.

Nền tảng: iOS, Android, Web.

Mục tiêu học tập:

- Học từ số 0.
- Phát âm Pinyin.
- Học từ vựng và ngữ pháp.
- Luyện nghe và nói.
- Luyện đọc và viết.
- Hội thoại với AI.
- Hướng tới năng lực HSK nâng cao và giao tiếp B2–C1.

## 2. Technology stack

Ưu tiên:

- React Native + Expo cho mobile.
- Next.js + TypeScript cho web.
- Supabase + PostgreSQL.
- Supabase Auth.
- Supabase Storage.
- OpenAI API hoặc nhà cung cấp AI tương đương.
- Speech-to-text.
- Mandarin Text-to-speech.
- Hệ thống phân tích phát âm riêng.
- Vercel cho web hosting.

Không được hardcode API keys vào frontend.

Tách biệt business logic, AI services và presentation layer.

## 3. Required modules

1. Authentication.
2. Onboarding.
3. Learning Path.
4. Pronunciation.
5. Vocabulary.
6. Grammar.
7. Listening.
8. Speaking.
9. AI Tutor.
10. Reading.
11. Writing.
12. Assessment.
13. Analytics.
14. Spaced Repetition.
15. Offline Learning.
16. Cross-device Synchronization.

## 4. AI requirements

Xây dựng AI Tutor có khả năng:

- Giảng dạy bằng tiếng Việt.
- Hội thoại bằng tiếng Trung.
- Điều chỉnh độ khó.
- Sửa lỗi ngữ pháp.
- Giải thích từ vựng.
- Gợi ý cách nói tự nhiên.
- Theo dõi lỗi thường gặp.
- Lưu hồ sơ học tập.
- Đưa ra bài tập cá nhân hóa.

Speech system phải tách biệt nhận diện nội dung và đánh giá chất lượng phát âm.

Không được tuyên bố chấm chính xác thanh điệu nếu chưa có mô hình phân tích và kiểm định phù hợp.

## 5. Database

Thiết kế PostgreSQL schema đầy đủ cho: Users, Learning goals, Courses, Levels, Modules, Units, Lessons, Vocabulary, Grammar, Audio, Exercises, Assessments, User progress, SRS, Speaking sessions, Pronunciation records, AI feedback, Learning history.

Có migration, indexes, constraints, RLS policies và seed data.

## 6. Curriculum

Thiết kế giáo trình:

- Foundation: Pinyin và phát âm.
- HSK 1–6.
- HSK 7–9.
- Listening.
- Speaking.
- Reading.
- Writing.
- Practical communication.

Mỗi lesson phải có: Learning objectives, Vocabulary, Grammar, Examples, Audio, Exercises, Speaking tasks, Review, Assessment.

Nội dung phải được kiểm duyệt về tính chính xác ngôn ngữ.

## 7. UI/UX

Thiết kế giao diện: Modern, Minimalist, Friendly, Vietnamese-first, Mobile-first, Responsive.

Các trang: Login, Onboarding, Home, Learning Path, Lesson, Vocabulary, Grammar, Listening, Speaking AI, Reading, Writing, Assessment, Progress, Settings.

Ưu tiên thao tác đơn giản, âm thanh dễ sử dụng và không gây quá tải thông tin.

## 8. Development rules

Không xây dựng toàn bộ ứng dụng trong một lần.

Làm việc theo từng milestone:

1. Architecture.
2. UI/UX.
3. Database.
4. Core learning.
5. AI Tutor.
6. Speech.
7. Assessment.
8. Analytics.
9. Testing.
10. Deployment.

Mỗi milestone phải:

- Có code chạy thực tế.
- Có kiểm thử.
- Có tài liệu.
- Có báo cáo hoàn thành.
- Không để nút giả hoặc chức năng chỉ mang tính minh họa.
- Không chuyển sang milestone tiếp theo khi còn lỗi nghiêm trọng.

Không sử dụng mock data để giả lập thành công của chức năng AI trong bản production.

## 9. First task

Chưa triển khai toàn bộ mã nguồn.

Trước tiên:

1. Phân tích yêu cầu.
2. Đề xuất kiến trúc cuối cùng.
3. Thiết kế database schema.
4. Xây dựng folder structure.
5. Lập danh sách API.
6. Lập danh sách màn hình.
7. Thiết kế AI architecture.
8. Lập roadmap chi tiết.
9. Xác định rủi ro kỹ thuật và chi phí.
10. Tạo bộ tài liệu dự án trong thư mục docs.

Sau đó trình bày báo cáo và chờ xác nhận trước khi bắt đầu xây dựng Milestone 1.

Ưu tiên chất lượng, tính chính xác của giáo trình, khả năng sử dụng thực tế và kiến trúc dễ mở rộng.
