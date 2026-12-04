---
layout: default
title: "Governable Industrial AI Agents: How to Divide Responsibility Between the LLM, the Digital Twin, and People"
description: "Presents an architecture for governable industrial AI agents: the LLM handles reasoning, the digital twin maintains state and constraints, and software and humans control execution."
content_type: essay
lang: en
translation_key: "essay-10-governed-industrial-ai-agents"
translation_url: "/zh/posts/10-governed-industrial-ai-agents.html"
published: 2026-09-21
updated: 2026-11-03
permalink: /posts/10-governed-industrial-ai-agents.html
nav: essays
page_class: article-page
display_order: 60
topics:
  - AI Agents
  - Digital Twins
  - AI Governance
---

# Governable Industrial AI Agents: How to Divide Responsibility Between the LLM, the Digital Twin, and People

_Last updated: {{ page.updated | date: "%Y-%m-%d" }}_

## Before We Start

Imagine someone asks an AI agent: compressor C-204 is showing abnormal vibration — should we schedule maintenance right now?

What would a general-purpose agent do? Probably fetch the vibration data, call an anomaly detection model, skim the maintenance history, and then recommend scheduling an inspection. Sounds pretty plausible. But it most likely doesn't know whether that sensor is calibrated, whether the compressor is running outside its normal speed range, whether the model is applicable to the current load condition, whether there is a maintenance lockout, or whether the person asking has the authority to schedule a shutdown.

I've thought about this class of problem for a long time. My conclusion is that governable industrial AI has little to do with whether the model can talk. It is a system in which reasoning, execution, validation, approval, and accountability each sit in their proper place. The first half of this note walks through how I build that system step by step; the second half explains why I believe agents must run on top of a digital twin.

## Step One: Pick One Workflow, Not an "AI Transformation"

Industrial AI starts with a workflow that has clear boundaries, measurable value, and clear ownership of responsibility. A vague "AI transformation" produces nothing. In this piece I use tire wear performance monitoring and simulation result comparison as the example.

The workflow's value has to be measurable: how many engineering hours were saved, how much faster the test cycle got, how many repeated tests were avoided, where data traceability improved, how much faster reports came out, how much human error dropped, and whether historical knowledge actually got used. 【To be added: pick one of the metrics above and give a real before-and-after number】

Judge a governed AI system by how much it improved the workflow. Whether the demo is impressive doesn't interest me much.

## Step Two: Organize Company Knowledge Into a Structure AI Can Use

Many companies fall down at this step. They are not short of data — the data is scattered across reports, spreadsheets, databases, PLM systems, test systems, SharePoint folders, simulation tools, and experts' heads.

An AI system needs a domain context layer. In industrial AI, this layer can be an ontology, a knowledge graph, or a digital twin. For tire engineering, the ontology looks roughly like this:

```text
Tire
 ├── Specification
 ├── Construction
 ├── Compounds
 ├── Tread pattern
 ├── Stiffness data
 ├── Footprint data
 ├── Lab wear performance
 ├── Road wear results
 ├── Vehicle application
 ├── Simulation models
 └── Validation status

Vehicle
 ├── Platform
 ├── Axle loads
 ├── Wheel alignment
 ├── Duty cycles
 ├── Routes
 └── Sensor data

Test
 ├── Test protocol
 ├── Date
 ├── Location
 ├── Engineer
 ├── Raw data
 ├── Processed data
 ├── Quality flags
 └── Approved conclusions
```

A large language model (LLM) should not be guessing what the company's data means. It should retrieve through this structured operational context.

This is where a company's competitive advantage starts to show. Anyone can buy a foundation model; only you have your ontology.

## Step Three: Draw Clear Lines Around Who Can Do What

This is the core design step. A governed AI system must spell out how the work is divided between the LLM, hard-coded systems, people, and the model infrastructure.

Here is my division. Hard-coded systems own rules, permissions, tools, validation, execution, and logging. People own judgment, accountability, and approval of high-consequence items. The LLM owns reasoning, language, synthesis, and interaction. The model infrastructure contains two things: a model gateway that selects models by risk, cost, latency, privacy, and data sensitivity; and permission-controlled APIs that control tool access based on model selection, user role, data sensitivity, and task risk.

