<?php
/**
 * Giao diện quản trị: hộp "Thông tin y khoa" trong trình soạn bài, hồ sơ bác sĩ trong trang người dùng,
 * và trang Cài đặt → Family Doctor.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/* ───────────── Hộp thông tin y khoa ───────────── */
add_action( 'add_meta_boxes', 'fdc_add_meta_box' );
function fdc_add_meta_box() {
	foreach ( array( 'post', 'benh_ly' ) as $type ) {
		add_meta_box( 'fdc_medical', 'Thông tin y khoa (Family Doctor)', 'fdc_render_meta_box', $type, 'normal', 'high' );
	}
}

function fdc_render_meta_box( $post ) {
	wp_nonce_field( 'fdc_save_meta', 'fdc_meta_nonce' );
	$g        = static function ( $k ) use ( $post ) {
		return get_post_meta( $post->ID, $k, true );
	};
	$reviewer = (int) $g( 'fdc_reviewer_id' );
	$users    = get_users( array( 'capability' => 'edit_others_posts', 'fields' => array( 'ID', 'display_name' ) ) );
	?>
	<style>.fdc-f{margin:0 0 14px}.fdc-f label{display:block;font-weight:600;margin-bottom:4px}.fdc-f small{color:#646970;display:block;margin-top:3px}.fdc-f textarea,.fdc-f input[type=text],.fdc-f input[type=date],.fdc-f input[type=number],.fdc-f select{width:100%;max-width:640px}.fdc-box{background:#fffbea;border:1px solid #f0d878;padding:10px 12px;border-radius:4px;margin-bottom:14px}</style>

	<div class="fdc-box"><b>Duyệt chuyên môn.</b> Website chỉ hiển thị dòng “Đã duyệt chuyên môn” khi bài có <b>cả người duyệt và ngày duyệt</b>.
		Chỉ nhập ngày duyệt sau khi người duyệt đã đọc và đồng ý toàn bộ bài.</div>

	<div class="fdc-f"><label for="fdc_reviewer_id">Người duyệt chuyên môn</label>
		<select id="fdc_reviewer_id" name="fdc_reviewer_id">
			<option value="0">— Dùng người duyệt mặc định (Cài đặt → Family Doctor) —</option>
			<?php foreach ( $users as $u ) : ?>
				<option value="<?php echo esc_attr( $u->ID ); ?>" <?php selected( $reviewer, (int) $u->ID ); ?>><?php echo esc_html( $u->display_name ); ?></option>
			<?php endforeach; ?>
		</select></div>

	<div class="fdc-f"><label for="fdc_review_date">Ngày duyệt chuyên môn</label>
		<input type="date" id="fdc_review_date" name="fdc_review_date" value="<?php echo esc_attr( $g( 'fdc_review_date' ) ); ?>">
		<small>Để trống nếu bài chưa được duyệt.</small></div>

	<div class="fdc-f"><label for="fdc_summary">Tóm tắt nhanh</label>
		<textarea id="fdc_summary" name="fdc_summary" rows="5"><?php echo esc_textarea( $g( 'fdc_summary' ) ); ?></textarea>
		<small>Mỗi dòng là một ý (3–5 ý). Hiển thị trong khung “Tóm tắt nhanh” ở đầu bài.</small></div>

	<div class="fdc-f"><label for="fdc_read_time">Thời gian đọc</label>
		<input type="text" id="fdc_read_time" name="fdc_read_time" value="<?php echo esc_attr( $g( 'fdc_read_time' ) ); ?>" placeholder="ví dụ: 7–9 phút"></div>

	<div class="fdc-f"><label for="fdc_faq">Câu hỏi thường gặp</label>
		<textarea id="fdc_faq" name="fdc_faq" rows="8"><?php echo esc_textarea( $g( 'fdc_faq' ) ); ?></textarea>
		<small>Mỗi câu hỏi là một khối, các khối cách nhau một dòng trống. Dòng đầu là câu hỏi, các dòng sau là câu trả lời. Nội dung này được hiển thị trên trang và khai báo cho Google (FAQPage).</small></div>

	<div class="fdc-f"><label for="fdc_references">Tài liệu tham khảo</label>
		<textarea id="fdc_references" name="fdc_references" rows="6"><?php echo esc_textarea( $g( 'fdc_references' ) ); ?></textarea>
		<small>Mỗi dòng một tài liệu. Cho phép liên kết &lt;a href&gt; và in nghiêng &lt;i&gt;. Chỉ ghi tài liệu có thật.</small></div>

	<div class="fdc-f"><label for="fdc_series_order">Số thứ tự bài trong chuyên đề</label>
		<input type="number" min="0" id="fdc_series_order" name="fdc_series_order" value="<?php echo esc_attr( $g( 'fdc_series_order' ) ); ?>" style="max-width:120px">
		<small>Dùng khi bài thuộc một chuyên đề (chọn ở khung “Chuyên đề” bên phải).</small></div>

	<details class="fdc-f"><summary><b>SEO dự phòng (khi chưa cài Rank Math)</b></summary>
		<p><label for="fdc_seo_title">Tiêu đề SEO</label><input type="text" id="fdc_seo_title" name="fdc_seo_title" value="<?php echo esc_attr( $g( 'fdc_seo_title' ) ); ?>"></p>
		<p><label for="fdc_seo_desc">Mô tả meta (120–155 ký tự)</label><textarea id="fdc_seo_desc" name="fdc_seo_desc" rows="3"><?php echo esc_textarea( $g( 'fdc_seo_desc' ) ); ?></textarea></p>
	</details>

	<details class="fdc-f"><summary><b>Ảnh đầu bài từ tệp có sẵn (tùy chọn)</b></summary>
		<p><small>Dùng khi ảnh là tệp SVG hoặc đã nằm sẵn trên máy chủ. Nếu đã đặt “Ảnh đại diện” thì ảnh đại diện được ưu tiên.</small></p>
		<p><label for="fdc_hero_url">Đường dẫn ảnh</label><input type="text" id="fdc_hero_url" name="fdc_hero_url" value="<?php echo esc_attr( $g( 'fdc_hero_url' ) ); ?>" placeholder="/assets/img/..."></p>
		<p><label for="fdc_hero_alt">Mô tả ảnh (alt)</label><input type="text" id="fdc_hero_alt" name="fdc_hero_alt" value="<?php echo esc_attr( $g( 'fdc_hero_alt' ) ); ?>"></p>
		<p><label for="fdc_hero_caption">Chú thích</label><input type="text" id="fdc_hero_caption" name="fdc_hero_caption" value="<?php echo esc_attr( $g( 'fdc_hero_caption' ) ); ?>"></p>
	</details>

	<div class="fdc-f"><label><input type="checkbox" name="fdc_featured" value="1" <?php checked( (bool) $g( 'fdc_featured' ) ); ?>> Nổi bật trên trang chủ</label></div>
	<?php
}

add_action( 'save_post', 'fdc_save_meta_box', 10, 2 );
function fdc_save_meta_box( $post_id, $post ) {
	if ( ! isset( $_POST['fdc_meta_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdc_meta_nonce'] ) ), 'fdc_save_meta' ) ) {
		return;
	}
	if ( defined( 'DOING_AUTOSAVE' ) && DOING_AUTOSAVE ) {
		return;
	}
	if ( ! in_array( $post->post_type, array( 'post', 'benh_ly' ), true ) || ! current_user_can( 'edit_post', $post_id ) ) {
		return;
	}
	foreach ( fdc_meta_fields() as $key => $def ) {
		if ( 'fdc_featured' === $key ) {
			update_post_meta( $post_id, $key, isset( $_POST[ $key ] ) ? 1 : 0 );
			continue;
		}
		// Chỉ quản trị viên và biên tập viên được đặt người duyệt và ngày duyệt.
		if ( in_array( $key, array( 'fdc_reviewer_id', 'fdc_review_date' ), true ) && ! current_user_can( 'edit_others_posts' ) ) {
			continue;
		}
		if ( ! isset( $_POST[ $key ] ) ) {
			continue;
		}
		$raw   = wp_unslash( $_POST[ $key ] ); // phpcs:ignore WordPress.Security.ValidatedSanitizedInput
		$clean = call_user_func( $def['sanitize'], $raw );
		if ( '' === $clean || 0 === $clean ) {
			delete_post_meta( $post_id, $key );
		} else {
			update_post_meta( $post_id, $key, $clean );
		}
	}
}

