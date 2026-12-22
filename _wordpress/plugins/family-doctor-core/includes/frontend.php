<?php
/**
 * Phần hiển thị: dữ liệu có cấu trúc, GA4, meta dự phòng khi chưa có plugin SEO, chuyển hướng liên kết # cũ,
 * mục lục tự động và các biện pháp làm cứng bảo mật nhẹ.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/** Plugin SEO đã tự xuất BreadcrumbList chưa? (Rank Math chỉ xuất khi bật mục Breadcrumbs; Yoast luôn xuất.) */
function fdc_seo_plugin_outputs_breadcrumb() {
	if ( defined( 'WPSEO_VERSION' ) ) {
		return true;
	}
	if ( defined( 'RANK_MATH_VERSION' ) ) {
		$o = get_option( 'rank-math-options-general', array() );
		return is_array( $o ) && isset( $o['breadcrumbs'] ) && 'on' === $o['breadcrumbs'];
	}
	return false;
}

function fdc_has_seo_plugin() {
	return defined( 'RANK_MATH_VERSION' ) || defined( 'WPSEO_VERSION' );
}

/* ───────────── Mục lục tự động ─────────────
 * Thêm id cho thẻ h2 chưa có id và trả về danh sách mục lục.
 *
 * @return array{0:string,1:array<int,array{id:string,title:string}>}
 */
function fdc_toc( $html ) {
	$toc  = array();
	$used = array();
	$html = preg_replace_callback(
		'#<h2([^>]*)>(.*?)</h2>#is',
		static function ( $m ) use ( &$toc, &$used ) {
			$title = trim( wp_strip_all_tags( $m[2] ) );
			if ( '' === $title ) {
				return $m[0];
			}
			if ( preg_match( '/\sid=["\']([^"\']+)["\']/', $m[1], $idm ) ) {
				$id    = $idm[1];
				$attrs = $m[1];
			} else {
				$id = sanitize_title( $title );
				if ( '' === $id ) {
					$id = 'muc-' . ( count( $toc ) + 1 );
				}
				$base = $id;
				for ( $i = 2; isset( $used[ $id ] ); $i++ ) {
					$id = $base . '-' . $i;
				}
				$attrs = $m[1] . ' id="' . esc_attr( $id ) . '"';
			}
			$used[ $id ] = true;
			$toc[]       = array( 'id' => $id, 'title' => $title );
			return '<h2' . $attrs . '>' . $m[2] . '</h2>';
		},
		$html
	);
	return array( $html, $toc );
}

/* ───────────── Dữ liệu có cấu trúc (JSON-LD) ───────────── */
add_action( 'wp_head', 'fdc_output_schema', 20 );
function fdc_output_schema() {
	if ( ! is_singular( array( 'post', 'benh_ly' ) ) ) {
		return;
	}
	$id     = get_the_ID();
	$url    = get_permalink( $id );
	$author = fdc_person( get_post_field( 'post_author', $id ) );
	$review = fdc_review( $id );
	$img    = get_the_post_thumbnail_url( $id, 'large' );

	$page = array(
		'@context'      => 'https://schema.org',
		'@type'         => 'MedicalWebPage',
		'headline'      => wp_strip_all_tags( get_the_title( $id ) ),
		'url'           => $url,
		'mainEntityOfPage' => $url,
		'inLanguage'    => 'vi',
		'datePublished' => get_post_time( 'c', true, $id ),
		'dateModified'  => get_post_modified_time( 'c', true, $id ),
		'publisher'     => array( '@type' => 'Organization', 'name' => get_bloginfo( 'name' ), 'url' => home_url( '/' ) ),
	);
	$desc = has_excerpt( $id ) ? wp_strip_all_tags( get_the_excerpt( $id ) ) : '';
	if ( $desc ) {
		$page['description'] = $desc;
	}
	if ( $img ) {
		$page['image'] = $img;
	}
	if ( $author ) {
		$p = array( '@type' => 'Person', 'name' => $author['name'], 'url' => $author['url'] );
		if ( $author['title'] ) {
			$p['jobTitle'] = $author['title'];
		}
		if ( $author['org'] ) {
			$p['worksFor'] = array( '@type' => 'Hospital', 'name' => $author['org'] );
		}
		$page['author'] = $p;
	}
	// Chỉ khai báo người duyệt khi đã có ngày duyệt (khớp với nội dung hiển thị trên trang).
	if ( $review['reviewed'] ) {
		$r = array( '@type' => 'Person', 'name' => $review['person']['name'] );
		if ( $review['person']['org'] ) {
			$r['worksFor'] = array( '@type' => 'Hospital', 'name' => $review['person']['org'] );
		}
		$page['reviewedBy']   = $r;
		$page['lastReviewed'] = $review['date'];
	}
	$graph = array( $page );

	$faq = fdc_faq_items( $id );
	if ( $faq ) {
		$graph[] = array(
			'@context'   => 'https://schema.org',
			'@type'      => 'FAQPage',
			'mainEntity' => array_map(
				static function ( $f ) {
					return array( '@type' => 'Question', 'name' => $f['q'], 'acceptedAnswer' => array( '@type' => 'Answer', 'text' => wp_strip_all_tags( $f['a'] ) ) );
				},
				$faq
			),
		);
	}
	if ( ! fdc_seo_plugin_outputs_breadcrumb() ) {
		$crumbs = array( array( 'Trang chủ', home_url( '/' ) ) );
		$cat    = fdc_primary_category( $id );
		if ( $cat ) {
			$crumbs[] = array( $cat->name, get_category_link( $cat ) );
		}
		$crumbs[] = array( wp_strip_all_tags( get_the_title( $id ) ), $url );
		$items    = array();
		foreach ( $crumbs as $i => $c ) {
			$items[] = array( '@type' => 'ListItem', 'position' => $i + 1, 'name' => $c[0], 'item' => $c[1] );
		}
		$graph[] = array( '@context' => 'https://schema.org', '@type' => 'BreadcrumbList', 'itemListElement' => $items );
	}
	foreach ( $graph as $node ) {
		echo '<script type="application/ld+json">' . wp_json_encode( $node, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) . "</script>\n"; // phpcs:ignore WordPress.Security.EscapeOutput
	}
}

