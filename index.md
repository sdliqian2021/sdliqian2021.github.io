---
layout: default
title: 首页
description: Qian Li 关于工业 AI、仿真、数字孪生与轮胎行业的学习思考。
lang: zh-CN
nav: home
---

<header class="blog-intro">
  <h1>欢迎来到 Qian 的博客</h1>
  <div class="intro-notes">
    <p>你好，我是 Qian Li。我在这里记录自己对轮胎行业、工业 AI、工程仿真与数字孪生的思考。本页的技术随想汇总我在所有领域的分析与想法；其中轮胎相关的随想同时汇集在<a href="{{ site.tire_intelligence_url }}/">轮胎情报</a>站点，工业 AI 相关的随想同时汇集在<a href="{{ site.engineering_ai_url }}/">工程 AI</a>站点。每篇文章都提供中文和 English 两个版本。</p>
    <p lang="en">Hi, I am Qian Li. I use this blog to document my thoughts on the tire industry, Industrial AI, engineering simulations, and digital twins. Technical thoughts on this page gathers all of my analysis across every area; the tire-related pieces are also collected on the Tire Intelligence site, and the Industrial-AI-related pieces on the Engineering AI site. Every essay is available in both Chinese and English.</p>
  </div>
</header>

<section id="technical-essays" class="post-section" aria-labelledby="technical-essays-title">
  <h2 id="technical-essays-title">技术随想 · Technical thoughts</h2>
  {% assign essays = site.pages | where: "content_type", "essay" | sort: "display_order" %}
  {% assign chinese_essays = essays | where: "lang", "zh-CN" %}
  <div class="post-list">
    {% for essay in chinese_essays %}
      <article class="post-preview">
        <h3><a href="{{ essay.url | relative_url }}">{{ essay.title }}</a></h3>
        {% if essay.translation_url %}
          <p class="report-languages"><a lang="zh-CN" href="{{ essay.url | relative_url }}">中文</a><span aria-hidden="true">|</span><a lang="en" href="{{ essay.translation_url | relative_url }}">English</a></p>
        {% else %}
          <p class="report-languages"><a lang="zh-CN" href="{{ essay.url | relative_url }}">中文</a></p>
        {% endif %}
        {% if essay.description %}<p>{{ essay.description }}</p>{% endif %}
        <p class="post-meta">
          {{ essay.updated | default: essay.published | date: "%Y-%m-%d" }}
          {% if essay.topics %} · {{ essay.topics | join: ", " }}{% endif %}
        </p>
      </article>
    {% endfor %}
    {% for essay in essays %}
      {% unless essay.translation_key %}
        <article class="post-preview" lang="{{ essay.lang | default: 'en' }}">
          <h3><a href="{{ essay.url | relative_url }}">{{ essay.title }}</a></h3>
          <p class="report-languages"><a href="{{ essay.url | relative_url }}">English</a></p>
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
  <h2 id="open-projects-title">开源项目 · Open-source projects</h2>
  <div class="post-list">
    <article class="post-preview">
      <h3><a href="{{ '/zh/projects.html' | relative_url }}#ai-robot-lamp">AI 机器人台灯</a></h3>
      <p>一盏会看、会听、会动的桌面台灯：用多模态 AI 感知环境，用拟人化的动作与人交互。</p>
      <p class="post-meta">构想阶段 · Concept stage</p>
    </article>
    <article class="post-preview">
      <h3><a href="{{ '/zh/projects.html' | relative_url }}#personal-digital-twin">个人数字孪生主播</a></h3>
      <p>为自己建一个数字分身，让它代替我出镜，播报我整理的轮胎与工程 AI 内容。</p>
      <p class="post-meta">构想阶段 · Concept stage</p>
    </article>
  </div>
  <p class="archive-link"><a href="{{ '/zh/projects.html' | relative_url }}">查看全部开源项目 →</a></p>
</section>
