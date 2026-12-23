<?php
/**
 * Video giới thiệu ở đầu trang chủ (30 giây, không lời, có nhạc nền).
 * Cách hiện: Giao diện → Tùy biến → Video mở đầu trang chủ. Nguồn dựng phim: _wordpress/video/.
 * Kịch bản nằm ngay trong khối để người đã xem không thấy khung video chớp lên rồi mới thu gọn.
 */
$fd_vm = fd_video_mode();
if ( 'off' === $fd_vm ) {
	return;
}
$fd_vu = static function ( $f ) {
	return esc_url( add_query_arg( 'ver', FD_VERSION, get_template_directory_uri() . '/assets/video/' . $f ) );
};
$fd_vi = static function ( $d, $kieu = 'none', $net = 'currentColor' ) {
	return '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" style="fill:' . $kieu . ';stroke:' . $net . '"><path d="' . $d . '"/></svg>';
};
$fd_phat = $fd_vi( 'M7 4.5v15l12-7.5z', 'currentColor' );
// phpcs:disable WordPress.Security.EscapeOutput -- địa chỉ đã qua esc_url, biểu tượng là chuỗi cố định ở trên.
?>
<section class="fdv" id="fdv" aria-label="Video giới thiệu Family Doctor" data-mode="<?php echo is_customize_preview() ? 'always' : esc_attr( $fd_vm ); ?>" data-ver="<?php echo esc_attr( FD_VIDEO_VER ); ?>" data-tt="nap">
<script data-no-optimize="1" data-no-defer="1">
(function(s){s.classList.add("js");try{if(s.dataset.mode==="first"&&localStorage.getItem("fdVideo")===s.dataset.ver)s.classList.add("gon")}catch(e){}})(document.getElementById("fdv"));
</script>
<div class="fdv-hop">
	<div class="fdv-khung">
		<picture>
			<source media="(max-width:767px) and (orientation:portrait)" srcset="<?php echo $fd_vu( 'gioi-thieu-doc.webp' ); ?>" width="1080" height="1350">
			<img src="<?php echo $fd_vu( 'gioi-thieu-ngang.webp' ); ?>" width="1920" height="1080" alt="" fetchpriority="high" decoding="async" data-no-lazy="1">
		</picture>
		<video muted playsinline preload="none" tabindex="-1" aria-describedby="fdv-mota" data-ngang="<?php echo $fd_vu( 'gioi-thieu-ngang.mp4' ); ?>" data-doc="<?php echo $fd_vu( 'gioi-thieu-doc.mp4' ); ?>"></video>
		<button class="fdv-to" type="button" data-v="phat" aria-label="Phát video giới thiệu"><?php echo $fd_phat; ?></button>
	</div>
	<div class="fdv-nut">
		<button type="button" data-v="phat"><span class="k-dung"><?php echo $fd_vi( 'M8.5 5v14M15.5 5v14' ); ?> Tạm dừng</span><span class="k-phat"><?php echo $fd_phat; ?> Phát</span><span class="k-lai"><?php echo fd_icon( 'refresh' ); ?> Xem lại</span></button>
		<button type="button" data-v="nhac"><span class="n-bat"><?php echo $fd_vi( 'M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0z' ); ?> Bật nhạc</span><span class="n-tat"><?php echo $fd_vi( 'M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM3 3l18 18' ); ?> Tắt nhạc</span></button>
		<button type="button" data-v="dong"><span class="d-dong"><?php echo fd_icon( 'x' ); ?> Đóng</span><span class="d-vao">Bắt đầu tra cứu</span></button>
	</div>
	<p class="sr-only" id="fdv-mota">Video 30 giây, không có lời nói, chỉ có nhạc nền. Mở đầu, người nhà nhắn tin hỏi về số đo huyết áp 168/95 và cơn đau bụng. Trang bacsi115.com giúp bạn: chọn một cơ quan trên Bản đồ sức khỏe để mở đúng bài cần đọc; nhập số đo huyết áp để biết nên làm gì; đánh dấu dấu hiệu để biết lúc nào tự chăm sóc tại nhà, lúc nào đi khám, lúc nào gọi 115; đọc hơn 40 bài viết dễ hiểu có ghi rõ tài liệu tham khảo. Đọc miễn phí, không quảng cáo thuốc. Thông tin để tham khảo, không thay thế việc khám bệnh.</p>
	<noscript><p><a href="<?php echo $fd_vu( 'gioi-thieu-ngang.mp4' ); ?>">Xem video giới thiệu (30 giây)</a></p></noscript>
