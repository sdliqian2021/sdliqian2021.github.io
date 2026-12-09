---
layout: default
title: Home
description: Qian Li's learning thoughts on Industrial AI, simulation, digital twins, and the tire industry.
lang: en
translation_key: blog-home
translation_url: /zh/
nav: home
---

<header class="blog-intro">
  <h1>Welcome to Qian Li's Notes</h1>
  <div class="intro-notes">
    <p>Hi, I am Qian Li. I use this blog to document my thoughts on the tire industry, Industrial AI, engineering simulations, and digital twins. The technical thoughts on this page gather all of my analysis across every area; the tire-related pieces are also collected on the <a href="{{ site.tire_intelligence_url }}/">Tire Intelligence</a> site, and the Industrial-AI-related pieces on the <a href="{{ site.engineering_ai_url }}/">Engineering AI</a> site. Every essay is written in Chinese first and published in both English and Chinese; use the language switch at the top of any page to change language.</p>
    <p lang="zh-CN">你好，我是 Qian Li。每篇文章都先以中文写作，再同步发布 English 版本。中文读者可以通过页面顶部的语言切换进入<a href="{{ '/zh/' | relative_url }}">中文首页</a>。</p>
  </div>
</header>

<section id="technical-essays" class="post-section" aria-labelledby="technical-essays-title">
  <h2 id="technical-essays-title">Technical thoughts · 技术随想</h2>
  {% assign essays = site.pages | where: "content_type", "essay" | sort: "display_order" %}
  {% assign english_essays = essays | where: "lang", "en" %}
  <div class="post-list">
    {% for essay in english_essays %}
      <article class="post-preview">
        <h3><a href="{{ essay.url | relative_url }}">{{ essay.title }}</a></h3>
        {% if essay.translation_url %}
          <p class="report-languages"><a lang="en" href="{{ essay.url | relative_url }}">English</a><span aria-hidden="true">|</span><a lang="zh-CN" href="{{ essay.translation_url | relative_url }}">中文</a></p>
        {% else %}
          <p class="report-languages"><a lang="en" href="{{ essay.url | relative_url }}">English</a></p>
        {% endif %}
        {% if essay.description %}<p>{{ essay.description }}</p>{% endif %}
        <p class="post-meta">
          {{ essay.updated | default: essay.published | date: "%Y-%m-%d" }}
          {% if essay.topics %} · {{ essay.topics | join: ", " }}{% endif %}
        </p>
      </article>
    {% endfor %}
    {% for essay in essays %}
      {% unless essay.translation_key or essay.lang == "en" %}
        <article class="post-preview" lang="{{ essay.lang | default: 'zh-CN' }}">
          <h3><a href="{{ essay.url | relative_url }}">{{ essay.title }}</a></h3>
          <p class="report-languages"><a lang="zh-CN" href="{{ essay.url | relative_url }}">中文</a></p>
          {% if essay.description %}<p>{{ essay.description }}</p>{% endif %}
          <p class="post-meta">
            {{ essay.updated | default: essay.published | date: "%Y-%m-%d" }}
            {% if essay.topics %} · {{ essay.topics | join: ", " }}{% endif %}
          </p>
        </article>
      {% endunless %}
    {% endfor %}
  </div>
</section>

<section id="open-projects" class="post-section" aria-labelledby="open-projects-title">
  <h2 id="open-projects-title">Open-source projects · 开源项目</h2>
  <div class="post-list">
    <article class="post-preview">
      <h3><a href="{{ '/projects.html' | relative_url }}#ai-robot-lamp">Expressive AI Robotic Lamp</a></h3>
      <p>An expressive robotic lamp inspired by LeLamp: an embodied-AI interaction platform for children that builds simulation and digital twins into the product-development loop.</p>
      <p class="post-meta">Roadmap in place · 已有路线图</p>
    </article>
    <article class="post-preview">
      <h3><a href="{{ '/projects.html' | relative_url }}#personal-digital-twin">Personal Digital Twin for Short Videos</a></h3>
      <p>Given a spoken script, automatically generate a short video presented by my digital likeness in my own voice and the target dialect.</p>
      <p class="post-meta">Plan finalized · 计划已定稿，待启动</p>
    </article>
  </div>
  <p class="archive-link"><a href="{{ '/projects.html' | relative_url }}">See all open-source projects →</a></p>
</section>
