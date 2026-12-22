<?php
/**
 * Family Doctor – chức năng của giao diện.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'FD_VERSION', '1.1.1' );

add_action( 'after_setup_theme', 'fd_setup' );
function fd_setup() {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'style', 'script' ) );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'automatic-feed-links' );
	add_image_size( 'fd-card', 720, 405, true );
	add_editor_style( 'assets/css/main.css' );
	remove_theme_support( 'core-block-patterns' );
}

/** Theme cần plugin Family Doctor Core cho thông tin tác giả, người duyệt, tóm tắt, FAQ. */
function fd_has_core() {
	return function_exists( 'fdc_review' );
}

add_action(
	'admin_notices',
	static function () {
		if ( ! fd_has_core() && current_user_can( 'activate_plugins' ) ) {
			echo '<div class="notice notice-warning"><p><b>Giao diện Family Doctor</b> cần plugin <b>Family Doctor Core</b>. Hãy cài và kích hoạt plugin này (Plugin → Cài mới → Tải plugin lên).</p></div>';
		}
	}
);

/* ───────────── Tài nguyên ───────────── */
add_action( 'wp_enqueue_scripts', 'fd_assets' );
function fd_assets() {
	$uri = get_template_directory_uri();
	wp_enqueue_style( 'fd-fonts', $uri . '/assets/fonts/fonts.css', array(), FD_VERSION );
	wp_enqueue_style( 'fd-main', $uri . '/assets/css/main.css', array( 'fd-fonts' ), FD_VERSION );
	wp_enqueue_script( 'fd-main', $uri . '/assets/js/main.js', array(), FD_VERSION, array( 'in_footer' => true, 'strategy' => 'defer' ) );
	// Giao diện không dùng thư viện CSS của giao diện khối cho nội dung nhập từ HTML; chỉ giữ khi bài dùng khối.
	if ( ! is_singular() || ! has_blocks() ) {
		wp_dequeue_style( 'wp-block-library' );
		wp_dequeue_style( 'classic-theme-styles' );
		wp_dequeue_style( 'global-styles' );
	}
}

add_action( 'wp_head', 'fd_head_extras', 1 );
function fd_head_extras() {
	$uri = get_template_directory_uri();
	echo '<meta name="theme-color" content="#123D68">' . "\n";
	echo '<link rel="icon" type="image/svg+xml" href="' . esc_url( $uri . '/assets/favicon.svg' ) . '">' . "\n";
	echo '<link rel="icon" type="image/png" sizes="32x32" href="' . esc_url( $uri . '/assets/favicon-32.png' ) . '">' . "\n";
	echo '<link rel="apple-touch-icon" href="' . esc_url( $uri . '/assets/apple-touch-icon.png' ) . '">' . "\n";
	foreach ( array( 'be-vietnam-pro-400-vietnamese.woff2', 'be-vietnam-pro-400-latin.woff2' ) as $f ) {
		echo '<link rel="preload" href="' . esc_url( $uri . '/assets/fonts/' . $f ) . '" as="font" type="font/woff2" crossorigin>' . "\n";
	}
}

// Bỏ emoji và các script không cần cho người đọc.
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );
remove_action( 'wp_head', 'wlwmanifest_link' );
remove_action( 'wp_head', 'rsd_link' );
remove_action( 'wp_head', 'wp_shortlink_wp_head' );

/* ───────────── Hàm hỗ trợ ───────────── */
function fd_icon( $name, $class = '' ) {
	return '<svg class="i ' . esc_attr( $class ) . '" aria-hidden="true"><use href="' . esc_url( get_template_directory_uri() . '/assets/icons.svg#' . $name ) . '"/></svg>';
}

function fd_zalo_url() {
	$n = function_exists( 'fdc_option' ) ? fdc_option( 'zalo', '0935498866' ) : '0935498866';
	return 'https://zalo.me/' . rawurlencode( $n );
}

function fd_zalo_display() {
	$n = function_exists( 'fdc_option' ) ? fdc_option( 'zalo', '0935498866' ) : '0935498866';
	return preg_replace( '/^(\d{4})(\d{3})(\d{3})$/', '$1 $2 $3', $n );
}

