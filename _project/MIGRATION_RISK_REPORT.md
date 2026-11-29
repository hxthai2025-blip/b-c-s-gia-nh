# Báo cáo rủi ro khi chuyển đổi – bacsi115.com

**Ngày:** 28/11/2026
**Phạm vi:** các rủi ro với nội dung, URL và thứ hạng tìm kiếm khi nâng cấp lên V2.0.

**Thang đánh giá:**
- **Khả năng xảy ra (K):** Thấp, Trung bình, Cao.
- **Mức ảnh hưởng (A):** Thấp, Trung bình, Cao.

## 1. Tài sản cần bảo vệ

- **19 URL trong sitemap:** trang chủ, `/kien-thuc-tieu-hoa/`, 14 bài và 3 trang chính sách. Danh sách đầy đủ trong `URL_INVENTORY.csv`.
- **Nội dung 14 bài:** văn bản, FAQ, tài liệu tham khảo, ngày đăng và cập nhật, tác giả.
- **Hình ảnh** trong `assets/img/`, gồm cả thông tin ghi nguồn và giấy phép của ảnh Wikimedia.
- **Metadata:** title, description, canonical, Open Graph và JSON-LD của từng trang.
- **19 tóm tắt bệnh và 7 mục** trong `index.html`. Hiện không lập chỉ mục được, nhưng có người đọc và có thể đã được lưu hoặc chia sẻ dưới dạng `#...`.
- **Lịch sử Git** của toàn bộ thay đổi, tính từ 16/11/2026.

## 2. Ma trận rủi ro

| # | Rủi ro | K | A | Biện pháp giảm thiểu |
|---|---|---|---|---|
| R1 | **Đổi URL của bài đang được lập chỉ mục** trong khi GitHub Pages không có chuyển hướng 301 thật | Trung bình (nếu áp dụng nguyên quy ước URL mới của spec) | **Cao** | **Không đổi URL 14 bài.** Quy ước mới (`/benh-ly/...`) chỉ dùng cho trang **mới**. Nếu bắt buộc đổi, phải đặt Cloudflare (miễn phí) để có 301 và lập bảng ánh xạ 1-1 được duyệt. |
| R2 | Đổi nơi đăng (từ “Deploy from branch” sang GitHub Actions) làm mất tên miền riêng hoặc trang tạm hiển thị 404 | Trung bình | Cao | Giữ tệp `CNAME` trong kết quả build. Đổi vào giờ ít truy cập. Kiểm tra ngay bằng curl 19 URL. Có sẵn cách quay lui: chuyển lại “Deploy from branch”. |
| R3 | Vô tình gắn `noindex` hoặc sai `canonical` trên trang thật sau khi đổi bộ build | Thấp | Cao | Kiểm tra tự động trong CI: mọi URL trong sitemap phải có `index, follow` và canonical bằng chính URL đó. Chặn đăng nếu sai. |
| R4 | Chuyển bài từ docx/Python sang Markdown làm **sai lệch nội dung y khoa** (mất bảng, mất chữ đậm, sai FAQ, sai tài liệu) | Trung bình | **Cao** | So sánh văn bản trước và sau theo từng bài (diff chữ thuần), số mục H2, số FAQ, số tài liệu. Chủ site duyệt từng bài. |
| R5 | Mất **ngày đăng gốc** (bị ghi đè bằng ngày chuyển đổi) | Trung bình | Trung bình | Ghi ngày trong front matter lấy từ `CONTENT_INVENTORY.csv`. Không dùng ngày commit để tính. |
| R6 | Trang tĩnh mới cho 16 bệnh và 7 mục đăng nội dung **chưa được duyệt y khoa**, nay Google lập chỉ mục được | Cao (nếu chuyển nguyên trạng) | **Cao** | Chỉ đăng trang mới khi đã được người duyệt chuyên môn chấp thuận. Trước đó để `noindex` hoặc giữ dạng hiện tại. |
| R7 | Liên kết `#bai-<id>` và `#<view>` cũ (đã chia sẻ qua Zalo hoặc Facebook) bị gãy | Trung bình | Thấp | Giữ đoạn JavaScript trên trang chủ chuyển `#...` sang URL mới tương ứng. |
| R8 | Thông tin tác giả hoặc người duyệt bị **ghi sai hay tự suy diễn** khi làm trang hồ sơ | Thấp | **Cao** (uy tín, pháp lý) | Chỉ dùng dữ liệu chủ site cung cấp bằng văn bản. Trường chưa có thì để trống, không điền thay. |
| R9 | Mất quyền quản trị vì tài khoản GitHub bị chiếm hoặc khóa | Thấp | Cao | Bật xác thực 2 lớp (2FA). Lưu mã khôi phục. Thêm một quản trị viên dự phòng tin cậy. Sao lưu repo định kỳ ra nơi khác. |
| R10 | Thêm GA4 hoặc Clarity làm lộ thông tin sức khỏe (nội dung câu hỏi, triệu chứng đã chọn, nhật ký huyết áp) | Trung bình | Cao | Không gửi nội dung ô nhập, triệu chứng hay số đo cho analytics. Che (mask) toàn bộ ô nhập trong Clarity, hoặc không dùng Clarity. Cập nhật Chính sách bảo mật trước khi bật. |
| R11 | Đổi màu thương hiệu làm logo, ảnh OG và favicon không đồng bộ | Trung bình | Thấp | Làm lại trọn bộ tài sản thương hiệu trong cùng một đợt. |
| R12 | Sửa nhiều cùng lúc nên khó tìm nguyên nhân khi thứ hạng giảm | Trung bình | Trung bình | Chia nhỏ từng đợt. Ghi `CHANGELOG.md`. Theo dõi Search Console 2–4 tuần sau mỗi đợt lớn. |
| R13 | Bộ build phụ thuộc pandoc, bs4, Pillow, khó chạy lại trên máy khác | Trung bình | Thấp | Cố định phiên bản trong GitHub Actions (`requirements.txt`). Sau khi chuyển sang Markdown thì bỏ được pandoc. |
| R14 | CMS (Decap) không đủ dễ dùng với bác sĩ trên điện thoại | Trung bình | Trung bình | Thử nghiệm ở tuần 1 với chính người dùng thật. Phương án dự phòng: WordPress (chấp nhận chi phí và công bảo trì). |
| R15 | Không có số liệu trước thay đổi nên không đo được tác động | Cao | Trung bình | Xuất báo cáo Hiệu suất của Search Console (truy vấn, trang, lượt hiển thị) **trước** khi bắt đầu. Bật GA4 sớm. |

