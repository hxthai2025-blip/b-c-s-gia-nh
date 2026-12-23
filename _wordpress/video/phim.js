/* Tua phim theo giây: window.tua(t). Mở phim.html?doc (dọc 4:5) hoặc ?ngang (16:9); thêm &t=12.5 để xem một khung, &chay để chạy thật. */
(function () {
  "use strict";
  var q = new URLSearchParams(location.search), doc = q.has("doc"), $ = function (s) { return document.querySelector(s); };
  document.body.className = doc ? "doc" : "ngang";
  var THEME = "../themes/familydoctor/assets/", BODY = "../plugins/fd-bodymap/assets/body.svg";

  // Thẻ chuyên đề quanh hình người: [mã vùng, tên, biểu tượng, màu, màu nhạt, bên, giây, ngang(x,y), dọc(x,y)]
  var THE = [
    ["than-kinh", "Thần kinh", "i-tk", "#4F6BED", "#93A5FF", "p", 8.1, [1580, 196], [742, 536]],
    ["ho-hap", "Hô hấp", "i-hh", "#2D9CDB", "#7CC8F2", "t", 8.4, [858, 350], [30, 668]],
    ["tim-mach", "Tim mạch", "i-tm", "#D93A40", "#FF8E92", "p", 8.7, [1580, 414], [742, 772]],
    ["tieu-hoa", "Tiêu hóa", "i-th", "#E9761C", "#FFB36E", "t", 9.0, [858, 610], [30, 900]],
    ["noi-tiet", "Nội tiết", "i-nt", "#2F9142", "#7FCF86", "p", 9.3, [1580, 632], [742, 1006]]
  ];
  var ANH = ["tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi", "dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri", "dot-quy-dau-hieu-be-fast-cap-cuu-phong-ngua", "roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri", "gut-con-cap-ha-acid-uric-dieu-tri-lau-dai",
    "cum-mua-trieu-chung-dieu-tri-phong-ngua", "gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day", "dau-that-lung-thoat-vi-dia-dem-khi-nao-can-chup-dieu-tri", "benh-than-man-sang-loc-egfr-acr-bao-ve-than", "hen-phe-quan-nguoi-lon-chan-doan-dieu-tri"];

  function go(b, so, t, tu, den) { // gõ từng chữ số
    var n = t < tu ? 0 : Math.min(so.length, 1 + Math.floor((t - tu) / 0.22)), tro = t >= tu - 0.35 && t < den;
    b.className = tro ? "tro" : "";
    b.innerHTML = so.slice(0, n) + (tro && Math.floor(t * 2.5) % 2 === 0 ? "<i></i>" : "");
  }
  var logoo, kc;
  var eio = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  var HH = null;
  window.tua = function (t) {
    if (!HH) { HH = document.getAnimations(); HH.forEach(function (a) { a.pause(); }); }
    HH.forEach(function (a) { a.currentTime = t * 1000; });
    go($("#sys"), "168", t, 12.75, 13.35); go($("#dia"), "95", t, 13.5, 14.1);
    // logo giữa màn hình thu về góc trên bên trái
    var k = eio((t - 6.78) / 0.62), L = $("#logo"), T = $("#ten2");
    L.style.transform = "translate(" + kc.x * k + "px," + kc.y * k + "px) scale(" + (1 + (kc.s - 1) * k) + ")";
    L.style.visibility = t > 7.42 ? "hidden" : "visible";
    T.style.opacity = 1 - eio((t - 6.72) / 0.32); T.style.transform = "translateY(" + 26 * eio((t - 6.72) / 0.32) + "px)";
  };

  var W = $("#cacthe");
  fetch(BODY).then(function (r) { return r.text(); }).then(function (s) {
    $("#nguoi").innerHTML = s;
    THE.forEach(function (d) {
      var e = document.createElement("div"), p = doc ? d[8] : d[7];
      e.className = "the no " + d[5] + (d[0] === "tim-mach" ? " chon" : " mo");
      e.style.cssText = (d[5] === "t" ? "left:" + p[0] + "px;" : "") + "top:" + p[1] + "px;--m:" + d[3] + ";--m1:" + d[4] + ";--t:" + d[6];
      e.innerHTML = '<span><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3.200" stroke-linecap="round" stroke-linejoin="round"><use href="#' + d[2] + '"/></svg></span>' + d[1];
      W.appendChild(e); d.el = e;
      var z = document.getElementById("zone-" + d[0]);
      z.style.setProperty("--m", d[3]);
      z.style.animation = "sang .7s ease " + (d[6] - 0.12) + "s both";
      [].forEach.call(z.querySelectorAll(".o"), function (o) {
        o.style.animation = "dap .6s ease-out " + (d[6] - 0.12) + "s both" + (d[0] === "tim-mach" ? ",tim .6s ease-in-out 10.05s 3 forwards" : "");
      });
    });
    [1, 2].forEach(function (c) {
      var o = $("#cot" + c); ANH.forEach(function (a, i) { if (i % 2 === c - 1) { var im = new Image(); im.src = THEME + "og/" + a + ".png"; o.appendChild(im); } });
    });
    return Promise.all([document.fonts.ready].concat([].map.call(document.images, function (i) { return i.decode ? i.decode() : 0; })));
  }).then(function () {
    return Promise.all(["400", "500", "600", "700"].map(function (w) { return document.fonts.load(w + " 40px 'Be Vietnam Pro'", "Hiểu đúng bệnh ăâđêôơư 0123"); }));
  }).then(function () {
    var san = $("#san").getBoundingClientRect(), L = $("#logo").getBoundingClientRect(), G = $(".goc svg").getBoundingClientRect();
    kc = { x: G.left - L.left, y: G.top - L.top, s: G.width / L.width };
    // đường nối từ cơ quan tới thẻ (đo lúc hình đã đứng yên)
    window.tua(9.95);
    var TIM = document.querySelector("#zone-tim-mach .o").getBoundingClientRect();
    [".cham", ".song"].forEach(function (s) { $(s).style.left = TIM.left + TIM.width / 2 + "px"; $(s).style.top = TIM.top + TIM.height / 2 + "px"; });
    var day = $("#day"), h = "", NS = document.getElementById("nguoi").getBoundingClientRect();
    day.setAttribute("viewBox", "0 0 " + san.width + " " + san.height);
    THE.forEach(function (d) {
      var OO = document.querySelectorAll("#zone-" + d[0] + " .o"), O = OO[d[0] === "noi-tiet" ? OO.length - 1 : 0].getBoundingClientRect(), C = d.el.getBoundingClientRect(), p = d[5] === "p";
      var x1 = p ? C.left - 4 : C.right + 4, y1 = C.top + C.height / 2, x2 = p ? O.right - 6 : O.left + 6, y2 = O.top + O.height / 2, m = (x1 + x2) / 2;
      h += '<path pathLength="1" class="' + (d[0] === "tim-mach" ? "" : "mo") + '" stroke="' + d[3] + '" style="--t:' + (d[6] - 0.05) + '" d="M' + x2 + " " + y2 + " C" + m + " " + y2 + "," + m + " " + y1 + "," + x1 + " " + y1 + '"/>';
    });
    day.innerHTML = h; HH = null;
    window.tua(parseFloat(q.get("t") || "0")); window.SAN_SANG = true;
    if (q.has("chay")) { var b = performance.now(); (function f() { window.tua(((performance.now() - b) / 1000) % 30); requestAnimationFrame(f); })(); }
  });
})();
