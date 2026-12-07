<?php
/**
 * Công cụ nhập 14 bài chuyên đề hiện có (Công cụ → Nhập bài Family Doctor).
 *
 * - Mặc định nhập thành BẢN NHÁP. Không bài y khoa nào tự đăng.
 * - Chỉ cho phép "đăng ngay" khi website đang ngăn công cụ tìm kiếm (bản thử).
 * - Chạy lại nhiều lần an toàn: bài đã có (cùng slug) được bỏ qua, không ghi đè.
 * - Không tạo thông tin người duyệt. Ngày đăng gốc và ngày cập nhật gốc được giữ nguyên.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

add_action( 'admin_menu', 'fdc_importer_menu' );
function fdc_importer_menu() {
	add_management_page( 'Nhập bài Family Doctor', 'Nhập bài Family Doctor', 'manage_options', 'fdc-import', 'fdc_importer_page' );
}

function fdc_importer_data() {
	$file = FDC_DIR . 'import/articles.json';
	if ( ! is_readable( $file ) ) {
		return array();
	}
	$data = json_decode( (string) file_get_contents( $file ), true ); // phpcs:ignore WordPress.WP.AlternativeFunctions
	return is_array( $data ) ? $data : array();
}

/** Hình minh họa đã nằm trên máy chủ chưa? */
function fdc_images_installed() {
	return file_exists( ABSPATH . 'assets/img/ro-hau-mon/ro-giai-phau-duong-ro.svg' ) && file_exists( ABSPATH . 'assets/ung-ho-qr.png' );
}

/**
 * Giải nén hình minh họa (đi kèm plugin) vào thư mục gốc của website: tạo /assets/img/... như website cũ.
 *
 * @param string $dest Thư mục đích (mặc định: thư mục gốc WordPress).
 * @return true|WP_Error
 */
function fdc_install_images( $dest = '' ) {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	$zip  = FDC_DIR . 'import/assets-img.zip';
	$dest = $dest ? trailingslashit( $dest ) : trailingslashit( ABSPATH );
	if ( ! is_readable( $zip ) ) {
		return new WP_Error( 'fdc_nozip', 'Không tìm thấy tệp hình trong plugin.' );
	}
	if ( ! WP_Filesystem() ) {
		return new WP_Error( 'fdc_fs', 'WordPress chưa có quyền ghi tệp trên máy chủ.' );
	}
	return unzip_file( $zip, $dest );
}

function fdc_importer_pages() {
	$file = FDC_DIR . 'import/pages.json';
	$data = is_readable( $file ) ? json_decode( (string) file_get_contents( $file ), true ) : array(); // phpcs:ignore WordPress.WP.AlternativeFunctions
	return is_array( $data ) ? $data : array();
}

/** Nhập các trang chính sách và trang ủng hộ. Trang bản nháp khung (do plugin tạo khi kích hoạt) được điền nội dung. */
function fdc_run_import_pages( $pages, $publish ) {
	$rows = array();
	foreach ( $pages as $pg ) {
		$existing   = get_page_by_path( $pg['slug'], OBJECT, 'page' );
		$is_skel    = $existing && false !== strpos( $existing->post_content, '[Bản nháp: chủ website' );
		$is_empty   = $existing && '' === trim( $existing->post_content );
		$replace_if = $pg['replace_if_missing'] ?? '';
		$needs_upd  = $existing && $replace_if && false === strpos( $existing->post_content, $replace_if );
		if ( $existing && ! $is_skel && ! $is_empty && ! $needs_upd ) {
			$rows[] = array( 'Trang: ' . $pg['title'], 'Đã có nội dung, bỏ qua' );
			continue;
		}
		// Trang soạn sẵn để chủ website duyệt luôn là bản nháp; trang cập nhật giữ trạng thái hiện có.
		$status = ! empty( $pg['draft_only'] ) ? 'draft' : ( $existing && 'publish' === $existing->post_status ? 'publish' : ( $publish ? 'publish' : 'draft' ) );
		$args = array(
			'post_type'    => 'page',
			'post_status'  => $status,
			'post_title'   => $pg['title'],
			'post_name'    => $pg['slug'],
			'post_content' => $pg['content'],
			'post_excerpt' => $pg['excerpt'],
		);
		if ( $existing ) {
			$args['ID'] = $existing->ID;
		}
		$id = wp_insert_post( wp_slash( $args ), true );
		if ( is_wp_error( $id ) ) {
			$rows[] = array( 'Trang: ' . $pg['title'], 'Lỗi: ' . esc_html( $id->get_error_message() ) );
			continue;
		}
		update_post_meta( $id, 'fdc_seo_title', wp_slash( $pg['seo_title'] ) );
		update_post_meta( $id, 'fdc_seo_desc', wp_slash( $pg['seo_description'] ) );
		update_post_meta( $id, 'rank_math_title', wp_slash( $pg['seo_title'] ) );
		update_post_meta( $id, 'rank_math_description', wp_slash( $pg['seo_description'] ) );
		if ( 'ung-ho' === $pg['slug'] ) {
			update_post_meta( $id, 'rank_math_robots', array( 'noindex' ) );
		}
		$rows[] = array( 'Trang: ' . $pg['title'], ( 'publish' === $status ? ( $needs_upd ? 'Đã cập nhật nội dung (đang đăng)' : 'Đã nhập và đăng' ) : 'Đã nhập (bản nháp)' ) . ' · <a href="' . esc_url( get_edit_post_link( $id, 'raw' ) ) . '">Sửa</a>' );
	}
	return $rows;
}

