<?php
/**
 * Khi kích hoạt: tạo trang "Dấu hiệu nguy hiểm" và trang công cụ "Tra cứu theo triệu chứng" nếu chưa có.
 * Không bao giờ ghi đè hay xóa trang đã có. Gỡ plugin cũng không xóa trang.
 */
defined( 'ABSPATH' ) || exit;

function fdbm_activate() {
	if ( false === get_option( 'fdbm_home_mode', false ) ) {
		add_option( 'fdbm_home_mode', 'preview' );
	}
	$author = get_current_user_id();

	if ( ! get_page_by_path( 'dau-hieu-nguy-hiem' ) ) {
		$id = wp_insert_post(
			array(
				'post_type'    => 'page',
				'post_status'  => 'publish',
				'post_title'   => 'Dấu hiệu nguy hiểm: khi nào cần gọi cấp cứu 115?',
				'post_name'    => 'dau-hieu-nguy-hiem',
				'post_content' => fdbm_danger_html(),
				'post_excerpt' => 'Các dấu hiệu cần gọi 115 ngay hoặc đi khám trong ngày ở người lớn, trẻ em, phụ nữ mang thai và người có bệnh mạn tính, biên soạn theo hướng dẫn NICE và WHO.',
				'post_author'  => $author,
			)
		);
		if ( $id && ! is_wp_error( $id ) ) {
			update_post_meta( $id, 'rank_math_description', 'Đột quỵ, đau ngực, khó thở, phản vệ, sốt ở trẻ nhỏ, sốt xuất huyết: các dấu hiệu cần gọi 115 ngay và việc nên làm trong lúc chờ xe cấp cứu.' );
		}
	}

	$parent = get_page_by_path( 'cong-cu-suc-khoe' );
	if ( ! get_page_by_path( 'cong-cu-suc-khoe/tra-cuu-theo-trieu-chung' ) ) {
		$id = wp_insert_post(
			array(
				'post_type'    => 'page',
				'post_status'  => 'publish',
				'post_title'   => 'Tra cứu theo triệu chứng',
				'post_name'    => 'tra-cuu-theo-trieu-chung',
				'post_parent'  => $parent ? $parent->ID : 0,
				'post_content' => '<!-- wp:shortcode -->[fd_tra_cuu_trieu_chung]<!-- /wp:shortcode -->',
				'post_excerpt' => 'Chọn triệu chứng đang gặp và các biểu hiện đi kèm để xem bệnh cảnh thường gặp, mức độ cần đi khám và dấu hiệu nguy hiểm.',
				'post_author'  => $author,
			)
		);
		if ( $id && ! is_wp_error( $id ) ) {
			update_post_meta( $id, 'rank_math_description', 'Công cụ tra cứu nhanh 16 triệu chứng thường gặp: sốt, ho, đau đầu, đau bụng, đau ngực… Gợi ý bệnh cảnh thường gặp và khi nào cần đi khám hoặc gọi 115.' );
		}
	}
	fdbm_flush();
}
