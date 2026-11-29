<?php
/** Triệu chứng: danh sách triệu chứng có bài. */
get_header();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Triệu chứng', '' ) ),
	'kicker' => 'Tra cứu',
	'title'  => 'Triệu chứng',
	'lead'   => 'Chọn một triệu chứng để xem các bệnh có thể liên quan và dấu hiệu cần đi khám. Chỉ gợi ý bài đọc, không phải chẩn đoán.',
) );
$fd_terms = get_terms( array( 'taxonomy' => 'trieu_chung', 'hide_empty' => true ) );
?>
<div class="page-body"><div class="wrap">
	<div class="alert danger" style="margin-bottom:24px;max-width:var(--read)"><div><b>Gọi 115 ngay khi</b>khó thở, đau ngực, yếu liệt hoặc tê một bên người, lơ mơ, co giật, chảy máu nhiều.</div></div>
	<?php if ( $fd_terms && ! is_wp_error( $fd_terms ) ) : ?>
		<div class="sym-grid"><?php foreach ( $fd_terms as $fd_t ) : ?><a class="cat-card" href="<?php echo esc_url( get_term_link( $fd_t ) ); ?>"><span class="ib"><?php echo fd_icon( 'thermometer' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b><?php echo esc_html( $fd_t->name ); ?></b><small><?php echo esc_html( $fd_t->count ); ?> bài</small></a><?php endforeach; ?></div>
	<?php else : ?>
		<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Các trang triệu chứng đang được biên soạn và duyệt chuyên môn. Bạn có thể dùng ô tìm kiếm ở đầu trang.' ) ); ?>
	<?php endif; ?>
</div></div>
<?php get_footer(); ?>
