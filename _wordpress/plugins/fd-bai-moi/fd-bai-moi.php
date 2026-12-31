<?php
/**
 * Plugin Name: Family Doctor – Bài viết mới
 * Description: Gói bài viết mới kèm hình minh họa (Tăng huyết áp, Đái tháo đường type 2, Cúm mùa, Thoái hóa khớp gối, Viêm quanh khớp vai, Rối loạn mỡ máu, Hen phế quản, Đột quỵ, Viêm phổi cộng đồng, Đau thắt lưng – thoát vị đĩa đệm, Bệnh gút, Bệnh tuyến giáp, Bệnh thận mạn, chuyên đề Ung thư đại tràng gồm 5 bài, chuyên đề Ung thư dạ dày gồm 8 bài, chuyên đề Khám sức khỏe và tầm soát gồm 6 bài, chuyên đề Hậu môn nhân tạo gồm 7 bài). Tự tạo chuyên mục Thận – Tiết niệu nếu chưa có. Vào Công cụ → Nhập bài mới để tạo bản nháp, bác sĩ đọc lại rồi bấm Đăng.
 * Version: 1.13.0
 * Requires PHP: 7.4
 * Author: Family Doctor
 * Text Domain: fd-bai-moi
 */

defined( 'ABSPATH' ) || exit;

define( 'FDBN_VER', '1.13.0' );

add_action( 'admin_menu', function () {
	add_management_page( 'Nhập bài mới', 'Nhập bài mới', 'manage_options', 'fd-bai-moi', 'fdbn_page' );
} );

/** Đường dẫn tương đối tới thư mục hình của plugin, ví dụ /wp-content/plugins/fd-bai-moi/img */
function fdbn_img_base() {
	return untrailingslashit( wp_make_link_relative( plugins_url( 'img', __FILE__ ) ) );
}

function fdbn_data() {
	$raw = file_get_contents( __DIR__ . '/data/articles.json' ); // phpcs:ignore
	$raw = str_replace( '{IMG}', fdbn_img_base(), (string) $raw );
	$data = json_decode( $raw, true );
	return is_array( $data ) ? $data : array();
}

function fdbn_find( $slug ) {
	$ids = get_posts( array( 'name' => $slug, 'post_type' => 'post', 'post_status' => 'any', 'posts_per_page' => 1, 'fields' => 'ids' ) );
	return $ids ? get_post( $ids[0] ) : null;
}

/** Thẻ, từ khóa chính và tiêu đề chia sẻ (chỉ điền khi còn trống, không ghi đè). */
function fdbn_extra_meta( $data ) {
	foreach ( $data as $a ) {
		$p = fdbn_find( $a['slug'] );
		if ( ! $p ) {
			continue;
		}
		if ( ! empty( $a['tags'] ) && ! wp_get_post_tags( $p->ID ) ) {
			wp_set_post_tags( $p->ID, $a['tags'] );
		}
		$map = array(
			'rank_math_focus_keyword'        => $a['focus_keyword'] ?? '',
			'rank_math_facebook_title'       => $a['og_title'] ?? '',
			'rank_math_facebook_description' => $a['og_description'] ?? '',
		);
		foreach ( $map as $k => $v ) {
			if ( '' !== $v && '' === (string) get_post_meta( $p->ID, $k, true ) ) {
				update_post_meta( $p->ID, $k, wp_slash( $v ) );
			}
		}
	}
}


/**
 * Bản nháp do gói trước tạo ra và CHƯA ai sửa thì có thể thay bằng phiên bản viết lại.
 * Nhận biết "chưa sửa": ngày cập nhật của bài vẫn đúng mốc mà gói trước đã ghi (replaces_modified).
 * Bài đã đăng hoặc đã được sửa tay thì không bao giờ bị ghi đè.
 */
function fdbn_ts( $day ) {
	// "2026-12-23" tính là 8 giờ sáng; "2026-12-23 12:00" dùng khi một bài có hai phiên bản trong ngày (giờ Việt Nam).
	return gmdate( 'Y-m-d H:i:s', strtotime( ( strlen( $day ) > 10 ? $day . ':00' : $day . ' 08:00:00' ) . ' +0700' ) );
}

