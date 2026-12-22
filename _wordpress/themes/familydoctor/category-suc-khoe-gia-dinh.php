<?php
/**
 * Trang "Sức khỏe gia đình": cẩm nang cho cả nhà.
 * Gom các bài đã đăng theo nhu cầu của gia đình; bài mới thuộc chuyên mục này hiện ở trên cùng.
 */
get_header();
$fd_term   = get_queried_object();
$fd_groups = function_exists( 'fdc_family_groups' ) ? fdc_family_groups() : array();
$fd_tool   = fd_symptom_tool_url();
$fd_danger = function_exists( 'fdbm_danger_url' ) ? fdbm_danger_url() : '';
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( $fd_term->name, '' ) ),
	'kicker' => 'Cẩm nang cho cả nhà',
	'title'  => $fd_term->name,
	'lead'   => fd_term_lead( $fd_term ),
) );
?>
<div class="page-body"><div class="wrap">
	<?php if ( ! is_paged() ) : ?>
	<div class="quick-grid">
		<?php if ( $fd_danger ) : ?><a class="quick-card danger" href="<?php echo esc_url( $fd_danger ); ?>"><?php echo fd_icon( 'phone' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span><b>Khi nào gọi 115?</b><small>Dấu hiệu nguy hiểm ở người lớn, trẻ em, thai phụ</small></span></a><?php endif; ?>
		<?php if ( $fd_tool ) : ?><a class="quick-card" href="<?php echo esc_url( $fd_tool ); ?>"><?php echo fd_icon( 'thermometer' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span><b>Tra cứu theo triệu chứng</b><small>Sốt, ho, đau bụng… nên làm gì, khi nào đi khám</small></span></a><?php endif; ?>
		<a class="quick-card" href="<?php echo esc_url( home_url( '/cong-cu-suc-khoe/' ) ); ?>"><?php echo fd_icon( 'gauge' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span><b>Đọc chỉ số tại nhà</b><small>Huyết áp và BMI</small></span></a>
	</div>
	<?php endif; ?>

	<?php if ( have_posts() ) : ?>
	<section class="hub-sec"><h2>Bài mới trong mục này</h2>
		<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
		<?php get_template_part( 'template-parts/pagination' ); ?>
	</section>
	<?php endif; ?>

	<?php if ( ! is_paged() ) : ?>
		<?php if ( count( $fd_groups ) > 1 ) : ?>
		<nav class="filter-row hub-nav" aria-label="Các nhóm trong trang"><?php foreach ( $fd_groups as $fd_gid => $fd_g ) : ?><a class="chip" href="#<?php echo esc_attr( $fd_gid ); ?>"><?php echo esc_html( $fd_g['title'] ); ?></a><?php endforeach; ?></nav>
		<?php endif; ?>
		<?php foreach ( $fd_groups as $fd_gid => $fd_g ) : ?>
		<section class="hub-sec" id="<?php echo esc_attr( $fd_gid ); ?>"><h2><?php echo esc_html( $fd_g['title'] ); ?></h2><p class="muted"><?php echo esc_html( $fd_g['desc'] ); ?></p>
			<ul class="dz-list"><?php foreach ( $fd_g['items'] as $fd_it ) { echo fd_list_item( $fd_it['post'], $fd_it['label'], true ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></ul>
		</section>
		<?php endforeach; ?>
		<?php if ( ! $fd_groups && ! have_posts() ) : ?>
			<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Chưa có bài trong mục này. Bạn có thể xem các chuyên mục khác ở trang Kiến thức y khoa.' ) ); ?>
		<?php endif; ?>
	<?php endif; ?>
</div></div>
<?php get_footer(); ?>
