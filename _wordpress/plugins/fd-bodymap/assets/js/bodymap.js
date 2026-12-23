/* Bản đồ sức khỏe: chọn cơ quan hoặc thẻ chuyên đề, bảng chi tiết, đường nối, tìm nhanh. Không phụ thuộc thư viện. */
(function () {
  "use strict";
  var root = document.querySelector(".bm");
  if (!root) return;
  var raw = document.getElementById("bm-data");
  if (!raw) return;
  var DATA = JSON.parse(raw.textContent);
  var G = {}; DATA.groups.forEach(function (g) { G[g.slug] = g; });
  var COLORS = { "tieu-hoa-gan-mat-tuy": ["#EE7D1A", "#FFF1E3"], "tim-mach": ["#E5484D", "#FFECEE"], "ho-hap": ["#1E90D6", "#E6F3FC"], "noi-tiet-chuyen-hoa": ["#2F9A47", "#E9F7EA"], "co-xuong-khop": ["#8360D6", "#F1ECFD"], "than-kinh": ["#4A64EA", "#ECEFFE"], "da-lieu-benh-ly-khac": ["#D08E00", "#FFF6DC"], "than-tiet-nieu": ["#0E8C86", "#E2F6F4"] };
  var $ = function (s, r) { return (r || root).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || root).querySelectorAll(s)); };
  var NS = "http://www.w3.org/2000/svg";
  var panel = $("#bm-panel"), map = $(".bm-map"), svg = $(".bm-lines"), fig = $(".bm-figure"), cur = null;
  var mobile = function () { return matchMedia("(max-width:899px)").matches; };
  var calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function link(text, url, cls) { var a = el("a", cls, text); a.href = url; return a; }

  function select(slug, scroll) {
    if (!G[slug]) return;
    cur = slug;
    $$(".bm-card").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.group === slug ? "true" : "false"); });
    $$(".bm-zone").forEach(function (z) { z.classList.toggle("on", z.dataset.group === slug); z.setAttribute("aria-pressed", z.dataset.group === slug ? "true" : "false"); });
    fig.classList.add("bm-has-sel");
    $$("g", svg).forEach(function (l) { l.classList.toggle("on", l.dataset.group === slug); });
    renderPanel(G[slug]);
    if (scroll) panel.scrollIntoView({ behavior: calm ? "auto" : "smooth", block: "start" });
  }

  function renderPanel(g) {
    var col = COLORS[g.slug] || ["#1B6F9A", "#EEF6FC"];
    panel.hidden = false;
    panel.style.setProperty("--pc", col[0]); panel.style.setProperty("--pbg", col[1]);
    panel.textContent = "";
    panel.style.animation = "none"; void panel.offsetWidth; panel.style.animation = "";
    var h = el("div", "bm-ph");
    var ic = el("span", "ic"); ic.innerHTML = '<svg viewBox="0 0 48 48" aria-hidden="true"><use href="#bmi-' + g.icon + '"/></svg>'; h.appendChild(ic);
    var t = el("div"); var h3 = el("h3", "", g.name); h3.id = "bm-ph-t"; t.appendChild(h3); t.appendChild(el("p", "", g.description)); h.appendChild(t);
    h.appendChild(el("span", "bd" + (g.count > 0 ? "" : " soon"), g.count > 0 ? g.count + " bài đã đăng" : "Tra cứu theo triệu chứng"));
    panel.appendChild(h); panel.setAttribute("aria-labelledby", "bm-ph-t");
    var b = el("div", "bm-pb");
    function item(it) {
      var name = it.name || it.title;
      return link(name, it.url);
    }
    function column(title, items) {
      var c = el("div"); c.appendChild(el("h4", "", title));
      var ul = el("ul");
      items.forEach(function (it) { var li = el("li"); li.appendChild(item(it)); ul.appendChild(li); });
      c.appendChild(ul); return c;
    }
    /* Chỉ hiện cột có nội dung thật. */
    if (g.diseases.length) b.appendChild(column("Bệnh lý thường gặp", g.diseases));
    if (g.symptoms && g.symptoms.length) b.appendChild(column("Tra cứu theo triệu chứng", g.symptoms));
    if (g.topics.length) b.appendChild(column("Chuyên đề", g.topics));
    if (g.articles.length) b.appendChild(column("Bài viết mới", g.articles));
    panel.appendChild(b);
    var f = el("div", "bm-pf");
    f.appendChild(el("p", "", g.count > 0 ? "Thông tin để tham khảo, không thay thế khám trực tiếp." : "Nhóm này chưa có bài viết. Bạn có thể tra cứu theo triệu chứng để biết mức độ cần đi khám."));
    var acts = el("div", "acts");
    var back = el("button", "bm-btn ghost bm-back", "Quay lại bản đồ"); back.type = "button";
    back.addEventListener("click", function () { fig.scrollIntoView({ behavior: calm ? "auto" : "smooth", block: "start" }); });
    acts.appendChild(back);
    if (g.destination_url) acts.appendChild(link(g.destination_name || "Xem tất cả bài " + g.name.toLowerCase(), g.destination_url, "bm-btn"));
    f.appendChild(acts); panel.appendChild(f);
  }

  /* đường nối từ thẻ tới điểm neo trên hình; vẽ lại khi đổi kích thước */
  function drawLines() {
    svg.textContent = "";
    if (mobile()) return;
    var box = map.getBoundingClientRect();
    svg.setAttribute("viewBox", "0 0 " + box.width + " " + box.height);
    $$(".bm-card").forEach(function (c) {
      var a = document.getElementById("anchor-" + c.dataset.group); if (!a) return;
      var cr = c.getBoundingClientRect(), ar = a.getBoundingClientRect();
      var left = c.closest(".bm-col").classList.contains("l");
      var x1 = (left ? cr.right : cr.left) - box.left, y1 = cr.top + cr.height / 2 - box.top;
      var x2 = ar.left + ar.width / 2 - box.left, y2 = ar.top + ar.height / 2 - box.top;
      var dx = (x2 - x1) * 0.55;
      var col = (COLORS[c.dataset.group] || ["#1B6F9A"])[0];
      var g = document.createElementNS(NS, "g"); g.dataset.group = c.dataset.group;
      var p = document.createElementNS(NS, "path");
      p.setAttribute("d", "M" + x1 + " " + y1 + "C" + (x1 + dx) + " " + y1 + " " + (x2 - dx) + " " + y2 + " " + x2 + " " + y2);
      p.setAttribute("stroke", col);
      g.appendChild(p);
      [[x1, y1, 4], [x2, y2, 5]].forEach(function (d, i) {
        var dot = document.createElementNS(NS, "circle");
        dot.setAttribute("cx", d[0]); dot.setAttribute("cy", d[1]); dot.setAttribute("r", d[2]);
        dot.setAttribute("fill", i ? "#fff" : col); dot.setAttribute("stroke", col); dot.setAttribute("stroke-width", i ? 2.5 : 0); dot.setAttribute("class", "dot");
        g.appendChild(dot);
      });
      var ring = document.createElementNS(NS, "circle");
      ring.setAttribute("cx", x2); ring.setAttribute("cy", y2); ring.setAttribute("r", 7); ring.setAttribute("stroke", col); ring.setAttribute("class", "ring");
      g.appendChild(ring);
      if (cur === c.dataset.group) g.classList.add("on");
      svg.appendChild(g);
    });
  }
  function hover(slug, on) {
    $$('.bm-card[data-group="' + slug + '"]').forEach(function (c) { c.classList.toggle("hov", on); });
    $$("g", svg).forEach(function (l) { if (l.dataset.group === slug) l.classList.toggle("hov", on); });
  }

  $$(".bm-card").forEach(function (b) {
    b.setAttribute("aria-pressed", "false");
    b.setAttribute("aria-controls", "bm-panel");
    b.addEventListener("click", function (e) { e.preventDefault(); select(b.dataset.group, mobile()); });
    b.addEventListener("mouseenter", function () { hover(b.dataset.group, true); });
    b.addEventListener("mouseleave", function () { hover(b.dataset.group, false); });
  });
  $$(".bm-zone").forEach(function (z) {
    var g = G[z.dataset.group]; if (!g) return;
    z.setAttribute("role", "button"); z.setAttribute("tabindex", "0"); z.setAttribute("aria-label", g.name); z.setAttribute("aria-pressed", "false");
    z.addEventListener("click", function (e) { e.stopPropagation(); select(z.dataset.group, mobile()); });
    z.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); select(z.dataset.group, mobile()); } });
    z.addEventListener("mouseenter", function () { hover(z.dataset.group, true); });
    z.addEventListener("mouseleave", function () { hover(z.dataset.group, false); });
  });
  var rz; addEventListener("resize", function () { clearTimeout(rz); rz = setTimeout(drawLines, 120); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawLines);
  drawLines();
  if (!mobile()) select("tim-mach");

  /* tìm nhanh trên chỉ mục nội dung đã đăng (dữ liệu thật từ WordPress) */
  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d"); }
  function low(s) { return (s || "").toLowerCase().normalize("NFC"); }
  var INDEX = (DATA.index || []).map(function (x) { var s = x.n + " " + x.t + " " + (x.a || ""); return { n: x.n, u: x.u, t: x.t, k: norm(s), r: low(s) }; });
  /* khớp nguyên cụm có dấu lên trước, rồi cụm không dấu: gõ "bệnh trĩ" thì các bài chỉ có chữ "điều trị" xuống sau */
  function rank(x, raw, q) { return (x.u ? 4 : 0) + (x.r.indexOf(raw) >= 0 ? 2 : 0) + (x.k.indexOf(q) >= 0 ? 1 : 0); }
  $$(".bm-search").forEach(function (box) {
    var inp = $("input", box), ul = $(".bm-sug", box), timer, active = -1;
    function close() { ul.hidden = true; inp.setAttribute("aria-expanded", "false"); active = -1; }
    function run() {
      var raw = inp.value.trim(), q = norm(raw);
      ul.textContent = ""; active = -1;
      if (q.length < 2) { close(); return; }
      ul.hidden = false; inp.setAttribute("aria-expanded", "true");
      var li = el("li"); li.appendChild(el("div", "msg", "Đang tìm…")); ul.appendChild(li);
      clearTimeout(timer);
      timer = setTimeout(function () {
        ul.textContent = "";
        var words = q.split(/\s+/), seen = {};
        var out = INDEX.filter(function (x) {
          if (seen[x.n + x.u]) return false;
          for (var i = 0; i < words.length; i++) if (x.k.indexOf(words[i]) < 0) return false;
          seen[x.n + x.u] = 1; return true;
        }).sort(function (a, b) { return rank(b, low(raw), q) - rank(a, low(raw), q); }).slice(0, 8);
        if (!out.length) {
          var l = el("li"); var m = el("div", "msg", "Chưa có bài về “" + raw + "”. ");
          var s = link("Tìm trong toàn bộ trang", box.querySelector("form").action + "?s=" + encodeURIComponent(raw)); m.appendChild(s);
          l.appendChild(m); ul.appendChild(l); return;
        }
        out.forEach(function (x) {
          var l = el("li"); l.setAttribute("role", "option");
          var a = link(x.n, x.u); a.appendChild(el("span", "t", x.t)); l.appendChild(a);
          ul.appendChild(l);
        });
      }, 160);
    }
    function move(d) {
      var items = $$("a", ul); if (!items.length) return;
      active = (active + d + items.length) % items.length;
      items.forEach(function (a, i) { a.setAttribute("aria-selected", i === active ? "true" : "false"); });
      items[active].scrollIntoView({ block: "nearest" });
    }
    inp.addEventListener("input", run);
    inp.addEventListener("keydown", function (e) {
      if (e.key === "Escape") close();
      else if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
      else if (e.key === "Enter" && active >= 0) { var a = $$("a", ul)[active]; if (a) { e.preventDefault(); location.href = a.href; } }
    });
    box.addEventListener("focusout", function () { setTimeout(function () { if (!box.contains(document.activeElement)) close(); }, 150); });
  });
})();
