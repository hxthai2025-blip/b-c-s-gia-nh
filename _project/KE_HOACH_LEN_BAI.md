# Kế hoạch lên bài theo tuần – bacsi115.com

**Trạng thái:** đề xuất, chờ BS. Thái Hoàng xác nhận (cập nhật 15/12/2026).
**Năng lực duyệt:** tối đa **3 bài/tuần** (BS. Thái Hoàng). Đề xuất bắt đầu **2 bài/tuần** (thứ Ba và thứ Sáu), giữ 1 suất dự phòng để sửa bài hoặc cập nhật bài cũ.
**Đối tượng:** bệnh nhân và người nhà, **và** bác sĩ trẻ. Không dùng ChatGPT; Claude soạn từ nguồn kiểm chứng được.

## 1. Chuẩn biên tập (áp dụng mọi bài)

**Ngôn ngữ dễ hiểu**
- Viết cho người không học y: câu ngắn, mỗi đoạn một ý, giải thích thuật ngữ ngay lần đầu (ví dụ "ERCP (nội soi mật tụy ngược dòng)").
- Mục tiêu đọc dễ: bắt đầu bằng **"Tóm tắt"** 3–5 ý, có mục **"Khi nào cần đi khám/đi cấp cứu"** (dấu hiệu báo động), ví dụ và so sánh đời thường thay cho thuật ngữ nặng.
- Tránh lời hứa chữa khỏi, tránh gây hoang mang; không thay thế khám trực tiếp.

**Cập nhật khuyến cáo mới nhất**
- Mỗi bài có bảng **"Khuyến cáo chính"**: nội dung khuyến cáo, **nguồn, năm, mức độ khuyến cáo/chứng cứ nếu nguồn công bố**.
- Trước khi viết, Claude tìm bản **mới nhất** của hướng dẫn chuyên khoa (NICE, hội chuyên khoa quốc tế, Bộ Y tế Việt Nam nếu có) và ghi **ngày truy cập**. Nếu có nhiều khuyến cáo khác nhau, nêu rõ chỗ khác nhau, không chọn lặng lẽ.
- Mọi nguồn phải kiểm tra qua Crossref hoặc trang chính thức (DOI, tập, trang). Không có nguồn thì không nêu số liệu. Claude **không** tự tạo tài liệu tham khảo.
- Điều Claude không xác minh được ghi rõ là "cần BS xác nhận", không tự điền.
- Mỗi bài có **ngày xem xét lại** (thường 6–12 tháng) và danh sách bài cần cập nhật khi có khuyến cáo mới.

**Hai lớp nội dung cho hai nhóm đọc**
1. **Lớp chính (bệnh nhân):** tóm tắt, nguyên nhân, triệu chứng, khám gì, điều trị, tự chăm sóc, câu hỏi thường gặp.
2. **Hộp "Dành cho bác sĩ trẻ" (gấp gọn, cuối bài):** tiêu chuẩn chẩn đoán, phân tầng nguy cơ, chỉ định phẫu thuật/chuyển tuyến theo khuyến cáo hiện hành, sai lầm thường gặp, bẫy chẩn đoán, tài liệu nên đọc. Chỉ nêu điều có trong nguồn đã kiểm chứng hoặc BS. Thái Hoàng xác nhận.

**Khác**
- Mọi bài là **bản nháp** cho đến khi bác sĩ tự bấm Đăng. Claude không đăng.
- Tác giả/duyệt: BS. Thái Hoàng; ngày duyệt chỉ điền khi đã duyệt thật. Không tự tạo bằng cấp, chức danh.
- Hình AI ghi "(hình minh họa)"; bác sĩ kiểm tra giải phẫu.

## 2. Quy trình mỗi bài (khoảng 5–7 ngày)
| Bước | Việc | Ai |
|---|---|---|
| 1 | Chốt chủ đề, từ khóa (Search Console) | Chủ site + Claude |
| 2 | Tìm và kiểm chứng khuyến cáo mới nhất; lập **phiếu nguồn** (nguồn, năm, mức chứng cứ, ngày truy cập) | Claude |
| 3 | Soạn gói bài `_tools/content/<slug>.md` theo chuẩn mục 1 | Claude |
| 4 | **Duyệt y khoa:** nội dung, điều trị, hình, nguồn, hộp bác sĩ trẻ | BS. Thái Hoàng |
| 5 | Cài gói bài, **Công cụ → Nhập bài** (nháp), xem trước, Đăng | Chủ site |
| 6 | Kiểm tra canonical/robots/JSON-LD/sitemap; yêu cầu lập chỉ mục | Claude + chủ site |

Nếu duyệt 3 bài/tuần: thêm một suất vào thứ Bảy hoặc Chủ nhật, chỉ khi cả 3 bài đã qua bước 4.

## 3. Lịch 6 tuần đầu (2 bài/tuần; 12 bài)
Đã đăng: **Sỏi túi mật** (15/12). Bài mới liên kết nội bộ về bài trụ cột của nhóm.

| Tuần | Thứ Ba | Thứ Sáu |
|---|---|---|
| 1 (22–25/12) | Phẫu thuật cắt túi mật nội soi: chuẩn bị, hồi phục | Ăn uống khi có sỏi túi mật và sau cắt túi mật |
| 2 (29/12–01/01) | Viêm túi mật cấp: dấu hiệu cần cấp cứu | Đau bụng bên phải: các nguyên nhân thường gặp |
| 3 (05–08/01) | Thoát vị bẹn ở người lớn: nhận biết và khi nào mổ | Viêm ruột thừa: dấu hiệu và vì sao không nên chờ |
| 4 (12–15/01) | Viêm tụy cấp: nguyên nhân (sỏi mật) và dấu hiệu | Sỏi ống mật chủ: khác sỏi túi mật thế nào |
| 5 (19–22/01) | Nứt kẽ hậu môn: triệu chứng và điều trị | Táo bón và bệnh trĩ: mối liên quan |
| 6 (26–29/01) | Polyp túi mật: khi nào theo dõi, khi nào mổ | Thoát vị thành bụng và thoát vị rốn |

Tết Nguyên đán 2027 vào giữa tháng 2: dời hoặc giảm còn 1 bài/tuần.

**Danh sách dự phòng (chưa xếp ngày):** cập nhật các bài GERD/trĩ hiện có theo khuyến cáo mới (14 bài chưa có ngày duyệt); các chủ đề triệu chứng (đau bụng trên, đầy bụng, nôn ra máu, đi ngoài phân đen); tầm soát ung thư đại trực tràng; polyp đại tràng.

## 4. Điều chỉnh bằng dữ liệu
- Sau 2–4 tuần: gửi ảnh **Search Console → Hiệu suất**; Claude xếp lại thứ tự theo truy vấn thật.
- Bài nhiều lượt hiển thị, ít nhấp: sửa tiêu đề, mô tả. Bài chưa được lập chỉ mục: kiểm tra liên kết nội bộ và chất lượng.
- Không đăng bài nào chưa được bác sĩ duyệt, dù lịch bị trễ.

## 5. Cần bạn xác nhận
1. Bắt đầu với **2 bài/tuần** (hay muốn 1 hoặc 3)?
2. Danh sách chủ đề có đúng phạm vi chuyên môn không (bỏ/thay).
3. Hộp "Dành cho bác sĩ trẻ" có muốn mở sẵn hay gấp gọn mặc định?
4. Mỗi bài cần mức duyệt như bài sỏi túi mật (đọc nội dung, hình, nguồn) hay có phiếu duyệt rút gọn?
