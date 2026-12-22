<?php
/**
 * Phần dành cho trang "Sức khỏe gia đình" và phần mô tả trang.
 *
 * - Nhóm bài đã đăng theo nhu cầu của gia đình (bệnh mạn tính, phòng bệnh, đau nhức, ăn uống).
 *   Chỉ dùng bài đã đăng thật; bài chưa đăng thì không hiện, nhóm không có bài thì ẩn.
 *   Không gắn thêm chuyên mục cho bài, vì đường dẫn bài lấy theo chuyên mục (đổi chuyên mục là đổi URL).
 * - Mô tả mặc định cho Google ở các trang chưa có mô tả. Mô tả nhập tay trong Rank Math luôn được ưu tiên.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

const FDC_FAMILY_CAT = 'suc-khoe-gia-dinh';

/** Tên thường gọi giúp người đọc nhận ra bệnh của mình; đường dẫn là slug bài đã có. */
function fdc_family_config() {
	return array(
		'benh-man-tinh'      => array(
			'title' => 'Bệnh mạn tính cần theo dõi lâu dài',
			'desc'  => 'Hiểu chỉ số, uống thuốc đều và biết khi nào cần tái khám.',
			'posts' => array(
				'tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi' => 'Tăng huyết áp (cao huyết áp)',
				'dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri' => 'Đái tháo đường type 2 (tiểu đường)',
				'roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri' => 'Rối loạn mỡ máu (mỡ máu cao)',
				'gut-con-cap-ha-acid-uric-dieu-tri-lau-dai' => 'Bệnh gút (thống phong)',
				'benh-than-man-sang-loc-egfr-acr-bao-ve-than' => 'Bệnh thận mạn',
				'hen-phe-quan-nguoi-lon-chan-doan-dieu-tri' => 'Hen phế quản (hen suyễn)',
				'benh-tuyen-giap-suy-giap-cuong-giap-xet-nghiem-tsh' => 'Bệnh tuyến giáp',
			),
		),
		'phong-benh'         => array(
			'title' => 'Phòng bệnh và nhận biết sớm',
			'desc'  => 'Những bệnh cả nhà nên biết cách phòng và nhận ra từ đầu.',
			'posts' => array(
				'dot-quy-dau-hieu-be-fast-cap-cuu-phong-ngua' => 'Đột quỵ (tai biến mạch máu não)',
				'cum-mua-trieu-chung-dieu-tri-phong-ngua' => 'Cúm mùa',
				'viem-phoi-mac-phai-cong-dong-trieu-chung-dieu-tri' => 'Viêm phổi',
			),
		),
		'dau-nhuc'           => array(
			'title' => 'Đau lưng, đau khớp',
			'desc'  => 'Tự chăm sóc đúng cách và biết lúc nào cần đi khám.',
			'posts' => array(
				'dau-that-lung-thoat-vi-dia-dem-khi-nao-can-chup-dieu-tri' => 'Đau thắt lưng, thoát vị đĩa đệm',
				'thoai-hoa-khop-goi-nguyen-nhan-trieu-chung-chan-doan-dieu-tri' => 'Thoái hóa khớp gối',
				'viem-quanh-khop-vai-nguyen-nhan-trieu-chung-chan-doan-dieu-tri' => 'Viêm quanh khớp vai (đau vai)',
			),
		),
		'an-uong-sinh-hoat'  => array(
			'title' => 'Ăn uống và sinh hoạt',
			'desc'  => 'Những thay đổi nhỏ trong bữa ăn và nếp sống giúp đỡ triệu chứng.',
			'posts' => array(
				'trao-nguoc-da-day-nen-an-gi-kieng-gi' => 'Trào ngược dạ dày: ăn gì, kiêng gì',
				'dieu-tri-benh-tri-tai-nha-an-uong-sinh-hoat-thuoc' => 'Bệnh trĩ: ăn uống và chăm sóc tại nhà',
			),
		),
	);
}

