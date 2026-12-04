---
layout: default
title: "There Is No Single \"Tire Model\": A Digital Tire Architecture from Cured Design Intent to In-Service Reality"
description: "Which is better, the \"as-designed tire model\" or the \"as-built tire model\"? I have been asked this question quite a few times, and I have sat through several discussions that circled around it. Every time I listened c..."
content_type: essay
lang: en
translation_key: "essay-02-ai-physics-based-tire-simulations"
translation_url: "/zh/posts/02-ai-physics-based-tire-simulations.html"
published: 2026-09-26
updated: 2026-11-03
permalink: /posts/02-ai-physics-based-tire-simulations.html
nav: essays
page_class: article-page
---

# There Is No Single "Tire Model": A Digital Tire Architecture from Cured Design Intent to In-Service Reality

_Last updated: {{ page.updated | date: "%Y-%m-%d" }}_

## Preface

Which is better, the "as-designed tire model" or the "as-built tire model"? I have been asked this question quite a few times, and I have sat through several discussions that circled around it. Every time I listened closely, I found that the two sides of the argument were actually talking about different things. For some people, "as-designed" meant the cured design before a plant had been selected; for others, it meant the design after conversion to a specific plant's specification. Some people's "as-built" was the geometry measured from a cut cross-section; others meant the prediction computed by a production simulation. Everyone called it a "tire model," so the argument went on and on without anyone convincing anyone else. 【To be added: a concrete meeting or project example showing which state each party meant at the time】

What I eventually figured out is that treating these two terms as two competing modeling philosophies is itself the mistake. A tire passes through several physical states and digital states from beginning to end. The cured design before a plant has been selected and the cured design after conversion to a specific plant are already two different objects, and both of them differ from the tire the plant actually makes. Take that tire and run a computed tomography (CT) scan, and the reconstruction is one digital observation of it; take its design and process and run a production simulation, and you get one physics-based prediction of the post-manufacturing state. Reduced-order models are yet another kind of thing: they are derived from one or several parent states and serve only a specific purpose.

Calling all of these objects "tire models" buries the provenance relationships, and every kind of "closed loop" starts to look like the same thing. A force-and-moment model can fit handling tests very well while the internal structure is wrong; finite element (FE) outputs can be corrected to match tests while the underlying structural state is still wrong; a measured cross-section can precisely reproduce a specific sample tire while the clear causal meaning of the original design parameters is gone. I am familiar with all three situations.

So this note does not offer an answer; it only offers a vocabulary. My current view is this: a Digital Tire should be a traceable tire identity plus its multiple explicit states, not a "best model" of unknown origin.

Let me first clarify one term. In this essay, a **Digital Twin** means a digital representation that is connected to measured states and genuinely enters an update or decision loop. A simulation that exists on its own is more accurately called a digital model or a Digital Shadow.

Every model should state its position on three mutually independent axes. On the design → manufacturing axis, which design state or physical state does it represent? On the fidelity-and-abstraction axis, is it high-fidelity FE, a reduced-order model, or a real-time model? On the lifecycle axis, does it represent a new tire, a worn tire, an aged tire, a hot tire, or a damaged tire?

This vocabulary helps us see a century-old engineering problem clearly again, and it also lets us examine what the industry's various "digital tire" claims are actually saying. AI has a role in this, but it is much smaller — and much more specific — than the marketing suggests.

## Table of Contents

