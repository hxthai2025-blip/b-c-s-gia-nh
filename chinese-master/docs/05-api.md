# 5. Danh sách API

## Quy ước chung

- Địa chỉ gốc: `/api/v1`. Dữ liệu JSON, thời gian ISO 8601 theo UTC.
- Đăng nhập: gửi mã phiên Supabase trong `Authorization: Bearer`, hoặc cookie với web. Trừ `GET /health` và `GET /config`, mọi API đều cần đăng nhập.
- **Gửi lại an toàn:** mã của lượt trò chuyện, lượt nói, bài viết, lượt ôn đều do máy sinh. Gửi lại cùng mã thì nhận lại kết quả cũ, không gọi AI lần nữa, không tính tiền lần nữa.
- **Thay đổi:** chỉ thêm trường mới trong `v1`. Bỏ hoặc đổi nghĩa thì ra `v2`, giữ `v1` tới khi `min_app_version` đã vượt qua.
- **Tài liệu máy đọc được:** `GET /openapi.json`, sinh từ cùng định nghĩa Zod mà web và mobile dùng.
- **Danh sách dài** trả `items` và `next`; gọi tiếp bằng `?before=<next>`.

Lỗi luôn có một dạng:

```json
{ "error": { "code": "ai_unavailable", "message_vi": "AI đang không trả lời được. Câu của bạn đã được giữ lại, thử gửi lại sau ít phút.", "retryable": true, "request_id": "…" } }
```

| Mã HTTP | `code` | Khi nào |
| --- | --- | --- |
| 400 | `invalid_input` | Dữ liệu sai dạng; kèm tên trường |
| 401 | `not_authenticated` | Chưa đăng nhập, phiên hết hạn |
| 403 | `consent_required` | Chưa đồng ý gửi chữ hoặc giọng nói cho dịch vụ AI |
| 404 | `not_found` | Không có, hoặc không phải của bạn |
| 409 | `conflict` | Bài thi đã nộp, buổi trò chuyện đã kết thúc |
| 413 | `too_large` | Âm thanh quá 60 giây, bài viết quá 4.000 chữ |
| 422 | `speech_unclear` | Không nghe ra lời nói trong đoạn ghi |
| 426 | `app_update_required` | Phiên bản app quá cũ |
| 429 | `ai_budget_exceeded`, `ai_daily_limit` | Chạm trần chi phí hoặc số lượt trong ngày |
| 503 | `ai_unavailable` | Nhà cung cấp lỗi, đã thử lại mà không được. Không bao giờ trả nội dung thay thế giả |

## Toàn bộ API

Mã màn hình xem ở [06-man-hinh.md](06-man-hinh.md).

### Hệ thống và tài khoản

| API | Làm gì | Màn hình | Mốc |
| --- | --- | --- | --- |
| `GET /health` | Còn sống không, phiên bản nào, cơ sở dữ liệu có trả lời không | S81 | 1 |
| `GET /config` | Tính năng đang bật, phiên bản app tối thiểu | mọi màn hình | 1 |
| `GET /me` | Hồ sơ, kênh nội dung, cài đặt, mục tiêu, các đồng ý, hạn mức AI còn lại | S10, S70 | 3 |
| `PATCH /me` | Đổi tên hiển thị, múi giờ | S71 | 3 |
| `PUT /me/goal` | Đặt mục tiêu học | S02, S70 | 4 |
| `POST /me/consents` | Đồng ý hoặc rút lại một mục đích dùng dữ liệu | S02, S72 | 3 |
| `GET /me/usage` | AI đã dùng trong tháng, theo tính năng | S72 | 5 |
| `POST /me/export` | Yêu cầu bản sao toàn bộ dữ liệu, nhận đường tải khi xong | S71 | 3 |
| `DELETE /me` | Xóa tài khoản, ghi âm và mọi dữ liệu | S71 | 3 |

### Nội dung

| API | Làm gì | Màn hình | Mốc |
| --- | --- | --- | --- |
| `GET /content/manifest` | Danh mục gói bài của đợt phát hành hiện tại, kèm mã băm và địa chỉ tải | S11, S73 | 4 |
| `GET /words/search` | Tra từ khi chưa tải từ điển về máy | S22 | 4 |
| `GET /words/{id}` | Chi tiết một từ | S23 | 4 |

