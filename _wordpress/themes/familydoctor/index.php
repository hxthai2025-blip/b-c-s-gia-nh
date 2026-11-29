<?php
/** Mẫu dự phòng. */
get_header();
get_template_part( 'template-parts/page-head', null, array( 'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ) ), 'title' => 'Bài viết' ) );
?>
<div class="page-body"><div class="wrap">
<?php if ( have_posts() ) : ?>
	<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
	<?php get_template_part( 'template-parts/pagination' ); ?>
<?php else : ?>
	<?php get_template_part( 'template-parts/empty' ); ?>
<?php endif; ?>
</div></div>
<?php get_footer(); ?>
