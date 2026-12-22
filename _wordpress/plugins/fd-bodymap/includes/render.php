<?php
/**
 * HTML của bản đồ sức khỏe. Hiển thị đầy đủ khi chưa chạy JavaScript (thẻ có liên kết thật),
 * JavaScript chỉ thêm tương tác: chọn vùng, bảng chi tiết, đường nối, tìm nhanh.
 */
defined( 'ABSPATH' ) || exit;

function fdbm_icons() {
	return array(
		'tieuhoa'   => '<path d="M17 5h7M20 5v9c0 4-7 7-7 15a10 10 0 0 0 20 0c0-7-6-9-6-14V9"/><path d="M19 30c2 3 6 3 8 0"/>',
		'timmach'   => '<path d="M24 41C10 31 6 23 6 16.5a9 9 0 0 1 18-2.5 9 9 0 0 1 18 2.5C42 23 38 31 24 41z"/><path d="M11 23h7l3-5 4 10 3-5h9"/>',
		'hohap'     => '<path d="M24 5v15m0 0-4 4m4-4 4 4"/><path d="M19 13c-6-2-11 4-12 12l-1 9c0 4 3 6 7 5l6-2c2-1 3-3 3-5V17c0-2-1-4-3-4zM29 13c6-2 11 4 12 12l1 9c0 4-3 6-7 5l-6-2c-2-1-3-3-3-5V17c0-2 1-4 3-4z"/>',
		'noitiet'   => '<path d="M24 5S11 19 11 28a13 13 0 0 0 26 0C37 19 24 5 24 5z"/><path d="M18 29a6 6 0 0 0 6 6"/>',
		'thantietnieu' => '<path d="M16 6C9 6 5 14 5 23s4 17 11 17c3 0 5-2 5-5 0-3-3-5-3-10s3-7 3-10c0-5-2-9-5-9zM32 6c7 0 11 8 11 17s-4 17-11 17c-3 0-5-2-5-5 0-3 3-5 3-10s-3-7-3-10c0-5 2-9 5-9z"/>',
		'xuongkhop' => '<path d="M17 31 31 17"/><circle cx="13" cy="31" r="4"/><circle cx="17" cy="35" r="4"/><circle cx="31" cy="13" r="4"/><circle cx="35" cy="17" r="4"/>',
		'thankinh'  => '<path d="M19 9a6 6 0 0 0-8 6 6 6 0 0 0-3 8 6 6 0 0 0 3 9 6 6 0 0 0 10 5V8a4 4 0 0 0-2 1zM29 9a6 6 0 0 1 8 6 6 6 0 0 1 3 8 6 6 0 0 1-3 9 6 6 0 0 1-10 5V8a4 4 0 0 1 2 1z"/><path d="M14 20c2 0 4 1 5 3m15-3c-2 0-4 1-5 3"/>',
		'dalieu'    => '<path d="M8 12c5-3 9 3 16 0s11 3 16 0M8 24c5-3 9 3 16 0s11 3 16 0M8 36c5-3 9 3 16 0s11 3 16 0"/>',
		'search'    => '<circle cx="21" cy="21" r="13"/><path d="m31 31 10 10"/>',
		'phone'     => '<path d="M42 33v6a4 4 0 0 1-4.4 4A40 40 0 0 1 5 10.4 4 4 0 0 1 9 6h6a4 4 0 0 1 4 3.4c.3 2 .8 3.8 1.5 5.6a4 4 0 0 1-1 4.2L17 21.7a32 32 0 0 0 9.3 9.3l2.5-2.5a4 4 0 0 1 4.2-1c1.8.7 3.6 1.2 5.6 1.5A4 4 0 0 1 42 33z"/>',
		'list'      => '<path d="M18 12h22M18 24h22M18 36h22"/><circle cx="9" cy="12" r="2.5"/><circle cx="9" cy="24" r="2.5"/><circle cx="9" cy="36" r="2.5"/>',
		'shield'    => '<path d="M24 5l16 6v12c0 10-7 17-16 20C15 40 8 33 8 23V11z"/><path d="M24 16v14M17 23h14"/>',
		'family'    => '<circle cx="16" cy="14" r="5"/><circle cx="33" cy="17" r="4"/><path d="M6 40c0-8 4-13 10-13s10 5 10 13M25 40c0-6 3-9 8-9s8 3 8 9"/>',
		'pulse'     => '<path d="M4 26h9l4-10 7 20 5-14 3 4h12"/>',
		'leaf'      => '<path d="M24 14c-6-6-16-2-16 8 0 10 8 20 16 20s16-10 16-20c0-10-10-14-16-8z"/><path d="M24 14c0-4 2-7 6-8"/>',
	);
}

function fdbm_icon( $name, $cls = '' ) {
	return '<svg class="' . esc_attr( $cls ) . '" viewBox="0 0 48 48" aria-hidden="true" focusable="false"><use href="#bmi-' . esc_attr( $name ) . '"/></svg>';
}

