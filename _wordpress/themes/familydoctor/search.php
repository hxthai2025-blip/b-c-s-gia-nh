<?php
/** Kết quả tìm kiếm. */
get_header();
$fd_q = get_search_query();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Tìm kiếm', '' ) ),
	'title'  => $fd_q ? 'Kết quả cho “' . $fd_q . '”' : 'Tìm kiếm',
) );
?>
<div class="page-body"><div class="wrap">
	<?php get_search_form(); ?>
	<div style="margin-top:24px">
	<?php if ( $fd_q && have_posts() ) : ?>
		<p class="muted" style="margin-bottom:16px"><?php echo esc_html( number_format_i18n( $GLOBALS['wp_query']->found_posts ) ); ?> kết quả</p>
		<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
		<?php get_template_part( 'template-parts/pagination' ); ?>
	<?php elseif ( $fd_q ) : ?>
		<div class="empty"><p><b>Chưa có bài về “<?php echo esc_html( $fd_q ); ?>”.</b></p>
			<p style="margin-top:8px">Hãy thử từ khóa khác, viết ngắn gọn hơn (ví dụ “trĩ”, “trào ngược”), hoặc xem các chuyên mục. Website chỉ đăng các bài đã được biên soạn, nên một số bệnh có thể chưa có bài.</p>
			<p style="margin-top:10px"><a class="btn ghost sm" href="<?php echo esc_url( home_url( '/kien-thuc-y-khoa/' ) ); ?>">Xem kiến thức y khoa</a> <a class="btn ghost sm" href="<?php echo esc_url( fd_zalo_url() ); ?>" rel="noopener">Gửi câu hỏi qua Zalo</a></p></div>
	<?php else : ?>
		<p class="muted">Nhập tên bệnh, triệu chứng hoặc chủ đề vào ô tìm kiếm.</p>
	<?php endif; ?>
	</div>
</div></div>
<?php get_footer(); ?>
