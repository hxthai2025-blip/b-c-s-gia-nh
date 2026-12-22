<?php
/** Công cụ sức khỏe: BMI và đọc chỉ số huyết áp. Tính toán ngay trên trình duyệt, không gửi dữ liệu đi đâu. */
get_header();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Công cụ sức khỏe', '' ) ),
	'kicker' => 'Công cụ',
	'title'  => 'Công cụ sức khỏe',
	'lead'   => 'Các công cụ hỗ trợ theo dõi và đọc chỉ số, không chẩn đoán và không thay thế ý kiến của bác sĩ. Số bạn nhập chỉ được tính trên máy của bạn, không gửi đi đâu.',
) );
?>
<div class="page-body"><div class="wrap">
	<section class="tool-panel" id="bmi" aria-labelledby="t-bmi">
		<h2 id="t-bmi">Tính chỉ số BMI</h2>
		<form id="bmiForm" novalidate>
			<div class="f-row">
				<label>Chiều cao (cm)<input id="bmiH" type="number" inputmode="decimal" min="100" max="230" value="165"></label>
				<label>Cân nặng (kg)<input id="bmiW" type="number" inputmode="decimal" min="25" max="250" value="60"></label>
			</div>
			<button class="btn" type="submit">Xem kết quả</button>
		</form>
		<div class="out" id="bmiOut" aria-live="polite"></div>
		<p class="muted" style="margin-top:10px;font-size:.9rem">Ngưỡng BMI cho người châu Á: dưới 18,5 thiếu cân; 18,5–22,9 bình thường; 23–24,9 thừa cân; từ 25 béo phì.</p>
	</section>

	<section class="tool-panel" id="huyet-ap" aria-labelledby="t-bp">
		<h2 id="t-bp">Đọc chỉ số huyết áp</h2>
		<form id="bpForm" novalidate>
			<div class="f-row">
				<label>Số trên: tâm thu (mmHg)<input id="bpSys" type="number" inputmode="numeric" min="60" max="260" value="115"></label>
				<label>Số dưới: tâm trương (mmHg)<input id="bpDia" type="number" inputmode="numeric" min="30" max="160" value="75"></label>
			</div>
			<button class="btn" type="submit">Xem kết quả</button>
		</form>
		<div class="out" id="bpOut" aria-live="polite"></div>
		<p class="muted" style="margin-top:10px;font-size:.9rem">Ngưỡng theo hướng dẫn AHA/ACC 2025 (Hoa Kỳ): bình thường dưới 120/80; huyết áp tăng khi số trên 120–129 và số dưới còn dưới 80; độ 1 từ 130/80; độ 2 từ 140/90; nặng từ 180/120. Hai số thuộc hai mức khác nhau thì lấy mức cao hơn. Hướng dẫn châu Âu ESC 2024 chẩn đoán từ 140/90, nên kết luận ở nơi bạn khám có thể khác. Trẻ em và phụ nữ mang thai cần được bác sĩ đánh giá riêng.<?php
			$fd_ha = get_page_by_path( 'tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi', OBJECT, 'post' );
			if ( $fd_ha && 'publish' === $fd_ha->post_status ) {
				echo ' <a href="' . esc_url( get_permalink( $fd_ha ) ) . '">Đọc bài Tăng huyết áp</a>';
			}
			?></p>
	</section>
</div></div>
<?php get_footer(); ?>
