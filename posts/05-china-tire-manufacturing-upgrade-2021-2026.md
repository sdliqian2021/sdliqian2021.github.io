---
layout: default
title: "China's Tire Manufacturing Upgrade: A 2021–2026 Review and a 2031 Outlook"
description: "An evidence-graded review of China's tire manufacturing upgrade path, from automation and equipment localization to industrial software and AI applications."
content_type: essay
lang: en
translation_key: "essay-05-china-tire-manufacturing-upgrade-2021-2026"
translation_url: "/zh/posts/china-tire-manufacturing-upgrade-2021-2026.html"
published: 2026-09-01
updated: 2026-11-03
permalink: /posts/china-tire-manufacturing-upgrade-2021-2026.html
nav: essays
page_class: article-page
display_order: 70
topics:
  - Tire Industry
  - Smart Manufacturing
  - China
---

# China's Tire Manufacturing Upgrade: A 2021–2026 Review and a 2031 Outlook

## Before I Start

Reading the news about Chinese tire plants these past few years, the phrases "smart factory," "lights-out workshop," and "unmanned factory" have appeared so often that I've grown a bit numb to them. Every few weeks another plant announces it has made some list, accompanied by a photo of a workshop empty of people and a few handsome percentages. I work in tires, and I know how many steps from mixing to curing still rest on the feel of experienced operators, so every time I see one of these articles, my first reaction is: who measured this number, against what baseline, and on which line?

【To be added: what I actually saw in the lights-out workshop at the new plant I visited myself, and the question I asked the workshop supervisor that day】

This note is my attempt to answer that doubt seriously. I went through the publicly available Chinese and English materials I could find from 2021 to August 2026 — policy documents, association reports, corporate annual reports, local media, supplier case studies, and the World Economic Forum's selections — put them all together, and then labeled each claim with how far it has actually progressed and how credible it is. The result turned out to be more complicated than I expected.

Let me state my current view first. Over these five years, China's tire industry did not leap from "manual" to "automated" in one step; rather, three things have been stacked on top of each other, happening simultaneously.

The first is already daily routine at leading plants. Automated material conveying, robots, automated inspection, centralized control, MES/WMS/APS, and end-to-end traceability systems. Visit any new plant of a top-tier company and you'll see it — nothing new anymore.

The second is moving from demonstration to deployment. Digital twins, industrial internet platforms, AI-assisted design, process optimization, predictive analytics, plant-wide data integration. Some plants have genuinely done it; some plants call their traceability system a digital twin — more on that later.

The third has only just begun shifting from pilots into production: industrial large models, AI agents, autonomous scheduling, carbon-aware manufacturing, and simulation-led product and process development. At this layer, what I've seen are mostly directions and pilots; very few can produce operating results.

This judgment lines up with the China Rubber Industry Association's (CRIA) own assessment: China is strong in manufacturing hardware and core process equipment, and relatively weak in industrial software, large models, and intelligent agents. [[17]](#ref-17)

