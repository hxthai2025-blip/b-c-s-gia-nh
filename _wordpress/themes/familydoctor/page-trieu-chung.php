<?php
/** Triệu chứng: các triệu chứng có trong công cụ tra cứu và (nếu có) các trang triệu chứng đã đăng. */
get_header();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Triệu chứng', '' ) ),
	'kicker' => 'Tra cứu',
	'title'  => 'Triệu chứng',
	'lead'   => 'Chọn một triệu chứng để xem các bệnh có thể liên quan, mức độ cần đi khám và dấu hiệu nguy hiểm. Chỉ để tham khảo, không phải chẩn đoán.',
) );
$fd_terms = get_terms( array( 'taxonomy' => 'trieu_chung', 'hide_empty' => true ) );
$fd_terms = is_wp_error( $fd_terms ) ? array() : $fd_terms;
$fd_tool  = fd_symptom_tool_url();
$fd_syms  = ( $fd_tool && function_exists( 'fdbm_symptom_data' ) ) ? fdbm_symptom_data()['symptoms'] : array();
$fd_ic    = array( 'thermo' => 'thermometer', 'child' => 'baby', 'lungs' => 'wind', 'throat' => 'wind', 'heart' => 'heart-pulse', 'brain' => 'brain', 'stomach' => 'stomach', 'drop' => 'droplet', 'bone' => 'bone', 'skin' => 'sparkle' );
?>
<div class="page-body"><div class="wrap">
	<div class="alert danger" style="margin-bottom:24px;max-width:var(--read)"><div><b>Gọi 115 ngay khi</b> khó thở, đau ngực, yếu liệt hoặc tê một bên người, lơ mơ, co giật, chảy máu nhiều.</div></div>
	<?php if ( $fd_syms ) : ?>
		<h2 class="sr-only">Chọn triệu chứng</h2>
		<div class="sym-grid"><?php foreach ( $fd_syms as $fd_s ) : ?><a class="cat-card" href="<?php echo esc_url( $fd_tool . '#' . $fd_s['id'] ); ?>"><span class="ib"><?php echo fd_icon( $fd_ic[ $fd_s['icon'] ] ?? 'thermometer' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b><?php echo esc_html( $fd_s['name'] ); ?></b><small><?php echo esc_html( $fd_s['area'] ); ?></small></a><?php endforeach; ?></div>
	<?php endif; ?>
	<?php if ( $fd_terms ) : ?>
		<h2 style="margin:32px 0 16px">Bài viết theo triệu chứng</h2>
		<div class="sym-grid"><?php foreach ( $fd_terms as $fd_t ) : ?><a class="cat-card" href="<?php echo esc_url( get_term_link( $fd_t ) ); ?>"><span class="ib"><?php echo fd_icon( 'thermometer' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b><?php echo esc_html( $fd_t->name ); ?></b><small><?php echo esc_html( $fd_t->count ); ?> bài</small></a><?php endforeach; ?></div>
	<?php endif; ?>
	<?php if ( ! $fd_syms && ! $fd_terms ) : ?>
		<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Bạn có thể dùng ô tìm kiếm ở đầu trang để tìm bài theo triệu chứng.' ) ); ?>
	<?php endif; ?>
</div></div>
<?php get_footer(); ?>