</div>
<button class="fdv-mo" type="button" data-v="mo"><?php echo $fd_phat; ?> Xem video giới thiệu (30 giây)</button>
<script data-no-optimize="1" data-no-defer="1">
(function () {
	"use strict";
	var s = document.getElementById("fdv"), v = s.querySelector("video"), mo = s.querySelector(".fdv-mo"), nutPhat = s.querySelector(".fdv-nut [data-v=phat]");
	var doc = matchMedia("(max-width:767px) and (orientation:portrait)");
	var muon = false, thay = true, ghi = false; // muốn phát, khung đang nằm trong màn hình, đã ghi nhớ

	function tt(x) { s.setAttribute("data-tt", x); }
	function nho() {
		if (ghi || s.dataset.mode !== "first") return;
		ghi = true;
		try { localStorage.setItem("fdVideo", s.dataset.ver); } catch (e) {}
	}
	/* Chọn bản dọc cho điện thoại, bản ngang cho màn hình rộng. Hai bản trùng thời gian nên xoay máy vẫn xem tiếp được. */
	function nap() {
		var f = v.getAttribute(doc.matches ? "data-doc" : "data-ngang"), t = v.currentTime;
		if (v.getAttribute("src") === f) return;
		v.preload = "auto"; v.src = f;
		if (t > 0) v.addEventListener("loadedmetadata", function () { v.currentTime = t; }, { once: true });
	}
	function phat() {
		nap();
		var p = v.play();
		if (p && p.catch) p.catch(function () { if (v.paused) { muon = false; tt(v.currentTime > 0 ? "dung" : "cho"); } });
	}
	function dieu() {
		if (muon && thay && !document.hidden) { if (v.paused) phat(); }
		else if (!v.paused) v.pause();
	}
	function batTat() {
		if (!v.paused && s.getAttribute("data-tt") === "chay") { muon = false; v.pause(); return; }
		if (v.ended) v.currentTime = 0;
		muon = true; phat();
	}

	v.addEventListener("playing", function () { tt("chay"); });
	v.addEventListener("pause", function () { if (!v.ended) tt(v.currentTime > 0 ? "dung" : "cho"); });
	v.addEventListener("timeupdate", function () { if (v.currentTime >= 10) nho(); });
	v.addEventListener("ended", function () { muon = false; nho(); tt("het"); });
	v.addEventListener("error", function () { if (v.getAttribute("src")) { muon = false; v.removeAttribute("src"); tt("cho"); } });

	s.addEventListener("click", function (e) {
		var b = e.target.closest("[data-v]"), viec = b ? b.getAttribute("data-v") : (e.target === v ? "phat" : "");
		if (viec === "phat") batTat();
		else if (viec === "nhac") {
			v.muted = !v.muted;
			s.setAttribute("data-nhac", v.muted ? "0" : "1");
			if (!v.muted && v.paused) batTat();
		} else if (viec === "dong") {
			muon = false; v.pause(); nho();
			v.muted = true; s.setAttribute("data-nhac", "0");
			s.classList.add("gon"); window.scrollTo(0, 0); mo.focus({ preventScroll: true });
		} else if (viec === "mo") {
			s.classList.remove("gon");
			if (v.getAttribute("src")) v.currentTime = 0;
			muon = true; phat(); nutPhat.focus({ preventScroll: true });
		}
	});
	if (doc.addEventListener) doc.addEventListener("change", function () { if (v.getAttribute("src")) { var c = !v.paused; nap(); if (c) phat(); } });
	document.addEventListener("visibilitychange", dieu);

	/* Tự phát (không tiếng) sau khi trang tải xong; bỏ qua nếu máy đặt giảm chuyển động hoặc tiết kiệm dữ liệu. */
	function batDau() {
		if (s.classList.contains("gon") || v.getAttribute("src")) return;
		var mang = navigator.connection || {};
		if (matchMedia("(prefers-reduced-motion:reduce)").matches || mang.saveData || /2g/.test(mang.effectiveType || "")) { tt("cho"); return; }
		muon = true; dieu();
	}
	if ("IntersectionObserver" in window) {
		new IntersectionObserver(function (e) { thay = e[e.length - 1].intersectionRatio >= 0.35; if (v.getAttribute("src") || muon) dieu(); }, { threshold: [0, 0.35, 0.7] }).observe(s.querySelector(".fdv-khung"));
	}
	if (document.readyState === "complete") batDau(); else window.addEventListener("load", batDau);
})();
</script>
</section>
<?php // phpcs:enable ?>
