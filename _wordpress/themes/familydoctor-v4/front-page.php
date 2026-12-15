<?php
/**
 * Trang chủ v4: bản đồ chín vùng của bụng, chuyên đề, bài mới, dải 115, quy trình, tác giả.
 * Mọi liên kết và tiêu đề lấy từ bài đã đăng thật; không có bài thì mục tự ẩn.
 */
get_header();

$fd4_regions = fd4_regions();
$fd4_img     = function ( $f ) {
	return esc_url( home_url( '/assets/img/' . $f ) );
};

$fd4_topics = array(
	array(
		'title' => 'Trào ngược dạ dày – thực quản',
		'text'  => 'Phân biệt với viêm loét dạ dày, dùng thuốc đúng cách, ăn uống, và khi nào nên nghĩ tới phẫu thuật.',
		'img'   => 'gerd/gerd-giai-phau-trao-nguoc-co-nhan.webp',
		'link'  => 'gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day',
		'slugs' => array( 'gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day', 'trao-nguoc-da-day-nen-an-gi-kieng-gi', 'gerd-khang-tri-uong-thuoc-trao-nguoc-khong-khoi', 'thuoc-dieu-tri-trao-nguoc-da-day-cach-dung-ppi', 'phau-thuat-trao-nguoc-da-day-khi-nao-can', 'barrett-thuc-quan-la-gi-nguy-co-ung-thu-theo-doi' ),
		'big'   => true,
	),
	array(
		'title' => 'Sỏi mật và túi mật',
		'text'  => 'Sỏi nào cần mổ, sỏi nào chỉ cần theo dõi.',
		'img'   => 'soi-tui-mat/soi-tui-mat-giai-phau.webp',
		'link'  => 'soi-tui-mat-nguyen-nhan-trieu-chung-dieu-tri',
		'slugs' => array( 'soi-tui-mat-nguyen-nhan-trieu-chung-dieu-tri' ),
	),
	array(
		'title' => 'Trĩ và rò hậu môn',
		'text'  => 'Đi ngoài ra máu, phân độ trĩ, chăm sóc khi mang thai và sau mổ.',
		'img'   => 'ro-hau-mon/infographic-ro-hau-mon.webp',
		'link'  => 'benh-tri-la-gi-nguyen-nhan-trieu-chung-dieu-tri',
		'slugs' => array( 'benh-tri-la-gi-nguyen-nhan-trieu-chung-dieu-tri', 'dau-hieu-benh-tri-di-ngoai-ra-mau', 'dieu-tri-benh-tri-tai-nha-an-uong-sinh-hoat-thuoc', 'phan-biet-tri-noi-tri-ngoai-tri-hon-hop', 'phan-do-tri-goligher-chan-doan-benh-tri', 'phuong-phap-dieu-tri-benh-tri-longo-laser-phau-thuat', 'benh-tri-khi-mang-thai-tri-ngoai-tac-mach', 'ro-hau-mon-mach-luon' ),
	),
);

$fd4_new_slugs = array( 'soi-tui-mat-nguyen-nhan-trieu-chung-dieu-tri', 'benh-tri-khi-mang-thai-tri-ngoai-tac-mach', 'barrett-thuc-quan-la-gi-nguy-co-ung-thu-theo-doi', 'ro-hau-mon-mach-luon' );
$fd4_new       = array();
foreach ( $fd4_new_slugs as $fd4_s ) {
	$fd4_p = fd4_find( $fd4_s );
	if ( $fd4_p ) {
		$fd4_new[] = $fd4_p;
	}
}