- [Why terminology matters](#why-terminology-matters)
- [A state-explicit vocabulary](#a-state-explicit-vocabulary)
- [Transitions between states matter as much as the states](#transitions-between-states-matter-as-much-as-the-states)
- [Three closed loops that should not be conflated](#three-closed-loops-that-should-not-be-conflated)
- [This is an old problem, older than the term digital twin](#this-is-an-old-problem-older-than-the-term-digital-twin)
- [Where existing approaches fall in the framework](#where-existing-approaches-fall-in-the-framework)
- [Why a vendor-neutral state architecture, and how to build one](#why-a-vendor-neutral-state-architecture-and-how-to-build-one)
- [Closing thoughts](#closing-thoughts)
- [References](#references)

---

## Why terminology matters

Suppose a model predicts some measured tire response very accurately. What exactly have we validated?

Perhaps only the output was calibrated, while the internal structure remains wrong. Perhaps the model represents the theoretical cured design, while the green-tire specification was generated from a plant-specific design, and the two never matched. The geometry may come from a measured sample tire while the materials are still the set from the design database. In a set of reduced-order parameters, FE data and physical test data may already be mixed together, with no one recording which parent state each parameter came from. Or the model may have updated only the worn profile, leaving temperature history, aging, damage, and material evolution all untouched.

None of these are minor documentation issues. Whether a model can be used across specifications, constructions, plants, batches, operating conditions, and performance responses depends on exactly these things.

The real questions to answer are three: Which state does the current engineering decision need? How was it generated? What evidence connects it to the other states?

---

## A state-explicit vocabulary

### Theoretical Cured Design Model

The **Theoretical Cured Design Model** represents the cured design intent before a manufacturing plant has been selected. It defines the target geometry, construction, and materials in cured space. "Cured space" means the target state after the tire enters the mold and curing is complete — not the dimensions of the uncured green tire.

It represents design intent in cured space; it does not represent a measurement of any manufactured tire.

Early design exploration and optimization are most convenient in this state, because the geometry and component definitions still maintain a clear semantic link to the design variables the engineer holds. That causal clarity is valuable. But it cannot be taken as evidence that the plant will actually produce the same thing — a point many people agree with in principle and forget in practice.

### Plant-Specific Cured Design Model

The **Plant-Specific Cured Design Model** is converted from the Theoretical Cured Design Model and adapted for the selected plant. Things to consider in the conversion include building equipment, building drums, the available component catalog, materials and treatments, process constraints, plus plant rules and engineering best practices.

It is used to support specification of the green tire (the uncured tire) and represents a design expected to be manufacturable at the selected plant.

It represents a plant-specific, manufacturable cured-state design representation. It is still not a physical tire, and it cannot prove that the final geometry and material state will match the model.

The distinction looks subtle, but it matters a great deal. Plant-specific conversion narrows the gap between design and manufacturing, but design intent does not thereby automatically become measured fact.

### Actual As-Built Cured Tire

The **Actual As-Built Cured Tire** is the physical object the plant actually produced. It carries the geometry as actually formed, component positions, cure state, material state, residual stress and deformation history, and process variation.

It represents the physical reality of one specific tire, in a specific batch, at a specific plant, through a specific process route, at a specific point in time. It is not a digital model.

Why put a physical object into a model taxonomy? Because every digital representation is ultimately trying to describe it. But do not elevate a single tire to universal "absolute ground truth" either. A single tire is just one realization of a production process with manufacturing variation; take another one and it will be different.

### Measured As-Built Cured Model

The **Measured As-Built Cured Model** is reconstructed from an actual tire through means such as dimensional inspection, cross-section cutting, optical scanning, X-ray, or CT.

It represents one digital observation of the measured sample tire, within the errors of measurement, registration, segmentation, and reconstruction. It does not automatically preserve the clear causal meaning of the original design parameters.

Cross-section cutting reveals real thicknesses and reinforcement positions, but the act of cutting may also change the unloaded reference configuration. CT preserves the assembled state, but it still requires image segmentation and material identification afterward, and then registration to design entities. So every measured model must record pressure, load, temperature, fixturing, cutting method, and other reference conditions — miss one, and the next person cannot tell what the geometry is saying.

Losing design meaning is not inevitable. Re-register measured features onto the identities of the design components, and the model can retain both the physical evidence and the engineering semantics. This step is rarely done seriously; I consider it the most underrated work in the entire chain.

### Production-Simulated Tire Model

The **Production-Simulated Tire Model** predicts the post-manufacturing state by simulating some or all of the steps of the manufacturing process. These steps include green-tire component assembly, building and shaping, mold entry and curing-bladder contact, heat transfer and curing, thermal and chemical shrinkage, cord or textile reinforcement response, and cooling plus post-cure inflation.

It represents a physics-based prediction of the post-manufacturing state. It does not automatically equal the tire actually built; it remains a prediction that needs validation.

A credible production simulation should predict more than just the final outer profile. Manufacturing history also changes reinforcement positions, cure state, material properties, residual stress, and pre-stress. Two tires whose outer profiles look very similar can have completely different internal states.

### Reduced-Order Tire Model (ROM)

A **Reduced-Order Tire Model (ROM)** is a lower-order or real-time representation derived from FE, physical testing, or a combination of the two. Common examples are Magic Formula (MF) models, CDTire, FTire, response surfaces, modal reduced-order models, and learned surrogate models.

**It must declare its parent state.**

A reduced-order model has no independent physical state of its own. It has to state clearly: which structural state provided the geometric and physical basis, which parameters came from FE, which came from physical testing, which were calibrated or corrected, and within which operating domain it is valid.

"FE-derived," "test-derived," and "hybrid-derived" ROMs can expose identical operating interfaces while remaining three fundamentally different model assets. Identical interfaces are exactly what lulls people into dropping their guard.

### In-Service Tire State Model

The **In-Service Tire State Model** represents the state of a tire at some moment during service. Depending on purpose, it may include worn geometry, temperature state and temperature history, aging, pressure and load history, material evolution, damage, and exposure to road, weather, and mission.

Merely updating the worn profile does not amount to establishing an in-service state model. If the remaining tread depth is right but the thermal state, aging state, or damage state is wrong, the predictions will still be wrong.

The in-service model also has to state which structural state it evolved from. Applying wear on a theoretical design and applying wear on a measured as-built state are two different things.

### Three mutually independent axes

Place the model types above on three axes and the relationships become clear.

| Axis | Question it answers | Typical positions |
|---|---|---|
| **1. Design → Manufacturing** | Which design state or physical state is represented? | Theoretical design; plant-specific design; production-simulated state; actual as-built; measured as-built |
| **2. Fidelity / abstraction** | In what computational form is the state represented? | High-fidelity FE; reduced-order; real-time |
| **3. Lifecycle** | Which stage of the tire's life does the state correspond to? | New; worn; aged; hot; damaged |

Axis 1 is not a simple straight line. Starting from the plant-specific design, production simulation and physical manufacturing are two parallel paths:

```text
Theoretical cured design
      │
      │ plant / equipment / components / process rules
      ▼
Plant-specific cured design
      ├── production simulation ──> predicted as-built state ─────┐
      │                                                           │
      │                                                           ├─ comparison / data assimilation
      │                                                           │
      └── physical manufacturing ──> actual as-built tire        │
                              │                                   │
                              │ measurement                       │
                              ▼                                   │
                       measured as-built model ───────────────────┘
```

Axis 2 is independent of Axis 1. A high-fidelity FE model can be based on any of the theoretical design, the plant-specific design, the production-simulated state, or the measured state, and a real-time model can likewise be derived from any of them. Strictly speaking, "real-time" is a latency requirement, not a physical state and not a fidelity level. Achieving real time usually requires order reduction, but real-time capability, accuracy, and model form should still be labeled separately.

Axis 3 is independent too. A measured model of a new tire and a measured model of a worn tire can share the same measurement lineage while sitting in different lifecycle states. Wear, aging, thermal state, and damage can also evolve simultaneously, so the lifecycle axis is more like a set of state coordinates than any enforced one-way sequence.

A decent model declaration could read like this:

```text
Parent state:          measured as-built cured state
Abstraction form:      test / FE hybrid reduced-order model
Lifecycle:             new tire, thermally stabilized state
Plant / batch / tire:  Plant A / Batch 42 / Tire 07
Reference state:       unloaded, 23 °C, specified inflation history
Valid domain:          specified load, pressure, speed, slip, and temperature ranges
```

These few lines are far more useful than the two words "digital tire."

---

## Transitions between states matter as much as the states

The arrows connecting the states are engineering products in their own right. Each transformation has its own assumptions, calibration data, range of validity, and uncertainty.

### Design conversion

From the theoretical design to the plant-specific design, this step encodes manufacturability. It may adjust components, treatments, building-drum settings, green-tire dimensions, or specifications, while trying to keep the target cured design unchanged.

This is engineering translation. It introduces no measurement.

### Production prediction

From the plant-specific design to the production-simulated state is a forward physics problem. It requires uncured and cured material behavior, contact, thermal history, cure kinetics, reinforcement response, process boundary conditions, and numerical methods that can stabilize large deformations.

The virtue of this transformation is that causal meaning is preserved: if the prediction is off, the error can still be traced back to design inputs and process inputs.

### Physical manufacturing

From the plant-specific design to the actual tire, this step is carried out by the plant. Manufacturing variation is not necessarily represented in either the design rules or the production simulation.

So the actual tire is not simply "the plant-specific design plus a bit of random noise." Systematic process effects and physics missing from the model produce structured differences.

### Measurement and reconstruction

From the actual tire to the measured model is an observation problem. Uncertainty comes from resolution, image segmentation, registration, cross-section selection, fixturing effects, stress release caused by destructive cutting, and sample-to-sample variation.

Labeling the reconstruction "as-built" removes none of these uncertainties.

### Data assimilation

Comparing the production-simulated state against the measured state allows estimation of uncertain process, geometric, or material parameters. The result should be explicitly labeled an **assimilated state**, preserving both parent states and the update method.

Data assimilation must not overwrite the original prediction, nor the original measurement. Once it does, the organization can never again tell whether "prediction quality" or "correction quality" is doing the work.

### Model derivation

FE, ROM, MF, CDTire, FTire, and learned surrogate models are all representations derived for specific engineering problems. Their parent structural state and calibration evidence must remain visible at all times.

The same structural state can legitimately produce multiple performance models of different fidelities. Conversely, two models with completely identical mathematical forms can have completely different physical origins.

---

## Three closed loops that should not be conflated

A great deal of confusion disappears by itself once three kinds of closed loop are separated.

### Loop 1: Performance validation

The model predicts first, the prediction is compared with tire tests, and then the outputs are either compared or corrected.

It answers: *Can the model predict a selected performance response?*

It does not necessarily update internal geometry, material state, or manufacturing history.

### Loop 2: Model identification

Starting from measurement data, parameter identification yields an updated behavioral model or structural model.

It answers: *Which set of parameters best explains the measurements at hand?*

The solution is not necessarily unique. Multiple different internal structures can produce similar external responses — anyone who has done parameter identification knows this firsthand.

### Loop 3: Manufacturing structural verification

Design plus process predicts the as-built state; that is checked against measured as-built evidence; and the result is verified geometry, material state, pre-stress, and uncertainty.

It answers: *Did the design and process produce the expected structural state? Is that the state the performance models are using?*

A program can be very mature on Loop 1 while Loop 3 is essentially never closed. I have seen "correlates well with tests" and "manufacturing structural verification completed" used as the same sentence, and that is wrong.

---

## This is an old problem, older than the term digital twin

When tire manufacturing moved from building around a toroidal core to assembling on a cylindrical building drum and then expanding into a toroidal tire, the discrepancy between design and manufacturing has been out in the open ever since. A flat cord structure must become a curved tire without arbitrary folding and without arbitrary changes in cord length.

[Leibee and Schaffers' 1969 paper on tire expansion rules](https://doi.org/10.5254/1.3539280) documents this manufacturing history, and also how cord-network geometry was used to compute building-drum settings and post-cure cord angles. Gough's 1971 chapter in *Mechanics of Pneumatic Tires* placed cord paths, cord lengths, tire structure, and expansion-diagram methods into one classical treatment.

The classical models are valuable precisely because they are idealized. [Day and Gehman (1963)](https://doi.org/10.5254/1.3539531) established an equilibrium shape theory for an ideal thin-walled, flexible, inflated tire free of external flexure. [Frank and Hofferberth (1967)](https://doi.org/10.5254/1.3539045) said plainly that for complex constructions, the tire mechanics methods of the time were incomplete. [Nicholson (1976)](https://doi.org/10.2346/1.2167227) then proved a specific limitation of the classical inextensible net model: once the profile is not convex, the equations leave the space of real solutions.

That result should be read rigorously, and with restraint. It does not invalidate as-designed modeling; it says that one particular design idealization cannot express all relevant manufactured profiles.

Computational methods connecting design and manufacturing also predate the term "digital twin" by a long way. [Ridha (1974)](https://doi.org/10.2346/1.2167186) put composite theory, finite elements, and measured cure/shrinkage inputs together to relate the mold shape to the tire's final shape. [Warholic and Pelle (1988)](https://doi.org/10.2346/1.2148802) modeled curing-bladder shaping and contact. [Koishi and Govindjee (2001)](https://doi.org/10.2346/1.2135236) wrote "find an undeformed configuration that deforms into the target geometry under the specified load" as an inverse problem. [Kennedy (2001)](https://doi.org/10.2346/1.2135239) pointed out that the geometry change caused by post-cure inflation should enter FE analysis of tire performance.

Later research stated the complete physics more explicitly. [Berger and Kaliske's curing model](https://link.springer.com/article/10.1007/s00466-020-01862-w) handles uncured rubber response, cure-state evolution, material phase change, and shrinkage; their [production simulation method](https://www.sciencedirect.com/science/article/pii/S0168874X22000208) handles large deformation and mesh control; and the subsequent [rolling study](https://www.taylorfrancis.com/chapters/edit/10.1201/9781003516880-29/influence-production-process-tire-rolling-characteristics-berger-meyer-uzeda-kaliske) carries the manufacturing history all the way into performance analysis. After reading these papers, the conclusion I accept is: production history cannot be reduced to an outer-profile transformation.

There is also a related but distinct old debate: should designers pursue a natural equilibrium profile, or deliberately make a non-equilibrium profile? That is a debate between two design intents, and it has nothing to do with the discrepancy between design intent and manufacturing evidence. The value of [Bauer (2013)](https://doi.org/10.2346/tire.13.410203) lies in connecting equilibrium-profile theory to mold design, FE analysis, and physical tire tests; even so, the two questions must remain conceptually separate.

---

## Where existing approaches fall in the framework

The term "digital tire" has already been applied to several technically dissimilar approaches. Place them on the three axes and what each one is doing becomes clear.

### Virtual-first design and full-vehicle evaluation

[Bridgestone's Virtual Tyre Development](https://www.bridgestone.co.uk/stories/mobility/how-bridgestones-virtual-tyre-modelling-is-revolutionising-tyre-development), [Continental's driving-simulator process](https://www.continental.com/en/press/press-releases/20231130-driving-simulator/), [Kumho's digital-twin development system](https://www.kumhotire.com/fileViewer/pdf/1725004522585_2865688758577137474/attr/company/2024_Kumho_Tire_Sustainability_Report.pdf), and [Giti's simulation and testing process](https://www.giti.com/news/advanztech-driving-experience) all pursue virtual-first development. Design parameters are evaluated — before physical sample tires are made, or in parallel with sample development — through FE, data-driven prediction, force-and-moment models, or driver-in-the-loop simulation.

These approaches sit on the design side of Axis 1 and span Axis 2 from high-fidelity analysis all the way to real-time full-vehicle models. Physical tests can validate selected model outputs, but performance validation by itself does not turn the parent structural state into a measured as-built model.

### Forward production-simulation path

[The Hankook–TU Dresden tire manufacturing simulation work](https://tu-dresden.de/bu/bauingenieurwesen/sdt/das-institut/beschaeftigte/wissenschaftliche-mitarbeiter/berger?b_start_98c8b%3Aint=10) describes an FE pipeline: starting from component layout on the building drum, then proceeding through building, shaping, mold entry, curing, cooling, and post-cure processes. The related work of [Berger and Kaliske](https://link.springer.com/article/10.1007/s00466-020-01862-w) provides constitutive and numerical methods for uncured-to-cured material evolution, shrinkage, reinforcement history, and large in-mold deformation.

This path starts from the plant-specific design plus process inputs, first computes the production-simulated tire model, and then feeds it into FE of footprint and rolling performance. It is the forward physics bridge on Axis 1: predicting the post-manufacturing structural state before the physical tire is measured.

### Measurement-first path

[Fraunhofer ITWM's Tire Section Scanner](https://www.itwm.fraunhofer.de/en/departments/mf/technikum/tire-section-scanner.html) applies learned segmentation to tire cross-section images, extracting belt widths, bead geometry, layer thicknesses, and reinforcement positions. The TireTool and CDTire pipelines combine structural measurements, behavioral measurements, and parameter identification.

This path starts from the actual as-built tire, first reconstructs the measured as-built cured model, and then identifies FE, CDTire, or reduced-order parameters. Recovering design causality requires one more step: registration that connects the measured features back to the original design and process data schema.

### Process twins and in-service twins

[Michelin's digital twin overview](https://www.teratec.eu/library/pdf/forum/2024/Presentations/A4_Forum_Teratec_2024_Vivien_Clauzon_Thibault_Dairay_Michelin.pdf) shows physics simulation of manufacturing processes, reduced-order modeling, machine learning, and measurement updates. Its [universal tire digital twin](https://www.michelin.com/en/publications/products-and-services/the-michelin-universal-tire-digital-twin) uses on-vehicle signals and models to estimate in-service quantities such as pressure, wear, load, grip, and driving conditions.

Both are legitimate digital-twin patterns, with different coordinates. The process twin predicts or controls manufacturing behavior; the in-service twin estimates the continuously changing state of a tire in use.

The examples above cannot be ranked into a maturity ladder, and I have no intention of ranking them into one. What they show is that every "digital tire" claim should answer three questions at once: which state is represented, what fidelity is used, and where in the lifecycle the tire sits.

---

## Why a vendor-neutral state architecture, and how to build one

### Why: files can be exchanged, but engineering meaning may not survive

Tire models do not stay inside one piece of software. The theoretical design usually comes out of CAD or PLM, the plant conversion passes through specification and process systems, the as-built prediction relies on FE solvers, evidence about the actual structure comes from cross-sections, CT, and quality data, and the performance models then go on into full-vehicle simulation, control algorithms, or in-service monitoring. Each link may use software from a different vendor and may be owned by a different team, a different plant, or even a different company.

A file failing to open has never been the biggest risk. The biggest risk is that after the file makes one full round of handoffs, the engineering meaning is lost. A mesh can be imported smoothly into another solver, while the recipient does not know which design version it corresponds to, which process route, what reference pressure and temperature, or whether the material parameters came from testing, inverse identification, data assimilation, or output correction. The geometry and parameters were all transferred, yet the physical state the model represents can no longer be confirmed.

The consequences are direct. Decisions cannot be audited: when a result is off, no one can tell whether the problem lies in the design, the plant conversion, the production simulation, the measurement reconstruction, the material parameters, or a downstream correction. Models cannot be reused reliably: when a validated model is taken to a new specification, a new plant, a new batch, or a new operating condition, no one can judge whether the original validation still holds. Changing tools severs knowledge: if model identity, state, and validation evidence exist only inside one software's proprietary project structure, switching solvers or vendors means reinterpreting the entire history. And the one that worries me most: AI amplifies semantic errors. Human engineers can sometimes guess the conventions behind a file name from experience; automated agents and learning systems will take undeclared assumptions as fact and propagate them — faster — across models, plants, and lifecycles.

So the state architecture cannot be treated as "data governance" patched on after the simulation is done. It is the precondition for a model to enter engineering decisions. It has to guard the boundaries between design causality, manufacturing reality, measurement evidence, and performance validation, so that locally accurate models can accumulate into transferable, reviewable organizational capability.

"Vendor-neutral" also does not mean discarding commercial software, forcing all tools onto one file format, or building a giant platform that holds all the data. What it demands is separating two kinds of carriers. The software-native files hold the geometry, meshes, material cards, solver settings, and computed results; a software-independent identity-and-lineage contract states what those files represent, where they came from, what transformations they went through, and what decisions they can support. A vendor may own the computational implementation, but it must not monopolize the model's engineering meaning.

### How: build a state graph, stop piling up model files

The first step has nothing to do with procuring a platform. First separate **tire identity, physical state, and computational representation** into three classes of objects. Tire identity answers "which object is this" — product family, design version, plant, process route, batch, individual tire, and lifecycle observations. Physical state answers "what state is this object in" — for example theoretical cured design, plant-specific design, production-simulated state, measured as-built state, assimilated state, or in-service state. Computational representation answers "which method solves which problem" — FE, ROM, surrogate, or real-time model.

The three must not be collapsed into a single file name, part number, or version number. A practical identity hierarchy can be:

```text
Product family
  └─ Design and version
       └─ Plant-specific specification and process route
            └─ Production batch
                 └─ Individual physical tire / measured sample tire
                      └─ Lifecycle observation
```

Second step: register every transformation as an independent object. Plant conversion, production simulation, measurement reconstruction, parameter identification, data assimilation, model-order reduction, and output correction must all preserve inputs, method, versions, outputs, and uncertainty. A transformation must not silently overwrite its parent state. It should produce a new state and establish an explicit parent-child relationship.

Third step: store evidence and interpretation separately. Raw CT, cross-section images, test signals, material characterization, and process records are evidence; segmentation results, identified parameters, corrected models, and FE meshes are interpretations of that evidence. Interpretations may be updated as algorithms evolve; the raw evidence must remain traceable forever and must never be displaced by new processing results.

Fourth step: bind validation to explicit states and purposes. A model passing force-and-moment validation under one operating condition does not mean the internal structure has been verified; a manufacturing surrogate model that works at one plant on one specification cannot automatically be taken to another process route. Every approval should state the validated object, the metrics, the operating conditions, the error bounds, the applicable domain, and the out-of-domain handling rules.

This yields six logical contracts independent of any specific software:

| Contract | Question it must answer | Minimum necessary content |
|---|---|---|
| **Identity contract** | Which tire object is this? | Product family, design version, plant, process route, batch, individual tire, and lifecycle records |
| **State contract** | Which physical state does it represent? | State type, reference configuration, and position on the design, fidelity, and lifecycle axes |
| **Transformation contract** | How was it produced? | Parent states, input data, method, software versions, parameters, outputs, and uncertainty |
| **Evidence contract** | Which observations support this state? | Raw scans, tests, material, process, and quality data, plus calibration and processing records |
| **Model contract** | Which computational representation connects to the state? | FE, ROM, or surrogate version, interface, parent state, and intended use |
| **Decision contract** | What judgments can it support? | Validation gates, error metrics, valid domain, out-of-domain rules, and approval status |

These contracts do not require centralized data storage. Raw files can stay in PLM, MES, test databases, object storage, or vendor platforms; the central registry holds only persistent identifiers, versions, checksums, and relationships. Each piece of software reads and writes the same minimal metadata through adapters, and every transformation creates a new record without overwriting existing objects.

The information flow then changes from a pipeline that keeps overwriting old files into a state graph that can be inspected: the theoretical cured design becomes the plant-specific cured design through plant conversion; from there two branches split off, one going through production simulation to the production-simulated state, the other going through actual manufacturing and then measurement to the measured state; the two branches merge for comparison or data assimilation, producing the verified structural state; downstream come structural performance FE, ROMs, or real-time models, and finally validated performance with uncertainty.

### A minimal model passport

Every model that is exchanged, computed, or published should carry a machine-readable "model passport." It does not have to be complicated at first, but it must let the recipient judge the model's identity, origin, and boundaries without relying on verbal explanation. For example:

```yaml
model_id: tire-model-000184
model_version: 3.2
tire_identity: product-A/design-17/plant-2/batch-42/tire-07
represented_state: measured-as-built-cured
reference_state: unloaded, 23-C, specified-inflation-history
parent_states:
  - production-simulated-state-3.1
  - measured-state-batch-42-tire-07
transformation: data-assimilation-2.0
evidence:
  - ct-scan-0071
  - material-test-pack-019
intended_decision: belt-edge-strain-comparison
valid_domain: specified-load-pressure-speed-temperature-range
validation_status: approved-within-domain
known_gaps:
  - aging-state-not-represented
```

In an actual deployment, the passport should also record solver or surrogate versions, the sources of material parameters, how calibration and validation data were kept separate, uncertainty, out-of-domain criteria, and the person responsible for approval. A model passport does not make different models automatically equivalent. What it solves is a more fundamental problem: when a model moves into the next toolchain and into the next team's hands, its identity, physical meaning, and usage boundaries do not get lost along with the file format.

A minimally viable architecture does not require implementing all states at high fidelity on day one. It only requires that three rules hold from day one: **no anonymous models, no silently overwritten states, no decisions approved outside the applicable domain.** With this foundation in place, scan registration, inverse identification, production-simulation surrogates, order reduction, and in-service state estimation become suitable for step-by-step automation. Without it, AI only increases the speed at which results appear; the credibility of engineering judgment does not rise at all.

---

## Closing thoughts

"There is no single tire model" is not a rhetorical flourish. A tire's state keeps changing through theoretical design, plant conversion, manufacturing, measurement, and service; and each computational representation addresses only a limited set of problems, operating conditions, and accuracy requirements. Try to cover all states with one model, and the differences do not disappear — they just get hidden.

The as-designed model and the as-built model are therefore not an either/or choice. Keep only the as-designed side, and the design variables stay crystal clear while the structure the plant and process actually produce may be ignored; keep only the measured as-built side, and the model hugs one physical sample tire while the causal semantics needed for design iteration may be gone. A credible engineering system has to keep both, and record plant conversion, production prediction, physical manufacturing, measurement reconstruction, and data assimilation as inspectable transformations.

The situation in tire modeling that unsettles me most is a model whose physical meaning can no longer be articulated while its outputs still look accurate. A somewhat larger error is actually fine — at least everyone knows to investigate. Output correction can improve correlation, parameter identification can explain existing data, reduced-order models can satisfy real-time computation; none of these successes automatically proves that the internal structure is correct, that the manufactured state has been verified, or that the model transfers to new designs and new plants.

So in evaluating any digital tire model, I will press on at least four things: Which tire, which version, which physical state does it correspond to? From which parent states, data, and transformation processes was it produced? What evidence validates it, and which parts are still only inference or correction? What engineering decisions can it support, and under what conditions does it fail?

If these four questions cannot be answered, then no matter how fine the mesh, how sophisticated the algorithm, or how good the output correlation, none of it proves the model is fit for the decision at hand. Conversely, once identity, state, lineage, evidence, and applicable domain are all clear, high-fidelity FE, measured reconstructions, ROMs, surrogates, and in-service state estimation no longer need to fight over the position of "the one correct model" — each can simply do its work within a clearly defined scope of responsibility.

AI's position needs repositioning too. I do not really believe it can build an inexplicable "best model" on behalf of an engineering organization, nor do I think that is something worth pursuing. What it can genuinely do is make state transformations, measurement registration, parameter identification, surrogate computation, and uncertainty updating cheap. Without a state architecture, AI is an amplifier of ambiguity; with one, it can become a constrained, auditable engine of engineering transformations.

The asset an organization should accumulate is, in the end, a chain of knowledge that does not lose causality and evidence through iteration — not the biggest mesh, the highest fit metric, or the largest pile of model files. Every design, simulation, manufacture, scan, test, and in-service observation should make that chain more trustworthy. Overwriting the previous version and erasing the reasons a model held true is walking in the opposite direction.

Having written this far, there are two things I am not sure about. One is how far this vocabulary can be pushed in a real organization. The six contracts — identity, state, transformation, evidence, model, decision — look tidy on paper; dropped into an R&D system with decades of history, a dozen software packages, and multiple plants, where to start first, I have no ready answer. 【To be added: an actual attempt at building model lineage or a state registry, and which step got stuck first】 The other is what keeps something like the model passport alive. Metadata rots without maintainers — that needs no argument; and if the people filling in the passports get no direct benefit from doing so, the passports will probably rot too.

As I see it, a truly trustworthy digital tire is a chain of evidence that can be continuously interrogated: whose tire is this, in what state, produced by what process, validated under what conditions, able to support what decisions, and when must it be retired. A model that cannot answer these questions, however sophisticated, is not yet fit to be entrusted with engineering decisions. The remaining question is: who takes responsibility for this chain of evidence inside the organization? The people building the models, the people running the tests, the people managing the data, or a role that does not exist yet today? On this point I would like to hear what others think.

---

## References

### Historical theory and manufacturing bridges

1. Leibee, J. B. and Schaffers, W. J., “A New Tire Expansion Rule and Its Use in Tire Design Computations,” *Rubber Chemistry and Technology* 42(4), 1969, pp. 1079–1086. [DOI](https://doi.org/10.5254/1.3539280).
2. Gough, V. E., “Structure of the Tire,” in Clark, S. K. (ed.), *Mechanics of Pneumatic Tires*, NBS Monograph 122, 1971; reissued as U.S. DOT HS 805 952, 1981.
3. Day, R. B. and Gehman, S. D., “Theory for the Meridian Section of Inflated Cord Tires,” *Rubber Chemistry and Technology* 36(1), 1963, pp. 11–27. [DOI](https://doi.org/10.5254/1.3539531).
4. Frank, F. and Hofferberth, W., “Mechanics of the Pneumatic Tire,” *Rubber Chemistry and Technology* 40(1), 1967, pp. 271–322. [DOI](https://doi.org/10.5254/1.3539045).
5. Nicholson, D. W., “A Note on the Classical Net Analysis of the Inflated Tire Profile,” *Tire Science and Technology* 4(4), 1976, pp. 256–259. [DOI](https://doi.org/10.2346/1.2167227).
6. Ridha, R. A., “Analysis for Tire Mold Design,” *Tire Science and Technology* 2(3), 1974, pp. 195–210. [DOI](https://doi.org/10.2346/1.2167186).
7. Warholic, T. C. and Pelle, R. G., “A Finite Element Analysis of Curing Bladder Shaping,” *Tire Science and Technology* 16(3), 1988, pp. 128–145. [DOI](https://doi.org/10.2346/1.2148802).
8. Koishi, M. and Govindjee, S., “Inverse Design Methodology of a Tire,” *Tire Science and Technology* 29(3), 2001, pp. 155–170. [DOI](https://doi.org/10.2346/1.2135236).
9. Kennedy, R. H., “Prediction of Tire Shape Change During Post Cure Inflation,” *Tire Science and Technology* 29(4), 2001, pp. 198–215. [DOI](https://doi.org/10.2346/1.2135239).
10. Bauer, R. F., “Equilibrium Profile of Modern Belted Radial Ply Tires: Its Determination and Performance Benefits,” *Tire Science and Technology* 41(2), 2013, pp. 127–151. [DOI](https://doi.org/10.2346/tire.13.410203).

### Contemporary industry and research

11. Michelin R&D Simulation & Datascience, [*Overview of Digital Twins’ Usage at Michelin*](https://www.teratec.eu/library/pdf/forum/2024/Presentations/A4_Forum_Teratec_2024_Vivien_Clauzon_Thibault_Dairay_Michelin.pdf), Teratec 2024.
12. Michelin, [Universal Tire Digital Twin](https://www.michelin.com/en/publications/products-and-services/the-michelin-universal-tire-digital-twin), 2026.
13. Bridgestone, [Virtual Tyre Development](https://www.bridgestone.co.uk/stories/mobility/how-bridgestones-virtual-tyre-modelling-is-revolutionising-tyre-development), 2021.
14. Continental, [Driving Simulator for Tire Development](https://www.continental.com/en/press/press-releases/20231130-driving-simulator/), 2023.
15. Lee et al., “Simulating Tire Manufacturing,” *Tire Technology International*, 2021, pp. 88–91; indexed in the [TU Dresden publications listing](https://tu-dresden.de/bu/bauingenieurwesen/sdt/das-institut/beschaeftigte/wissenschaftliche-mitarbeiter/berger?b_start_98c8b%3Aint=10).
16. Berger and Kaliske, “A Thermo-Mechanical Material Model for Rubber Curing and Tire Manufacturing Simulation,” *Computational Mechanics* 66, 2020. [Paper](https://link.springer.com/article/10.1007/s00466-020-01862-w).
17. Berger and Kaliske, “An Arbitrary Lagrangian Eulerian Formulation for Tire Production Simulation,” *Finite Elements in Analysis and Design* 204, 2022. [Paper](https://www.sciencedirect.com/science/article/pii/S0168874X22000208).
18. Berger et al., [“Influence of the Production Process on Tire Rolling Characteristics”](https://www.taylorfrancis.com/chapters/edit/10.1201/9781003516880-29/influence-production-process-tire-rolling-characteristics-berger-meyer-uzeda-kaliske), 2025.
19. Kumho, [2023 Sustainability Report](https://www.kumhotire.com/fileViewer/pdf/1693282849612_2002058538052071765/attr/company/2023_Kumho_Tire_Sustainability_Report.pdf) and [2024 Sustainability Report](https://www.kumhotire.com/fileViewer/pdf/1725004522585_2865688758577137474/attr/company/2024_Kumho_Tire_Sustainability_Report.pdf).
20. Giti, [AdvanZtech R&D Framework](https://www.giti.com/news/advanztech-driving-experience).
21. Fraunhofer ITWM, [CDTire](https://www.itwm.fraunhofer.de/en/departments/mf/cdtire.html) and [Tire Section Scanner](https://www.itwm.fraunhofer.de/en/departments/mf/technikum/tire-section-scanner.html).