/** Bài đã đăng theo danh sách slug, giữ đúng thứ tự. @return array<string,WP_Post> */
function fdc_posts_by_slugs( $slugs ) {
	if ( ! $slugs ) {
		return array();
	}
	$found = array();
	foreach ( get_posts( array( 'post_name__in' => $slugs, 'post_type' => array( 'post', 'benh_ly' ), 'post_status' => 'publish', 'posts_per_page' => count( $slugs ), 'no_found_rows' => true ) ) as $p ) {
		$found[ $p->post_name ] = $p;
	}
	$out = array();
	foreach ( $slugs as $s ) {
		if ( isset( $found[ $s ] ) ) {
			$out[ $s ] = $found[ $s ];
		}
	}
	return $out;
}

/**
 * Các nhóm bài của gia đình, đã bỏ bài chưa đăng và nhóm trống.
 *
 * @return array<string,array{title:string,desc:string,url:string,items:array<int,array{label:string,post:WP_Post}>}>
 */
function fdc_family_groups() {
	static $groups = null;
	if ( null !== $groups ) {
		return $groups;
	}
	$cfg  = apply_filters( 'fdc_family_config', fdc_family_config() );
	$all  = array();
	foreach ( $cfg as $g ) {
		$all = array_merge( $all, array_keys( $g['posts'] ) );
	}
	$posts  = fdc_posts_by_slugs( array_values( array_unique( $all ) ) );
	$cat    = get_category_by_slug( FDC_FAMILY_CAT );
	$base   = $cat ? get_category_link( $cat ) : '';
	$groups = array();
	foreach ( $cfg as $id => $g ) {
		$items = array();
		foreach ( $g['posts'] as $slug => $label ) {
			if ( isset( $posts[ $slug ] ) ) {
				$items[] = array( 'label' => $label, 'post' => $posts[ $slug ] );
			}
		}
		if ( $items ) {
			$groups[ $id ] = array( 'title' => $g['title'], 'desc' => $g['desc'], 'url' => $base ? $base . '#' . $id : '', 'items' => $items );
		}
	}
	return $groups;
}

/** Bài ở khối "Bệnh lý được quan tâm" trên trang chủ: các bệnh gia đình hay gặp, thiếu thì lấy bài đánh dấu Nổi bật. */
function fdc_home_topics( $limit = 6 ) {
	$slugs = apply_filters(
		'fdc_home_topic_slugs',
		array(
			'tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi',
			'dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri',
			'roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri',
			'gut-con-cap-ha-acid-uric-dieu-tri-lau-dai',
			'gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day',
			'cum-mua-trieu-chung-dieu-tri-phong-ngua',
		)
	);
	$posts = array_slice( array_values( fdc_posts_by_slugs( $slugs ) ), 0, $limit );
	if ( count( $posts ) < $limit ) {
		$more  = get_posts( array( 'post_type' => array( 'benh_ly', 'post' ), 'posts_per_page' => $limit - count( $posts ), 'post__not_in' => wp_list_pluck( $posts, 'ID' ), 'meta_key' => 'fdc_featured', 'meta_value' => 1, 'no_found_rows' => true ) ); // phpcs:ignore WordPress.DB.SlowDBQuery
		$posts = array_merge( $posts, $more );
	}
	return $posts;
}

/* ───────────── Mô tả trang ───────────── */

