from __future__ import annotations

import argparse
import html
import json
import mimetypes
import re
import threading
import unicodedata
import webbrowser
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit


MAIN_ROOT = Path(__file__).resolve().parent.parent
INTELLIGENCE_ROOT = MAIN_ROOT.parent / "tire-and-rubber-weekly-intelligence-report"
INTELLIGENCE_BASE = "/tire-and-rubber-weekly-intelligence-report"
ENGINEERING_ROOT = MAIN_ROOT.parent / "engineering-ai-monthly-intelligence"
ENGINEERING_BASE = "/engineering-ai-monthly-intelligence"


def parse_simple_yaml(text: str) -> dict[str, object]:
    values: dict[str, object] = {}
    list_key: str | None = None
    for raw_line in text.splitlines():
        if list_key and re.match(r"^\s+-\s+", raw_line):
            item = re.sub(r"^\s+-\s+", "", raw_line).strip().strip('"\'')
            current = values[list_key]
            if isinstance(current, list):
                current.append(item)
            continue
        line = raw_line.strip()
        list_key = None
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not value:
            values[key] = []
            list_key = key
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
            value = value[1:-1]
        if re.fullmatch(r"-?\d+", value):
            values[key] = int(value)
        else:
            values[key] = value
    return values


def split_front_matter(text: str) -> tuple[dict[str, object], str]:
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return {}, normalized
    marker = normalized.find("\n---\n", 4)
    if marker < 0:
        raise ValueError("Unclosed YAML front matter")
    return parse_simple_yaml(normalized[4:marker]), normalized[marker + 5 :]


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold()
    value = re.sub(r"[^\w\s-]", "", value).replace("_", "-")
    return re.sub(r"[\s-]+", "-", value).strip("-")


def inline_markdown(value: str) -> str:
    escaped = html.escape(value, quote=False)
    escaped = re.sub(
        r"!\[([^\]]*)\]\(([^)]+)\)",
        lambda match: f'<img src="{match.group(2)}" alt="{match.group(1)}">',
        escaped,
    )
    escaped = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda match: f'<a href="{match.group(2)}">{match.group(1)}</a>',
        escaped,
    )
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", escaped)
    escaped = re.sub(r"(?<!_)_([^_]+?)_(?!_)", r"<em>\1</em>", escaped)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    return escaped


def table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def markdown_to_html(markdown: str, replacements: dict[str, str]) -> str:
    for source, target in replacements.items():
        markdown = markdown.replace(source, target)
    baseurl = replacements.get("{{ site.baseurl }}", "")
    markdown = re.sub(
        r"\{\{\s*['\"](?P<path>/[^'\"]+)['\"]\s*\|\s*relative_url\s*\}\}",
        lambda match: f"{baseurl}{match.group('path')}",
        markdown,
    )
    lines = markdown.replace("\r\n", "\n").split("\n")
    output: list[str] = []
    paragraph: list[str] = []
    list_type: str | None = None
    code_lines: list[str] | None = None
    code_language = ""

    def flush_paragraph() -> None:
        if paragraph:
            output.append(f"<p>{inline_markdown(' '.join(paragraph))}</p>")
            paragraph.clear()

    def close_list() -> None:
        nonlocal list_type
        if list_type:
            output.append(f"</{list_type}>")
            list_type = None

    index = 0
    while index < len(lines):
        raw_line = lines[index]
        line = raw_line.strip()

        if code_lines is not None:
            if line.startswith("```"):
                language = f' class="language-{html.escape(code_language)}"' if code_language else ""
                output.append(f"<pre><code{language}>{html.escape(chr(10).join(code_lines))}</code></pre>")
                code_lines = None
                code_language = ""
            else:
                code_lines.append(raw_line)
            index += 1
            continue

        if line.startswith("```"):
            flush_paragraph()
            close_list()
            code_lines = []
            code_language = line[3:].strip()
            index += 1
            continue

        if (
            line.startswith("|")
            and index + 1 < len(lines)
            and re.fullmatch(r"\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*", lines[index + 1])
        ):
            flush_paragraph()
            close_list()
            headers = table_cells(line)
            index += 2
            rows: list[list[str]] = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                rows.append(table_cells(lines[index]))
                index += 1
            output.append("<table><thead><tr>")
            output.extend(f"<th>{inline_markdown(cell)}</th>" for cell in headers)
            output.append("</tr></thead><tbody>")
            for row in rows:
                output.append("<tr>")
                output.extend(f"<td>{inline_markdown(cell)}</td>" for cell in row)
                output.append("</tr>")
            output.append("</tbody></table>")
            continue

        if not line:
            flush_paragraph()
            close_list()
            index += 1
            continue

        heading = re.match(r"^(#{1,4})\s+(.+)$", line)
        if heading:
            flush_paragraph()
            close_list()
            level = len(heading.group(1))
            title = heading.group(2)
            output.append(
                f'<h{level} id="{html.escape(slugify(title))}">{inline_markdown(title)}</h{level}>'
            )
            index += 1
            continue

        if re.fullmatch(r"-{3,}", line):
            flush_paragraph()
            close_list()
            output.append("<hr>")
            index += 1
            continue

        unordered = re.match(r"^-\s+(.+)$", line)
        ordered = re.match(r"^\d+\.\s+(.+)$", line)
        if unordered or ordered:
            flush_paragraph()
            wanted = "ul" if unordered else "ol"
            if list_type != wanted:
                close_list()
                output.append(f"<{wanted}>")
                list_type = wanted
            item = unordered.group(1) if unordered else ordered.group(1)
            output.append(f"<li>{inline_markdown(item)}</li>")
            index += 1
            continue

        if line.startswith(">"):
            flush_paragraph()
            close_list()
            quotes: list[str] = []
            while index < len(lines) and lines[index].strip().startswith(">"):
                quotes.append(lines[index].strip().removeprefix(">").strip())
                index += 1
            output.append(f"<blockquote><p>{inline_markdown(' '.join(quotes))}</p></blockquote>")
            continue

        if line.startswith("<") and line.endswith(">"):
            flush_paragraph()
            close_list()
            output.append(raw_line)
            index += 1
            continue

        paragraph.append(line)
        index += 1

    if code_lines is not None:
        output.append(f"<pre><code>{html.escape(chr(10).join(code_lines))}</code></pre>")
    flush_paragraph()
    close_list()
    return "\n".join(output)


