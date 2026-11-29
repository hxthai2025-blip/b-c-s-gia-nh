<?php
/** Đầu trang danh sách. Tham số: crumbs, kicker, title, lead. */
$fd_a = wp_parse_args( $args ?? array(), array( 'crumbs' => array(), 'title' => '', 'lead' => '', 'kicker' => '' ) );
?>
<div class="page-head"><div class="wrap">
	<?php echo fd_breadcrumb( $fd_a['crumbs'] ); // phpcs:ignore WordPress.Security.EscapeOutput ?>
	<?php if ( $fd_a['kicker'] ) : ?><span class="kicker"><?php echo esc_html( $fd_a['kicker'] ); ?></span><?php endif; ?>
	<h1><?php echo esc_html( $fd_a['title'] ); ?></h1>
	<?php if ( $fd_a['lead'] ) : ?><p class="lead"><?php echo esc_html( $fd_a['lead'] ); ?></p><?php endif; ?>
</div></div>
