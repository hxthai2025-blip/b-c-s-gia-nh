# Kế hoạch chỉnh sửa bacsi115.com

Ngày rà soát: 22/12/2026. Trạng thái: **Đợt 1 đã làm và thử xong trên bản thử, chờ bác sĩ cài. Web thật chưa thay đổi.**

Mục tiêu bác sĩ đặt ra:
1. Website về y học gia đình.
2. Người đọc là bệnh nhân và người nhà.
3. Xây dựng nhóm khách tin tưởng để có thêm thu nhập từ công việc bác sĩ gia đình.

Mục tiêu 3 thay cho quyết định ngày 15/12 trong `RA_SOAT_CHIEN_LUOC_NOI_DUNG.md` ("Tạo lead, chuyển đổi, bán hàng: Bỏ").

---

## 1. Kết luận

- **Nền kỹ thuật tốt.** Trang nào cũng mở được, chữ đồng bộ, không tìm thấy lỗi chính tả.
- **Có 1 lỗi an toàn cần sửa trước tiên:** công cụ đọc huyết áp báo 185/55 là "Huyết áp thấp".
- **Trang web chưa giống một trang y học gia đình.** Mục "Sức khỏe gia đình" trên menu đang trống; trang chủ nghiêng về trĩ, rò hậu môn, trào ngược.
- **Người đọc chưa có đường nào để trở thành khách.** Không có trang dịch vụ, nơi khám, giờ khám, cách đặt hẹn, ảnh hay phần giới thiệu bác sĩ. Trang Liên hệ còn nói website không tư vấn riêng.

---

## 2. Những điểm đạt

| Mục | Kết quả |
|---|---|
| Trang lỗi | 54 địa chỉ đều mở được; địa chỉ sai trả về đúng trang 404; tự chuyển về https |
| Liên kết nội bộ | Không có liên kết hỏng |
| Chính tả | Dò tự động từng âm tiết trên mọi trang và 62 hình, đọc kỹ 15 bài: không thấy từ viết sai |
| Phông chữ | Một phông Be Vietnam Pro trên mọi trang; chữ thân bài 17–18 px |
| Hiển thị điện thoại | Không trang nào trong 11 loại trang đã chụp bị tràn ngang |
| Tốc độ | Phần nội dung chính hiện trong 0,4–1,7 giây, trang chủ lần đầu 2,7 giây (đo từ máy chủ ở nước ngoài) |
| Đo lượt xem | Google Analytics đã gắn |

---

## 3. Những điểm cần sửa

Mức độ: **A** = sai hoặc gây hiểu lầm, sửa ngay. **B** = ảnh hưởng việc đọc và tìm kiếm. **C** = hoàn thiện.

### 3.1. Lỗi hiển thị và công cụ

| # | Mức | Vấn đề | Cách sửa |
|---|---|---|---|
| 1 | **A** | Công cụ huyết áp: chỉ cần số dưới thấp hơn 60 là báo "Huyết áp thấp", dù số trên rất cao. Đã thử trên web: 185/55, 170/58, 150/55 đều báo thấp | Xét số cao trước; chỉ báo thấp khi số trên cũng không cao |
| 2 | **A** | Công cụ huyết áp ghi công khai "các ngưỡng đang chờ bác sĩ duyệt lại". Mức 132/82 báo "Chưa phải tăng huyết áp", còn bài Tăng huyết áp nêu cả ngưỡng 130/80 của Mỹ và 140/90 của châu Âu | Bác sĩ chốt một ngưỡng; ghi rõ công cụ dùng ngưỡng nào, rồi gỡ dòng "đang chờ" |
| 3 | **A** | Bản đồ cơ thể trên trang chủ: túi mật (chấm xanh lá) nằm ở **cẳng tay phải**, chỉ về đúng chỗ khi chọn vùng Tiêu hóa | Sửa cách xoay hình trong tệp vẽ |
| 4 | B | Bản đồ cơ thể: hai quả thận lấn ra ngoài đường viền thân | Dời vào trong khi sửa mục 3 |
| 5 | B | Danh sách nhiều trang: số trang đang xem bị trùng màu nền nên thành ô xanh trống | Đổi màu chữ sang trắng |
| 6 | B | Tra cứu triệu chứng: nhãn "Có thể tự chăm sóc tại nhà" và "Đi khám trong ngày" là chữ trắng trên nền xanh, cam nhạt, khó đọc (độ tương phản 2,6 và 2,4; nên từ 4,5) | Dùng nền đậm hơn |
| 7 | B | Chữ nhãn "3 bài đã đăng" trên trang chủ chỉ 11,5 px và nhạt màu | Tăng cỡ và độ đậm |
| 8 | C | Ảnh thẻ bài không khai báo kích thước nên trang giật nhẹ khi tải (rõ nhất ở bài Khớp gối) | Khai báo kích thước |
| 9 | C | Ảnh tổng hợp ở bài Rò hậu môn nặng 1,7 MB | Đổi sang định dạng nhẹ, giữ hình cũ |

