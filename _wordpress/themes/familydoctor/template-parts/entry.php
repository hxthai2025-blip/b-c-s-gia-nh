<?php
/**
 * Trang bài viết / bệnh lý. Thứ tự theo đặc tả (mục 6.3):
 * breadcrumb → chuyên mục → tiêu đề → tác giả → người duyệt → ngày → ảnh đại diện → tóm tắt → mục lục →
 * nội dung → tài liệu tham khảo → hồ sơ tác giả/người duyệt → bài liên quan → miễn trừ.
 */
$fd_id      = get_the_ID();
$fd_author  = fdc_person( get_post_field( 'post_author', $fd_id ) );
$fd_review  = fdc_review( $fd_id );
$fd_cat     = fdc_primary_category( $fd_id );
$fd_summary = fdc_summary_items( $fd_id );
$fd_faq     = fdc_faq_items( $fd_id );
$fd_refs    = fdc_reference_items( $fd_id );
$fd_read    = (string) get_post_meta( $fd_id, 'fdc_read_time', true );
$fd_series  = ( 'post' === get_post_type() ) ? fd_series_nav( $fd_id ) : null;

list( $fd_content, $fd_toc ) = fdc_toc( apply_filters( 'the_content', get_the_content() ) );
if ( count( $fd_toc ) >= 3 ) {
	if ( $fd_faq ) {
		$fd_toc[] = array( 'id' => 'hoi-dap', 'title' => 'Câu hỏi thường gặp' );
	}
	if ( $fd_refs ) {
		$fd_toc[] = array( 'id' => 'tai-lieu-tham-khao', 'title' => 'Tài liệu tham khảo' );
	}
} else {
	$fd_toc = array();
}

$fd_crumbs = array( array( 'Trang chủ', home_url( '/' ) ) );
if ( 'benh_ly' === get_post_type() ) {
	$fd_crumbs[] = array( 'Tra cứu bệnh lý', get_post_type_archive_link( 'benh_ly' ) );
} elseif ( $fd_cat ) {
	$fd_crumbs[] = array( $fd_cat->name, get_category_link( $fd_cat ) );
}
if ( $fd_series ) {
	$fd_crumbs[] = array( $fd_series['term']->name, get_term_link( $fd_series['term'] ) );
}
$fd_crumbs[] = array( get_the_title(), '' );

