#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the static site into dist/.

    python3 build.py [--out dist]

No dependencies beyond the standard library. Every page carries both
languages; the stylesheet reveals one, so switching is instant and works from
any page without a second copy of the site.
"""

import argparse
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

import structure  # noqa: E402  (src/structure.py — the site outline)
from content import PAGES  # noqa: E402

SITE_NAME = "ZTimeLightSpace"
STAR = "\N{GLOWING STAR}"
AUTHOR = "Shengxing Zhang"
BUILT = date.today().isoformat()

HERO = {
    "en": "Time, light, and space were never three things.",
    "zh": "时间、光与空间，从来不是三样东西。",
}

T = {
    "tagline": {"en": "Shengxing Zhang", "zh": "张圣兴"},
    "menu": {"en": "Menu", "zh": "菜单"},
    "skip": {"en": "Skip to content", "zh": "跳到正文"},
    "prev": {"en": "Previous", "zh": "上一篇"},
    "next": {"en": "Next", "zh": "下一篇"},
    "read_on": {"en": "Also here", "zh": "同一栏目"},
    "explore": {"en": "The five rooms", "zh": "五个房间"},
    "license_note": {
        "en": "PolyForm Noncommercial License 1.0.0",
        "zh": "PolyForm 非商业许可协议 1.0.0",
    },
    "theme_night": {"en": "Night", "zh": "夜"},
    "theme_day": {"en": "Day", "zh": "昼"},
    "not_found": {"en": "Nothing here", "zh": "这里什么也没有"},
    "not_found_body": {
        "en": "That address doesn't exist. Everything the site holds is one "
              "click away in the menu above.",
        "zh": "这个地址不存在。本站的全部内容，都在上方的菜单里，一次点击可达。",
    },
}


def bi(key: str) -> str:
    return (f'<span data-l="en">{T[key]["en"]}</span>'
            f'<span data-l="zh">{T[key]["zh"]}</span>')


def lit(en: str, zh: str) -> str:
    return f'<span data-l="en">{en}</span><span data-l="zh">{zh}</span>'


def both(en: str, zh: str, tag: str = "div") -> str:
    return f'<{tag} data-l="en">{en}</{tag}><{tag} data-l="zh">{zh}</{tag}>'


def esc(s) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def lede_of(node):
    return PAGES.get(node.content_key, {}).get("lede", {"en": "", "zh": ""})


# ── Chrome ──────────────────────────────────────────────────────────────

BOOT = """
(function(){var d=document.documentElement,g=function(k){try{return localStorage.getItem(k)}catch(e){return null}};
var l=g('zt-lang');if(!l){l=(navigator.language||'en').toLowerCase().indexOf('zh')===0?'zh':'en'}
d.setAttribute('data-lang',l);d.setAttribute('lang',l==='zh'?'zh-Hans':'en');
d.setAttribute('data-theme',g('zt-theme')==='day'?'day':'night')})();
""".strip()

GLOW = '<div class="glow" aria-hidden="true"></div>'


def top_of(node):
    """The level-1 section a page belongs to."""
    n = node
    while n is not None and n.parent is not None:
        n = n.parent
    return n


def masthead(node) -> str:
    section = top_of(node) if node.path else None
    links = []
    for s in structure.TREE:
        cur = ' aria-current="page"' if section is s else ""
        links.append(f'<a href="{s.url}"{cur}>{lit(esc(s.en), esc(s.zh))}</a>')
    return f"""<header class="masthead">
  <a class="brand" href="/">{SITE_NAME}<span class="star">{STAR}</span></a>
  <button class="menu-toggle" type="button" aria-expanded="false"
          aria-controls="topnav">{bi("menu")}</button>
  <nav class="topnav" id="topnav">{"".join(links)}</nav>
  <div class="switches">
    <div class="switch" role="group" aria-label="Theme">
      <button type="button" data-set-theme="night" aria-pressed="true">{bi("theme_night")}</button>
      <button type="button" data-set-theme="day" aria-pressed="false">{bi("theme_day")}</button>
    </div>
    <div class="switch" role="group" aria-label="Language">
      <button type="button" data-set-lang="en" aria-pressed="false" lang="en">EN</button>
      <button type="button" data-set-lang="zh" aria-pressed="false" lang="zh-Hans">中文</button>
    </div>
  </div>
