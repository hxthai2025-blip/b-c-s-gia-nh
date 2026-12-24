# 6. Danh sách màn hình

## Cách sắp xếp

Năm mục ở thanh dưới trên điện thoại, chuyển thành cột trái trên máy tính:

| Mục | Trả lời câu hỏi |
| --- | --- |
| **Hôm nay** | Giờ mình nên làm gì? |
| **Lộ trình** | Mình đang ở đâu, bài tiếp theo là gì? |
| **Luyện tập** | Mình muốn luyện riêng nghe, đọc, từ, chữ, ngữ pháp |
| **Nói** | Trò chuyện với AI Tutor, luyện nói theo mẫu |
| **Tôi** | Tiến độ, kiểm tra, cài đặt |

## Nguyên tắc giao diện

1. **Mỗi màn hình một việc chính**, một nút nổi bật, luôn ở vùng ngón cái với tới.
2. **Tiếng Việt trước.** Giải thích, nút bấm, thông báo đều tiếng Việt; tiếng Trung là nội dung học.
3. **Chữ Hán to, pinyin nhỏ phía trên, nghĩa phía dưới.** Pinyin có 4 chế độ: luôn hiện, chỉ từ mới, chạm mới hiện, ẩn. Mặc định tự giảm dần theo bậc, đổi lại được bất cứ lúc nào.
4. **Chạm vào chữ là nghe.** Nút loa ở cùng một chỗ trên mọi màn hình; chạm lần hai đọc chậm. Đang phát thì thấy rõ, mở bài khác thì tự dừng.
5. **Màu thanh điệu luôn đi kèm dấu**, không dùng riêng màu để phân biệt.
6. **Sai không phạt.** Hiện đáp án, vì sao, rồi câu đó quay lại cuối phiên. Không có mạng sống, không đếm ngược khi học.
7. **Chưa làm thì không hiện nút.** Tính năng đang tắt bằng `feature_flags` biến mất hẳn khỏi giao diện.
8. **Nói rõ nguồn gốc.** Bài chưa được giáo viên duyệt có nhãn "Bản thử". Điểm phát âm chưa kiểm định có nhãn "Tham khảo". Câu do AI viết có dấu AI.

Mốc 2 chốt màu sắc, cỡ chữ và thành phần dùng chung; mục tiêu đặt trước: nền sáng và tối, tương phản chữ từ 4,5:1, vùng chạm từ 44 điểm, chữ theo cỡ chữ hệ thống, tắt chuyển động khi hệ thống yêu cầu.

## Toàn bộ màn hình

Cột "Mất mạng": ✓ dùng trọn vẹn · một phần · – cần mạng. Mười bốn trang trong đề bài in đậm.

