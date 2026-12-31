# Nhật ký thay đổi – bacsi115.com

Ghi theo thứ tự mới nhất ở trên. Mỗi dòng ứng với một lần đưa lên web (PR gộp vào `main`) hoặc một phiên làm việc.

## 31/12/2026 – Chuyên đề Hậu môn nhân tạo: tách một bài thành 7 bài, chưa cài lên web thật
- **fd-bai-moi 1.13.0** (thay 1.12.0, chưa từng cài), nay có 39 bài. Bài lẻ trước đó thành bài mở đầu, giữ nguyên đường dẫn; thêm 6 bài: thay túi và da; ăn uống; hồi tràng ra da (mất nước, thuốc); biến chứng; sinh hoạt và tâm lý; đóng lại. Chuyên đề mới `/chuyen-de/hau-mon-nhan-tao/`, thêm 14 hình SVG, 71 tài liệu tham khảo khác nhau. 32 bài cũ trong gói không đổi.
  - Đọc thêm: ASCRS/SAGES 2022, NICE NG151, dự án MANUEL 2021, MISSTO 2025, bốn nghiên cứu ở Việt Nam. Bổ sung QĐ 3338/2013 vào danh mục (bản trước dùng ý này nhưng chưa liệt kê).
  - Liên kết sang bài chưa đăng trong chuyên đề tự hiện thành chữ thường.
  - Nút **Cập nhật bản nháp** nay gắn được bản nháp cũ vào chuyên đề (trước đó bài 1 bị nằm ngoài nếu đã nhập bản 1.12.0).
- **fd-bodymap 1.3.5** (thay 1.3.4): từ khóa tìm nhanh cho 7 bài. **theme 1.2.11** (thay 1.2.10): 7 ảnh chia sẻ.

## 31/12/2026 – Bài Hậu môn nhân tạo: chăm sóc, theo dõi, nhận biết biến chứng, chưa cài lên web thật
- **fd-bai-moi 1.12.0** (thay 1.11.1), nay có 33 bài: thêm một bài lẻ trong mục Tiêu hóa, `/kien-thuc-tieu-hoa/cham-soc-hau-mon-nhan-tao-theo-doi-bien-chung/`, 7 hình SVG, 50 tài liệu tham khảo. 32 bài cũ trong gói không đổi.
  - Biến chứng và thời điểm đóng theo Bộ Y tế (QĐ 4491/2016), chăm sóc tại nhà theo hướng dẫn của Anh, New Zealand, Hoa Kỳ, Canada vì chưa tìm thấy hướng dẫn riêng của Bộ Y tế.
  - Bài "Sau mổ ung thư đại tràng" đã đăng giữ nguyên; bài mới có liên kết sang bài đó.
- **fd-bodymap 1.3.4** (thay 1.3.3): từ khóa tìm nhanh cho bài mới. **theme 1.2.10** (thay 1.2.9): 1 ảnh chia sẻ.
- Phiếu nguồn và các điểm chờ bác sĩ xem: `_project/PHIEU_NGUON_HAU_MON_NHAN_TAO.md`. Bộ tệp cài vẫn ở `_wordpress/dist/kham-suc-khoe/`, gồm cả video và 6 bài khám sức khỏe.

## 23/12/2026 – Video giới thiệu mở đầu trang chủ, chưa cài lên web thật
- **theme 1.2.9** (thay 1.2.8): video 30 giây ở đầu trang chủ, hai bản dựng riêng cho điện thoại (4:5) và màn hình rộng (16:9). Fd-bodymap và fd-bai-moi không đổi.
  - Tự phát không tiếng ở lần vào đầu tiên; đã xem từ 10 giây hoặc bấm Đóng thì những lần sau thu gọn thành nút "Xem video giới thiệu (30 giây)". Có nút Tạm dừng, Bật nhạc, Đóng. Cuộn khỏi khung thì tự dừng.
  - Không tự phát khi máy đặt giảm chuyển động hoặc tiết kiệm dữ liệu. Bài viết và các trang khác không có video.
  - Chọn cách hiện hoặc tắt tại **Giao diện → Tùy biến → Video mở đầu trang chủ**. Trạng thái "đã xem" chỉ là một dấu trong trình duyệt của người xem (`localStorage`), không gửi đi đâu.
- Nội dung phim lấy từ những gì web đang có: Bản đồ sức khỏe, công cụ huyết áp AHA/ACC 2025, Tra cứu triệu chứng, kho bài viết. Không nêu tên bệnh viện, không quảng cáo dịch vụ khám. Nhạc nền tự soạn.
- Nguồn dựng phim: `_wordpress/video/` (`xuat.sh` kết xuất lại toàn bộ). Khi thay phim mới, tăng `FD_VIDEO_VER` trong `functions.php` để người đã xem được thấy bản mới.

