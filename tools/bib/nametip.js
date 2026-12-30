/* A person's full name over his link (nametip.py, STYLE 3). */
(function () {
  var tip, on = null, timer = 0, held = false, files = {};
  var css = document.createElement("style");
  css.textContent = ".nmt{position:absolute;z-index:60;max-width:min(24rem,90vw);padding:.3em .6em;border-radius:4px;" +
    "background:var(--ink,#222);color:var(--bg,#fff);font-size:.85rem;line-height:1.35;pointer-events:none}" +
    "a.nm{-webkit-touch-callout:none}";
  document.head.appendChild(css);
  function link(t) { return t && t.closest ? t.closest('a.nm[href*="#"]') : null; }
  function key(a) {
    return decodeURIComponent(a.getAttribute("href").split("#").pop()).replace(/~.*$/, "").replace(/-y\d{4}$/, "");
  }
  function get(k) {
    var c = /^[a-z]/.test(k) ? k[0] : "_";
    files[c] = files[c] || fetch("tips/" + c + ".json").then(function (r) { if (!r.ok) throw r; return r.json(); })
      .catch(function () { delete files[c]; return {}; });
    return files[c];
  }
  function show(a) {
    on = a;
    var k = key(a);
    get(k).then(function (d) {
      if (on !== a || !d[k]) return;
      if (!tip) { tip = document.createElement("div"); tip.className = "nmt"; tip.id = "nmt"; tip.setAttribute("role", "tooltip"); document.body.appendChild(tip); }
      tip.textContent = d[k];
      tip.hidden = false;
      a.setAttribute("aria-describedby", "nmt");
      var r = a.getClientRects()[0] || a.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
      var left = Math.min(Math.max(8, r.left), document.documentElement.clientWidth - w - 8);
      var top = r.top - h - 6 < 4 ? r.bottom + 6 : r.top - h - 6;
      tip.style.left = Math.max(8, left) + window.pageXOffset + "px";
      tip.style.top = top + window.pageYOffset + "px";
    });
  }
  function hide() {
    clearTimeout(timer);
    if (on) on.removeAttribute("aria-describedby");
    on = null;
    if (tip) tip.hidden = true;
  }
  document.addEventListener("pointerover", function (e) {
    var a = e.pointerType === "mouse" && link(e.target);
    if (!a || a === on) return;
    hide(); timer = setTimeout(function () { show(a); }, 150);
  });
  document.addEventListener("pointerout", function (e) {
    var a = e.pointerType === "mouse" && link(e.target);
    if (a && !a.contains(e.relatedTarget)) hide();
  });
  document.addEventListener("focusin", function (e) { var a = link(e.target); if (a && a.matches(":focus-visible")) show(a); });
  document.addEventListener("focusout", function (e) { if (link(e.target)) hide(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") hide(); });
  document.addEventListener("pointerdown", function (e) {
    held = false;
    if (e.pointerType === "mouse") return;
    hide();
    var a = link(e.target);
    if (a) timer = setTimeout(function () { held = true; show(a); }, 300);
  });
  document.addEventListener("pointercancel", hide);
  document.addEventListener("pointerup", function (e) { if (e.pointerType !== "mouse") { clearTimeout(timer); if (held) setTimeout(hide, 1500); } });
  document.addEventListener("contextmenu", function (e) { if (held && link(e.target)) e.preventDefault(); });
  document.addEventListener("click", function (e) { if (held && link(e.target)) { e.preventDefault(); held = false; } }, true);
})();