function fdbm_sprite() {
	$out = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">';
	foreach ( fdbm_icons() as $k => $v ) {
		$out .= '<symbol id="bmi-' . $k . '" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">' . $v . '</symbol>';
	}
	return $out . '</svg>';
}

function fdbm_card( $g ) {
	$tag  = $g['destination_url'] ? 'a' : 'button';
	$attr = $g['destination_url'] ? ' href="' . esc_url( $g['destination_url'] ) . '"' : ' type="button"';
	$st   = $g['count'] > 0
		? '<span class="st">' . (int) $g['count'] . ' bài đã đăng</span>'
		: ( ! empty( $g['destination_name'] ) ? '<span class="st">' . esc_html( $g['destination_name'] ) . '</span>' : '' );
	return '<' . $tag . ' class="bm-card" data-group="' . esc_attr( $g['slug'] ) . '"' . $attr . '>'
		. '<span class="ic">' . fdbm_icon( $g['icon'] ) . '</span>'
		. '<span class="tx"><b>' . esc_html( $g['name'] ) . '</b><span class="d">' . esc_html( $g['description'] ) . '</span>' . $st . '</span>'
		. '<span class="go" aria-hidden="true"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4l6 6-6 6"/></svg></span>'
		. '</' . $tag . '>';
}

function fdbm_popular_html( $popular ) {
	$h = '<ul>';
	foreach ( $popular as $p ) {
		$h .= '<li><a href="' . esc_url( $p['url'] ) . '">' . esc_html( $p['name'] ) . '</a></li>';
	}
	return $h . '</ul>';
}

function fdbm_search_html( $id, $popular, $compact = false ) {
	return '<div class="bm-search' . ( $compact ? ' compact' : '' ) . '" role="search">'
		. '<h2>' . fdbm_icon( 'search' ) . 'Tìm nhanh</h2>'
		. '<form class="bm-sbox" action="' . esc_url( home_url( '/' ) ) . '" method="get">'
		. '<label class="bm-sr" for="' . esc_attr( $id ) . '">Tìm bệnh, triệu chứng hoặc chuyên đề</label>'
		. '<input id="' . esc_attr( $id ) . '" name="s" type="search" placeholder="Tên bệnh, triệu chứng…" autocomplete="off" aria-autocomplete="list" aria-controls="' . esc_attr( $id ) . '-l">'
		. '<button class="sbtn" type="submit" aria-label="Tìm">' . fdbm_icon( 'search' ) . '</button>'
		. '</form>'
		. '<ul class="bm-sug" id="' . esc_attr( $id ) . '-l" role="listbox" hidden></ul>'
		. '<div class="bm-pop"><h3>Bệnh lý phổ biến</h3>' . fdbm_popular_html( $popular ) . '</div>'
		. '</div>';
}

function fdbm_115_html() {
	$danger = fdbm_danger_url();
	$inner  = fdbm_icon( 'phone' ) . '<span><b>Dấu hiệu nguy hiểm?</b><span class="n">Gọi ngay <strong>115</strong></span><small>hoặc đến cơ sở y tế gần nhất</small></span>';
	$h      = '<div class="bm-115"><a class="bm-115-call" href="tel:115">' . $inner . '</a>';
	if ( $danger ) {
		$h .= '<a class="bm-115-more" href="' . esc_url( $danger ) . '">Xem các dấu hiệu cần gọi 115 →</a>';
	}
	return $h . '</div>';
}

function fdbm_tool_html() {
	$tool = fdbm_tool_url();
	if ( ! $tool ) {
		return '';
	}
	return '<a class="bm-tool" href="' . esc_url( $tool ) . '">' . fdbm_icon( 'list' ) . '<span><b>Tra cứu theo triệu chứng</b><small>Chọn triệu chứng đang gặp để xem bệnh cảnh thường gặp và mức độ cần đi khám</small></span></a>';
}

function fdbm_life_item( $name, $desc, $icon, $color, $url, $note ) {
	return '<a class="it" style="--lc:' . esc_attr( $color ) . '" href="' . esc_url( $url ) . '"><span class="li">' . fdbm_icon( $icon ) . '</span><span class="lt"><b>' . esc_html( $name ) . '</b><small>' . esc_html( $desc ) . '</small><span class="n">' . esc_html( $note ) . '</span></span></a>';
}