The single case I trust most in this whole piece is Guizhou Tire (Guiyang). In January 2025 it was selected into the World Economic Forum's Global Lighthouse Network. That plant makes highly customized heavy-duty products, deployed more than 40 Fourth Industrial Revolution applications, and the World Economic Forum reports a 57% reduction in defect rate, a 68% increase in labor productivity, and a 34% reduction in inventory. These numbers came from an external assessment, which carries entirely different weight from a company's self-declared "smart factory," so I will keep coming back to it as a yardstick throughout. [[5]](#ref-5)

As for the overall judgment, I'm willing to say this transformation is real, but very uneven. The evidence is hardest at a handful of leading companies and gets thinner and thinner as you look toward the long tail of producers. Competitive advantage really is shifting. It used to rest on low-cost mass production; now it rests on automated scale, high equipment utilization, lower labor intensity, digital process control, flexible manufacturing, increasingly localized equipment, AI-assisted engineering, green production, and the ability to make tires with more demanding manufacturing requirements. But the moment the claim escalates to "AI-native" or "fully autonomous" manufacturing, the evidence in my hands can no longer support it.

---

## How I Graded the Evidence

The easiest mistake when reading this kind of material is to treat publicity as proof. So I give every claim two labels.

The first label is implementation status, in four tiers.

| Status | Meaning |
|---|---|
| **Announced / planned** | A goal, an investment plan, or a technology intended for adoption. Not counted as achieved. |
| **Under construction / being deployed** | Physical construction or system deployment has been reported, with no operating results yet. |
| **Commissioned / operating** | A production line, plant, or software is reported as running, but reliable before/after metrics may be missing. |
| **Proven results** | Operating performance has been reported with quantitative results (productivity, defects, cycle time, cost, energy, inventory). |

The second label is credibility. World Economic Forum validation, government standards, regulatory filings, and audited disclosures get the highest weight from me. Company websites and local-government coverage are useful for technical detail — they tell you which systems were installed and which equipment was brought in — but the performance numbers inside them, unless corroborated, I record uniformly as company self-reported. Supplier case studies can confirm what equipment was installed, but suppliers have something to sell, so I discount their numbers.

Evidence cutoff is August 14, 2026, searched in both Chinese and English.

---

## Automation, Robots, and Smart Factories: Who Has Actually Done It

Let me first lay the major companies out in one table.

| Company | Plant | Status | Evidence source | Credibility |
|---|---|---|---|---|
| **Guizhou Tire** | Guiyang | Proven results | World Economic Forum Lighthouse factory[[5]](#ref-5) | **High** |
| **Zhongce Rubber** | Hangzhou Qiantang "Future Factory" | Proven results | Local media + named management sources; MIIT recognition[[6]](#ref-6) | **Medium-high** |
| **Prinx Chengshan** | Shandong | Proven results | Local media, company disclosures[[10]](#ref-10) | **Medium** |
| **Doublestar** | Dongjiakou "Industry 4.0" | Proven results, less verified | Industry association / company reporting[[11]](#ref-11) | **Medium-low** |
| **Sentury Tire** | Qingdao | Operating / partial | Company announcements + Cimcorp supplier case study[[12]](#ref-12)[[13]](#ref-13) | **Medium** |
| **Linglong** | Domestic + Zrenjanin (Serbia) | Commissioned / operating | Company + MIIT selection; OEM audits[[7]](#ref-7) | **Deployment medium-high / effect magnitude low** |
| **Sailun** | Qingdao + overseas | Operating, green results proven | Sustainability disclosures[[8]](#ref-8)[[9]](#ref-9) | **Medium-high (environmental)** |
| **Triangle** | High-performance passenger tire smart factory | Operating / certified | Company + Shandong provincial smart factory list[[14]](#ref-14) | **Capability medium / results low** |

### The Ones Who Can Produce KPIs

Guizhou Tire's numbers were covered above, with the highest credibility. [[5]](#ref-5)
Defect rate −57%, labor productivity +68%, inventory −34%.
The Guiyang municipal government has given another set of numbers: energy consumption −43%, capacity +20%, headcount −29%. I find them believable, but they are not in the dataset validated by the World Economic Forum, so I keep them separate.

For Zhongce Rubber's "Future Factory" I have two sets of numbers, with different scopes, which need to be discussed separately. [[6]](#ref-6)
At the production-line level: a representative line went from 450 workers to 140, with a daily output of 13,000 tires, a 0.8-percentage-point improvement in pass rate, more than 10 million yuan in avoided losses per year, 50% faster order changeovers, and a production cycle shortened from 30 days to 15. That line involved an investment of roughly 500 million yuan, carries more than 10,000 sensors, and its AI-controlled five-compound rubber extrusion achieves a precision of 0.01 mm.
At the plant-wide level: headcount down from about 10,000 to about 2,000, OEE of 92%, a 35-second building takt time, 99.8% vision-inspection consistency, development cycles shortened by 50%, efficiency up 50%.
These two sets describe different scopes — one line versus one plant — and may even involve different sites. I trust the production-line set of 450→140 more: the source is specific and the scope is clear. The plant-wide 10,000→2,000 I treat as a broader-scope, lower-credibility company claim. I did not quietly pick one; I'm laying out both.

Prinx Chengshan: CNC penetration >80%, efficiency +23.4%, labor cost −30%, roughly 120 million yuan per year saved in production and operating costs; 140 million yuan invested in 2024 to retrofit old lines. Company figures disclosed via local media, medium credibility. [[10]](#ref-10)

Doublestar: reported production efficiency roughly 3x, defect rate reduced by more than 80%. No independent audit. I don't quite believe that "3x" — more precisely, I don't know what it was compared against. [[11]](#ref-11)

Sentury Tire (Qingdao, via Cimcorp): plant utilization 72% → 96.5%, roughly +3,800 tires/day, 100% green-tire availability at the curing step. Supplier-reported, undated, so it doesn't count as a clean 2021–26 increment. [[13]](#ref-13)

MIIT's national averages (for Excellence-level smart factories): development cycle −28.4%, production efficiency +22.3%, defect rate −50.2%, carbon emissions −20.4%.

There is one point I want to make repeatedly. A "smart factory" award proves that capabilities were installed; it does not prove how much productivity or quality actually improved. Guizhou Tire stands out precisely because, beyond the technology, it delivered measured results.

---

## AI, Digital Twins, MES, and Industrial Software

AI adoption is real, and it is uneven. Compound/material optimization, process control, predictive maintenance, machine-vision inspection, quality/yield prediction, demand forecasting, product simulation — these are mature for selected prediction, inspection, and design tasks. Truly autonomous end-to-end production is still emergent, far from standard equipment.

The term "digital twin" deserves a few sentences of its own.
Zhongce has a plant-wide twin, tens of thousands of sensors, real-time visualization. [[6]](#ref-6)
Linglong has a 3D factory model synchronized with production. [[7]](#ref-7)
But many things called "digital twins" in public materials (some of Sailun's references are an example) are closer to product traceability or digitized production records, still some distance from a well-validated engineering twin. The term is being used far too loosely these days. [[20]](#ref-20)

On industrial software, the typical architecture is PLM → APS → MES → WMS → ERP → quality/QMS, strung together by the industrial internet. The systems disclosed by each company are as follows.

| Company | Disclosed systems |
|---|---|
| Linglong | SAP + SRM + APS + MES + AI vision (+ PLM/TDM, QMS, EAMS, TMS) |
| Triangle | ERP + PLM + MES + WMS + EAM + CRM + central control / cloud |
| Prinx Chengshan | PLM + MES |
| Sailun | MES + WMS + RFID |
| Sentury | Five modules: control · execution · warehousing & logistics · barcode inspection · scheduling |

GB/T 45018-2024, the "Data Dictionary for Intelligent Tire Manufacturing" issued in November 2024, is in my view the single most important item in this section. Without a unified data dictionary, the systems above cannot talk to each other, and data-driven applications are a non-starter. [[17]](#ref-17)

---

## Process and Equipment

On the building side, MESNAC's NPS single-stage tire building machine is reported at a 35-second per-tire takt, with machine vision plus robotics plus self-learning software, one operator overseeing several machines; the weighing and curing workshops are built "lights-out." These figures come from the supplier, and I found no independent factory benchmark to check them against. [[15]](#ref-15)

On inspection, Zhongce, Linglong, Sailun, and Guizhou Tire are all using AI machine vision — up to 200 fps, automatic defect detection, real-time quality feedback.

Logistics is the familiar package of AGVs, overhead monorail conveying, RFID traceability, and automated warehouses. Zhongce's "Future Factory" reports raw-material turnover +40% and inventory cost −30%.

Equipment localization is, in my view, the genuinely new capability of these five years. According to CRIA's rubber machinery analysis (November 2025 — an industry estimate, and it should be read as such): Chinese companies hold 6 of the global top 10 rubber machinery makers and 17 of the top 30, accounting for roughly 53.2% of top-30 sales in 2024. Strong foreign players remain in high-end segments (e.g., H-F, VMI). The technology stack is still hybrid, with Chinese manufacturers becoming capable system integrators who assemble domestic equipment with selected global technology — Sentury pairing with Cimcorp logistics is one example. [[13]](#ref-13)[[16]](#ref-16)

---

## Productivity, Quality, Flexibility, and Labor

Looking at these numbers together, I revised one of my earlier views. I used to assume domestic plants pursued automation mainly to shed headcount — workers are hard to recruit and wages are rising. But Guizhou Tire's most striking gains are in defects and inventory, with headcount changes ranking behind them. Zhongce talks about headcount reduction together with faster order changeovers and shorter delivery cycles, and the emphasis is clearly on flow and flexibility. Leading plants are increasingly optimizing for complexity, not just volume: more than 60% of Guizhou Tire's orders are customized heavy-duty; Sentury does high-mix, large-diameter products, with 17-inch-and-above accounting for roughly 65% of sales and 18-inch-and-above roughly 40%.

---

## Green Manufacturing and Decarbonization

Green and smart are now inseparable. Most energy and carbon reductions depend on fine-grained measurement and process control; without the latter, the former is just a slogan.

Sailun discloses in the most detail. 2030 targets: 40% sustainable materials, unit energy consumption −30% and unit carbon emissions −30% against a 2022 baseline. By 2025: sustainable materials at 31.04%; unit energy consumption down 17.54% (passenger/semi-steel), 19.89% (truck/all-steel), 30.20% (off-highway); unit carbon emissions −22.94% / −24.34% / −37.29%. An energy management system covers all 10 plants; the 7 continuously operating plants are ISO 50001 certified. Company self-reported, but specific enough that it can be checked back against the 2030 targets, which I value highly. [[9]](#ref-9)

Zhongce Rubber: 8.6 MW of rooftop solar (roughly 8.2 million kWh per year, roughly 11,377 tonnes of CO₂ avoided per year); low-temperature mixing 165°C → 140°C (roughly 15% energy savings); VOC emissions cut 80.92% via activated carbon + RTO.

On standards, HG/T 6061-2022 (green factory evaluation) and HG/T 6062-2022 (green supply chain) took effect in April 2023. [[4]](#ref-4) Sailun holds ISO 14001/50001; Prinx Chengshan is a national-level green factory plus a green supply chain management enterprise.

---

## Capacity: From More to Better

The structural shift of these five years, in one sentence, is from more capacity to better capacity.

In the NEV and low-rolling-resistance direction, Zhongce's EV PRO cuts rolling resistance by 15%; Sailun's EcoPoint³ earned EU label A/A and supplies BYD and other Chinese NEV makers.

In the giant OTR and mining tire direction, Sailun made a 63-inch mining tire, Aeolus produced the first domestically made 60/80R57, and Prinx Chengshan has a 30.00R51.

In aviation, Triangle Tire obtained AS9100D certification — the aerospace-grade quality management system, with its zero-defect requirement.

---

## Technology Suppliers

| Type | Supplier | Role / users |
|---|---|---|
| Chinese | **MESNAC** | Building machines, curing, industrial software, IoT |
| Chinese | **Tencent Cloud** | Smart manufacturing / industrial cloud (Linglong) |
| Chinese | **iFLYTEK** | AI manufacturing / predictive analytics (Sailun) |
| Foreign | **Siemens** | Curing systems, PLC automation |
| Foreign | **Cimcorp** | Robotic logistics / warehouse control (Sentury) |

---

## What Policy Is Pushing

Tracing back, "Made in China 2025" set the broad direction of smart manufacturing and automation.

The 14th Five-Year Plan for Smart Manufacturing Development of December 2021 got specific about demonstration factories, intelligent equipment, industrial software, and standards, setting 2025 targets and a 2035 vision. [[2]](#ref-2)
The tiered smart-factory cultivation program launched in 2024 has four levels: Basic / Advanced / Excellence / Pioneer. Figures reported in 2025: more than 30,000 Basic-level, 1,200 Advanced-level, and 230 Excellence-level factories.
The national "AI+" direction in the 2026 draft plan outline is about deeper integration of the digital economy with the real economy. [[3]](#ref-3)
What I watch most closely is CRIA's March 2026 "15th Five-Year" tire recommendations. They call for a shift from scale to quality/value and from cost advantage to innovation advantage; full-chain intelligent transformation; AI applications in materials/tread; high-precision simulation and virtual validation; full-lifecycle carbon management; and curbing blind capacity expansion. The 2030 output target is roughly 1.025 billion tires (858 million passenger, 141 million truck and bus, 26 million bias-ply; compound annual growth of roughly +4.7% passenger / +0.5% truck and bus / −4.3% bias-ply). That the words "curb blind capacity expansion" appear in an association document says something in itself. [[1]](#ref-1)

---

## Where It's Stuck

The biggest obstacle is software. CRIA itself puts it bluntly: strong in hardware, weak in industrial software, large models, and intelligent agents. Add to that data security and privacy, heterogeneous system integration, and the shortage of people who understand both rubber processing and AI. That last one I know firsthand — people with either skill are not hard to find separately; finding both in one person is very hard. [[17]](#ref-17)

【To be added: a conversation I had with a friend who builds MES — exactly where domestic industrial software gets stuck when landing in tire plants; need to add what he said at the time】

The second obstacle is the evidence itself. Many sources use words like "smart / unmanned / lights-out" without publishing baseline OEE, scrap rates, first-pass yield, changeover time, energy per tire, or cost per tire. The most defensible ranking is not the same as the ranking by publicity volume — that is the single thing I'm most certain of after finishing this note.

Economically: margin pressure, high capital expenditure, long payback periods. Overcapacity and price competition could eat the returns on automation, and CRIA is already calling for cuts to low-end capacity. [[1]](#ref-1)[[18]](#ref-18)

The trade factor has moved from theory to reality. On July 7, 2026, the European Commission imposed definitive anti-dumping duties of 4.3%–45.3% on passenger car and light truck tires from China; a parallel anti-subsidy investigation is still underway, scheduled to conclude in December 2026. China exported roughly 93 million tires into the EU in 2024, roughly 28% of EU consumption. This will make high-value products, brand upgrading, market diversification, and overseas manufacturing all the more valuable. [[19]](#ref-19)

And then there is execution itself. Many announced projects remain in planning or under construction, and some have been cancelled or delayed — Linglong Brazil and Linglong Shaanxi are both examples.

---

## If I Had to Rank Them

By the hardness of the evidence, I would group them like this.

The first tier is the validated leaders. Guizhou Tire has the external assessment of the World Economic Forum Lighthouse factory — the most fully independently verified KPIs. Zhongce Rubber has Future Factory 2.0, AI agent deployments, MIIT recognition, and ample quantified economic benefits, albeit from company sources.

The second tier is advanced but with less independent verification. Prinx Chengshan has quantified efficiency and cost gains, medium credibility. Sailun has the industrial internet, EcoPoint³, and the best-documented green metrics. Linglong's integrated system stack is complex, has OEM validation, strong deployment, but unproven economic-benefit magnitudes. Sentury has the five-module architecture, with logistics improvements verified by the supplier.

The third tier is distinctive specialty benchmarks. Doublestar's Industry 4.0, less verified; Triangle's aerospace-grade quality management system; Aeolus's giant OTR tires.

---

## Where 2026 to 2031 Is Headed

| Development direction | Trajectory | Evidence strength |
|---|---|---|
| Automation → **semi-autonomous** manufacturing | Connected lines, more and more unmanned cells | High on automation; medium on plant-wide lights-out |
| MES → **AI on top of MES** | AI scheduling, quality prediction, maintenance agents | Medium-high on direction; medium/low on industry-wide maturity |
| Physical prototypes → **simulation-first engineering** | CAE, digital twins, virtual validation, AI materials/tread | High as strategy; actual savings vary by company |
| Energy monitoring → **closed-loop carbon optimization** | Step-level energy/carbon/production/material data | High (standards + explicit company targets) |
| Capacity expansion → **value-oriented replacement** | Investment shifting to passenger/NEV/OTR/aviation/premium | High as policy; medium at the execution level |
| Chinese equipment → **Chinese whole solutions** | Full-line offerings, including overseas | High on machinery; medium on software |
| Factory data → **full-lifecycle data** | Carbon footprint, sustainable materials, recycling, digital product passports | Medium-high |

One thing needs saying about the "2031" timestamp. I found no official 2031 manufacturing plan for China's tire industry. The major plans all set 2030 targets; CRIA's rubber machinery analysis contains a 2031 market forecast, but that is a forecast, not a policy target. So the 2031 in the title is merely an outlook horizon — don't read it as an official plan. [[16]](#ref-16)

---

## The Overall View

Stringing these five years together, China's tire manufacturing has walked this path: from low-cost labor-intensive scale, to automated scale, to integrated digital/smart factories, to flexible data-driven factories, and now toward emerging AI-assisted, low-carbon, high-value manufacturing.

The first four steps already have fairly solid evidence at leading companies. The fifth step is the destination for 2026 to 2031 — still taking shape, not achieved. Over the next five years there is only one thing I will watch: whether Chinese manufacturers can replicate Guizhou Tire-, Zhongce-, and Prinx Chengshan-style measurable gains across many plants, while closing the industrial software gap, making more high-value tires, cutting full-lifecycle carbon emissions, and exporting the manufacturing system itself to global production bases rather than just exporting tire capacity. The number of factories carrying the label "smart" I will no longer look at.

---

## Appendix A: Timeline and Evidence Register

| Year | Milestone | Status / interpretation |
|---|---|---|
| 2021 | 14th Five-Year Plan for Smart Manufacturing Development (demonstration factories, equipment, software, standards) | Policy issued (enabling framework) |
| 2022 | Tire green factory and green supply chain standards approved; Sentury receives MIIT demonstration recognition | Standards + capability recognition |
| 2023 | Full-process industrial internet integration; capacity reallocated toward higher-performance products | Scale-up / integration phase |
| 2024 | Zhongce Future Factory quantified economic benefits; GB/T 45018-2024 data dictionary (November) | Proven economic benefits + data standardization |
| 2025 | Guizhou Tire selected as World Economic Forum Lighthouse factory; Linglong selected onto MIIT list; suppliers commercialize unmanned/lights-out solutions | Shift toward validated 4IR/AI use cases |
| 2026 | CRIA "15th Five-Year" tire recommendations; national "AI+" orientation | Planning / outlook, not achieved results |
| 2027–2029 | Intelligent agents, predictive/autonomous optimization, virtual validation, low-headcount workshops | Extrapolation from current deployments |
| 2030 | CRIA full-chain transformation targets; Sailun 40% materials / −30% energy and carbon | Industry/company targets, not yet results |
| 2031 | No official tire "2031" targets; only a rubber machinery market forecast | Outlook only |

## Appendix B: Source Register (for Verification)

| No. | Source | Institution / type | Date | Key evidence |
|---|---|---|---|---|
| <a id="ref-1"></a>[1]  奋进"十五五"·轮胎篇 (Forging Ahead in the 15th Five-Year Plan: Tires) — [cria.org.cn](https://cria.org.cn/a/2036719595742662657) | China Rubber Industry Association / planning | March 25, 2026 | 2030 targets; premiumization, intelligence, greening; capacity policy |
| <a id="ref-2"></a>[2]  "十四五"智能制造发展规划 (14th Five-Year Plan for Smart Manufacturing Development) — [ndrc.gov.cn](https://www.ndrc.gov.cn/fzggw/jgsj/cys/sjdt/202112/t20211231_1311203.html) | NDRC / government | December 31, 2021 | National smart manufacturing framework |
| <a id="ref-3"></a>[3]  "十五五"规划纲要草案摘要 (Summary of the Draft 15th Five-Year Plan Outline) — [nda.gov.cn](https://www.nda.gov.cn/sjj/swdt/xwfb/0308/20260308145749918872055_mobile.html) | National Data Administration | March 8, 2026 | "AI+", digital-real economy integration |
| <a id="ref-4"></a>[4]  2022中国橡胶工业大事记 (2022 China Rubber Industry Chronicle) — [cria.org.cn](https://www.cria.org.cn/a/1766986937847037953) | China Rubber Industry Association | 2022 | HG/T 6061-2022 and 6062-2022 green standards |
| <a id="ref-5"></a>[5]  Global Lighthouse Network 2025 — [weforum.org](https://www.weforum.org/press/2025/01/global-lighthouse-network-2025-world-economic-forum-recognizes-companies-transforming-manufacturing-through-innovation/) | World Economic Forum / independent body | January 2025 | Guizhou Tire: defects −57%, productivity +68%, inventory −34% |
| <a id="ref-6"></a>[6]  中策未来工厂报道 (Coverage of Zhongce's Future Factory) — [hangzhou.com.cn](https://ori.hangzhou.com.cn/ornews/content/2024-04/09/content_8713121.htm) | Local media | April 9, 2024 | Zhongce investment, headcount, pass rate, twin, cycle time |
| <a id="ref-7"></a>[7]  玲珑数智化工厂入围工信部名单 (Linglong's Digital-Intelligent Factory Shortlisted on the MIIT List) — [linglong.cn](https://www.linglong.cn/content/details34_298018.html) | Linglong / company | January 6, 2025 | AI platform, MES/APS/QMS/WMS, MIIT selection |
| <a id="ref-8"></a>[8]  赛轮轮胎2024年报 (Sailun Tire 2024 Annual Report) — [finance.sina](https://money.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=11047953&stockid=601058) | Sailun / filing | April 29, 2025 | Smart manufacturing strategy |
| <a id="ref-9"></a>[9]  赛轮生态卓越（Ecological Excellence） — [sailungroup.com](https://www.sailungroup.com/develop/ecology.html) | Sailun / company | Accessed August 14, 2026 | 2030 energy/carbon/materials targets + 2025 results |
| <a id="ref-10"></a>[10]  成山集团"智造"加持 (Chengshan Group Powered by "Smart Manufacturing") — [whnews.cn](https://www.whnews.cn/news/node/2025-02/17/content_7351655.htm) | Local media | February 17, 2025 | Prinx Chengshan capex, efficiency +23.4%, labor cost −30% |
| <a id="ref-11"></a>[11]  双星案例 (Doublestar Case Study) — [catsi.cn](https://www.catsi.cn/view-c285904a196b4104be660db504eb829a-3e970fc9c86e446eb5e0be44118402eb.html) | Industry association | January 2026 | MEP/APS; efficiency roughly 3x, defects reduced >80% |
| <a id="ref-12"></a>[12]  森麒麟2025半年报 (Sentury Tire 2025 Interim Report) — [finance.sina](https://money.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=11424729&stockid=002984) | Sentury / filing | August 30, 2025 | Five-module model, product mix |
| <a id="ref-13"></a>[13]  森麒麟青岛物料流 (Sentury Qingdao Material Flow) — [cimcorp.com](https://cimcorp.com/case-study/sentury-tire/) | Cimcorp / supplier | Undated | Utilization 72%→96.5%, +3,800 tires/day |
| <a id="ref-14"></a>[14]  三角轮胎山东省先进级智能工厂 (Triangle Tire, Shandong Advanced-Level Smart Factory) — [triangle.com.cn](https://www.triangle.com.cn/cn/index/pageview/catid/11/id/562.html) | Triangle / company | June 30, 2025 | APS/MES/ERP/PLM/EAM/CRM integration |
| <a id="ref-15"></a>[15]  软控智能装备 (MESNAC Intelligent Equipment) — [en.mesnac.com](https://en.mesnac.com/1163.html) | MESNAC / supplier | August 8, 2025 | Unmanned building, lights-out curing, 35-second takt |
| <a id="ref-16"></a>[16]  2026全球橡胶机械趋势报告 (2026 Global Rubber Machinery Trends Report) — [xjmj.cria.org.cn](https://xjmj.cria.org.cn/a/1992832922533597185) | China Rubber Industry Association rubber machinery analysis | November 24, 2025 | China's rubber machinery share, 2031 market outlook |
| <a id="ref-17"></a>[17]  智能体助力橡胶工业智能制造 (Intelligent Agents Empowering Smart Manufacturing in the Rubber Industry) — [cria.org.cn](https://www.cria.org.cn/a/2001927176820199425) | China Rubber Industry Association / analysis | December 16, 2025 | AI/agent directions, GB/T 45018-2024, software gap |
| <a id="ref-18"></a>[18]  2025中国橡胶工业十大新闻 (Top 10 News Stories of China's Rubber Industry, 2025) — [xjmj.cria.org.cn](https://xjmj.cria.org.cn/a/2008007717483024386) | China Rubber Industry Association | January 5, 2026 | Structural transformation, trade pressure, anti-"involution" price competition |
| <a id="ref-19"></a>[19]  欧盟对华轮胎反倾销税 (EU Anti-Dumping Duties on Chinese Tires) — [ec.europa.eu](https://policy.trade.ec.europa.eu/news/commission-imposes-anti-dumping-duties-passenger-car-and-light-lorry-tyres-china-2026-07-09_en) | European Commission | July 9, 2026 | 4.3–45.3% definitive duties; parallel anti-subsidy investigation |
| <a id="ref-20"></a>[20]  Digital Twin in Automotive Industry — [sciltp.com](https://www.sciltp.com/journals/ijamm/articles/2504000125) | Liu et al. / academic | March 24, 2025 | Foundations of digital twins and sensor-driven manufacturing |

---

## Appendix C: How This Piece Was Assembled

This piece was merged from two drafts: an outline draft and a report draft. The skeleton uses the outline draft's 12 sections for easy browsing; in this rewrite I removed the section numbers and left the order essentially unchanged. The report draft's four-state maturity model was injected in, and every company claim was labeled with a credibility grade.

Zhongce Rubber's labor figures — 450→140 at the production-line level and 10,000→2,000 at the plant-wide level — are both annotated; neither was quietly chosen over the other.

Several important items missing from the outline draft were added: the EU anti-dumping ruling, CRIA's "strong hardware, weak software" judgment, the GB/T 45018-2024 data dictionary, Sentury/Cimcorp, and the distinction between 2030 and 2031.

The report draft's noisy inline citation markers were deleted and replaced with a clean, clickable source register (Appendix B). Publicity-grade numbers like Doublestar's 3x and Zhongce's plant-wide 10,000→2,000 were down-weighted, no longer given the same visual weight as the World Economic Forum-validated data.

## Afterword

Looking back at that 2026-to-2031 outlook table after finishing, I am not confident about everything I put in the "evidence strength" column.

The row I'm least sure of is "AI on top of MES." I believe in the direction — scheduling, quality prediction, maintenance agents will land on top of MES sooner or later. But whether it lands in a handful of leading companies or genuinely spreads across the whole industry, I cannot judge. The software gap CRIA describes — I have seen no sign it can be closed within five years, and this is precisely the row that depends on software the most.

Plant-wide lights-out I also doubt. Cell-level unmanned operation I have seen; whole-plant unmanned operation I have only seen in supplier promotional videos. Whether it becomes the norm by 2031 or stays confined to a few showcase workshops — I lean toward the latter, but I can't offer evidence beyond a hunch.

"Value-oriented replacement" I marked as high on policy and medium on execution. I actually wanted to write that row more pessimistically. The association wrote "curb blind capacity expansion" into its document, and the EU anti-dumping duties have just landed. Whether the price war can be stopped determines whether all the automation investment described above pays itself back or sinks. That is not a technology problem — the technology problems are the ones I worry about least.

And there is one thing I still haven't figured out. The numbers Guizhou Tire earned — defects −57%, productivity +68%, inventory −34% — were achieved at a plant where more than 60% of orders are customized heavy-duty. Does that show that high-complexity products are better suited to smart manufacturing, or that smart manufacturing only pays off once you push complexity up? If it's the latter, what should the many plants making standard passenger tires do? I'd like to hear from the people who work in those plants.
