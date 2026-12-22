/* Family Doctor: menu, ô tìm kiếm và hai công cụ tính. Không dùng thư viện ngoài. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };

  var menuBtn = $("#menuBtn"), nav = $("#mainNav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
  }
  var sBtn = $("#searchBtn"), panel = $("#siteSearch");
  if (sBtn && panel) {
    sBtn.addEventListener("click", function () {
      var willOpen = panel.hasAttribute("hidden");
      if (willOpen) { panel.removeAttribute("hidden"); var i = $("input[type=search]", panel); if (i) i.focus(); }
      else { panel.setAttribute("hidden", ""); }
      sBtn.setAttribute("aria-expanded", String(willOpen));
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !panel.hasAttribute("hidden")) {
        panel.setAttribute("hidden", ""); sBtn.setAttribute("aria-expanded", "false"); sBtn.focus();
      }
    });
  }

  // Nút "Sao chép" (trang ủng hộ)
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".copy[data-copy]");
    if (!b) return;
    var t = b.getAttribute("data-copy"), old = b.textContent;
    var done = function () { b.textContent = "Đã sao chép"; setTimeout(function () { b.textContent = old; }, 1800); };
    if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(t).then(done, function () { window.prompt("Sao chép:", t); }); }
    else { window.prompt("Sao chép:", t); }
  });

  function fmt(n, d) { return n.toFixed(d).replace(".", ","); }
  function show(o, cls, html) { o.className = "out " + cls; o.innerHTML = html; }

  var bmiForm = $("#bmiForm");
  if (bmiForm) {
    var bmi = function () {
      var h = parseFloat($("#bmiH").value), w = parseFloat($("#bmiW").value), o = $("#bmiOut");
      if (!(h >= 100 && h <= 230 && w >= 25 && w <= 250)) { show(o, "", "<b>Vui lòng nhập chiều cao 100–230 cm và cân nặng 25–250 kg.</b>"); return; }
      var b = w / Math.pow(h / 100, 2), c, t, cls;
      if (b < 18.5) { c = "Thiếu cân"; t = "Nên trao đổi với bác sĩ hoặc chuyên gia dinh dưỡng để tìm nguyên nhân và cách tăng cân lành mạnh."; cls = "warn"; }
      else if (b < 23) { c = "Bình thường"; t = "Giữ chế độ ăn cân bằng và vận động đều để duy trì."; cls = "ok"; }
      else if (b < 25) { c = "Thừa cân"; t = "Nguy cơ tim mạch, đái tháo đường bắt đầu tăng. Điều chỉnh ăn uống, tăng vận động và đo vòng eo."; cls = "warn"; }
      else { c = "Béo phì"; t = "Nên khám để kiểm tra huyết áp, đường huyết, mỡ máu và được tư vấn giảm cân an toàn."; cls = "bad"; }
      var lo = fmt(18.5 * Math.pow(h / 100, 2), 1), hi = fmt(22.9 * Math.pow(h / 100, 2), 1);
      show(o, cls, '<span class="muted">BMI của bạn</span><span class="big">' + fmt(b, 1) + "</span><b>" + c + "</b><p>" + t + '</p><p class="muted" style="font-size:.9rem">Cân nặng trong khoảng bình thường với chiều cao này: ' + lo + "–" + hi + " kg.</p>");
    };
    bmiForm.addEventListener("submit", function (e) { e.preventDefault(); bmi(); }); bmi();
  }

  /* Huyết áp: phân loại AHA/ACC 2025, khớp với bảng trên trang và bài Tăng huyết áp. */
  var bpForm = $("#bpForm");
  if (bpForm) {
    var BP = [
      ["Bình thường", "Giữ thói quen ăn nhạt, vận động đều. Đo lại ít nhất mỗi năm một lần."],
      ["Huyết áp tăng", "Cao hơn mức bình thường nhưng chưa phải tăng huyết áp. Hãy ăn nhạt, vận động đều, giảm cân nếu thừa cân và đo lại thường xuyên hơn."],
      ["Mức tăng huyết áp độ 1", "Hãy đo lại vài lần vào những ngày khác nhau. Nếu số trên vẫn từ 130 hoặc số dưới vẫn từ 80, đi khám để được đánh giá. Nên khám sớm nếu bạn có bệnh tim mạch, đái tháo đường hoặc bệnh thận mạn."],
      ["Mức tăng huyết áp độ 2", "Hãy đo lại và đi khám sớm trong vài ngày tới. Ở mức này thường cần dùng thuốc cùng với thay đổi lối sống. Không tự mua thuốc huyết áp để uống."],
      ["Mức tăng huyết áp nặng", ""]
    ];
    var URGENT = "Ngồi nghỉ 5 phút rồi đo lại. Nếu vẫn cao, liên hệ bác sĩ hoặc đi khám trong ngày. Không tự uống thêm thuốc hạ áp, vì hạ quá nhanh cũng có thể gây hại.";
    var sysLv = function (s) { return s > 180 ? 4 : s >= 140 ? 3 : s >= 130 ? 2 : s >= 120 ? 1 : 0; };
    var diaLv = function (d) { return d > 120 ? 4 : d >= 90 ? 3 : d >= 80 ? 2 : 0; };
    var bpRows = [].slice.call(document.querySelectorAll(".bp-table tbody tr"));
    var mark = function (lv) { bpRows.forEach(function (r) { if (+r.dataset.lv === lv) r.setAttribute("aria-current", "true"); else r.removeAttribute("aria-current"); }); };
    var bp = function () {
      var s = parseInt($("#bpSys").value, 10), d = parseInt($("#bpDia").value, 10), o = $("#bpOut");
      o.hidden = false;
      if (!(s >= 60 && s <= 260 && d >= 30 && d <= 160 && s > d)) {
        mark(-1); show(o, "", "<b>Vui lòng nhập đủ hai số. Số trên từ 60 đến 260, số dưới từ 30 đến 160 và nhỏ hơn số trên.</b>"); return;
      }
      var a = sysLv(s), b = diaLv(d), lv = Math.max(a, b), low = s < 90;
      var urgent = s >= 180 || d >= 120; // bài viết: "từ 180/120 trở lên"
      var h = '<span class="muted">Kết quả đo</span><span class="big">' + s + "/" + d + ' <small>mmHg</small></span><b class="bp-lv">' + (low ? "Huyết áp thấp" : BP[lv][0]) + "</b>";
      if (!low && lv > 1 && a !== b) h += '<p class="muted">Tính theo ' + (a > b ? "số trên (" + s + ")" : "số dưới (" + d + ")") + " vì số này ở mức cao hơn.</p>";
      if (low) h += "<p>Số trên dưới 90 thường được xem là thấp. Nếu chóng mặt, mệt lả hoặc choáng khi đứng dậy, hãy đi khám. Nếu ngất, lơ mơ, vã mồ hôi lạnh: gọi 115.</p>";
      else h += "<p>" + (urgent ? URGENT : BP[lv][1]) + "</p>";
      if (!low && d < 60) h += "<p>Số dưới của bạn dưới 60. Nếu hay chóng mặt hoặc choáng khi đứng dậy, hãy báo bác sĩ, nhất là khi đang uống thuốc huyết áp.</p>";
      if (urgent) h += '<div class="bp-115"><b>Gọi 115 ngay, không chờ đo lại, nếu kèm:</b><ul><li>Đau ngực, khó thở</li><li>Yếu, liệt hoặc tê một bên người; méo miệng; nói khó</li><li>Lú lẫn, đau đầu dữ dội đột ngột, co giật</li><li>Nhìn mờ đột ngột</li></ul><a class="btn" href="tel:115">Gọi 115</a></div>';
      if (!urgent) h += '<p class="muted bp-end">Một lần đo chưa đủ để chẩn đoán. Bác sĩ kết luận dựa trên nhiều lần đo.</p>';
      show(o, low ? "bp-low" : "bp" + lv, h); mark(low ? -1 : lv);
    };
    bpForm.addEventListener("submit", function (e) { e.preventDefault(); bp(); });
  }
})();