## 23/12/2026 – Bác sĩ trả lời 4 điểm của chuyên đề Khám sức khỏe và tầm soát
- Giữ mốc siêu âm gan và AFP 6 tháng (điểm 2); giữ "đi khám ngay trong ngày" khi huyết áp từ 180/110 không triệu chứng (điểm 3); bỏ dòng tổng đài cai thuốc lá (điểm 4); sáng hôm lấy máu vẫn uống thuốc huyết áp (điểm 5).
- **fd-bai-moi 1.11.1** (thay 1.11.0): chỉ bài 4 và bài 6 đổi. Bản nháp chưa sửa được thay bằng nút **Cập nhật bản nháp**. Theme và fd-bodymap không đổi.

## 23/12/2026 – Chuyên đề Khám sức khỏe và tầm soát: 6 bản nháp, chưa cài lên web thật
- **fd-bai-moi 1.11.0** (thay 1.10.2), nay có 32 bài:
  - 6 bài mới trong mục Sức khỏe gia đình: khám định kỳ theo độ tuổi; đọc kết quả xét nghiệm; tầm soát ung thư; nguy cơ tim mạch; vắc xin người lớn; chuẩn bị đi khám. 14 hình SVG, chuyên đề mới `/chuyen-de/kham-suc-khoe-tam-soat/`.
  - Khung chính theo văn bản Việt Nam: Chỉ thị 17/CT-TTg, Thông tư 25/2026, QĐ 1983/2026 (yếu tố nguy cơ, bảng nguy cơ tim mạch), QĐ 1740/2026 (viêm gan B), QĐ 3898/2025 (vú), QĐ 3792/2024 (cổ tử cung, đọc cả 76 trang), sách lịch tiêm chủng 2026 của Hội Y học dự phòng; so sánh với WHO, USPSTF, Hội Ung thư Hoa Kỳ, ADA, ACC/AHA, AAFP, ACIP.
  - Ngày đăng của bản nháp giữ được cả giờ, để bài 1 đứng đầu các danh sách mới nhất. 26 bài cũ trong gói không đổi.
- **theme 1.2.8** (thay 1.2.7): menu làm sáng đúng mục Sức khỏe gia đình; ô chuyên đề lẻ cuối cùng ở trang chủ trải hết hàng; chỉnh khoảng cách trang mục; 6 ảnh chia sẻ.
- **fd-bodymap 1.3.3** (thay 1.3.2): thêm "Nguy cơ nhồi máu cơ tim, đột quỵ" vào nhóm Tim mạch và từ khóa tìm nhanh cho 6 bài.
- Diễn tập trên bản sao giống web thật, theo hai thứ tự cài: tạo 6 bản nháp, 41 bài đã đăng không đổi, bản nháp đã sửa tay không bị ghi đè. Thử trên Chrome và WebKitGTK.
- Đối chiếu 45 mã DOI với Crossref. Bảng so sánh Bộ Y tế với các nước và các điểm chờ bác sĩ xem: `_project/PHIEU_NGUON_KHAM_SUC_KHOE.md`. Bộ tệp và hướng dẫn: `_wordpress/dist/kham-suc-khoe/`.

## 23/12/2026 – Sửa hình đè chữ trên Safari, số liệu và mốc tuổi
- **Đã cài lên web thật 23/12/2026**, đính chính áp dụng lúc 17:45. Kiểm tra từ ngoài: 80 trang đều mở được, web thật hiển thị đúng trên WebKit cỡ điện thoại và iPad ngang.
- **theme 1.2.7**: thẻ bài viết có khung hình 4:3 cố định. Trước đây khung giãn theo ảnh và Safari (iPhone, iPad) đẩy ảnh lệch, đè lên chữ. Hình dọc hiện từ đầu hình, ảnh ngang hiện trọn vẹn. Sửa thêm lỗi tràn ngang ở danh sách tài liệu bài Tăng huyết áp trên Safari.
- **fd-bodymap 1.3.2**: mục "Ợ nóng, khó tiêu" đổi mốc nội soi từ "trên 55 tuổi" sang nữ từ 35, nam từ 40 khi khó tiêu (VNAGE 2022).
- **fd-bai-moi 1.10.2**: số liệu ung thư đại tràng tại Việt Nam theo GLOBOCAN 2024 (22.584 ca mắc, 10.990 ca tử vong). Nút **Áp dụng đính chính** chỉ thay đúng câu sai trong bài đã đăng.
- Từ nay thử giao diện trên cả Chrome và WebKitGTK (nhân Safari). Lần này quét 80 trang, không còn lỗi.

## 23/12/2026 – Đã cài và đăng 13 bài ung thư lên web thật
- Bác sĩ cài theme 1.2.6, fd-bodymap 1.3.1, fd-bai-moi và đăng 5 bài đại tràng, 8 bài dạ dày. Kiểm tra từ ngoài: 80 trang đều mở được, 13 bài khớp từng đoạn với gói 1.10.1, 13 bài cũ trong gói không đổi, đủ trong sơ đồ trang.

