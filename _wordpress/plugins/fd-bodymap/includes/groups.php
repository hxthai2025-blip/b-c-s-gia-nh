<?php
/**
 * Cấu hình 8 nhóm chuyên đề và cách lấy dữ liệu thật từ WordPress.
 * Không có URL nào được viết tay: mọi liên kết đều lấy từ bài, chuyên mục, chuyên đề đã đăng.
 * Bệnh chưa có bài đã đăng thì không hiện. Nhóm chưa có bài thì dẫn tới công cụ Tra cứu theo triệu chứng.
 */
defined( 'ABSPATH' ) || exit;

function fdbm_config() {
	return array(
		'ho-hap'               => array(
			'name'     => 'Hô hấp',
			'icon'     => 'hohap',
			'col'      => 'l',
			'desc'     => 'Cúm, viêm họng, viêm phổi, hen phế quản, viêm mũi dị ứng.',
			'cats'     => array( 'ho-hap' ),
			'dest'     => 'ho-hap',
			'series'   => array(),
			'symptoms' => array( 'ho', 'dau-hong', 'kho-tho' ),
			'diseases' => array( array( 'Cúm mùa', 'cum-mua-trieu-chung-dieu-tri-phong-ngua' ), array( 'Viêm họng', '' ), array( 'Viêm phổi', 'viem-phoi-mac-phai-cong-dong-trieu-chung-dieu-tri' ), array( 'Hen phế quản', 'hen-phe-quan-nguoi-lon-chan-doan-dieu-tri' ), array( 'Viêm mũi dị ứng', '' ) ),
		),
		'tim-mach'             => array(
			'name'     => 'Tim mạch',
			'icon'     => 'timmach',
			'col'      => 'l',
			'desc'     => 'Tăng huyết áp, bệnh mạch vành, suy tim, rối loạn nhịp.',
			'cats'     => array( 'tim-mach' ),
			'dest'     => 'tim-mach',
			'series'   => array(),
			'symptoms' => array( 'dau-nguc', 'kho-tho' ),
			'diseases' => array( array( 'Tăng huyết áp', 'tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi' ), array( 'Rối loạn mỡ máu', 'roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri' ), array( 'Nguy cơ nhồi máu cơ tim, đột quỵ', 'tinh-nguy-co-tim-mach-cach-giam' ), array( 'Bệnh mạch vành', '' ), array( 'Suy tim', '' ) ),
		),
		'tieu-hoa-gan-mat-tuy' => array(
			'name'     => 'Tiêu hóa – Gan mật tụy',
			'icon'     => 'tieuhoa',
			'col'      => 'l',
			'desc'     => 'Dạ dày, thực quản, đại tràng, hậu môn, gan, mật, tụy.',
			'cats'     => array( 'kien-thuc-tieu-hoa', 'gan-mat-tuy' ),
			'dest'     => 'kien-thuc-tieu-hoa',
			'series'   => array( 'gerd', 'hau-mon-truc-trang', 'ung-thu-dai-trang', 'ung-thu-da-day' ),
			'symptoms' => array( 'dau-bung', 'o-nong', 'tieu-chay', 'di-ngoai-ra-mau' ),
			'diseases' => array(
				array( 'GERD – trào ngược dạ dày thực quản', 'gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day' ),
				array( 'Vi khuẩn HP', 'vi-khuan-hp-ung-thu-da-day-xet-nghiem-diet-tru' ),
				array( 'Viêm teo, chuyển sản ruột ở dạ dày', 'viem-teo-chuyen-san-ruot-loan-san-da-day-bao-lau-noi-soi-lai' ),
				array( 'Ung thư dạ dày', 'ung-thu-da-day-dau-hieu-nguyen-nhan-nguy-co' ),
				array( 'Bệnh trĩ', 'benh-tri-la-gi-nguyen-nhan-trieu-chung-dieu-tri' ),
				array( 'Rò hậu môn (mạch lươn)', 'ro-hau-mon-mach-luon' ),
				array( 'Sỏi túi mật', 'soi-tui-mat-nguyen-nhan-trieu-chung-dieu-tri' ),
				array( 'Polyp đại tràng', 'polyp-dai-trang-loai-nguy-co-sau-cat-bao-lau-noi-soi-lai' ),
				array( 'Ung thư đại tràng', 'ung-thu-dai-trang-dau-hieu-nguyen-nhan-nguy-co' ),
				array( 'Viêm đại tràng', '' ),
			),
		),
		'than-tiet-nieu'       => array(
			'name'     => 'Thận – Tiết niệu',
			'icon'     => 'thantietnieu',
			'col'      => 'l',
			'desc'     => 'Bệnh thận mạn, sỏi thận, nhiễm trùng tiết niệu, tuyến tiền liệt.',
			'cats'     => array( 'than-tiet-nieu' ),
			'dest'     => 'than-tiet-nieu',
			'series'   => array(),
			'symptoms' => array( 'tieu-buot' ),
			'diseases' => array( array( 'Bệnh thận mạn', 'benh-than-man-sang-loc-egfr-acr-bao-ve-than' ), array( 'Sỏi thận', '' ), array( 'Nhiễm trùng đường tiết niệu', '' ), array( 'Phì đại tuyến tiền liệt', '' ) ),
		),
		'than-kinh'            => array(
			'name'     => 'Thần kinh',
			'icon'     => 'thankinh',
			'col'      => 'r',
			'desc'     => 'Đau đầu, chóng mặt, đột quỵ, mất ngủ.',
			'cats'     => array( 'than-kinh' ),
			'dest'     => 'than-kinh',
			'series'   => array(),
			'symptoms' => array( 'dau-dau', 'chong-mat' ),
			'diseases' => array( array( 'Đau đầu do căng thẳng', '' ), array( 'Đột quỵ', 'dot-quy-dau-hieu-be-fast-cap-cuu-phong-ngua' ), array( 'Chóng mặt', '' ) ),
		),
		'noi-tiet-chuyen-hoa'  => array(
			'name'     => 'Nội tiết – Chuyển hóa',
			'icon'     => 'noitiet',
			'col'      => 'r',
			'desc'     => 'Đái tháo đường, rối loạn mỡ máu, tuyến giáp, béo phì.',
			'cats'     => array( 'noi-tiet' ),
			'dest'     => 'noi-tiet',
			'series'   => array(),
			'symptoms' => array(),
			'diseases' => array( array( 'Đái tháo đường type 2', 'dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri' ), array( 'Rối loạn mỡ máu', 'roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri' ), array( 'Bệnh tuyến giáp', 'benh-tuyen-giap-suy-giap-cuong-giap-xet-nghiem-tsh' ) ),
		),
		'co-xuong-khop'        => array(
			'name'     => 'Cơ xương khớp',
			'icon'     => 'xuongkhop',
			'col'      => 'r',
			'desc'     => 'Đau lưng, thoát vị đĩa đệm, thoái hóa khớp, gút.',
			'cats'     => array( 'co-xuong-khop' ),
			'dest'     => 'co-xuong-khop',
			'series'   => array(),
			'symptoms' => array( 'dau-lung', 'dau-khop' ),
			'diseases' => array( array( 'Đau thắt lưng cấp', 'dau-that-lung-thoat-vi-dia-dem-khi-nao-can-chup-dieu-tri' ), array( 'Thoát vị đĩa đệm', 'dau-that-lung-thoat-vi-dia-dem-khi-nao-can-chup-dieu-tri' ), array( 'Thoái hóa khớp gối', 'thoai-hoa-khop-goi-nguyen-nhan-trieu-chung-chan-doan-dieu-tri' ), array( 'Viêm quanh khớp vai', 'viem-quanh-khop-vai-nguyen-nhan-trieu-chung-chan-doan-dieu-tri' ), array( 'Gút (gout)', 'gut-con-cap-ha-acid-uric-dieu-tri-lau-dai' ) ),
		),
		'da-lieu-benh-ly-khac' => array(
			'name'     => 'Da liễu và bệnh lý khác',
			'icon'     => 'dalieu',
			'col'      => 'r',
			'desc'     => 'Bệnh da thường gặp, bệnh truyền nhiễm, mắt, tai mũi họng.',
			'cats'     => array(),
			'dest'     => '',
			'series'   => array(),
			'symptoms' => array( 'phat-ban', 'sot', 'sot-tre-em' ),
			'diseases' => array( array( 'Tay chân miệng', '' ), array( 'Sốt xuất huyết', '' ), array( 'Đau mắt đỏ', '' ), array( 'Mề đay', '' ) ),
		),
	);
}

