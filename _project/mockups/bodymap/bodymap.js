/* Body Map: chọn vùng hoặc thẻ để xem chuyên đề. Dữ liệu lấy từ #bm-data (bản thật: REST /wp-json/fdc/v1/bodymap). */
(function () {
  "use strict";
  var root = document.querySelector(".bm");
  if (!root) return;
  var DATA = JSON.parse(document.getElementById("bm-data").textContent);
  var G = {}; DATA.groups.forEach(function (g) { G[g.slug] = g; });
  var $ = function (s, r) { return (r || root).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || root).querySelectorAll(s)); };
  var panel = $("#bm-panel"), map = $(".bm-map"), svg = $(".bm-lines"), cur = null;
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function link(text, url, cls) { var a = el("a", cls, text); a.href = url; return a; }
  function badge(g) { return g.count > 0 ? g.count + " bài" : "Đang biên soạn"; }

  function select(slug, opts) {
    cur = slug; var g = G[slug];
    $$(".bm-card").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.group === slug ? "true" : "false"); });
    $$(".bm-zone").forEach(function (z) { z.classList.toggle("on", z.dataset.group === slug); });
    $(".bm-figure").classList.add("bm-has-sel");
    $$(".bm-lines g").forEach(function (l) { l.classList.toggle("on", l.dataset.group === slug); });
    renderPanel(g);
    if (opts && opts.scroll) panel.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth", block: "start" });
  }

  function renderPanel(g) {
    panel.hidden = false;
    panel.style.setProperty("--pc", g.color); panel.style.setProperty("--pbg", g.bg);
    panel.textContent = "";
    var h = el("div", "bm-ph");
    var ic = el("span", "ic"); ic.innerHTML = '<svg aria-hidden="true"><use href="#ico-' + g.icon + '"/></svg>'; h.appendChild(ic);
    var t = el("div"); var h3 = el("h3", "", g.name); h3.id = "bm-ph-t"; t.appendChild(h3); t.appendChild(el("p", "", g.description)); h.appendChild(t);
    var bd = el("span", "bd" + (g.count > 0 ? "" : " soon"), badge(g)); h.appendChild(bd); panel.appendChild(h);
    panel.setAttribute("aria-labelledby", "bm-ph-t");
    var b = el("div", "bm-pb");
    function col(title, items, render, empty) {
      var c = el("div"); c.appendChild(el("h4", "", title));
      var ul = el("ul");
      if (!items.length) { var li = el("li"); li.appendChild(el("span", "q", empty)); ul.appendChild(li); }
      items.forEach(function (it) { var li = el("li"); li.appendChild(render(it)); ul.appendChild(li); });
      c.appendChild(ul); return c;
    }
    function item(it) {
      if (it.url) return link(it.name || it.title, it.url);
      var s = el("span", "q", it.name || it.title); s.appendChild(el("em", "", "Đang biên soạn")); return s;
    }
    b.appendChild(col("Chuyên đề", g.topics, item, "Chưa có chuyên đề nào được đăng."));
    b.appendChild(col("Bệnh lý nổi bật", g.diseases, item, "Chưa có bệnh lý nào được đăng."));
    b.appendChild(col("Bài viết liên quan", g.articles, item, "Chưa có bài viết nào."));
    panel.appendChild(b);
    var f = el("div", "bm-pf");
    f.appendChild(el("p", "", g.count > 0 ? "Chỉ hiển thị bài đã đăng. Bệnh lý ghi “Đang biên soạn” chưa có bài và sẽ chỉ đăng sau khi bác sĩ duyệt." : "Chuyên đề này đang được biên soạn. Bài chỉ được đăng sau khi bác sĩ duyệt nội dung."));
    var acts = el("div"); acts.style.cssText = "display:flex;gap:10px;flex-wrap:wrap";
    var back = el("button", "bm-btn ghost bm-back", "Quay lại bản đồ"); back.type = "button";
    back.addEventListener("click", function () { $(".bm-figure").scrollIntoView({ behavior: "smooth", block: "start" }); });
    acts.appendChild(back);
    if (g.destination_url) { var all = link("Xem tất cả", g.destination_url, "bm-btn"); acts.appendChild(all); }
    f.appendChild(acts); panel.appendChild(f);
  }

  /* đường nối từ thẻ tới điểm neo trên hình (tính lại khi đổi kích thước) */
  function drawLines() {
    svg.textContent = ""; if (matchMedia("(max-width:899px)").matches) return;
    var box = map.getBoundingClientRect();
    svg.setAttribute("viewBox", "0 0 " + box.width + " " + box.height);
    $$(".bm-card").forEach(function (c) {
      var a = $("#anchor-" + c.dataset.group); if (!a) return;
      var cr = c.getBoundingClientRect(), ar = a.getBoundingClientRect();
      var left = c.closest(".bm-col").classList.contains("l");
      var x1 = (left ? cr.right : cr.left) - box.left, y1 = cr.top + cr.height / 2 - box.top;
      var x2 = ar.left + ar.width / 2 - box.left, y2 = ar.top + ar.height / 2 - box.top;
      var dx = (x2 - x1) * .5;
      var g = document.createElementNS("http://www.w3.org/2000/svg", "g"); g.dataset.group = c.dataset.group;
      var color = getComputedStyle(c).getPropertyValue("--c");
      var p = document.createElementNS("http://www.w3.org/2000/svg", "path");
      p.setAttribute("d", "M" + x1 + " " + y1 + "C" + (x1 + dx) + " " + y1 + " " + (x2 - dx) + " " + y2 + " " + x2 + " " + y2);
      p.setAttribute("stroke", color);
      var d1 = document.createElementNS("http://www.w3.org/2000/svg", "circle"); d1.setAttribute("cx", x1); d1.setAttribute("cy", y1); d1.setAttribute("r", 4.5); d1.setAttribute("fill", color);
      var d2 = d1.cloneNode(); d2.setAttribute("cx", x2); d2.setAttribute("cy", y2);
      g.appendChild(p); g.appendChild(d1); g.appendChild(d2); if (cur === c.dataset.group) g.classList.add("on");
      svg.appendChild(g);
    });
  }

  /* sự kiện */
  $$(".bm-card").forEach(function (b) { b.addEventListener("click", function () { select(b.dataset.group, { scroll: matchMedia("(max-width:899px)").matches }); }); });
  $$(".bm-zone").forEach(function (z) {
    z.setAttribute("role", "button"); z.setAttribute("tabindex", "0"); z.setAttribute("aria-label", G[z.dataset.group].name);
    z.addEventListener("click", function () { select(z.dataset.group, { scroll: matchMedia("(max-width:899px)").matches }); });
    z.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); select(z.dataset.group); } });
    var card = $('.bm-card[data-group="' + z.dataset.group + '"]');
    z.addEventListener("mouseenter", function () { if (card) card.style.boxShadow = "0 10px 26px rgba(13,46,79,.16)"; });
    z.addEventListener("mouseleave", function () { if (card) card.style.boxShadow = ""; });
  });
  var rz; addEventListener("resize", function () { clearTimeout(rz); rz = setTimeout(drawLines, 120); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawLines);
  drawLines();
  if (matchMedia("(min-width:900px)").matches) select("tieu-hoa-gan-mat-tuy");

  /* tìm kiếm nhanh: bản mẫu tìm trên dữ liệu trên trang; bản thật gọi /wp-json/fdc/v1/search */
  var index = [];
  DATA.groups.forEach(function (g) {
    index.push({ n: g.name, url: g.destination_url, t: "Chuyên đề", k: g.name });
    g.topics.concat(g.diseases, g.articles).forEach(function (x) { index.push({ n: x.name || x.title, url: x.url, t: g.name, k: (x.name || x.title) + " " + (x.keywords || "") }); });
  });
  DATA.popular.forEach(function (x) { index.push({ n: x.name, url: x.url, t: "Bệnh lý", k: x.name + " " + (x.keywords || "") }); });
  function norm(s) { return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d"); }
  $$(".bm-search").forEach(function (box) {
    var inp = $("input", box), ul = $(".bm-sug", box), timer;
    function run() {
      var q = norm(inp.value.trim()); ul.textContent = "";
      if (q.length < 2) { ul.hidden = true; return; }
      ul.hidden = false; var li = el("li"); li.appendChild(el("div", "msg", "Đang tìm…")); ul.appendChild(li);
      clearTimeout(timer);
      timer = setTimeout(function () {
        ul.textContent = ""; var seen = {}, out = index.filter(function (x) { var k = norm(x.k); if (k.indexOf(q) < 0 || seen[x.n]) return false; seen[x.n] = 1; return true; }).slice(0, 8);
        if (!out.length) { var l = el("li"); l.appendChild(el("div", "msg", "Chưa có bài về “" + inp.value.trim() + "”. Thử từ khóa ngắn hơn, ví dụ “trĩ” hoặc “trào ngược”.")); ul.appendChild(l); return; }
        out.forEach(function (x) { var l = el("li"); if (x.url) { var a = link(x.n, x.url); a.appendChild(el("span", "t", x.t)); l.appendChild(a); } else { var s = el("span", "x", x.n); s.appendChild(el("span", "t", "Đang biên soạn")); l.appendChild(s); } ul.appendChild(l); });
      }, 180);
    }
    inp.addEventListener("input", run);
    inp.addEventListener("keydown", function (e) { if (e.key === "Escape") { ul.hidden = true; } });
    box.addEventListener("focusout", function () { setTimeout(function () { if (!box.contains(document.activeElement)) ul.hidden = true; }, 120); });
  });
})();