## 23/12/2026 – Bác sĩ trả lời 3 điểm của chuyên đề Ung thư dạ dày
- Đồng ý mốc sốt 38°C (điểm 35); bệnh viện có đủ xét nghiệm viêm gan B (điểm 28); khoa luôn có sẵn thuốc cho cơn đau đột xuất (điểm 32).
- **fd-bai-moi 1.10.1** (thay 1.10.0): bài 8 ghi rõ người dùng opioid đều đặn nên có thêm thuốc tác dụng nhanh theo đơn. Các bài khác, theme và fd-bodymap không đổi.

## 23/12/2026 – Ung thư dạ dày: thêm bài 7 và 8, cập nhật bài 2, 5, 6, chưa cài lên web thật
- **fd-bai-moi 1.10.0** (thay 1.9.0), nay có 26 bài:
  - Bài 7 "Hóa trị: tác dụng phụ, ăn uống và chăm sóc tại nhà" và bài 8 "Giai đoạn cuối: giảm đau, ăn uống và chăm sóc tại nhà", 9 hình SVG. Khung chính theo Bộ Y tế: QĐ 1514/2020, QĐ 1740/2026 (viêm gan B trước hóa trị), QĐ 1768/2026, Thông tư 26/2025; so sánh với WHO 2018, NICE, ESMO, MASCC, SITC, ASCO, FDA.
  - Bài 2 thêm đồng thuận Bangkok II 2026 và Đài Bắc II 2025, mục mới "Cả nhà có cần xét nghiệm cùng lúc?". Bài 5 và 6 thêm xét nghiệm viêm gan B và liên kết sang bài mới.
  - Bản nháp cũ của bài 2, 5, 6 được thay bằng nút **Cập nhật bản nháp lên phiên bản mới**. Mốc cập nhật nay có thể kèm giờ ("2026-12-23 12:00") để phân biệt hai phiên bản trong một ngày; `fdbn_import()` ghi lại giờ sau khi nhập vì plugin Core chỉ đọc được ngày.
- **fd-bodymap 1.3.1** (thay 1.3.0): từ khóa tìm kiếm cho hai bài mới; ô Tìm nhanh đưa trang chuyên đề lên đầu, xếp bài theo thứ tự trong chuyên đề và ưu tiên cụm khớp nguyên dấu ("bệnh trĩ" không còn lẫn "điều trị").
- **theme 1.2.6** (thay 1.2.5): 2 ảnh chia sẻ mới.
- Đối chiếu 154 mã DOI của cả gói bài với Crossref: mã nào cũng có thật, đúng bài.
- Phiếu nguồn thêm hai bảng so sánh và 19 điểm mới (số 28–46): `_project/PHIEU_NGUON_UNG_THU_DA_DAY.md`.

## 23/12/2026 – Chuyên đề Ung thư dạ dày: 6 bản nháp, chưa cài lên web thật
- **fd-bai-moi 1.9.0** (thay 1.8.0): 6 bài cho người lớn và người nhà (dấu hiệu và nguy cơ; vi khuẩn HP; viêm teo, chuyển sản ruột, loạn sản; tầm soát; chẩn đoán và điều trị; sau cắt dạ dày), 19 hình SVG, chuyên đề mới `/chuyen-de/ung-thu-da-day/`. Lấy phác đồ Bộ Y tế làm khung (QĐ 3127/2020, QĐ 1768/2026, QĐ 708/2015), so sánh với VNAGE 2022, JGCA 2025, Hàn Quốc 2024, CSCO 2023, MAPS III 2025, ACG 2025, ESMO và ASCO 2026. 18 bài cũ trong gói không đổi.
- **fd-bodymap 1.3.0** (thay 1.2.0): thêm Vi khuẩn HP, Viêm teo – chuyển sản ruột, Ung thư dạ dày và tên thường gọi; Tra cứu triệu chứng (mục Ợ nóng, khó tiêu) dẫn tới bài HP và bài dấu hiệu.
- **theme 1.2.5** (thay 1.2.4): 6 ảnh chia sẻ mới.
- Bộ tệp `_wordpress/dist/ung-thu-da-day/` gồm cả chuyên đề Ung thư đại tràng, dùng thay bộ trước. 27 điểm chờ bác sĩ xem và bảng so sánh Bộ Y tế với các nước: `_project/PHIEU_NGUON_UNG_THU_DA_DAY.md`.

