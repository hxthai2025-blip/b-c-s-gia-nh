<?php
/* Địa chỉ site theo tên miền đang truy cập (bacsi115.com dùng chung thư mục với staging). Xóa tệp này để quay lui. */
function fd_host() {
	return isset( $_SERVER['HTTP_HOST'] ) ? strtolower( preg_replace( '/:\d+$/', '', $_SERVER['HTTP_HOST'] ) ) : '';
}
function fd_is_prod() {
	return in_array( fd_host(), array( 'bacsi115.com', 'www.bacsi115.com' ), true );
}
function fd_fix_url( $v ) {
	return is_string( $v ) ? str_replace( 'https://staging.bacsi115.com', 'https://bacsi115.com', $v ) : $v;
}
add_filter( 'pre_option_home', function () { return fd_is_prod() ? 'https://bacsi115.com' : false; } );
add_filter( 'pre_option_siteurl', function () { return fd_is_prod() ? 'https://bacsi115.com' : false; } );
if ( fd_is_prod() ) {
	foreach ( array( 'content_url', 'plugins_url', 'theme_root_uri', 'template_directory_uri', 'stylesheet_directory_uri', 'wp_get_attachment_url', 'wp_get_attachment_image_src_url' ) as $f ) {
		add_filter( $f, 'fd_fix_url', 99 );
	}
	add_filter( 'upload_dir', function ( $d ) {
		$d['url'] = fd_fix_url( $d['url'] );
		$d['baseurl'] = fd_fix_url( $d['baseurl'] );
		return $d;
	} );
}
// Bản thử luôn ẩn khỏi công cụ tìm kiếm, tránh trùng nội dung với trang chính thức.
add_action( 'send_headers', function () {
	if ( ! fd_is_prod() ) {
		header( 'X-Robots-Tag: noindex, nofollow' );
	}
} );
// Dữ liệu có cấu trúc của Rank Math: đổi địa chỉ staging còn sót trong cài đặt thành bacsi115.com.
if ( fd_is_prod() ) {
	add_filter( 'rank_math/json_ld', function ( $data ) {
		return json_decode( str_replace( 'https:\/\/staging.bacsi115.com', 'https:\/\/bacsi115.com', wp_json_encode( $data ) ), true );
	}, 99 );
}
