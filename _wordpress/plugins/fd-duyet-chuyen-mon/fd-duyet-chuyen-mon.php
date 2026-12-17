<?php
/**
 * Plugin Name: Family Doctor – Duyệt chuyên môn hàng loạt
 * Description: Công cụ cho quản trị viên: ghi người duyệt và ngày duyệt cho nhiều bài đã chọn cùng lúc, để nhãn “Đang chờ duyệt chuyên môn” chuyển thành “Đã duyệt chuyên môn”. Chỉ ghi cho bài được tích chọn, dùng đúng ngày do người dùng nhập.
 * Version: 1.0.0
 * Requires PHP: 7.4
 * Author: Family Doctor
 * Text Domain: fd-duyet
 */

defined( 'ABSPATH' ) || exit;

add_action( 'admin_menu', function () {
	add_management_page( 'Duyệt chuyên môn', 'Duyệt chuyên môn', 'manage_options', 'fd-duyet', 'fdd_page' );
} );

function fdd_posts() {
	return get_posts( array(
		'post_type'      => array( 'post', 'benh_ly' ),
		'post_status'    => array( 'publish', 'draft', 'pending', 'future' ),
		'posts_per_page' => 500,
		'orderby'        => 'title',
		'order'          => 'ASC',
	) );
}

function fdd_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$users = get_users( array( 'capability' => 'edit_others_posts', 'fields' => array( 'ID', 'display_name' ) ) );
	$msg   = '';
	$today = wp_date( 'Y-m-d' );

	if ( isset( $_POST['fdd_nonce'] ) && wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdd_nonce'] ) ), 'fdd_apply' ) ) {
		$ids    = array_map( 'absint', (array) ( $_POST['fdd_ids'] ?? array() ) );
		$action = isset( $_POST['fdd_clear'] ) ? 'clear' : 'set';
		$rid    = absint( $_POST['fdd_reviewer'] ?? 0 );
		$date   = sanitize_text_field( wp_unslash( $_POST['fdd_date'] ?? '' ) );
		$err    = '';
		if ( ! $ids ) {
			$err = 'Chưa tích chọn bài nào.';
		} elseif ( 'set' === $action ) {
			$d = DateTime::createFromFormat( 'Y-m-d', $date );
			if ( ! $rid || ! get_userdata( $rid ) || ! user_can( $rid, 'edit_others_posts' ) ) {
				$err = 'Chưa chọn người duyệt.';
			} elseif ( ! $d || $d->format( 'Y-m-d' ) !== $date ) {
				$err = 'Chưa nhập ngày duyệt hợp lệ.';
			} elseif ( $date > $today ) {
				$err = 'Ngày duyệt không được sau hôm nay.';
			} elseif ( empty( $_POST['fdd_confirm'] ) ) {
				$err = 'Cần tích ô xác nhận người duyệt đã đọc và đồng ý nội dung.';
			}
		}
		if ( $err ) {
			$msg = '<div class="notice notice-error"><p>' . esc_html( $err ) . ' Chưa có thay đổi nào được ghi.</p></div>';
		} else {
			$n = 0;
			foreach ( $ids as $id ) {
				$p = get_post( $id );
				if ( ! $p || ! in_array( $p->post_type, array( 'post', 'benh_ly' ), true ) || ! current_user_can( 'edit_post', $id ) ) {
					continue;
				}
				if ( 'set' === $action ) {
					update_post_meta( $id, 'fdc_reviewer_id', $rid );
					update_post_meta( $id, 'fdc_review_date', $date );
				} else {
					delete_post_meta( $id, 'fdc_reviewer_id' );
					delete_post_meta( $id, 'fdc_review_date' );
				}
				clean_post_cache( $id );
				++$n;
			}
			$msg = '<div class="notice notice-success"><p>' . ( 'set' === $action
				? 'Đã ghi người duyệt và ngày duyệt cho ' . (int) $n . ' bài.'
				: 'Đã xóa thông tin duyệt của ' . (int) $n . ' bài.' ) . ' Nhớ xóa bộ nhớ đệm LiteSpeed để trang bài cập nhật ngay.</p></div>';
		}
	}

	$posts = fdd_posts();
	?>
	<div class="wrap">
		<h1>Duyệt chuyên môn hàng loạt</h1>
		<?php echo $msg; // phpcs:ignore ?>
		<div class="notice notice-warning inline" style="max-width:980px"><p><b>Đọc trước khi dùng.</b> Thông tin này hiển thị công khai trên từng bài (tên người duyệt và ngày duyệt) và Google cũng đọc được.
		Chỉ tích chọn những bài mà người duyệt <b>đã đọc và đồng ý toàn bộ nội dung</b>. Công cụ chỉ ghi cho bài được tích, không đụng các bài khác, và dùng đúng ngày bạn nhập (không tự lấy ngày hôm nay).</p></div>

		<form method="post" style="max-width:980px">
			<?php wp_nonce_field( 'fdd_apply', 'fdd_nonce' ); ?>
			<table class="form-table" role="presentation"><tbody>
				<tr><th><label for="fdd_reviewer">Người duyệt</label></th><td>
					<select id="fdd_reviewer" name="fdd_reviewer">
						<option value="0">— Chọn người duyệt —</option>
						<?php foreach ( $users as $u ) : ?>
							<option value="<?php echo esc_attr( $u->ID ); ?>"><?php echo esc_html( $u->display_name ); ?></option>
						<?php endforeach; ?>
					</select></td></tr>
				<tr><th><label for="fdd_date">Ngày duyệt</label></th><td>
					<input type="date" id="fdd_date" name="fdd_date" max="<?php echo esc_attr( $today ); ?>">
					<p class="description">Ngày người duyệt thực sự đọc xong và đồng ý.</p></td></tr>
			</tbody></table>

			<table class="widefat striped">
				<thead><tr>
					<td class="check-column"><input type="checkbox" id="fdd_all" aria-label="Chọn tất cả"></td>
					<th>Bài viết</th><th>Trạng thái</th><th>Duyệt chuyên môn hiện tại</th>
				</tr></thead>
				<tbody>
				<?php
				foreach ( $posts as $p ) :
					$rv = function_exists( 'fdc_review' ) ? fdc_review( $p->ID ) : array( 'reviewed' => false );
					$st = array( 'publish' => 'Đã đăng', 'draft' => 'Bản nháp', 'pending' => 'Chờ xét duyệt', 'future' => 'Hẹn giờ' );
					?>
					<tr>
						<th class="check-column"><input type="checkbox" class="fdd_cb" name="fdd_ids[]" value="<?php echo esc_attr( $p->ID ); ?>" aria-label="Chọn <?php echo esc_attr( $p->post_title ); ?>"></th>
						<td><a href="<?php echo esc_url( get_edit_post_link( $p->ID ) ); ?>"><?php echo esc_html( $p->post_title ); ?></a>
							<?php if ( 'publish' === $p->post_status ) : ?> · <a href="<?php echo esc_url( get_permalink( $p ) ); ?>" target="_blank">Xem</a><?php endif; ?></td>
						<td><?php echo esc_html( $st[ $p->post_status ] ?? $p->post_status ); ?></td>
						<td><?php echo ! empty( $rv['reviewed'] ) ? esc_html( 'Đã duyệt bởi ' . $rv['person']['name'] . ' · ' . wp_date( 'd/m/Y', strtotime( $rv['date'] ) ) ) : '<span style="color:#b26200">Đang chờ duyệt</span>'; ?></td>
					</tr>
				<?php endforeach; ?>
				</tbody>
			</table>

			<p style="margin-top:16px"><label><input type="checkbox" name="fdd_confirm" value="1">
				<b>Tôi xác nhận người duyệt đã đọc và đồng ý nội dung các bài được tích chọn.</b></label></p>
			<p>
				<?php submit_button( 'Ghi duyệt cho các bài đã chọn', 'primary', 'fdd_set', false ); ?>
				&nbsp;
				<?php submit_button( 'Xóa thông tin duyệt của bài đã chọn', 'secondary', 'fdd_clear', false, array( 'onclick' => "return confirm('Bài đã chọn sẽ quay lại trạng thái “Đang chờ duyệt chuyên môn”. Tiếp tục?');" ) ); ?>
			</p>
		</form>
		<script>document.getElementById('fdd_all').addEventListener('change',function(e){document.querySelectorAll('.fdd_cb').forEach(function(c){c.checked=e.target.checked})});</script>
	</div>
	<?php
}
