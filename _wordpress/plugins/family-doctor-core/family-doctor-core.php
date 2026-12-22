<?php
/**
 * Plugin Name:       Family Doctor Core
 * Description:       Mô hình nội dung y khoa cho bacsi115.com: loại nội dung Bệnh lý, chuyên đề, triệu chứng, tác giả và người duyệt chuyên môn, dữ liệu có cấu trúc, GA4 và thiết lập ban đầu.
 * Version:           1.1.0
 * Requires at least: 6.4
 * Requires PHP:      8.1
 * Author:            Family Doctor
 * License:           GPL-2.0-or-later
 * Text Domain:       family-doctor-core
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'FDC_VERSION', '1.1.0' );
// Mốc của các bước thiết lập chạy một lần (includes/setup.php). Giữ nguyên khi chỉ sửa lỗi,
// để cập nhật plugin không chạy lại thiết lập trên web thật.
define( 'FDC_SETUP_VERSION', '1.0.0' );
define( 'FDC_DIR', plugin_dir_path( __FILE__ ) );

require_once FDC_DIR . 'includes/content-model.php';
require_once FDC_DIR . 'includes/helpers.php';
require_once FDC_DIR . 'includes/family.php';
require_once FDC_DIR . 'includes/admin.php';
require_once FDC_DIR . 'includes/frontend.php';
require_once FDC_DIR . 'includes/setup.php';
require_once FDC_DIR . 'includes/importer.php';

register_activation_hook( __FILE__, 'fdc_activate' );
register_deactivation_hook( __FILE__, 'flush_rewrite_rules' );
