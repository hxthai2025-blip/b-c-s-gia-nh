</main>
<footer class="site-footer"><div class="wrap">
	<div class="foot-cols">
		<div>
			<a class="foot-logo" href="<?php echo esc_url( home_url( '/' ) ); ?>"><img src="<?php echo esc_url( get_template_directory_uri() . '/assets/logo-reversed.svg' ); ?>" width="40" height="40" alt=""><span>Family Doctor</span></a>
			<p>Hiểu đúng bệnh. Chăm sóc đúng cách.</p>
			<p style="margin-top:8px">Kiến thức sức khỏe tiếng Việt cho gia đình. Thông tin giáo dục sức khỏe, không thay thế khám bệnh.</p>
			<p style="margin-top:8px">Zalo: <a href="<?php echo esc_url( fd_zalo_url() ); ?>" rel="noopener"><?php echo esc_html( fd_zalo_display() ); ?></a></p>
		</div>
		<div>
			<h2>Tra cứu</h2>
			<ul>
				<li><a href="<?php echo esc_url( get_post_type_archive_link( 'benh_ly' ) ?: home_url( '/benh-ly/' ) ); ?>">Tra cứu bệnh lý</a></li>
				<li><a href="<?php echo esc_url( fd_symptom_tool_url() ?: home_url( '/trieu-chung/' ) ); ?>">Tra cứu triệu chứng</a></li>
				<li><a href="<?php echo esc_url( home_url( '/suc-khoe-gia-dinh/' ) ); ?>">Sức khỏe gia đình</a></li>
				<li><a href="<?php echo esc_url( home_url( '/kien-thuc-y-khoa/' ) ); ?>">Kiến thức y khoa</a></li>
				<li><a href="<?php echo esc_url( home_url( '/cong-cu-suc-khoe/' ) ); ?>">Công cụ sức khỏe</a></li>
			</ul>
		</div>
		<div>
			<h2>Về chúng tôi</h2>
			<ul>
				<li><a href="<?php echo esc_url( home_url( '/gioi-thieu/' ) ); ?>">Giới thiệu</a></li>
				<li><a href="<?php echo esc_url( home_url( '/doi-ngu-chuyen-mon/' ) ); ?>">Đội ngũ chuyên môn</a></li>
				<li><a href="<?php echo esc_url( home_url( '/quy-trinh-bien-tap/' ) ); ?>">Quy trình biên tập</a></li>
				<li><a href="<?php echo esc_url( home_url( '/chinh-sach-kiem-duyet-y-khoa/' ) ); ?>">Chính sách kiểm duyệt y khoa</a></li>
				<li><a href="<?php echo esc_url( home_url( '/lien-he/' ) ); ?>">Liên hệ</a></li>
			</ul>
		</div>
		<div>
			<h2>Chính sách</h2>
			<ul>
				<li><a href="<?php echo esc_url( home_url( '/chinh-sach-bien-tap/' ) ); ?>">Chính sách biên tập</a></li>
				<li><a href="<?php echo esc_url( home_url( '/chinh-sach-bao-mat/' ) ); ?>">Bảo mật</a></li>
				<li><a href="<?php echo esc_url( home_url( '/mien-tru-trach-nhiem/' ) ); ?>">Miễn trừ trách nhiệm</a></li>
				<li><a href="<?php echo esc_url( home_url( '/chinh-sach-su-dung-noi-dung/' ) ); ?>">Sử dụng nội dung</a></li>
				<li><a href="<?php echo esc_url( home_url( '/ung-ho/' ) ); ?>">Ủng hộ tác giả</a></li>
			</ul>
		</div>
	</div>
	<p class="foot-note"><b>Lưu ý y khoa:</b> nội dung chỉ nhằm mục đích giáo dục sức khỏe, không thay thế khám, chẩn đoán và điều trị. Khi có dấu hiệu nguy hiểm, gọi <b>115</b>.</p>
	<p style="margin-top:8px">© <?php echo esc_html( wp_date( 'Y' ) ); ?> Family Doctor · bacsi115.com</p>
</div></footer>
<?php wp_footer(); ?>
</body>
</html>