## 23/12/2026 – Bổ sung khuyến cáo cho 5 bài Ung thư đại tràng, chưa cài lên web thật
- **fd-bai-moi 1.8.0** (thay 1.7.0): thêm hai hướng dẫn của Bộ Y tế (QĐ 2549/2018; QĐ 1768 ngày 18/6/2026 về dinh dưỡng), bảng so sánh hướng dẫn tầm soát, theo dõi polyp, vận động, tái khám; ESMO 2025–2026, ESGE 2024, BSG 2025, ACP 2023, JSCCR 2024, CSCO 2026, cảnh báo DPYD của FDA; 2 hình mới (cách cắt polyp, nhu cầu dinh dưỡng). 30 tài liệu tham khảo mới; 10 điểm mới chờ bác sĩ xác nhận (số 18–27 trong phiếu nguồn).
- Bản nháp của gói 1.7.0 được cập nhật bằng nút **Cập nhật bản nháp lên phiên bản mới**; bài đã đăng hoặc đã sửa tay không bị đụng tới. 13 bài cũ không đổi. theme và fd-bodymap giữ nguyên phiên bản.

## 22/12/2026 – Chuyên đề Ung thư đại tràng: 5 bản nháp, chưa cài lên web thật
- **fd-bai-moi 1.7.0:** 5 bài cho người lớn và người nhà (dấu hiệu và nguy cơ; tầm soát; polyp; chẩn đoán và điều trị; sau mổ), 14 hình SVG, chuyên đề mới `/chuyen-de/ung-thu-dai-trang/`. Khi nhập, plugin tự tạo chuyên đề; liên kết sang bài chưa đăng hiện thành chữ thường. Theo ACS 2026, NICE NG151 và NG12, NCCN 3.2026, ESMO, USMSTF, ESGE. 17 điểm chờ bác sĩ xác nhận: `_project/PHIEU_NGUON_UNG_THU_DAI_TRANG.md`.
- **fd-bodymap 1.2.0:** thêm Polyp đại tràng, Ung thư đại tràng và tên thường gọi vào nhóm Tiêu hóa; Tra cứu triệu chứng dẫn tới bài dấu hiệu.
- **theme 1.2.4:** hình trong thân bài rộng hết khung (trước đây thừa lề 40 px mỗi bên, chữ trong hình quá nhỏ trên điện thoại); bảng 2 cột vừa màn hình điện thoại; 3 chuyên đề xếp một hàng ở trang chủ; 5 ảnh chia sẻ.
- Bộ tệp: `_wordpress/dist/ung-thu-dai-trang/`.

## 22/12/2026 – Đợt 1 đã lên web thật
- Bác sĩ cài core 1.1.0, bodymap 1.1.0, giao diện 1.2.3 và sửa câu ở trang Miễn trừ trách nhiệm.
- Kiểm tra từ ngoài: 71 trang không lỗi, không neo hỏng, không tràn ngang ở 390 và 320 px, không lỗi JS; tệp công cụ trùng bản đã thử; bài Tăng huyết áp giữ nguyên nội dung.

## 22/12/2026 – Công cụ huyết áp chỉ theo AHA/ACC 2025; bộ tệp Đợt 1
- theme 1.2.3: bỏ dòng nhắc ESC 2024 trong công cụ. Bài Tăng huyết áp và các hình trong bài **giữ nguyên** (bác sĩ chốt).
- Bộ tệp `_wordpress/dist/dot-1/`: 3 zip đánh số (core 1.1.0, bodymap 1.1.0, giao diện 1.2.3) và hướng dẫn. Không cần cài lại fd-bai-moi (vẫn 1.6.0).

## 22/12/2026 – Thiết kế lại công cụ huyết áp theo AHA/ACC 2025, chưa cài lên web thật
- theme familydoctor 1.2.2 (thay 1.2.1): bảng phân loại trên trang dùng đúng số, tên mức và màu của hình trong bài Tăng huyết áp; dòng ứng với số đo được đánh dấu; lời khuyên lấy theo mục 2, 3, 7, 9, 10 của bài; thêm hướng dẫn đo đúng cách, mục tiêu điều trị, nguồn có DOI.
- Mức nặng: **trên** 180 và/hoặc **trên** 120 (bảng của AHA). Lời khuyên khẩn và danh sách dấu hiệu gọi 115 hiện từ 180 hoặc từ 120, theo mục 10 của bài.
- Thay các quy tắc cũ bên dưới: số dưới 110–119 nay là "khám sớm trong vài ngày"; số trên dưới 90 mới báo "Huyết áp thấp" (không thuộc bảng AHA/ACC); số dưới dưới 60 vẫn xếp theo bảng, kèm lưu ý.
- Ô nhập để trống lúc mở trang, không còn hiện kết quả của số mẫu.
- Đã thử 21.180 cặp số, không lệch bảng. Sửa thêm nút Menu tràn ngang ở màn hình 320 px.
- Bảng AHA và mốc đo tại nhà được đối chiếu qua kết quả tìm kiếm trên heart.org và ahajournals.org; chưa mở được toàn văn hướng dẫn từ máy này.

