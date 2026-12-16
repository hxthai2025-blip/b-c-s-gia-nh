<?php
/**
 * Công cụ "Tra cứu theo triệu chứng". Dữ liệu trong data/trieu-chung.json (sinh từ _src/trieu_chung.py).
 * Không chẩn đoán: chỉ gợi ý các bệnh cảnh thường gặp và mức độ cần đi khám.
 */
defined( 'ABSPATH' ) || exit;

function fdbm_symptom_data() {
	static $d = null;
	if ( null === $d ) {
		$raw = file_get_contents( FDBM_DIR . 'data/trieu-chung.json' ); // phpcs:ignore WordPress.WP.AlternativeFunctions
		$d   = json_decode( $raw, true );
		if ( ! is_array( $d ) ) {
			$d = array( 'symptoms' => array(), 'levels' => array(), 'refs' => array() );
		}
		/* đổi đường dẫn nội bộ dạng "/..." sang URL của site, bỏ liên kết tới bài chưa đăng */
		foreach ( $d['symptoms'] as &$s ) {
			foreach ( $s['conditions'] as &$c ) {
				if ( ! empty( $c['link'] ) ) {
					$c['link'] = fdbm_internal_link( $c['link'] );
					if ( ! $c['link'] ) {
						unset( $c['link'] );
					}
				}
			}
		}
	}
	return $d;
}

/** Chỉ giữ liên kết nội bộ trỏ tới nội dung đã đăng. */
function fdbm_internal_link( $path ) {
	$path = trim( $path, '/' );
	$seg  = explode( '/', $path );
	if ( 'chuyen-de' === $seg[0] && isset( $seg[1] ) ) {
		return fdbm_ref_url( 'term:' . $seg[1] );
	}
	if ( 1 === count( $seg ) ) {
		$c = get_category_by_slug( $seg[0] );
		return ( $c && $c->count > 0 ) ? get_category_link( $c ) : '';
	}
	return fdbm_post_url( end( $seg ) );
}