/* ───────────── Hồ sơ bác sĩ trong trang người dùng ───────────── */
add_action( 'show_user_profile', 'fdc_user_fields' );
add_action( 'edit_user_profile', 'fdc_user_fields' );
function fdc_user_fields( $user ) {
	if ( ! current_user_can( 'edit_user', $user->ID ) ) {
		return;
	}
	wp_nonce_field( 'fdc_user_fields', 'fdc_user_nonce' );
	?>
	<h2>Hồ sơ chuyên môn (Family Doctor)</h2>
	<p class="description">Chỉ nhập thông tin đã được xác minh. Trường để trống sẽ không hiển thị trên website.</p>
	<table class="form-table" role="presentation">
		<tr><th><label for="fdc_title">Chức danh / học vị</label></th><td><input type="text" class="regular-text" id="fdc_title" name="fdc_title" value="<?php echo esc_attr( get_user_meta( $user->ID, 'fdc_title', true ) ); ?>"></td></tr>
		<tr><th><label for="fdc_dept">Khoa / chuyên khoa</label></th><td><input type="text" class="regular-text" id="fdc_dept" name="fdc_dept" value="<?php echo esc_attr( get_user_meta( $user->ID, 'fdc_dept', true ) ); ?>"></td></tr>
		<tr><th><label for="fdc_org">Nơi công tác</label></th><td><input type="text" class="regular-text" id="fdc_org" name="fdc_org" value="<?php echo esc_attr( get_user_meta( $user->ID, 'fdc_org', true ) ); ?>"></td></tr>
	</table>
	<?php
}