## 22/12/2026 – Công cụ huyết áp dùng ngưỡng 130/80 (bác sĩ chốt), chưa cài lên web thật
- theme familydoctor 1.2.1: phân loại theo AHA/ACC 2025: bình thường dưới 120/80; tăng 120–129 và số dưới dưới 80; độ 1 từ 130/80; độ 2 từ 140/90; nặng từ 180/120. Bỏ dòng "đang chờ bác sĩ duyệt lại", ghi rõ nguồn và khác biệt với ESC 2024.
- Lời khuyên đi khám giữ mốc cũ cho số cao: từ 160/100 khám trong vài ngày, số trên từ 180 hoặc số dưới từ 110 khám trong ngày. "Huyết áp thấp": số trên dưới 90, hoặc số dưới dưới 60 khi số trên dưới 130.
- Số điền sẵn đổi từ 120/80 sang 115/75, vì 120/80 nay thuộc độ 1.

## 22/12/2026 – Đợt 1 chỉnh sửa: xong trên bản thử, chưa cài lên web thật
- **theme familydoctor 1.2.0:** công cụ huyết áp không còn báo "Huyết áp thấp" khi số trên cao (185/55 → độ 3); trang Sức khỏe gia đình (`category-suc-khoe-gia-dinh.php`); Tra cứu bệnh lý liệt kê toàn bộ bài theo chuyên khoa; trang Triệu chứng dẫn tới 16 triệu chứng của công cụ; menu Triệu chứng mở thẳng công cụ; "Bệnh lý được quan tâm" gồm 6 bệnh gia đình hay gặp; mục lục không đánh số hai lần; số trang hiện tại đọc được; 22 ảnh chia sẻ ở `assets/og/` (nguồn: `_wordpress/brand/anh_chia_se.js`).
- **family-doctor-core 1.1.0:** `includes/family.php` gồm nhóm bài gia đình (không gắn thêm chuyên mục để giữ URL), mô tả mặc định cho trang chưa có mô tả, sửa dữ liệu tổ chức trong Rank Math, thay "Bài 2", "Bài 4" bằng tên bài khi hiển thị. `setup.php` tự tạo lại đường dẫn `/bac-si/…` nếu bị mất sau khi tắt rồi bật plugin.
- **fd-bodymap 1.1.0:** túi mật và hai thận về đúng chỗ; bỏ nhãn "Đang biên soạn", bệnh chưa có bài thì không hiện (thay quyết định trước đó); thêm cột Tra cứu theo triệu chứng; ô Tìm nhanh hiểu tên thường gọi (cao huyết áp, tiểu đường, tai biến…); tăng độ đậm nhãn; dấu chữ "ĐỀ" ở tiêu đề không còn bị cắt.
- Đã thử: 71 địa chỉ mở được, không có liên kết hoặc neo hỏng; máy tính và điện thoại không tràn ngang; tắt riêng core hoặc bodymap trang vẫn chạy.
- Chờ bác sĩ: duyệt 8 bài, sửa một câu ở trang Miễn trừ trách nhiệm.

## 22/12/2026 – Rà soát toàn trang, lập kế hoạch chỉnh sửa
- Chủ website đổi mục tiêu: y học gia đình, người đọc là bệnh nhân và người nhà, tạo nhóm khách cho công việc bác sĩ gia đình (thay quyết định 15/12 về tạo lead).
- Kế hoạch: `_project/KE_HOACH_CHINH_SUA_WEB.md` (37 mục, 4 đợt). Chưa sửa gì trên web thật.
- Lỗi cần sửa trước: công cụ huyết áp báo 185/55 là "Huyết áp thấp" (`themes/familydoctor/assets/js/main.js`); túi mật trên Bản đồ sức khỏe nằm ở cẳng tay (`fd-bodymap/assets/body.svg`: `rotate(-20 146 252)` cộng với `transform-box:fill-box`).
- Trước đó cùng ngày: thêm chuyên mục Thận – Tiết niệu, chuyển bài Bệnh thận mạn sang; 4 bài Đợt 3 đã đăng, đã kiểm tra từ ngoài.

## 21/12/2026 – Đợt 3: 4 bài bác sĩ gia đình (bản nháp, chưa đăng); sửa lỗi FAQ mất chữ
- fd-bai-moi 1.5.0: thêm bản nháp Đau thắt lưng – thoát vị đĩa đệm, Bệnh gút, Bệnh tuyến giáp, Bệnh thận mạn; 15 hình SVG mới. Theo NICE NG59/NG219/NG145/NG203, WHO 2023, ACR 2020, KDIGO 2024, ATA.
- fd-bodymap 1.0.6: gắn liên kết Đau thắt lưng cấp, Thoát vị đĩa đệm, Gút, Bệnh tuyến giáp (chỉ hiện khi bài đã đăng).
- family-doctor-core 1.0.1: `preg_split('/\R/')` thiếu cờ `u` cắt đôi chữ "ễ" (byte 0x85), làm mất câu trả lời FAQ, dòng tóm tắt, tài liệu. Trên web thật: Cúm mùa mất 3/5 câu trả lời FAQ, Viêm quanh khớp vai mất 1. Thêm `FDC_SETUP_VERSION` để cập nhật không chạy lại thiết lập một lần.
- Chi tiết và danh sách cần bác sĩ kiểm tra: `_wordpress/HUONG_DAN_BAI_UU_TIEN.md`, mục Đợt 3.