function fdbn_update_state( $a, $p ) {
	if ( ! $p || empty( $a['replaces_modified'] ) ) {
		return '';
	}
	if ( $p->post_modified_gmt === fdbn_ts( $a['modified'] ) ) {
		return 'current';
	}
	if ( ! in_array( $p->post_status, array( 'draft', 'pending' ), true ) ) {
		return 'published';
	}
	return in_array( $p->post_modified_gmt, array_map( 'fdbn_ts', (array) $a['replaces_modified'] ), true ) ? 'old' : 'edited';
}

function fdbn_update_drafts( $data ) {
	global $wpdb;
	$rows = array();
	$done = array();
	foreach ( $data as $a ) {
		$p = fdbn_find( $a['slug'] );
		if ( 'old' !== fdbn_update_state( $a, $p ) ) {
			continue;
		}
		// Giữ lại bản cũ: lưu thành một bản sửa đổi (nếu website bật) và sao lưu vào trường ẩn.
		if ( function_exists( 'wp_revisions_enabled' ) && wp_revisions_enabled( $p ) ) {
			_wp_put_post_revision( $p );
		}
		add_post_meta( $p->ID, '_fdbn_ban_cu', wp_slash( array( 'title' => $p->post_title, 'content' => $p->post_content, 'excerpt' => $p->post_excerpt, 'modified' => $p->post_modified_gmt ) ) );
		$pub = fdbn_ts( $a['published'] );
		$r   = wp_update_post(
			wp_slash(
				array(
					'ID'            => $p->ID,
					'post_title'    => $a['title'],
					'post_content'  => $a['content'],
					'post_excerpt'  => $a['excerpt'],
					'post_date'     => get_date_from_gmt( $pub ),
					'post_date_gmt' => $pub,
				)
			),
			true
		);
		if ( is_wp_error( $r ) ) {
			$rows[] = esc_html( $a['title'] ) . ': lỗi ' . esc_html( $r->get_error_message() );
			continue;
		}
		$faq = array();
		foreach ( $a['faq'] as $f ) {
			$faq[] = $f[0] . "\n" . $f[1];
		}
		$meta = array(
			'fdc_summary'           => implode( "\n", $a['summary'] ),
			'fdc_faq'               => implode( "\n\n", $faq ),
			'fdc_references'        => implode( "\n", $a['references'] ),
			'fdc_read_time'         => $a['read_time'],
			'fdc_hero_url'          => $a['hero']['url'] ?? '',
			'fdc_hero_alt'          => $a['hero']['alt'] ?? '',
			'fdc_hero_caption'      => $a['hero']['caption'] ?? '',
			'fdc_seo_title'         => $a['seo_title'],
			'fdc_seo_desc'          => $a['seo_description'],
			'rank_math_title'       => $a['seo_title'],
			'rank_math_description' => $a['seo_description'],
		);
		foreach ( $meta as $k => $v ) {
			if ( '' !== $v ) {
				update_post_meta( $p->ID, $k, wp_slash( $v ) );
			}
		}
		// Bài lẻ nay thuộc một chuyên đề: gắn vào chuyên đề nếu bản nháp chưa thuộc chuyên đề nào.
		if ( ! empty( $a['series'] ) && taxonomy_exists( 'chuyen_de' ) && ! has_term( '', 'chuyen_de', $p->ID ) ) {
			fdbn_ensure_series();
			wp_set_object_terms( $p->ID, $a['series'], 'chuyen_de' );
			update_post_meta( $p->ID, 'fdc_series_order', (int) $a['series_order'] );
		}
		$mod = fdbn_ts( $a['modified'] );
		$wpdb->update( $wpdb->posts, array( 'post_modified_gmt' => $mod, 'post_modified' => get_date_from_gmt( $mod ) ), array( 'ID' => $p->ID ) );
		clean_post_cache( $p->ID );
		$rows[] = esc_html( $a['title'] );
		$done[] = $a;
	}
	fdbn_extra_meta( $done ); // Thẻ, từ khóa chính: chỉ điền khi còn trống.
	return $rows;
}

