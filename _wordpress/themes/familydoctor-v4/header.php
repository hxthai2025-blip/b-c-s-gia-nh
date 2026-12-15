<?php
/**
 * Đầu trang. Trang chủ dùng bản tối có nút "Cấp cứu 115"; các trang khác giữ nguyên như theme gốc.
 */
$fd4_home = is_front_page();
?>
<!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="skip-link" href="#main">Bỏ qua, đến nội dung chính</a>
<?php if ( ! $fd4_home ) : ?>
<div class="topbar"><div class="wrap">
	<span class="em"><b>115</b>Cấp cứu ngay nếu khó thở, đau ngực, yếu liệt hoặc lơ mơ</span>
	<span>Hỏi bác sĩ qua Zalo: <a href="<?php echo esc_url( fd_zalo_url() ); ?>" rel="noopener"><?php echo esc_html( fd_zalo_display() ); ?></a></span>
</div></div>
<?php endif; ?>
<header class="site-header<?php echo $fd4_home ? ' fd4-dark' : ''; ?>"><div class="wrap">
	<a class="logo" href="<?php echo esc_url( home_url( '/' ) ); ?>" aria-label="<?php bloginfo( 'name' ); ?>, về trang chủ">
		<img src="<?php echo esc_url( get_template_directory_uri() . ( $fd4_home ? '/assets/logo-reversed.svg' : '/assets/logo.svg' ) ); ?>" width="36" height="36" alt=""><span>Family Doctor</span>
	</a>
	<nav class="main-nav" id="mainNav" aria-label="Điều hướng chính">
		<ul>
			<?php foreach ( fd_nav_items() as $it ) : ?>
				<li<?php echo $it[2] ? ' class="current"' : ''; ?>><a href="<?php echo esc_url( $it[1] ); ?>"<?php echo $it[2] ? ' aria-current="page"' : ''; ?>><?php echo esc_html( $it[0] ); ?></a></li>
			<?php endforeach; ?>
		</ul>
	</nav>
	<div class="hd-actions">
		<?php if ( $fd4_home ) : ?><a class="fd4-call" href="tel:115"><span class="w">Cấp cứu </span>115</a><?php endif; ?>
		<button class="icon-btn" id="searchBtn" type="button" aria-expanded="false" aria-controls="siteSearch" aria-label="Tìm kiếm"><?php echo fd_icon( 'search' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button>
		<?php if ( ! $fd4_home ) : ?>
		<a class="btn sm hd-cta" href="<?php echo esc_url( fd_zalo_url() ); ?>" rel="noopener"><?php echo fd_icon( 'message' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> Hỏi bác sĩ</a>
		<?php endif; ?>
		<button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="mainNav"><?php echo fd_icon( 'menu' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> Menu</button>
	</div>
</div>
<div class="search-panel" id="siteSearch" hidden><div class="wrap">
	<?php get_search_form(); ?>
</div></div>
</header>
<main id="main">
