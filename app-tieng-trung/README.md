# Nói Tiếng Trung (HSK 1–4)

Web app học tiếng Trung cho người Việt mới bắt đầu, chạy trên điện thoại, không cần máy chủ. Độc lập với website ở thư mục gốc.

- 1.179 từ HSK 1–4 (chuẩn HSK 2.0) với ôn tập lặp lại ngắt quãng
- Hội thoại theo cấp độ: nghe, nhại theo, đóng vai
- Phát âm: thanh mẫu, vận mẫu, thanh điệu, luyện tai
- Ngữ pháp kèm bài xếp câu

## Chạy thử
`python3 -m http.server` trong thư mục này rồi mở http://localhost:8000 . Micro cần HTTPS hoặc localhost.

## Sửa nội dung
Sửa tệp trong `src/`, chạy `npm i && npm run build`. Khi đổi tệp app, tăng tên `CACHE` trong `sw.js`.

## Giới hạn
- Giọng đọc và nhận giọng nói dùng của trình duyệt/điện thoại; chất lượng tùy máy. Một số trình duyệt gửi âm thanh lên máy chủ của hãng để nhận dạng.
- Điểm “khớp %” không đánh giá được thanh điệu.
- Nghĩa tiếng Việt và hội thoại được soạn bằng AI, nên nhờ giáo viên rà soát.
- Danh sách từ lấy từ gói npm `hsk-words` (MIT).
