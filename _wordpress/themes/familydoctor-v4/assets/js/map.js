/* Bản đồ chín vùng của bụng: chọn vùng thì hiện các bài đã đăng của vùng đó. Không gọi dịch vụ ngoài. */
(function () {
  "use strict";
  var map = document.querySelector(".v4-map"), ans = document.getElementById("v4Ans"), raw = document.getElementById("v4Data");
  if (!map || !ans) return;
  var D = {};
  try { D = JSON.parse(raw ? raw.textContent : "{}") || {}; } catch (e) { D = {}; }
  var btns = map.querySelectorAll(".reg");
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x) n.textContent = x; return n; }
  function show(btn) {
    for (var i = 0; i < btns.length; i++) btns[i].setAttribute("aria-pressed", btns[i] === btn ? "true" : "false");
    var d = D[btn.getAttribute("data-k")];
    ans.textContent = "";
    if (d && d.items && d.items.length) {
      ans.className = "v4-ans";
      var pic = el("div", "pic"); pic.style.backgroundImage = "url(" + d.img + ")"; ans.appendChild(pic);
      var body = el("div", "body"); body.appendChild(el("h2", "", d.title)); body.appendChild(el("p", "", d.desc));
      var ul = el("ul");
      d.items.forEach(function (it) { var li = el("li"), a = el("a", "", it[0]); a.href = it[1]; li.appendChild(a); ul.appendChild(li); });
      body.appendChild(ul); ans.appendChild(body);
    } else {
      ans.className = "v4-ans empty";
      var b = el("div", "body"); b.appendChild(el("h2", "", btn.textContent.trim()));
      var p = el("p", "none"); p.appendChild(document.createTextNode("Chưa có bài cho vùng này. "));
      p.appendChild(el("b", "", "Nếu bạn đau dữ dội hoặc đột ngột, hãy gọi 115"));
      p.appendChild(document.createTextNode(" hoặc đến cấp cứu thay vì chờ đọc bài."));
      b.appendChild(p); ans.appendChild(b);
    }
  }
  for (var i = 0; i < btns.length; i++) (function (b) { b.addEventListener("click", function () { show(b); }); })(btns[i]);
  var first = map.querySelector('.reg[data-k="' + (map.getAttribute("data-first") || "") + '"]') || btns[0];
  if (first) show(first);
})();