/**
 * Nhập bài qua plugin Core, luôn là bản nháp để bác sĩ duyệt rồi mới đăng.
 * Core chỉ đọc được ngày, nên giờ đăng và giờ phiên bản (nếu có) được ghi lại sau khi nhập, chỉ cho bài vừa tạo.
 * Giờ đăng lệch nhau vài phút giúp bài 1 của chuyên đề đứng trước ở các danh sách "mới nhất".
 */
function fdbn_import( $data ) {
	global $wpdb;
	$gio = array();
	$cot = array( 'published' => 'post_date', 'modified' => 'post_modified' );
	foreach ( $data as &$a ) {
		$a['draft_only'] = true;
		foreach ( $cot as $k => $c ) {
			if ( strlen( $a[ $k ] ) > 10 ) {
				if ( ! fdbn_find( $a['slug'] ) ) {
					$ts                               = fdbn_ts( $a[ $k ] );
					$gio[ $a['slug'] ][ $c . '_gmt' ] = $ts;
					$gio[ $a['slug'] ][ $c ]          = get_date_from_gmt( $ts );
				}
				$a[ $k ] = substr( $a[ $k ], 0, 10 );
			}
		}
	}
	unset( $a );
	$result = fdc_run_import( $data, false );
	foreach ( $gio as $slug => $set ) {
		$p = fdbn_find( $slug );
		if ( $p ) {
			$wpdb->update( $wpdb->posts, $set, array( 'ID' => $p->ID ) );
			clean_post_cache( $p->ID );
		}
	}
	return $result;
}

/**
 * Tạo các chuyên mục mà gói bài cần nhưng website chưa có (không đổi chuyên mục đã có).
 * Hiện có: Thận – Tiết niệu (than-tiet-nieu).
 */
function fdbn_ensure_categories() {
	$need = array(
		'than-tiet-nieu' => array( 'Thận – Tiết niệu', 'Bệnh thận và đường tiết niệu: bệnh thận mạn, sỏi thận, nhiễm trùng tiết niệu, tuyến tiền liệt.' ),
	);
	foreach ( $need as $slug => $info ) {
		if ( ! term_exists( $slug, 'category' ) ) {
			wp_insert_term( $info[0], 'category', array( 'slug' => $slug, 'description' => $info[1] ) );
		}
	}
}

/** Tạo chuyên đề (loạt bài) mà gói bài cần, để có tên hiển thị đúng thay vì tên đường dẫn. */
function fdbn_ensure_series() {
	if ( ! taxonomy_exists( 'chuyen_de' ) ) {
		return;
	}
	$need = array(
		'ung-thu-dai-trang' => array( 'Ung thư đại tràng', 'Loạt bài cho người lớn và gia đình: dấu hiệu, tầm soát, polyp, điều trị và chăm sóc sau mổ ung thư đại tràng.' ),
		'ung-thu-da-day'    => array(
			'Ung thư dạ dày',
			'Loạt bài cho người lớn và gia đình: dấu hiệu, vi khuẩn HP, viêm teo và chuyển sản ruột, tầm soát, điều trị, hóa trị, chăm sóc sau cắt dạ dày và chăm sóc giảm nhẹ.',
			// Mô tả do gói 1.9.0 tạo ra; còn nguyên văn thì thay bằng mô tả mới, đã sửa tay thì giữ.
			'Loạt bài cho người lớn và gia đình: dấu hiệu, vi khuẩn HP, viêm teo và chuyển sản ruột, tầm soát, điều trị và chăm sóc sau cắt dạ dày.',
		),
		'kham-suc-khoe-tam-soat' => array( 'Khám sức khỏe và tầm soát', 'Loạt bài cho người lớn và gia đình: khám gì theo độ tuổi, đọc kết quả xét nghiệm, tầm soát ung thư, tính nguy cơ tim mạch, vắc xin và cách chuẩn bị đi khám.' ),
		'hau-mon-nhan-tao' => array( 'Hậu môn nhân tạo', 'Loạt bài cho người bệnh và gia đình: thay túi và chăm sóc da, ăn uống, phòng mất nước, nhận biết biến chứng, trở lại sinh hoạt và đóng hậu môn nhân tạo.' ),
	);
	foreach ( $need as $slug => $info ) {
		$t = get_term_by( 'slug', $slug, 'chuyen_de' );
		if ( ! $t ) {
			wp_insert_term( $info[0], 'chuyen_de', array( 'slug' => $slug, 'description' => $info[1] ) );
		} elseif ( isset( $info[2] ) && $t->description === $info[2] ) {
			wp_update_term( $t->term_id, 'chuyen_de', array( 'description' => $info[1] ) );
		}
	}
}