### 3.2. Cấu trúc trang

| # | Mức | Vấn đề | Cách sửa |
|---|---|---|---|
| 10 | **A** | Menu dẫn tới trang trống: **Sức khỏe gia đình** không có bài; **Triệu chứng** ghi "đang được biên soạn" dù đã có công cụ tra cứu 16 triệu chứng | Menu "Triệu chứng" trỏ thẳng tới công cụ; "Sức khỏe gia đình" thành trang nhóm bài có sẵn (cúm, huyết áp, đái tháo đường…) và nhận bài mới |
| 11 | **A** | Tra cứu bệnh lý: ghi "đang được biên soạn" và chỉ hiện 4 bài (rò, trĩ, GERD, Barrett) trong khi có 28 bài | Hiện toàn bộ bài theo chuyên khoa |
| 12 | **A** | Trang chủ có 8 nhãn "Đang biên soạn", trong đó có "Bệnh mạn tính" dù đã có 6 bài | Gắn bài đã có; ẩn mục chưa có bài |
| 13 | **A** | "Bệnh lý được quan tâm" chỉ có rò, trĩ, GERD, Barrett | Thay bằng huyết áp, đái tháo đường, mỡ máu, gút, trào ngược, cúm |
| 14 | B | Trang chủ trên điện thoại dài khoảng 13 màn hình; thẻ bài hiện nguyên hình dọc, chữ trong hình không đọc được | Ảnh bìa ngang cùng cỡ; rút còn 4–6 bài mới |
| 15 | B | Bài Bệnh thận mạn và Đột quỵ không có "Bài viết liên quan" | Chọn bài liên quan theo chủ đề, ví dụ thận mạn ↔ huyết áp ↔ đái tháo đường |
| 16 | C | Trên máy tính, cột phải của bài viết gần như trống | Đặt mục lục và khung liên hệ ở đây |
| 17 | C | Chuyên mục không có lời giới thiệu | Viết 2–3 câu cho mỗi chuyên mục |

### 3.3. Nội dung mâu thuẫn hoặc đã cũ

| # | Mức | Vấn đề | Cách sửa |
|---|---|---|---|
| 18 | **A** | Quy trình biên tập nói chỉ đăng bài bác sĩ đã duyệt, nhưng **8 bài đang đăng vẫn ghi "Đang chờ duyệt chuyên môn"**: gút, tuyến giáp, thận mạn, đau thắt lưng, viêm phổi, đột quỵ, hen, mỡ máu | Bác sĩ đọc và duyệt từng bài bằng công cụ gỡ nhãn |
| 19 | **A** | Đầu trang ghi "Hỏi bác sĩ qua Zalo", cuối bài ghi "Nhắn bác sĩ qua Zalo để được hướng dẫn", nhưng trang Liên hệ nói không chẩn đoán, không cam kết phản hồi | Thống nhất một thông điệp theo dịch vụ bác sĩ chọn (mục 5) |
| 20 | B | Trang Giới thiệu còn viết "hiện tập trung vào chuyên mục Tiêu hóa" | Viết lại theo hướng y học gia đình |
| 21 | B | Miễn trừ trách nhiệm nhắc công cụ "nhật ký huyết áp" không tồn tại | Bỏ câu này |
| 22 | B | Không nơi nào nói đây là trang cá nhân. Tên miền có số "115" và phần tác giả ghi "Bệnh viện Nhân dân 115" nên dễ nhầm là trang của bệnh viện hoặc của Cấp cứu 115 | Thêm một câu ở chân trang và trang Giới thiệu |