/** Giới thiệu ngắn của chuyên mục, dùng khi ô "Mô tả" của chuyên mục còn trống. */
function fdc_term_intro( $term ) {
	if ( ! $term instanceof WP_Term ) {
		return '';
	}
	$own = trim( wp_strip_all_tags( (string) $term->description ) );
	if ( '' !== $own ) {
		return $own;
	}
	$map = array(
		'kien-thuc-tieu-hoa' => 'Trào ngược dạ dày, bệnh trĩ, rò hậu môn và các bệnh tiêu hóa thường gặp: dấu hiệu, cách chăm sóc tại nhà, điều trị và khi nào cần đi khám.',
		'gan-mat-tuy'        => 'Sỏi túi mật và các bệnh gan, mật, tụy: dấu hiệu nhận biết, khi nào chỉ cần theo dõi, khi nào cần điều trị và lúc nào phải đi khám ngay.',
		'tim-mach'           => 'Tăng huyết áp (cao huyết áp), rối loạn mỡ máu: cách đo và đọc chỉ số tại nhà, mục tiêu điều trị, uống thuốc đúng cách và khi nào cần đi khám.',
		'noi-tiet'           => 'Đái tháo đường (tiểu đường), bệnh tuyến giáp: dấu hiệu, cách đọc kết quả xét nghiệm, điều trị, ăn uống và lịch theo dõi tại nhà.',
		'than-tiet-nieu'     => 'Bệnh thận mạn và các bệnh đường tiết niệu: ai nên đi kiểm tra, cách đọc kết quả xét nghiệm, bảo vệ thận tại nhà và khi nào cần đi khám.',
		'ho-hap'             => 'Cúm mùa, viêm phổi, hen phế quản (hen suyễn): dấu hiệu nhận biết, cách chăm sóc tại nhà, phòng ngừa và dấu hiệu nặng cần đi khám ngay.',
		'than-kinh'          => 'Đột quỵ (tai biến mạch máu não) và các bệnh thần kinh: nhận biết sớm, việc cần làm ngay, cách phòng ngừa và chăm sóc người bệnh.',
		'co-xuong-khop'      => 'Đau thắt lưng, thoát vị đĩa đệm, thoái hóa khớp gối, đau vai và bệnh gút: tự chăm sóc đúng cách, điều trị và khi nào cần đi khám.',
		FDC_FAMILY_CAT       => 'Cẩm nang sức khỏe cho cả nhà: theo dõi bệnh mạn tính, phòng bệnh, đau lưng đau khớp, ăn uống và những dấu hiệu cần gọi 115.',
		'gerd'               => 'Loạt bài về trào ngược dạ dày thực quản: nhận biết, ăn uống, dùng thuốc đúng cách, vì sao uống thuốc không khỏi và khi nào cần phẫu thuật.',
		'hau-mon-truc-trang' => 'Loạt bài về bệnh trĩ và rò hậu môn: dấu hiệu, phân biệt trĩ nội và trĩ ngoại, chăm sóc tại nhà, thủ thuật, phẫu thuật và khi nào cần khám.',
	);
	return $map[ $term->slug ] ?? '';
}

/** Mô tả mặc định của trang đang xem; chuỗi rỗng nếu không có. */
function fdc_default_description() {
	if ( is_front_page() ) {
		return 'Kiến thức y học gia đình dễ hiểu cho người bệnh và người nhà: bệnh thường gặp, bệnh mạn tính, tra cứu triệu chứng và dấu hiệu cần đi khám ngay.';
	}
	if ( is_post_type_archive( 'benh_ly' ) ) {
		return 'Danh sách bệnh thường gặp theo chuyên khoa: tim mạch, nội tiết, hô hấp, tiêu hóa, cơ xương khớp, thận. Mỗi bài nêu dấu hiệu, cách chăm sóc, khi nào đi khám.';
	}
	if ( is_category() || is_tax( 'chuyen_de' ) ) {
		return fdc_term_intro( get_queried_object() );
	}
	if ( is_page() ) {
		$map = array(
			'trieu-chung'       => 'Chọn triệu chứng đang gặp như sốt, ho, đau bụng, đau ngực, đau đầu để xem bệnh cảnh thường gặp, mức độ cần đi khám và dấu hiệu nguy hiểm.',
			'kien-thuc-y-khoa'  => 'Toàn bộ bài viết sức khỏe của Family Doctor theo chuyên khoa và chuyên đề, có tóm tắt nhanh, tài liệu tham khảo và lời khuyên khi nào cần đi khám.',
			'cong-cu-suc-khoe'  => 'Tính chỉ số BMI theo ngưỡng người châu Á và đọc chỉ số huyết áp ngay trên trình duyệt. Số bạn nhập không được lưu hay gửi đi đâu.',
		);
		return $map[ get_post_field( 'post_name', get_queried_object_id() ) ] ?? '';
	}
	return '';
}

