<?php
/**
 * Plugin Name:       Family Doctor – Bản đồ sức khỏe
 * Description:       Bản đồ sức khỏe tương tác trên trang chủ (8 nhóm chuyên đề), trang "Dấu hiệu nguy hiểm – khi nào gọi 115" và công cụ "Tra cứu theo triệu chứng".
 * Version:           1.1.0
 * Requires at least: 6.3
 * Requires PHP:      7.4
 * Author:            Family Doctor – bacsi115.com
 * License:           GPL-2.0-or-later
 * Text Domain:       fd-bodymap
 */
defined( 'ABSPATH' ) || exit;

define( 'FDBM_VER', '1.1.0' );
define( 'FDBM_DIR', plugin_dir_path( __FILE__ ) );
define( 'FDBM_URL', plugin_dir_url( __FILE__ ) );

require_once FDBM_DIR . 'includes/groups.php';
require_once FDBM_DIR . 'includes/render.php';
require_once FDBM_DIR . 'includes/symptoms.php';
require_once FDBM_DIR . 'includes/danger-content.php';
require_once FDBM_DIR . 'includes/pages.php';
require_once FDBM_DIR . 'includes/admin.php';

register_activation_hook( __FILE__, 'fdbm_activate' );

/**
 * Ai được thấy bản đồ trên trang chủ.
 * 'preview' (mặc định): chỉ quản trị viên đang đăng nhập; 'on': mọi người; 'off': tắt.
 */
function fdbm_mode() {
	$m = get_option( 'fdbm_home_mode', 'preview' );
	return in_array( $m, array( 'off', 'preview', 'on' ), true ) ? $m : 'preview';
}
function fdbm_visible_on_home() {
	$m = fdbm_mode();
	if ( 'on' === $m ) {
		return true;
	}
	return 'preview' === $m && current_user_can( 'manage_options' );
}

/* Theme familydoctor ≥ 1.1.0 hỏi bộ lọc này để thay khối hero bằng bản đồ. */
add_filter( 'fd_front_hero_on', 'fdbm_visible_on_home' );
add_action( 'fd_front_hero', 'fdbm_print_map' );
function fdbm_print_map() {
	echo fdbm_render_map(); // phpcs:ignore WordPress.Security.EscapeOutput -- đã escape bên trong.
}

/* Mã ngắn để đặt ở trang khác nếu cần. */
add_shortcode( 'fd_ban_do_suc_khoe', 'fdbm_render_map' );
add_shortcode( 'fd_tra_cuu_trieu_chung', 'fdbm_render_symptoms' );

add_action( 'wp_enqueue_scripts', 'fdbm_assets' );
function fdbm_assets() {
	wp_register_style( 'fdbm', FDBM_URL . 'assets/css/bodymap.css', array(), FDBM_VER );
	wp_register_script( 'fdbm', FDBM_URL . 'assets/js/bodymap.js', array(), FDBM_VER, true );
	wp_register_style( 'fdbm-tool', FDBM_URL . 'assets/css/tool.css', array(), FDBM_VER );
	wp_register_script( 'fdbm-tool', FDBM_URL . 'assets/js/tool.js', array(), FDBM_VER, true );

	$post = is_singular() ? get_post() : null;
	$content = $post ? $post->post_content : '';
	if ( ( is_front_page() && fdbm_visible_on_home() ) || has_shortcode( $content, 'fd_ban_do_suc_khoe' ) ) {
		wp_enqueue_style( 'fdbm' );
		wp_enqueue_script( 'fdbm' );
	}
	if ( has_shortcode( $content, 'fd_tra_cuu_trieu_chung' ) || ( $post && false !== strpos( $content, 'class="fd-dh"' ) ) ) {
		wp_enqueue_style( 'fdbm-tool' );
	}
	if ( has_shortcode( $content, 'fd_tra_cuu_trieu_chung' ) ) {
		wp_enqueue_script( 'fdbm-tool' );
	}
}

/* Xóa bộ nhớ đệm dữ liệu bản đồ khi bài viết thay đổi. */
add_action( 'save_post', 'fdbm_flush' );
add_action( 'deleted_post', 'fdbm_flush' );
add_action( 'edited_term', 'fdbm_flush' );
function fdbm_flush() {
	delete_transient( 'fdbm_data_' . FDBM_VER );
}