### 3.4. Định dạng và cách viết

| # | Mức | Vấn đề | Cách sửa |
|---|---|---|---|
| 23 | **B, ưu tiên** | **Chữ trong hình quá nhỏ trên điện thoại:** 40 trên 62 hình có cỡ chữ thường gặp dưới 9 px (thân bài 17 px). Người lớn tuổi khó đọc | Vẽ lại bản dọc, ít chữ, cho các hình quan trọng trước; tạm thời cho chạm để phóng to |
| 24 | B | Mục lục đánh số hai lần ("1  1. Acid uric…") ở 19 bài | Bỏ số tự động khi tiêu đề đã có số |
| 25 | B | Bài Khớp gối và Viêm quanh khớp vai không có "Tóm tắt nhanh"; bài Sỏi túi mật tóm tắt bằng một đoạn dài | Thêm 4–6 gạch đầu dòng lấy từ chính nội dung bài |
| 26 | B | Thuật ngữ chưa giải thích: NERD, HRM, LA độ C/D, ERCP, MRCP, "Critical View of Safety", tendinopathy | Giải thích ngay lần đầu hoặc thay bằng tiếng Việt |
| 27 | B | Các bài GERD, Barrett, khớp gối, vai, sỏi mật có câu dài (17–19 từ) và giọng học thuật | Viết lại ngắn hơn, giữ nguyên ý y khoa, bác sĩ duyệt lại |
| 28 | B | Bài mới dài 2.700–4.700 từ (11–22 phút đọc) | Thêm khối "Đọc trong 1 phút" ở đầu; giữ phần chi tiết phía dưới |
| 29 | C | Từ dùng chưa thống nhất: người bệnh/bệnh nhân, chống viêm/kháng viêm, canxi/calci, ngừng/ngưng, gút/gout | Lập bảng từ chuẩn rồi sửa một lượt |
| 30 | C | Loạt bài trĩ ghi "xem Bài 2, Bài 4" mà không có tên bài | Thay bằng tên bài |
| 31 | C | Bài Rò hậu môn có hình chen giữa câu dẫn và danh sách (2 chỗ) | Dời hình xuống dưới danh sách |

### 3.5. Tìm kiếm và chia sẻ

| # | Mức | Vấn đề | Cách sửa |
|---|---|---|---|
| 32 | **A** | **22 trên 28 bài dùng chung một ảnh** khi gửi qua Zalo, Facebook | Tạo ảnh bìa riêng 1200×630 cho từng bài |
| 33 | B | Bài viết ít dùng từ người bệnh hay gõ: "cao huyết áp" không xuất hiện lần nào, "tiểu đường" chỉ có ở 2 trang | Thêm tên thường gọi vào mở bài, mô tả, câu hỏi thường gặp |
| 34 | B | 11 trang thiếu mô tả cho Google; mô tả trang chủ chỉ 35 ký tự | Viết mô tả 140–155 ký tự |
| 35 | B | 23 tiêu đề dài quá 60 ký tự nên dễ bị cắt trên Google | Rút gọn thẻ tiêu đề, giữ nguyên địa chỉ bài |
| 36 | B | Tìm "đau bụng" trong trang web lại ra bài Đau thắt lưng đầu tiên | Ưu tiên khớp cả cụm từ và khớp tiêu đề |
| 37 | C | Dữ liệu tổ chức gửi Google trỏ nhầm sang tệp logo; phần địa chỉ, điện thoại trống | Sửa trong Rank Math |

---

## 4. Các đợt thực hiện

Mỗi đợt làm và thử trên bản thử, sau đó bác sĩ cài tệp và xóa bộ nhớ đệm, rồi em kiểm tra lại từ ngoài. **Không đổi địa chỉ bài, không xóa bài. Nội dung y khoa sửa ở dạng bản nháp để bác sĩ duyệt.**

### Đợt 1 – Sửa sai và trang trống
Mục 1–7, 10–13, 18, 21, 24, 30, 32, 34, 37.

