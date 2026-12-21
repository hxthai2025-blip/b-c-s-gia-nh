<?php
/**
 * Hàm dùng chung cho plugin và theme.
 * Nguyên tắc: không tự tạo thông tin. Trường nào chưa có dữ liệu thì trả về rỗng và không hiển thị.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

function fdc_option( $key, $default = '' ) {
	$opts = get_option( 'fdc_settings', array() );
	return isset( $opts[ $key ] ) && '' !== $opts[ $key ] ? $opts[ $key ] : $default;
}

/**
 * Thông tin hiển thị của một người dùng (tác giả hoặc người duyệt).
 * Chỉ gồm các trường quản trị viên đã nhập trong hồ sơ.
 */
function fdc_person( $user_id ) {
	$user = get_userdata( (int) $user_id );
	if ( ! $user ) {
		return null;
	}
	return array(
		'id'    => $user->ID,
		'name'  => $user->display_name,
		'title' => (string) get_user_meta( $user->ID, 'fdc_title', true ),
		'dept'  => (string) get_user_meta( $user->ID, 'fdc_dept', true ),
		'org'   => (string) get_user_meta( $user->ID, 'fdc_org', true ),
		'bio'   => (string) get_user_meta( $user->ID, 'description', true ),
		'url'   => get_author_posts_url( $user->ID ),
	);
}

function fdc_person_affiliation( $p ) {
	return implode( ', ', array_filter( array( $p['dept'] ?? '', $p['org'] ?? '' ) ) );
}

/**
 * Thông tin duyệt chuyên môn của bài. Chỉ coi là "đã duyệt" khi có CẢ người duyệt VÀ ngày duyệt.
 *
 * @return array{reviewed:bool,person:?array,date:string,same_as_author:bool}
 */
function fdc_review( $post_id ) {
	$date = (string) get_post_meta( $post_id, 'fdc_review_date', true );
	$rid  = (int) get_post_meta( $post_id, 'fdc_reviewer_id', true );
	if ( ! $rid ) {
		$rid = (int) fdc_option( 'default_reviewer', 0 );
	}
	$person = $rid ? fdc_person( $rid ) : null;
	$author = (int) get_post_field( 'post_author', $post_id );
	return array(
		'reviewed'       => ( $date && $person ),
		'person'         => $person,
		'date'           => $date,
		'same_as_author' => ( $rid && $rid === $author ),
	);
}

/**
 * Tách chuỗi thành các dòng.
 * Bắt buộc có cờ u (UTF-8): không có cờ này, \R khớp cả byte 0x85 nằm trong chữ "ễ"
 * (E1 BB 85), cắt đôi chữ và làm mất cả dòng khi hiển thị (ví dụ "nhiễm", "dễ", "diễn").
 *
 * @param string $raw     Chuỗi gốc.
 * @param bool   $blocks  true: tách theo dòng trống (khối); false: tách theo từng dòng.
 * @return string[]
 */
function fdc_split_lines( $raw, $blocks = false ) {
	$raw   = (string) $raw;
	$parts = preg_split( $blocks ? '/\R\s*\R/u' : '/\R/u', $raw );
	if ( false === $parts ) {
		// Chuỗi không phải UTF-8 hợp lệ: chỉ tách theo ký tự xuống dòng ASCII, không đụng tới byte khác.
		$parts = preg_split( $blocks ? '/(?:\r\n|\r|\n)(?:[ \t]*(?:\r\n|\r|\n))+/' : '/\r\n|\r|\n/', $raw );
	}
	return is_array( $parts ) ? $parts : array( $raw );
}

/** Tóm tắt nhanh: mỗi dòng một ý. */
function fdc_summary_items( $post_id ) {
	$raw = (string) get_post_meta( $post_id, 'fdc_summary', true );
	return array_values( array_filter( array_map( 'trim', fdc_split_lines( $raw ) ) ) );
}

/** Tài liệu tham khảo: mỗi dòng một tài liệu (cho phép liên kết, in nghiêng). */
function fdc_reference_items( $post_id ) {
	$raw = (string) get_post_meta( $post_id, 'fdc_references', true );
	return array_values( array_filter( array_map( 'trim', fdc_split_lines( $raw ) ) ) );
}

/**
 * Câu hỏi thường gặp. Định dạng: các khối cách nhau một dòng trống;
 * dòng đầu của khối là câu hỏi, các dòng sau là câu trả lời.
 *
 * @return array<int,array{q:string,a:string}>
 */
function fdc_faq_items( $post_id ) {
	$raw = trim( (string) get_post_meta( $post_id, 'fdc_faq', true ) );
	if ( '' === $raw ) {
		return array();
	}
	$out = array();
	foreach ( fdc_split_lines( $raw, true ) as $block ) {
		$lines = fdc_split_lines( trim( $block ) );
		$q     = trim( (string) array_shift( $lines ) );
		$a     = trim( implode( ' ', $lines ) );
		if ( '' !== $q && '' !== $a ) {
			$out[] = array( 'q' => $q, 'a' => $a );
		}
	}
	return $out;
}

/** Các bài cùng chuyên đề, sắp theo số thứ tự bài. */
function fdc_series( $post_id ) {
	$terms = get_the_terms( $post_id, 'chuyen_de' );
	if ( ! $terms || is_wp_error( $terms ) ) {
		return null;
	}
	$term  = $terms[0];
	$posts = get_posts(
		array(
			'post_type'      => 'post',
			'posts_per_page' => 50,
			'tax_query'      => array( array( 'taxonomy' => 'chuyen_de', 'field' => 'term_id', 'terms' => $term->term_id ) ),
			'meta_key'       => 'fdc_series_order',
			'orderby'        => array( 'meta_value_num' => 'ASC', 'date' => 'ASC' ),
			'no_found_rows'  => true,
		)
	);
	return array( 'term' => $term, 'posts' => $posts );
}

/** Bài liên quan: ưu tiên cùng chuyên đề, sau đó cùng chuyên mục. */
function fdc_related( $post_id, $limit = 3 ) {
	$type = get_post_type( $post_id );
	$args = array(
		'post_type'      => $type,
		'post__not_in'   => array( $post_id ),
		'posts_per_page' => $limit,
		'no_found_rows'  => true,
	);
	$series = ( 'post' === $type ) ? fdc_series( $post_id ) : null;
	if ( $series ) {
		$ids = wp_list_pluck( $series['posts'], 'ID' );
		$pos = array_search( $post_id, $ids, true );
		if ( false !== $pos && count( $ids ) > 1 ) {
			$rel = array();
			for ( $i = 1; $i <= min( $limit, count( $ids ) - 1 ); $i++ ) {
				$rel[] = get_post( $ids[ ( $pos + $i ) % count( $ids ) ] );
			}
			return $rel;
		}
	}
	$cats = wp_get_post_categories( $post_id );
	if ( $cats ) {
		$args['category__in'] = $cats;
	}
	return get_posts( $args );
}

/** Tên chuyên mục "chính" của bài (chuyên mục đầu tiên). */
function fdc_primary_category( $post_id ) {
	$cats = get_the_category( $post_id );
	return $cats ? $cats[0] : null;
}