| Mã | Màn hình | Đường dẫn | Nội dung chính | Mất mạng | Mốc |
| --- | --- | --- | --- | --- | --- |
| S01 | **Đăng nhập** (Login) | `/login` | Email nhận mã, Google; iPhone thêm Apple | – | 3 |
| S02 | **Làm quen** (Onboarding) | `/start` | Mục tiêu, đã học tới đâu, số phút mỗi ngày, đồng ý dùng dữ liệu. Bỏ qua được | – | 4 |
| S03 | Kiểm tra đầu vào | `/placement` | Tối đa 20 câu, khó dễ tùy câu trước; đề nghị bài bắt đầu | – | 7 |
| S10 | **Hôm nay** (Home) | `/` | Một nút "Học tiếp", việc trong ngày, thời gian đã học | ✓ | 4 |
| S11 | **Lộ trình** (Learning Path) | `/path` | Bậc → chặng → bài, đã xong gì, tải về máy | ✓ | 4 |
| S12 | **Bài học** (Lesson) | `/lesson/[code]` | Mục tiêu, chín phần, thời lượng, điểm tốt nhất | ✓ | 4 |
| S13 | Trong bài học | `/lesson/[code]/[part]` | Từng phần của bài: thẻ từ, hội thoại, ngữ pháp, bài tập, nói, kiểm tra | ✓ | 4 |
| S14 | Phát âm | `/pronunciation` | Bảng âm tiết, 4 thanh, biến điệu, cặp dễ lẫn, thu và so | một phần | 4, 6 |
| S20 | Luyện tập | `/practice` | Các lối vào luyện riêng, gợi ý theo điểm yếu | ✓ | 4 |
| S21 | Ôn tập | `/review` | Thẻ đến hạn: nhận mặt, nhớ ngược, nghe, viết, ngữ pháp | ✓ | 4 |
| S22 | **Từ vựng** (Vocabulary) | `/words` | Tra chữ Hán, pinyin, tiếng Việt; từ đã lưu, từ theo bài | ✓ | 4 |
| S23 | Chi tiết từ | `/words/[id]` | Nghĩa, Hán Việt, câu ví dụ, chữ cấu thành, thêm vào ôn, hỏi AI | ✓ | 4 |
| S24 | **Ngữ pháp** (Grammar) | `/grammar` | Theo bậc, đã học, hay sai | ✓ | 4 |
| S25 | Chi tiết ngữ pháp | `/grammar/[code]` | Công thức, khác tiếng Việt ở đâu, ví dụ, lỗi hay mắc, bài tập | ✓ | 4 |
| S26 | **Luyện nghe** (Listening) | `/listening` | Bài nghe theo bậc và chủ đề | ✓ | 4 |
| S27 | Trong bài nghe | `/listening/[code]` | Phát, tốc độ, lặp câu, chép chính tả, câu hỏi | ✓ | 4 |
| S28 | **Luyện đọc** (Reading) | `/reading` | Truyện, bài báo theo bậc | ✓ | 4 |
| S29 | Trong bài đọc | `/reading/[code]` | Chạm từ xem nghĩa, pinyin, bản dịch, nghe, câu hỏi | ✓ | 4 |
| S30 | **Luyện viết** (Writing) | `/writing` | Viết chữ và viết bài, các bài đã nộp | một phần | 4, 5 |
| S31 | Viết chữ | `/writing/characters` | Theo nét mẫu, rồi tự viết từ trí nhớ | ✓ | 4 |
| S32 | Viết bài | `/writing/[id]` | Soạn nháp khi mất mạng; nộp thì nhận bản sửa từng chỗ | một phần | 5 |
| S40 | **Nói với AI** (Speaking AI) | `/tutor` | Tình huống theo bậc, chủ đề tự do, các buổi đã qua | – | 5 |
| S41 | Trò chuyện | `/tutor/[id]` | Gõ hoặc nói, gợi ý, sửa lỗi, nghe lại | – | 5, 6 |
| S42 | Tổng kết buổi | `/tutor/[id]/summary` | Đã làm được gì, lỗi chính, từ mới đưa vào ôn | – | 5 |
| S43 | Nói theo mẫu | `/speaking` | Nghe, nói, so sánh; máy nghe ra chữ gì | một phần | 6 |
| S50 | **Kiểm tra** (Assessment) | `/tests` | Bài kiểm tra chặng, bậc, thi thử; kết quả cũ | – | 7 |
| S51 | Phòng thi | `/tests/[attempt]` | Đồng hồ, đánh dấu câu, nộp; mất mạng thì giữ câu trả lời | – | 7 |
| S52 | Kết quả | `/tests/[attempt]/result` | Điểm từng phần, giải thích từng câu, học lại gì | – | 7 |
| S60 | **Tiến độ** (Progress) | `/progress` | Thời gian, từ đã nhớ, từng kỹ năng, dự kiến tới mục tiêu | ✓ | 8 |
| S61 | Lỗi hay gặp | `/progress/errors` | Nhóm lỗi, ví dụ của chính bạn, luyện ngay | – | 8 |
| S62 | Nhật ký học | `/progress/history` | Đã học gì, ngày nào | – | 8 |
| S70 | **Cài đặt** (Settings) | `/settings` | Pinyin, giọng, tốc độ, nhắc học, sáng tối | ✓ | 4 |
| S71 | Tài khoản | `/settings/account` | Tên, thiết bị, xuất dữ liệu, xóa tài khoản | – | 3 |
| S72 | AI và riêng tư | `/settings/privacy` | Các đồng ý, Tutor nhớ gì, ghi âm đang lưu, AI đã dùng bao nhiêu | – | 5 |
| S73 | Tải về máy | `/settings/downloads` | Tải, xóa từng chặng, dung lượng, chỉ tải bằng Wi-Fi | một phần | 4 |
| S80 | Duyệt nội dung | `/admin/review` | Nghe, đọc, sửa ghi chú, duyệt từng mục; chỉ có trên web | – | 4 |
| S81 | Sức khỏe hệ thống | `/admin/ops` | Chi phí AI, lỗi, việc nền; chỉ có trên web | – | 8 |
| S90 | Lỗi và cập nhật | – | Mất mạng, lỗi lạ, app quá cũ; luôn có việc làm tiếp | ✓ | 2 |

