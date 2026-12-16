<?php
/** Trang cài đặt: Cài đặt → Bản đồ sức khỏe. */
defined( 'ABSPATH' ) || exit;

add_action( 'admin_menu', function () {
	add_options_page( 'Bản đồ sức khỏe', 'Bản đồ sức khỏe', 'manage_options', 'fd-bodymap', 'fdbm_settings_page' );
} );
add_action( 'admin_init', function () {
	register_setting(
		'fdbm',
		'fdbm_home_mode',
		array(
			'type'              => 'string',
			'sanitize_callback' => function ( $v ) {
				return in_array( $v, array( 'off', 'preview', 'on' ), true ) ? $v : 'preview';
			},
			'default'           => 'preview',
		)
	);
} );
add_action( 'update_option_fdbm_home_mode', 'fdbm_flush' );

function fdbm_settings_page() {
	$m     = fdbm_mode();
	$theme = wp_get_theme( get_template() );
	$ok    = 'familydoctor' === get_template() && version_compare( $theme->get( 'Version' ), '1.1.0', '>=' );
	?>
	<div class="wrap">
		<h1>Bản đồ sức khỏe</h1>
		<?php if ( ! $ok ) : ?>
			<div class="notice notice-warning"><p>Bản đồ chỉ hiện trên trang chủ khi dùng giao diện <strong>familydoctor 1.1.0</strong> trở lên. Hãy tải lên bản theme mới (Giao diện → Thêm mới → Tải lên → Thay thế bản hiện tại).</p></div>
		<?php endif; ?>
		<form method="post" action="options.php">
			<?php settings_fields( 'fdbm' ); ?>
			<table class="form-table" role="presentation"><tr><th scope="row">Hiển thị trên trang chủ</th><td><fieldset>
				<label><input type="radio" name="fdbm_home_mode" value="preview" <?php checked( $m, 'preview' ); ?>> <strong>Chỉ quản trị viên xem thử</strong> (khách vẫn thấy trang chủ cũ)</label><br>
				<label><input type="radio" name="fdbm_home_mode" value="on" <?php checked( $m, 'on' ); ?>> <strong>Bật cho mọi người</strong></label><br>
				<label><input type="radio" name="fdbm_home_mode" value="off" <?php checked( $m, 'off' ); ?>> Tắt</label>
			</fieldset></td></tr></table>
			<?php submit_button( 'Lưu thay đổi' ); ?>
		</form>
		<h2>Trang do plugin tạo</h2>
		<ul>
			<?php foreach ( array( 'dau-hieu-nguy-hiem' => 'Dấu hiệu nguy hiểm', 'cong-cu-suc-khoe/tra-cuu-theo-trieu-chung' => 'Tra cứu theo triệu chứng' ) as $path => $label ) : ?>
				<?php $p = get_page_by_path( $path ); ?>
				<li><?php echo esc_html( $label ); ?>: <?php echo $p ? '<a href="' . esc_url( get_permalink( $p ) ) . '" target="_blank">' . esc_html( get_permalink( $p ) ) . '</a> (' . esc_html( get_post_status( $p ) ) . ') · <a href="' . esc_url( get_edit_post_link( $p ) ) . '">Sửa</a>' : 'chưa có'; ?></li>
			<?php endforeach; ?>
		</ul>
		<p>Nội dung trang “Dấu hiệu nguy hiểm” sửa trực tiếp trong trình soạn thảo. Dữ liệu công cụ tra cứu nằm trong <code>data/trieu-chung.json</code> của plugin.</p>
	</div>
	<?php
}