This step requires four decisions: classify tasks by risk level; decide what the LLM, the hard-coded systems, and people are each allowed to do; route tasks to appropriate models through the model gateway; and expose tools to the selected model only through permission-controlled APIs. Don't make these four decisions separately — they are one and the same question: **who is allowed to do what, using which model, under what conditions, based on what evidence, and with whose approval?**

The point I weight most heavily is that the model gateway must come before the permission-controlled APIs, because once a model is selected, the trust boundary is set. An external frontier model should not get the same tool access as a local model or an enterprise-controlled model. Model calls that face public data may only touch sanitized information. Local models running inside the company boundary can touch more sensitive internal data, but still only through controlled APIs.

Chained together: the task's risk level determines the responsibility boundaries between people, systems, and the LLM; the model gateway selects the permitted model; the permission-controlled APIs expose only the tools and data that this model, this user, and this task are allowed to use.

### First, Grade Tasks by Risk

Responsibility boundaries depend on how large the task's consequences are. For low-risk tasks, the LLM can automatically summarize, classify, draft, or organize. For medium-risk tasks, the LLM can recommend or draft, but a human must review. For high-risk tasks, the LLM can provide evidence and options, while the final decision is controlled by hard-coded rules and human approval. For safety-critical tasks, the LLM can assist with analysis or explanation, while action is controlled by validated deterministic models and human authority.

| Risk level | Example | LLM's role | Hard-coded system's role | Human's role |
|---|---|---|---|---|
| Low risk | Summarize a public paper | Summarize and organize | Optional source checking | Usually not needed |
| Medium risk | Draft an internal test report | Draft and explain | Check sources, format, and data quality | Review before use |
| High risk | Recommend changes to a test plan | Provide evidence and options | Validate inputs, enforce rules, record decisions | Approve the final action |
| Safety-critical | Control vehicle braking or plant equipment | Explanation or assistive analysis only | Validated deterministic control | Holds the final decision |

### The LLM, Hard-Coded Systems, and People Each Do Their Own Job

The LLM should not become a control system. Hard-coded software should not try to imitate flexible reasoning. People should not be forced to do by hand what software can do reliably and automatically. A good governed AI system places each responsibility in the right layer.

The LLM layer handles natural language understanding, summarization, comparison, synthesis, hypothesis generation, report drafting, explanation, and user interaction.

The hard-coded system's list is much longer: permission checks, data access, deterministic calculations, execution of validated simulations, tool calls, data quality rules, logging, audit records, cost control, safety constraints, and enforcement of approval workflows. The longer this list gets, the more comfortable I am.

What remains for people is judgment, accountability, exception handling, technical approval, business approval, safety-related decisions, and final sign-off on high-consequence actions.

### Use a Model Gateway — Don't Lock Yourself Into One Vendor

A company should not lock every workflow into a single model vendor. The model gateway routes tasks by risk level, data sensitivity, cost, latency, required reasoning quality, privacy requirements, deployment environment, and regulatory or customer constraints.

The routing works out roughly like this: public-information tasks go to external frontier models; internal but non-sensitive tasks go to enterprise cloud models; confidential engineering tasks go to local open-weight models, private cloud models, or on-premises deployments; routine structured tasks go to smaller, cheaper models; domain-specific technical tasks go to fine-tuned models, adapter-based models, or local domain models; for high-risk decision tasks the LLM can assist, but there must be hard-coded validation and human approval; for safety-critical tasks the LLM cannot act directly.

The model gateway makes models replaceable. What a company should own is the architecture; subscribing to a particular model doesn't count as owning anything. The LLM is one component in the system.

#### Where Local Open-Weight Models Fit

Local open-weight LLMs sit inside the model gateway. They are useful for confidential engineering data, internal test results, proprietary simulation results, compound or construction information, and fleet data involving customer-sensitive information; cost-sensitive high-volume tasks, routine summarization or classification, domain-specific terminology, and private RAG over internal documents are also their territory.

Local models give a company stronger control over data boundaries, deployment environment, logging, access control, model versions, fine-tuning and adapters, cost of repeated tasks, and integration with internal tools.