</header>"""


def footer() -> str:
    return f"""<footer class="foot">
  <span>&copy; {date.today().year} {AUTHOR}</span>
  <span>{bi("license_note")}</span>
  <a href="/about/">{lit("About", "关于")}</a>
  <a href="https://github.com/zgemini22" rel="me noopener">GitHub</a>
</footer>"""


def index_rows(nodes, tight=False) -> str:
    """The site's one navigational gesture: full-width rows, not cards."""
    rows = []
    for n in nodes:
        lede = lede_of(n)
        subs = ""
        if n.children and not tight:
            names = " · ".join(
                f'<span data-l="en">{esc(c.en)}</span>'
                f'<span data-l="zh">{esc(c.zh)}</span>' for c in n.children)
            subs = f'<span class="sub">{names}</span>'
        rows.append(
            f'<a href="{n.url}">'
            f'<span class="t">{lit(esc(n.en), esc(n.zh))}</span>'
            f'<span class="d">{lit(esc(lede["en"]), esc(lede["zh"]))}</span>'
            f"{subs}</a>"
        )
    return f'<div class="index{" tight" if tight else ""}">{"".join(rows)}</div>'


def siblings_of(node):
    if node.parent is None:
        return []
    return [n for n in node.parent.children if n is not node]


def pager(node) -> str:
    order = [p for p in structure.ALL_PAGES if p is not structure.HOME]
    try:
        i = order.index(node)
    except ValueError:
        return ""
    prev = order[i - 1] if i > 0 else None
    nxt = order[i + 1] if i + 1 < len(order) else None
    out = []
    if prev:
        out.append(f'<a href="{prev.url}"><span class="dir">{bi("prev")}</span>'
                   f'<span class="t">{lit(esc(prev.en), esc(prev.zh))}</span></a>')
    if nxt:
        out.append(f'<a href="{nxt.url}"><span class="dir">{bi("next")}</span>'
                   f'<span class="t">{lit(esc(nxt.en), esc(nxt.zh))}</span></a>')
    return f'<nav class="pager">{"".join(out)}</nav>' if out else ""


def shell(node, body_html, *, extra_js="", title_en=None, title_zh=None,
          desc_en="", desc_zh="", canonical="") -> str:
    t_en = title_en or (f"{node.en} · {SITE_NAME}" if node.path
                        else f"{SITE_NAME}{STAR} · {AUTHOR}")
    t_zh = title_zh or (f"{node.zh} · {SITE_NAME}" if node.path
                        else f"{SITE_NAME}{STAR} · 张圣兴")
    scripts = '<script src="/assets/site.js" defer></script>'
    if extra_js:
        scripts += f'<script src="{extra_js}" defer></script>'
    canon = f'\n<link rel="canonical" href="{canonical}">' if canonical else ""
    return f"""<!doctype html>
<html lang="en" data-lang="en" data-theme="night">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title data-l-title data-en="{esc(t_en)}" data-zh="{esc(t_zh)}">{esc(t_en)}</title>
<meta name="description" content="{esc(desc_en)}">
<meta name="author" content="{AUTHOR}">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#090c12">
<meta property="og:title" content="{esc(t_en)}">
<meta property="og:description" content="{esc(desc_en)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">{canon}
<link rel="icon" href="/assets/star.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<script>{BOOT}</script>
{scripts}
</head>
<body>
<a class="skip" href="#main">{bi("skip")}</a>
{masthead(node)}
{body_html}
{footer()}
</body>
</html>
"""


# ── Templates ───────────────────────────────────────────────────────────

def tpl_home(node, c):
    lede, body = c["lede"], c["body"]
    main = f"""<main id="main">
<section class="hero">
  {GLOW}
  <div class="wrap">
    <p class="kicker">{bi("tagline")}</p>
    <h1>{lit(HERO["en"], HERO["zh"])}</h1>
    <div class="sub">{both(lede["en"], lede["zh"])}</div>
  </div>
</section>
<div class="home-intro">
  <div class="wrap"><div class="prose">{both(body["en"], body["zh"])}</div></div>
</div>
<div class="wrap">
  <p class="rail">{bi("explore")}</p>
  {index_rows(structure.TREE)}
</div>
</main>"""
    return shell(node, main, desc_en=lede["en"], desc_zh=lede["zh"])


