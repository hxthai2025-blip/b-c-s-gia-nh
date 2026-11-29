<?php
/** Trang thường (giới thiệu, chính sách...). */
get_header();
while ( have_posts() ) :
	the_post();
	get_template_part( 'template-parts/page-head', null, array(
		'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( get_the_title(), '' ) ),
		'title'  => get_the_title(),
		'lead'   => has_excerpt() ? get_the_excerpt() : '',
	) );
	?>
	<div class="page-body"><div class="wrap"><div class="prose entry-content"><?php the_content(); ?></div></div></div>
<?php endwhile; ?>
<?php get_footer(); ?>