$fd4_team = null;
$fd4_uid  = function_exists( 'fdc_option' ) ? (int) fdc_option( 'default_reviewer', 0 ) : 0;
if ( $fd4_uid && function_exists( 'fdc_person' ) ) {
	$fd4_team = fdc_person( $fd4_uid );
}
$fd4_first = $fd4_regions ? ( isset( $fd4_regions['hsp'] ) ? 'hsp' : key( $fd4_regions ) ) : '';
?>
<section class="v4-hero" aria-labelledby="v4-h1"><div class="wrap v4-hero-grid">
	<div class="v4-txt">
		<h1 id="v4-h1">Bạn khó chịu ở vùng nào của bụng?</h1>
		<p class="v4-lead">Chạm vào vùng đó trên hình. Bạn sẽ thấy các bài đã có, viết bằng lời dễ hiểu, kèm dấu hiệu cho biết khi nào cần đi khám.</p>
		<div class="v4-ans" id="v4Ans" aria-live="polite"></div>
		<?php if ( $fd4_team ) : ?>
		<p class="v4-by">Mọi bài do <b><?php echo esc_html( $fd4_team['name'] ); ?></b><?php echo fdc_person_affiliation( $fd4_team ) ? ', ' . esc_html( fdc_person_affiliation( $fd4_team ) ) : ''; ?> biên soạn.</p>
		<?php endif; ?>
	</div>
	<div class="v4-mapbox">
		<div class="v4-map" role="group" aria-label="Bản đồ chín vùng của bụng" data-first="<?php echo esc_attr( $fd4_first ); ?>">
			<svg viewBox="0 0 400 470" fill="none" aria-hidden="true">
				<defs><linearGradient id="v4fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FC4E6" stop-opacity="0"/><stop offset=".18" stop-color="#7FC4E6"/></linearGradient></defs>
				<path class="draw" d="M74 20C62 96 58 176 64 248C70 318 84 378 126 446H274C316 378 330 318 336 248C342 176 338 96 326 20" stroke="url(#v4fade)" stroke-width="2.2" stroke-linecap="round"/>
				<path class="draw" d="M80 190C96 136 150 94 200 84C250 94 304 136 320 190M90 352C118 370 154 388 178 398M310 352C282 370 246 388 222 398" stroke="#5F92BA" stroke-width="2" stroke-linecap="round" opacity=".75"/>
				<circle class="draw" cx="200" cy="228" r="6" stroke="#5F92BA" stroke-width="2"/>
				<g class="plane" stroke="#4F7FA6" stroke-width="1.6" stroke-dasharray="5 6"><path d="M163 64V372M237 64V372"/><path d="M60 192H340M64 272H336"/></g>
			</svg>
			<span class="side l" aria-hidden="true">trái của bạn</span><span class="side r" aria-hidden="true">phải của bạn</span>
			<div class="grid">
			<?php
			$fd4_grid = array(
				'hst' => 'Hạ sườn trái', 'tv' => 'Thượng vị', 'hsp' => 'Hạ sườn phải',
				'hl'  => 'Hông trái', 'qr' => 'Quanh rốn', 'hp' => 'Hông phải',
				'hct' => 'Hố chậu trái', 'hv' => 'Hạ vị', 'hcp' => 'Hố chậu phải',
			);
			foreach ( $fd4_grid as $fd4_k => $fd4_n ) :
				?>
				<button class="reg<?php echo isset( $fd4_regions[ $fd4_k ] ) ? ' has' : ''; ?>" type="button" data-k="<?php echo esc_attr( $fd4_k ); ?>" aria-pressed="false"><?php echo esc_html( $fd4_n ); ?></button>
			<?php endforeach; ?>
			</div>
			<div class="low"><button class="reg<?php echo isset( $fd4_regions['hm'] ) ? ' has' : ''; ?>" type="button" data-k="hm" aria-pressed="false">Hậu môn – trực tràng</button></div>
		</div>
		<p class="v4-legend"><i></i>Bốn đường chia bụng thành chín vùng, như bác sĩ vẫn dùng khi khám.<br>Chấm sáng là vùng đã có bài.</p>
	</div>
</div></section>
<script type="application/json" id="v4Data"><?php echo wp_json_encode( $fd4_regions, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ); // phpcs:ignore WordPress.Security.EscapeOutput ?></script>

<section class="v4-sec" aria-labelledby="v4-cd"><div class="wrap">
	<h2 class="v4-t" id="v4-cd">Ba chuyên đề đang được viết đầy đủ</h2>
	<p class="v4-sub">Mỗi chuyên đề đi từ dấu hiệu đầu tiên tới điều trị và chăm sóc sau đó.</p>
	<div class="v4-topics">
	<?php
	foreach ( $fd4_topics as $fd4_t ) :
		$fd4_lp = fd4_find( $fd4_t['link'] );
		if ( ! $fd4_lp ) {
			continue;
		}
		$fd4_n = fd4_count( $fd4_t['slugs'] );
		?>
		<a class="v4-tp<?php echo ! empty( $fd4_t['big'] ) ? ' big' : ''; ?>" href="<?php echo esc_url( get_permalink( $fd4_lp ) ); ?>">
			<div class="im"><img src="<?php echo $fd4_img( $fd4_t['img'] ); // phpcs:ignore WordPress.Security.EscapeOutput ?>" alt="" loading="lazy" width="1200" height="800"></div>
			<div class="tx"><h3><?php echo esc_html( $fd4_t['title'] ); ?></h3><p><?php echo esc_html( $fd4_t['text'] ); ?></p><span class="n"><?php echo esc_html( $fd4_n ); ?> bài</span></div>
		</a>
	<?php endforeach; ?>
	</div>
</div></section>

