<?php
/**
 * Nội dung trang "Dấu hiệu nguy hiểm – khi nào cần gọi 115".
 * Chỉ dùng để tạo trang lần đầu khi kích hoạt plugin. Sau đó bác sĩ sửa trực tiếp trong trình soạn thảo WordPress.
 * Nguồn: các hướng dẫn NICE đã kiểm tra tồn tại (liệt kê cuối trang) và WHO (2009) về sốt xuất huyết Dengue.
 */
defined( 'ABSPATH' ) || exit;

function fdbm_danger_html() {
	$tool = esc_url( home_url( '/cong-cu-suc-khoe/tra-cuu-theo-trieu-chung/' ) );
	$h    = array();

	$h[] = '<div class="fd-dh">';
	$h[] = '<p class="fd-dh-lead">Trang này tổng hợp những dấu hiệu cần <strong>gọi cấp cứu 115 ngay</strong> hoặc <strong>đi khám trong ngày</strong>, dành cho người lớn, trẻ em, phụ nữ mang thai và người có bệnh mạn tính. Nội dung biên soạn theo các hướng dẫn quốc tế của NICE (Anh) và Tổ chức Y tế Thế giới, trình bày bằng ngôn ngữ dễ hiểu cho gia đình.</p>';
	$h[] = '<div class="fd-dh-call"><a href="tel:115">Gọi 115</a><p><strong>Nếu bạn đang thấy một trong các dấu hiệu dưới đây, hãy gọi 115 ngay. Đừng đọc tiếp.</strong> Nếu không gọi được, nhờ người đưa đến cơ sở cấp cứu gần nhất. Không tự lái xe khi đang đau ngực, khó thở, yếu liệt hoặc choáng váng.</p></div>';

	$h[] = '<h2 id="nguoi-lon">1. Người lớn: gọi 115 ngay</h2>';
	$blocks = array(
		array( 'Đột quỵ (nhớ quy tắc BE FAST)', 'Đột ngột mất thăng bằng, đi loạng choạng; nhìn mờ hoặc mất thị lực một bên mắt; <strong>méo miệng</strong>; <strong>yếu hoặc tê một bên tay, chân</strong>; <strong>nói khó, nói ngọng</strong>, không hiểu lời nói. Ghi lại giờ bắt đầu triệu chứng: điều trị càng sớm, cơ hội hồi phục càng cao.' ),
		array( 'Đau ngực nghi do tim', 'Đau, đè nặng hoặc bóp nghẹt giữa ngực <strong>kéo dài trên 15 phút</strong>, có thể lan ra tay trái, cổ, hàm, lưng; kèm vã mồ hôi, buồn nôn, khó thở, choáng. Ngồi nghỉ, không gắng sức trong lúc chờ.' ),
		array( 'Khó thở nặng', 'Không nói được trọn câu, thở rất nhanh, môi hoặc đầu ngón tay tím, phải ngồi dậy mới thở được; cơn hen không đỡ sau khi đã dùng thuốc cắt cơn.' ),
		array( 'Phản vệ (dị ứng nặng)', 'Sau khi ăn, dùng thuốc hoặc bị côn trùng đốt: sưng môi, lưỡi, họng; khó thở, khò khè; nổi mề đay toàn thân kèm choáng váng, ngất. Nếu người bệnh đã được kê bút tiêm adrenaline, hãy dùng ngay.' ),
		array( 'Nhiễm khuẩn huyết', 'Sốt (hoặc thân nhiệt thấp, rét run) kèm một trong các dấu hiệu: <strong>lú lẫn, nói khó hiểu</strong>; thở nhanh; da tái, tím, nổi vân; không đi tiểu cả ngày; cảm giác “chưa bao giờ mệt như thế này”.' ),
		array( 'Viêm màng não', 'Sốt, đau đầu dữ dội, <strong>cứng gáy</strong>, sợ ánh sáng, nôn; ban đỏ tím không mất khi ấn mặt ly thủy tinh lên.' ),
		array( 'Đau đầu dữ dội đột ngột', 'Cơn đau đầu “tồi tệ nhất trong đời”, đạt mức tối đa chỉ trong vài giây đến 1 phút (đau như sét đánh); hoặc đau đầu kèm yếu liệt, lơ mơ, co giật.' ),
		array( 'Bất tỉnh, co giật, lú lẫn đột ngột', 'Ngất không tỉnh lại ngay; ngất khi đang gắng sức hoặc kèm đau ngực; co giật lần đầu hoặc kéo dài trên 5 phút; lú lẫn, lơ mơ đột ngột.' ),
		array( 'Chảy máu tiêu hóa', 'Nôn ra máu hoặc chất như bã cà phê; đi ngoài phân đen như hắc ín hoặc ra nhiều máu đỏ; kèm choáng váng, vã mồ hôi.' ),
		array( 'Đau bụng cấp', 'Đau bụng dữ dội đột ngột, bụng cứng như gỗ; đau kèm nôn liên tục và không trung tiện được; đau bụng kèm sốt rét run, vàng da.' ),
		array( 'Chấn thương đầu', 'Sau va đập đầu: bất tỉnh dù chỉ thoáng qua, nôn nhiều lần, lơ mơ, co giật, đau đầu tăng dần, chảy máu hoặc dịch trong ở tai, mũi; đặc biệt người đang dùng thuốc chống đông.' ),
		array( 'Có ý định tự sát hoặc tự làm hại bản thân', 'Không để người đó ở một mình, cất các vật dụng nguy hiểm và thuốc, gọi 115 hoặc đưa đến cơ sở y tế ngay.' ),
	);
	$h[] = '<div class="fd-dh-grid">';
	foreach ( $blocks as $b ) {
		$h[] = '<div class="fd-dh-card red"><h3>' . $b[0] . '</h3><p>' . $b[1] . '</p></div>';
	}
	$h[] = '</div>';

	$h[] = '<h2 id="tre-em">2. Trẻ em: đưa đi cấp cứu ngay khi</h2>';
	$h[] = '<p>Theo bảng “đèn giao thông” của NICE về sốt ở trẻ dưới 5 tuổi, các dấu hiệu sau là mức <strong>đỏ</strong> (nguy cơ bệnh nặng):</p>';
	$h[] = '<ul class="fd-dh-list">';
	foreach ( array(
		'Trẻ <strong>dưới 3 tháng tuổi</strong> sốt từ 38°C trở lên.',
		'Li bì, khó đánh thức, không phản ứng khi được gọi; khóc yếu, rên, hoặc khóc thét bất thường.',
		'Da, môi tái nhợt, xám hoặc tím; da nổi bông.',
		'Thở rên, thở rất nhanh, rút lõm lồng ngực, cánh mũi phập phồng.',
		'Co giật; cứng cổ; thóp phồng ở trẻ nhỏ.',
		'Ban đỏ tím không mất khi ấn ly thủy tinh.',
		'Dấu hiệu mất nước nặng: không uống được hoặc nôn hết, rất ít hoặc không đi tiểu, mắt trũng, khóc không có nước mắt, lừ đừ.',
		'Trẻ bị tay chân miệng có giật mình chới với, run tay chân, đi loạng choạng, sốt cao khó hạ, nôn nhiều.',
	) as $li ) {
		$h[] = '<li>' . $li . '</li>';
	}
	$h[] = '</ul>';
	$h[] = '<p class="fd-dh-amber"><strong>Đi khám trong ngày</strong> nếu trẻ 3–6 tháng tuổi sốt từ 39°C, sốt từ 5 ngày trở lên, bú hoặc ăn kém, tiểu ít hơn bình thường, hoặc cha mẹ thấy trẻ “khác hẳn mọi khi”.</p>';

	$h[] = '<h2 id="mang-thai">3. Phụ nữ mang thai hoặc có thể đang mang thai</h2>';
	$h[] = '<ul class="fd-dh-list">';
	foreach ( array(
		'<strong>Chậm kinh kèm đau bụng dưới</strong>, ra máu âm đạo, đau vai, choáng hoặc ngất (nguy cơ thai ngoài tử cung vỡ).',
		'Ra máu âm đạo hoặc ra nước ối khi đang mang thai.',
		'<strong>Đau đầu dữ dội, nhìn mờ, thấy đom đóm</strong>, đau vùng thượng vị, phù mặt tay đột ngột (dấu hiệu tiền sản giật).',
		'Co giật.',
		'Thai cử động ít hơn hẳn hoặc không còn cử động.',
		'Sốt, rét run, khó thở hoặc đau ngực.',
	) as $li ) {
		$h[] = '<li>' . $li . '</li>';
	}
	$h[] = '</ul>';

	$h[] = '<h2 id="sot-xuat-huyet">4. Sốt xuất huyết: dấu hiệu cảnh báo</h2>';
	$h[] = '<p>Giai đoạn nguy hiểm thường rơi vào <strong>ngày 3–7 của bệnh, khi bắt đầu hết sốt</strong>. Đưa người bệnh đến bệnh viện ngay nếu có: đau bụng nhiều hoặc ấn đau vùng gan; nôn liên tục; chảy máu chân răng, chảy máu mũi, nôn ra máu, đi ngoài phân đen, rong kinh; lừ đừ hoặc vật vã, bứt rứt; tiểu ít; chân tay lạnh, ẩm.</p>';
	$h[] = '<p>Khi bị sốt xuất huyết, chỉ hạ sốt bằng paracetamol đúng liều; <strong>không dùng aspirin, ibuprofen</strong> hoặc thuốc chống viêm khác.</p>';

	$h[] = '<h2 id="benh-man-tinh">5. Người có bệnh mạn tính</h2>';
	$h[] = '<div class="fd-dh-grid">';
	foreach ( array(
		array( 'Đái tháo đường', '<strong>Hạ đường huyết</strong>: run, vã mồ hôi, đói, lú lẫn; nếu còn tỉnh, cho ăn uống ngay thứ có đường, gọi 115 nếu không đỡ sau 15 phút hoặc người bệnh lơ mơ, không nuốt được. <strong>Tăng đường huyết nặng</strong>: khát nhiều, tiểu nhiều, nôn, đau bụng, thở nhanh sâu, hơi thở mùi trái cây, lơ mơ.' ),
		array( 'Tăng huyết áp', 'Huyết áp đo được <strong>từ 180/120 mmHg trở lên</strong> kèm đau ngực, khó thở, đau đầu dữ dội, nhìn mờ, yếu liệt hoặc lú lẫn: gọi 115. Nếu không có các dấu hiệu trên, đi khám trong ngày.' ),
		array( 'Suy tim', 'Khó thở tăng nhanh, khó thở khi nằm phải ngồi dậy, ho bọt hồng, phù chân tăng nhanh hoặc tăng trên 2 kg trong 3 ngày.' ),
		array( 'Bệnh phổi mạn (hen, COPD)', 'Khó thở không đỡ với thuốc cắt cơn thường dùng, không nói trọn câu, môi tím, lơ mơ.' ),
	) as $b ) {
		$h[] = '<div class="fd-dh-card"><h3>' . $b[0] . '</h3><p>' . $b[1] . '</p></div>';
	}
	$h[] = '</div>';

	$h[] = '<h2 id="kham-som">6. Không cần gọi 115 nhưng nên đi khám sớm</h2>';
	$h[] = '<p>Những dấu hiệu dưới đây <strong>không phải cấp cứu</strong>, nhưng cần được bác sĩ khám trong vòng vài ngày đến 2 tuần để loại trừ bệnh nghiêm trọng (theo hướng dẫn NICE NG12 về nhận biết sớm ung thư):</p>';
	$h[] = '<ul class="fd-dh-list amber">';
	foreach ( array(
		'Sụt cân không rõ nguyên nhân (giảm trên 5% cân nặng trong 6 tháng).',
		'Nuốt nghẹn, nuốt đau kéo dài.',
		'Đi ngoài ra máu, thay đổi thói quen đi ngoài kéo dài, nhất là người trên 50 tuổi.',
		'Ho kéo dài trên 3 tuần, ho ra máu, khàn tiếng kéo dài.',
		'Khối u, hạch sờ thấy, tăng kích thước dần.',
		'Tiểu ra máu không kèm đau.',
		'Thiếu máu, mệt mỏi kéo dài không rõ nguyên nhân.',
		'Vết loét không lành sau 3 tuần; nốt ruồi thay đổi hình dạng, màu sắc.',
	) as $li ) {
		$h[] = '<li>' . $li . '</li>';
	}
	$h[] = '</ul>';

	$h[] = '<h2 id="trong-luc-cho">7. Trong lúc chờ xe cấp cứu</h2>';
	$h[] = '<div class="fd-dh-grid two"><div class="fd-dh-card ok"><h3>Nên làm</h3><ul>'
		. '<li>Giữ bình tĩnh, nói rõ địa chỉ, số điện thoại và tình trạng người bệnh khi gọi 115.</li>'
		. '<li>Ghi lại giờ bắt đầu triệu chứng (rất quan trọng với đột quỵ, đau ngực).</li>'
		. '<li>Người bất tỉnh nhưng còn thở: đặt nằm nghiêng an toàn, nới lỏng quần áo.</li>'
		. '<li>Người không thở hoặc thở ngáp cá: ép tim giữa ngực, mạnh và nhanh (100–120 lần/phút) cho đến khi có người hỗ trợ.</li>'
		. '<li>Chuẩn bị các thuốc đang dùng, sổ khám bệnh, giấy tờ tùy thân.</li>'
		. '</ul></div><div class="fd-dh-card no"><h3>Không nên làm</h3><ul>'
		. '<li>Không cho người nghi đột quỵ, đang lơ mơ hoặc co giật ăn uống, kể cả uống thuốc.</li>'
		. '<li>Không cạy miệng, nhét vật cứng vào miệng người đang co giật.</li>'
		. '<li>Không chờ “xem có đỡ không” khi đã có dấu hiệu nguy hiểm.</li>'
		. '<li>Không tự lái xe đến viện khi đau ngực, khó thở, choáng váng.</li>'
		. '</ul></div></div>';

	$h[] = '<p class="fd-dh-tool">Chưa chắc triệu chứng của mình có nguy hiểm không? Dùng <a href="' . $tool . '">công cụ tra cứu theo triệu chứng</a> để xem các bệnh cảnh thường gặp và mức độ cần đi khám.</p>';

	$h[] = '<h2 id="tai-lieu">Tài liệu tham khảo</h2><ol class="fd-dh-refs">';
	foreach ( array(
		array( 'NICE NG128 – Stroke and transient ischaemic attack in over 16s: diagnosis and initial management', 'https://www.nice.org.uk/guidance/ng128' ),
		array( 'NICE CG95 – Recent-onset chest pain of suspected cardiac origin: assessment and diagnosis', 'https://www.nice.org.uk/guidance/cg95' ),
		array( 'NICE NG185 – Acute coronary syndromes', 'https://www.nice.org.uk/guidance/ng185' ),
		array( 'BTS/NICE/SIGN NG245 – Asthma: diagnosis, monitoring and chronic asthma management', 'https://www.nice.org.uk/guidance/ng245' ),
		array( 'NICE CG134 – Anaphylaxis: assessment and referral after emergency treatment', 'https://www.nice.org.uk/guidance/cg134' ),
		array( 'NICE NG51 – Suspected sepsis: recognition, diagnosis and early management', 'https://www.nice.org.uk/guidance/ng51' ),
		array( 'NICE NG240 – Meningitis (bacterial) and meningococcal disease: recognition, diagnosis and management', 'https://www.nice.org.uk/guidance/ng240' ),
		array( 'NICE CG150 – Headaches in over 12s: diagnosis and management', 'https://www.nice.org.uk/guidance/cg150' ),
		array( "NICE CG109 – Transient loss of consciousness ('blackouts') in over 16s", 'https://www.nice.org.uk/guidance/cg109' ),
		array( 'NICE CG141 – Acute upper gastrointestinal bleeding in over 16s: management', 'https://www.nice.org.uk/guidance/cg141' ),
		array( 'NICE NG232 – Head injury: assessment and early management', 'https://www.nice.org.uk/guidance/ng232' ),
		array( 'NICE NG225 – Self-harm: assessment, management and preventing recurrence', 'https://www.nice.org.uk/guidance/ng225' ),
		array( 'NICE NG143 – Fever in under 5s: assessment and initial management', 'https://www.nice.org.uk/guidance/ng143' ),
		array( 'NICE CG84 – Diarrhoea and vomiting caused by gastroenteritis in under 5s', 'https://www.nice.org.uk/guidance/cg84' ),
		array( 'NICE NG126 – Ectopic pregnancy and miscarriage: diagnosis and initial management', 'https://www.nice.org.uk/guidance/ng126' ),
		array( 'NICE NG133 – Hypertension in pregnancy: diagnosis and management', 'https://www.nice.org.uk/guidance/ng133' ),
		array( 'NICE NG17 – Type 1 diabetes in adults: diagnosis and management', 'https://www.nice.org.uk/guidance/ng17' ),
		array( 'NICE NG136 – Hypertension in adults: diagnosis and management', 'https://www.nice.org.uk/guidance/ng136' ),
		array( 'NICE CG187 – Acute heart failure: diagnosis and management', 'https://www.nice.org.uk/guidance/cg187' ),
		array( 'NICE NG12 – Suspected cancer: recognition and referral', 'https://www.nice.org.uk/guidance/ng12' ),
		array( 'World Health Organization (2009). Dengue: guidelines for diagnosis, treatment, prevention and control.', '' ),
	) as $r ) {
		$h[] = '<li>' . ( $r[1] ? '<a href="' . $r[1] . '" rel="nofollow noopener" target="_blank">' . $r[0] . '</a>' : $r[0] ) . '</li>';
	}
	$h[] = '</ol>';
	$h[] = '<p class="fd-dh-note">Thông tin chỉ mang tính chất tham khảo, không thay thế khám và tư vấn trực tiếp của bác sĩ. Khi nghi ngờ, hãy gọi 115.</p>';
	$h[] = '</div>';

	return implode( "\n", $h );
}
