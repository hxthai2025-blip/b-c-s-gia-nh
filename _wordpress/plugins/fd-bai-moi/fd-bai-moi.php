<?php
/**
 * Plugin Name: Family Doctor – Bài viết mới
 * Description: Gói bài viết mới (Tăng huyết áp, Đái tháo đường type 2, Cúm mùa, Thoái hóa khớp gối, Viêm quanh khớp vai) kèm hình minh họa. Vào Công cụ → Nhập bài mới để tạo bản nháp, bác sĩ đọc lại rồi bấm Đăng.
 * Version: 1.2.0
 * Requires PHP: 7.4
 * Author: Family Doctor
 * Text Domain: fd-bai-moi
 */

defined( 'ABSPATH' ) || exit;

define( 'FDBN_VER', '1.2.0' );

add_action( 'admin_menu', function () {
	add_management_page( 'Nhập bài mới', 'Nhập bài mới', 'manage_options', 'fd-bai-moi', 'fdbn_page' );
} );

/** Đường dẫn tương đối tới thư mục hình của plugin, ví dụ /wp-content/plugins/fd-bai-moi/img */
function fdbn_img_base() {
	return untrailingslashit( wp_make_link_relative( plugins_url( 'img', __FILE__ ) ) );
}

function fdbn_data() {
	$raw = file_get_contents( __DIR__ . '/data/articles.json' ); // phpcs:ignore
	$raw = str_replace( '{IMG}', fdbn_img_base(), (string) $raw );
	$data = json_decode( $raw, true );
	return is_array( $data ) ? $data : array();
}

function fdbn_find( $slug ) {
	$ids = get_posts( array( 'name' => $slug, 'post_type' => 'post', 'post_status' => 'any', 'posts_per_page' => 1, 'fields' => 'ids' ) );
	return $ids ? get_post( $ids[0] ) : null;
}

/** Thẻ, từ khóa chính và tiêu đề chia sẻ (chỉ điền khi còn trống, không ghi đè). */
function fdbn_extra_meta( $data ) {
	foreach ( $data as $a ) {
		$p = fdbn_find( $a['slug'] );
		if ( ! $p ) {
			continue;
		}
		if ( ! empty( $a['tags'] ) && ! wp_get_post_tags( $p->ID ) ) {
			wp_set_post_tags( $p->ID, $a['tags'] );
		}
		$map = array(
			'rank_math_focus_keyword'        => $a['focus_keyword'] ?? '',
			'rank_math_facebook_title'       => $a['og_title'] ?? '',
			'rank_math_facebook_description' => $a['og_description'] ?? '',
		);
		foreach ( $map as $k => $v ) {
			if ( '' !== $v && '' === (string) get_post_meta( $p->ID, $k, true ) ) {
				update_post_meta( $p->ID, $k, wp_slash( $v ) );
			}
		}
	}
}

function fdbn_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$data   = fdbn_data();
	$core   = function_exists( 'fdc_run_import' );
	$result = null;
	if ( $core && isset( $_POST['fdbn_nonce'] ) && wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdbn_nonce'] ) ), 'fdbn_import' ) ) {
		foreach ( $data as &$a ) {
			$a['draft_only'] = true; // Luôn tạo bản nháp; bác sĩ duyệt rồi mới đăng.
		}
		unset( $a );
		$result = fdc_run_import( $data, false );
		fdbn_extra_meta( $data );
		if ( function_exists( 'fdbm_flush' ) ) {
			fdbm_flush();
		}
	}
	?>
	<div class="wrap">
		<h1>Nhập bài mới</h1>
		<p>Gói này có <?php echo count( $data ); ?> bài, kèm hình minh họa.
		Bài được tạo dưới dạng <b>bản nháp</b>. Bài đã có cùng đường dẫn sẽ được bỏ qua, không ghi đè.</p>
		<?php if ( ! $core ) : ?>
			<div class="notice notice-error"><p>Cần bật plugin <b>Family Doctor Core</b> trước.</p></div>
		<?php endif; ?>
		<?php if ( $result ) : ?>
			<div class="notice notice-success"><p>Đã tạo <?php echo (int) $result['created']; ?> bản nháp, bỏ qua <?php echo (int) $result['skipped']; ?> bài đã có.</p></div>
		<?php endif; ?>
		<table class="widefat striped" style="max-width:980px">
			<thead><tr><th>Bài viết</th><th>Chuyên mục</th><th>Trạng thái</th><th></th></tr></thead>
			<tbody>
			<?php
			foreach ( $data as $a ) :
				$p   = fdbn_find( $a['slug'] );
				$cat = get_term_by( 'slug', $a['category'], 'category' );
				?>
				<tr>
					<td><b><?php echo esc_html( $a['title'] ); ?></b><br><code>/<?php echo esc_html( $a['category'] . '/' . $a['slug'] ); ?>/</code></td>
					<td><?php echo $cat ? esc_html( $cat->name ) : '<span style="color:#b32d2e">Chưa có chuyên mục “' . esc_html( $a['category'] ) . '”</span>'; ?></td>
					<td><?php echo $p ? esc_html( 'publish' === $p->post_status ? 'Đã đăng' : 'Bản nháp' ) : 'Chưa nhập'; ?></td>
					<td>
						<?php if ( $p ) : ?>
							<a href="<?php echo esc_url( get_preview_post_link( $p ) ); ?>" target="_blank">Xem trước</a> ·
							<a href="<?php echo esc_url( get_edit_post_link( $p->ID ) ); ?>">Sửa / Đăng</a>
						<?php endif; ?>
					</td>
				</tr>
			<?php endforeach; ?>
			</tbody>
		</table>
		<form method="post" style="margin-top:16px">
			<?php wp_nonce_field( 'fdbn_import', 'fdbn_nonce' ); ?>
			<?php submit_button( 'Tạo bản nháp', 'primary', 'submit', false, $core ? array() : array( 'disabled' => 'disabled' ) ); ?>
		</form>
		<p style="max-width:980px;color:#50575e">Sau khi tạo: bấm <b>Xem trước</b> để đọc trên giao diện thật, sửa nếu cần, rồi bấm <b>Đăng</b> trong trang sửa bài.
		Có thể đổi ngày đăng trong trang sửa bài. Bản đồ sức khỏe tự gắn liên kết khi bài được đăng.</p>
	</div>
	<?php
}
