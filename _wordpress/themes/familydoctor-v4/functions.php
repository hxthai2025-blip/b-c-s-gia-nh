<?php
/**
 * Giao diện con: chỉ thay trang chủ. Mọi trang khác chạy bằng theme gốc "familydoctor".
 */
defined( 'ABSPATH' ) || exit;

define( 'FD4_VERSION', '0.1.0' );

add_action( 'wp_enqueue_scripts', 'fd4_assets', 20 );
function fd4_assets() {
	if ( ! is_front_page() ) {
		return;
	}
	$uri = get_stylesheet_directory_uri();
	wp_enqueue_style( 'fd4-fonts', $uri . '/assets/fonts/fonts.css', array(), FD4_VERSION );
	wp_enqueue_style( 'fd4-home', $uri . '/assets/css/v4.css', array( 'fd-main', 'fd4-fonts' ), FD4_VERSION );
	wp_enqueue_script( 'fd4-map', $uri . '/assets/js/map.js', array(), FD4_VERSION, array( 'in_footer' => true, 'strategy' => 'defer' ) );
}

add_filter( 'body_class', function ( $c ) {
	if ( is_front_page() ) {
		$c[] = 'fd4-home';
	}
	return $c;
} );

/** Tìm một bài hoặc trang theo slug (bài mới là "post", các trang chuyên đề cũ là "page"). */
function fd4_find( $slug ) {
	$p = get_posts(
		array(
			'name'           => $slug,
			'post_type'      => array( 'post', 'page', 'benh_ly' ),
			'post_status'    => 'publish',
			'posts_per_page' => 1,
			'no_found_rows'  => true,
		)
	);
	return $p ? $p[0] : null;
}

/** Danh sách [tiêu đề ngắn, slug] cho từng vùng. Chỉ trỏ tới bài đã đăng thật; không có thì bỏ qua. */
function fd4_regions() {
	$img = function ( $f ) {
		return home_url( '/assets/img/' . $f );
	};
	$def = array(
		'hsp' => array(
			'title' => 'Hạ sườn phải',
			'desc'  => 'Vùng của gan, túi mật và đường mật.',
			'img'   => $img( 'soi-tui-mat/soi-tui-mat-giai-phau.webp' ),
			'items' => array(
				array( 'Sỏi túi mật: nguyên nhân, dấu hiệu, điều trị', 'soi-tui-mat-nguyen-nhan-trieu-chung-dieu-tri' ),
			),
		),
		'tv'  => array(
			'title' => 'Thượng vị',
			'desc'  => 'Vùng của dạ dày và đoạn cuối thực quản.',
			'img'   => $img( 'gerd/gerd-giai-phau-trao-nguoc-co-nhan.webp' ),
			'items' => array(
				array( 'GERD là gì? Phân biệt với viêm loét dạ dày', 'gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day' ),
				array( 'Chế độ ăn cho người bị trào ngược', 'trao-nguoc-da-day-nen-an-gi-kieng-gi' ),
				array( 'GERD kháng trị: vì sao uống thuốc mãi không khỏi?', 'gerd-khang-tri-uong-thuoc-trao-nguoc-khong-khoi' ),
			),
		),
		'hm'  => array(
			'title' => 'Hậu môn – trực tràng',
			'desc'  => 'Trĩ, rò hậu môn và đi ngoài ra máu.',
			'img'   => $img( 'ro-hau-mon/infographic-ro-hau-mon.webp' ),
			'items' => array(
				array( 'Bệnh trĩ là gì? Nguyên nhân, triệu chứng, điều trị', 'benh-tri-la-gi-nguyen-nhan-trieu-chung-dieu-tri' ),
				array( 'Đi ngoài ra máu: khi nào cần đi khám?', 'dau-hieu-benh-tri-di-ngoai-ra-mau' ),
				array( 'Rò hậu môn (mạch lươn)', 'ro-hau-mon-mach-luon' ),
			),
		),
	);
	$out = array();
	foreach ( $def as $k => $r ) {
		$list = array();
		foreach ( $r['items'] as $it ) {
			$p = fd4_find( $it[1] );
			if ( $p ) {
				$list[] = array( $it[0], get_permalink( $p ) );
			}
		}
		if ( $list ) {
			$out[ $k ] = array(
				'title' => $r['title'],
				'desc'  => $r['desc'],
				'img'   => $r['img'],
				'items' => $list,
			);
		}
	}
	return $out;
}

/** Số bài đã đăng trong một nhóm slug. */
function fd4_count( $slugs ) {
	$n = 0;
	foreach ( $slugs as $s ) {
		if ( fd4_find( $s ) ) {
			$n++;
		}
	}
	return $n;
}