def load_config(root: Path) -> dict[str, object]:
    return parse_simple_yaml((root / "_config.yml").read_text(encoding="utf-8"))


def load_collection(root: Path, folder: str, content_type: str) -> list[dict[str, object]]:
    items: list[dict[str, object]] = []
    collection_roots = [root / folder]
    localized_root = root / "zh" / folder
    if localized_root.is_dir():
        collection_roots.append(localized_root)
    for collection_root in collection_roots:
        for path in collection_root.rglob("*.md"):
            metadata, body = split_front_matter(path.read_text(encoding="utf-8"))
            if metadata.get("content_type") != content_type:
                continue
            metadata["body"] = body
            metadata["path"] = path
            items.append(metadata)
    return items


def load_related_essays(root: Path) -> list[dict[str, object]]:
    data_file = root / "_data" / "related_essays.json"
    if not data_file.is_file():
        return []
    return json.loads(data_file.read_text(encoding="utf-8"))


def language_links(en_href: str | None, zh_href: str | None) -> str:
    """Render the fixed-order `English | 中文` link row used on every listing."""
    parts: list[str] = []
    if en_href:
        parts.append(f'<a lang="en" href="{en_href}">English</a>')
    if zh_href:
        parts.append(f'<a lang="zh-CN" href="{zh_href}">中文</a>')
    return '<p class="report-languages">' + '<span aria-hidden="true">|</span>'.join(parts) + "</p>"


def related_essay_cards(essays: list[dict[str, object]], chinese: bool) -> str:
    cards: list[str] = []
    for essay in essays:
        date_text = html.escape(str(essay.get("date", "")))
        url_zh = html.escape(str(essay["url_zh"]), quote=True) if essay.get("url_zh") else None
        url_en = html.escape(str(essay["url_en"]), quote=True) if essay.get("url_en") else None
        use_chinese = (chinese and url_zh is not None) or url_en is None
        if use_chinese:
            title = html.escape(str(essay.get("title_zh", "")))
            description = str(essay.get("description_zh", ""))
            heading = f'<h3 lang="zh-CN"><a href="{url_zh}">{title}</a></h3>'
        else:
            title = html.escape(str(essay.get("title_en", "")))
            description = str(essay.get("description_en", ""))
            heading = f'<h3 lang="en"><a href="{url_en}">{title}</a></h3>'
        languages = language_links(url_en, url_zh)
        description_line = f"        <p>{html.escape(description)}</p>\n" if description else ""
        cards.append(
            "      <article class=\"post-preview\">\n"
            f"        {heading}\n"
            f"        {languages}\n"
            f"{description_line}"
            f"        <p class=\"post-meta\">{date_text}</p>\n"
            "      </article>"
        )
    return chr(10).join(cards)


def local_replacements(config: dict[str, object]) -> dict[str, str]:
    return {
        "{{ site.primary_site_url }}": "",
        "{{ site.intelligence_url }}": INTELLIGENCE_BASE,
        "{{ site.tire_intelligence_url }}": INTELLIGENCE_BASE,
        "{{ site.engineering_ai_url }}": ENGINEERING_BASE,
        "{{ site.baseurl }}": str(config.get("baseurl", "")),
    }