add_action( 'personal_options_update', 'fdc_save_user_fields' );
add_action( 'edit_user_profile_update', 'fdc_save_user_fields' );
function fdc_save_user_fields( $user_id ) {
	if ( ! isset( $_POST['fdc_user_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdc_user_nonce'] ) ), 'fdc_user_fields' ) || ! current_user_can( 'edit_user', $user_id ) ) {
		return;
	}
	foreach ( array( 'fdc_title', 'fdc_dept', 'fdc_org' ) as $k ) {
		if ( isset( $_POST[ $k ] ) ) {
			update_user_meta( $user_id, $k, sanitize_text_field( wp_unslash( $_POST[ $k ] ) ) );
		}
	}
}

/* ───────────── Trang cài đặt ───────────── */
add_action( 'admin_menu', 'fdc_settings_menu' );
function fdc_settings_menu() {
	add_options_page( 'Family Doctor', 'Family Doctor', 'manage_options', 'fdc-settings', 'fdc_settings_page' );
}

add_action( 'admin_init', 'fdc_register_settings' );
function fdc_register_settings() {
	register_setting( 'fdc_settings_group', 'fdc_settings', array( 'sanitize_callback' => 'fdc_sanitize_settings' ) );
}

function fdc_sanitize_settings( $in ) {
	$out = array();
	$ga  = strtoupper( trim( (string) ( $in['ga4_id'] ?? '' ) ) );
	if ( '' === $ga || preg_match( '/^G-[A-Z0-9]{6,14}$/', $ga ) ) {
		$out['ga4_id'] = $ga;
	} else {
		add_settings_error( 'fdc_settings', 'ga4', 'Mã GA4 không hợp lệ. Mã đúng có dạng G-XXXXXXXXXX.' );
		$out['ga4_id'] = '';
	}
	$out['default_reviewer'] = absint( $in['default_reviewer'] ?? 0 );
	$zalo                    = preg_replace( '/\D+/', '', (string) ( $in['zalo'] ?? '' ) );
	$out['zalo']             = $zalo;
	$out['popular_ids']      = implode( ',', array_filter( array_map( 'absint', explode( ',', (string) ( $in['popular_ids'] ?? '' ) ) ) ) );
	return $out;
}

function fdc_settings_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$o     = get_option( 'fdc_settings', array() );
	$users = get_users( array( 'capability' => 'edit_others_posts', 'fields' => array( 'ID', 'display_name' ) ) );
	?>
	<div class="wrap"><h1>Family Doctor</h1>
		<?php settings_errors( 'fdc_settings' ); ?>
		<form method="post" action="options.php">
			<?php settings_fields( 'fdc_settings_group' ); ?>
			<table class="form-table" role="presentation">
				<tr><th><label for="ga4">Mã Google Analytics 4</label></th>
					<td><input id="ga4" class="regular-text" name="fdc_settings[ga4_id]" value="<?php echo esc_attr( $o['ga4_id'] ?? '' ); ?>" placeholder="G-XXXXXXXXXX">
						<p class="description">Chỉ được nạp khi website <b>công khai</b> (không nạp ở bản thử đang ngăn công cụ tìm kiếm) và khi người xem không phải người đang đăng nhập soạn bài.
							Địa chỉ gửi đi <b>đã bỏ phần sau dấu ?</b>, nên nội dung người đọc gõ vào ô tìm kiếm không được gửi cho Google.</p></td></tr>
				<tr><th><label for="rev">Người duyệt chuyên môn mặc định</label></th>
					<td><select id="rev" name="fdc_settings[default_reviewer]"><option value="0">— Chưa chọn —</option>
						<?php foreach ( $users as $u ) : ?>
							<option value="<?php echo esc_attr( $u->ID ); ?>" <?php selected( (int) ( $o['default_reviewer'] ?? 0 ), (int) $u->ID ); ?>><?php echo esc_html( $u->display_name ); ?></option>
						<?php endforeach; ?></select>
						<p class="description">Chỉ có tác dụng khi bài có <b>ngày duyệt</b>. Nhập chức danh, khoa, nơi công tác trong Người dùng → Hồ sơ.</p></td></tr>
				<tr><th><label for="zalo">Số Zalo</label></th>
					<td><input id="zalo" class="regular-text" name="fdc_settings[zalo]" value="<?php echo esc_attr( $o['zalo'] ?? '' ); ?>" placeholder="0935498866"></td></tr>
				<tr><th><label for="pop">Bài đọc nhiều (ID bài)</label></th>
					<td><input id="pop" class="regular-text" name="fdc_settings[popular_ids]" value="<?php echo esc_attr( $o['popular_ids'] ?? '' ); ?>" placeholder="12,15,9">
						<p class="description">Nhập ID các bài theo số liệu GA4 (xem ID trong địa chỉ trang sửa bài). Để trống thì khối “Bài viết được đọc nhiều” ở trang chủ sẽ ẩn, không xếp hạng thủ công.</p></td></tr>
			</table>
			<?php submit_button(); ?>
		</form></div>
	<?php
}
