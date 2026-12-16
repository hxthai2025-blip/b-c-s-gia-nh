/* Công cụ tra cứu theo triệu chứng: chọn triệu chứng, đánh dấu biểu hiện, sắp xếp bệnh cảnh theo số đặc điểm khớp. */
(function () {
  "use strict";
  var root = document.querySelector(".fd-tc");
  if (!root) return;
  root.classList.add("js-tc");
  var danger = root.getAttribute("data-danger");
  var tabs = [].slice.call(root.querySelectorAll(".fd-tc-s"));
  var boxes = [].slice.call(root.querySelectorAll(".fd-tc-box"));
  function show(id, scroll) {
    var box = root.querySelector('.fd-tc-box[data-id="' + id + '"]');
    if (!box) return;
    tabs.forEach(function (t) { t.setAttribute("aria-selected", t.dataset.id === id ? "true" : "false"); });
    boxes.forEach(function (b) { b.classList.toggle("on", b === box); });
    if (history.replaceState) history.replaceState(null, "", "#" + id);
    if (scroll) box.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth", block: "start" });
  }
  tabs.forEach(function (t) { t.addEventListener("click", function (e) { e.preventDefault(); show(t.dataset.id, true); }); });

  boxes.forEach(function (box) {
    var list = box.querySelector(".fd-tc-list"), alert = box.querySelector(".fd-tc-alert");
    var items = [].slice.call(list.children);
    items.forEach(function (li, i) { li.dataset.i = i; });
    function update() {
      var on = [].slice.call(box.querySelectorAll("input:checked")).map(function (x) { return x.value; });
      var red = [].slice.call(box.querySelectorAll("input[data-red]:checked")).map(function (x) { return x.nextElementSibling.textContent; });
      alert.hidden = !red.length;
      if (red.length) {
        alert.innerHTML = "";
        var p = document.createElement("p"); p.style.margin = "0";
        p.innerHTML = "<strong>Bạn đã chọn dấu hiệu nguy hiểm:</strong> ";
        p.appendChild(document.createTextNode(red.join("; ") + ". Hãy gọi 115 hoặc đến cơ sở cấp cứu gần nhất ngay, không chờ xem có đỡ không."));
        alert.appendChild(p);
        var a = document.createElement("a"); a.className = "call"; a.href = "tel:115"; a.textContent = "Gọi 115"; alert.appendChild(a);
        if (danger) { var d = document.createElement("a"); d.href = danger; d.textContent = "Xem các dấu hiệu nguy hiểm"; d.style.marginLeft = "14px"; alert.appendChild(d); }
      }
      var scored = items.map(function (li) {
        var m = li.dataset.match.split(" "), n = m.filter(function (x) { return on.indexOf(x) >= 0; }).length;
        var mt = li.querySelector(".mt");
        li.classList.toggle("hit", n > 0); li.classList.toggle("dim", on.length > 0 && n === 0);
        mt.hidden = !n; mt.textContent = n ? "Khớp " + n + " đặc điểm bạn chọn" : "";
        var urgent = li.classList.contains("lv-115") && n > 0 ? 1 : 0;
        return { li: li, s: urgent * 100 + n };
      });
      scored.sort(function (a, b) { return b.s - a.s || a.li.dataset.i - b.li.dataset.i; });
      scored.forEach(function (x) { list.appendChild(x.li); });
    }
    box.addEventListener("change", update);
  });

  addEventListener("hashchange", function () {
    var id = (location.hash || "").slice(1);
    if (root.querySelector('.fd-tc-box[data-id="' + id + '"]')) show(id, true);
  });
  var start = (location.hash || "").slice(1);
  show(root.querySelector('.fd-tc-box[data-id="' + start + '"]') ? start : boxes[0].dataset.id, !!start);
})();
