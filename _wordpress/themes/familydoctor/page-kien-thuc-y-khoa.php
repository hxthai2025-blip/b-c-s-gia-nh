<?php
/** Kiến thức y khoa: tổng hợp chuyên mục, chuyên đề và bài mới. */
get_header();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Kiến thức y khoa', '' ) ),
	'kicker' => 'Kiến thức y khoa',
	'title'  => 'Kiến thức y khoa',
	'lead'   => 'Bài viết theo chuyên khoa và chuyên đề, có tóm tắt nhanh, tài liệu tham khảo và hướng dẫn khi nào cần đi khám.',
) );
$fd_cats = get_categories( array( 'hide_empty' => false, 'exclude' => array(), 'orderby' => 'term_id' ) );
$fd_ser  = get_terms( array( 'taxonomy' => 'chuyen_de', 'hide_empty' => true ) );
$fd_pg   = max( 1, (int) get_query_var( 'paged' ), (int) get_query_var( 'page' ) );
$fd_q    = new WP_Query( array( 'post_type' => 'post', 'posts_per_page' => 12, 'paged' => $fd_pg ) );
?>
<div class="page-body"><div class="wrap">
	<h2 style="margin-bottom:16px">Chuyên khoa</h2>
	<div class="cat-grid">
	<?php foreach ( $fd_cats as $fd_c ) : ?>
		<?php if ( $fd_c->count > 0 ) : ?>
			<a class="cat-card" href="<?php echo esc_url( get_category_link( $fd_c ) ); ?>"><span class="ib"><?php echo fd_icon( fd_cat_icon( $fd_c->slug ) ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b><?php echo esc_html( $fd_c->name ); ?></b><small><?php echo esc_html( $fd_c->count ); ?> bài</small></a>
		<?php else : ?>
			<div class="cat-card off"><span class="ib"><?php echo fd_icon( fd_cat_icon( $fd_c->slug ) ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b><?php echo esc_html( $fd_c->name ); ?></b><small>Đang biên soạn</small></div>
		<?php endif; ?>
	<?php endforeach; ?>
	</div>

	<?php if ( $fd_ser && ! is_wp_error( $fd_ser ) ) : ?>
	<h2 style="margin:40px 0 16px">Chuyên đề</h2>
	<div class="topic-grid">
		<?php foreach ( $fd_ser as $fd_t ) : ?>
			<a class="topic-card" href="<?php echo esc_url( get_term_link( $fd_t ) ); ?>"><span class="k">Chuyên đề · <?php echo esc_html( $fd_t->count ); ?> bài</span><b><?php echo esc_html( $fd_t->name ); ?></b><?php if ( $fd_t->description ) : ?><p><?php echo esc_html( $fd_t->description ); ?></p><?php endif; ?><em>Đọc chuyên đề →</em></a>
		<?php endforeach; ?>
	</div>
	<?php endif; ?>

	<h2 style="margin:40px 0 16px">Bài viết mới nhất</h2>
	<?php if ( $fd_q->have_posts() ) : ?>
		<div class="art-grid"><?php while ( $fd_q->have_posts() ) { $fd_q->the_post(); echo fd_card( get_post() ); } wp_reset_postdata(); // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
		<?php
		$fd_links = paginate_links( array( 'base' => trailingslashit( get_permalink() ) . '%_%', 'format' => 'page/%#%/', 'current' => $fd_pg, 'total' => $fd_q->max_num_pages, 'type' => 'array', 'prev_text' => '← Trước', 'next_text' => 'Sau →' ) );
		if ( $fd_links ) {
			echo '<nav class="pagination" aria-label="Phân trang"><div class="nav-links">' . implode( '', $fd_links ) . '</div></nav>'; // phpcs:ignore WordPress.Security.EscapeOutput
		}
		?>
	<?php else : ?>
		<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Chưa có bài viết.' ) ); ?>
	<?php endif; ?>
</div></div>
<?php get_footer(); ?>
