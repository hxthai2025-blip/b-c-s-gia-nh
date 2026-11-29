<?php
$fd_uid = wp_unique_id( 'fdq-' );
?>
<form class="search-form" role="search" method="get" action="<?php echo esc_url( home_url( '/' ) ); ?>">
	<label class="sr-only" for="<?php echo esc_attr( $fd_uid ); ?>">Tìm bệnh, triệu chứng hoặc chủ đề</label>
	<input id="<?php echo esc_attr( $fd_uid ); ?>" type="search" name="s" value="<?php echo esc_attr( get_search_query() ); ?>" placeholder="Tìm bệnh, triệu chứng hoặc chủ đề, ví dụ: trào ngược dạ dày" autocomplete="off">
	<button class="btn" type="submit"><?php echo fd_icon( 'search' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> Tìm</button>
</form>
