<?php
$fd_links = paginate_links( array( 'type' => 'array', 'prev_text' => '← Trước', 'next_text' => 'Sau →', 'mid_size' => 1 ) );
if ( $fd_links ) {
	echo '<nav class="pagination" aria-label="Phân trang"><div class="nav-links">' . implode( '', $fd_links ) . '</div></nav>'; // phpcs:ignore WordPress.Security.EscapeOutput
}