$fd_hero_url     = get_post_meta( $fd_id, 'fdc_hero_url', true );
$fd_hero_alt     = get_post_meta( $fd_id, 'fdc_hero_alt', true );
$fd_hero_caption = get_post_meta( $fd_id, 'fdc_hero_caption', true );
$fd_show_pending = apply_filters( 'fd_show_pending_review', true );
?>
<article <?php post_class( 'entry' ); ?>>
<div class="art-head"><div class="wrap"><div class="inner">
	<?php echo fd_breadcrumb( $fd_crumbs ); // phpcs:ignore WordPress.Security.EscapeOutput ?>
	<?php if ( $fd_cat ) : ?><a class="tag-cat" href="<?php echo esc_url( get_category_link( $fd_cat ) ); ?>"><?php echo esc_html( $fd_cat->name ); ?></a><?php elseif ( 'benh_ly' === get_post_type() ) : ?><span class="tag-cat">Bệnh lý</span><?php endif; ?>
	<h1><?php the_title(); ?></h1>
	<?php if ( has_excerpt() ) : ?><p class="sapo"><?php echo esc_html( get_the_excerpt() ); ?></p><?php endif; ?>

	<div class="byline">
		<?php if ( $fd_author ) : ?>
		<div class="person"><span class="avatar"><?php echo fd_icon( 'user' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
			<div>
				<small><?php echo ( $fd_review['reviewed'] && $fd_review['same_as_author'] ) ? 'Tác giả và duyệt chuyên môn' : 'Tác giả'; ?><?php echo fdc_person_affiliation( $fd_author ) ? ' · ' . esc_html( fdc_person_affiliation( $fd_author ) ) : ''; ?></small>
				<b><a href="<?php echo esc_url( $fd_author['url'] ); ?>" style="color:inherit;text-decoration:none"><?php echo esc_html( $fd_author['name'] ); ?></a></b>
			</div></div>
		<?php endif; ?>
		<?php if ( $fd_review['reviewed'] && ! $fd_review['same_as_author'] ) : ?>
		<div class="person"><span class="avatar"><?php echo fd_icon( 'badge-check' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
			<div><small>Người duyệt chuyên môn<?php echo fdc_person_affiliation( $fd_review['person'] ) ? ' · ' . esc_html( fdc_person_affiliation( $fd_review['person'] ) ) : ''; ?></small>
				<b><?php echo esc_html( $fd_review['person']['name'] ); ?></b></div></div>
		<?php elseif ( ! $fd_review['reviewed'] && $fd_show_pending ) : ?>
		<div class="person"><div><span class="pending">Đang chờ duyệt chuyên môn</span></div></div>
		<?php endif; ?>
		<div class="dates">
			<span><?php echo fd_icon( 'calendar' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> Đăng <?php echo esc_html( get_the_date() ); ?></span>
			<span><?php echo fd_icon( 'refresh' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> Cập nhật <?php echo esc_html( get_the_modified_date() ); ?></span>
			<?php if ( $fd_review['reviewed'] ) : ?><span><?php echo fd_icon( 'badge-check' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> Duyệt chuyên môn <?php echo esc_html( mysql2date( get_option( 'date_format' ), $fd_review['date'] ) ); ?></span><?php endif; ?>
			<?php if ( $fd_read ) : ?><span><?php echo fd_icon( 'clock' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php echo esc_html( $fd_read ); ?> đọc</span><?php endif; ?>
		</div>
	</div>

	<?php if ( has_post_thumbnail() ) : ?>
		<div class="art-hero"><figure><?php the_post_thumbnail( 'large', array( 'fetchpriority' => 'high', 'loading' => 'eager' ) ); ?>
			<?php $fd_cap = get_the_post_thumbnail_caption(); if ( $fd_cap ) : ?><figcaption><?php echo esc_html( $fd_cap ); ?></figcaption><?php endif; ?></figure></div>
	<?php elseif ( $fd_hero_url ) : ?>
		<div class="art-hero"><figure><img src="<?php echo esc_url( $fd_hero_url ); ?>" alt="<?php echo esc_attr( $fd_hero_alt ); ?>" fetchpriority="high" decoding="async">
			<?php if ( $fd_hero_caption ) : ?><figcaption><?php echo esc_html( $fd_hero_caption ); ?></figcaption><?php endif; ?></figure></div>
	<?php endif; ?>
</div></div></div>

<div class="art-body"><div class="wrap"><div class="article-grid">
	<div class="article">
		<?php if ( $fd_summary ) : ?>
		<section class="summary" aria-labelledby="tom-tat"><h2 id="tom-tat"><?php echo fd_icon( 'list-check' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> Tóm tắt nhanh</h2>
			<ul><?php foreach ( $fd_summary as $fd_s ) : ?><li><?php echo esc_html( $fd_s ); ?></li><?php endforeach; ?></ul></section>
		<?php endif; ?>

		<?php
		if ( $fd_toc ) :
			// Tiêu đề đã có sẵn số ("1. …") thì dùng chính số đó, không đánh số thêm lần nữa.
			$fd_numbered = false;
			foreach ( $fd_toc as $fd_i => $fd_t ) {
				if ( preg_match( '/^(\d+)[.)]\s+(.+)$/us', $fd_t['title'], $fd_m ) ) {
					$fd_toc[ $fd_i ]['n']     = $fd_m[1];
					$fd_toc[ $fd_i ]['title'] = $fd_m[2];
					$fd_numbered              = true;
				}
			}
			?>
		<nav class="toc" aria-labelledby="muc-luc"><h2 id="muc-luc">Nội dung bài viết</h2>
			<ol<?php echo $fd_numbered ? ' class="own"' : ''; ?>><?php foreach ( $fd_toc as $fd_t ) : ?><li<?php echo $fd_numbered ? ' data-n="' . esc_attr( $fd_t['n'] ?? '•' ) . '"' : ''; ?>><a href="#<?php echo esc_attr( $fd_t['id'] ); ?>"><?php echo esc_html( $fd_t['title'] ); ?></a></li><?php endforeach; ?></ol></nav>
		<?php endif; ?>

		<div class="entry-content"><?php echo $fd_content; // phpcs:ignore WordPress.Security.EscapeOutput ?></div>

		<?php if ( $fd_faq ) : ?>
		<section class="faq"><h2 id="hoi-dap">Câu hỏi thường gặp</h2>
			<?php foreach ( $fd_faq as $fd_f ) : ?><details><summary><?php echo esc_html( $fd_f['q'] ); ?></summary><p><?php echo esc_html( $fd_f['a'] ); ?></p></details><?php endforeach; ?></section>
		<?php endif; ?>

		<?php if ( $fd_refs ) : ?>
		<section class="refs-block"><h2 id="tai-lieu-tham-khao">Tài liệu tham khảo</h2>
			<ol class="refs"><?php foreach ( $fd_refs as $fd_r ) : ?><li><?php echo wp_kses( $fd_r, array( 'a' => array( 'href' => true, 'target' => true, 'rel' => true ), 'i' => array(), 'em' => array(), 'b' => array(), 'strong' => array() ) ); ?></li><?php endforeach; ?></ol></section>
		<?php endif; ?>

		<?php if ( $fd_author ) : ?>
		<section class="author-box" aria-labelledby="tac-gia"><span class="avatar"><?php echo fd_icon( 'user', 'lg' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
			<div><h2 id="tac-gia">Về tác giả: <?php echo esc_html( $fd_author['name'] ); ?></h2>
				<?php if ( $fd_author['title'] ) : ?><p><?php echo esc_html( $fd_author['title'] ); ?></p><?php endif; ?>
				<?php if ( fdc_person_affiliation( $fd_author ) ) : ?><p><?php echo esc_html( fdc_person_affiliation( $fd_author ) ); ?></p><?php endif; ?>
				<?php if ( $fd_author['bio'] ) : ?><p><?php echo esc_html( $fd_author['bio'] ); ?></p><?php endif; ?>
				<p><a href="<?php echo esc_url( $fd_author['url'] ); ?>">Xem các bài viết</a> · <a href="<?php echo esc_url( fd_zalo_url() ); ?>" rel="noopener">Liên hệ qua Zalo</a></p></div></section>
		<?php endif; ?>
		<?php if ( $fd_review['reviewed'] && ! $fd_review['same_as_author'] ) : ?>
		<section class="author-box" aria-labelledby="nguoi-duyet"><span class="avatar"><?php echo fd_icon( 'badge-check', 'lg' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
			<div><h2 id="nguoi-duyet">Người duyệt chuyên môn: <?php echo esc_html( $fd_review['person']['name'] ); ?></h2>
				<?php if ( $fd_review['person']['title'] ) : ?><p><?php echo esc_html( $fd_review['person']['title'] ); ?></p><?php endif; ?>
				<?php if ( fdc_person_affiliation( $fd_review['person'] ) ) : ?><p><?php echo esc_html( fdc_person_affiliation( $fd_review['person'] ) ); ?></p><?php endif; ?></div></section>
		<?php endif; ?>

		<?php $fd_rel = fdc_related( $fd_id, 3 ); if ( $fd_rel ) : ?>
		<section class="related"><h2>Bài viết liên quan</h2>
			<div class="rel-grid" style="margin-top:12px">
			<?php foreach ( $fd_rel as $fd_rp ) : $fd_rc = fdc_primary_category( $fd_rp->ID ); ?>
				<a class="rel-card" href="<?php echo esc_url( get_permalink( $fd_rp ) ); ?>"><?php if ( $fd_rc ) : ?><span class="tag-cat"><?php echo esc_html( $fd_rc->name ); ?></span><?php endif; ?><b><?php echo esc_html( get_the_title( $fd_rp ) ); ?></b></a>
			<?php endforeach; ?></div></section>
		<?php endif; ?>

		<p class="disclaimer"><b>Miễn trừ trách nhiệm:</b> Bài viết cung cấp thông tin giáo dục sức khỏe, không thay thế khám, chẩn đoán hoặc chỉ định điều trị của bác sĩ. Không tự ý dùng, ngừng hay đổi liều thuốc. Khi có dấu hiệu nguy hiểm, gọi 115. <a href="<?php echo esc_url( home_url( '/mien-tru-trach-nhiem/' ) ); ?>">Đọc đầy đủ</a>.</p>

		<?php if ( $fd_series && ( $fd_series['prev'] || $fd_series['next'] ) ) : ?>
		<nav class="pager" aria-label="Bài trong chuyên đề">
			<?php if ( $fd_series['prev'] ) : ?><a href="<?php echo esc_url( get_permalink( $fd_series['prev'] ) ); ?>"><small>← Bài trước</small><?php echo esc_html( get_the_title( $fd_series['prev'] ) ); ?></a><?php else : ?><span></span><?php endif; ?>
			<?php if ( $fd_series['next'] ) : ?><a class="next" href="<?php echo esc_url( get_permalink( $fd_series['next'] ) ); ?>"><small>Bài tiếp theo →</small><?php echo esc_html( get_the_title( $fd_series['next'] ) ); ?></a><?php endif; ?>
		</nav>
		<?php endif; ?>
	</div>

	<aside class="side" aria-label="Thông tin thêm">
		<?php if ( $fd_series ) : ?>
		<div class="side-card"><h3><?php echo esc_html( $fd_series['term']->name ); ?></h3>
			<ol class="series"><?php foreach ( $fd_series['posts'] as $fd_i => $fd_sp ) : ?>
				<?php if ( $fd_sp->ID === $fd_id ) : ?><li class="cur" aria-current="page"><span><?php echo esc_html( ( $fd_i + 1 ) . '. ' . get_the_title( $fd_sp ) ); ?></span></li>
				<?php else : ?><li><a href="<?php echo esc_url( get_permalink( $fd_sp ) ); ?>"><?php echo esc_html( ( $fd_i + 1 ) . '. ' . get_the_title( $fd_sp ) ); ?></a></li><?php endif; ?>
			<?php endforeach; ?></ol>
			<p style="margin-top:12px"><a class="link-more" href="<?php echo esc_url( get_term_link( $fd_series['term'] ) ); ?>">Xem cả chuyên đề →</a></p></div>
		<?php endif; ?>
		<div class="side-card"><h3>Còn thắc mắc?</h3><p style="font-size:.95rem">Nhắn bác sĩ qua Zalo để được hướng dẫn.</p>
			<p style="margin-top:10px"><a class="btn ghost sm" href="<?php echo esc_url( fd_zalo_url() ); ?>" rel="noopener"><?php echo fd_icon( 'message' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> Nhắn Zalo</a></p></div>
	</aside>
</div></div></div>
</article>
