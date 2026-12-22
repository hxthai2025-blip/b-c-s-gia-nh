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

	<?php
	/*
	 * Đọc chỉ số huyết áp theo AHA/ACC 2025, cùng bảng, màu và lời khuyên với bài Tăng huyết áp
	 * (hình ha-phan-loai.svg, mục 2, 3, 7 và 10). Sửa ngưỡng ở đây thì phải sửa cả main.js và bài viết.
	 */
	$fd_ha     = get_page_by_path( 'tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi', OBJECT, 'post' );
	$fd_ha_url = ( $fd_ha && 'publish' === $fd_ha->post_status ) ? get_permalink( $fd_ha ) : '';
	$fd_bp     = array(
		array( 'Bình thường', 'Dưới 120', 'và dưới 80' ),
		array( 'Huyết áp tăng', '120–129', 'và dưới 80' ),
		array( 'Tăng huyết áp độ 1', '130–139', 'hoặc 80–89' ),
		array( 'Tăng huyết áp độ 2', 'Từ 140', 'hoặc từ 90' ),
		array( 'Tăng huyết áp nặng', 'Trên 180', 'và/hoặc trên 120' ),
	);
	?>
	<section class="tool-panel bp" id="huyet-ap" aria-labelledby="t-bp">
		<h2 id="t-bp">Đọc chỉ số huyết áp</h2>
		<div class="bp-grid">
			<div class="bp-in">
				<form id="bpForm" novalidate>
					<div class="f-row">
						<label for="bpSys">Số trên<small>Tâm thu, mmHg</small><input id="bpSys" type="number" inputmode="numeric" min="60" max="260" placeholder="Ví dụ 128" autocomplete="off"></label>
						<label for="bpDia">Số dưới<small>Tâm trương, mmHg</small><input id="bpDia" type="number" inputmode="numeric" min="30" max="160" placeholder="Ví dụ 76" autocomplete="off"></label>
					</div>
					<p class="bp-hint">Nếu đo 2 lần cách nhau 1 phút, hãy nhập số trung bình.</p>
					<button class="btn" type="submit">Xem kết quả</button>
				</form>
				<div class="out" id="bpOut" aria-live="polite" hidden></div>
				<details class="bp-how"><summary>Đo thế nào cho đúng?</summary>
					<ol>
						<li>Không uống cà phê, hút thuốc, tập thể dục trong 30 phút trước khi đo; đi tiểu trước.</li>
						<li>Ngồi nghỉ 5 phút: lưng tựa ghế, hai bàn chân chạm sàn, không bắt chéo chân, không nói chuyện.</li>
						<li>Đặt tay lên bàn, ngang tim; quấn băng đo vào cánh tay trần.</li>
						<li>Đo 2 lần, cách nhau 1 phút, bằng máy đo bắp tay.</li>
						<li>Đo sáng và tối trong 7 ngày, ghi lại cho bác sĩ xem.</li>
					</ol>
				</details>
			</div>
			<div class="bp-ref">
				<table class="bp-table">
					<caption>Phân loại huyết áp ở người lớn theo AHA/ACC 2025 (mmHg)</caption>
					<thead><tr><th scope="col">Mức</th><th scope="col">Số trên</th><th scope="col">Số dưới</th></tr></thead>
					<tbody><?php foreach ( $fd_bp as $fd_i => $fd_r ) : ?><tr class="lv<?php echo (int) $fd_i; ?>" data-lv="<?php echo (int) $fd_i; ?>"><th scope="row"><?php echo esc_html( $fd_r[0] ); ?></th><td><?php echo esc_html( $fd_r[1] ); ?></td><td><?php echo esc_html( $fd_r[2] ); ?></td></tr><?php endforeach; ?></tbody>
				</table>
				<ul class="bp-notes">
					<li>Hai số thuộc hai mức khác nhau thì lấy mức cao hơn.</li>
					<li>Mốc 130/80 dùng cho cả số đo tại phòng khám và tại nhà.</li>
					<li>Đang điều trị: mục tiêu cho đa số người lớn là dưới 130/80, trừ khi bác sĩ đặt mục tiêu khác cho bạn.</li>
					<li>Hướng dẫn châu Âu ESC 2024 chẩn đoán từ 140/90 tại phòng khám, 135/85 tại nhà, nên kết luận ở nơi bạn khám có thể khác.</li>
					<li>Bảng này không dùng cho trẻ em. Phụ nữ mang thai hoặc mới sinh có huyết áp từ 140/90 cần đi khám sớm.</li>
				</ul>
				<?php if ( $fd_ha_url ) : ?><p class="bp-more"><a href="<?php echo esc_url( $fd_ha_url ); ?>">Đọc bài Tăng huyết áp</a> · <a href="<?php echo esc_url( $fd_ha_url ); ?>#khi-nao-goi-115">Khi nào cần đi cấp cứu?</a></p><?php endif; ?>
				<p class="bp-src">Nguồn: Jones DW, et al. 2025 AHA/ACC Guideline for High Blood Pressure in Adults. <i>Circulation</i>. 2025. <a href="https://doi.org/10.1161/CIR.0000000000001356" target="_blank" rel="noopener">doi:10.1161/CIR.0000000000001356</a></p>
			</div>
		</div>
	</section>
</div></div>
<?php get_footer(); ?>