def visible_items(items: list[dict[str, object]], primary_lang: str) -> list[dict[str, object]]:
    """One card per pair in the page language, then any unpaired item in its own language."""
    visible = [item for item in items if item.get("lang") == primary_lang]
    visible.extend(
        item for item in items if not item.get("translation_key") and item.get("lang") != primary_lang
    )
    return visible


def item_language_links(item: dict[str, object], permalink: str, base: str = "") -> str:
    translation = item.get("translation_url")
    other = f"{base}{translation}" if translation else None
    if item.get("lang") == "zh-CN":
        return language_links(other, permalink)
    return language_links(permalink, other)


def render_main_index(
    config: dict[str, object], essays: list[dict[str, object]], chinese: bool
) -> tuple[dict[str, object], str]:
    source = MAIN_ROOT / "zh" / "index.md" if chinese else MAIN_ROOT / "index.md"
    metadata, _ = split_front_matter(source.read_text(encoding="utf-8"))
    essays = sorted(essays, key=lambda item: int(item.get("display_order", 9999)))
    cards: list[str] = []
    for essay in visible_items(essays, "zh-CN" if chinese else "en"):
        title = html.escape(str(essay.get("title", "Technical thought")))
        permalink = html.escape(str(essay.get("permalink", "/")), quote=True)
        description = str(essay.get("description", ""))
        updated = date.fromisoformat(str(essay.get("updated", essay.get("published"))))
        date_text = f"{updated.year}-{updated.month:02d}-{updated.day:02d}"
        topics = essay.get("topics", [])
        topic_text = ", ".join(str(topic) for topic in topics) if isinstance(topics, list) else str(topics)
        languages = item_language_links(essay, permalink)
        description_line = f"        <p>{html.escape(description)}</p>\n" if description else ""
        topic_suffix = f" · {html.escape(topic_text)}" if topic_text else ""
        cards.append(
            f"      <article class=\"post-preview\" lang=\"{html.escape(str(essay.get('lang', 'en')))}\">\n"
            f"        <h3><a href=\"{permalink}\">{title}</a></h3>\n"
            f"        {languages}\n"
            f"{description_line}"
            f"        <p class=\"post-meta\">{date_text}{topic_suffix}</p>\n"
            "      </article>"
        )
    if chinese:
        body = f'''<header class="blog-intro">
  <h1>欢迎来到 Qian 的博客</h1>
  <div class="intro-notes">
    <p>你好，我是 Qian Li。我在这里记录自己对轮胎行业、工业 AI、工程仿真与数字孪生的思考。本页的技术随想汇总我在所有领域的分析与想法；其中轮胎相关的随想同时汇集在<a href="{INTELLIGENCE_BASE}/zh/">轮胎情报</a>站点，工业 AI 相关的随想同时汇集在<a href="{ENGINEERING_BASE}/zh/">工程 AI</a>站点。每篇文章都先以中文写作，并同时提供中文和 English 两个版本。</p>
    <p lang="en">Hi, I am Qian Li. This is the Chinese home page of my blog. Every essay is written in Chinese first and published in both languages; the <a href="/">English home page</a> lists the same essays in English.</p>
  </div>
</header>
<section id="technical-essays" class="post-section" aria-labelledby="technical-essays-title">
  <h2 id="technical-essays-title">技术随想 · Technical thoughts</h2>
  <div class="post-list">
{chr(10).join(cards)}
  </div>
</section>
<section id="open-projects" class="post-section" aria-labelledby="open-projects-title">
  <h2 id="open-projects-title">开源项目 · Open-source projects</h2>
  <div class="post-list">
      <article class="post-preview">
        <h3><a href="/zh/projects.html#ai-robot-lamp">表现力 AI 机器人台灯</a></h3>
        <p>受 LeLamp 启发的表现力机器人台灯：面向儿童的具身 AI 互动平台，把仿真与数字孪生融入产品开发闭环。</p>
        <p class="post-meta">已有路线图 · Roadmap in place</p>
      </article>
      <article class="post-preview">
        <h3><a href="/zh/projects.html#personal-digital-twin">个人数字孪生短视频</a></h3>
        <p>输入口播文稿，自动生成由本人数字分身出镜、使用本人音色和目标方言讲述的短视频。</p>
        <p class="post-meta">计划已定稿，待启动 · Plan finalized</p>
      </article>
  </div>
  <p class="archive-link"><a href="/zh/projects.html">查看全部开源项目 →</a></p>
</section>'''
    else:
        body = f'''<header class="blog-intro">
  <h1>Welcome to Qian Li's Notes</h1>
  <div class="intro-notes">
    <p>Hi, I am Qian Li. I use this blog to document my thoughts on the tire industry, Industrial AI, engineering simulations, and digital twins. The technical thoughts on this page gather all of my analysis across every area; the tire-related pieces are also collected on the <a href="{INTELLIGENCE_BASE}/">Tire Intelligence</a> site, and the Industrial-AI-related pieces on the <a href="{ENGINEERING_BASE}/">Engineering AI</a> site. Every essay is written in Chinese first and published in both English and Chinese; use the language switch at the top of any page to change language.</p>
    <p lang="zh-CN">你好，我是 Qian Li。每篇文章都先以中文写作，再同步发布 English 版本。中文读者可以通过页面顶部的语言切换进入<a href="/zh/">中文首页</a>。</p>
  </div>
</header>
<section id="technical-essays" class="post-section" aria-labelledby="technical-essays-title">
  <h2 id="technical-essays-title">Technical thoughts · 技术随想</h2>
  <div class="post-list">
{chr(10).join(cards)}
  </div>
</section>
<section id="open-projects" class="post-section" aria-labelledby="open-projects-title">
  <h2 id="open-projects-title">Open-source projects · 开源项目</h2>
  <div class="post-list">
      <article class="post-preview">
        <h3><a href="/projects.html#ai-robot-lamp">Expressive AI Robotic Lamp</a></h3>
        <p>An expressive robotic lamp inspired by LeLamp: an embodied-AI interaction platform for children that builds simulation and digital twins into the product-development loop.</p>
        <p class="post-meta">Roadmap in place · 已有路线图</p>
      </article>
      <article class="post-preview">
        <h3><a href="/projects.html#personal-digital-twin">Personal Digital Twin for Short Videos</a></h3>
        <p>Given a spoken script, automatically generate a short video presented by my digital likeness in my own voice and the target dialect.</p>
        <p class="post-meta">Plan finalized · 计划已定稿，待启动</p>
      </article>
  </div>
  <p class="archive-link"><a href="/projects.html">See all open-source projects →</a></p>
</section>'''
    for source_text, target in local_replacements(config).items():
        body = body.replace(source_text, target)
    return metadata, body