/** 8 bệnh lý phổ biến ở cột "Tìm nhanh". Mục thứ hai trỏ tới chuyên đề (taxonomy chuyen_de). */
function fdbm_popular_config() {
	return array(
		array( 'Tăng huyết áp', 'post:tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi' ),
		array( 'Đái tháo đường (tiểu đường)', 'post:dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri' ),
		array( 'Rối loạn mỡ máu', 'post:roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri' ),
		array( 'Bệnh gút', 'post:gut-con-cap-ha-acid-uric-dieu-tri-lau-dai' ),
		array( 'Trào ngược dạ dày (GERD)', 'post:gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day' ),
		array( 'Đau lưng, thoát vị đĩa đệm', 'post:dau-that-lung-thoat-vi-dia-dem-khi-nao-can-chup-dieu-tri' ),
		array( 'Cúm mùa', 'post:cum-mua-trieu-chung-dieu-tri-phong-ngua' ),
		array( 'Trĩ và rò hậu môn', 'term:hau-mon-truc-trang' ),
	);
}

/** Tên người bệnh hay dùng, để ô Tìm nhanh tìm ra bài dù gõ tên dân gian. */
function fdbm_aliases() {
	return array(
		'tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi' => 'cao huyết áp, lên máu',
		'dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri'   => 'tiểu đường, đường huyết cao',
		'roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri'        => 'mỡ máu cao, máu nhiễm mỡ, cholesterol cao',
		'gut-con-cap-ha-acid-uric-dieu-tri-lau-dai'           => 'gout, thống phong, acid uric cao',
		'dot-quy-dau-hieu-be-fast-cap-cuu-phong-ngua'         => 'tai biến mạch máu não, liệt nửa người',
		'hen-phe-quan-nguoi-lon-chan-doan-dieu-tri'           => 'hen suyễn, suyễn',
		'gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day'   => 'trào ngược dạ dày, ợ nóng, ợ chua, đau dạ dày',
		'benh-than-man-sang-loc-egfr-acr-bao-ve-than'         => 'suy thận',
		'ro-hau-mon-mach-luon'                                => 'mạch lươn, áp xe hậu môn',
		'viem-quanh-khop-vai-nguyen-nhan-trieu-chung-chan-doan-dieu-tri' => 'đau vai, đông cứng khớp vai',
		'thoai-hoa-khop-goi-nguyen-nhan-trieu-chung-chan-doan-dieu-tri' => 'đau đầu gối, khô khớp',
		'soi-tui-mat-nguyen-nhan-trieu-chung-dieu-tri'        => 'sạn túi mật, sỏi mật',
		'ung-thu-dai-trang-dau-hieu-nguyen-nhan-nguy-co'      => 'ung thư ruột, ung thư đại trực tràng, u đại tràng, K đại tràng',
		'tam-soat-ung-thu-dai-trang-xet-nghiem-phan-noi-soi'  => 'nội soi đại tràng, xét nghiệm máu ẩn trong phân, tầm soát ung thư ruột',
		'polyp-dai-trang-loai-nguy-co-sau-cat-bao-lau-noi-soi-lai' => 'polyp ruột, polyp trực tràng',
		'sau-mo-ung-thu-dai-trang-an-uong-hau-mon-nhan-tao-theo-doi' => 'hậu môn nhân tạo, ăn gì sau mổ ruột',
		'cham-soc-hau-mon-nhan-tao-theo-doi-bien-chung'       => 'hậu môn giả, đại tràng ra da, các loại hậu môn nhân tạo, sắp làm hậu môn nhân tạo',
		'thay-tui-hau-mon-nhan-tao-cham-soc-da'               => 'túi hậu môn, túi phân, túi hậu môn bị rò, rát da quanh hậu môn nhân tạo, đế dán hậu môn nhân tạo',
		'hau-mon-nhan-tao-nen-an-gi-kieng-gi'                 => 'hậu môn giả ăn gì, táo bón hậu môn nhân tạo, nghẹt thức ăn, đầy hơi hậu môn nhân tạo',
		'hoi-trang-ra-da-phong-mat-nuoc-dung-thuoc'           => 'hồi tràng ra da, mở hồi tràng ra da, phân ra nhiều, oresol',
		'bien-chung-hau-mon-nhan-tao-nhan-biet-xu-tri'        => 'sa hậu môn nhân tạo, thoát vị hậu môn nhân tạo, hẹp hậu môn nhân tạo, hậu môn nhân tạo tím đen, chảy máu hậu môn nhân tạo',
		'song-voi-hau-mon-nhan-tao-van-dong-di-lam-tam-ly'    => 'hậu môn nhân tạo đi làm, tập thể dục hậu môn nhân tạo, tắm hậu môn nhân tạo, đai hậu môn nhân tạo',
		'dong-hau-mon-nhan-tao-khi-nao-chuan-bi-sau-dong'     => 'nối lại ruột, đóng hậu môn giả, đi ngoài nhiều lần sau mổ trực tràng',
		'ung-thu-da-day-dau-hieu-nguyen-nhan-nguy-co'         => 'ung thư bao tử, K dạ dày, u dạ dày',
		'vi-khuan-hp-ung-thu-da-day-xet-nghiem-diet-tru'      => 'vi trùng HP, HP dạ dày, Helicobacter pylori, test thở HP, viêm loét dạ dày',
		'viem-teo-chuyen-san-ruot-loan-san-da-day-bao-lau-noi-soi-lai' => 'viêm teo dạ dày, dị sản ruột, nghịch sản dạ dày, viêm dạ dày mạn',
		'tam-soat-ung-thu-da-day-noi-soi-tu-may-tuoi'         => 'nội soi dạ dày, nội soi bao tử, tầm soát ung thư bao tử',
		'sau-cat-da-day-an-uong-dumping-vitamin-b12-theo-doi' => 'mổ dạ dày ăn gì, cắt bao tử, hội chứng dumping',
		'hoa-tri-ung-thu-da-day-tac-dung-phu-cham-soc-tai-nha' => 'vô hóa chất, truyền hóa chất, tác dụng phụ hóa trị, sốt khi hóa trị, thuốc miễn dịch, rụng tóc',
		'ung-thu-da-day-giai-doan-cuoi-giam-dau-cham-soc-tai-nha' => 'giảm đau ung thư, morphin, chăm sóc giảm nhẹ, chăm sóc cuối đời, ung thư di căn',
		'kham-suc-khoe-dinh-ky-nguoi-lon-theo-do-tuoi'        => 'khám tổng quát, khám định kỳ, kiểm tra sức khỏe, gói khám sức khỏe, khám sức khỏe miễn phí',
		'doc-ket-qua-xet-nghiem-mau-nuoc-tieu'                => 'thử máu, công thức máu, thiếu máu, men gan cao, viêm gan B, HBsAg, viêm gan C, tổng phân tích nước tiểu, tiểu ra máu',
		'tam-soat-ung-thu-nguoi-lon-nen-lam-chua-can'         => 'ung thư vú, ung thư cổ tử cung, ung thư gan, ung thư phổi, ung thư tuyến tiền liệt, HPV, PSA, chụp nhũ ảnh, X-quang vú',
		'tinh-nguy-co-tim-mach-cach-giam'                     => 'nhồi máu cơ tim, bệnh mạch vành, bỏ thuốc lá, cai thuốc lá, aspirin phòng bệnh',
		'tiem-vac-xin-nguoi-lon-nguoi-cao-tuoi'               => 'chích ngừa, tiêm ngừa, tiêm phòng, tiêm chủng, vắc xin cúm, phế cầu, zona, giời leo, uốn ván, RSV, viêm gan B, bệnh dại',
		'chuan-bi-di-kham-nhin-an-thuoc-ho-so-cau-hoi'        => 'đi khám bệnh, nhịn ăn xét nghiệm, nhịn ăn thử máu, mang gì khi đi khám, câu hỏi cho bác sĩ',
	);
}