But I have to pour a little cold water here: local models do not automatically make a system governed. A system with weak architecture stays weak after you swap in a local model. "Internal data plus a local chatbot" falls far short, yet it very easily creates the illusion that you are already safe.

A local model still has to run inside the framework of ontology or digital twin context, risk classification, hard-coded rules, permission-controlled APIs, logging, and human approval. Local models protect the data; the hard-coded boundaries are the real control system.

### Expose Tools Only Through Permission-Controlled APIs

An LLM is only useful if it can call tools, but the tools must be controlled by hard-coded systems. The LLM should not have free access to databases, simulations, production systems, or official records; it may only call approved APIs, such as:

```text
read_test_data(test_id)
compare_model_prediction(tire_id, condition_id)
run_simulation(template_id, parameter_set)
generate_report(section_type, source_ids)
search_prior_validation_cases(tire_size, vehicle_platform)
create_engineering_review_ticket(issue_type, evidence_ids)
```

Every API should carry an input schema, permission checks, data sensitivity rules, validation logic, logging, and — where necessary — rollback mechanisms and human approval rules. An API's permissions depend on the selected model, the user's role, the task's risk level, data sensitivity, the consequences of the action, and regulatory or customer constraints.

Mapping models to APIs: public-information tasks go through external frontier models and can only use public search and citation APIs; internal but non-sensitive tasks go through enterprise cloud models with restricted internal document APIs; confidential engineering tasks go through local or private models with approved test data and simulation APIs; high-risk engineering tasks go through controlled models, get read-only APIs only, plus a human approval workflow; for safety-critical tasks the LLM cannot act directly — action is controlled by validated deterministic systems and human authority.

The key to the whole chain: the LLM decides which information or tools might be useful; the model gateway decides which model is allowed to reason about this task; the hard-coded system decides whether that tool call is permitted; the permission-controlled API performs the actual operation; and where the risk level requires it, a human approves.

### Back to Tires: Comparing Wear Predictions for Two Tires

An engineer asks: "Compare the predicted wear performance of tire A and tire B on the Model Y."

The hard-coded system checks permissions, retrieves approved test data, runs the validated wear algorithm, enforces data quality rules, computes error metrics, exposes approved tool APIs, routes the model calls, and logs every operation. The LLM understands the question, retrieves the relevant context, summarizes the differences, identifies missing data, and drafts the comparison. The model gateway selects models based on data sensitivity and task risk: public background information can use an external model, while confidential tire test data may require a local model or an enterprise-controlled model. The permission-controlled APIs expose only the approved test data, simulation, comparison, and reporting tools that the selected model, user, and risk level are allowed to use. Finally, a human reviews the evidence, judges whether the conclusion holds up technically, and approves the final recommendation.

This is what I mean by a governed AI boundary: hard-coded systems hold the control logic; the LLM is placed in the right position, with the model gateway controlling model exposure and permission-controlled APIs controlling tool access; and where the consequences demand it, a human carries the final responsibility.

## Going One Layer Deeper: Why Agents Need a Digital Twin Underneath

In the three steps above, "ontology or digital twin context" was just one layer. Now I want to spell out why I see it as the harness that makes agentic AI governable in industrial systems. An industrial AI agent needs far more than an LLM, a few tools, memory, and guardrails.

