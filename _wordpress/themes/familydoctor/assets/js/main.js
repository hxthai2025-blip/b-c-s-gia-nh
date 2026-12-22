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

  var bpForm = $("#bpForm");
  if (bpForm) {
    var bp = function () {
      var s = parseInt($("#bpSys").value, 10), d = parseInt($("#bpDia").value, 10), o = $("#bpOut");
      if (!(s >= 60 && s <= 260 && d >= 30 && d <= 160 && s > d)) { show(o, "", "<b>Vui lòng nhập số hợp lệ. Số trên phải lớn hơn số dưới.</b>"); return; }
      // Phân loại theo AHA/ACC 2025 (mốc 130/80), khớp với bảng trong bài Tăng huyết áp.
      var name = (s >= 180 || d >= 120) ? "Mức tăng huyết áp nặng" : (s >= 140 || d >= 90) ? "Mức tăng huyết áp độ 2" :
        (s >= 130 || d >= 80) ? "Mức tăng huyết áp độ 1" : s >= 120 ? "Huyết áp tăng" : "Bình thường";
      // Lời khuyên theo mức độ cần đi khám.
      var R = (s >= 180 || d >= 110) ? ["Ngồi nghỉ 5 phút rồi đo lại. Nếu vẫn cao, đi khám ngay trong ngày. Nếu kèm đau ngực, khó thở, yếu liệt, nhìn mờ hoặc đau đầu dữ dội: gọi 115.", "bad"] :
        (s >= 160 || d >= 100) ? ["Nên đi khám sớm trong vài ngày tới để được đánh giá và điều trị.", "bad"] :
        (s >= 140 || d >= 90) ? ["Hãy đo lại vài lần vào những ngày khác nhau và đi khám để được đánh giá.", "bad"] :
        (s >= 130 || d >= 80) ? ["Hãy đo lại vài lần vào những ngày khác nhau. Nếu số trên vẫn từ 130 hoặc số dưới vẫn từ 80, đi khám để được đánh giá. Ăn nhạt, vận động đều, giảm cân nếu thừa cân.", "warn"] :
        s >= 120 ? ["Cao hơn mức bình thường nhưng chưa phải tăng huyết áp. Hãy ăn nhạt, vận động đều, giảm cân nếu thừa cân và đo lại thường xuyên hơn.", "warn"] :
        ["Tiếp tục ăn nhạt, vận động đều. Đo lại ít nhất mỗi năm.", "ok"];
      // Chỉ báo huyết áp thấp khi số trên không cao. Số trên cao mà số dưới thấp (ví dụ 185/55) phải xếp theo mức cao.
      var low = s < 90 || (d < 60 && s < 130);
      show(o, low ? "warn" : R[1],
        '<span class="muted">Kết quả đo</span><span class="big">' + s + "/" + d + "</span><b>" + (low ? "Huyết áp thấp" : name) + "</b>" +
        (low ? "<p>Huyết áp ở mức thấp. Nếu kèm chóng mặt, ngất, mệt lả, hãy đi khám.</p>" : "<p>" + R[0] + "</p>") +
        '<p class="muted" style="font-size:.9rem">Phân loại dành cho người lớn. Một lần đo chưa đủ để chẩn đoán; bác sĩ kết luận dựa trên nhiều lần đo.</p>');
    };
    bpForm.addEventListener("submit", function (e) { e.preventDefault(); bp(); }); bp();
  }
})();