def format_period(start_text: str, end_text: str) -> str:
    start = date.fromisoformat(start_text)
    end = date.fromisoformat(end_text)
    if start.year != end.year:
        return f"{start.strftime('%B')} {start.day}, {start.year}–{end.strftime('%B')} {end.day}, {end.year}"
    if start.month == end.month:
        return f"{start.strftime('%B')} {start.day}–{end.day}, {end.year}"
    return f"{start.strftime('%B')} {start.day}–{end.strftime('%B')} {end.day}, {end.year}"


def report_cards(
    reports: list[dict[str, object]], base: str, chinese: bool, zh_unit: str
) -> str:
    reports = sorted(reports, key=lambda item: str(item.get("period_end", "")), reverse=True)
    cards: list[str] = []
    for report in visible_items(reports, "zh-CN" if chinese else "en"):
        report_chinese = report.get("lang") == "zh-CN"
        title = html.escape(str(report.get("title", "Report")))
        permalink = f"{base}{str(report.get('permalink', '/'))}"
        period = f"{report['period_start']}–{report['period_end']}"
        count = html.escape(str(report.get("story_count", "")))
        languages = item_language_links(report, permalink, base)
        count_label = f"{count} {zh_unit}" if report_chinese else f"{count} stories"
        cards.append(
            f"      <article class=\"post-preview\" lang=\"{html.escape(str(report.get('lang', 'en')))}\">\n"
            f"        <h3><a href=\"{permalink}\">{title}</a></h3>\n"
            f"        {languages}\n"
            f"        <p class=\"post-meta\">{period} · {count_label}</p>\n"
            "      </article>"
        )
    return chr(10).join(cards)


