---
layout: default
title: "Why Industrial AI Is Hard to Scale: From Proof of Concept to Production Value"
description: "Over the past few years I have taken part in, or watched from the sidelines, quite a few industrial AI proofs of concept (PoCs). They all had one thing in common: they looked great on demo day. The model's accuracy cl..."
content_type: essay
lang: en
translation_key: "essay-08-industrial-ai-scaling-gap"
translation_url: "/zh/posts/08-industrial-ai-scaling-gap.html"
published: 2026-09-21
updated: 2026-11-03
permalink: /posts/08-industrial-ai-scaling-gap.html
nav: essays
page_class: article-page
display_order: 40
topics:
  - Industrial AI
  - AI Scaling
  - Data Governance
---

# Why Industrial AI Is Hard to Scale: From Proof of Concept to Production Value

_Last updated: {{ page.updated | date: "%Y-%m-%d" }}_

## Preface

Over the past few years I have taken part in, or watched from the sidelines, quite a few industrial AI proofs of concept (PoCs). They all had one thing in common: they looked great on demo day. The model's accuracy cleared the bar, the experts nodded, and the last slide of the deck said the next step was to roll it out to other production lines. Then, for most of them, there was no next step. 【To be added: a specific PoC I was involved in — which year, what it did, and exactly where it got stuck】

At first I chalked this up to luck, or to a particular project not having anyone staying on top of it. Only after seeing enough of them did I come to see it as structural. The conditions inside a PoC and the conditions inside production are two different worlds, and we rarely admit that at project kickoff.

This note is my attempt to sort this out. On the surface it is a "scaling gap"; digging down, I see three things: industrial data rests on a weak foundation, trust never reaches the level where people dare to use it in operations, and industrial systems themselves keep changing. Dig one layer deeper and you hit a problem I consider more important than "poor data quality" — I save that for the second half. The cases I cite all come from public material; my own judgments are marked separately.

## The PoC Passed, Production Didn't

Industrial AI is easy to prove in a bounded experiment and hard to sustain in real operations. For a PoC you can cherry-pick the dataset, select a stable operating window, have the experts sit right next to you, and define the success metrics very narrowly. Production offers none of these courtesies: the data streams are messy, equipment and materials change, the workflows belong to the factory, the users are frontline people, and risk controls and business metrics are watching from the sidelines.

McKinsey's 2025 AI survey shows that AI has been widely adopted, but only about one third of respondents say they have scaled AI programs across their entire organization. [[1]](#ref-1) In manufacturing that number stings even more, because a model only has value if it changes real decisions and delivers measurable outcomes — less downtime, less scrap, higher yield, safer maintenance, better cost. A model sitting on a shelf does not count.

Novelis is a typical example. According to Deloitte's report, the company had predictive-analytics use cases long before it drew up its "Plant of the Future" roadmap, but it lacked a strategy for rolling those use cases out across its manufacturing sites. [[8]](#ref-8) What struck me when I read this is that having use cases and having capability are two different things. Scaling requires repeatable deployment, workflows that someone owns, data that is actually accessible, governance, and a value case that still stands outside the pilot environment. Model success is only one item on that list.

## A Weak Foundation: Data and Systems

Industrial AI depends on data that is reliable, carries context, and is connected to the physical process. The data you actually get your hands on is frequently missing, noisy, poorly labeled, trapped in legacy systems, or decoupled from the assets, batches, materials, operating conditions, and maintenance events that could explain it.