/** Menu chính: 7 mục theo đặc tả. */
function fd_nav_items() {
	$cat = static function ( $slug ) {
		$t = get_term_by( 'slug', $slug, 'category' );
		return $t ? get_category_link( $t ) : home_url( '/' . $slug . '/' );
	};
	return array(
		array( 'Trang chủ', home_url( '/' ), is_front_page() ),
		array( 'Tra cứu bệnh lý', get_post_type_archive_link( 'benh_ly' ) ?: home_url( '/benh-ly/' ), is_post_type_archive( 'benh_ly' ) || is_singular( 'benh_ly' ) ),
		array( 'Triệu chứng', home_url( '/trieu-chung/' ), is_tax( 'trieu_chung' ) || is_page( 'trieu-chung' ) ),
		array( 'Sức khỏe gia đình', $cat( 'suc-khoe-gia-dinh' ), is_category( 'suc-khoe-gia-dinh' ) ),
		array( 'Kiến thức y khoa', home_url( '/kien-thuc-y-khoa/' ), is_page( 'kien-thuc-y-khoa' ) || is_singular( 'post' ) || ( is_category() && ! is_category( 'suc-khoe-gia-dinh' ) ) || is_tax( 'chuyen_de' ) ),
		array( 'Công cụ sức khỏe', home_url( '/cong-cu-suc-khoe/' ), is_page( 'cong-cu-suc-khoe' ) ),
		array( 'Về Family Doctor', home_url( '/gioi-thieu/' ), is_page( array( 'gioi-thieu', 'doi-ngu-chuyen-mon', 'quy-trinh-bien-tap', 'chinh-sach-kiem-duyet-y-khoa', 'lien-he' ) ) || is_author() ),
	);
}

function fd_breadcrumb( $items ) {
	$out = '<nav class="crumb" aria-label="Đường dẫn"><ol>';
	$n   = count( $items );
	foreach ( $items as $i => $it ) {
		$out .= '<li>' . ( $i < $n - 1 && $it[1] ? '<a href="' . esc_url( $it[1] ) . '">' . esc_html( $it[0] ) . '</a>' : '<span aria-current="page">' . esc_html( $it[0] ) . '</span>' ) . '</li>';
	}
	return $out . '</ol></nav>';
}

function fd_cat_icon( $slug ) {
	$map = array(
		'kien-thuc-tieu-hoa' => 'stomach', 'gan-mat-tuy' => 'droplet', 'tim-mach' => 'heart-pulse', 'noi-tiet' => 'flask', 'than-tiet-nieu' => 'kidney',
		'ho-hap' => 'wind', 'than-kinh' => 'brain', 'co-xuong-khop' => 'bone', 'suc-khoe-gia-dinh' => 'users',
	);
	return $map[ $slug ] ?? 'book-open';
}