def head_block(node, c, wide=False):
    lede = c["lede"]
    parent = node.parent
    up = ""
    if parent is not None:
        up = (f'<a class="up" href="{parent.url}">&larr; '
              f'{lit(esc(parent.en), esc(parent.zh))}</a>')
    return f"""<header class="page-head">
  {GLOW}
  <div class="wrap{'' if wide else ' narrow'}">
    {up}
    <h1>{lit(esc(node.en), esc(node.zh))}</h1>
    <div class="lede">{both(lede["en"], lede["zh"])}</div>
  </div>
</header>"""


def tpl_section(node, c):
    """A level-1 room: statement, then the way in."""
    body = c["body"]
    main = f"""<main id="main" class="page">
{head_block(node, c, wide=True)}
<div class="wrap">
  <div class="prose">{both(body["en"], body["zh"])}</div>
  {index_rows(node.children)}
  {pager(node)}
</div>
</main>"""
    return shell(node, main, desc_en=c["lede"]["en"], desc_zh=c["lede"]["zh"])


def tpl_page(node, c, *, inner_extra="", extra_js="", wide=False):
    body = c["body"]
    prose = both(body["en"], body["zh"]) if (body["en"] or body["zh"]) else ""
    children = index_rows(node.children, tight=True) if node.children else ""
    if children:
        children = f'<p class="rail">{bi("read_on")}</p>{children}'
    sibs = ""
    if not node.children:
        rest = siblings_of(node)
        if rest:
            sibs = (f'<p class="rail">{bi("read_on")}</p>'
                    + index_rows(rest, tight=True))
    klass = "wrap" if wide else "wrap narrow"
    main = f"""<main id="main" class="page">
{head_block(node, c, wide=wide)}
<div class="{klass}">
  <div class="prose">{prose}</div>
  {inner_extra}
  {children}{sibs}
  {pager(node)}
</div>
</main>"""
    return shell(node, main, extra_js=extra_js,
                 desc_en=c["lede"]["en"], desc_zh=c["lede"]["zh"])


def tpl_archive(node, c):
    controls = f"""
<div id="sample-banner" class="note" hidden>
  {both("<p><strong>Placeholder data.</strong> The rows below are samples. "
        "Regenerate <code>data/scripted-murder.json</code> from the source "
        "workbook with <code>tools/xlsx_to_json.py</code> to replace them.</p>",
        "<p><strong>占位数据。</strong>下面是示例行。用 "
        "<code>tools/xlsx_to_json.py</code> 从源工作簿重新生成 "
        "<code>data/scripted-murder.json</code> 即可替换。</p>")}
</div>
<div class="controls">
  <input type="search" id="q" autocomplete="off"
         data-ph-en="Search titles, roles, venues, notes…"
         data-ph-zh="搜索本名、角色、场馆、备注…"
         placeholder="Search titles, roles, venues, notes…" aria-label="Search">
  <select id="sort" aria-label="Sort">
    <option value="date-desc" data-en="Newest first" data-zh="最近在前">Newest first</option>
    <option value="date-asc" data-en="Oldest first" data-zh="最早在前">Oldest first</option>
    <option value="rating-desc" data-en="Highest rated" data-zh="评分最高">Highest rated</option>
    <option value="title-asc" data-en="By title" data-zh="按名称">By title</option>
  </select>
  <select id="year" aria-label="Year">
    <option value="" data-en="All years" data-zh="全部年份">All years</option>
  </select>
  <select id="status" aria-label="Status">
    <option value="" data-en="All" data-zh="全部">All</option>
  </select>
  <span class="count" id="count"></span>
</div>
<div class="tags" id="tags"></div>
<div class="archive" id="archive"></div>
"""
    return tpl_page(node, c, inner_extra=controls,
                    extra_js="/assets/archive.js", wide=True)


def human_size(n):
    if not n:
        return None
    return f"{n / (1024 * 1024):.1f} MB ({n:,} bytes)"


def tpl_app(node, c, app):
    cta = f"""<div class="panel">
  <p style="margin-bottom:1.3rem">{both(
      f"<strong>Version {esc(app['version'])}</strong> · {esc(app['platform'])} · "
      f"free for noncommercial use",
      f"<strong>版本 {esc(app['version'])}</strong> · {esc(app['platform'])} · "
      f"非商业用途免费")}</p>
  <p style="margin:0">
    <a class="btn" href="{node.url}download/">{lit("Download &amp; checksum", "下载与校验")}</a>
    <a class="btn ghost" href="{node.url}license/" style="margin-left:0.6rem">{lit("License", "许可协议")}</a>
  </p>
</div>"""
    return tpl_page(node, c, inner_extra=cta)


