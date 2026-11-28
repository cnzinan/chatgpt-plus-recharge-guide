#!/usr/bin/env python3
"""Build the GitHub Pages site from src/*.frag.

Usage:
    1. Set BASE_URL below to your Pages address.
    2. Edit the page bodies in src/.
    3. Run:  python3 build.py
It writes index.html, <slug>/index.html and sitemap.xml in the repo root.
"""
import json
import pathlib
import re
from datetime import date

BASE_URL = "https://cnzinan.github.io/chatgpt-plus-recharge-guide/"
REPO_URL = "https://github.com/cnzinan/chatgpt-plus-recharge-guide"
SITE_NAME = "Plus/Pro 避坑指南"
UPDATED = "2026-11-28"
CTA_URL = "https://t.3ms.run/chatgpt-plus-daichong"

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"

# Order controls the top navigation.
ORDER = ["", "jiage", "pro", "codex", "session", "baocuo", "qita-fangshi"]

SOURCES = [
    ("OpenAI 帮助中心：What is ChatGPT Plus?", "https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus"),
    ("OpenAI 帮助中心：About ChatGPT Pro tiers", "https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers"),
    ("OpenAI 帮助中心：Codex and ChatGPT plan usage limits", "https://help.openai.com/en/articles/11369540-codex-and-chatgpt-plan-usage-limits"),
    ("BleepingComputer：Pro 额度翻倍（2026-10-29）", "https://bleepingcomputer.com/news/artificial-intelligence/openai-doubles-chatgpt-pro-usage-limits-after-backlash-over-planned-50-percent-cut"),
    ("The New Stack：ChatGPT 与 Codex 共享额度（2026-11-02）", "https://thenewstack.io/openai-chatgpt-codex-shared-limits/"),
    ("TokenPost：用户反馈账号被停用（2026-11-08）", "https://www.tokenpost.com/news/technology/52070"),
]


def read_page(path):
    text = path.read_text(encoding="utf-8")
    meta = json.loads(re.match(r"<!--META (.*?)-->", text, re.S).group(1))
    text = re.sub(r"<!--META .*?-->\n?", "", text, count=1, flags=re.S)
    extra = ""
    m = re.search(r"<!--EXTRAHEAD-->(.*?)<!--/EXTRAHEAD-->\n?", text, re.S)
    if m:
        extra = m.group(1).strip()
        text = text[: m.start()] + text[m.end():]
    meta["body"] = text.strip()
    meta["extra"] = extra
    return meta


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def render(page, pages):
    slug = page["slug"]
    prefix = "../" if slug else ""
    url = BASE_URL + (slug + "/" if slug else "")
    nav = "\n".join(
        f'    <a class="nav{" on" if p["slug"] == slug else ""}" href="{prefix}{p["slug"] + "/" if p["slug"] else ""}">{p["nav"]}</a>'
        for p in pages
    )
    related = ""
    if slug:
        cards = "\n".join(
            f'      <a class="pcard" href="{prefix}{p["slug"]}/"><b>{p["nav"]}</b><span>{p["title"].split("：")[0].split("？")[0]}</span></a>'
            for p in pages if p["slug"] and p["slug"] != slug
        )
        related = f"""
<section class="related">
  <h2>继续看</h2>
  <div class="pages">
{cards}
  </div>
  <div class="cta" style="margin-top:28px">
    <h2>三条都满足，再比价格</h2>
    <p>不要密码 · 充到自己的账号 · 退款和售后写在网站上</p>
    <a class="btn" href="{CTA_URL}" rel="sponsored noopener">查看 ChatGPT Plus / Pro 套餐</a>
  </div>
</section>"""
    article_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": page["title"],
        "description": page["description"],
        "inLanguage": "zh-CN",
        "dateModified": UPDATED,
        "mainEntityOfPage": url,
    }, ensure_ascii=False)
    crumbs = [{"@type": "ListItem", "position": 1, "name": "首页", "item": BASE_URL}]
    if slug:
        crumbs.append({"@type": "ListItem", "position": 2, "name": page["nav"], "item": url})
    crumb_ld = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}, ensure_ascii=False)
    sources = "\n".join(f'      <li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in SOURCES)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(page["title"])}</title>
<meta name="description" content="{esc(page["description"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(page["title"])}">
<meta property="og:description" content="{esc(page["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="zh_CN">
<meta name="theme-color" content="#0f766e">
<meta name="msvalidate.01" content="C6DEA2E1C4AD609721F789F27F12562E" />
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230f766e'/%3E%3Cpath d='M18 33l9 9 19-20' stroke='white' stroke-width='7' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{prefix}assets/style.css">
<script type="application/ld+json">{article_ld}</script>
<script type="application/ld+json">{crumb_ld}</script>
{page["extra"]}
</head>
<body>

<nav class="topbar" aria-label="站点导航">
  <div class="wrap">
    <a class="logo" href="{prefix or './'}">{SITE_NAME}</a>
{nav}
  </div>
</nav>

<main class="wrap" id="top">
{page["body"]}
{related}
</main>

<footer>
  <div class="wrap">
    <p><b>关于本站：</b>根据公开信息和使用经验整理，不构成购买建议。本站包含推广链接。<!-- 请如实写明你与推广平台的关系，例如：作者通过文中链接可能获得佣金。 -->中国大陆不在 OpenAI 支持的地区之内，第三方代充存在账号受限和政策变动的不确定性，请了解风险后自行决定。</p>
    <p><b>参考来源：</b></p>
    <ul>
{sources}
    </ul>
    <p>最后更新：{UPDATED} · 内容有误或过时，欢迎到 <a href="{REPO_URL}/issues" rel="noopener">GitHub 仓库</a> 提 Issue。与 OpenAI 没有隶属关系，ChatGPT、OpenAI 为其权利人的商标。</p>
  </div>
</footer>

</body>
</html>
"""


def main():
    by_slug = {}
    for f in SRC.glob("*.frag"):
        p = read_page(f)
        by_slug[p["slug"]] = p
    pages = [by_slug[s] for s in ORDER if s in by_slug]
    for p in pages:
        out = ROOT / (p["slug"] + "/index.html" if p["slug"] else "index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(p, pages), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    urls = "\n".join(
        f"  <url><loc>{BASE_URL}{p['slug'] + '/' if p['slug'] else ''}</loc><lastmod>{UPDATED}</lastmod></url>"
        for p in pages
    )
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8",
    )
    print("wrote sitemap.xml")


if __name__ == "__main__":
    main()