/** Thẻ bài viết dùng chung cho mọi danh sách. */
function fd_card( $post = null ) {
	$post = get_post( $post );
	if ( ! $post ) {
		return '';
	}
	$cat   = function_exists( 'fdc_primary_category' ) ? fdc_primary_category( $post->ID ) : null;
	$label = $cat ? $cat->name : ( 'benh_ly' === $post->post_type ? 'Bệnh lý' : '' );
	$thumb = fd_thumb_html( $post->ID, 'fd-card' );
	$desc  = has_excerpt( $post ) ? get_the_excerpt( $post ) : '';
	ob_start();
	?>
	<a class="art-card" href="<?php echo esc_url( get_permalink( $post ) ); ?>">
		<span class="thumb"><?php echo $thumb ?: fd_icon( 'book-open', 'lg' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
		<span class="txt">
			<?php if ( $label ) : ?><span class="tag-cat"><?php echo esc_html( $label ); ?></span><?php endif; ?>
			<h3><?php echo esc_html( get_the_title( $post ) ); ?></h3>
			<?php if ( $desc ) : ?><p><?php echo esc_html( wp_trim_words( $desc, 24, '…' ) ); ?></p><?php endif; ?>
			<span class="byline-mini">
				<span><?php echo fd_icon( 'user' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php echo esc_html( get_the_author_meta( 'display_name', $post->post_author ) ); ?></span>
				<span><?php echo fd_icon( 'calendar' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php echo esc_html( get_the_modified_date( '', $post ) ); ?></span>
			</span>
		</span>
	</a>
	<?php
	return ob_get_clean();
}

/** Ảnh đại diện (thư viện media) hoặc ảnh đầu bài từ đường dẫn có sẵn. */
function fd_thumb_html( $post_id, $size = 'large' ) {
	if ( has_post_thumbnail( $post_id ) ) {
		return get_the_post_thumbnail( $post_id, $size, array( 'loading' => 'lazy', 'alt' => '' ) );
	}
	$url = get_post_meta( $post_id, 'fdc_hero_url', true );
	if ( $url ) {
		return '<img src="' . esc_url( $url ) . '" alt="" loading="lazy" decoding="async">';
	}
	return '';
}

/** Khối "Bạn đang đọc bài số mấy" trong chuyên đề. */
function fd_series_nav( $post_id ) {
	if ( ! function_exists( 'fdc_series' ) ) {
		return null;
	}
	$s = fdc_series( $post_id );
	if ( ! $s || count( $s['posts'] ) < 2 ) {
		return null;
	}
	$ids = wp_list_pluck( $s['posts'], 'ID' );
	$pos = array_search( $post_id, $ids, true );
	return array(
		'term'  => $s['term'],
		'posts' => $s['posts'],
		'pos'   => $pos,
		'prev'  => ( false !== $pos && $pos > 0 ) ? $s['posts'][ $pos - 1 ] : null,
		'next'  => ( false !== $pos && $pos < count( $ids ) - 1 ) ? $s['posts'][ $pos + 1 ] : null,
	);
}

/* ───────────── Truy vấn ───────────── */
add_action( 'pre_get_posts', 'fd_tune_queries' );
function fd_tune_queries( $q ) {
	if ( is_admin() || ! $q->is_main_query() ) {
		return;
	}
	if ( $q->is_post_type_archive( 'benh_ly' ) ) {
		$q->set( 'posts_per_page', 24 );
		$q->set( 'orderby', 'title' );
		$q->set( 'order', 'ASC' );
	} elseif ( $q->is_category() || $q->is_tax( 'chuyen_de' ) || $q->is_tax( 'trieu_chung' ) ) {
		$q->set( 'posts_per_page', 12 );
		if ( $q->is_tax( 'chuyen_de' ) ) {
			$q->set( 'meta_key', 'fdc_series_order' );
			$q->set( 'orderby', array( 'meta_value_num' => 'ASC', 'date' => 'ASC' ) );
		}
	}
}

// Chuyên mục lấy cả bài thuộc loại "Bệnh lý".
add_action(
	'pre_get_posts',
	static function ( $q ) {
		if ( ! is_admin() && $q->is_main_query() && $q->is_category() ) {
			$q->set( 'post_type', array( 'post', 'benh_ly' ) );
		}
	}
);

add_filter( 'excerpt_more', '__return_empty_string' );
add_filter( 'excerpt_length', static function () {
	return 30;
} );

/* ───────────── Ảnh chia sẻ mặc định (Zalo, Facebook) khi bài không có ảnh đại diện dùng được ─────────────
 * Rank Math: hai bộ lọc dưới đây đặt ảnh mặc định nếu chưa có ảnh. Nếu ảnh chia sẻ không hiện, đặt ảnh mặc định
 * thủ công trong Rank Math → Titles & Meta → Global Meta → OpenGraph Thumbnail.
 */
function fd_default_og_image( $image = '' ) {
	return $image ? $image : get_template_directory_uri() . '/assets/og-default.png';
}
add_filter( 'rank_math/opengraph/facebook/image', 'fd_default_og_image', 20 );
add_filter( 'rank_math/opengraph/twitter/image', 'fd_default_og_image', 20 );
