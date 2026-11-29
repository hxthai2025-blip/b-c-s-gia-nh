<?php
get_header();
while ( have_posts() ) {
	the_post();
	if ( fd_has_core() ) {
		get_template_part( 'template-parts/entry' );
	} else {
		echo '<div class="page-body"><div class="wrap"><h1>' . esc_html( get_the_title() ) . '</h1><div class="prose entry-content">';
		the_content();
		echo '</div></div></div>';
	}
}
get_footer();