| Em làm | Bác sĩ làm |
|---|---|
| Sửa công cụ huyết áp, bản đồ cơ thể, menu, Tra cứu bệnh lý, trang chủ | Chốt ngưỡng huyết áp (mục 2) |
| 22 ảnh bìa chia sẻ, mô tả trang | Đọc và duyệt 8 bài (mục 18), chia 2 bài mỗi lần |

**Tình trạng 22/12/2026:** phần của em đã xong trên bản thử: mục 1–7, 10–13, 24, 30, 32, 34, 37. Còn lại:
- Mục 2: **bác sĩ đã chốt 130/80 (22/12/2026)**; công cụ dùng phân loại AHA/ACC 2025, khớp bảng trong bài Tăng huyết áp.
- Mục 18: chờ bác sĩ đọc và duyệt 8 bài.
- Mục 21: sửa tay một câu ở trang Miễn trừ trách nhiệm (Trang → Miễn trừ trách nhiệm → mục "Công cụ tra cứu").

**Cài theo thứ tự:** 3 tệp đánh số trong `_wordpress/dist/dot-1/`, làm theo `HUONG_DAN_CAI_DOT_1.md` trong cùng thư mục.

### Đợt 2 – Con đường từ người đọc đến người khám
Mục 19, 20, 22 và toàn bộ mục 5. Phần này **chờ câu trả lời ở mục 7**. Trước khi có câu trả lời, em chỉ dựng khung trên bản thử và để trống thông tin.

### Đợt 3 – Dễ đọc cho người bệnh
Mục 14–17, 23, 25–29, 31, 33, 35, 36, 8, 9. Thứ tự bài: huyết áp, đái tháo đường, mỡ máu, gút, đột quỵ trước; sau đó tới trào ngược, khớp, sỏi mật.

### Đợt 4 – Bài mới đúng hướng gia đình
**Đối tượng (bác sĩ chốt 22/12/2026):** người lớn, người cao tuổi và người nhà chăm sóc. Không viết bài dành cho trẻ em và phụ nữ có thai. Trong bài cho người lớn vẫn giữ câu cảnh báo an toàn thuốc liên quan hai nhóm này.

Lịch 6 tuần trong `KE_HOACH_LEN_BAI.md` hiện gồm các bài ngoại khoa (viêm ruột thừa, thoát vị, viêm tụy, nứt kẽ hậu môn…). Đề nghị đưa các bài đó xuống sau và làm trước:

| Thứ tự | Bài | Vì sao |
|---|---|---|
| 1 | Khám sức khỏe định kỳ cho người lớn: nên kiểm tra gì theo tuổi | Bài trụ của y học gia đình, dẫn tự nhiên tới lịch khám |
| 2 | Chuẩn bị gì trước khi đi khám bác sĩ | Người sắp đi khám đọc |
| 3 | Vắc-xin cho người lớn và người có bệnh mạn tính | Phòng bệnh |
| 4 | Đau đầu, chóng mặt ở người lớn: khi nào cần đi khám | Nhánh Thần kinh mới có 1 bài |
| 5 | Sốt xuất huyết ở người lớn: theo dõi từng ngày | Người nhà hay tìm |
| 6 | Tủ thuốc gia đình: giảm đau, hạ sốt an toàn | Dùng cho cả nhà |
| 7 | Đau họng, ho: khi nào cần kháng sinh | Người bệnh hay tự mua thuốc |
| 8 | Ăn uống cho người tiểu đường và cao huyết áp | Nối với các bài đã có |
| 9 | Phòng té ngã ở người cao tuổi | Người nhà đọc |
| 10 | Chăm người nhà sau đột quỵ | Nối với bài Đột quỵ |

Cột "Vì sao" là nhận định của em, chưa có số liệu tìm kiếm. Khi có số liệu Search Console thì xếp lại.

---

## 5. Từ người đọc thành khách khám

**Người đọc tìm một bài → thấy đúng vấn đề của mình → biết bác sĩ là ai → biết khám ở đâu, giờ nào, giá bao nhiêu → đặt hẹn → được nhắc tái khám.** Trang web hiện mới có hai bước đầu.

