<?php
/** Trang hồ sơ tác giả: /bac-si/<tên>/ — chỉ hiển thị thông tin đã nhập. */
if ( ! fd_has_core() ) {
	include get_template_directory() . '/index.php';
	return;
}
get_header();
$fd_uid = get_queried_object_id();
$fd_p   = fdc_person( $fd_uid );
get_template_part( 'template-parts/page-head', null, array(
	'crumbs' => array( array( 'Trang chủ', home_url( '/' ) ), array( $fd_p['name'], '' ) ),
	'kicker' => 'Hồ sơ tác giả',
	'title'  => $fd_p['name'],
	'lead'   => implode( ' · ', array_filter( array( $fd_p['title'], fdc_person_affiliation( $fd_p ) ) ) ),
) );
?>
<div class="page-body"><div class="wrap">
	<?php if ( $fd_p['bio'] ) : ?><p class="prose" style="margin-bottom:24px"><?php echo esc_html( $fd_p['bio'] ); ?></p><?php endif; ?>
	<h2 style="margin-bottom:16px">Bài viết của <?php echo esc_html( $fd_p['name'] ); ?></h2>
	<?php if ( have_posts() ) : ?>
		<div class="art-grid"><?php while ( have_posts() ) { the_post(); echo fd_card( get_post() ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
		<?php get_template_part( 'template-parts/pagination' ); ?>
	<?php else : ?>
		<?php get_template_part( 'template-parts/empty', null, array( 'msg' => 'Chưa có bài viết.' ) ); ?>
	<?php endif; ?>
</div></div>
<?php get_footer(); ?>
