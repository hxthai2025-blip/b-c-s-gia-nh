<?php
/**
 * Sửa câu chữ trong bài ĐÃ ĐĂNG theo danh sách data/sua-bai.json.
 * Chỉ chạy khi bác sĩ xem bảng trước/sau rồi tự bấm nút. Chỉ thay đúng đoạn khớp nguyên văn;
 * đoạn đã được sửa tay thì để nguyên và báo lại. Bản cũ được sao lưu, có nút hoàn tác.
 * Không đổi đường dẫn, chuyên mục, ngày đăng, ngày duyệt chuyên môn.
 */

defined( 'ABSPATH' ) || exit;

function fdbn_sua_data() {
	$raw = file_get_contents( __DIR__ . '/data/sua-bai.json' ); // phpcs:ignore
	$d   = json_decode( (string) $raw, true );
	return is_array( $d ) ? $d : array();
}

function fdbn_sua_get( $p, $field ) {
	return 0 === strpos( $field, 'post_' ) ? (string) $p->$field : (string) get_post_meta( $p->ID, $field, true );
}

/** Thay một đoạn trong $text. Trả về array( trạng thái: cho|xong|lech, văn bản sau khi thay ). */
function fdbn_sua_one( $text, $e ) {
	$old = $e['old'];
	$new = $e['new'];
	if ( 'fdc_references' === $e['field'] ) { // Mỗi dòng một tài liệu: đoạn cũ là phần đầu dòng.
		$lines = preg_split( '/\r\n|\r|\n/', $text );
		$hit   = array();
		foreach ( $lines as $i => $l ) {
			if ( 0 === strpos( trim( wp_strip_all_tags( $l ) ), $old ) ) {
				$hit[] = $i;
			}
		}
		if ( 1 === count( $hit ) ) {
			$lines[ $hit[0] ] = $new;
			return array( 'cho', implode( "\n", array_filter( $lines, 'strlen' ) ) );
		}
		$ok = ! $hit && ( '' === $new || false !== strpos( $text, $new ) );
		return array( $ok ? 'xong' : 'lech', $text );
	}
	if ( false !== strpos( $new, $old ) && false !== strpos( $text, $new ) ) {
		return array( 'xong', $text );
	}
	$n = substr_count( $text, $old );
	if ( 1 === $n ) {
		return array( 'cho', str_replace( $old, $new, $text ) );
	}
	return array( 0 === $n && '' !== $new && false !== strpos( $text, $new ) ? 'xong' : 'lech', $text );
}

/** Tính trước kết quả: trạng thái từng chỗ và nội dung mới của từng trường. */
function fdbn_sua_plan( $set, $p ) {
	$cur   = array();
	$next  = array();
	$state = array();
	foreach ( $set['edits'] as $i => $e ) {
		$f = $e['field'];
		if ( ! isset( $cur[ $f ] ) ) {
			$cur[ $f ]  = fdbn_sua_get( $p, $f );
			$next[ $f ] = $cur[ $f ];
		}
		list( $state[ $i ], $next[ $f ] ) = fdbn_sua_one( $next[ $f ], $e );
	}
	$changed = array();
	foreach ( $next as $f => $v ) {
		if ( $v !== $cur[ $f ] ) {
			$changed[ $f ] = $v;
		}
	}
	return array( 'state' => $state, 'old' => array_intersect_key( $cur, $changed ), 'new' => $changed );
}

function fdbn_sua_write( $p, $values ) {
	$post = array( 'ID' => $p->ID );
	$meta = array();
	foreach ( $values as $f => $v ) {
		if ( 0 === strpos( $f, 'post_' ) ) {
			$post[ $f ] = $v;
		} else {
			$meta[ $f ] = $v;
		}
	}
	if ( count( $post ) > 1 ) {
		$r = wp_update_post( wp_slash( $post ), true );
		if ( is_wp_error( $r ) ) {
			return $r;
		}
	}
	foreach ( $meta as $f => $v ) {
		update_post_meta( $p->ID, $f, wp_slash( $v ) );
	}
	if ( count( $post ) < 2 ) {
		wp_update_post( array( 'ID' => $p->ID ) ); // Để bộ nhớ đệm của bài được xóa.
	}
	clean_post_cache( $p->ID );
	return true;
}

function fdbn_sua_backup_key( $set ) {
	return '_fdbn_sua_' . sanitize_key( $set['id'] );
}

