<?php
/**
 * Trang chủ – 11 khối theo đặc tả (mục 6.1).
 */
get_header();

$fd_cats = get_categories( array( 'hide_empty' => false, 'orderby' => 'term_id' ) );
$fd_by   = array();
foreach ( $fd_cats as $c ) {
	$fd_by[ $c->slug ] = $c;
}
$fd_order = array( 'kien-thuc-tieu-hoa', 'gan-mat-tuy', 'tim-mach', 'noi-tiet', 'than-tiet-nieu', 'ho-hap', 'than-kinh', 'co-xuong-khop', 'suc-khoe-gia-dinh' );

$fd_featured = get_posts(
	array(
		'post_type'      => array( 'benh_ly', 'post' ),
		'posts_per_page' => 4,
		'meta_key'       => 'fdc_featured',
		'meta_value'     => 1,
		'no_found_rows'  => true,
	)
);
$fd_latest = get_posts( array( 'post_type' => 'post', 'posts_per_page' => 6, 'no_found_rows' => true ) );
$fd_pop_ids = function_exists( 'fdc_option' ) ? array_filter( array_map( 'absint', explode( ',', fdc_option( 'popular_ids', '' ) ) ) ) : array();
$fd_popular = $fd_pop_ids ? get_posts( array( 'post_type' => array( 'post', 'benh_ly' ), 'post__in' => $fd_pop_ids, 'orderby' => 'post__in', 'posts_per_page' => 6, 'no_found_rows' => true ) ) : array();
$fd_series  = get_terms( array( 'taxonomy' => 'chuyen_de', 'hide_empty' => true ) );
$fd_series  = is_wp_error( $fd_series ) ? array() : $fd_series;

$fd_team = null;
$fd_uid  = function_exists( 'fdc_option' ) ? (int) fdc_option( 'default_reviewer', 0 ) : 0;
if ( ! $fd_uid ) {
	$fd_admins = get_users( array( 'role__in' => array( 'administrator', 'editor' ), 'number' => 1, 'orderby' => 'ID' ) );
	$fd_uid    = $fd_admins ? $fd_admins[0]->ID : 0;
}
if ( $fd_uid && function_exists( 'fdc_person' ) ) {
	$fd_team = fdc_person( $fd_uid );
}
?>
<?php
/* Plugin "Bản đồ sức khỏe" (fd-bodymap) có thể thay khối hero bằng bản đồ tương tác. */
if ( apply_filters( 'fd_front_hero_on', false ) ) :
	do_action( 'fd_front_hero' );
else :
	?>
<section class="hero" aria-labelledby="hero-title"><div class="wrap"><div class="inner">
	<span class="eyebrow">Family Doctor · bacsi115.com</span>
	<h1 id="hero-title">Hiểu đúng bệnh. Chăm sóc đúng cách.</h1>
	<p class="sub">Kiến thức y khoa tiếng Việt dễ hiểu cho người bệnh và gia đình. Mỗi bài có tác giả và tài liệu tham khảo rõ ràng.</p>
	<?php get_search_form(); ?>
	<div class="quick"><span>Hay tìm:</span>
		<?php foreach ( array( 'Trào ngược dạ dày', 'Bệnh trĩ', 'Rò hậu môn', 'Tăng huyết áp' ) as $fd_q ) : ?>
			<a class="chip" href="<?php echo esc_url( add_query_arg( 's', rawurlencode( $fd_q ), home_url( '/' ) ) ); ?>"><?php echo esc_html( $fd_q ); ?></a>
		<?php endforeach; ?>
	</div>
</div></div></section>
<?php endif; ?>