<?php if ( $fd4_new ) : ?>
<section class="v4-sec v4-soft" aria-labelledby="v4-moi"><div class="wrap">
	<h2 class="v4-t" id="v4-moi">Mới đăng</h2>
	<p class="v4-sub">Mỗi bài ghi rõ tác giả, ngày đăng và tài liệu tham khảo ở cuối bài.</p>
	<ul class="v4-idx">
	<?php foreach ( $fd4_new as $fd4_p ) : ?>
		<li><a href="<?php echo esc_url( get_permalink( $fd4_p ) ); ?>"><time datetime="<?php echo esc_attr( get_the_date( 'c', $fd4_p ) ); ?>"><?php echo esc_html( get_the_date( 'd/m/Y', $fd4_p ) ); ?></time><span><b><?php echo esc_html( get_the_title( $fd4_p ) ); ?></b></span></a></li>
	<?php endforeach; ?>
	</ul>
	<a class="v4-more" href="<?php echo esc_url( home_url( '/kien-thuc-tieu-hoa/' ) ); ?>">Xem toàn bộ kiến thức tiêu hóa</a>
</div></section>
<?php endif; ?>

<?php
// Danh sách dấu hiệu cấp cứu chưa được bác sĩ xác nhận: khách truy cập KHÔNG thấy.
// Chỉ quản trị viên đang đăng nhập thấy để duyệt. Bật cho mọi người bằng add_filter( 'fd4_show_urgent', '__return_true' ) sau khi bác sĩ đồng ý.
if ( apply_filters( 'fd4_show_urgent', false ) || current_user_can( 'manage_options' ) ) :
	?>
<section class="v4-sec v4-urgent" id="khong-nen-cho" aria-labelledby="v4-115"><div class="wrap v4-urgent-grid">
	<p class="v4-big115" aria-hidden="true">115</p>
	<div>
		<h2 id="v4-115">Những lúc không nên chờ đọc bài</h2>
		<p class="intro">Gọi 115 hoặc đến khoa cấp cứu gần nhất ngay khi có một trong các dấu hiệu sau.</p>
		<ul>
			<li>Đau bụng dữ dội, đột ngột hoặc tăng dần</li>
			<li>Nôn ra máu, đi ngoài phân đen</li>
			<li>Bụng cứng, chướng nhanh kèm sốt</li>
			<li>Vàng da, vàng mắt kèm đau và sốt</li>
			<li>Khó thở, đau ngực</li>
			<li>Ngất, lơ mơ, khó đánh thức</li>
		</ul>
		<?php if ( ! apply_filters( 'fd4_show_urgent', false ) ) : ?><span class="v4-pending">Chỉ quản trị viên thấy mục này. Đang chờ bác sĩ xác nhận danh sách trước khi hiện cho khách truy cập.</span><?php endif; ?>
	</div>
</div></section>
<?php endif; ?>

<section class="v4-sec" aria-labelledby="v4-qt"><div class="wrap">
	<h2 class="v4-t" id="v4-qt">Một bài được làm như thế nào</h2>
	<p class="v4-sub">Bốn bước, theo đúng thứ tự, với mọi bài.</p>
	<ol class="v4-steps">
		<li><b>Tìm khuyến cáo mới nhất</b><p>Dựa trên hướng dẫn của hội chuyên ngành, ghi năm và mức bằng chứng.</p></li>
		<li><b>Kiểm tra nguồn</b><p>Mỗi tài liệu được mở ra đối chiếu. Không có nguồn thì không đưa vào bài.</p></li>
		<li><b>Bác sĩ đọc và sửa</b><p>Bác sĩ đọc từng câu và chỉ cho đăng khi đã đồng ý.</p></li>
		<li><b>Ghi ngày và hẹn xem lại</b><p>Bài có ngày đăng và ngày dự kiến cập nhật khi có khuyến cáo mới.</p></li>
	</ol>
</div></section>

<?php if ( $fd4_team ) : ?>
<section class="v4-author" aria-labelledby="v4-tg"><div class="wrap v4-author-in">
	<h2 id="v4-tg">Một bác sĩ ngoại khoa, viết cho người bệnh</h2>
	<p class="who"><?php echo esc_html( $fd4_team['name'] ); ?><?php echo fdc_person_affiliation( $fd4_team ) ? ', ' . esc_html( fdc_person_affiliation( $fd4_team ) ) : ''; ?>.</p>
	<p>Family Doctor giải thích bệnh tiêu hóa, gan mật và hậu môn – trực tràng bằng lời mà người bệnh và bác sĩ trẻ đều đọc được.</p>
	<p><a href="<?php echo esc_url( home_url( '/quy-trinh-bien-tap/' ) ); ?>">Đọc quy trình biên tập</a> &nbsp; <a href="<?php echo esc_url( fd_zalo_url() ); ?>" rel="noopener">Hỏi bác sĩ qua Zalo</a></p>
</div></section>
<?php endif; ?>
<?php get_footer(); ?>
