<?php
/** Trang chuyên đề: các bài theo thứ tự. */
get_header();
$fd_term = get_queried_object();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Kiến thức y khoa', home_url( '/kien-thuc-y-khoa/' ) ), array( $fd_term->name, '' ) ),
	'kicker' => 'Chuyên đề · ' . (int) $fd_term->count . ' bài',
	'title'  => $fd_term->name,
	'lead'   => $fd_term->description ?: 'Đọc theo thứ tự từ Bài 1 để hiểu đầy đủ chủ đề.',
) );
?>
<div class="page-body"><div class="wrap">
<?php if ( have_posts() ) : ?>
	<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
	<?php get_template_part( 'template-parts/pagination' ); ?>
<?php else : ?>
	<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Chuyên đề này chưa có bài.' ) ); ?>
<?php endif; ?>
</div></div>
<?php get_footer(); ?>
