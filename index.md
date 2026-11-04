---
layout: default
title: Home
description: Qian Li's learning thoughts on Industrial AI, simulation, digital twins, and the tire industry.
nav: home
---

<header class="blog-intro">
  <h1>欢迎来到 Qian 的博客</h1>
  <div class="intro-notes">
    <p>你好，我是 Qian Li。我在这里记录自己对轮胎行业、工业 AI、工程仿真与数字孪生的思考。每篇文章都提供中文和 English 两个版本。</p>
    <p lang="en">Hi, I am Qian Li. I use this blog to document my thoughts on the tire industry, Industrial AI, engineering simulations, and digital twins. Every essay is available in both Chinese and English.</p>
  </div>
</header>

<section id="technical-essays" class="post-section" aria-labelledby="technical-essays-title">
  <h2 id="technical-essays-title">技术随笔 · Technical thoughts</h2>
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