Bài học, truyện, ngữ pháp, tình huống không có API riêng: chúng nằm trong gói tải về, đọc từ máy.

### Đồng bộ

| API | Làm gì | Màn hình | Mốc |
| --- | --- | --- | --- |
| `POST /sync/push` | Gửi thẻ mới, lượt ôn, bài làm, sự kiện học, cài đặt, từ đã lưu | mọi màn hình | 4 |
| `GET /sync/pull` | Nhận mọi thay đổi sau một con trỏ | mọi màn hình | 4 |

### AI Tutor và bài viết

| API | Làm gì | Màn hình | Mốc |
| --- | --- | --- | --- |
| `POST /tutor/sessions` | Mở buổi trò chuyện theo tình huống, bài học hoặc chủ đề tự do | S40 | 5 |
| `GET /tutor/sessions` | Các buổi đã qua | S40 | 5 |
| `GET /tutor/sessions/{id}` | Nội dung một buổi | S41, S42 | 5 |
| `POST /tutor/sessions/{id}/turns` | Gửi một lượt, nhận trả lời theo dòng | S41 | 5 |
| `POST /tutor/sessions/{id}/end` | Kết thúc và nhận tổng kết | S42 | 5 |
| `DELETE /tutor/sessions/{id}` | Xóa một buổi | S40 | 5 |
| `POST /tutor/explain` | Hỏi về một từ, câu, điểm ngữ pháp, trả lời bằng tiếng Việt | S13, S23, S25 | 5 |
| `GET /tutor/memory` | Những điều Tutor đang nhớ về bạn | S72 | 5 |
| `DELETE /tutor/memory/{id}` | Xóa một điều | S72 | 5 |
| `POST /feedback/{id}/rating` | Báo nhận xét của AI đúng hay sai | S41, S32 | 5 |
| `POST /exercises/generate` | Soạn 5 bài tập nhắm vào lỗi hay gặp | S20, S61 | 5 |
| `POST /writing/submissions` | Nộp bài viết, nhận bản sửa | S32 | 5 |
| `GET /writing/submissions` | Các bài đã nộp | S30 | 5 |

### Giọng nói

| API | Làm gì | Màn hình | Mốc |
| --- | --- | --- | --- |
| `POST /speech/transcribe` | Nghe ra **chữ gì**, so với câu mẫu nếu có | S41, S43 | 6 |
| `POST /speech/assess` | Đánh giá **phát âm**, luôn kèm mức tin cậy | S14, S43 | 6 |
| `POST /speech/synthesize` | Giọng đọc cho câu do AI viết ra | S41 | 6 |
| `GET /speech/recordings/{id}` | Đường nghe lại, hết hạn sau vài phút | S43 | 6 |
| `DELETE /speech/recordings/{id}` | Xóa ghi âm | S43, S72 | 6 |

### Kiểm tra

| API | Làm gì | Màn hình | Mốc |
| --- | --- | --- | --- |
| `GET /assessments` | Các bài kiểm tra phù hợp bậc của bạn | S50 | 7 |
| `POST /assessments/{code}/attempts` | Bắt đầu làm; máy chủ tính giờ | S03, S50 | 7 |
| `GET /attempts/{id}` | Câu hỏi (không có đáp án) và phần đã trả lời | S51 | 7 |
| `PUT /attempts/{id}/answers/{exerciseId}` | Lưu một câu trả lời | S51 | 7 |
| `POST /attempts/{id}/next` | Câu kế tiếp của bài kiểm tra đầu vào, khó dễ tùy câu trước | S03 | 7 |
| `POST /attempts/{id}/submit` | Nộp và chấm | S51 | 7 |
| `GET /attempts/{id}/result` | Điểm theo phần, giải thích từng câu | S52 | 7 |

### Thống kê

| API | Làm gì | Màn hình | Mốc |
| --- | --- | --- | --- |
| `GET /stats/errors` | Lỗi hay gặp theo nhóm, kèm ví dụ của chính bạn | S61 | 8 |
| `GET /history` | Nhật ký học theo thời gian | S62 | 8 |

Số liệu còn lại của màn hình Tiến độ tính trên máy từ dữ liệu đã đồng bộ, nên xem được khi mất mạng.

### Khu quản trị