| Bước | Cần có | Hiện tại |
|---|---|---|
| Tin tưởng | Trang bác sĩ có ảnh thật, nơi công tác, chuyên khoa, số giấy phép hành nghề | Chỉ có tên và khoa, hình đại diện xám |
| Biết dịch vụ | Trang "Khám với bác sĩ": khám được gì, không khám gì, nơi khám, giờ, chi phí, ai nên đến cấp cứu thay vì đặt hẹn | Chưa có |
| Đặt hẹn | Một nút "Đặt lịch khám" luôn thấy ở cạnh dưới màn hình điện thoại, mở Zalo hoặc gọi điện | Nút ở đầu trang bị ẩn trên điện thoại và phần lớn máy tính xách tay |
| Đúng lúc | Khung mời khám ở cuối bài, đổi theo bệnh, ví dụ "Huyết áp của bạn chưa ổn định? Đặt lịch để bác sĩ xem lại sổ đo" | Câu chung "Còn thắc mắc?" |
| Quay lại | Phiếu theo dõi tại nhà in được (huyết áp, đường huyết) có ghi lịch tái khám | Chưa có |

**Hướng dịch vụ hợp với nội dung đang có** (bác sĩ chọn, chỉ đăng khi đủ điều kiện ở mục 6):
1. **Theo dõi bệnh mạn tính cho gia đình:** huyết áp, đái tháo đường, mỡ máu, gút. Em đề nghị lấy hướng này làm chính vì người bệnh cần tái khám đều và trang web đã có đủ bài.
2. Khám và tư vấn trước, sau mổ (trĩ, rò hậu môn, sỏi túi mật), đúng chuyên khoa hiện tại của bác sĩ.
3. Khám tại nhà cho người cao tuổi hoặc khám từ xa, thông qua cơ sở có giấy phép.

**Giữ lòng tin:** không quảng cáo thuốc, không hứa khỏi bệnh, không dùng lời kể của bệnh nhân, không đặt khung mời khám cạnh dấu hiệu cấp cứu. Bài viết vẫn đủ thông tin cho cả người không đặt khám.

**Zalo khi có dịch vụ:** nên tách tài khoản công việc, có lời chào tự động ghi giờ trả lời và câu "cấp cứu hãy gọi 115". Không chẩn đoán hay kê đơn qua tin nhắn nếu chưa đủ điều kiện khám từ xa.

**Trang Ủng hộ tác giả:** đang có ở chân mọi trang, kèm tài khoản cá nhân. Khi đã có dịch vụ trả phí, để cả hai dễ gây hiểu lầm. Đề nghị bỏ liên kết ở chân trang và giữ nguyên trang cũ.

### Đo kết quả
Google Analytics đang đếm lượt xem nhưng **chưa có lệnh riêng để đếm lượt bấm Zalo hay gọi điện**. Đợt 2 thêm 3 số: lượt bấm Zalo/gọi, lượt xem trang dịch vụ, bài nào đưa người đọc tới đó. Chạy 30 ngày lấy mốc rồi mới đặt chỉ tiêu.

---

## 6. Điều kiện pháp lý cần kiểm tra trước khi quảng cáo dịch vụ

> Em **chưa đọc được văn bản gốc** (các trang luật bị chặn trong môi trường làm việc này). Các ý dưới đây lấy từ kết quả tìm kiếm. Bác sĩ cần đối chiếu văn bản gốc, hỏi phòng Tổ chức cán bộ của bệnh viện và Sở Y tế.