function fdc_importer_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$data    = fdc_importer_data();
	$hidden  = ! get_option( 'blog_public' );
	$results = null;
	$img_msg = '';
	if ( isset( $_POST['fdc_images_nonce'] ) && wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdc_images_nonce'] ) ), 'fdc_images' ) ) {
		$r       = fdc_install_images();
		$img_msg = is_wp_error( $r ) ? '<div class="notice notice-error"><p><b>Chưa cài được hình:</b> ' . esc_html( $r->get_error_message() ) . '</p></div>' : '<div class="notice notice-success"><p><b>Đã cài hình minh họa.</b></p></div>';
	}
	if ( isset( $_POST['fdc_import_nonce'] ) && wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdc_import_nonce'] ) ), 'fdc_import' ) ) {
		$publish = $hidden && ! empty( $_POST['fdc_publish'] );
		$results = fdc_run_import( $data, $publish );
		$results['rows'] = array_merge( $results['rows'], fdc_run_import_pages( fdc_importer_pages(), $publish ) );
	}
	?>
	<div class="wrap"><h1>Nhập bài Family Doctor</h1>
		<p>Nhập <b><?php echo esc_html( count( $data ) ); ?> bài chuyên đề</b> đang có trên website hiện tại (GERD và Hậu môn – trực tràng): nội dung, tóm tắt, câu hỏi thường gặp, tài liệu tham khảo, ngày đăng gốc, thứ tự trong chuyên đề. Đồng thời nhập các trang chính sách và giới thiệu. Các trang soạn mới (Giới thiệu, Đội ngũ chuyên môn, Quy trình biên tập, Chính sách kiểm duyệt y khoa, Liên hệ, Sử dụng nội dung) luôn ở dạng <b>bản nháp</b> để bạn đọc và sửa trước khi đăng; Chính sách bảo mật được cập nhật nội dung (có mục Google Analytics 4).</p>
		<ul style="list-style:disc;margin-left:20px">
			<li>Bài được nhập thành <b>bản nháp</b>. Bạn đọc, duyệt rồi mới bấm Đăng.</li>
			<li>Bài đã tồn tại (cùng slug) sẽ được bỏ qua, không bị ghi đè.</li>
			<li>Bài sẽ thuộc tên tài khoản <b>đang đăng nhập</b> (<?php echo esc_html( wp_get_current_user()->display_name ); ?>). Hãy chắc rằng “Tên hiển thị” của bạn là tên tác giả mong muốn (Người dùng → Hồ sơ).</li>
			<li>Hình minh họa nằm ở <code>/assets/img/</code>. Dùng nút “Cài hình minh họa” ở Bước 1 bên dưới.</li>
		</ul>
		<?php echo wp_kses_post( $img_msg ); ?>
		<h2>Bước 1. Hình minh họa</h2>
		<?php if ( fdc_images_installed() ) : ?>
			<p>✅ Hình minh họa đã có trên máy chủ.</p>
		<?php else : ?>
			<p>Hình minh họa chưa có trên máy chủ. Bấm nút bên dưới, plugin sẽ tự giải nén vào thư mục <code>/assets/</code> của website.</p>
		<?php endif; ?>
		<form method="post"><?php wp_nonce_field( 'fdc_images', 'fdc_images_nonce' ); ?>
			<?php submit_button( fdc_images_installed() ? 'Cài lại hình minh họa' : 'Cài hình minh họa', 'secondary', 'submit_img', false ); ?></form>
		<h2 style="margin-top:28px">Bước 2. Nhập bài</h2>
		<?php if ( $results ) : ?>
			<div class="notice notice-success"><p><b>Đã xử lý.</b> Tạo mới: <?php echo esc_html( $results['created'] ); ?> · Bỏ qua (đã có): <?php echo esc_html( $results['skipped'] ); ?></p></div>
			<table class="widefat striped" style="max-width:900px"><thead><tr><th>Bài</th><th>Kết quả</th></tr></thead><tbody>
				<?php foreach ( $results['rows'] as $row ) : ?><tr><td><?php echo esc_html( $row[0] ); ?></td><td><?php echo wp_kses_post( $row[1] ); ?></td></tr><?php endforeach; ?>
			</tbody></table>
		<?php endif; ?>
		<form method="post" style="margin-top:20px">
			<?php wp_nonce_field( 'fdc_import', 'fdc_import_nonce' ); ?>
			<?php if ( $hidden ) : ?>
				<p><label><input type="checkbox" name="fdc_publish" value="1"> Đăng ngay thay vì bản nháp <small>(chỉ có ở bản thử đang ngăn công cụ tìm kiếm, để xem giao diện)</small></label></p>
			<?php else : ?>
				<p class="description">Website đang công khai nên chỉ cho phép nhập bản nháp.</p>
			<?php endif; ?>
			<?php submit_button( 'Nhập các bài', 'primary', 'submit', false ); ?>
		</form>
	</div>
	<?php
}