Chỉ vai trò `reviewer`, `editor`, `admin`.

| API | Làm gì | Màn hình | Mốc |
| --- | --- | --- | --- |
| `GET /admin/reviews` | Mục đang chờ duyệt, theo bậc và loại | S80 | 4 |
| `POST /admin/reviews` | Duyệt hoặc yêu cầu sửa một phiên bản | S80 | 4 |
| `POST /admin/releases` | Phát hành hoặc quay về đợt trước | S80 | 4 |
| `GET /admin/ops` | Chi phí AI, tỉ lệ lỗi, việc nền còn đọng | S81 | 8 |
| `POST /internal/jobs/run` | Chạy việc nền; chỉ bộ hẹn giờ của Vercel gọi được, bằng khóa riêng | – | 3 |

## Bốn API cần nói kỹ

### Đẩy dữ liệu học

`POST /sync/push`, tối đa 500 mục mỗi lần:

```json
{
  "device": { "id": "…", "platform": "ios", "app_version": "1.0.0" },
  "cards":    [{ "id": "…", "facet": "recognition", "word_id": "…" }],
  "reviews":  [{ "id": "…", "card_id": "…", "rating": 3, "reviewed_at": "2027-01-10T01:20:00Z", "duration_ms": 2400 }],
  "attempts": [{ "id": "…", "exercise_id": "…", "response": { "index": 0 }, "is_correct": true, "attempted_at": "…" }],
  "events":   [{ "id": "…", "type": "lesson_part_done", "payload": { "lesson_id": "…", "lesson_version": 1, "part": "grammar" }, "occurred_at": "…" }],
  "docs":     { "settings": { "theme": "dark" }, "saved_words": [{ "word_id": "…", "note": "" }] }
}
```

Trả về `{ "accepted": 41, "rejected": [{ "id": "…", "code": "invalid_input" }] }`. Mục hỏng bị loại riêng, không làm kẹt cả hàng chờ. Máy chủ tính lại lịch ôn bằng FSRS trước khi trả lời.

### Kéo dữ liệu học

`GET /sync/pull?cursor=1520&limit=500` trả `{ "changes": [{ "entity": "srs_cards", "sync_version": 1521, "data": {} }], "cursor": 1688, "more": false }`. Máy lưu con trỏ sau khi đã ghi xong mọi thay đổi vào kho trên máy.

### Một lượt trò chuyện

`POST /tutor/sessions/{id}/turns` nhận `{ "id": "…", "text_zh": "我叫阿明" }` hoặc `{ "id": "…", "speech_attempt_id": "…" }`, trả về theo dòng (SSE):

| Sự kiện | Nội dung | Ghi chú |
| --- | --- | --- |
| `reply.delta` | Từng mẩu câu trả lời tiếng Trung | Hiện ngay khi có |
| `reply.done` | Câu đầy đủ, nghĩa tiếng Việt, từ đã tách kèm pinyin | Pinyin do mã tính, không lấy từ AI |
| `audio` | Địa chỉ giọng đọc của từng câu | Tắt được trong cài đặt |
| `review` | Tối đa 2 lỗi, cách nói tự nhiên hơn | Đến sau vì chạy song song |
| `usage` | Còn bao nhiêu lượt hôm nay | |
| `error` | Mã lỗi, có nên thử lại | Phần đã hiện được giữ nguyên |

### Một lượt nói

Hai API tách riêng vì trả lời hai câu hỏi khác nhau:

| | `POST /speech/transcribe` | `POST /speech/assess` |
| --- | --- | --- |
| Câu hỏi | Người nghe có hiểu bạn nói gì không? | Bạn phát âm từng âm tiết thế nào? |
| Gửi lên | Âm thanh tối đa 60 giây, câu mẫu nếu có | Âm thanh tối đa 15 giây, câu mẫu bắt buộc |
| Nhận về | Chữ nghe được, phần khớp và lệch | Điểm từng phần, `label` là `reference` hoặc `validated` |
| Có thanh điệu không | Không | Chỉ có `tone_score` khi `label` là `validated` |

Gói Vercel [nhận tối đa 4,5 MB mỗi lần gửi](https://vercel.com/docs/functions/limitations). 60 giây WAV 16 kHz là 1,9 MB nên vẫn lọt.