Tổng cộng 38 màn hình: 36 trên cả web và mobile, 2 chỉ có trên web.

## Bốn trạng thái bắt buộc

Màn hình nào cũng phải thiết kế đủ: **đang tải** (khung xám đúng hình, không nhảy chỗ), **trống** (nói phải làm gì để có), **mất mạng** (việc nào vẫn làm được), **lỗi** (chuyện gì xảy ra, nút thử lại, không mất chữ đã gõ).

## Phác thảo màn hình chính

```text
┌ Hôm nay ───────────────────┐   ┌ Trong bài học: từ mới ──────┐
│ Chào buổi sáng             │   │ ✕   ▓▓▓▓▓▓░░░░░░   4/12     │
│ 18/30 phút  ▓▓▓▓▓▓▓░░░░    │   │                             │
│                            │   │          rènshi             │
│ ┌────────────────────────┐ │   │          认识          🔊    │
│ │ HSK 1 · Bài 5          │ │   │   quen, biết (ai đó)        │
│ │ 你家有几口人？           │ │   │   Hán Việt: nhận thức       │
│ │ Còn 3 phần, 12 phút    │ │   │                             │
│ │       [ Học tiếp ]     │ │   │   认识你很高兴。       🔊    │
│ └────────────────────────┘ │   │   Rất vui được quen bạn.    │
│ Ôn tập           24 thẻ  › │   │                             │
│ Nói với AI       5 phút  › │   │   Hỏi AI     Lưu từ         │
│                            │   │        [ Tiếp tục ]         │
│ Hôm nay Lộtrình Luyện Nói Tôi  └─────────────────────────────┘
└────────────────────────────┘

┌ Trò chuyện: Làm quen ──────┐   ┌ Ôn tập ─────────────────────┐
│ Mục tiêu 2/3: hỏi tên lại  │   │ Còn 23 thẻ                  │
│                            │   │                             │
│ AI 你好！你叫什么名字？  🔊  │   │            高兴             │
│    Chào bạn! Bạn tên gì?   │   │                             │
│                            │   │      chạm để xem đáp án     │
│        我叫阿明。你吗？   Bạn │   │ ─────────────────────────── │
│   ┌ Nên nói: 你呢？        │   │   gāoxìng · vui        🔊    │
│   │ Hỏi ngược lại dùng 呢. │   │                             │
│   └ Nhận xét này đúng? 👍👎 │   │ [Quên] [Khó] [Nhớ] [Dễ]     │
│                            │   │  10 ph  2 ng  4 ng  9 ng     │
│ Gợi ý   [ Giữ để nói ]  ⌨  │   └─────────────────────────────┘
└────────────────────────────┘
```

Đây là phác thảo bố cục. Mốc 2 làm giao diện thật, chạy được trên cả ba nền tảng, để bạn xem và góp ý trước khi viết tiếp.
