/* Scripted Murder archive — browse, search, filter, sort.
   Reads /data/scripted-murder.json (produced from the source spreadsheet by
   tools/xlsx_to_json.py) and renders it client-side. Everything is local:
   no requests leave the page beyond that one file. */
(function () {
  "use strict";

  var root = document.documentElement;
  var mount = document.getElementById("archive");
  if (!mount) { return; }

  var q = document.getElementById("q");
  var sortSel = document.getElementById("sort");
  var yearSel = document.getElementById("year");
  var statusSel = document.getElementById("status");
  var tagBar = document.getElementById("tags");
  var countEl = document.getElementById("count");

  var STR = {
    en: {
      empty: "No entries match those filters.",
      failed: "Could not load the archive data file.",
      showing: function (n, t) { return n + " of " + t + " entries"; },
      players: "Players", hours: "Length", difficulty: "Difficulty",
      venue: "Venue", role: "Role", played: "Played", dm: "Host"
    },
    zh: {
      empty: "没有符合条件的记录。",
      failed: "未能加载档案数据文件。",
      showing: function (n, t) { return "共 " + t + " 条，显示 " + n + " 条"; },
      players: "人数", hours: "时长", difficulty: "难度",
      venue: "场馆", role: "角色", played: "游玩日期", dm: "主持人"
    }
  };

  var data = [];
  var tags = [];
  var active = { text: "", tags: [], year: "", status: "" };

  function lang() { return root.getAttribute("data-lang") === "zh" ? "zh" : "en"; }
  function t() { return STR[lang()]; }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function highlight(s) {
    var text = esc(s);
    if (!active.text) { return text; }
    var needle = active.text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    return text.replace(new RegExp(needle, "gi"), function (m) {
      return "<mark>" + m + "</mark>";
    });
  }

  function name(e) {
    // Prefer the reader's language, fall back to whichever title exists.
    return (lang() === "zh" ? (e.title || e.titleEn) : (e.titleEn || e.title)) || "—";
  }

  function haystack(e) {
    return [e.title, e.titleEn, e.role, e.venue, e.city, e.dm, e.notes,
            (e.genre || []).join(" ")].join(" ").toLowerCase();
  }

  function stars(r) {
    if (r == null || r === "") { return ""; }
    var n = Math.round(Number(r) * 2) / 2;
    if (isNaN(n)) { return ""; }
    var full = Math.floor(n);
    return "★".repeat(full) + (n % 1 ? "⯨" : "") + "☆".repeat(Math.max(0, 5 - Math.ceil(n)));
  }

  function bit(label, value) {
    if (!value && value !== 0) { return ""; }
    return "<span><b>" + esc(label) + "</b>" + highlight(value) + "</span>";
  }

  function render() {
    var s = t();
    var rows = data.filter(function (e) {
      if (active.text && haystack(e).indexOf(active.text.toLowerCase()) === -1) { return false; }
      if (active.year && String(e.date || "").slice(0, 4) !== active.year) { return false; }
      if (active.status && (e.status || "") !== active.status) { return false; }
      if (active.tags.length) {
        var g = e.genre || [];
        for (var i = 0; i < active.tags.length; i++) {
          if (g.indexOf(active.tags[i]) === -1) { return false; }
        }
      }
      return true;
    });

    var key = sortSel ? sortSel.value : "date-desc";
    rows.sort(function (a, b) {
      switch (key) {
        case "date-asc": return String(a.date || "").localeCompare(String(b.date || ""));
        case "rating-desc": return (Number(b.rating) || 0) - (Number(a.rating) || 0);
        case "title-asc": return name(a).localeCompare(name(b), lang() === "zh" ? "zh-Hans" : "en");
        default: return String(b.date || "").localeCompare(String(a.date || ""));
      }
    });

    if (countEl) { countEl.textContent = s.showing(rows.length, data.length); }

    if (!rows.length) {
      mount.innerHTML = '<p class="empty">' + esc(s.empty) + "</p>";
      return;
    }

    mount.innerHTML = rows.map(function (e) {
      var meta = [];
      if (e.rating) { meta.push('<span class="rating">' + stars(e.rating) + "</span>"); }
      if (e.date) { meta.push(esc(e.date)); }
      return '<article class="entry">' +
        '<div class="name">' + highlight(name(e)) +
          (e.titleEn && e.title && lang() === "zh" ? "" : "") + "</div>" +
        '<div class="meta">' + meta.join(" &nbsp; ") + "</div>" +
        '<div class="row">' +
          bit(s.players, e.players) +
          bit(s.hours, e.duration) +
          bit(s.difficulty, e.difficulty) +
          bit(s.role, e.role) +
          bit(s.venue, [e.venue, e.city].filter(Boolean).join(" · ")) +
          bit(s.dm, e.dm) +
          ((e.genre || []).length
            ? "<span>" + e.genre.map(function (g) { return highlight(g); }).join(" / ") + "</span>"
            : "") +
        "</div>" +
        (e.notes ? '<div class="note-text">' + highlight(e.notes) + "</div>" : "") +
        "</article>";
    }).join("");
  }

  function buildFacets() {
    var seen = {}, years = {}, statuses = {};
    data.forEach(function (e) {
      (e.genre || []).forEach(function (g) { if (g) { seen[g] = (seen[g] || 0) + 1; } });
      var y = String(e.date || "").slice(0, 4);
      if (/^\d{4}$/.test(y)) { years[y] = true; }
      if (e.status) { statuses[e.status] = true; }
    });
    tags = Object.keys(seen).sort(function (a, b) { return seen[b] - seen[a]; });

    if (tagBar) {
      tagBar.innerHTML = tags.map(function (g) {
        return '<button type="button" class="tag" aria-pressed="false" data-tag="' +
          esc(g) + '">' + esc(g) + " <span>" + seen[g] + "</span></button>";
      }).join("");
      tagBar.addEventListener("click", function (ev) {
        var b = ev.target.closest("[data-tag]");
        if (!b) { return; }
        var g = b.dataset.tag;
        var i = active.tags.indexOf(g);
        if (i === -1) { active.tags.push(g); } else { active.tags.splice(i, 1); }
        b.setAttribute("aria-pressed", String(i === -1));
        render();
      });
    }

    if (yearSel) {
      Object.keys(years).sort().reverse().forEach(function (y) {
        var o = document.createElement("option");
        o.value = y; o.textContent = y;
        yearSel.appendChild(o);
      });
    }
    if (statusSel) {
      Object.keys(statuses).sort().forEach(function (st) {
        var o = document.createElement("option");
        o.value = st; o.textContent = st;
        statusSel.appendChild(o);
      });
    }
  }

  if (q) {
    q.addEventListener("input", function () { active.text = q.value.trim(); render(); });
  }
  if (sortSel) { sortSel.addEventListener("change", render); }
  if (yearSel) { yearSel.addEventListener("change", function () { active.year = yearSel.value; render(); }); }
  if (statusSel) { statusSel.addEventListener("change", function () { active.status = statusSel.value; render(); }); }
  document.addEventListener("langchange", render);

  fetch("/data/scripted-murder.json", { cache: "no-cache" })
    .then(function (r) { if (!r.ok) { throw new Error(r.status); } return r.json(); })
    .then(function (json) {
      data = Array.isArray(json) ? json : (json.entries || []);
      if (json && json.sample) {
        var banner = document.getElementById("sample-banner");
        if (banner) { banner.hidden = false; }
      }
      buildFacets();
      render();
    })
    .catch(function () {
      mount.innerHTML = '<p class="empty">' + esc(t().failed) + "</p>";
    });
})();
