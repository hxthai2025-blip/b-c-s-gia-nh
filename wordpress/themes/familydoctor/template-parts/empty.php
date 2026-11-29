<?php /** Trạng thái rỗng. Tham số: msg */ $fd_m = $args['msg'] ?? 'Chưa có bài viết.'; ?>
<div class="empty"><p><?php echo esc_html( $fd_m ); ?></p>
	<p style="margin-top:10px"><a class="btn ghost sm" href="<?php echo esc_url( home_url( '/kien-thuc-y-khoa/' ) ); ?>">Xem kiến thức y khoa</a></p></div>
