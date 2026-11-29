<?php
/** Trang triệu chứng: các bệnh lý và bài liên quan. */
get_header();
$fd_term = get_queried_object();
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( 'Triệu chứng', home_url( '/trieu-chung/' ) ), array( $fd_term->name, '' ) ),
	'kicker' => 'Triệu chứng',
	'title'  => $fd_term->name,
	'lead'   => $fd_term->description,
) );
?>
<div class="page-body"><div class="wrap">
<?php if ( have_posts() ) : ?>
	<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
	<?php get_template_part( 'template-parts/pagination' ); ?>
<?php else : ?>
	<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Chưa có bài về triệu chứng này.' ) ); ?>
<?php endif; ?>
<div class="alert warn" style="margin-top:32px;max-width:var(--read)"><div><b>Lưu ý</b>Triệu chứng chỉ gợi ý bài đọc, không phải chẩn đoán. Khi có dấu hiệu nguy hiểm như khó thở, đau ngực, yếu liệt, lơ mơ: gọi 115.</div></div>
</div></div>
<?php get_footer(); ?>