function fdbm_render_map() {
	$data = fdbm_data();
	$cols = array( 'l' => '', 'r' => '' );
	foreach ( $data['groups'] as $g ) {
		$cols[ $g['col'] ] .= fdbm_card( $g );
	}
	$body = file_get_contents( FDBM_DIR . 'assets/body.svg' ); // phpcs:ignore WordPress.WP.AlternativeFunctions -- tệp nội bộ của plugin.

	/* Bốn lối vào theo nhu cầu của gia đình; mục không có bài thì ẩn. */
	$life  = '';
	$fam   = function_exists( 'fdc_family_groups' ) ? fdc_family_groups() : array();
	$lives = array(
		array( 'Bệnh mạn tính', 'Theo dõi chỉ số, uống thuốc đều, tái khám đúng hẹn', 'pulse', '#C4343A', 'benh-man-tinh' ),
		array( 'Phòng bệnh', 'Chủ động phòng và nhận biết sớm', 'shield', '#1B6F9A', 'phong-benh' ),
		array( 'Ăn uống và sinh hoạt', 'Thay đổi nhỏ giúp đỡ triệu chứng', 'leaf', '#2C7F39', 'an-uong-sinh-hoat' ),
	);
	foreach ( $lives as $l ) {
		if ( empty( $fam[ $l[4] ]['url'] ) ) {
			continue;
		}
		$life .= fdbm_life_item( $l[0], $l[1], $l[2], $l[3], $fam[ $l[4] ]['url'], count( $fam[ $l[4] ]['items'] ) . ' bài' );
	}
	$tools = fdbm_page_url( 'cong-cu-suc-khoe' );
	if ( $tools ) {
		$life .= fdbm_life_item( 'Theo dõi tại nhà', 'Đọc chỉ số huyết áp, tính BMI', 'list', '#2D6CDF', $tools, 'Dùng công cụ' );
	}
	$explore = get_page_by_path( 'kien-thuc-y-khoa' );

	/* ItemList: chỉ các nhóm có trang đích thật */
	$items = array();
	$pos   = 1;
	foreach ( $data['groups'] as $g ) {
		if ( $g['destination_url'] && ! $g['destination_name'] ) {
			$items[] = array( '@type' => 'ListItem', 'position' => $pos++, 'name' => $g['name'], 'url' => $g['destination_url'] );
		}
	}
	$ld = $items ? '<script type="application/ld+json">' . wp_json_encode( array( '@context' => 'https://schema.org', '@type' => 'ItemList', 'name' => 'Bản đồ sức khỏe – chuyên đề', 'itemListElement' => $items ), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) . '</script>' : '';

	$json = wp_json_encode( array( 'groups' => $data['groups'], 'index' => $data['index'] ), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_HEX_AMP );

	ob_start();
	?>
<section class="bm" aria-labelledby="bm-h1">
<?php echo fdbm_sprite(); // phpcs:ignore ?>
<div class="bm-wrap">
	<div class="bm-head">
		<p class="bm-eyebrow">Family Doctor · Y học gia đình</p>
		<h1 class="bm-title" id="bm-h1">Bản đồ sức khỏe <span class="dash">–</span> <span class="g">Tra cứu bệnh lý theo chuyên đề</span></h1>
		<p class="bm-lead">Chọn một cơ quan trên hình hoặc một chuyên đề để xem bệnh lý thường gặp, bài viết và cách phòng bệnh cho bạn và gia đình.</p>
	</div>
	<div class="bm-side-m">
		<?php echo fdbm_search_html( 'bm-q-m', $data['popular'], true ); // phpcs:ignore ?>
	</div>
	<div class="bm-map">
		<svg class="bm-lines" aria-hidden="true" focusable="false"></svg>
		<div class="bm-col l"><?php echo $cols['l']; // phpcs:ignore ?></div>
		<div class="bm-figure"><div class="bm-halo" aria-hidden="true"></div><?php echo $body; // phpcs:ignore ?><p class="bm-hint" aria-hidden="true">Chạm vào một cơ quan</p></div>
		<div class="bm-col r"><?php echo $cols['r']; // phpcs:ignore ?></div>
		<aside class="bm-side" aria-label="Tìm nhanh và cấp cứu">
			<?php echo fdbm_search_html( 'bm-q', $data['popular'] ); // phpcs:ignore ?>
			<?php echo fdbm_tool_html(); // phpcs:ignore ?>
			<?php echo fdbm_115_html(); // phpcs:ignore ?>
		</aside>
	</div>
	<section class="bm-panel" id="bm-panel" hidden aria-live="polite"></section>
	<div class="bm-side-m bm-side-m2">
		<?php echo fdbm_tool_html(); // phpcs:ignore ?>
		<?php echo fdbm_115_html(); // phpcs:ignore ?>
	</div>
	<div class="bm-life"><?php echo $life; // phpcs:ignore ?>
		<?php if ( $explore && 'publish' === $explore->post_status ) : ?>
		<div class="cta"><a class="bm-btn" href="<?php echo esc_url( get_permalink( $explore ) ); ?>">Khám phá ngay</a></div>
		<?php endif; ?>
	</div>
	<p class="bm-note">Thông tin chỉ mang tính chất tham khảo, không thay thế khám và tư vấn trực tiếp của bác sĩ. Các màu trên hình người dùng để điều hướng chuyên đề, không dùng để tự chẩn đoán bệnh.</p>
</div>
<script type="application/json" id="bm-data"><?php echo $json; // phpcs:ignore ?></script>
<?php echo $ld; // phpcs:ignore ?>
</section>
	<?php
	return ob_get_clean();
}