## 2b. Rủi ro riêng của WordPress (bổ sung 29/11/2026, sau quyết định chọn WordPress)

Với WordPress trên hosting riêng, **R1 giảm** (có chuyển hướng 301 thật qua Rank Math), **R2 và R14 không còn áp dụng**. Phát sinh thêm:

| # | Rủi ro | K | A | Biện pháp giảm thiểu |
|---|---|---|---|---|
| R16 | Đường dẫn tĩnh WordPress sinh URL khác URL cũ (thêm `/category/`, thêm cấp chuyên đề, slug tự đổi dấu) | Trung bình | **Cao** | Cấu hình `/%category%/%postname%/`, slug chuyên mục `kien-thuc-tieu-hoa`, mỗi bài một chuyên mục. Kiểm tra tự động 19 URL trên staging trước khi đổi DNS. |
| R17 | Staging bị Google lập chỉ mục (trùng nội dung) | Trung bình | Trung bình | Bật mật khẩu cho staging và “Ngăn công cụ tìm kiếm lập chỉ mục”. **Tắt tùy chọn này trên production ngay khi ra mắt** (đưa vào danh sách kiểm tra). |
| R18 | Lỗ hổng bảo mật từ plugin hoặc tài khoản quản trị | Trung bình | Cao | Ít plugin, tự cập nhật bản vá, 2FA, giới hạn đăng nhập, tắt sửa tệp trong trang quản trị, sao lưu hằng ngày. |
| R19 | Hiệu năng kém hơn site tĩnh (LCP tăng) | Trung bình | Trung bình | Page cache, theme không jQuery, đo Lighthouse trên staging. Không ra mắt nếu kém hơn số đo hiện tại. |
| R20 | Mất ảnh cũ hoặc ảnh OG do đổi đường dẫn | Trung bình | Trung bình | Giữ nguyên thư mục `/assets/img/` trên host mới. |
| R21 | Chi phí và gia hạn hosting bị quên, site ngừng hoạt động | Thấp | Cao | Bật tự gia hạn, lưu thông tin nhà cung cấp trong `DEPLOYMENT_GUIDE.md`. Giữ GitHub Pages làm phương án dự phòng. |

## 3. Việc bắt buộc trước khi chuyển đổi

1. Lưu bản chụp hiện trạng:
   - Tag Git `pre-v2-2026-11-28` trên `main`.
   - Tệp zip toàn bộ repo, lưu ngoài GitHub.
2. Lưu `URL_INVENTORY.csv` và `CONTENT_INVENTORY.csv` làm chuẩn so sánh sau chuyển đổi.
3. Xuất dữ liệu Search Console. Việc này cần chủ site làm vì Claude Code không truy cập được.
4. Lưu ảnh chụp màn hình và kết quả Lighthouse hiện tại làm mốc so sánh.

## 4. Điều kiện nghiệm thu (chống mất SEO)

- [ ] 19/19 URL trong sitemap cũ trả 200, cùng nội dung chính, cùng canonical.
- [ ] Không URL nào cũ trả 404. Không trang nào trên site thật bị `noindex` ngoài ý muốn.
- [ ] Title và description không đổi, trừ những thay đổi đã được duyệt.
- [ ] Ngày đăng gốc được giữ nguyên.
- [ ] 0 liên kết nội bộ hỏng.
- [ ] Sitemap hợp lệ, gồm cả URL mới.
- [ ] Ảnh và ghi nguồn ảnh còn đầy đủ.
- [ ] Bản cũ vẫn khôi phục được trong vòng 10 phút: quay lui bằng `git revert` hoặc đổi lại nơi đăng.