## 07/12/2026 – Bài “Sỏi túi mật” (gói bàn giao của chủ website) – CHỜ DUYỆT, chưa đăng
- Thêm `_tools/wp_new_articles.py` + `_tools/content/…md` (nguồn bài), nối vào `export_wp_content.py`; bài vào `articles.json` với `draft_only` (luôn bản nháp, không có người duyệt/ngày duyệt).
- Công cụ nhập của plugin: tôn trọng `draft_only` kể cả khi chọn “Đăng ngay”; cho phép bài không thuộc chuyên đề.
- Chuyên mục: Gan mật tụy (`gan-mat-tuy`). Hình WebP 4 tệp đặt ở `assets/img/soi-tui-mat/` (gói hình của plugin).
- Không dùng JSON-LD kèm gói (tác giả là Tổ chức, trùng với schema của plugin); plugin tự xuất MedicalWebPage + FAQPage.
- Cần xác minh trước khi đăng: 5 tài liệu tham khảo (có 2 mục đề năm 2026), nội dung điều trị được bác sĩ duyệt; ảnh OG trong gói là địa chỉ giữ chỗ.

## 04/12/2026 (tối muộn) – Đăng 6 trang, hồ sơ tên miền xong
- Chủ dự án đăng 6 trang giới thiệu/chính sách trên bản thử; đã kiểm tra: 200, nội dung đúng, sơ đồ trang đủ, liên kết nội bộ không lỗi.
- Phát hiện trang khung `/tai-lieu-tham-khao/` bị đăng nhầm (còn dòng “[Bản nháp…]”); đã gỡ về Draft, sơ đồ trang sạch.
- Chủ dự án báo **hồ sơ tên miền bacsi115.com đã xong** (chưa kiểm tra được từ bên ngoài).
- Sao lưu hằng ngày đã chạy (JetBackup 5 bản); TTL DNS đọc được 300 giây; Google signals đã tắt; 2FA iNET xong.
- Còn: thử khôi phục sao lưu (05/12 sau 01:10), 2FA GitHub/WordPress, trả lời của iNET về SiteVox Pro và tập lệnh `_osh`/`_rum`, canonical khi công khai.

## 04/12/2026 (khuya) – iNET trả lời tiếp
- Máy chủ ở **Việt Nam**. Hosting chặn theo **hành vi**, không theo số yêu cầu (khớp các lần bị chặn tạm khi kiểm tra dồn dập).
- Đổi tên miền chính **không xóa dữ liệu**. Có **Addon tên miền** và **Alias Domain**; mỗi tên miền cần SSL riêng.
- **Cảnh báo:** tên miền `bacsi115.com` trong tài khoản iNET đang “Chờ bổ sung hồ sơ”. Thêm vào điều kiện ra mắt (mục 0, Phần 1).
- Chủ dự án quyết định chưa đổi tên miền chính cho đến khi sẵn sàng.

## 04/12/2026 (tối) – iNET trả lời 5 câu hỏi
- Có chức năng **Đổi tên miền chính** (tên miền cũ không còn trỏ về hosting; không có hướng dẫn thêm tên miền hay nhân bản site → sẽ không còn bản thử sau ra mắt). SSL Let's Encrypt qua portal, chỉ cấp khi DNS đã trỏ về hosting.
- Chưa xác nhận: vị trí máy chủ, tường lửa/giới hạn yêu cầu, vị trí lưu bản sao lưu → tạo ticket.
- Viết lại `HUONG_DAN_RA_MAT.md` mục 3.2 thành trình tự từng bước (đặt `WP_HOME`/`WP_SITEURL` trước, đổi tên miền chính, DNS, SSL) kèm quay lui.

## 04/12/2026 (chiều) – Sau khi chủ dự án sửa cài đặt
- Đã đúng (xác nhận bằng yêu cầu bỏ qua bộ nhớ đệm): ngôn ngữ vi, og:locale vi_VN, trang thường không còn Article/Person, không còn `http://staging`.
- Lưu ý: bộ nhớ đệm LiteSpeed khiến kết quả kiểm tra cũ hiện lại; thêm `?v=` khi kiểm tra.
- Lỗi: địa chỉ tác giả `/bac-si/…` 404 trên staging vì luật đường dẫn vẫn là `/author/`. Sửa trong plugin bằng luật riêng và bộ lọc liên kết, chuyển hướng 301 từ `/author/`.
- Còn lại: tiêu đề 404 “Page Not Found” (đặt trong Rank Math); thẻ canonical (kiểm tra khi công khai).