// Khi dùng Rank Math: bỏ nút Article của họ trên bài của chúng ta để tránh khai báo trùng với MedicalWebPage.
add_filter(
	'rank_math/json_ld',
	static function ( $data ) {
		if ( is_singular( array( 'post', 'benh_ly' ) ) ) {
			unset( $data['richSnippet'] );
		}
		return $data;
	},
	99
);

/* ───────────── Meta dự phòng khi chưa cài plugin SEO ───────────── */
add_action( 'wp_head', 'fdc_fallback_meta', 5 );
function fdc_fallback_meta() {
	if ( fdc_has_seo_plugin() ) {
		return;
	}
	if ( is_singular() ) {
		$id   = get_the_ID();
		$desc = get_post_meta( $id, 'fdc_seo_desc', true ) ?: ( has_excerpt( $id ) ? get_the_excerpt( $id ) : wp_trim_words( wp_strip_all_tags( strip_shortcodes( get_post_field( 'post_content', $id ) ) ), 28, '…' ) );
		$title = get_post_meta( $id, 'fdc_seo_title', true ) ?: get_the_title( $id );
		$url   = get_permalink( $id );
		$img   = get_the_post_thumbnail_url( $id, 'large' );
		$type  = 'article';
	} else {
		$title = wp_get_document_title();
		$desc  = fdc_default_description() ?: ( is_archive() ? wp_strip_all_tags( term_description() ) : '' );
		$url   = is_front_page() ? home_url( '/' ) : '';
		$img   = '';
		$type  = 'website';
	}
	$desc = trim( wp_strip_all_tags( (string) $desc ) );
	if ( $desc ) {
		echo '<meta name="description" content="' . esc_attr( $desc ) . "\">\n";
		echo '<meta property="og:description" content="' . esc_attr( $desc ) . "\">\n";
	}
	echo '<meta property="og:type" content="' . esc_attr( $type ) . "\">\n";
	echo '<meta property="og:site_name" content="' . esc_attr( get_bloginfo( 'name' ) ) . "\">\n";
	echo '<meta property="og:locale" content="vi_VN">' . "\n";
	echo '<meta property="og:title" content="' . esc_attr( $title ) . "\">\n";
	if ( $url ) {
		echo '<meta property="og:url" content="' . esc_url( $url ) . "\">\n";
	}
	if ( $img ) {
		echo '<meta property="og:image" content="' . esc_url( $img ) . "\">\n";
	}
	echo '<meta name="twitter:card" content="' . ( $img ? 'summary_large_image' : 'summary' ) . "\">\n";
}

// Tiêu đề SEO riêng của bài (khi chưa dùng plugin SEO).
add_filter(
	'pre_get_document_title',
	static function ( $title ) {
		if ( ! fdc_has_seo_plugin() && is_singular( array( 'post', 'benh_ly' ) ) ) {
			$t = get_post_meta( get_the_ID(), 'fdc_seo_title', true );
			if ( $t ) {
				return $t;
			}
		}
		return $title;
	}
);