def tpl_download(node, c, app):
    size = human_size(app.get("sizeBytes"))
    available = bool(app.get("available")) and app.get("url")
    dash = "—"
    fname = app.get("filename") or "three-column-notebook.apk"

    if available:
        button = (f'<a class="btn" href="{esc(app["url"])}" download>'
                  + lit("Download APK", "下载 APK") + "</a>")
        pending = ""
    else:
        button = ('<a class="btn" aria-disabled="true" href="#">'
                  + lit("Download APK", "下载 APK") + "</a>")
        pending = f"""<div class="note">{both(
            "<p><strong>No build published yet.</strong> Put the signed release "
            "APK in <code>downloads/</code> and run <code>python3 "
            "tools/update_apk.py downloads/&lt;file&gt;.apk</code> — it records "
            "the exact size and SHA-256 below and enables this button.</p>",
            "<p><strong>尚未发布构建。</strong>把签名后的发布版 APK 放进 "
            "<code>downloads/</code>，然后运行 <code>python3 "
            "tools/update_apk.py downloads/&lt;文件&gt;.apk</code>"
            "——它会把下方的准确大小与 SHA-256 写入，并启用此按钮。</p>")}</div>"""

    rows = f"""<dl class="facts">
  <div><dt>{lit("Application", "应用")}</dt>
       <dd>{lit(esc(app["name"]), esc(app["nameZh"]))}</dd></div>
  <div><dt>{lit("Version", "版本")}</dt>
       <dd>{esc(app["version"])} (versionCode {esc(app["versionCode"])})</dd></div>
  <div><dt>{lit("File", "文件")}</dt><dd>{esc(app.get("filename") or dash)}</dd></div>
  <div><dt>{lit("File size", "文件大小")}</dt><dd>{esc(size or dash)}</dd></div>
  <div><dt>SHA-256</dt>
       <dd><span class="hash" id="sha">{esc(app.get("sha256") or dash)}</span>
           <button class="copy" type="button" data-copy="sha">Copy</button></dd></div>
  <div><dt>{lit("Author", "作者")}</dt>
       <dd>{lit(esc(app["author"]), esc(app["authorZh"]))}</dd></div>
  <div><dt>{lit("Package", "包名")}</dt><dd><code>{esc(app["package"])}</code></dd></div>
  <div><dt>{lit("Requires", "系统要求")}</dt><dd>{esc(app["platform"])}</dd></div>
  <div><dt>{lit("Released", "发布日期")}</dt><dd>{esc(app.get("released") or dash)}</dd></div>
  <div><dt>{lit("Licence", "许可协议")}</dt>
       <dd><a href="{esc(app["licenseUrl"])}">{esc(app["license"])}</a></dd></div>
  <div><dt>{lit("Source", "源码")}</dt>
       <dd><a href="{esc(app["source"])}" rel="noopener">{esc(app["source"])}</a></dd></div>
</dl>"""

    verify = f"""
<h2>{lit("Verify the download", "校验下载的文件")}</h2>
{both("<p>Check the file you received against the checksum above before "
      "installing it. If the two strings differ in any character, the file is "
      "not the one published here — delete it.</p>",
      "<p>安装之前，请把你收到的文件与上面的校验和核对。如果两串字符有任何一位"
      "不同，那它就不是这里发布的文件——请删除它。</p>")}
<pre class="term"><code># macOS / Linux
shasum -a 256 {esc(fname)}

# Windows (PowerShell)
Get-FileHash -Algorithm SHA256 {esc(fname)}</code></pre>

<h2>{lit("Installing", "安装")}</h2>
{both("<p>This APK is distributed directly rather than through a store, so "
      "Android will ask you to allow installation from this source once. The "
      "app requests no network permission and creates no account: everything "
      "you write stays in a local database on the device.</p>",
      "<p>这个 APK 是直接分发的，不经过应用商店，因此 Android 会要求你为此来源"
      "授权一次。应用不请求网络权限，也不创建账号：你写下的一切都留在设备本地的"
      "数据库里。</p>")}

<h2>{lit("Terms", "使用条款")}</h2>
{both(f"<p>Licensed under the <a href='{esc(app['licenseUrl'])}'>PolyForm "
      f"Noncommercial License 1.0.0</a>. Use, copy, and modify it for any "
      f"noncommercial purpose. <strong>Commercial use is prohibited without "
      f"the author's prior written permission.</strong></p>",
      f"<p>依据 <a href='{esc(app['licenseUrl'])}'>PolyForm 非商业许可协议 "
      f"1.0.0</a> 授权。你可以出于任何非商业目的使用、复制和修改它。"
      f"<strong>未经作者事先书面许可，禁止商业使用。</strong></p>")}
"""
    inner = (f'<div class="panel">{button}</div>{pending}{rows}'
             f'<div class="prose">{verify}</div>')
    return tpl_page(node, c, inner_extra=inner)