/** Đường dẫn bài đã đăng theo slug (bài viết hoặc bệnh lý), hoặc chuỗi rỗng. */
function fdbm_post_url( $slug ) {
	if ( ! $slug ) {
		return '';
	}
	$p = get_posts(
		array(
			'name'           => $slug,
			'post_type'      => array( 'post', 'benh_ly' ),
			'post_status'    => 'publish',
			'posts_per_page' => 1,
			'no_found_rows'  => true,
		)
	);
	return $p ? get_permalink( $p[0] ) : '';
}

function fdbm_ref_url( $ref ) {
	if ( ! $ref ) {
		return '';
	}
	list( $type, $slug ) = array_pad( explode( ':', $ref, 2 ), 2, '' );
	if ( 'term' === $type && taxonomy_exists( 'chuyen_de' ) ) {
		$t = get_term_by( 'slug', $slug, 'chuyen_de' );
		if ( $t && ! is_wp_error( $t ) && $t->count > 0 ) {
			$l = get_term_link( $t );
			return is_wp_error( $l ) ? '' : $l;
		}
		return '';
	}
	return fdbm_post_url( $slug );
}

/** Dữ liệu đầy đủ cho bản đồ (có bộ nhớ đệm 1 giờ, xóa khi bài thay đổi). */
function fdbm_data() {
	$cached = get_transient( 'fdbm_data_' . FDBM_VER );
	if ( is_array( $cached ) ) {
		return $cached;
	}
	$groups  = array();
	$sym_url = array();
	$tool    = fdbm_tool_url();
	if ( $tool ) {
		foreach ( fdbm_symptom_data()['symptoms'] as $s ) {
			$sym_url[ $s['id'] ] = array( 'name' => $s['name'], 'url' => $tool . '#' . $s['id'] );
		}
	}
	foreach ( fdbm_config() as $slug => $c ) {
		$cat_ids = array();
		$topics  = array();
		foreach ( $c['cats'] as $cs ) {
			$cat = get_category_by_slug( $cs );
			if ( $cat ) {
				$cat_ids[] = $cat->term_id;
				if ( $cs !== $c['dest'] && $cat->count > 0 ) {
					$topics[] = array( 'name' => $cat->name . ' (' . $cat->count . ' bài)', 'url' => get_category_link( $cat ) );
				}
			}
		}
		foreach ( $c['series'] as $ss ) {
			$t = taxonomy_exists( 'chuyen_de' ) ? get_term_by( 'slug', $ss, 'chuyen_de' ) : null;
			if ( $t && ! is_wp_error( $t ) && $t->count > 0 ) {
				$l = get_term_link( $t );
				if ( ! is_wp_error( $l ) ) {
					array_unshift( $topics, array( 'name' => 'Chuyên đề ' . $t->name . ' (' . $t->count . ' bài)', 'url' => $l ) );
				}
			}
		}
		$count    = 0;
		$articles = array();
		if ( $cat_ids ) {
			$q     = new WP_Query(
				array(
					'post_type'           => 'post',
					'post_status'         => 'publish',
					'category__in'        => $cat_ids,
					'posts_per_page'      => 4,
					'ignore_sticky_posts' => true,
				)
			);
			$count = (int) $q->found_posts;
			foreach ( $q->posts as $p ) {
				$articles[] = array( 'title' => get_the_title( $p ), 'url' => get_permalink( $p ) );
			}
		}
		$dest = '';
		if ( $c['dest'] && $count > 0 ) {
			$dc = get_category_by_slug( $c['dest'] );
			if ( $dc && $dc->count > 0 ) {
				$dest = get_category_link( $dc );
			}
		}
		$diseases = array();
		foreach ( $c['diseases'] as $d ) {
			$du = fdbm_post_url( $d[1] );
			if ( $du ) {
				$diseases[] = array( 'name' => $d[0], 'url' => $du );
			}
		}
		$symptoms = array();
		foreach ( $c['symptoms'] as $sid ) {
			if ( isset( $sym_url[ $sid ] ) ) {
				$symptoms[] = $sym_url[ $sid ];
			}
		}
		/* Chưa có bài nhưng có mục tra cứu triệu chứng: thẻ dẫn tới triệu chứng đầu tiên của nhóm. */
		$via_tool = 0 === $count && $symptoms;
		$groups[] = array(
			'slug'            => $slug,
			'name'            => $c['name'],
			'icon'            => $c['icon'],
			'col'             => $c['col'],
			'description'     => $c['desc'],
			'count'           => $count,
			'destination_url' => $via_tool ? $symptoms[0]['url'] : $dest,
			'destination_name' => $via_tool ? 'Tra cứu ' . mb_strtolower( $symptoms[0]['name'] ) : '',
			'topics'          => $topics,
			'diseases'        => $diseases,
			'symptoms'        => $symptoms,
			'articles'        => $articles,
		);
	}
	$popular = array();
	foreach ( fdbm_popular_config() as $p ) {
		$pu = fdbm_ref_url( $p[1] );
		if ( $pu ) {
			$popular[] = array( 'name' => $p[0], 'url' => $pu );
		}
	}

	/* chỉ mục tìm nhanh: bài, bệnh lý, chuyên mục, chuyên đề đã đăng + mục của công cụ tra cứu triệu chứng */
	$index = array();
	$alias = fdbm_aliases();
	/* chuyên đề đứng trước: danh sách gợi ý chỉ hiện 8 mục, trang chuyên đề dẫn tới đủ các bài */
	if ( taxonomy_exists( 'chuyen_de' ) ) {
		$terms = get_terms( array( 'taxonomy' => 'chuyen_de', 'hide_empty' => true ) );
		foreach ( is_wp_error( $terms ) ? array() : $terms as $t ) {
			$l = get_term_link( $t );
			if ( ! is_wp_error( $l ) ) {
				$index[] = array( 'n' => 'Chuyên đề ' . $t->name, 'u' => $l, 't' => 'Chuyên đề' );
			}
		}
	}
	$posts = get_posts(
		array(
			'post_type'      => array( 'post', 'benh_ly' ),
			'post_status'    => 'publish',
			'posts_per_page' => 400,
			'no_found_rows'  => true,
		)
	);
	/* mới nhất trước; bài cùng ngày trong một chuyên đề xếp theo thứ tự bài, để bài mở đầu hiện trước */
	usort(
		$posts,
		function ( $a, $b ) {
			$d = strcmp( $b->post_date, $a->post_date );
			return $d ? $d : (int) get_post_meta( $a->ID, 'fdc_series_order', true ) <=> (int) get_post_meta( $b->ID, 'fdc_series_order', true );
		}
	);
	foreach ( $posts as $p ) {
		$cats = get_the_category( $p->ID );
		$row  = array(
			'n' => wp_strip_all_tags( get_the_title( $p ) ),
			'u' => get_permalink( $p ),
			't' => $cats ? $cats[0]->name : 'Bệnh lý',
		);
		if ( isset( $alias[ $p->post_name ] ) ) {
			$row['a'] = $alias[ $p->post_name ];
		}
		$index[] = $row;
	}
	foreach ( get_categories( array( 'hide_empty' => true ) ) as $cat ) {
		$index[] = array( 'n' => $cat->name, 'u' => get_category_link( $cat ), 't' => 'Chuyên mục' );
	}
	foreach ( $sym_url as $s ) {
		$index[] = array( 'n' => $s['name'], 'u' => $s['url'], 't' => 'Tra cứu triệu chứng' );
	}
	$danger = fdbm_danger_url();
	if ( $danger ) {
		$index[] = array( 'n' => 'Dấu hiệu nguy hiểm – khi nào gọi 115', 'u' => $danger, 't' => 'Cấp cứu' );
	}
	$data = array( 'groups' => $groups, 'popular' => $popular, 'index' => $index );
	set_transient( 'fdbm_data_' . FDBM_VER, $data, HOUR_IN_SECONDS );
	return $data;
}

function fdbm_page_url( $path ) {
	$p = get_page_by_path( $path );
	return ( $p && 'publish' === $p->post_status ) ? get_permalink( $p ) : '';
}
function fdbm_danger_url() {
	return fdbm_page_url( 'dau-hieu-nguy-hiem' );
}
function fdbm_tool_url() {
	return fdbm_page_url( 'cong-cu-suc-khoe/tra-cuu-theo-trieu-chung' );
}