The numbers are not pretty. The Manufacturing Leadership Council reports that 65% of manufacturers lack the right data for AI applications, and 62% cite data that is unstructured or poorly formatted. [[2]](#ref-2) PwC's report says poor data quality has already dragged down many operations leaders trying to extract value from digital initiatives. [[3]](#ref-3) MIT Sloan's framing is one I agree with: industrial AI needs the right data at the right time — more data alone is not enough. [[4]](#ref-4)

McKinsey tells the story of an iron ore company. They were building an optimizer for the pelletizing process, and only after the project started did they discover that a critical sensor had been broken for six months. [[9]](#ref-9) That is the most basic data-readiness check failing. The optimizer can be mathematically powerful, but it cannot learn anything from a critical signal that was never measured correctly.

Belden's Richmond plant is a different situation. They themselves describe it as an existing (brownfield) factory, with machines and equipment of varying ages and brands, where the first step of the predictive maintenance effort was to connect the equipment and collect contextualized OT data without replacing all the legacy hardware. [[10]](#ref-10) If every asset and every plant needs a data-rescue project first, industrial AI cannot scale. Deployment turns into integration, and IT/OT fragmentation translates directly into schedule.

The eventual outcome at that same plant is also worth looking at. A predictive maintenance pilot collected roughly 300 GB of data from 150 sensors, and used that data to identify at-risk components — for example, abnormal vibration linked to belt alignment problems. [[10]](#ref-10) The point I want to stress is that the 300 GB has no value in itself; the value is in the final output — a maintenance finding that someone can act on by going out and turning a wrench. Data volume only counts when it gets converted into decision-relevant information.

## Trust Never Reaches a Usable Level

For industrial AI to influence production, maintenance, quality, safety, or engineering decisions, someone has to trust it first. Trust here is much broader than model accuracy: validation, explainability, reliability, cybersecurity, intellectual property protection, human acceptance, and clear authority boundaries between AI recommendations and human decisions are all part of it.

The U.S. National Institute of Standards and Technology's (NIST) AI Risk Management Framework treats trustworthiness as a requirement spanning the entire lifecycle of an AI system. [[5]](#ref-5) When NIST evaluates industrial AI, it asks exactly this kind of question: does this tool reduce manufacturing risk, and does it create system-level value? Whether the model is accurate in isolation does not rank high in that evaluation. [[11]](#ref-11)

Trust most often breaks at the human-machine interface. Siemens reported a phenomenon in PCB manufacturing: false positives from automated optical inspection gradually accumulate into alarm fatigue for human inspectors, and inspection errors actually increase. [[13]](#ref-13) Once people are sufficiently annoyed by false alarms, they learn to ignore them — and they ignore the real problem the same way when it arrives.

Generative AI amplifies this problem by another level. Siemens positions its Industrial Copilot on tasks like maintenance configuration and fault remediation, while Reuters reports that manufacturers have expressed concerns about answer accuracy and hallucination in generative AI rollouts. [[6]](#ref-6)[[12]](#ref-12) In industrial work, a fluent answer proves nothing. If generated guidance will affect troubleshooting or maintenance, users need to know which approved knowledge sources it cites, what the evidence is, who reviewed it, and where to escalate when uncertainty is high.

Governance is also part of trust. In 2023 it was reported that Samsung semiconductor employees, while looking for help with their work, fed sensitive source code and information about semiconductors under development into ChatGPT. [[14]](#ref-14) If using industrial AI exposes proprietary code, process knowledge, yield evidence, or operational data outside approved controls, it cannot be scaled responsibly — no matter how accurate it is.

Finally, authority. NIST's industrial AI work explicitly includes human-agent communication and human-in-the-loop learning, and its work on AI-enhanced manufacturing monitoring likewise emphasizes operator interaction and input in intelligent automation. [[17]](#ref-17)[[18]](#ref-18) Landed on the factory floor, this becomes a table that must be written out in advance: when the AI may only observe, when it may recommend, when it may schedule, change parameters, or stop a process, and when a human must approve.

## The System Changes on Its Own

Industrial AI is deployed into a physical system that never stops changing. Machines wear, sensors drift, suppliers and materials get swapped, methods get revised, products evolve, operators intervene, operating conditions shift. A model that performed well in a controlled PoC can become inaccurate, physically invalid, or even unsafe once it enters production.

NIST points out that data for industrial AI must cover real operating scenarios and physical understanding — conveniently available historical samples are not enough. [[7]](#ref-7) This only gets worse after deployment, because the system being modeled will not stand still and wait for you.

Omron describes a manufacturing defect-prediction use case: changes in the 4Ms (man, machine, material, method) induce concept drift, and this drift must be detected separately from defect symptoms. [[15]](#ref-15) This is why you cannot assume that production behavior matches the pilot dataset. When any one of the people, equipment, materials, or methods changes, the process can shift, the model's assumptions quietly become invalid, and nobody gets notified.

The other direction is to build the physics into the model itself. For tool wear and remaining useful life prediction, recent physics-informed research explicitly models wear dynamics and interpretable physical characteristics instead of relying solely on black-box fitting of historical data. [[16]](#ref-16) The system changes, but the way it changes still obeys engineering constraints. The models that can scale are the ones that remain physically meaningful under wear, load changes, new operating regimes, and extrapolation beyond the range of the PoC data.

## "Data Is the Problem" — True, but Not Enough

There is a line you often hear in this field: the model is not the main problem, the data is the problem. Directionally I agree, but stopping there is too shallow.

Modern machines have long been producing massive volumes of sensor readings, alarms, production records, quality results, maintenance histories, images, engineering documents, simulation outputs, and operator observations. Mature organizations have also spent many years collecting all of this into historians, manufacturing systems, lab databases, engineering repositories, cloud platforms, and data lakes. The data exists. Yet most of it has produced almost no value beyond feeding dashboards, supporting retrospective reports, and propping up one carefully staged PoC demo.

My explanation: this data is dead.

Dead data does not mean wrong data or useless data. It means data that has been stored but severed from the context, relationships, workflows, and decisions that would give it operational meaning.

```text
Data that is collected is not necessarily data that is connected.
Data that is connected is not necessarily data that has context.
Data that has context is not necessarily data that is alive.
Data that is alive is not necessarily data that is actionable.
```

Every link in this chain has to be closed before industrial AI produces value.

## How Data Dies

The first way data dies is being cut apart by organizational boundaries. Design, simulation, testing, manufacturing, quality, maintenance, supply chain, and field service each use their own systems. Every function holds useful data, but these systems do not know the others exist. A test result may never be linked to the exact design version; a manufacturing deviation may never be connected to the material batch, machine condition, process settings, or downstream performance; a field failure cannot trace back to the simulation assumptions and design decisions that preceded it. The organization has data, but no coherent memory of how the product or process came to be what it is.

The second is the absence of shared identity and context. Industrial records are hard to connect, usually because different groups use different asset and product identifiers, naming conventions, timestamps and sampling rates, units and coordinate systems, version and configuration definitions, quality rules, process boundaries, and model versions. An AI model cannot reliably infer these relationships from mutually disconnected tables. Before advanced reasoning becomes possible, the organization needs a governed way to answer a few very basic questions:

```text
Which physical object or process does this record describe?
Which version, which state, which operating condition does it represent?
What happened before it and after it?
Which other records, models, and decisions are related to it?
```

If you cannot answer these, more data just means more ambiguity.

The third: the data is passive. Many industrial data platforms were conceived for storage, visualization, and retrieval. They tell you what happened, but they are not embedded in the workflows that decide what should happen next. A dashboard may reveal an anomalous trend, but it does not know who is responsible for responding, which engineering rule applies, whether the signal is valid, which model should run, what actions are permitted, what approvals are required, or whether the outcome improved after the action. Data that does not participate in decisions and feedback stays stuck at the observation layer and never reaches the operations layer.

The fourth is the most insidious: the data does not know its own relationships. Industrial performance is created by relationships.

```text
Material + design + process + machine + environment + usage = outcome
```

A traditional database may store every one of these items while throwing away the causal structure and temporal structure that connect them. Engineering domains suffer from this especially, because the value is rarely hidden in any single variable — it lies in how configurations, conditions, interventions, and outcomes interact. The missing layer is an operational model of the system and its relationships, and building yet another database will not supply it.

## Why the PoC Looks Better Than the Production System

Now we can answer the question from the beginning. A small industrial AI PoC succeeds because a dedicated team manually rebuilds the missing context. They pick clean datasets, align timestamps, resolve identifier problems, exclude invalid operating conditions, interview domain experts, and define the objective very narrowly. The model appears to succeed because human effort temporarily brought dead data back to life.

This invisible integration work rarely becomes permanent organizational infrastructure. When the company wants to push the use case to another machine, another product, another site, another workflow, the same reconstruction work has to be done all over again.

This is why so many industrial AI pilots demonstrate model capability without creating reusable organizational capability. The pilot answers the question: can the model derive useful results from this prepared dataset. Scaling has to answer an entirely different question: can the organization continuously assemble valid context, run the right models, support a governed decision, learn from the outcomes, and then reuse that capability somewhere else. That is first an architecture and workflow question; which model to pick comes later.

## What Should Count as the Unit of Progress

My suggestion is to stop treating isolated PoCs as the primary unit of industrial AI progress. A successful demo is evidence, not transformation.

The strategic unit should be the end-to-end value stream and its decision loops. For a physical product, that stream starts with requirements, runs through design, simulation, testing, manufacturing, quality, and field performance, and finally feeds back into the next-generation design. The goal is not to centralize every byte into one giant system. The goal is for the relevant data, models, states, relationships, and decisions along that stream to interoperate.

There are two paths to transformation.

The first is to redesign workflows to be AI-native. An AI-native workflow is designed from the start to these requirements: work products are machine-readable, state is explicit, models and tools can be invoked programmatically, validation is built in, and feedback is captured automatically. What does that look like when it is achieved? Design intent is structured, not buried in documents; simulation and analysis are reproducible; data lineage is preserved; approvals and constraints are enforceable; AI agents operate through governed tools; outcomes automatically update organizational memory. This is the cleanest architecture — connectivity is there from the start and never needs to be retrofitted. But tearing down and rebuilding a mature industrial operation is expensive and traumatic. Existing equipment, software, regulatory requirements, supplier interfaces, and decades of work habits often simply cannot be replaced on command.

The second is to build process digital twins around existing workflows. For a mature organization, the pragmatic move is often to build process digital twins first to connect existing systems, without rushing to replace every tool and workflow. This twin should not be yet another visualization dashboard. It needs to represent the current state of the process; the entities flowing through the process; the relationships among data, models, equipment, people, and decisions; the history of changes and interventions; the rules, constraints, and validity boundaries; the expected and observed outcomes; and the feedback required for learning. Then build a federated network of process twins around the key value streams: a design twin, a simulation twin, a testing twin, a manufacturing twin, a product or asset twin, a field performance twin, all connected to each other. That network is the operational context layer for industrial AI — models and agents reason on top of it, while the twins maintain governed state, relationships, traceability, and feedback loops.

This ambition may eventually cover the whole enterprise, but the place to start is the processes and interfaces that control the most important decisions. Building a disconnected "digital twin" for every single activity just replicates the same fragmentation under a new name.

## A Comparison with Tire Development

A tire company very likely already holds compound data, finite element simulation results, drum and vehicle test results, manufacturing parameters, uniformity measurements, inspection images, warranty records, and fleet data. Pouring all of this into a data lake will not make opportunities appear by themselves.

The opportunity appears when the organization can trace the chain: from design intent, to material and geometry versions, to simulation assumptions and predictions, to manufacturing configuration, to process deviations, to test conditions and measured performance, to field operating conditions, to wear, durability, or failure outcomes, and on to updated models and the next design decision. 【To be added: a specific experience of going down a dead end because a test result was not linked to the correct design version, or a positive example where the chain was actually traced】

If the chain can be traced, the data transforms from a pile of historical relics into a living engineering system. And AI can then do more than predict one isolated target: it can find where simulation and testing disagree, correlate manufacturing variation with product performance, recommend the next experiment, lay out the uncertainty, and retain what was learned across product generations.

## A Self-Assessment: Which Level Are You At

```text
Level 0: Data is generated but not systematically retained
Level 1: Data is collected into local systems
Level 2: Data is accessible across the organization
Level 3: Data carries context such as identity, time, configuration, and lineage
Level 4: Data is connected across process and lifecycle boundaries
Level 5: Data lives inside governed decision and feedback loops
Level 6: AI agents operate on a network of process digital twins
```

Most organizations overestimate themselves. The most common misalignment is mistaking Level 1 or Level 2 data infrastructure for Level 5 operational intelligence.

## Afterword

Looking back after writing this, my confidence in the three root causes is uneven. The weak data foundation and the ever-changing system have plenty of evidence behind them; I have no real doubts there. What I am unsure about with trust is its weight: is it the true bottleneck, or a secondary problem that will naturally ease once the data problems are solved? The cases cited in this piece all support the former reading, but every one of them can also be explained as data and governance done badly.

The other thing I am unsure about is the choice between the two paths. I lean toward the second — build process digital twins first — but part of that leaning comes from the fact that my own industry is mature and full of legacy systems. A greenfield factory should perhaps go straight down the first path.

What actually got me to write this is a new version of an old question. If an organization is already sitting on years of industrial data and still cannot scale AI, should it invest in another model, or redesign the connected decision system that brings the data to life? My answer is obviously the latter, but I also know the former has a much easier time in budget meetings.

## References

<a id="ref-1"></a>[1] McKinsey & Company. (2025). *The State of AI: Global Survey 2025.* https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai

<a id="ref-2"></a>[2] Manufacturing Leadership Council / National Association of Manufacturers. (2025). *Shaping the AI-Powered Factory of the Future.* https://manufacturingleadershipcouncil.com/wp-content/uploads/2025/05/Shaping-the-AI-Powered-Factory-of-the-Future-Report.pdf

<a id="ref-3"></a>[3] PwC. (2026). *PwC's 2026 Digital Trends in Operations Survey.* https://www.pwc.com/us/en/services/consulting/business-transformation/digital-supply-chain-survey.html

<a id="ref-4"></a>[4] MIT Sloan School of Management. (2025). *6 Steps to Succeeding with Industrial AI.* https://mitsloan.mit.edu/ideas-made-to-matter/6-steps-to-succeeding-industrial-ai

<a id="ref-5"></a>[5] National Institute of Standards and Technology. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0).* https://www.nist.gov/itl/ai-risk-management-framework

<a id="ref-6"></a>[6] Reuters. (2024). *Manufacturers slow Gen AI rollout on rising accuracy concerns, says study.* https://www.reuters.com/technology/artificial-intelligence/manufacturers-slow-gen-ai-rollout-rising-accuracy-concerns-says-study-2024-07-10/

<a id="ref-7"></a>[7] National Institute of Standards and Technology. (2025). *How to Find the Right Balance of Data for Your Industrial AI System.* https://www.nist.gov/blogs/manufacturing-innovation-blog/how-find-right-balance-data-your-industrial-ai-system

<a id="ref-8"></a>[8] Deloitte. *Novelis: Predictive Analytics in Manufacturing.* https://www.deloitte.com/us/en/services/consulting/case-studies/predictive-analytics-in-manufacturing.html

<a id="ref-9"></a>[9] McKinsey & Company. (2023). *Clearing Data Quality Roadblocks: Unlocking AI in Manufacturing.* https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/clearing-data-quality-roadblocks-unlocking-ai-in-manufacturing

<a id="ref-10"></a>[10] Belden. (2023). *Laying the Foundation for Predictive Maintenance in Manufacturing.* https://www.belden.com/knowledge-hub/resources/case-studies/laying-the-foundation-for-predictive-maintenance-in-manufacturing

<a id="ref-11"></a>[11] National Institute of Standards and Technology. (2022). *Are Industrial AI Tools Worth It? NIST Researchers Offer an Evaluation Procedure.* https://www.nist.gov/news-events/news/2022/02/are-industrial-ai-tools-worth-it-nist-researchers-offer-evaluation

<a id="ref-12"></a>[12] Siemens. *Siemens Industrial Copilot.* https://www.siemens.com/global/en/products/automation/topic-areas/industrial-ai/industrial-copilot.html

<a id="ref-13"></a>[13] Siemens. (2023). *When Automated Processes Actually Slow Down Production.* https://blogs.sw.siemens.com/opcenter/when-automated-processes-actually-slow-down-production/

<a id="ref-14"></a>[14] The Register. (2023). *Samsung Reportedly Leaked Its Own Secrets Through ChatGPT.* https://www.theregister.com/2023/04/06/samsung_reportedly_leaked_its_own/

<a id="ref-15"></a>[15] OMRON. (2025). *Proposal of Concept Drift Detection in Factory Automation Domain.* https://www.omron.com/global/en/technology/omrontechnics/vol57/003.html

<a id="ref-16"></a>[16] Blume, S., et al. (2025). *Physics-informed symbolic regression for tool wear and remaining useful life predictions in manufacturing.* Journal of Manufacturing Systems. https://doi.org/10.1016/j.jmsy.2025.03.023

<a id="ref-17"></a>[17] National Institute of Standards and Technology. *Industrial Artificial Intelligence Management and Metrology (IAIMM).* https://www.nist.gov/programs-projects/industrial-artificial-intelligence-management-and-metrology-iaimm

<a id="ref-18"></a>[18] National Institute of Standards and Technology. (2024). *NIST Explores AI-Enhanced Monitoring in Manufacturing Processes.* https://www.nist.gov/blogs/manufacturing-innovation-blog/nist-explores-ai-enhanced-monitoring-manufacturing-processes

---

**Series navigation:** [Previous: What Is Industrial AI](/posts/industrial-ai-and-digital-twins.html) · [Next: The Process Digital Twin](/posts/09-process-digital-twin-for-industrial-ai.html)