def tpl_license(node, c, app, license_text):
    summary = f"""
<h2>{lit("In short", "简要说明")}</h2>
{both(
  "<ul>"
  "<li><strong>Noncommercial use is permitted.</strong> Personal use, research, "
  "education, and charitable use are all fine, including modifying the software "
  "and sharing your changes.</li>"
  "<li><strong>Commercial use is prohibited</strong> without the author's prior "
  "written permission — that includes use by or for a company, use in a product "
  "or service you charge for, and use in support of commercial activity.</li>"
  "<li><strong>Keep the notices.</strong> Any copy you pass on must carry this "
  "licence and the author's copyright notice.</li>"
  "<li><strong>No warranty.</strong> The software is provided as is.</li>"
  "</ul>"
  "<p>To request a commercial licence, contact the author. The full text below "
  "is the operative document; this summary is not part of the licence.</p>",
  "<ul>"
  "<li><strong>允许非商业使用。</strong>个人使用、研究、教育和公益用途都可以，"
  "包括修改本软件并分享你的修改。</li>"
  "<li><strong>未经作者事先书面许可，禁止商业使用。</strong>这包括由公司使用或"
  "为公司使用、用于你收费的产品或服务，以及用于支持商业活动。</li>"
  "<li><strong>保留声明。</strong>你转交的任何副本都必须附带本许可协议和作者的"
  "版权声明。</li>"
  "<li><strong>不提供担保。</strong>本软件按现状提供。</li>"
  "</ul>"
  "<p>如需商业许可，请联系作者。下方英文全文为具有法律效力的文件；"
  "本节摘要不构成许可协议的一部分。</p>")}

<h2>{lit("Applies to", "适用范围")}</h2>
<dl class="facts">
  <div><dt>{lit("Software", "软件")}</dt>
       <dd>{lit(esc(app["name"]), esc(app["nameZh"]))} —
           <code>{esc(app["package"])}</code></dd></div>
  <div><dt>{lit("Licensor", "许可人")}</dt>
       <dd>{lit(esc(app["author"]), esc(app["authorZh"]))}</dd></div>
  <div><dt>{lit("Licence", "协议")}</dt><dd>{esc(app["license"])}</dd></div>
  <div><dt>{lit("Source", "源码")}</dt>
       <dd><a href="{esc(app["source"])}" rel="noopener">{esc(app["source"])}</a></dd></div>
</dl>

<h2>{lit("Full text", "许可协议全文")}</h2>
{both("<p>The English text below is the authoritative version.</p>",
      "<p>以下英文文本为具有法律效力的正式版本。</p>")}
<div class="legal" lang="en">{esc(license_text)}</div>
"""
    return tpl_page(node, c, inner_extra=f'<div class="prose">{summary}</div>')


# ── Emit ────────────────────────────────────────────────────────────────

def write(out: Path, rel: str, html: str):
    target = out / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")


PLACEHOLDER_HELPER = """<script>
(function(){var d=document.documentElement;function sync(){var z=d.getAttribute('data-lang')==='zh';
document.querySelectorAll('[data-ph-en]').forEach(function(e){e.placeholder=z?e.dataset.phZh:e.dataset.phEn});
document.querySelectorAll('option[data-en]').forEach(function(e){e.textContent=z?e.dataset.zh:e.dataset.en})}
document.addEventListener('langchange',sync);sync()})();
</script>"""