def render_intelligence_index(
    config: dict[str, object], reports: list[dict[str, object]], chinese: bool
) -> tuple[dict[str, object], str]:
    source = INTELLIGENCE_ROOT / "zh" / "index.md" if chinese else INTELLIGENCE_ROOT / "index.md"
    metadata, _ = split_front_matter(source.read_text(encoding="utf-8"))
    cards = report_cards(reports, INTELLIGENCE_BASE, chinese, "条情报")
    related = related_essay_cards(load_related_essays(INTELLIGENCE_ROOT), chinese)
    if chinese:
        body = f'''<header class="blog-intro">
  <h1>轮胎与橡胶情报</h1>
  <div class="intro-notes">
    <p>本页首先汇集与轮胎与橡胶行业相关的全部技术随想——我自己的分析与判断，也是本站最重要的部分；随后是每周整理的全球轮胎与橡胶行业公开来源情报，由 AI 辅助收集并经人工审核，并特别关注中国轮胎行业。项目动机、框架和来源策略见<a href="{INTELLIGENCE_BASE}/zh/about.html">关于页面</a>。</p>
    <p lang="en">This is the Chinese home page. All tire-related technical thoughts come first, followed by the weekly public-source intelligence; the <a href="{INTELLIGENCE_BASE}/">English home page</a> lists the same content in English.</p>
  </div>
</header>
<section class="post-section" aria-labelledby="essays-title">
  <h2 id="essays-title">技术随想</h2>
  <p>与轮胎与橡胶行业相关的全部技术随想，发表于<a href="/zh/">主博客</a>。</p>
  <div class="post-list">
{related}
  </div>
</section>
<section class="post-section" aria-labelledby="weekly-title">
  <h2 id="weekly-title">每周情报</h2>
  <div class="post-list">
{cards}
  </div>
</section>'''
    else:
        body = f'''<header class="blog-intro">
  <h1>Tire &amp; Rubber Intelligence</h1>
  <div class="intro-notes">
    <p>This page first gathers all tire-related technical thoughts — my own analysis and judgment, the most important part of this site — followed by weekly public-source intelligence on the global tire and rubber industry, collected with AI assistance and reviewed by a human, with a special focus on the Chinese tire industry. See the <a href="{INTELLIGENCE_BASE}/about.html">About page</a> for the motivation, framework, and source strategy.</p>
    <p lang="zh-CN">所有内容先以中文写作，再同步发布 English 版本。中文读者可以通过页面顶部的语言切换进入<a href="{INTELLIGENCE_BASE}/zh/">中文首页</a>。</p>
  </div>
</header>
<section class="post-section" aria-labelledby="essays-title">
  <h2 id="essays-title">Technical thoughts</h2>
  <p>All technical thoughts related to the tire and rubber industry, published on the <a href="/">main blog</a>.</p>
  <div class="post-list">
{related}
  </div>
</section>
<section class="post-section" aria-labelledby="weekly-title">
  <h2 id="weekly-title">Weekly intelligence</h2>
  <div class="post-list">
{cards}
  </div>
</section>'''
    return metadata, body


def render_engineering_index(
    config: dict[str, object], reports: list[dict[str, object]], chinese: bool
) -> tuple[dict[str, object], str]:
    source = ENGINEERING_ROOT / "zh" / "index.md" if chinese else ENGINEERING_ROOT / "index.md"
    metadata, _ = split_front_matter(source.read_text(encoding="utf-8"))
    cards = report_cards(reports, ENGINEERING_BASE, chinese, "篇资料")
    related = related_essay_cards(load_related_essays(ENGINEERING_ROOT), chinese)
    if chinese:
        body = f'''<header class="blog-intro">
  <h1>工程 AI 情报</h1>
  <div class="intro-notes">
    <p>本页首先汇集与工业 AI、工程仿真和数字孪生相关的全部技术随想——我自己的分析与判断，也是本站最重要的部分；随后是每月综述工程软件、建模与仿真、数字孪生、工业应用、科研、标准和技术项目中的公开 AI 资料。范围与来源方法见<a href="{ENGINEERING_BASE}/zh/about.html">关于页面</a>。</p>
    <p lang="en">This is the Chinese home page. All Industrial-AI-related technical thoughts come first, followed by the monthly public-source literature review; the <a href="{ENGINEERING_BASE}/">English home page</a> lists the same content in English.</p>
  </div>
</header>
<section class="post-section" aria-labelledby="essays-title">
  <h2 id="essays-title">技术随想</h2>
  <p>与工业 AI、工程仿真和数字孪生相关的全部技术随想，发表于<a href="/zh/">主博客</a>。</p>
  <div class="post-list">
{related}
  </div>
</section>
<section class="post-section" aria-labelledby="monthly-title">
  <h2 id="monthly-title">月度情报</h2>
  <div class="post-list">
{cards}
  </div>
</section>'''
    else:
        body = f'''<header class="blog-intro">
  <h1>Engineering AI Intelligence</h1>
  <div class="intro-notes">
    <p>This page first gathers all Industrial-AI-related technical thoughts — my own analysis and judgment, the most important part of this site — followed by the monthly public-source literature review of AI in engineering software, modeling and simulation, Digital Twins, industrial applications, research, standards, and technical projects. See the <a href="{ENGINEERING_BASE}/about.html">About page</a> for scope and source methods.</p>
    <p lang="zh-CN">所有内容先以中文写作，再同步发布 English 版本。中文读者可以通过页面顶部的语言切换进入<a href="{ENGINEERING_BASE}/zh/">中文首页</a>。</p>
  </div>
</header>
<section class="post-section" aria-labelledby="essays-title">
  <h2 id="essays-title">Technical thoughts</h2>
  <p>All technical thoughts related to Industrial AI, engineering simulation, and digital twins, published on the <a href="/">main blog</a>.</p>
  <div class="post-list">
{related}
  </div>
</section>
<section class="post-section" aria-labelledby="monthly-title">
  <h2 id="monthly-title">Monthly intelligence</h2>
  <div class="post-list">
{cards}
  </div>
</section>'''
    return metadata, body