## 04/12/2026 – Rà soát toàn bộ website thật và bản thử
- Website thật (GitHub Pages): 19/19 địa chỉ trả 200, không đổi.
- Bản thử: 19/19 địa chỉ 200; 6 trang nháp đúng là 404 với khách; không còn `http://` lẫn trong trang chủ.
- Phát hiện: (1) ngôn ngữ site đang là en-US (html lang, og:locale, inLanguage, tiêu đề 404/tìm kiếm tiếng Anh); (2) chưa thấy thẻ canonical ở mọi trang bản thử (cần kiểm tra khi công khai); (3) trang thường nhận schema Article/Person của Rank Math; (4) hồ sơ tác giả vẫn ở /author/ và lộ tên đăng nhập, ?author=1 chuyển tới trang tác giả; (5) trường Website của hồ sơ người dùng còn http://staging.
- Plugin: đặt lại tiền tố tác giả /bac-si/ sau Rank Math, đổi nicename theo tên hiển thị, chặn ?author=N với khách, thêm mô tả cho chuyên mục Tiêu hóa.

## 02/12/2026 (đêm) – Nhận diện thương hiệu phương án B (nhà + chữ thập)
- Chủ dự án chọn phương án B, kèm tên “Family Doctor”.
- Thêm `_wordpress/brand/`: logo, logo bản chữ trắng, favicon (nét dày cho cỡ 16 px), biểu tượng iOS 180 px, `logo-512.png` (cho Rank Math), `og-default.png` 1200×630.
- Theme: logo ở đầu trang và chân trang, favicon SVG + PNG 32, apple-touch-icon, ảnh chia sẻ mặc định (bộ lọc Rank Math; cần kiểm chứng trên bản thử).

## 02/12/2026 (tối) – Soạn nháp 6 trang giới thiệu/chính sách và cập nhật Chính sách bảo mật
- Thêm `_tools/wp_new_pages.py` (nội dung), nối vào `export_wp_content.py` và công cụ nhập của plugin (trang mới luôn là bản nháp; Chính sách bảo mật được cập nhật có mục Google Analytics 4).
- Thêm `_project/NOI_DUNG_TRANG_DE_DUYET.md` để chủ website đọc và quyết định 6 điểm.
- Chỉ dùng thông tin chủ website đã cung cấp; không thêm học vị, chức danh, email, địa chỉ.

## 02/12/2026 (chiều) – Rà soát sau khi cài Rank Math trên bản thử
- Rank Math hoạt động: tiêu đề và mô tả SEO của 14 bài đúng; sitemap_index.xml, post/page/category-sitemap có; bản thử vẫn noindex.
- Phát hiện: (1) trang `/ung-ho/` nằm trong sơ đồ trang dù noindex; (2) bài thiếu BreadcrumbList; (3) trang chủ khai báo chủ sở hữu là Person, spec yêu cầu Organization; (4) chưa thấy thẻ canonical (có thể do noindex, cần kiểm tra lại khi công khai).
- Plugin: đặt `rank_math_robots = noindex` cho trang ủng hộ; xuất BreadcrumbList khi plugin SEO không xuất. Thêm `family-doctor-core-nhe.zip` (52 KB, không kèm gói hình).

## 02/12/2026 – Bản thử WordPress đã chạy, tài liệu ra mắt (chưa đưa lên web)
- Chủ dự án cài theme và plugin lên `staging.bacsi115.com`; nhập 14 bài và 4 trang; 19/19 địa chỉ cũ trả 200 trên bản thử (kiểm tra từ bên ngoài, có giãn cách yêu cầu).
- Plugin: thêm nút “Cài hình minh họa” (tự giải nén, không cần OnePanel).
- Thêm `_project/HUONG_DAN_RA_MAT.md`: điều kiện trước ra mắt, cấu hình Rank Math, đổi DNS, SSL, Search Console, quay lui.
- Ghi nhận: lỗi 403/404/504 tạm thời trên bản thử (không có lỗi PHP trong nhật ký lỗi); chưa xác định nguyên nhân chắc chắn.

## 29/11/2026 – Tuần 2: theme và plugin WordPress (chưa đưa lên web)
- Thêm `_wordpress/plugins/family-doctor-core` (plugin) và `_wordpress/themes/familydoctor` (theme).
- Thêm `_tools/export_wp_content.py` xuất 14 bài và 4 trang sang JSON để nhập (nội dung, ngày, SEO, tóm tắt, FAQ, tài liệu giữ nguyên).
- Thêm `_wordpress/build_zips.py`, `_wordpress/dist/*.zip`, `_wordpress/HUONG_DAN_CAI_DAT.md`.
- Chỉnh `--muted` của theme từ `#64748B` thành `#5B6B80` để chữ phụ trên nền nhạt đạt tỉ lệ tương phản ≥ 4,5 (đã tính).
- Không thay đổi mã nguồn hay nội dung website GitHub Pages.