<section class="sec" aria-labelledby="h-ck"><div class="wrap">
	<div class="section-head"><div><span class="kicker">Chuyên khoa</span><h2 id="h-ck">Tra cứu theo chuyên khoa</h2></div></div>
	<div class="cat-grid">
	<?php
	foreach ( $fd_order as $fd_slug ) :
		if ( empty( $fd_by[ $fd_slug ] ) ) {
			continue;
		}
		$fd_c  = $fd_by[ $fd_slug ];
		$fd_n  = (int) $fd_c->count;
		?>
		<?php if ( $fd_n > 0 ) : ?>
			<a class="cat-card" href="<?php echo esc_url( get_category_link( $fd_c ) ); ?>"><span class="ib"><?php echo fd_icon( fd_cat_icon( $fd_slug ) ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b><?php echo esc_html( $fd_c->name ); ?></b><small><?php echo esc_html( $fd_n ); ?> bài</small></a>
		<?php else : ?>
			<div class="cat-card off"><span class="ib"><?php echo fd_icon( fd_cat_icon( $fd_slug ) ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b><?php echo esc_html( $fd_c->name ); ?></b><small>Đang biên soạn</small></div>
		<?php endif; ?>
	<?php endforeach; ?>
	</div>
</div></section>

<?php if ( $fd_featured ) : ?>
<section class="sec soft" aria-labelledby="h-bl"><div class="wrap">
	<div class="section-head"><div><span class="kicker">Bệnh lý nổi bật</span><h2 id="h-bl">Bệnh lý được quan tâm</h2></div>
		<a class="link-more" href="<?php echo esc_url( get_post_type_archive_link( 'benh_ly' ) ); ?>">Tra cứu bệnh lý <?php echo fd_icon( 'arrow-right' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a></div>
	<div class="cond-grid">
	<?php foreach ( $fd_featured as $fd_p ) : ?>
		<a class="cond-card" href="<?php echo esc_url( get_permalink( $fd_p ) ); ?>">
			<span class="thumb"><?php echo fd_thumb_html( $fd_p->ID, 'thumbnail' ) ?: fd_icon( 'stethoscope', 'lg' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
			<span><b><?php echo esc_html( get_the_title( $fd_p ) ); ?></b><?php if ( has_excerpt( $fd_p ) ) : ?><span class="d"><?php echo esc_html( wp_trim_words( get_the_excerpt( $fd_p ), 16, '…' ) ); ?></span><?php endif; ?></span>
		</a>
	<?php endforeach; ?>
	</div>
</div></section>
<?php endif; ?>

<?php if ( $fd_latest ) : ?>
<section class="sec" aria-labelledby="h-moi"><div class="wrap">
	<div class="section-head"><div><span class="kicker">Mới cập nhật</span><h2 id="h-moi">Bài viết mới nhất</h2></div>
		<a class="link-more" href="<?php echo esc_url( home_url( '/kien-thuc-y-khoa/' ) ); ?>">Tất cả bài viết <?php echo fd_icon( 'arrow-right' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a></div>
	<div class="art-grid"><?php foreach ( $fd_latest as $fd_p ) { echo fd_card( $fd_p ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
</div></section>
<?php endif; ?>

<?php if ( $fd_popular ) : ?>
<section class="sec soft" aria-labelledby="h-pop"><div class="wrap">
	<div class="section-head"><div><span class="kicker">Đọc nhiều</span><h2 id="h-pop">Bài viết được đọc nhiều</h2></div></div>
	<div class="art-grid"><?php foreach ( $fd_popular as $fd_p ) { echo fd_card( $fd_p ); } // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
</div></section>
<?php endif; ?>

<?php if ( $fd_series ) : ?>
<section class="sec<?php echo $fd_popular ? '' : ' soft'; ?>" aria-labelledby="h-cd"><div class="wrap">
	<div class="section-head"><div><span class="kicker">Chuyên đề</span><h2 id="h-cd">Chuyên đề nổi bật</h2></div></div>
	<div class="topic-grid">
	<?php
	foreach ( $fd_series as $fd_t ) :
		$fd_ps = get_posts(
			array(
				'post_type'      => 'post',
				'posts_per_page' => 4,
				'tax_query'      => array( array( 'taxonomy' => 'chuyen_de', 'field' => 'term_id', 'terms' => $fd_t->term_id ) ),
				'meta_key'       => 'fdc_series_order',
				'orderby'        => array( 'meta_value_num' => 'ASC', 'date' => 'ASC' ),
				'no_found_rows'  => true,
			)
		);
		?>
		<a class="topic-card" href="<?php echo esc_url( get_term_link( $fd_t ) ); ?>">
			<span class="k">Chuyên đề · <?php echo esc_html( $fd_t->count ); ?> bài</span>
			<b><?php echo esc_html( $fd_t->name ); ?></b>
			<?php if ( $fd_t->description ) : ?><p><?php echo esc_html( $fd_t->description ); ?></p><?php endif; ?>
			<ol><?php foreach ( $fd_ps as $fd_p ) : ?><li><?php echo esc_html( get_the_title( $fd_p ) ); ?></li><?php endforeach; ?></ol>
			<em>Đọc chuyên đề →</em>
		</a>
	<?php endforeach; ?>
	</div>
</div></section>
<?php endif; ?>

<section class="sec<?php echo ( $fd_series && ! $fd_popular ) ? '' : ' soft'; ?>" aria-labelledby="h-cc"><div class="wrap">
	<div class="section-head"><div><span class="kicker">Công cụ sức khỏe</span><h2 id="h-cc">Theo dõi sức khỏe tại nhà</h2></div></div>
	<div class="tool-grid">
		<?php
		$fd_tools = array(
			array( 'gauge', 'Tính chỉ số BMI', 'Theo ngưỡng dành cho người châu Á.', '#bmi' ),
			array( 'activity', 'Đọc chỉ số huyết áp', 'Hiểu kết quả đo huyết áp.', '#huyet-ap' ),
		);
		foreach ( $fd_tools as $fd_t ) :
			?>
			<a class="tool-card" href="<?php echo esc_url( home_url( '/cong-cu-suc-khoe/' ) . $fd_t[3] ); ?>"><span class="ib"><?php echo fd_icon( $fd_t[0] ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b><?php echo esc_html( $fd_t[1] ); ?></b><span><?php echo esc_html( $fd_t[2] ); ?></span><em>Dùng công cụ →</em></a>
		<?php endforeach; ?>
	</div>
</div></section>

<?php if ( $fd_team ) : ?>
<section class="sec" aria-labelledby="h-bs"><div class="wrap">
	<div class="section-head"><div><span class="kicker">Đội ngũ chuyên môn</span><h2 id="h-bs">Tác giả và duyệt chuyên môn</h2></div></div>
	<div class="team-card"><span class="avatar"><?php echo fd_icon( 'user', 'lg' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
		<div>
			<h3><?php echo esc_html( $fd_team['name'] ); ?></h3>
			<?php if ( fdc_person_affiliation( $fd_team ) ) : ?><p class="muted"><?php echo esc_html( fdc_person_affiliation( $fd_team ) ); ?></p><?php endif; ?>
			<span class="role">Tác giả</span><?php if ( function_exists( 'fdc_option' ) && (int) fdc_option( 'default_reviewer', 0 ) === $fd_team['id'] ) : ?><span class="role">Duyệt chuyên môn</span><?php endif; ?>
			<p style="margin-top:12px"><a class="btn ghost sm" href="<?php echo esc_url( $fd_team['url'] ); ?>">Xem các bài viết</a></p>
		</div></div>
</div></section>
<?php endif; ?>
<?php get_footer(); ?>
