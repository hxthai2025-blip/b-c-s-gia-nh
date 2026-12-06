"""Nội dung các trang giới thiệu và chính sách cho bản WordPress (BẢN NHÁP để chủ website duyệt).

Nguyên tắc: chỉ dùng thông tin chủ website đã cung cấp. Không ghi học hàm, học vị, chứng chỉ, năm kinh nghiệm,
địa chỉ, email hay số liệu chưa được xác minh. Chủ website đọc, sửa rồi mới đăng.

draft_only = True      → luôn nhập ở dạng bản nháp, kể cả khi chọn "Đăng ngay" trên bản thử.
replace_if_missing     → cập nhật trang đã có nếu nội dung hiện tại chưa chứa chuỗi này.
"""

ZALO = "https://zalo.me/0935498866"

PAGES = [
    dict(
        slug="gioi-thieu", title="Giới thiệu", draft_only=True,
        excerpt="Family Doctor là website kiến thức sức khỏe tiếng Việt dành cho người bệnh và gia đình, giúp bạn hiểu đúng bệnh và chăm sóc đúng cách.",
        seo_title="Giới thiệu Family Doctor | Family Doctor",
        seo_description="Family Doctor là website kiến thức sức khỏe tiếng Việt, miễn phí, không quảng cáo thuốc. Mỗi bài có tác giả, ngày cập nhật và tài liệu tham khảo.",
        content=f"""<h2>Family Doctor là gì?</h2>
<p>Family Doctor (bacsi115.com) là website giáo dục sức khỏe bằng tiếng Việt, dành cho người bệnh và gia đình. Mỗi bài viết giải thích một bệnh hoặc một vấn đề sức khỏe bằng ngôn ngữ dễ hiểu, nói rõ dấu hiệu cần đi khám và cách chăm sóc đúng.</p>
<p>Hiện website tập trung vào chuyên mục Tiêu hóa, gồm trào ngược dạ dày – thực quản (GERD), bệnh trĩ và rò hậu môn. Các chuyên mục khác sẽ được thêm dần khi nội dung đã được biên soạn và duyệt chuyên môn.</p>

<h2>Chúng tôi cam kết</h2>
<ul>
<li><b>Miễn phí và không quảng cáo thuốc.</b> Website không nhận tài trợ để đưa thông tin về sản phẩm vào bài viết.</li>
<li><b>Nói rõ ai viết, viết khi nào.</b> Mỗi bài ghi tác giả, ngày đăng và ngày cập nhật.</li>
<li><b>Có nguồn tham khảo.</b> Mỗi bài liệt kê tài liệu tham khảo ở cuối bài.</li>
<li><b>Nói rõ khi nào cần đi khám,</b> kể cả các dấu hiệu cần gọi cấp cứu 115.</li>
<li><b>Không thay thế bác sĩ.</b> Nội dung chỉ để hiểu biết và chuẩn bị cho buổi khám, không dùng để tự chẩn đoán hay tự điều trị.</li>
</ul>

<h2>Ai thực hiện?</h2>
<p>Bác sĩ phụ trách nội dung là <b>BS. Thái Hoàng</b>, Khoa Ngoại tổng hợp, Bệnh viện Nhân dân 115. Xem thêm tại trang <a href="/doi-ngu-chuyen-mon/">Đội ngũ chuyên môn</a> và cách làm việc tại <a href="/quy-trinh-bien-tap/">Quy trình biên tập</a>.</p>

<h2>Website không làm gì?</h2>
<ul>
<li>Không chẩn đoán bệnh hay kê đơn thuốc qua mạng.</li>
<li>Không lưu hồ sơ bệnh án, không bán thuốc hay thực phẩm chức năng.</li>
<li>Không thu thập thông tin sức khỏe cá nhân của người đọc.</li>
</ul>

<h2>Liên hệ và ủng hộ</h2>
<p>Góp ý, báo sai sót hoặc đề xuất chủ đề: xem trang <a href="/lien-he/">Liên hệ</a>. Nếu thấy nội dung hữu ích, bạn có thể <a href="/ung-ho/">ủng hộ tác giả</a> một cách tự nguyện. Việc ủng hộ không ảnh hưởng đến nội dung.</p>""",
    ),
    dict(
        slug="doi-ngu-chuyen-mon", title="Đội ngũ chuyên môn", draft_only=True,
        excerpt="Thông tin về bác sĩ phụ trách nội dung và duyệt chuyên môn của Family Doctor.",
        seo_title="Đội ngũ chuyên môn | Family Doctor",
        seo_description="Bác sĩ phụ trách nội dung Family Doctor: BS. Thái Hoàng, Khoa Ngoại tổng hợp, Bệnh viện Nhân dân 115.",
        content="""<h2>BS. Thái Hoàng</h2>
<p><b>Khoa Ngoại tổng hợp, Bệnh viện Nhân dân 115</b></p>
<p><b>Vai trò tại Family Doctor:</b> tác giả và bác sĩ phụ trách nội dung; duyệt chuyên môn các bài viết.</p>
<p>Hiện một bác sĩ đảm nhiệm cả hai vai trò soạn bài và duyệt chuyên môn. Vì vậy, khi bài đã được duyệt, website ghi trung thực là <b>“Tác giả và duyệt chuyên môn”</b> cùng ngày duyệt, thay vì trình bày như hai người khác nhau.</p>
<p><a href="/kien-thuc-y-khoa/">Xem các bài viết</a></p>

<h2>Bổ sung thành viên</h2>
<p>Khi có thêm bác sĩ cùng tham gia biên soạn hoặc duyệt bài, thông tin của họ chỉ được thêm vào trang này sau khi đã được xác minh.</p>""",
    ),
    dict(
        slug="quy-trinh-bien-tap", title="Quy trình biên tập", draft_only=True,
        excerpt="Cách Family Doctor chọn chủ đề, soạn bài, duyệt chuyên môn và cập nhật nội dung sức khỏe.",
        seo_title="Quy trình biên tập nội dung y khoa | Family Doctor",
        seo_description="Quy trình biên tập của Family Doctor: tìm nguồn, soạn bản nháp, duyệt chuyên môn, kiểm tra hình ảnh, đăng bài và rà soát định kỳ.",
        content="""<h2>Các bước từ ý tưởng đến bài đăng</h2>
<ol>
<li><b>Chọn chủ đề và tìm nguồn.</b> Ưu tiên hướng dẫn của cơ quan y tế và hiệp hội chuyên ngành, và các nghiên cứu đã được bình duyệt.</li>
<li><b>Soạn bản nháp.</b> Viết bằng ngôn ngữ dễ hiểu, có tóm tắt nhanh, hỏi đáp và khi nào cần đi khám.</li>
<li><b>Duyệt chuyên môn.</b> Bác sĩ đọc toàn bài, đối chiếu với nguồn, sửa nội dung nếu cần. Chỉ khi bác sĩ đồng ý, bài mới được ghi <b>ngày duyệt chuyên môn</b>.</li>
<li><b>Biên tập và trình bày.</b> Kiểm tra tiêu đề, mô tả, liên kết nội bộ và độ dễ đọc trên điện thoại.</li>
<li><b>Kiểm tra hình minh họa.</b> Hình có chú thích; hình lấy từ nguồn ngoài phải ghi tác giả và giấy phép sử dụng.</li>
<li><b>Đăng bài.</b> Bài ghi ngày đăng, ngày cập nhật, tác giả và tài liệu tham khảo.</li>
<li><b>Rà soát định kỳ.</b> Xem <a href="/chinh-sach-kiem-duyet-y-khoa/">Chính sách kiểm duyệt y khoa</a>.</li>
</ol>

<h2>Về việc dùng công cụ trí tuệ nhân tạo (AI)</h2>
<p>Công cụ AI có thể được dùng để hỗ trợ soạn bản nháp hoặc hiệu đính. Nội dung do AI soạn <b>không bao giờ được đăng tự động</b>. Chỉ bài đã được bác sĩ đọc, sửa và đồng ý mới được đăng.</p>

<h2>Bài chưa có ngày duyệt</h2>
<p>Một số bài đã đăng đang chờ bác sĩ duyệt lại theo quy trình trên. Bài nào chưa có ngày duyệt sẽ hiển thị nhãn <b>“Đang chờ duyệt chuyên môn”</b> để bạn biết.</p>""",
    ),
    dict(
        slug="chinh-sach-kiem-duyet-y-khoa", title="Chính sách kiểm duyệt y khoa", draft_only=True,
        excerpt="Các tiêu chuẩn Family Doctor áp dụng để bảo đảm nội dung sức khỏe chính xác, có nguồn và an toàn.",
        seo_title="Chính sách kiểm duyệt y khoa | Family Doctor",
        seo_description="Tiêu chuẩn kiểm duyệt y khoa của Family Doctor: nguồn tham khảo, cách ghi bằng chứng, an toàn người đọc, cập nhật và sửa sai.",
        content="""<h2>Nguồn tham khảo</h2>
<ul>
<li>Dựa trên hướng dẫn của cơ quan y tế (như Bộ Y tế, Tổ chức Y tế Thế giới), hướng dẫn thực hành lâm sàng của các hiệp hội chuyên ngành và các nghiên cứu đã được bình duyệt.</li>
<li>Các nhận định lâm sàng quan trọng phải có nguồn. Tài liệu tham khảo được liệt kê ở cuối mỗi bài.</li>
<li>Không tự tạo hoặc trích dẫn tài liệu không có thật.</li>
</ul>

<h2>Cách viết nội dung y khoa</h2>
<ul>
<li>Phân biệt điều đã được chứng minh rõ và điều còn đang nghiên cứu.</li>
<li>Không khẳng định tuyệt đối về khả năng chữa khỏi hay kết quả điều trị.</li>
<li>Nêu giới hạn, tác dụng không mong muốn và các điểm cần thận trọng khi có liên quan.</li>
<li>Không khuyến nghị dùng, ngừng hay đổi liều thuốc thay cho chỉ định của bác sĩ.</li>
<li>Mỗi bài nêu rõ khi nào cần đi khám và dấu hiệu cần cấp cứu.</li>
</ul>

<h2>Duyệt chuyên môn</h2>
<p>Bài chỉ được ghi “đã duyệt chuyên môn” khi bác sĩ đã đọc toàn bộ và đồng ý, kèm <b>ngày duyệt</b>. Chi tiết xem <a href="/quy-trinh-bien-tap/">Quy trình biên tập</a>.</p>

<h2>Cập nhật và sửa sai</h2>
<ul>
<li>Mỗi bài ghi ngày đăng và ngày cập nhật.</li>
<li>Bài được rà soát khi có hướng dẫn chuyên môn mới, hoặc khi có người đọc báo sai sót. Mục tiêu là rà soát mỗi bài ít nhất một lần mỗi 12 tháng.</li>
<li>Nếu phát hiện thông tin chưa chính xác, vui lòng báo qua trang <a href="/lien-he/">Liên hệ</a>. Nội dung sai sẽ được sửa và ghi lại ngày cập nhật.</li>
</ul>

<h2>Độc lập</h2>
<p>Website không quảng cáo thuốc và không nhận tài trợ để đưa thông tin về sản phẩm vào bài viết. Khoản <a href="/ung-ho/">ủng hộ tự nguyện</a> của bạn đọc không ảnh hưởng đến nội dung hay quan điểm chuyên môn.</p>

<h2>Giới hạn</h2>
<p>Website không tư vấn riêng cho từng người, không kê đơn và không thay thế việc khám bệnh. Xem thêm <a href="/mien-tru-trach-nhiem/">Miễn trừ trách nhiệm</a>.</p>""",
    ),
    dict(
        slug="lien-he", title="Liên hệ", draft_only=True,
        excerpt="Cách liên hệ Family Doctor để góp ý, báo sai sót hoặc đề xuất chủ đề.",
        seo_title="Liên hệ | Family Doctor",
        seo_description="Liên hệ Family Doctor qua Zalo 0935 498 866 để góp ý, báo sai sót hoặc đề xuất chủ đề. Không dùng cho cấp cứu hay xin kê đơn.",
        content=f"""<div class="alert danger"><div><b>Gọi 115 ngay khi</b>khó thở, đau ngực, yếu liệt hoặc tê một bên người, lơ mơ, co giật, chảy máu nhiều. Đừng nhắn tin cho website trong tình huống khẩn cấp.</div></div>

<h2>Liên hệ qua Zalo</h2>
<p>Zalo: <a href="{ZALO}" rel="noopener"><b>0935 498 866</b></a></p>

<h2>Bạn có thể nhắn để</h2>
<ul>
<li>Góp ý hoặc báo thông tin chưa chính xác trong bài viết.</li>
<li>Hỏi về nội dung của một bài (ví dụ muốn hiểu rõ hơn một đoạn).</li>
<li>Đề xuất chủ đề bạn muốn website viết.</li>
</ul>

<h2>Website không thể</h2>
<ul>
<li>Chẩn đoán bệnh hay đọc kết quả xét nghiệm, chẩn đoán hình ảnh cho từng người.</li>
<li>Kê đơn hoặc hướng dẫn dùng thuốc cụ thể cho từng người.</li>
<li>Thay thế việc đến khám tại cơ sở y tế.</li>
</ul>

<h2>Lưu ý khi nhắn tin</h2>
<ul>
<li>Không gửi giấy tờ tùy thân, số tài khoản hay thông tin y tế có kèm họ tên.</li>
<li>Website không cam kết thời gian phản hồi.</li>
<li>Website không nhận quảng cáo thuốc hay sản phẩm.</li>
</ul>""",
    ),
    dict(
        slug="chinh-sach-su-dung-noi-dung", title="Chính sách sử dụng nội dung", draft_only=True,
        excerpt="Bạn được phép và không được phép làm gì với nội dung và hình ảnh trên Family Doctor.",
        seo_title="Chính sách sử dụng nội dung | Family Doctor",
        seo_description="Quy định sử dụng nội dung và hình ảnh trên Family Doctor: chia sẻ, trích dẫn, sao chép, giấy phép hình ảnh và cách xin phép.",
        content=f"""<h2>Nội dung do Family Doctor biên soạn</h2>
<p>Bài viết, hình vẽ minh họa và các nội dung do Family Doctor biên soạn thuộc quyền tác giả của Family Doctor và tác giả bài viết.</p>

<h2>Bạn được phép</h2>
<ul>
<li>Chia sẻ đường dẫn tới bài viết.</li>
<li>Trích dẫn ngắn kèm tên website và liên kết về bài gốc.</li>
<li>In hoặc lưu bài để đọc cho bản thân và gia đình.</li>
</ul>

<h2>Cần xin phép trước</h2>
<ul>
<li>Sao chép toàn bộ hoặc phần lớn một bài đăng lại ở nơi khác.</li>
<li>Dùng nội dung vào mục đích thương mại hoặc quảng cáo sản phẩm, dịch vụ.</li>
<li>Chỉnh sửa nội dung rồi vẫn giữ tên Family Doctor hoặc tên tác giả.</li>
</ul>
<p>Muốn xin phép, vui lòng nhắn qua trang <a href="/lien-he/">Liên hệ</a>.</p>

<h2>Hình ảnh</h2>
<ul>
<li>Hình ghi “Hình vẽ: Family Doctor” thuộc quy định như nội dung ở trên.</li>
<li>Một số hình được lấy từ Wikimedia Commons theo giấy phép Creative Commons. Tác giả và giấy phép được ghi ngay dưới hình. Khi dùng lại các hình này, bạn cần tuân thủ giấy phép riêng của từng hình.</li>
</ul>

<h2>Liên kết ra ngoài</h2>
<p>Website có thể dẫn tới tài liệu tham khảo ở các trang bên ngoài. Family Doctor không chịu trách nhiệm về nội dung của các trang đó.</p>

<h2>Nội dung chỉ để tham khảo</h2>
<p>Không dùng nội dung trên website để tự chẩn đoán hay tự điều trị. Xem <a href="/mien-tru-trach-nhiem/">Miễn trừ trách nhiệm</a>.</p>""",
    ),
    dict(
        slug="chinh-sach-bao-mat", title="Chính sách bảo mật", draft_only=False, replace_if_missing="OneShield",
        excerpt="Family Doctor tôn trọng quyền riêng tư của bạn đọc.",
        seo_title="Chính sách bảo mật | Family Doctor",
        seo_description="Chính sách bảo mật của Family Doctor: dữ liệu thu thập, Google Analytics 4, cookie, công cụ tính trên trình duyệt và lưu trữ.",
        content=f"""<h2>Dữ liệu chúng tôi thu thập</h2>
<p>Website không yêu cầu đăng ký tài khoản, không có bình luận và không có biểu mẫu thu thập thông tin cá nhân của người đọc.</p>

<h2>Thống kê truy cập (Google Analytics 4)</h2>
<p>Website dùng Google Analytics 4 để biết số lượt xem, bài nào được đọc, thiết bị và khu vực truy cập ở mức tổng hợp, nhằm cải thiện nội dung.</p>
<ul>
<li>Google Analytics dùng cookie hoặc mã định danh ẩn danh để phân biệt các lượt truy cập.</li>
<li>Địa chỉ trang gửi đi <b>đã bỏ phần sau dấu “?”</b>, nên nội dung bạn gõ vào ô tìm kiếm không được gửi cho Google Analytics.</li>
<li>Website không gửi cho Google Analytics các số bạn nhập vào công cụ BMI hay huyết áp.</li>
<li>Chúng tôi không dùng dữ liệu này để quảng cáo.</li>
</ul>
<p>Bạn có thể tắt hoặc xóa cookie trong cài đặt trình duyệt, hoặc dùng tiện ích chặn Google Analytics của Google.</p>

<h2>Bảo vệ chống robot của nhà cung cấp hosting</h2>
<p>Hosting của website có dịch vụ chống robot truy cập tự động (OneShield của iNET). Theo thông tin công khai của nhà cung cấp, dịch vụ này có thể đặt một cookie tên <b>__osh_v</b> (lưu tối đa 30 ngày) và thu một số tín hiệu của trình duyệt ở dạng đã nhóm, ví dụ nhóm kích thước màn hình, nhóm số lõi CPU, múi giờ, mức cuộn trang và số lần di chuyển chuột, để phân biệt người thật với robot. Nhà cung cấp cho biết không thu nội dung trang, không thu dữ liệu nhập vào biểu mẫu, không lưu lịch sử địa chỉ và không có mã định danh liên website. Mục đích duy nhất là bảo vệ website khỏi truy cập tự động.</p>

<h2>Công cụ BMI và đọc chỉ số huyết áp</h2>
<p>Các số bạn nhập được tính ngay trên trình duyệt của bạn. Chúng không được gửi tới máy chủ của website và không được lưu lại.</p>

<h2>Hỏi bác sĩ qua Zalo</h2>
<p>Nút “Hỏi bác sĩ” mở ứng dụng Zalo để bạn tự nhắn tin. Nội dung trao đổi thuộc chính sách của Zalo. Vui lòng không gửi giấy tờ tùy thân hay thông tin y tế có kèm họ tên. Xem <a href="/lien-he/">Liên hệ</a>.</p>

<h2>Lưu trữ website</h2>
<p>Website được lưu trữ tại nhà cung cấp hosting trong nước (iNET). Nhà cung cấp có thể ghi nhận thông tin kỹ thuật như địa chỉ IP và thời điểm truy cập theo chính sách của họ.</p>

<h2>Ủng hộ tự nguyện</h2>
<p>Việc ủng hộ được thực hiện trực tiếp qua ứng dụng ngân hàng của bạn. Website không thu thập, không lưu và không nhìn thấy thông tin giao dịch của bạn.</p>

<h2>Liên hệ</h2>
<p>Mọi câu hỏi về quyền riêng tư, vui lòng liên hệ qua Zalo <a href="{ZALO}" rel="noopener">0935 498 866</a> hoặc trang <a href="/lien-he/">Liên hệ</a>.</p>""",
    ),
]
