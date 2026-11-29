<?php
/** Trang chuyên mục (chuyên khoa). */
get_header();
$fd_term = get_queried_object();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( $fd_term->name, '' ) ),
	'kicker' => 'Chuyên mục',
	'title'  => $fd_term->name,
	'lead'   => wp_strip_all_tags( term_description() ),
) );
?>
<div class="page-body"><div class="wrap">
<?php
$fd_series_terms = get_terms( array( 'taxonomy' => 'chuyen_de', 'hide_empty' => true, 'object_ids' => get_posts( array( 'category' => $fd_term->term_id, 'fields' => 'ids', 'posts_per_page' => 100, 'no_found_rows' => true ) ) ?: array( 0 ) ) );
if ( $fd_series_terms && ! is_wp_error( $fd_series_terms ) && ! is_paged() ) : ?>
	<div class="filter-row" aria-label="Chuyên đề"><?php foreach ( $fd_series_terms as $fd_st ) : ?><a class="chip" href="<?php echo esc_url( get_term_link( $fd_st ) ); ?>">Chuyên đề: <?php echo esc_html( $fd_st->name ); ?> (<?php echo esc_html( $fd_st->count ); ?>)</a><?php endforeach; ?></div>
<?php endif; ?>
<?php if ( have_posts() ) : ?>
	<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
	<?php get_template_part( 'template-parts/pagination' ); ?>
<?php else : ?>
	<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Chuyên mục này đang được biên soạn. Các bài đã được bác sĩ duyệt sẽ xuất hiện tại đây.' ) ); ?>
<?php endif; ?>
</div></div>
<?php get_footer(); ?>