## 29/11/2026 – Tuần 1: kiến trúc và thiết kế (chưa đưa lên web)
- Ghi nhận 7 quyết định của chủ dự án (WordPress, navy, người duyệt, GA4…) vào `PROJECT_STATUS.md`.
- Thêm `WORDPRESS_ARCHITECTURE.md`, `SITEMAP.md`, `DESIGN_SYSTEM.md`.
- Thêm bản phác thảo `mockups/` (trang chủ, trang bài; HTML và ảnh chụp máy tính, điện thoại).
- Thêm `PHIEU_DUYET_NOI_DUNG_Y_KHOA.xlsx` (và `.csv`), 165 dòng.
- Bổ sung rủi ro WordPress R16–R21 vào `MIGRATION_RISK_REPORT.md`.
- Không thay đổi mã nguồn hay nội dung website.

## 28/11/2026 – Phase Zero (audit, chưa đưa lên web)
- Thêm thư mục `_project/` gồm các tài liệu audit V2.0: `AUDIT_REPORT.md`, `CURRENT_ARCHITECTURE.md`, `URL_INVENTORY.csv`, `CONTENT_INVENTORY.csv`, `MIGRATION_RISK_REPORT.md`, `PROJECT_STATUS.md`, `CHANGELOG.md`, `NEXT_STEPS.md`.
- Không thay đổi mã nguồn hay nội dung website.

## Lịch sử trước V2.0 (tóm tắt từ Git)
| Ngày | PR | Nội dung |
|---|---|---|
| 28/11/2026 | #10 | Gộp chuyên đề trĩ vào “Bệnh lý hậu môn – trực tràng” (8 bài, URL giữ nguyên); trang chủ đơn giản, dễ đọc hơn |
| 28/11/2026 | #9 | Bài “Rò hậu môn (mạch lươn)” kèm infographic và 5 hình minh họa |
| 28/11/2026 | #8 | Khu vực ủng hộ tác giả (chân trang, trang `/ung-ho/` noindex) |
| 23/11/2026 | #7 | Thiết kế lại “Premium Medical × Natural Healthcare”; thông tin bác sĩ; trang chính sách; SEO (canonical, JSON-LD, sitemap) |
| 23/11/2026 | #6 | Thiết kế lại giao diện |
| 23/11/2026 | #5 | Chuyên đề bệnh trĩ (7 bài); trang tổng quan Kiến thức tiêu hóa |
| 22/11/2026 | #4 | Hình y khoa thật (Wikimedia) và hình vẽ chi tiết cho GERD |
| 17/11/2026 | #3 | 12 hình minh họa cho chuyên đề GERD |
| 17/11/2026 | #2 | Chuyên đề GERD (6 bài) và trang tổng quan |
| 16/11/2026 | #1 | Website Family Doctor ban đầu (`index.html`); tên miền `bacsi115.com` (CNAME) |

## 13/12/2026 — Đổi DNS, bacsi115.com chạy WordPress
- DNS `@` A → 202.92.6.37, `www` CNAME → bacsi115.com; SSL Let's Encrypt cấp qua OnePanel (SSL Certificates).
- mu-plugin `fd-dia-chi-ra-mat.php` (bản lưu ở `_wordpress/mu-plugins/`) đặt địa chỉ theo tên miền, sửa đường dẫn wp-content và JSON-LD Rank Math.
- Kiểm tra: 19 URL cũ đều 200, http→https và www→gốc đúng. Site còn noindex, chờ bỏ sau khi xem điện thoại.

## 15–16/12/2026 — Bài sỏi túi mật, kế hoạch lên bài, trang chủ v4, kiểm tra sau ra mắt
- 15/12: bài "Sỏi túi mật" đã đăng (200, index, canonical, MedicalWebPage/FAQPage/BreadcrumbList), đã yêu cầu lập chỉ mục.
- Kế hoạch lên bài và rà soát chiến lược nội dung (`KE_HOACH_LEN_BAI.md`, `RA_SOAT_CHIEN_LUOC_NOI_DUNG.md`); bản nháp và hình cho bài cắt túi mật nội soi (chưa đăng, còn 9 chỗ chờ bác sĩ xác nhận).
- Trang chủ v4 (bản đồ chín vùng của bụng): phác thảo `_project/mockups/v4/` và theme con `_wordpress/themes/familydoctor-v4` (gói `dist/familydoctor-v4-theme.zip`). Chưa cài, chưa kích hoạt; hướng dẫn xem thử ở `_wordpress/HUONG_DAN_XEM_THU_TRANG_CHU_V4.md`.
- 16/12 09:00: kiểm tra sau ra mắt từ bên ngoài. 20 URL đúng, canonical/robots/sitemap/JSON-LD đạt, không còn tham chiếu staging, staging noindex. Thiếu header bảo mật (HSTS…) — xem `KIEM_TRA_SAU_RA_MAT.md`.