function fdc_run_import( $data, $publish ) {
	global $wpdb;
	$out  = array( 'created' => 0, 'skipped' => 0, 'rows' => array() );
	$user = get_current_user_id();
	foreach ( $data as $a ) {
		$slug = sanitize_title( $a['slug'] );
		if ( get_posts( array( 'name' => $slug, 'post_type' => 'post', 'post_status' => 'any', 'posts_per_page' => 1, 'fields' => 'ids' ) ) ) {
			++$out['skipped'];
			$out['rows'][] = array( $a['title'], 'Đã có, bỏ qua' );
			continue;
		}
		$pub = gmdate( 'Y-m-d H:i:s', strtotime( $a['published'] . ' 08:00:00 +0700' ) );
		$loc = get_date_from_gmt( $pub );
		$cat = get_term_by( 'slug', $a['category'], 'category' );
		$id  = wp_insert_post(
			wp_slash(
				array(
					'post_type'     => 'post',
					'post_status'   => ( $publish && empty( $a['draft_only'] ) ) ? 'publish' : 'draft',
					'post_title'    => $a['title'],
					'post_name'     => $slug,
					'post_content'  => $a['content'],
					'post_excerpt'  => $a['excerpt'],
					'post_author'   => $user,
					'post_date'     => $loc,
					'post_date_gmt' => $pub,
					'post_category' => $cat ? array( $cat->term_id ) : array(),
				)
			),
			true
		);
		if ( is_wp_error( $id ) ) {
			$out['rows'][] = array( $a['title'], 'Lỗi: ' . esc_html( $id->get_error_message() ) );
			continue;
		}
		// Giữ ngày cập nhật gốc.
		$mod = gmdate( 'Y-m-d H:i:s', strtotime( $a['modified'] . ' 08:00:00 +0700' ) );
		$wpdb->update( $wpdb->posts, array( 'post_modified_gmt' => $mod, 'post_modified' => get_date_from_gmt( $mod ) ), array( 'ID' => $id ) );
		clean_post_cache( $id );

		if ( ! empty( $a['series'] ) ) {
			wp_set_object_terms( $id, array( $a['series'] ), 'chuyen_de' );
		}
		$faq = array();
		foreach ( $a['faq'] as $f ) {
			$faq[] = $f[0] . "\n" . $f[1];
		}
		$meta = array(
			'fdc_summary'      => implode( "\n", $a['summary'] ),
			'fdc_faq'          => implode( "\n\n", $faq ),
			'fdc_references'   => implode( "\n", $a['references'] ),
			'fdc_read_time'    => $a['read_time'],
			'fdc_series_order' => (int) $a['series_order'],
			'fdc_featured'     => ! empty( $a['featured'] ) ? 1 : 0,
			'fdc_hero_url'     => $a['hero']['url'] ?? '',
			'fdc_hero_alt'     => $a['hero']['alt'] ?? '',
			'fdc_hero_caption' => $a['hero']['caption'] ?? '',
			'fdc_seo_title'    => $a['seo_title'],
			'fdc_seo_desc'     => $a['seo_description'],
			// Rank Math đọc các khóa này khi được cài sau.
			'rank_math_title'       => $a['seo_title'],
			'rank_math_description' => $a['seo_description'],
		);
		foreach ( $meta as $k => $v ) {
			if ( '' !== $v && 0 !== $v ) {
				update_post_meta( $id, $k, wp_slash( $v ) );
			}
		}
		++$out['created'];
		$out['rows'][] = array( $a['title'], ( ( $publish && empty( $a['draft_only'] ) ) ? 'Đã tạo và đăng' : 'Đã tạo (bản nháp)' ) . ' · <a href="' . esc_url( get_edit_post_link( $id, 'raw' ) ) . '">Sửa</a>' );
	}
	flush_rewrite_rules( false );
	return $out;
}