add_filter( 'rank_math/frontend/description', 'fdc_fill_description', 20 );
function fdc_fill_description( $desc ) {
	$desc = trim( (string) $desc );
	// Chỉ điền khi trống, hoặc khi đang dùng câu mặc định quá ngắn (khẩu hiệu ở trang chủ, tên loại nội dung ở Tra cứu bệnh lý).
	$short = ( is_front_page() || is_post_type_archive( 'benh_ly' ) ) && mb_strlen( $desc ) < 50;
	if ( '' === $desc || $short ) {
		$fill = fdc_default_description();
		return $fill ? $fill : $desc;
	}
	return $desc;
}

/* ───────────── Trang Sức khỏe gia đình: cho Google lập chỉ mục khi đã có nội dung ───────────── */
function fdc_is_family_hub() {
	return is_category( FDC_FAMILY_CAT ) && fdc_family_groups();
}
add_filter(
	'rank_math/frontend/robots',
	static function ( $robots ) {
		if ( is_array( $robots ) && fdc_is_family_hub() && ! is_paged() ) {
			$robots['index']  = 'index';
			$robots['follow'] = 'follow';
		}
		return $robots;
	},
	20
);

/* ───────────── Dữ liệu tổ chức của Rank Math ─────────────
 * Cài đặt hiện tại khai báo địa chỉ của tổ chức là tệp logo và ảnh chính của bài bằng đường dẫn tương đối.
 */
add_filter( 'rank_math/json_ld', 'fdc_fix_rank_math_schema', 100 );
function fdc_fix_rank_math_schema( $data ) {
	if ( ! is_array( $data ) ) {
		return $data;
	}
	array_walk_recursive(
		$data,
		static function ( &$v, $k ) {
			if ( ( 'url' === $k || '@id' === $k ) && is_string( $v ) && preg_match( '#^/(?!/)#', $v ) ) {
				$v = home_url( $v );
			}
		}
	);
	if ( isset( $data['publisher']['url'] ) && preg_match( '/\.(png|jpe?g|webp|svg|gif)$/i', (string) $data['publisher']['url'] ) ) {
		$data['publisher']['url'] = home_url( '/' );
	}
	return $data;
}

/* ───────────── Liên kết "Bài 2", "Bài 4" trong loạt bài ─────────────
 * Người đọc vào từ Google không biết "Bài 4" là bài nào: thay chữ hiển thị bằng tên bài được liên kết.
 * Chỉ đổi khi hiển thị, không sửa nội dung đã lưu.
 */
add_filter( 'the_content', 'fdc_name_series_links', 20 );
function fdc_name_series_links( $html ) {
	if ( ! is_singular( 'post' ) || false === strpos( $html, '>Bài ' ) ) {
		return $html;
	}
	$short = array(
		'dau-hieu-benh-tri-di-ngoai-ra-mau'                    => 'Dấu hiệu bệnh trĩ và đi ngoài ra máu',
		'phan-biet-tri-noi-tri-ngoai-tri-hon-hop'              => 'Phân biệt trĩ nội, trĩ ngoại',
		'phan-do-tri-goligher-chan-doan-benh-tri'              => 'Phân độ trĩ Goligher',
		'dieu-tri-benh-tri-tai-nha-an-uong-sinh-hoat-thuoc'    => 'Điều trị bệnh trĩ tại nhà',
		'phuong-phap-dieu-tri-benh-tri-longo-laser-phau-thuat' => 'Thủ thuật, Longo, laser và phẫu thuật trĩ',
	);
	return preg_replace_callback(
		'#(<a\s[^>]*href=["\']([^"\']+)["\'][^>]*>)\s*Bài \d+(?::\s*([^<]+))?</a>#u',
		static function ( $m ) use ( $short ) {
			$slug = basename( (string) wp_parse_url( $m[2], PHP_URL_PATH ) );
			$name = isset( $m[3] ) ? trim( $m[3] ) : '';
			if ( '' !== $name ) {
				$name = mb_strtoupper( mb_substr( $name, 0, 1 ) ) . mb_substr( $name, 1 );
			} elseif ( isset( $short[ $slug ] ) ) {
				$name = $short[ $slug ];
			} else {
				$p    = fdc_posts_by_slugs( array( $slug ) );
				$name = $p ? get_the_title( reset( $p ) ) : '';
			}
			return $name ? $m[1] . 'bài “' . esc_html( $name ) . '”</a>' : $m[0];
		},
		$html
	) ?? $html;
}
