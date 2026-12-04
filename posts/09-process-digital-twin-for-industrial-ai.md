---
layout: default
title: "The Process Digital Twin: What It Is, and Why Industrial AI Should Build It First"
description: "Defines the process digital twin and explains why industrial AI should first establish a closed loop of process state, constraints, decisions, and feedback."
content_type: essay
lang: en
translation_key: "essay-09-process-digital-twin-for-industrial-ai"
translation_url: "/zh/posts/09-process-digital-twin-for-industrial-ai.html"
published: 2026-09-21
updated: 2026-11-03
permalink: /posts/09-process-digital-twin-for-industrial-ai.html
nav: essays
page_class: article-page
display_order: 50
topics:
  - Digital Twin
  - Process Twin
  - Industrial AI
---

# The Process Digital Twin: What It Is, and Why Industrial AI Should Build It First

_Last updated: {{ page.updated | date: "%Y-%m-%d" }}_

## A note before we start

Whenever "digital twin" shows up on a meeting agenda, several quite different things usually appear on the table at the same time: a 3D visualization of a factory, a dashboard showing real-time sensor signals, a physics-based simulation, a machine learning model, a digital record of an asset, or simply a complete virtual representation of an entire production system. Everyone is talking about digital twins, and no two people mean the same thing.

Each of these things has its uses, and I have nothing against any of them. What I object to is lumping them all together under the name digital twin, because doing so erases exactly the distinctions engineers need most when designing real systems.

So in this note I want to first nail down the definition, then argue why industrial AI should build it first, before talking about models and agents. The first half is about definition, the second half is an argument, and both halves use tire curing as the example.

## First ask which decision it must improve

Before doing anything, I ask only one question: which physical or operational decision must this twin improve?

The moment this question is asked, the unit of analysis changes. It is no longer about replicating the entire factory in the digital world, but about identifying a bounded process, its critical states, and the handful of decisions that determine its outcomes.

## Product twin, asset twin, process twin — don't mix the three terms

A product digital twin is about a product's engineering definition and expected behavior; geometry, materials, requirements, simulations, configurations, and verification evidence can all go in. An asset digital twin corresponds to a specific physical instance in operation, tracking its usage, condition, maintenance history, degradation, and remaining life.

A process digital twin is about something else: how work turns inputs into results. The process can be physical — raw materials passing through mixing, building, curing, and inspection to become finished products — or it can be an engineering process, such as requirements moving through design, simulation, prototyping, testing, and validation, and finally feeding back into design updates. A process twin does not merely describe the equipment; it represents the state transitions, dependencies, rules, interventions, and evidence that connect one stage to the next.

## The definition I use

