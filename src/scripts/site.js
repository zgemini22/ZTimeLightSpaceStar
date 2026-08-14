/* ZTimeLightSpace — chrome behaviour.
   Language and theme are applied by an inline <head> script before first
   paint; this file wires up the controls that change them. */
(function () {
  "use strict";

  var root = document.documentElement;
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } }
  };

  /* ── Language ─────────────────────────────────────────────────────── */

  function applyLang(lang) {
    root.setAttribute("data-lang", lang);
    root.setAttribute("lang", lang === "zh" ? "zh-Hans" : "en");
    document.querySelectorAll("[data-set-lang]").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.dataset.setLang === lang));
    });
    var t = document.querySelector("title[data-l-title]");
    if (t) { document.title = t.dataset[lang === "zh" ? "zh" : "en"] || document.title; }
    document.dispatchEvent(new CustomEvent("langchange", { detail: lang }));
  }

  document.querySelectorAll("[data-set-lang]").forEach(function (b) {
    b.addEventListener("click", function () {
      store.set("zt-lang", b.dataset.setLang);
      applyLang(b.dataset.setLang);
    });
  });

  /* ── Theme ────────────────────────────────────────────────────────── */

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) { meta.setAttribute("content", theme === "day" ? "#f5f2ea" : "#090c12"); }
    document.querySelectorAll("[data-set-theme]").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.dataset.setTheme === theme));
    });
  }

  document.querySelectorAll("[data-set-theme]").forEach(function (b) {
    b.addEventListener("click", function () {
      store.set("zt-theme", b.dataset.setTheme);
      applyTheme(b.dataset.setTheme);
    });
  });

  applyLang(root.getAttribute("data-lang") || "en");
  applyTheme(root.getAttribute("data-theme") === "day" ? "day" : "night");

  /* ── Menu (narrow screens) ────────────────────────────────────────── */

  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("topnav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.getAttribute("data-open") === "true";
      nav.setAttribute("data-open", String(!open));
      toggle.setAttribute("aria-expanded", String(!open));
    });
  }

  /* A hairline appears under the masthead only once the page has moved. */
  var onScroll = function () {
    document.body.classList.toggle("scrolled", window.scrollY > 8);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ── Copy-to-clipboard (checksums) ────────────────────────────────── */

  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var target = document.getElementById(btn.dataset.copy);
      if (!target) { return; }
      var text = (target.textContent || "").trim();
      var done = function () {
        var was = btn.textContent;
        btn.textContent = root.getAttribute("data-lang") === "zh" ? "已复制" : "Copied";
        setTimeout(function () { btn.textContent = was; }, 1600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () { /* denied */ });
      } else {
        var ta = document.createElement("textarea");
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand("copy"); done(); } finally { ta.remove(); }
      }
    });
  });
})();