/**
 * Các bài trong bốn chuyên đề (Ung thư đại tràng, Ung thư dạ dày, Khám sức khỏe và tầm soát, Hậu môn nhân tạo) dẫn sang nhau.
 * Bài đích chưa đăng thì chỉ hiện chữ, để người đọc không gặp trang lỗi khi bác sĩ đăng từng bài một.
 * Đăng xong là liên kết tự hiện. Liên kết có thể kèm vị trí trong bài, ví dụ …/ten-bai/#viem-gan.
 */
add_filter( 'the_content', function ( $html ) {
	if ( ! is_singular( 'post' ) || ! has_term( array( 'ung-thu-dai-trang', 'ung-thu-da-day', 'kham-suc-khoe-tam-soat', 'hau-mon-nhan-tao' ), 'chuyen_de' ) ) {
		return $html;
	}
	return preg_replace_callback(
		'~<a href="/(?:kien-thuc-tieu-hoa|suc-khoe-gia-dinh)/([a-z0-9-]+)/(?:#[a-z0-9-]+)?">(.*?)</a>~s',
		function ( $m ) {
			$p = get_page_by_path( $m[1], OBJECT, 'post' );
			return ( $p && 'publish' === $p->post_status ) ? $m[0] : $m[2];
		},
		$html
	);
}, 20 );

/**
 * Đính chính cho bài ĐÃ ĐĂNG: chỉ thay đúng nguyên văn câu sai, mọi chữ khác (kể cả phần bác sĩ sửa tay) giữ nguyên.
 * Không tìm thấy nguyên văn đúng một lần thì không làm gì. Chỉ chạy khi người quản trị bấm nút.
 */
function fdbn_corrections() {
	return array(
		array(
			'slug' => 'ung-thu-dai-trang-dau-hieu-nguyen-nhan-nguy-co',
			'note' => 'Số ca tại Việt Nam theo GLOBOCAN 2024',
			'content' => array(
				'GLOBOCAN 2022 ước tính có khoảng <b>16.800 ca mắc mới</b> và khoảng 8.500 ca tử vong',
				'GLOBOCAN 2024 ước tính có <b>22.584 ca mắc mới</b> và 10.990 ca tử vong',
			),
			'fdc_references' => array( 'GLOBOCAN 2022: Viet Nam fact sheet.', 'GLOBOCAN 2024: Viet Nam fact sheet.' ),
		),
	);
}

/** Các đính chính còn phải làm (câu cũ còn nguyên văn trong bài). */
function fdbn_corrections_pending() {
	$out = array();
	foreach ( fdbn_corrections() as $c ) {
		$p = fdbn_find( $c['slug'] );
		if ( $p && 1 === substr_count( $p->post_content, $c['content'][0] ) ) {
			$c['post'] = $p;
			$out[]     = $c;
		}
	}
	return $out;
}