/* ───────────── Chỉ mục: không lập chỉ mục trang rỗng/mỏng ───────────── */
add_filter( 'wp_robots', 'fdc_robots' );
function fdc_robots( $robots ) {
	// Khi website đang ngăn công cụ tìm kiếm (bản thử), WordPress đã đặt noindex, nofollow cho mọi trang.
	if ( ! get_option( 'blog_public' ) ) {
		return $robots;
	}
	$thin = false;
	if ( is_category() || is_tax() ) {
		$term = get_queried_object();
		$thin = $term && 0 === (int) $term->count && ! fdc_is_family_hub();
	} elseif ( is_author() ) {
		$thin = ! have_posts();
	} elseif ( is_attachment() || is_tag() || is_date() || is_page( 'ung-ho' ) ) {
		$thin = true;
	}
	if ( $thin ) {
		$robots['noindex'] = true;
		$robots['follow']  = true;
		unset( $robots['index'] );
	}
	return $robots;
}

// Tìm kiếm: bài viết và bệnh lý.
add_action(
	'pre_get_posts',
	static function ( $q ) {
		if ( $q->is_main_query() && ! is_admin() && $q->is_search() ) {
			$q->set( 'post_type', array( 'post', 'benh_ly' ) );
		}
	}
);

/* ───────────── Google Analytics 4 ─────────────
 * Chỉ nạp khi website công khai, có mã GA4, và người xem không phải người đang soạn bài.
 * Địa chỉ trang gửi đi đã bỏ chuỗi truy vấn (?s=...) để không gửi nội dung tìm kiếm sức khỏe.
 */
add_action( 'wp_head', 'fdc_output_ga4', 30 );
function fdc_output_ga4() {
	$id = fdc_option( 'ga4_id' );
	if ( ! $id || ! preg_match( '/^G-[A-Z0-9]{6,14}$/', $id ) || ! get_option( 'blog_public' ) || current_user_can( 'edit_posts' ) ) {
		return;
	}
	?>
<script async src="https://www.googletagmanager.com/gtag/js?id=<?php echo esc_attr( $id ); ?>"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}
gtag('js',new Date());
gtag('config','<?php echo esc_js( $id ); ?>',{page_location:location.origin+location.pathname,page_referrer:document.referrer?document.referrer.split('?')[0]:''});
</script>
	<?php
}

/* ───────────── Chuyển hướng liên kết # cũ của trang chủ (website cũ là ứng dụng một trang) ───────────── */
add_action( 'wp_footer', 'fdc_legacy_hash_redirect', 50 );
function fdc_legacy_hash_redirect() {
	if ( ! is_front_page() ) {
		return;
	}
	$post_url = static function ( $slug ) {
		$p = get_posts( array( 'name' => $slug, 'post_type' => 'post', 'posts_per_page' => 1, 'no_found_rows' => true ) );
		return $p ? get_permalink( $p[0] ) : '';
	};
	$archive = get_post_type_archive_link( 'benh_ly' ) ?: home_url( '/' );
	$map     = array(
		'benh-thuong-gap'    => $archive,
		'benh-man-tinh'      => $archive,
		'trieu-chung'        => home_url( '/trieu-chung/' ),
		'phong-benh'         => home_url( '/suc-khoe-gia-dinh/' ),
		'suc-khoe-theo-tuoi' => home_url( '/suc-khoe-gia-dinh/' ),
		'dinh-duong'         => home_url( '/suc-khoe-gia-dinh/' ),
		'hoi-bac-si'         => home_url( '/lien-he/' ),
	);
	$articles = array(
		'gerd'        => 'gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day',
		'tri'         => 'benh-tri-la-gi-nguyen-nhan-trieu-chung-dieu-tri',
		'ro-hau-mon'  => 'ro-hau-mon-mach-luon',
	);
	foreach ( $articles as $key => $slug ) {
		$u = $post_url( $slug );
		if ( $u ) {
			$map[ 'bai-' . $key ] = $u;
		}
	}
	$map = apply_filters( 'fdc_legacy_hash_map', $map );
	?>
<script>
(function(){var m=<?php echo wp_json_encode( $map, JSON_UNESCAPED_SLASHES ); ?>,h=location.hash.replace(/^#/,'');
if(!h)return;var u=m[h];if(!u&&h.indexOf('bai-')===0)u=m['benh-thuong-gap'];if(u)location.replace(u)})();
</script>
	<?php
}

/* ───────────── Làm cứng bảo mật nhẹ ───────────── */
if ( ! defined( 'DISALLOW_FILE_EDIT' ) ) {
	define( 'DISALLOW_FILE_EDIT', true );
}
add_filter( 'xmlrpc_enabled', '__return_false' );
remove_action( 'wp_head', 'wp_generator' );
add_filter( 'the_generator', '__return_empty_string' );
add_filter( 'comments_open', '__return_false', 20 );
add_filter( 'pings_open', '__return_false', 20 );
add_filter(
	'rest_endpoints',
	static function ( $endpoints ) {
		if ( ! is_user_logged_in() ) {
			unset( $endpoints['/wp/v2/users'], $endpoints['/wp/v2/users/(?P<id>[\d]+)'] );
		}
		return $endpoints;
	}
);