def render_layout(
    config: dict[str, object],
    metadata: dict[str, object],
    content: str,
    page_url: str,
    section: str,
) -> str:
    baseurl = str(config.get("baseurl", ""))
    site_title = str(config.get("title", "Qian Li"))
    page_title = str(metadata.get("title", ""))
    page_lang = str(metadata.get("lang", config.get("lang", "en")))
    chinese = page_lang == "zh-CN"
    html_title = site_title if page_title in {"Home", "首页"} else f"{page_title} · {site_title}"
    description = str(metadata.get("description", config.get("description", "")))
    is_article = metadata.get("page_class") == "article-page" or "/posts/" in page_url or "/reports/" in page_url
    body_class = ' class="article-page"' if is_article else ""
    nav = str(metadata.get("nav", ""))
    technical_current = ' aria-current="page"' if section == "main" and nav in {"home", "essays"} else ""
    intelligence_current = (
        ' aria-current="page"' if section == "intelligence" and nav != "about" else ""
    )
    engineering_current = (
        ' aria-current="page"' if section == "engineering" and nav != "about" else ""
    )
    if section == "intelligence":
        about_href = f"{INTELLIGENCE_BASE}{'/zh' if chinese else ''}/about.html"
        section_base = INTELLIGENCE_BASE
    elif section == "engineering":
        about_href = f"{ENGINEERING_BASE}{'/zh' if chinese else ''}/about.html"
        section_base = ENGINEERING_BASE
    else:
        about_href = f"{'/zh' if chinese else ''}/about.html"
        section_base = ""
    about_current = ' aria-current="page"' if nav == "about" else ""
    year = date.today().year
    related = ""
    if metadata.get("related_url"):
        related_url = str(metadata["related_url"])
        related_title = html.escape(str(metadata.get("related_title", "Related reading")))
        related_label = "相关阅读：" if chinese else "Related:"
        related = f'<aside class="related-reading"><strong>{related_label}</strong> <a href="{related_url}">{related_title}</a></aside>'
    translation_url = metadata.get("translation_url")
    alternate = ""
    language_switch = ""
    if translation_url:
        translation_href = f"{section_base}{translation_url}"
        alternate_lang = "en" if chinese else "zh-CN"
        alternate = f'<link rel="alternate" hreflang="{alternate_lang}" href="{translation_href}">'
        if chinese:
            language_switch = f'<div class="page-width language-switch" aria-label="语言切换"><a lang="en" href="{translation_href}">English</a><span aria-hidden="true">|</span><span aria-current="page">中文</span></div>'
        else:
            language_switch = f'<div class="page-width language-switch" aria-label="Language switch"><span aria-current="page">English</span><span aria-hidden="true">|</span><a lang="zh-CN" href="{translation_href}">中文</a></div>'
    home_path = "/zh/" if chinese else "/"
    site_name = "Qian 的博客" if chinese else "Qian Li's Notes"
    skip_label = "跳至正文" if chinese else "Skip to content"
    nav_label = "主导航" if chinese else "Primary navigation"
    technical_label = "技术随想" if chinese else "Technical thoughts"
    intelligence_label = "轮胎情报" if chinese else "Tire intelligence"
    engineering_label = "工程 AI" if chinese else "Engineering AI"
    projects_label = "开源项目" if chinese else "Open projects"
    projects_href = f"{'/zh' if chinese else ''}/projects.html"
    projects_current = ' aria-current="page"' if nav == "projects" else ""
    about_label = "关于" if chinese else "About"
    if chinese:
        scope_note = "<p class=\"site-scope-note\"><strong>范围说明：</strong>本项目观察公开信号，因此公开发布活跃的机构会被更多收录。没有公开信号并不等于没有相关活动。</p>"
        footer_text = f"© {year} Qian Li · 技术随想与公开来源情报。"
    else:
        scope_note = '<p class="site-scope-note"><strong>Scope note:</strong> This project observes public signals, which overrepresent publication-active organizations. Absence of a public signal does not prove inactivity.</p>'
        footer_text = f"© {year} Qian Li · Technical thoughts and public-source intelligence."
    return f"""<!doctype html>
<html lang="{html.escape(page_lang)}">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="color-scheme" content="light">
    <title>{html.escape(html_title)}</title>
    <meta name="description" content="{html.escape(description, quote=True)}">
    <link rel="canonical" href="{html.escape(page_url, quote=True)}">
    <link rel="alternate" hreflang="{html.escape(page_lang)}" href="{html.escape(page_url, quote=True)}">
    {alternate}
    <link rel="stylesheet" href="{baseurl}/assets/css/site.css">
  </head>
  <body{body_class}>
    <a class="skip-link" href="#main-content">{skip_label}</a>
    <header class="site-header">
      <div class="page-width header-inner">
        <a class="site-name" href="{home_path}">{site_name}</a>
        <nav class="site-nav" aria-label="{nav_label}">
          <a href="{home_path}#technical-essays"{technical_current}>{technical_label}</a>
          <a href="{INTELLIGENCE_BASE}{home_path}"{intelligence_current}>{intelligence_label}</a>
          <a href="{ENGINEERING_BASE}{home_path}"{engineering_current}>{engineering_label}</a>
          <a href="{projects_href}"{projects_current}>{projects_label}</a>
          <a href="{about_href}"{about_current}>{about_label}</a>
        </nav>
      </div>
    </header>
    {language_switch}
    <main id="main-content" class="page-width main-content">
{content}
{related}
    </main>
    <footer class="site-footer">
      <div class="page-width">
        {scope_note}
        <p>{footer_text}</p>
      </div>
    </footer>
  </body>
</html>
"""


class PreviewHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        path = unquote(urlsplit(self.path).path)
        normalized = path.rstrip("/") or "/"

        if normalized == "/assets/css/site.css":
            self.send_file(MAIN_ROOT / "assets" / "css" / "site.css")
            return
        if normalized == f"{INTELLIGENCE_BASE}/assets/css/site.css":
            self.send_file(INTELLIGENCE_ROOT / "assets" / "css" / "site.css")
            return
        if normalized == f"{ENGINEERING_BASE}/assets/css/site.css":
            self.send_file(ENGINEERING_ROOT / "assets" / "css" / "site.css")
            return
        if normalized.startswith("/images/"):
            relative = normalized.removeprefix("/")
            candidate = (MAIN_ROOT / relative).resolve()
            if MAIN_ROOT.resolve() in candidate.parents and candidate.is_file():
                self.send_file(candidate)
                return

        main_config = load_config(MAIN_ROOT)
        intelligence_config = load_config(INTELLIGENCE_ROOT)
        engineering_config = load_config(ENGINEERING_ROOT)
        essays = load_collection(MAIN_ROOT, "posts", "essay")
        reports = load_collection(INTELLIGENCE_ROOT, "reports", "weekly_report")
        engineering_reports = load_collection(ENGINEERING_ROOT, "reports", "monthly_report")

        if normalized == "/":
            metadata, content = render_main_index(main_config, essays, chinese=False)
            self.send_page(render_layout(main_config, metadata, content, "/", "main"))
            return
        if normalized == "/zh":
            metadata, content = render_main_index(main_config, essays, chinese=True)
            self.send_page(render_layout(main_config, metadata, content, "/zh/", "main"))
            return
        if normalized == "/about.html":
            metadata, body = split_front_matter((MAIN_ROOT / "about.md").read_text(encoding="utf-8"))
            content = markdown_to_html(body, local_replacements(main_config))
            self.send_page(render_layout(main_config, metadata, content, path, "main"))
            return
        if normalized == "/zh/about.html":
            metadata, body = split_front_matter(
                (MAIN_ROOT / "zh" / "about.md").read_text(encoding="utf-8")
            )
            content = markdown_to_html(body, local_replacements(main_config))
            self.send_page(render_layout(main_config, metadata, content, path, "main"))
            return
        if normalized == "/projects.html":
            metadata, body = split_front_matter(
                (MAIN_ROOT / "projects.md").read_text(encoding="utf-8")
            )
            content = markdown_to_html(body, local_replacements(main_config))
            self.send_page(render_layout(main_config, metadata, content, path, "main"))
            return
        if normalized == "/zh/projects.html":
            metadata, body = split_front_matter(
                (MAIN_ROOT / "zh" / "projects.md").read_text(encoding="utf-8")
            )
            content = markdown_to_html(body, local_replacements(main_config))
            self.send_page(render_layout(main_config, metadata, content, path, "main"))
            return
        for essay in essays:
            if normalized == str(essay.get("permalink", "")).rstrip("/"):
                content = markdown_to_html(str(essay["body"]), local_replacements(main_config))
                self.send_page(render_layout(main_config, essay, content, path, "main"))
                return

        if normalized == INTELLIGENCE_BASE:
            metadata, content = render_intelligence_index(intelligence_config, reports, chinese=False)
            self.send_page(
                render_layout(intelligence_config, metadata, content, path, "intelligence")
            )
            return
        if normalized == f"{INTELLIGENCE_BASE}/zh":
            metadata, content = render_intelligence_index(intelligence_config, reports, chinese=True)
            self.send_page(
                render_layout(intelligence_config, metadata, content, path, "intelligence")
            )
            return
        if normalized == f"{INTELLIGENCE_BASE}/about.html":
            metadata, body = split_front_matter(
                (INTELLIGENCE_ROOT / "about.md").read_text(encoding="utf-8")
            )
            content = markdown_to_html(body, local_replacements(intelligence_config))
            self.send_page(
                render_layout(intelligence_config, metadata, content, path, "intelligence")
            )
            return
        if normalized == f"{INTELLIGENCE_BASE}/zh/about.html":
            metadata, body = split_front_matter(
                (INTELLIGENCE_ROOT / "zh" / "about.md").read_text(encoding="utf-8")
            )
            content = markdown_to_html(body, local_replacements(intelligence_config))
            self.send_page(
                render_layout(intelligence_config, metadata, content, path, "intelligence")
            )
            return
        for report in reports:
            permalink = f"{INTELLIGENCE_BASE}{str(report.get('permalink', '/')).rstrip('/')}"
            if normalized == permalink:
                content = markdown_to_html(
                    str(report["body"]), local_replacements(intelligence_config)
                )
                self.send_page(
                    render_layout(intelligence_config, report, content, path, "intelligence")
                )
                return

        if normalized == ENGINEERING_BASE:
            metadata, content = render_engineering_index(engineering_config, engineering_reports, chinese=False)
            self.send_page(
                render_layout(engineering_config, metadata, content, path, "engineering")
            )
            return
        if normalized == f"{ENGINEERING_BASE}/zh":
            metadata, content = render_engineering_index(engineering_config, engineering_reports, chinese=True)
            self.send_page(
                render_layout(engineering_config, metadata, content, path, "engineering")
            )
            return
        if normalized == f"{ENGINEERING_BASE}/about.html":
            metadata, body = split_front_matter(
                (ENGINEERING_ROOT / "about.md").read_text(encoding="utf-8")
            )
            content = markdown_to_html(body, local_replacements(engineering_config))
            self.send_page(
                render_layout(engineering_config, metadata, content, path, "engineering")
            )
            return
        if normalized == f"{ENGINEERING_BASE}/zh/about.html":
            metadata, body = split_front_matter(
                (ENGINEERING_ROOT / "zh" / "about.md").read_text(encoding="utf-8")
            )
            content = markdown_to_html(body, local_replacements(engineering_config))
            self.send_page(
                render_layout(engineering_config, metadata, content, path, "engineering")
            )
            return
        for report in engineering_reports:
            permalink = f"{ENGINEERING_BASE}{str(report.get('permalink', '/')).rstrip('/')}"
            if normalized == permalink:
                content = markdown_to_html(
                    str(report["body"]), local_replacements(engineering_config)
                )
                self.send_page(
                    render_layout(engineering_config, report, content, path, "engineering")
                )
                return

        self.send_error(404, "Preview page not found")

    def send_page(self, page: str) -> None:
        self.send_bytes(page.encode("utf-8"), "text/html; charset=utf-8")

    def send_file(self, path: Path) -> None:
        if not path.is_file():
            self.send_error(404, "Preview asset not found")
            return
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        self.send_bytes(path.read_bytes(), content_type)

    def send_bytes(self, content: bytes, content_type: str) -> None:
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format: str, *args: object) -> None:
        print(f"{self.address_string()} - {format % args}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Preview Qian Li public websites locally")
    parser.add_argument("--port", type=int, default=4000)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    if not INTELLIGENCE_ROOT.is_dir():
        raise SystemExit(f"Sibling intelligence repository not found: {INTELLIGENCE_ROOT}")
    if not ENGINEERING_ROOT.is_dir():
        raise SystemExit(f"Sibling Engineering AI repository not found: {ENGINEERING_ROOT}")
    server = ThreadingHTTPServer(("127.0.0.1", args.port), PreviewHandler)
    root_url = f"http://127.0.0.1:{args.port}/"
    print(f"Technical Thoughts: {root_url}  (Chinese: {root_url}zh/)")
    print(f"Intelligence: {root_url.rstrip('/')}{INTELLIGENCE_BASE}/  (Chinese: .../zh/)")
    print(f"Engineering AI: {root_url.rstrip('/')}{ENGINEERING_BASE}/  (Chinese: .../zh/)")
    print("Save a website file and refresh the browser to see the change.")
    print("Press Ctrl+C to stop the preview server.")
    if not args.no_browser:
        threading.Timer(0.4, lambda: webbrowser.open(root_url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPreview stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
