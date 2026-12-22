<?php
/**
 * Thiết lập ban đầu khi kích hoạt plugin. An toàn khi chạy lại nhiều lần (không ghi đè nội dung đã có).
 *
 * Việc làm: đường dẫn tĩnh, tên và múi giờ, chuyên mục, chuyên đề, trang cần có (bản nháp), xóa bài mẫu.
 * Không làm: không tạo nội dung y khoa, không điền thông tin bác sĩ, không đăng trang nào.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

function fdc_activate() {
	fdc_register_content_model();
	$was_default_name = in_array( get_option( 'blogname' ), array( '', 'My websites', 'WordPress' ), true );

	// Đường dẫn tĩnh giữ URL cũ: /kien-thuc-tieu-hoa/<bài>/
	update_option( 'permalink_structure', '/%category%/%postname%/' );
	update_option( 'category_base', '' );

	if ( $was_default_name ) {
		update_option( 'blogname', 'Family Doctor' );
	}
	if ( '' === get_option( 'blogdescription' ) || 'Just another WordPress site' === get_option( 'blogdescription' ) ) {
		update_option( 'blogdescription', 'Hiểu đúng bệnh. Chăm sóc đúng cách.' );
	}
	update_option( 'timezone_string', 'Asia/Ho_Chi_Minh' );
	update_option( 'date_format', 'd/m/Y' );
	update_option( 'time_format', 'H:i' );
	update_option( 'default_comment_status', 'closed' );
	update_option( 'default_ping_status', 'closed' );
	update_option( 'comment_registration', 1 );
	update_option( 'use_smilies', 0 );

	// Chuyên mục = chuyên khoa. Slug của Tiêu hóa giữ như website cũ.
	$cats = array(
		'kien-thuc-tieu-hoa' => 'Tiêu hóa',
		'gan-mat-tuy'        => 'Gan mật tụy',
		'tim-mach'           => 'Tim mạch',
		'noi-tiet'           => 'Nội tiết',
		'than-tiet-nieu'     => 'Thận – Tiết niệu',
		'ho-hap'             => 'Hô hấp',
		'than-kinh'          => 'Thần kinh',
		'co-xuong-khop'      => 'Cơ xương khớp',
		'suc-khoe-gia-dinh'  => 'Sức khỏe gia đình',
	);
	foreach ( $cats as $slug => $name ) {
		if ( ! term_exists( $slug, 'category' ) ) {
			wp_insert_term( $name, 'category', array( 'slug' => $slug ) );
		}
	}
	// Đổi "Chưa phân loại" thành Tiêu hóa để bài mới không rơi vào chuyên mục vô nghĩa.
	$default = get_term( (int) get_option( 'default_category' ), 'category' );
	$tieu    = get_term_by( 'slug', 'kien-thuc-tieu-hoa', 'category' );
	if ( $default && ! is_wp_error( $default ) && 'uncategorized' === $default->slug && $tieu ) {
		update_option( 'default_category', $tieu->term_id );
		wp_delete_term( $default->term_id, 'category' );
	}

	foreach ( array( 'gerd' => 'Trào ngược dạ dày – thực quản (GERD)', 'hau-mon-truc-trang' => 'Hậu môn – trực tràng' ) as $slug => $name ) {
		if ( ! term_exists( $slug, 'chuyen_de' ) ) {
			wp_insert_term( $name, 'chuyen_de', array( 'slug' => $slug ) );
		}
	}

	// Xóa nội dung mẫu mặc định của WordPress (chỉ khi còn nguyên bản gốc).
	$hello = get_page_by_path( 'hello-world', OBJECT, 'post' );
	if ( $hello && 'Hello world!' === $hello->post_title ) {
		wp_delete_post( $hello->ID, true );
	}
	$sample = get_page_by_path( 'sample-page', OBJECT, 'page' );
	if ( $sample && 'Sample Page' === $sample->post_title ) {
		wp_delete_post( $sample->ID, true );
	}
	$privacy = (int) get_option( 'wp_page_for_privacy_policy' );
	if ( $privacy ) {
		$pp = get_post( $privacy );
		if ( $pp && 'draft' === $pp->post_status ) {
			wp_delete_post( $privacy, true );
			delete_option( 'wp_page_for_privacy_policy' );
		}
	}

	// Trang cần có. Tạo ở trạng thái NHÁP, nội dung chỉ là khung; chủ website viết và đăng.
	$pages = array(
		'trieu-chung'                  => 'Triệu chứng',
		'kien-thuc-y-khoa'             => 'Kiến thức y khoa',
		'cong-cu-suc-khoe'             => 'Công cụ sức khỏe',
		'gioi-thieu'                   => 'Giới thiệu',
		'doi-ngu-chuyen-mon'           => 'Đội ngũ chuyên môn',
		'quy-trinh-bien-tap'           => 'Quy trình biên tập',
		'chinh-sach-kiem-duyet-y-khoa' => 'Chính sách kiểm duyệt y khoa',
		'tai-lieu-tham-khao'           => 'Tài liệu tham khảo',
		'lien-he'                      => 'Liên hệ',
		'chinh-sach-su-dung-noi-dung'  => 'Chính sách sử dụng nội dung',
		'chinh-sach-bien-tap'          => 'Chính sách biên tập',
		'chinh-sach-bao-mat'           => 'Chính sách bảo mật',
		'mien-tru-trach-nhiem'         => 'Miễn trừ trách nhiệm',
		'ung-ho'                       => 'Ủng hộ tác giả',
	);
	// Các trang liệt kê tự động bằng mẫu giao diện: đăng luôn vì không có nội dung y khoa.
	$auto_publish = array( 'trieu-chung', 'kien-thuc-y-khoa', 'cong-cu-suc-khoe' );
	foreach ( $pages as $slug => $title ) {
		if ( get_page_by_path( $slug, OBJECT, 'page' ) ) {
			continue;
		}
		$status = in_array( $slug, $auto_publish, true ) ? 'publish' : 'draft';
		$body   = in_array( $slug, $auto_publish, true ) ? '' : '<!-- wp:paragraph --><p>[Bản nháp: chủ website hoàn thiện nội dung trang này trước khi đăng.]</p><!-- /wp:paragraph -->';
		wp_insert_post( array( 'post_type' => 'page', 'post_status' => $status, 'post_title' => $title, 'post_name' => $slug, 'post_content' => $body ) );
	}

	flush_rewrite_rules( false );
}

/**
 * Trang /ung-ho/ phải noindex VÀ không nằm trong sơ đồ trang của Rank Math.
 * Rank Math đọc meta "rank_math_robots"; chạy một lần cho mỗi phiên bản plugin.
 */