A general-purpose agent can reason, plan, call tools, summarize evidence, and orchestrate workflows. An industrial agent also has to run inside a governed decision loop, with operational truth, model validity, safety constraints, permissions, uncertainty handling, human escalation, and auditability. In one sentence: **industrial AI agent = LLM + digital twin harness**. [[2]](#ref-2)[[3]](#ref-3)

### General-Purpose Agents Are Executable; Industrial Decisions Must Be Governable

Modern LLM agents are useful because they can manage multi-step workflows: selecting tools, retrieving information, checking data, writing summaries, generating reports, interacting with people. That is already powerful. [[1]](#ref-1)

Industrial work is different from ordinary workflow automation. An agent may affect maintenance, quality, process control, testing, warranty decisions, fleet operations, safety reviews, or customer-facing technical claims. The risk is not just that the answer might be wrong. The deeper risk is that the answer is not grounded in the governed state of the asset, process, product, or fleet.

A general-purpose agent harness answers: did the agent call the tools correctly, did it follow the workflow, did it produce a plausible-looking answer?

An industrial AI agent's harness must also answer: is the data valid? Is the sensor calibrated? Is the model within its validity domain? Is this action permitted for this asset, this plant, this role, this state, and this risk level? Are the safety constraints checked outside the LLM? Is the uncertainty exposed? Can this decision be reconstructed afterward?

That is where the gap lies. General-purpose agent frameworks make agents executable; industrial systems need the decision loop to be governable.

Back to the compressor at the start. The LLM can help reason about that situation, but it should not hold the operational truth. The governed state, model validity, constraints, permissions, and traceability belong in the digital twin harness; only with those in place is the recommendation usable.

### Having Tool Access Is Not the Same as Having Authorization

Agent frameworks are good at exposing tools. A tool can fetch telemetry, query a database, run a model, search documents, create a work order, or call an external system. But getting tool access is still a long way from getting industrial authorization.

A tool's results need context. Is this data raw, inferred, calibrated, stale, disputed, or authoritative? Which asset, which plant, which process state, which time window does it describe? Which unit system, sampling rate, timestamp convention, and sensor quality rules does it use? Which model version and which calibration state did this prediction come from? Is this tool read-only, record-modifying, reversible, or wired directly into physical operations? Does the current user have the authority to act on this result?

A generic tool schema can describe how to call a function; it usually does not judge whether the result is valid for a particular industrial state.

For example, a vibration anomaly detection tool returns a very high anomaly score for a piece of rotating equipment. The score alone is not enough. The system must know whether the vibration sensor is healthy, whether the asset is in its normal operating condition, whether the model was trained for that condition, whether a recent process change could explain the signal, and whether the anomaly exceeds a maintenance threshold or a safety threshold. This kind of authorization belongs in the digital twin harness, not stuffed into the LLM's prompt.

### Industrial Memory Is Not Agent Memory

Agent memory usually means conversation history, retrieved documents, embedding vectors, summaries, prior tool results, or reflections — things that help the LLM carry a task forward.

Industrial memory holds the system's governed history: asset topology and lifecycle state; telemetry, alarms, events, and operational history; changes to configurations and process parameters; maintenance history and work orders; model versions, calibration states, and validity domains; experiments, interventions, approvals, and human overrides; anomalies, failures, outcomes, and incident records.

This memory cannot be a loose text summary inside the agent. It must be time-aligned, versioned, auditable, and bound to the physical system.

Imagine a tire manufacturing quality agent discovering that defect rates changed after a process adjustment. The question that matters is which of the following actually changed: equipment, materials, methods, operator behavior, supplier incoming material, sensor calibration, model versions, or operating conditions. What the agent remembered comes after that. This operational memory is held by the digital twin, the LLM reasons on top of it, and it must be the twin that governs it.

### Guardrails Are Not Safety Constraints

LLM guardrails are useful. They can block unsafe text, enforce output formats, reduce hallucinations, and hand uncertain cases to people. But the constraints industrial systems need must be deterministic, tested, and outside the LLM: operating envelopes, equipment limits, process windows, material compatibility rules, quality thresholds, maintenance lockouts, safety interlocks, approval gates, and customer, legal, or regulatory constraints.

When the system can directly encode and enforce these constraints, the LLM should not be left to infer them from a prompt.

An agent recommends raising a process parameter to improve yield. A plausible-sounding recommendation is not enough. The harness has to check whether the new value is still within the process window, whether it violates equipment limits, whether it changes the product quality risk, whether the model is valid in that region, and whether human approval is required. This is why I keep saying the digital twin is the authorization boundary around the agent; treating it as mere context for the LLM sells it far short.

### What the Harness Actually Holds

The digital twin harness is a governed operational substrate that regulates how an AI agent observes, reasons, simulates, validates, acts, escalates, and records decisions in an industrial system.

It should hold: the governed state of assets, processes, products, tests, or fleets; sensor health and data quality metadata; physics-based models and data-driven models; a model registry, model versions, calibration states, and validity domains; uncertainty estimates and cross-model disagreement signals; execution of simulations and what-if scenario analyses; deterministic operational constraints and safety rules; permissions based on role, asset, plant, state, and risk; human escalation and approval workflows; provenance, audit logs, and decision trails; and evaluation records that connect recommendations to outcomes.

The LLM is still valuable. It can pose the next diagnostic question, compare hypotheses, explain trade-offs, draft recommendations, summarize evidence, and coordinate the work. But it should reason through the twin, not around it.

The twin does not have to be a full plant twin. A plant twin, a production line twin, a process twin, an asset twin, a product twin, a test twin, or a fleet twin will all do. For a first proof of concept I would pick a small, mature process twin rather than a sprawling plant twin, because the small one's state, constraints, uncertainty, and authorization boundaries are much easier to pin down.

The division of labor in one sentence: the LLM agent reasons, plans, explains, coordinates, and proposes; the digital twin harness authorizes, validates, constrains, simulates, escalates, and records; the industrial system executes, measures, maintains, produces, and controls. The agent can make requests; the harness decides what is valid, permitted, safe, traceable, and in need of escalation.

### What This Formula Prevents: Two Mistakes

The formulation **industrial AI agent = LLM + digital twin harness** is useful because it prevents two common mistakes.

The first mistake is treating the LLM as the industrial brain. The LLM is a reasoning and interaction component; it is not the source of operational truth.

The second mistake is treating the digital twin as just another tool. A dashboard, a simulation model, or a RAG data source is not enough. Only when the twin governs state, validity, uncertainty, constraints, permissions, provenance, and auditability does it become a harness.

Today's AI agent harnesses manage a single run of the agent; the digital twin harness manages the industrial decision loop. That distinction matters, because industrial AI failures are rarely just reasoning failures — more often they are governance failures: stale data, missing context, invalid model assumptions, weak authorization boundaries, unclear approvals, scattered traceability, or buried uncertainty.

### It Is Not a Cure-All

A digital twin harness does not automatically make industrial AI safe. The twin can be incomplete, stale, overconfident, poorly calibrated, or simply wrong. A beautifully polished twin that masks missing data or uncertainty will manufacture false authority. That is what worries me most.

Its value is architectural. It gives an industrial AI system a place to make the trust requirements explicit: what is the current governed state? Which models are valid here? Which assumptions are in effect? What uncertainty remains? Which actions are blocked? Which approvals are required? What evidence must be preserved?

It does not abolish engineering judgment. It gives engineering judgment a governed system to operate in.

## Closing Thoughts

Putting the two halves together, all I really want to say is one formula: industrial AI agent = LLM + digital twin harness. The LLM contributes reasoning, planning, language, explanation, and coordination; the digital twin harness contributes industrial authorization — that is, governed state, model validity, safety constraints, permissions, uncertainty handling, escalation, provenance, auditability, and evaluation. The difference between an agent that can produce plausible-looking answers and an industrial AI agent whose recommendations can be trusted, bounded, approved, and reconstructed lies exactly here.

There are a few places where I am not confident. In the three-step method, step one — "pick one workflow" — sounds easy, but I have no reliable criterion for how small a workflow is small enough or how big is out of control, and I don't have a complete end-to-end case on hand to show. 【To be added: a real workflow case that went through all three steps, even just an internal trial】 Also, on the point that the model gateway comes before the APIs, I keep wondering whether it makes the routing logic too heavyweight for a small team to ever build.

Now, when people bring me an agent architecture, the first thing I look at is this: when the agent acts, what holds the operational truth? If the answer is "the LLM," the architecture is brittle. If the answer is "a governed digital twin harness," it has a chance of actually being useful in production. As for "which agent framework should we use" — I've mostly stopped asking that.

---

## References

<a id="ref-1"></a>[1] OpenAI, [*A Practical Guide to Building Agents*](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/).

<a id="ref-2"></a>[2] Zhou et al., [*Digital Twin AI: Opportunities and Challenges from Large Language Models to World Models*](https://arxiv.org/abs/2601.01321).

<a id="ref-3"></a>[3] Hasan and Nguyen, [*Integrating Agentic AI and Digital Twins for Intelligent Decision-Making Systems*](https://doi.org/10.1016/j.array.2026.100721).

---

**Series navigation:** [Previous: Process Digital Twins](/posts/09-process-digital-twin-for-industrial-ai.html)