function fdbm_render_symptoms() {
	$d      = fdbm_symptom_data();
	$danger = fdbm_danger_url();
	$icons  = array(
		'thermo'  => '<path d="M20 28V9a4 4 0 0 1 8 0v19a8 8 0 1 1-8 0z"/><path d="M24 20v12"/>',
		'child'   => '<circle cx="24" cy="12" r="6"/><path d="M14 42l3-14h14l3 14M12 24l6-4h12l6 4"/>',
		'lungs'   => '<path d="M24 5v15m0 0-4 4m4-4 4 4"/><path d="M19 13c-6-2-11 4-12 12l-1 9c0 4 3 6 7 5l6-2c2-1 3-3 3-5V17c0-2-1-4-3-4zM29 13c6-2 11 4 12 12l1 9c0 4-3 6-7 5l-6-2c-2-1-3-3-3-5V17c0-2 1-4 3-4z"/>',
		'throat'  => '<path d="M16 6c0 10 2 14 2 20s-4 10-4 16M32 6c0 10-2 14-2 20s4 10 4 16"/><path d="M20 22h8"/>',
		'heart'   => '<path d="M24 41C10 31 6 23 6 16.5a9 9 0 0 1 18-2.5 9 9 0 0 1 18 2.5C42 23 38 31 24 41z"/>',
		'brain'   => '<path d="M19 9a6 6 0 0 0-8 6 6 6 0 0 0-3 8 6 6 0 0 0 3 9 6 6 0 0 0 10 5V8a4 4 0 0 0-2 1zM29 9a6 6 0 0 1 8 6 6 6 0 0 1 3 8 6 6 0 0 1-3 9 6 6 0 0 1-10 5V8a4 4 0 0 1 2 1z"/>',
		'stomach' => '<path d="M17 5h7M20 5v9c0 4-7 7-7 15a10 10 0 0 0 20 0c0-7-6-9-6-14V9"/>',
		'drop'    => '<path d="M24 5S11 19 11 28a13 13 0 0 0 26 0C37 19 24 5 24 5z"/>',
		'bone'    => '<path d="M17 31 31 17"/><circle cx="13" cy="31" r="4"/><circle cx="17" cy="35" r="4"/><circle cx="31" cy="13" r="4"/><circle cx="35" cy="17" r="4"/>',
		'skin'    => '<path d="M8 12c5-3 9 3 16 0s11 3 16 0M8 24c5-3 9 3 16 0s11 3 16 0M8 36c5-3 9 3 16 0s11 3 16 0"/>',
	);
	$out   = array();
	$out[] = '<div class="fd-tc" data-danger="' . esc_url( $danger ) . '">';
	$out[] = '<div class="fd-tc-warn"><strong>Đây không phải công cụ chẩn đoán.</strong> Công cụ giúp bạn biết các bệnh cảnh thường gặp có triệu chứng tương tự và mức độ cần đi khám. Nếu đang có dấu hiệu nguy hiểm, hãy <a href="tel:115">gọi 115</a> ngay.</div>';
	$out[] = '<h2 class="fd-tc-h">Bước 1. Bạn đang gặp triệu chứng nào?</h2><div class="fd-tc-pick" role="tablist" aria-label="Triệu chứng chính">';
	foreach ( $d['symptoms'] as $s ) {
		$ic    = isset( $icons[ $s['icon'] ] ) ? $icons[ $s['icon'] ] : '';
		$out[] = '<a class="fd-tc-s" role="tab" href="#' . esc_attr( $s['id'] ) . '" data-id="' . esc_attr( $s['id'] ) . '" aria-selected="false"><svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">' . $ic . '</svg><span>' . esc_html( $s['name'] ) . '<small>' . esc_html( $s['area'] ) . '</small></span></a>';
	}
	$out[] = '</div>';

	/* Bản không cần JavaScript: mỗi triệu chứng là một khối có neo; JavaScript biến thành công cụ tương tác. */
	foreach ( $d['symptoms'] as $s ) {
		$out[] = '<section class="fd-tc-box" id="' . esc_attr( $s['id'] ) . '" data-id="' . esc_attr( $s['id'] ) . '">';
		$out[] = '<h2>' . esc_html( $s['name'] ) . '</h2><p class="fd-tc-intro">' . esc_html( $s['intro'] ) . '</p>';
		$out[] = '<h3 class="fd-tc-h">Bước 2. Đánh dấu các biểu hiện đi kèm</h3><div class="fd-tc-feat">';
		foreach ( $s['features'] as $f ) {
			$out[] = '<label class="' . ( ! empty( $f['red'] ) ? 'red' : '' ) . '"><input type="checkbox" value="' . esc_attr( $f['id'] ) . '"' . ( ! empty( $f['red'] ) ? ' data-red="1"' : '' ) . '><span>' . esc_html( $f['label'] ) . '</span></label>';
		}
		$out[] = '</div><div class="fd-tc-alert" hidden></div>';
		$out[] = '<h3 class="fd-tc-h">Bước 3. Bệnh cảnh thường gặp và việc nên làm</h3><ol class="fd-tc-list">';
		foreach ( $s['conditions'] as $c ) {
			$lv    = $c['level'];
			$out[] = '<li class="fd-tc-c lv-' . esc_attr( $lv ) . '" data-match="' . esc_attr( implode( ' ', $c['match'] ) ) . '">'
				. '<div class="hd"><b>' . esc_html( $c['name'] ) . '</b><span class="lv">' . esc_html( $d['levels'][ $lv ] ) . '</span></div>'
				. '<p>' . esc_html( $c['desc'] ) . '</p>'
				. '<p class="adv"><strong>Nên làm:</strong> ' . esc_html( $c['advice'] ) . '</p>'
				. ( ! empty( $c['link'] ) ? '<p class="more"><a href="' . esc_url( $c['link'] ) . '">Đọc bài liên quan</a></p>' : '' )
				. '<span class="mt" hidden></span></li>';
		}
		$out[] = '</ol><details class="fd-tc-refs"><summary>Tài liệu tham khảo</summary><ul>';
		foreach ( $s['refs'] as $r ) {
			$ref   = $d['refs'][ $r ];
			$out[] = '<li>' . ( $ref['url'] ? '<a href="' . esc_url( $ref['url'] ) . '" rel="nofollow noopener" target="_blank">' . esc_html( $ref['title'] ) . '</a>' : esc_html( $ref['title'] ) ) . '</li>';
		}
		$out[] = '</ul></details></section>';
	}
	$out[] = '<div class="fd-tc-legend"><h3>Cách đọc mức độ</h3><ul>';
	foreach ( $d['levels'] as $k => $v ) {
		$out[] = '<li class="lv-' . esc_attr( $k ) . '"><span class="lv">' . esc_html( $v ) . '</span></li>';
	}
	$out[] = '</ul>';
	if ( $danger ) {
		$out[] = '<p>Xem đầy đủ <a href="' . esc_url( $danger ) . '">các dấu hiệu nguy hiểm cần gọi 115</a>.</p>';
	}
	$out[] = '<p class="fd-tc-upd">Cập nhật nội dung: ' . esc_html( date_i18n( 'd/m/Y', strtotime( $d['updated'] ) ) ) . '. Thông tin chỉ mang tính chất tham khảo, không thay thế khám và tư vấn trực tiếp của bác sĩ.</p></div>';
	$out[] = '</div>';
	return implode( "\n", $out );
}