function fdbn_apply_corrections() {
	$done = array();
	foreach ( fdbn_corrections_pending() as $c ) {
		$p    = $c['post'];
		$refs = (string) get_post_meta( $p->ID, 'fdc_references', true );
		if ( function_exists( 'wp_revisions_enabled' ) && wp_revisions_enabled( $p ) ) {
			_wp_put_post_revision( $p );
		}
		add_post_meta( $p->ID, '_fdbn_ban_cu', wp_slash( array( 'title' => $p->post_title, 'content' => $p->post_content, 'references' => $refs, 'modified' => $p->post_modified_gmt ) ) );
		$r = wp_update_post( wp_slash( array( 'ID' => $p->ID, 'post_content' => str_replace( $c['content'][0], $c['content'][1], $p->post_content ) ) ), true );
		if ( is_wp_error( $r ) ) {
			continue;
		}
		if ( 1 === substr_count( $refs, $c['fdc_references'][0] ) ) {
			update_post_meta( $p->ID, 'fdc_references', wp_slash( str_replace( $c['fdc_references'][0], $c['fdc_references'][1], $refs ) ) );
		}
		$done[] = esc_html( $p->post_title );
	}
	return $done;
}

function fdbn_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$data   = fdbn_data();
	$core   = function_exists( 'fdc_run_import' );
	$result = null;
	$updated = null;
	$fixed   = null;
	if ( isset( $_POST['fdbn_fix_nonce'] ) && wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdbn_fix_nonce'] ) ), 'fdbn_fix' ) ) {
		$fixed = fdbn_apply_corrections();
	}
	$pending = fdbn_corrections_pending();
	if ( $core && isset( $_POST['fdbn_upd_nonce'] ) && wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdbn_upd_nonce'] ) ), 'fdbn_update' ) ) {
		$updated = fdbn_update_drafts( $data );
		if ( function_exists( 'fdbm_flush' ) ) {
			fdbm_flush();
		}
	}
	if ( $core && isset( $_POST['fdbn_nonce'] ) && wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['fdbn_nonce'] ) ), 'fdbn_import' ) ) {
		fdbn_ensure_categories();
		fdbn_ensure_series();
		$result = fdbn_import( $data );
		fdbn_extra_meta( $data );
		if ( function_exists( 'fdbm_flush' ) ) {
			fdbm_flush();
		}
	}
	?>
	<div class="wrap">
		<h1>Nhập bài mới</h1>
		<p>Gói này có <?php echo count( $data ); ?> bài, kèm hình minh họa.
		Bài được tạo dưới dạng <b>bản nháp</b>. Bài đã có cùng đường dẫn sẽ được bỏ qua, không ghi đè.</p>
		<?php if ( ! $core ) : ?>
			<div class="notice notice-error"><p>Cần bật plugin <b>Family Doctor Core</b> trước.</p></div>
		<?php endif; ?>
		<?php if ( null !== $updated ) : ?>
			<div class="notice notice-success"><p>Đã cập nhật <?php echo count( $updated ); ?> bản nháp lên phiên bản mới<?php echo $updated ? ': ' . implode( '; ', $updated ) : ''; // phpcs:ignore -- đã esc_html ở trên ?>. Bản cũ được giữ trong mục <b>Bản sửa đổi</b> của từng bài.</p></div>
		<?php endif; ?>
		<?php if ( $result ) : ?>
			<div class="notice notice-success"><p>Đã tạo <?php echo (int) $result['created']; ?> bản nháp, bỏ qua <?php echo (int) $result['skipped']; ?> bài đã có.</p></div>
		<?php endif; ?>
		<?php if ( null !== $fixed ) : ?>
			<div class="notice notice-success"><p>Đã đính chính <?php echo count( $fixed ); ?> bài<?php echo $fixed ? ': ' . implode( '; ', $fixed ) : ''; // phpcs:ignore -- đã esc_html ở trên ?>. Bản cũ được giữ trong mục <b>Bản sửa đổi</b>.</p></div>
		<?php endif; ?>
		<?php if ( $pending ) : ?>
			<form method="post" style="margin:12px 0;max-width:980px;padding:12px 16px;background:#e8f3fa;border-left:4px solid #133C67">
				<?php wp_nonce_field( 'fdbn_fix', 'fdbn_fix_nonce' ); ?>
				<p style="margin-top:0"><b>Đính chính số liệu trong bài đã có.</b> Chỉ câu dưới đây được thay, phần còn lại của bài giữ nguyên:</p>
				<?php foreach ( $pending as $c ) : ?>
					<p><b><?php echo esc_html( $c['post']->post_title ); ?></b> (<?php echo esc_html( $c['note'] ); ?>)<br>
					Cũ: “<?php echo esc_html( wp_strip_all_tags( $c['content'][0] ) ); ?>”<br>
					Mới: “<?php echo esc_html( wp_strip_all_tags( $c['content'][1] ) ); ?>”</p>
				<?php endforeach; ?>
				<?php submit_button( 'Áp dụng đính chính', 'primary', 'submit_fix', false ); ?>
			</form>
		<?php endif; ?>
		<table class="widefat striped" style="max-width:980px">
			<thead><tr><th>Bài viết</th><th>Chuyên mục</th><th>Trạng thái</th><th></th></tr></thead>
			<tbody>
			<?php
			$n_old = 0;
			foreach ( $data as $a ) :
				$p   = fdbn_find( $a['slug'] );
				$cat = get_term_by( 'slug', $a['category'], 'category' );
				?>
				<tr>
					<td><b><?php echo esc_html( $a['title'] ); ?></b><br><code>/<?php echo esc_html( $a['category'] . '/' . $a['slug'] ); ?>/</code></td>
					<td><?php echo $cat ? esc_html( $cat->name ) : '<span style="color:#b26200">Chuyên mục “' . esc_html( $a['category'] ) . '” sẽ được tạo khi bấm Tạo bản nháp</span>'; ?></td>
					<td>
						<?php
						echo $p ? esc_html( 'publish' === $p->post_status ? 'Đã đăng' : 'Bản nháp' ) : 'Chưa nhập';
						$st = fdbn_update_state( $a, $p );
						if ( 'old' === $st ) {
							++$n_old;
							echo '<br><span style="color:#b26200">Bản nháp cũ, có thể cập nhật</span>';
						} elseif ( 'edited' === $st ) {
							echo '<br><span style="color:#50575e">Đã sửa tay, không ghi đè</span>';
						} elseif ( 'published' === $st ) {
							echo '<br><span style="color:#50575e">Đã đăng, không ghi đè</span>';
						}
						?>
					</td>
					<td>
						<?php if ( $p ) : ?>
							<a href="<?php echo esc_url( get_preview_post_link( $p ) ); ?>" target="_blank">Xem trước</a> ·
							<a href="<?php echo esc_url( get_edit_post_link( $p->ID ) ); ?>">Sửa / Đăng</a>
						<?php endif; ?>
					</td>
				</tr>
			<?php endforeach; ?>
			</tbody>
		</table>
		<form method="post" style="margin-top:16px">
			<?php wp_nonce_field( 'fdbn_import', 'fdbn_nonce' ); ?>
			<?php submit_button( 'Tạo bản nháp', 'primary', 'submit', false, $core ? array() : array( 'disabled' => 'disabled' ) ); ?>
		</form>
		<?php if ( $n_old ) : ?>
			<form method="post" style="margin-top:12px;max-width:980px;padding:12px 16px;background:#fff8e5;border-left:4px solid #dba617">
				<?php wp_nonce_field( 'fdbn_update', 'fdbn_upd_nonce' ); ?>
				<p style="margin-top:0"><b><?php echo (int) $n_old; ?> bài</b> đang là bản nháp của phiên bản trước và chưa ai sửa. Bấm nút dưới đây để thay bằng phiên bản viết lại. Bản cũ được lưu trong mục <b>Bản sửa đổi</b> của bài; bài đã đăng hoặc đã sửa tay không bị đụng tới.</p>
				<?php submit_button( 'Cập nhật bản nháp lên phiên bản mới', 'secondary', 'submit_upd', false ); ?>
			</form>
		<?php endif; ?>
		<p style="max-width:980px;color:#50575e">Sau khi tạo: bấm <b>Xem trước</b> để đọc trên giao diện thật, sửa nếu cần, rồi bấm <b>Đăng</b> trong trang sửa bài.
		Có thể đổi ngày đăng trong trang sửa bài. Bản đồ sức khỏe tự gắn liên kết khi bài được đăng.</p>
	</div>
	<?php
}
