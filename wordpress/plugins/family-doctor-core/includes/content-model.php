<?php
/**
 * Mô hình nội dung: loại nội dung "Bệnh lý", phân loại "Chuyên đề" và "Triệu chứng",
 * các trường meta y khoa, và đường dẫn tĩnh giữ nguyên URL cũ của website.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

add_action( 'init', 'fdc_register_content_model' );
function fdc_register_content_model() {
	register_post_type(
		'benh_ly',
		array(
			'labels'       => array(
				'name'          => 'Bệnh lý',
				'singular_name' => 'Bệnh lý',
				'add_new_item'  => 'Thêm bệnh lý',
				'edit_item'     => 'Sửa bệnh lý',
				'all_items'     => 'Tất cả bệnh lý',
				'search_items'  => 'Tìm bệnh lý',
			),
			'public'       => true,
			'has_archive'  => 'benh-ly',
			'rewrite'      => array( 'slug' => 'benh-ly', 'with_front' => false ),
			'menu_icon'    => 'dashicons-heart',
			'menu_position' => 5,
			'show_in_rest' => true,
			'supports'     => array( 'title', 'editor', 'thumbnail', 'excerpt', 'revisions', 'author' ),
			'taxonomies'   => array( 'category' ),
		)
	);

	register_taxonomy(
		'chuyen_de',
		array( 'post', 'benh_ly' ),
		array(
			'labels'            => array( 'name' => 'Chuyên đề', 'singular_name' => 'Chuyên đề', 'add_new_item' => 'Thêm chuyên đề', 'all_items' => 'Tất cả chuyên đề' ),
			'public'            => true,
			'hierarchical'      => false,
			'show_admin_column' => true,
			'show_in_rest'      => true,
			'rewrite'           => array( 'slug' => 'chuyen-de', 'with_front' => false ),
		)
	);

	register_taxonomy(
		'trieu_chung',
		array( 'benh_ly', 'post' ),
		array(
			'labels'            => array( 'name' => 'Triệu chứng', 'singular_name' => 'Triệu chứng', 'add_new_item' => 'Thêm triệu chứng', 'all_items' => 'Tất cả triệu chứng' ),
			'public'            => true,
			'hierarchical'      => false,
			'show_admin_column' => true,
			'show_in_rest'      => true,
			'rewrite'           => array( 'slug' => 'trieu-chung', 'with_front' => false ),
		)
	);

	// Các trường meta (đăng ký để có trong REST API và được làm sạch khi lưu).
	foreach ( array( 'post', 'benh_ly' ) as $type ) {
		foreach ( fdc_meta_fields() as $key => $def ) {
			register_post_meta(
				$type,
				$key,
				array(
					'single'            => true,
					'type'              => $def['type'],
					'show_in_rest'      => true,
					'sanitize_callback' => $def['sanitize'],
					'auth_callback'     => static function () {
						return current_user_can( 'edit_posts' );
					},
				)
			);
		}
	}

	// Trang tác giả: /bac-si/<tên>/
	global $wp_rewrite;
	$wp_rewrite->author_base = 'bac-si';
}

/**
 * Danh sách trường meta y khoa. Giá trị rỗng nghĩa là chưa có dữ liệu và sẽ không hiển thị.
 */
function fdc_meta_fields() {
	return array(
		'fdc_summary'       => array( 'type' => 'string', 'sanitize' => 'sanitize_textarea_field' ),
		'fdc_read_time'     => array( 'type' => 'string', 'sanitize' => 'sanitize_text_field' ),
		'fdc_reviewer_id'   => array( 'type' => 'integer', 'sanitize' => 'absint' ),
		'fdc_review_date'   => array( 'type' => 'string', 'sanitize' => 'fdc_sanitize_date' ),
		'fdc_references'    => array( 'type' => 'string', 'sanitize' => 'fdc_sanitize_html_lines' ),
		'fdc_faq'           => array( 'type' => 'string', 'sanitize' => 'fdc_sanitize_html_lines' ),
		'fdc_series_order'  => array( 'type' => 'integer', 'sanitize' => 'absint' ),
		'fdc_featured'      => array( 'type' => 'boolean', 'sanitize' => 'rest_sanitize_boolean' ),
		'fdc_seo_title'     => array( 'type' => 'string', 'sanitize' => 'sanitize_text_field' ),
		'fdc_seo_desc'      => array( 'type' => 'string', 'sanitize' => 'sanitize_text_field' ),
		'fdc_hero_url'      => array( 'type' => 'string', 'sanitize' => 'esc_url_raw' ),
		'fdc_hero_alt'      => array( 'type' => 'string', 'sanitize' => 'sanitize_text_field' ),
		'fdc_hero_caption'  => array( 'type' => 'string', 'sanitize' => 'sanitize_text_field' ),
	);
}

function fdc_sanitize_date( $value ) {
	$value = sanitize_text_field( (string) $value );
	return preg_match( '/^\d{4}-\d{2}-\d{2}$/', $value ) && strtotime( $value ) ? $value : '';
}

function fdc_sanitize_html_lines( $value ) {
	return wp_kses(
		(string) $value,
		array(
			'a'      => array( 'href' => true, 'target' => true, 'rel' => true ),
			'i'      => array(),
			'em'     => array(),
			'b'      => array(),
			'strong' => array(),
		)
	);
}

/* ───────────── Đường dẫn tĩnh: chuyên mục không có tiền tố /category/ ─────────────
 * Cho phép URL /kien-thuc-tieu-hoa/ (trang chuyên mục) và /kien-thuc-tieu-hoa/<bài>/ (bài viết)
 * giống hệt URL của website cũ.
 */
add_filter( 'category_link', 'fdc_category_link' );
function fdc_category_link( $link ) {
	return preg_replace( '#/category/#', '/', $link, 1 );
}

add_filter( 'category_rewrite_rules', 'fdc_category_rewrite_rules' );
function fdc_category_rewrite_rules( $rules ) {
	$new = array();
	foreach ( get_categories( array( 'hide_empty' => false ) ) as $cat ) {
		$path = get_category_parents( $cat->term_id, false, '/', true );
		if ( is_wp_error( $path ) ) {
			continue;
		}
		$path                                    = trim( $path, '/' );
		$new[ "({$path})/feed/(feed|rdf|rss|rss2|atom)/?$" ] = 'index.php?category_name=$matches[1]&feed=$matches[2]';
		$new[ "({$path})/page/?([0-9]{1,})/?$" ]             = 'index.php?category_name=$matches[1]&paged=$matches[2]';
		$new[ "({$path})/?$" ]                               = 'index.php?category_name=$matches[1]';
	}
	return $new;
}

foreach ( array( 'created_category', 'edited_category', 'delete_category' ) as $fdc_hook ) {
	add_action( $fdc_hook, 'fdc_flush_on_category_change' );
}
function fdc_flush_on_category_change() {
	flush_rewrite_rules( false );
}
