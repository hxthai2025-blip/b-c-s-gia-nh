<?php
/** Tra cứu bệnh lý: lọc theo chuyên khoa. Nếu chưa có trang bệnh lý nào, hiện các bài nổi bật. */
get_header();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Tra cứu bệnh lý', '' ) ),
	'kicker' => 'Tra cứu',
	'title'  => 'Tra cứu bệnh lý',
	'lead'   => 'Tìm bệnh theo tên hoặc theo chuyên khoa. Mỗi trang nêu dấu hiệu, cách chăm sóc và khi nào cần đi khám.',
) );
$fd_active = sanitize_title( get_query_var( 'category_name' ) );
?>
<div class="page-body"><div class="wrap">
	<?php get_search_form(); ?>
	<div class="filter-row" style="margin-top:18px"><a class="chip<?php echo $fd_active ? '' : ' on'; ?>" href="<?php echo esc_url( get_post_type_archive_link( 'benh_ly' ) ); ?>">Tất cả</a>
		<?php foreach ( get_categories( array( 'hide_empty' => true ) ) as $fd_c ) : ?>
			<a class="chip<?php echo $fd_active === $fd_c->slug ? ' on' : ''; ?>" href="<?php echo esc_url( add_query_arg( 'category_name', $fd_c->slug, get_post_type_archive_link( 'benh_ly' ) ) ); ?>"><?php echo esc_html( $fd_c->name ); ?></a>
		<?php endforeach; ?></div>
	<?php if ( have_posts() ) : ?>
		<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
		<?php get_template_part( 'template-parts/pagination' ); ?>
	<?php else : ?>
		<?php
		$fd_feat = get_posts( array( 'post_type' => 'post', 'posts_per_page' => 12, 'meta_key' => 'fdc_featured', 'meta_value' => 1, 'no_found_rows' => true ) );
		if ( $fd_feat ) :
			?>
			<p class="muted" style="margin-bottom:16px">Các trang bệnh lý đang được biên soạn và duyệt chuyên môn. Trong lúc chờ, bạn có thể đọc các bài chuyên sâu sau:</p>
			<div class="art-grid"><?php foreach ( $fd_feat as $fd_p ) { echo fd_card( $fd_p ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
		<?php else : ?>
			<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Các trang bệnh lý đang được biên soạn và duyệt chuyên môn.' ) ); ?>
		<?php endif; ?>
	<?php endif; ?>
</div></div>
<?php get_footer(); ?>