| Câu hỏi | Vì sao quan trọng | Nguồn để đối chiếu |
|---|---|---|
| Phạm vi trên giấy phép hành nghề của bác sĩ có bao gồm **y học gia đình** không? | Bác sĩ đang công tác ở Khoa Ngoại tổng hợp. Quảng cáo dịch vụ ngoài phạm vi được cấp là rủi ro lớn nhất. Em chưa tìm được quy định trả lời rõ câu này | [Thông tư 32/2023/TT-BYT](https://thuvienphapluat.vn/van-ban/The-thao-Y-te/Thong-tu-32-2023-TT-BYT-huong-dan-Luat-Kham-benh-chua-benh-593360.aspx) |
| Khám ở cơ sở nào, cơ sở đó có giấy phép hoạt động chưa? | Quảng cáo khám chữa bệnh được cho là phải ghi tên, địa chỉ, số giấy phép, giờ làm việc và phạm vi chuyên môn của cơ sở | [Nghị định 342/2025/NĐ-CP](https://thuvienphapluat.vn/phap-luat/yeu-cau-doi-voi-noi-dung-quang-cao-dich-vu-kham-benh-chua-benh-theo-nghi-dinh-3422025ndcp-la-gi-257898.html), [điểm mới](https://luatvietnam.vn/linh-vuc-khac/diem-moi-cua-nghi-dinh-342-2025-nd-cp-quy-dinh-chi-tiet-luat-quang-cao-883-107004-article.html) |
| Bệnh viện có cho làm ngoài giờ và dùng tên bệnh viện trên trang có dịch vụ không? | Bác sĩ bệnh viện công có thể đăng ký làm ngoài giờ nhưng không được trùng giờ | [Giải đáp khám ngoài giờ](https://thuvienphapluat.vn/phap-luat/bac-si-cua-benh-vien-cong-lap-co-duoc-dang-ky-kham-chua-benh-ngoai-gio-tai-phong-kham-tu-khong-843746-200672.html), [Luật Khám bệnh, chữa bệnh 2023](https://thuvienphapluat.vn/van-ban/The-thao-Y-te/Luat-15-2023-QH15-kham-benh-chua-benh-372143.aspx) |
| Có định khám từ xa hoặc tư vấn trả phí qua Zalo không? | Khám từ xa có điều kiện riêng và danh mục 50 bệnh, tình trạng bệnh | [Danh mục khám từ xa](https://thuvienphapluat.vn/lao-dong-tien-luong/50-benh-nao-nguoi-hanh-nghe-duoc-kham-chua-benh-tu-xa-17726.html), [điều kiện](https://lsvn.vn/dieu-kien-thuc-hien-ho-tro-kham-benh-chua-benh-tu-xa-tu-ngay-01-01-2024-1704885100-a139805.html) |
| Có thu tên, số điện thoại, triệu chứng qua biểu mẫu không? | Thông tin sức khỏe là dữ liệu nhạy cảm, cần đồng ý rõ ràng. Trước mắt nên đặt hẹn qua Zalo hoặc gọi, chưa làm biểu mẫu | [Luật 91/2025/QH15](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx), [Nghị định 356/2025](https://www.ey.com/vi_vn/technical/tax/tax-and-law-updates/nghi-dinh-so-356-2025-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-bao-ve-du-lieu-ca-nhan) |

---

## 7. Bác sĩ trả lời giúp em

1. Giấy phép hành nghề ghi phạm vi gì? Có chứng chỉ hoặc bằng về y học gia đình không?
2. Đã có nơi khám ngoài giờ chưa? Nếu có: tên cơ sở, địa chỉ, số giấy phép hoạt động, giờ khám.
3. Muốn làm dịch vụ nào trước trong 3 hướng ở mục 5?
4. Bệnh viện có đồng ý để tên bệnh viện trên trang có dịch vụ trả phí không?
5. Có ảnh chân dung và đoạn giới thiệu ngắn (năm tốt nghiệp, quá trình công tác) để đăng không?
6. Công cụ huyết áp dùng ngưỡng nào: 140/90 hay 130/80? **Đã trả lời: 130/80.**

Đợt 1 chỉ cần câu 6. Các câu còn lại dành cho Đợt 2.

---

## 8. Phạm vi kiểm tra

- **Đã làm:** tải 54 trang; dò chính tả tự động mọi trang; đọc kỹ 15 bài cũ; chụp 11 loại trang trên máy tính và điện thoại; thử công cụ huyết áp với 7 cặp số; kiểm tra 78 ảnh trong bài (đều mở được).
- **Chưa làm được:** xem số liệu Google Analytics và Search Console; đo tốc độ từ Việt Nam; đọc văn bản luật gốc; thử trên điện thoại thật (mới giả lập iPhone).
- **Không thuộc đợt này:** kiểm tra lại tính đúng của nội dung y khoa. Phần đó là việc duyệt của bác sĩ.