/** Xử lý nút bấm; trả về mảng thông báo array( loại, nội dung ). */
function fdbn_sua_handle() {
	if ( ! isset( $_POST['fdbn_sua_nonce'], $_POST['fdbn_sua_id'] ) || ! current_user_can( 'manage_options' )
		|| ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdbn_sua_nonce'] ) ), 'fdbn_sua' ) ) {
		return array();
	}
	$id   = sanitize_key( wp_unslash( $_POST['fdbn_sua_id'] ) );
	$undo = isset( $_POST['fdbn_sua_undo'] );
	foreach ( fdbn_sua_data() as $set ) {
		if ( $set['id'] !== $id ) {
			continue;
		}
		$p = fdbn_find( $set['slug'] );
		if ( ! $p ) {
			return array( 'error', 'Không tìm thấy bài.' );
		}
		$key = fdbn_sua_backup_key( $set );
		if ( $undo ) {
			$b = get_post_meta( $p->ID, $key, true );
			if ( ! is_array( $b ) || empty( $b['old'] ) ) {
				return array( 'error', 'Không có bản sao lưu để hoàn tác.' );
			}
			foreach ( $b['new'] as $f => $v ) {
				if ( fdbn_sua_get( $p, $f ) !== $v ) {
					return array( 'error', 'Bài đã được sửa thêm sau khi áp dụng, nên không hoàn tác tự động để khỏi mất phần sửa mới. Hãy dùng mục Bản sửa đổi trong trang sửa bài.' );
				}
			}
			$r = fdbn_sua_write( $p, $b['old'] );
			if ( is_wp_error( $r ) ) {
				return array( 'error', 'Lỗi: ' . $r->get_error_message() );
			}
			delete_post_meta( $p->ID, $key );
			return array( 'success', 'Đã hoàn tác, bài trở về bản trước khi sửa.' );
		}
		$plan = fdbn_sua_plan( $set, $p );
		if ( ! $plan['new'] ) {
			return array( 'info', 'Không còn chỗ nào cần sửa.' );
		}
		$b = get_post_meta( $p->ID, $key, true );
		if ( is_array( $b ) && ! empty( $b['old'] ) ) { // Giữ bản sao lưu đầu tiên.
			$plan['old'] = $b['old'] + $plan['old'];
			$backup_new  = $plan['new'] + $b['new'];
		} else {
			$backup_new = $plan['new'];
		}
		update_post_meta( $p->ID, $key, wp_slash( array( 'old' => $plan['old'], 'new' => $backup_new, 'time' => time() ) ) );
		$r = fdbn_sua_write( $p, $plan['new'] );
		if ( is_wp_error( $r ) ) {
			return array( 'error', 'Lỗi: ' . $r->get_error_message() );
		}
		// Ghi lại đúng nội dung WordPress đã lưu, để nút hoàn tác nhận ra bài chưa bị sửa thêm.
		$p = get_post( $p->ID );
		foreach ( array_keys( $backup_new ) as $f ) {
			$backup_new[ $f ] = fdbn_sua_get( $p, $f );
		}
		update_post_meta( $p->ID, $key, wp_slash( array( 'old' => $plan['old'], 'new' => $backup_new, 'time' => time() ) ) );
		$n = count( array_keys( $plan['state'], 'cho', true ) );
		$l = count( array_keys( $plan['state'], 'lech', true ) );
		return array( $l ? 'warning' : 'success', 'Đã sửa ' . $n . ' chỗ.' . ( $l ? ' Còn ' . $l . ' chỗ không khớp nguyên văn, xem bảng bên dưới để sửa tay.' : '' ) );
	}
	return array( 'error', 'Không tìm thấy mục cần sửa.' );
}

function fdbn_sua_section( $msg ) {
	$sets = fdbn_sua_data();
	if ( ! $sets ) {
		return;
	}
	echo '<h2 id="sua-bai" style="margin-top:32px">Sửa bài đã đăng</h2>';
	echo '<p style="max-width:980px">Đọc cột “Sẽ thành”, đồng ý thì bấm nút. Bài được cập nhật ngay trên website, đường dẫn và ngày đăng giữ nguyên. Bản cũ được sao lưu, có nút hoàn tác.</p>';
	if ( $msg ) {
		echo '<div class="notice notice-' . esc_attr( $msg[0] ) . '"><p>' . esc_html( $msg[1] ) . '</p></div>';
	}
	$label = array(
		'cho'  => '<span style="color:#8a4b00">Chờ áp dụng</span>',
		'xong' => '<span style="color:#0a6b3d">Đã sửa</span>',
		'lech' => '<span style="color:#b42318">Không khớp, cần sửa tay</span>',
	);
	foreach ( $sets as $set ) {
		$p = fdbn_find( $set['slug'] );
		echo '<h3>' . esc_html( $set['title'] ) . '</h3><p>' . esc_html( $set['note'] ) . '</p>';
		if ( ! $p ) {
			echo '<p>Website chưa có bài này; bản nháp mới sẽ dùng nội dung đã sửa.</p>';
			continue;
		}
		$plan = fdbn_sua_plan( $set, $p );
		echo '<table class="widefat striped" style="max-width:980px"><thead><tr><th style="width:15%">Vị trí</th><th style="width:36%">Hiện tại</th><th style="width:36%">Sẽ thành</th><th>Trạng thái</th></tr></thead><tbody>';
		foreach ( $set['edits'] as $i => $e ) {
			echo '<tr><td>' . esc_html( $e['label'] ) . '</td><td>' . esc_html( trim( wp_strip_all_tags( $e['old'] ), '"/' ) ) . '</td><td>'
				. ( '' === $e['new'] ? '<i>(bỏ dòng này)</i>' : esc_html( trim( wp_strip_all_tags( $e['new'] ), '"/' ) ) ) . '</td><td>' . $label[ $plan['state'][ $i ] ] . '</td></tr>'; // phpcs:ignore WordPress.Security.EscapeOutput
		}
		echo '</tbody></table>';
		$has_backup = is_array( get_post_meta( $p->ID, fdbn_sua_backup_key( $set ), true ) );
		echo '<form method="post" action="#sua-bai" style="margin-top:12px">';
		wp_nonce_field( 'fdbn_sua', 'fdbn_sua_nonce' );
		echo '<input type="hidden" name="fdbn_sua_id" value="' . esc_attr( $set['id'] ) . '">';
		if ( $plan['new'] ) {
			submit_button( 'Áp dụng ' . count( array_keys( $plan['state'], 'cho', true ) ) . ' chỗ sửa vào bài', 'primary', 'fdbn_sua_go', false );
			echo ' ';
		}
		if ( $has_backup ) {
			submit_button( 'Hoàn tác', 'secondary', 'fdbn_sua_undo', false );
			echo ' ';
		}
		echo '<a href="' . esc_url( get_permalink( $p ) ) . '" target="_blank" style="margin-left:8px">Xem bài</a></form>';
	}
}