def finish(html: str) -> str:
    """Placeholders and <option> labels can't hold two elements, so they are
    emitted as data-* pairs and swapped by this helper."""
    return html.replace("</body>", PLACEHOLDER_HELPER + "\n</body>")


STAR_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
<rect width="32" height="32" rx="7" fill="#090c12"/>
<path d="M16 5.5l2.9 7.4 7.6.5-5.9 5 1.9 7.6L16 21.6 9.5 26l1.9-7.6-5.9-5 7.6-.5z"
      fill="none" stroke="#74b8ae" stroke-width="1.7" stroke-linejoin="round"/>
</svg>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="dist")
    args = ap.parse_args()

    out = ROOT / args.out
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    app = json.loads((ROOT / "data" / "app.json").read_text(encoding="utf-8"))
    license_text = (ROOT / "data" / "polyform-noncommercial-1.0.0.md").read_text(
        encoding="utf-8")
    # The published licence reads as plain text, not Markdown.
    license_text = re.sub(r"^#+\s*", "", license_text, flags=re.M)
    license_text = license_text.replace("***", "").replace("**", "").strip()

    missing = [p.content_key for p in structure.ALL_PAGES
               if p.content_key not in PAGES]
    if missing:
        raise SystemExit(f"missing content for: {missing}")

    for node in structure.ALL_PAGES:
        c = PAGES[node.content_key]
        if node.template == "home":
            html = tpl_home(node, c)
        elif node.template == "archive":
            html = tpl_archive(node, c)
        elif node.template == "app":
            html = tpl_app(node, c, app)
        elif node.template == "download":
            html = tpl_download(node, c, app)
        elif node.template == "license":
            html = tpl_license(node, c, app, license_text)
        elif node.depth == 0:
            html = tpl_section(node, c)
        else:
            html = tpl_page(node, c)
        write(out, f"{node.path}index.html", finish(html))

    # The Android app links to the licence at a legacy path; keep it live.
    lic = structure.BY_KEY["learn/psychology/three-column-notebook/license"]
    legacy = tpl_license(lic, PAGES[lic.content_key], app, license_text)
    legacy = legacy.replace("<link rel=\"icon\"",
                            f'<link rel="canonical" href="{lic.url}">\n<link rel="icon"')
    write(out, structure.LEGACY_LICENSE_PATH + "index.html", finish(legacy))

    # 404
    nf = structure.Node("", T["not_found"]["en"], T["not_found"]["zh"])
    nf.path, nf.number, nf.parent = "", "", None
    body = f"""<main id="main" class="page">
<header class="page-head">
  {GLOW}
  <div class="wrap narrow">
    <h1>{lit(T["not_found"]["en"], T["not_found"]["zh"])}</h1>
    <div class="lede">{both(T["not_found_body"]["en"], T["not_found_body"]["zh"])}</div>
  </div>
</header>
<div class="wrap narrow">
  <p><a class="btn ghost" href="/">{lit("Back to the start", "回到首页")}</a></p>
</div>
</main>"""
    write(out, "404.html", finish(shell(nf, body)))

    # Assets
    assets = out / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "src" / "styles" / "site.css", assets / "site.css")
    shutil.copy(ROOT / "src" / "scripts" / "site.js", assets / "site.js")
    shutil.copy(ROOT / "src" / "scripts" / "archive.js", assets / "archive.js")
    (assets / "star.svg").write_text(STAR_SVG, encoding="utf-8")

    (out / "data").mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "data" / "scripted-murder.json",
                out / "data" / "scripted-murder.json")

    downloads = ROOT / "downloads"
    apks = sorted(downloads.glob("*.apk")) if downloads.exists() else []
    if apks:
        (out / "downloads").mkdir(parents=True, exist_ok=True)
        for f in apks:
            shutil.copy(f, out / "downloads" / f.name)

    base = "https://52.77.216.225"
    urls = "".join(f"<url><loc>{base}{p.url}</loc></url>"
                   for p in structure.ALL_PAGES)
    write(out, "sitemap.xml",
          '<?xml version="1.0" encoding="UTF-8"?>'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          f"{urls}</urlset>")
    write(out, "robots.txt",
          f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")

    print(f"built {len(structure.ALL_PAGES) + 2} pages -> {out}")


if __name__ == "__main__":
    main()