add_action( 'init', 'fdc_mark_noindex_pages', 30 );
function fdc_mark_noindex_pages() {
	if ( get_option( 'fdc_noindex_marked' ) === FDC_SETUP_VERSION . '-1' ) {
		return;
	}
	$page = get_page_by_path( 'ung-ho', OBJECT, 'page' );
	if ( $page ) {
		update_post_meta( $page->ID, 'rank_math_robots', array( 'noindex' ) );
		update_option( 'fdc_noindex_marked', FDC_SETUP_VERSION . '-1', false );
	}
}

/* ───────────── Hồ sơ tác giả: địa chỉ /bac-si/<tên>/ và không lộ tên đăng nhập ─────────────
 * - Đặt lại tiền tố tác giả sau khi các plugin khác (như Rank Math) đã đặt.
 * - Đổi "tên trong đường dẫn" (nicename) của người dùng đang trùng tên đăng nhập sang tên hiển thị.
 * - Không cho khách dò danh sách người dùng bằng ?author=1.
 * Chạy một lần cho mỗi phiên bản; làm mới đường dẫn khi có thay đổi.
 */
add_action( 'init', 'fdc_author_setup', 99 );
function fdc_author_setup() {
	global $wp_rewrite;
	if ( 'bac-si' !== $wp_rewrite->author_base ) {
		$wp_rewrite->author_base      = 'bac-si';
		$wp_rewrite->author_structure = null; // buộc tính lại cấu trúc đường dẫn
	}
	if ( get_option( 'fdc_author_setup_done' ) === FDC_SETUP_VERSION . '-3' ) {
		// Tắt rồi bật lại plugin làm mất luật đường dẫn /bac-si/<tên>/ (trang tác giả báo 404): tạo lại khi thấy thiếu.
		$rules = get_option( 'rewrite_rules' );
		if ( is_array( $rules ) && $rules && ! isset( $rules['^bac-si/([^/]+)/?$'] ) ) {
			flush_rewrite_rules( false );
		}
		return;
	}
	foreach ( get_users( array( 'fields' => array( 'ID', 'user_login', 'user_nicename', 'display_name' ) ) ) as $u ) {
		if ( $u->user_nicename === $u->user_login && '' !== trim( $u->display_name ) ) {
			$slug = sanitize_title( $u->display_name );
			if ( '' !== $slug && ! username_exists( $slug ) ) {
				wp_update_user( array( 'ID' => $u->ID, 'user_nicename' => $slug ) );
			}
		}
	}
	$cat = get_term_by( 'slug', 'kien-thuc-tieu-hoa', 'category' );
	if ( $cat && '' === trim( $cat->description ) ) {
		wp_update_term( $cat->term_id, 'category', array( 'description' => 'Kiến thức về các bệnh tiêu hóa và hậu môn – trực tràng: dấu hiệu, nguyên nhân, cách điều trị và khi nào cần đi khám.' ) );
	}
	flush_rewrite_rules( false );
	update_option( 'fdc_author_setup_done', FDC_SETUP_VERSION . '-3', false );
}

// Khách xem không được dò danh sách người dùng bằng /?author=1.
add_action(
	'template_redirect',
	static function () {
		if ( ! is_user_logged_in() && isset( $_GET['author'] ) ) { // phpcs:ignore WordPress.Security.NonceVerification
			wp_safe_redirect( home_url( '/' ), 301 );
			exit;
		}
	},
	0
);

/* Đường dẫn tác giả /bac-si/<tên>/ độc lập với plugin SEO: tự thêm luật đường dẫn và ép địa chỉ liên kết,
 * và chuyển hướng 301 từ /author/<tên>/ cũ. */
add_action(
	'init',
	static function () {
		add_rewrite_rule( '^bac-si/([^/]+)/page/([0-9]+)/?$', 'index.php?author_name=$matches[1]&paged=$matches[2]', 'top' );
		add_rewrite_rule( '^bac-si/([^/]+)/?$', 'index.php?author_name=$matches[1]', 'top' );
	},
	20
);

add_filter(
	'author_link',
	static function ( $link, $author_id, $nicename ) {
		unset( $link, $author_id );
		return home_url( '/bac-si/' . rawurlencode( $nicename ) . '/' );
	},
	20,
	3
);

add_action(
	'template_redirect',
	static function () {
		if ( is_author() && isset( $_SERVER['REQUEST_URI'] ) && 0 === strpos( wp_parse_url( esc_url_raw( wp_unslash( $_SERVER['REQUEST_URI'] ) ), PHP_URL_PATH ), '/author/' ) ) {
			wp_safe_redirect( get_author_posts_url( get_queried_object_id() ), 301 );
			exit;
		}
	},
	1
);
