<?php
/** Tra cứu bệnh lý: danh sách toàn bộ bài theo chuyên khoa; chọn một chuyên khoa thì hiện dạng thẻ. */
get_header();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Tra cứu bệnh lý', '' ) ),
	'kicker' => 'Tra cứu',
	'title'  => 'Tra cứu bệnh lý',
	'lead'   => 'Tìm bệnh theo tên hoặc theo chuyên khoa. Mỗi bài nêu dấu hiệu, cách chăm sóc và khi nào cần đi khám.',
) );
$fd_active = sanitize_title( get_query_var( 'category_name' ) );
$fd_cats   = fd_ordered_categories( true );
?>
<div class="page-body"><div class="wrap">
	<?php get_search_form(); ?>
	<nav class="filter-row" style="margin-top:18px" aria-label="Lọc theo chuyên khoa"><a class="chip<?php echo $fd_active ? '' : ' on'; ?>" href="<?php echo esc_url( get_post_type_archive_link( 'benh_ly' ) ); ?>">Tất cả</a>
		<?php foreach ( $fd_cats as $fd_c ) : ?>
			<a class="chip<?php echo $fd_active === $fd_c->slug ? ' on' : ''; ?>" href="<?php echo esc_url( add_query_arg( 'category_name', $fd_c->slug, get_post_type_archive_link( 'benh_ly' ) ) ); ?>"><?php echo esc_html( $fd_c->name ); ?></a>
		<?php endforeach; ?></nav>
	<?php if ( $fd_active ) : ?>
		<?php if ( have_posts() ) : ?>
		<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
			<?php get_template_part( 'template-parts/pagination' ); ?>
		<?php else : ?>
			<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Chưa có bài trong chuyên khoa này.' ) ); ?>
		<?php endif; ?>
	<?php else : ?>
		<?php
		$fd_seen = array();
		foreach ( $fd_cats as $fd_c ) :
			$fd_ps = get_posts( array( 'post_type' => array( 'post', 'benh_ly' ), 'category__in' => array( $fd_c->term_id ), 'post__not_in' => $fd_seen, 'posts_per_page' => 100, 'orderby' => 'title', 'order' => 'ASC', 'no_found_rows' => true ) );
			if ( ! $fd_ps ) {
				continue;
			}
			$fd_seen = array_merge( $fd_seen, wp_list_pluck( $fd_ps, 'ID' ) );
			?>
		<section class="hub-sec" id="ck-<?php echo esc_attr( $fd_c->slug ); ?>"><h2><?php echo esc_html( $fd_c->name ); ?> <small><?php echo esc_html( count( $fd_ps ) ); ?> bài</small></h2>
			<ul class="dz-list"><?php foreach ( $fd_ps as $fd_p ) { echo fd_list_item( $fd_p ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></ul>
		</section>
		<?php endforeach; ?>
		<?php if ( ! $fd_seen ) : ?>
			<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Chưa có bài nào được đăng.' ) ); ?>
		<?php endif; ?>
	<?php endif; ?>
</div></div>
<?php get_footer(); ?>
