# Nói Tiếng Trung (HSK 1–4)

Web app học nói tiếng Trung cho người Việt, từ số 0 đến HSK 4. Tệp tĩnh thuần, không máy chủ, không đăng nhập, không quảng cáo. Độc lập với website ở thư mục gốc: chép riêng thư mục này đi nơi khác vẫn chạy.

## Có gì
- **Lộ trình 60 bài**: từ mới → nghe hội thoại → ngữ pháp → bài tập trộn (câu sai gặp lại) → đóng vai
- **Nói**: phản xạ 7 giây, đóng vai, soi thanh điệu bằng đường cao độ, 20 kiểu cặp thanh, luyện tai
- **Đọc**: 16 truyện phân cấp, chạm từ để tra
- **Từ vựng**: 1.179 từ HSK 1–4 (HSK 2.0) đều có câu ví dụ, ôn ngắt quãng, viết chữ theo nét
- **Ôn thi**: xếp lớp, thi thử, 40 điểm ngữ pháp
- Cài được như ứng dụng, học được khi mất mạng

## Chạy thử
`python3 -m http.server` trong thư mục này rồi mở http://localhost:8000. Micro cần HTTPS hoặc localhost.

## Sửa nội dung
Sửa trong `src/`, rồi `npm i && npm run build` (thêm `-- --report` vào `node tools/build.mjs` để xem từ thiếu nghĩa, thiếu ví dụ, chữ đa âm cần soát). Có chữ Hán mới thì chạy thêm `npm run strokes`. Kiểm thử: `npm test`.

| Tệp | Nội dung |
|---|---|
| `src/hoi-thoai.txt`, `lo-trinh.txt` | hội thoại; thứ tự bài và ngữ pháp gắn kèm |
| `src/ngu-phap.txt`, `truyen.txt`, `phan-xa.txt` | ngữ pháp, truyện, câu phản xạ |
| `src/nghia-*.txt`, `tu-them.txt`, `vi-du.txt` | nghĩa từ HSK, từ ngoài danh sách, câu ví dụ |
| `sw.src.js` | mẫu của `sw.js` (tự sinh, đừng sửa `sw.js`) |

Dấu cách trong câu tiếng Trung ở `src/` là chỗ buộc tách từ, không hiện ra trong app.

## Giới hạn
- Giọng đọc và nhận giọng nói là của trình duyệt; chất lượng tùy máy. Khi chấm giọng, trình duyệt có thể gửi âm thanh tới máy chủ của hãng.
- “Khớp %” không chấm thanh điệu; dùng “Soi thanh điệu” cho việc đó.
- Nghĩa, hội thoại, truyện soạn với trợ giúp của AI, nên nhờ giáo viên rà soát.

## Nguồn
Danh sách từ: `hsk-words` (MIT). Pinyin: `pinyin-pro` (MIT). Nét chữ: Hanzi Writer (MIT), dữ liệu Arphic (`data/net/ARPHICPL.TXT`).