A process digital twin is a continuously updated, executable representation of an industrial process that connects its current state, operating history, inputs, models, constraints, decisions, and measured outcomes. [[1]](#ref-1)

Every word in that sentence was chosen deliberately, so let me unpack it.

"Continuously updated" does not mean millisecond-level streaming updates. A laboratory workflow might update once per test; a curing press might update several times per second. The update frequency is set by the decision latency.

"Executable" means the twin must be able to compute something: estimate an unmeasured state, evaluate a rule, predict an outcome, compare several alternatives, or run a what-if scenario. A static process diagram is excellent documentation, but it cannot run, so it is not yet a twin.

Process context is the part I care about most. A temperature value sitting on its own means almost nothing; how it should be read depends on the product and its version, the material batch, the equipment and tooling, the process stage, the active recipe, the preceding state, the sensor location and calibration, and the ambient conditions. The process twin organizes signals around exactly these relationships.

Constraints are the piece that gets left out most often. Industrial decisions are made within safety limits, equipment capabilities, product specifications, engineering rules, regulatory requirements, and approval authorities. A prediction without these constraints is not yet fit for operational use.

Finally, decisions and outcomes. The twin must connect information to an action or recommendation, and then record what happened afterward. Without this link, the organization has only monitoring and learns nothing.

## The minimum set of layers

A useful process twin, in my view, needs at least six layers. Identity and configuration answers which products, batches, equipment, molds, recipes, and versions are involved; process state answers what is happening now and which stage is active; history and lineage answers what happened before and how the current state came to be; behavioral models answer what should happen, what might happen, and how large the uncertainty is; rules and decision logic answer which actions are permitted, required, or prohibited; outcome feedback answers what action was taken and whether it improved the result.

The behavioral models can be physics-based, data-driven, rule-based, or hybrid. The twin does not require state-of-the-art models — only models that are valid for the decision they support.

For validating these layers, several public benchmarks are available. The Tennessee Eastman process is well suited to studying plant-wide control and fault diagnosis [[2]](#ref-2); Modelica and its open-source implementation OpenModelica support modeling of complex physical systems [[3]](#ref-3)[[4]](#ref-4); the NASA C-MAPSS and SUTD iTrust datasets can be used for predictive maintenance and cyber-physical-system research, respectively [[5]](#ref-5)[[6]](#ref-6).

## An example with tire curing

A traditional dashboard shows mold temperature, bladder pressure, cure time, alarms, and press status. Operators use it to know what is happening right now, and that is already useful.

What a process twin does is connect those signals to product and decision context: from material batch, green-tire configuration, tire specification and version, press and mold identity, and curing recipe, through temperature and pressure histories, estimated cure state, process deviations, inspection and uniformity results, and disposition decisions, and finally back into the process model.

With this chain in place, the twin can estimate whether the material has reached the required state of cure in every critical region. It can tell that the same temperature deviation matters a great deal for one construction yet remains within the validated process window for another. It can recommend an inspection, a recipe adjustment, or an escalation to engineering review.

The decisions can remain entirely under human control. As long as the system maintains state, runs valid models, provides traceable decision support, and learns from observed outcomes, it qualifies as a process twin. Autonomy is optional; the closed loop of information and learning is not.

【To be added: a real case of a cure temperature deviation, showing why the same deviation is dispositioned differently on different constructions】

## What it is not

A dashboard, a historian, a simulation model, a machine learning prediction, a 3D visualization — none of these five things, taken alone, is a process digital twin. But each one can become part of a twin.

If a dashboard displays process state in context and supports a governed response, it has entered the twin. If a simulation stays synchronized with the relevant process configuration, is updated or calibrated with observed data, and is used within the decision loop, it has entered the twin. If a machine learning model's inputs, validity domain, uncertainty, recommended responses, and outcomes are all managed as part of the process, it too has entered the twin.

This distinction is architectural, not a matter of renaming things.

## Start from the decision, not from the factory

Trying to build a complete factory twin in one go usually turns into a massive integration project with an operational return that no one can articulate.

I would rather start from six questions. Decision: which recurring decision carries measurable value or risk? Boundary: which process stages affect this decision? State: what must be known at the moment of decision? Models: what computation or prediction can improve this decision? Constraints: which rules and validation limits apply? Feedback: how will outcomes update future decisions?

Done this way, the twin has a testable purpose, and the project is far less likely to turn into a campaign of ingesting every data stream it can reach.

## A simple qualification test

Before calling a system a process digital twin, check whether it can answer these seven questions:

1. What is happening right now?
2. How did the process arrive at this state?
3. What outcomes are possible?
4. What interventions can be taken?
5. Which constraints and validity limits apply?
6. Who has the authority to decide?
7. Did the intervention improve the outcome?

If it can only answer the first, it is probably a monitoring system. If it can answer the first three, it may be a strong analytics system. Only when it can answer all seven, connected into a traceable closed loop, does it begin to look like a process digital twin.

When judging a process digital twin, I look at only one thing: whether a valid, traceable, continuously improving connection has been established among process state, predictions, decisions, interventions, measured outcomes, and updated knowledge. How completely the factory is replicated on a screen has little to do with it. If a proposed twin cannot say which decision it will improve and which feedback it will capture, I suspect it is just one more way of visualizing industrial data.

## Now, why build it before the AI

The preceding was definition; what follows is argument. What scalable industrial AI needs first is process representation and decision infrastructure. A few more mutually isolated models will not help.

## The usual sequence is backwards

Many industrial AI projects start like this: find the available data, pick a prediction target, train a model, build a dashboard, and then go looking for someone on the operations side to use it.

This sequence can produce a very handsome proof of concept (PoC), but it rarely grows into a durable operational capability.

The model may detect defects, predict downtime, classify process faults, or estimate product performance. But the moment it is deployed, all the problems invisible in the prepared dataset come pouring out. Which product version does this prediction refer to? Was the equipment operating within the conditions covered by the training data? Have the materials, recipe, tooling, or control logic changed? Are the sensors valid and correctly calibrated? What should be done after the prediction? Who has the authority to do it? When physics, historical data, and operator judgment disagree, who wins? How are outcomes recorded and used to improve the system?

None of these are implementation details. They determine whether a model can participate safely and repeatably in an industrial decision.

## Why pilots always look better than production systems

Teams building a PoC usually perform a mountain of invisible integration work: aligning timestamps, resolving asset and product identifiers, excluding invalid operating periods, identifying stable process windows, reconstructing maintenance events, interviewing process experts, interpreting undocumented fields, selecting representative cases, and defining targets and evaluation metrics.

That human effort temporarily turns fragmented data into coherent process context. The model appears to have learned from raw industrial data, but in fact the project team has built an improvised process representation around the model.

The moment the use case moves to another product, another machine, another plant, or another operating condition, that context has to be rebuilt from scratch. The organization has demonstrated model capability, but the operational capability it has accumulated is zero.

【To be added: a real example of a PoC rebuilding its context after switching production lines, ideally with numbers for how long it took】

## The missing middle layer

What a process digital twin provides is a persistent representation containing process identity and configuration, current state and history, material and product lineage, physics-based and data-driven models, operating rules and constraints, decisions, interventions and approvals, and measured outcomes.

AI models run through this context instead of plugging directly into a pile of disconnected tables. The twin does not replace AI; it gives AI a governed environment in which predictions can be interpreted, checked, and acted upon.

So the sequence reverses: first define the operational decision, represent the process and its state, connect identity, configuration, and history, encode constraints and validation limits, establish the outcome feedback loop, and finally add AI where it can improve the decision.

The point is that the decision system is already in place before any model is asked to influence a decision.

## What "twin first" actually means

First, what it does not require: it does not require building a perfect virtual factory before developing any AI.

What it requires is the minimum operational structure around one valuable decision: a bounded process with a clear objective; shared identities for the relevant products, materials, equipment, and configurations; an explicit process state model; traceable links among inputs, events, models, and outcomes; rules defining valid operating regions and permitted actions; and a mechanism for recording decisions and their results.

The first twin can cover a single process stage and a single decision. It should be small enough to validate, but structured so that future models and adjacent processes can plug in. That is a very different thing from launching a large enterprise integration project with no explicit decision loop.

## Curing again: predicting post-cure tire quality

Suppose a machine learning model predicts some downstream tire quality metric from curing signals. An isolated model would probably take temperature, pressure, cure duration, and an equipment identifier, and output a predicted quality directly.

On a historical test set this might perform very well. In actual operation, the same signals can mean entirely different things depending on the tire construction and its version, the compound and material batches, the mold geometry, the sensor locations, the press maintenance condition, the target cure specification, the ambient and initial conditions, and variation from upstream manufacturing steps.

The process twin is responsible for supplying this context and checking whether the model is being used within its validated domain. The twin can combine a thermal model or cure-state model, a data-driven quality estimator, process window rules, uncertainty thresholds, inspection requirements, and operator and engineering approval logic.

The resulting decision might be: continue normally, inspect before release, hold the product, adjust the next cycle within approved limits, or escalate to engineering review.

Then the measured inspection or test result flows back into the twin. The loop closes, and evidence begins to accumulate on whether the model and the interventions are actually working.

A prediction by itself is not worth much. Connecting the prediction to a valid decision and learning from the outcome — that is where the value is.

## This matters especially for AI agents

Large language models (LLMs) and AI agents can interact with databases, engineering tools, simulation programs, maintenance systems, and workflow applications. That makes them more useful, and it also amplifies the consequences of missing context.

An industrial AI agent needs to know: which process state it is currently in, which product and configuration are active, which tools and models are approved for use, which assumptions and units apply, which actions are reversible, which limits must never be crossed, which person must approve a recommendation, and which evidence must be recorded.

The process twin can serve as the agent's operational harness. The agent reasons, searches, summarizes, calls models, and proposes actions; the twin maintains governed state, traceability, constraints, and feedback. Put plainly, the AI provides flexible reasoning, and the process twin provides industrial memory and boundaries. Without this separation, an agent can be very capable and still be operationally unreliable.

## What you get from building the twin first

Context becomes reusable. Identities, lineage, process stages, and validity rules are built once and serve many analytical models.

Model validation gets easier; performance can be evaluated separately by product, equipment, operating condition, material, and process state, instead of a single aggregate accuracy number.

Human accountability becomes clearer; the system can distinguish an automated calculation from a recommendation, an operator action from an engineering approval.

Scaling becomes safer. Deploying to another asset or another plant becomes a comparison of process definitions, interfaces, and validity domains, rather than just copying software over.

Learning accumulates. With decisions and outcomes continuously connected, the organization can learn which interventions work under which conditions.

## The cost

Building a process twin first does not come free. It requires process mapping, identifier alignment, data contracts, and model governance; it demands domain expertise, and it requires agreement on ownership. All of this looks far slower than training an isolated model.

The risk of over-engineering is also real. The worst case is a team spending years building a universal ontology or an enterprise-wide twin without improving a single decision.

Process architecture cannot be skipped, but it must be constrained: one decision, one bounded process, one accountable owner, one measurable outcome, one feedback loop. Expand only after the first loop is running.

## How progress should be measured

Industrial AI programs often count how many models were trained, how many pilots were launched, how many data sources were connected, how many dashboards were deployed, how many users were registered.

I would rather count something else: how many operational decision loops are contextualized, model-supported, governed, traceable, measurable in outcome, and continuously improving. Once that number starts moving, industrial AI shifts from a pile of analytics projects to an operational system that keeps compounding.

## A note at the end

The main bottleneck in industrial AI is often not the lack of an accurate model, but the lack of durable process context around the model. That is the one sentence in this piece I am determined to stand by. Building the process digital twin first means building something quite small: a governed decision system in which data, models, people, and outcomes operate together, starting with a single decision. A gigantic virtual replica is not part of the plan.

There are two things I am not sure about. One is exactly where the minimum thresholds for "continuously updated" and "executable" should be set; industries differ too much, and my curing example may be too loose for people in process industries and too strict for people running laboratory workflows. The other is whether, in plants that already have a pile of isolated models running in production, the twin-first sequence can still be reversed in time.

An organization that has to hand-rebuild process context every time it deploys an AI model is doing repeated proofs of concept, and it is far from scale. I say that as much to myself as to anyone, and I would like to hear from people who have done it: which decision did your first closed loop start from?

---

## References

<a id="ref-1"></a>[1] ISO, [ISO 23247-1:2021 — Digital twin framework for manufacturing](https://www.iso.org/standard/75066.html).

<a id="ref-2"></a>[2] J. J. Downs and E. F. Vogel, [“A Plant-Wide Industrial Process Control Problem,” *Computers & Chemical Engineering*, 1993](https://doi.org/10.1016/0098-1354(93)80018-I).

<a id="ref-3"></a>[3] Modelica Association, [Modelica — an open language for modeling complex physical systems](https://modelica.org/).

<a id="ref-4"></a>[4] Open Source Modelica Consortium, [OpenModelica](https://openmodelica.org/).

<a id="ref-5"></a>[5] NASA Prognostics Center of Excellence, [C-MAPSS Jet Engine Simulated Data](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data).

<a id="ref-6"></a>[6] Singapore University of Technology and Design iTrust, [Public Cyber-Physical-System Datasets](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/).

---

**Series navigation:** [Previous: Why Industrial AI Struggles to Scale](/posts/08-industrial-ai-scaling-gap.html) · [Next: Governed Industrial AI Agents](/posts/10-governed-industrial-ai-agents.html)
