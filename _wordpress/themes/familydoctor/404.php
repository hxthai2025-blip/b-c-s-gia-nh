<?php get_header(); ?>
<div class="page-404"><div class="wrap">
	<div class="code">404</div>
	<h1 style="margin:12px 0">Không tìm thấy trang</h1>
	<p class="muted" style="max-width:52ch;margin:0 auto 20px">Trang bạn tìm có thể đã được đổi địa chỉ hoặc không còn tồn tại. Hãy thử tìm kiếm hoặc quay về trang chủ.</p>
	<div style="max-width:560px;margin:0 auto 20px"><?php get_search_form(); ?></div>
	<a class="btn" href="<?php echo esc_url( home_url( '/' ) ); ?>">Về trang chủ</a>
	<a class="btn ghost" href="<?php echo esc_url( home_url( '/kien-thuc-y-khoa/' ) ); ?>">Kiến thức y khoa</a>
</div></div>
<?php get_footer(); ?>
