---
layout: default
title: "Engineering Simulation and Physical Testing: Why They Are Not Enemies"
description: "Simulation does not simply eliminate physical testing; it redirects testing resources toward model calibration, credibility validation, boundary confirmation, and high-information experiments."
content_type: essay
lang: en
translation_key: "essay-07-simulation-physical-testing-and-validation"
translation_url: "/zh/posts/07-simulation-physical-testing-and-validation.html"
published: 2026-09-18
updated: 2026-11-03
permalink: /posts/07-simulation-physical-testing-and-validation.html
nav: essays
page_class: article-page
display_order: 20
topics:
  - Engineering Simulation
  - Physical Testing
  - Model Validation
---

# Engineering Simulation and Physical Testing: Why They Are Not Enemies

_Last updated: {{ page.updated | date: "%Y-%m-%d" }}_

## Preface

I have spent many years going back and forth between simulation and testing. Every so often, someone asks me the same question, phrased a bit differently but meaning roughly the same thing: now that simulation is this powerful, are the proving grounds and test machines going to be shut down sooner or later?

The people asking include budget managers, simulation engineers, and test engineers. When the first two groups ask, there is a hint of anticipation in the question; when the third group asks, there is a hint of worry.

I understand the anticipation. Simulation requires no prototypes; change a parameter and you see results in minutes. The number of design options you can sweep through in early development is something testing simply cannot match. Follow that logic and you get a straight line: more and more simulation, less and less testing, until testing eventually disappears.

But that straight line is not what I have seen. Some tests have indeed been cut—mainly the screening tests that had been repeated for years, whose results you could already guess. The people and equipment freed up did not sit idle; they moved to model calibration, to validation, to extreme operating conditions and failure boundaries, and to putting more effort into making the measurements themselves accurate. Testing was not phased out. It changed jobs.

【To be added: a specific experience where simulation and test results disagreed and the problem was eventually traced to the test side—spell out which type of test it was and how the issue was discovered】

This essay is my attempt to lay out that relationship clearly. Along the way, I also want to explain why I think this matters to people using artificial intelligence today.

## What Simulation Is Really Good At Is Comparison

A physical test can only look at a handful of specimens and a handful of operating conditions at a time. Simulation can keep swapping material parameters, geometry, loads, boundary conditions, and control strategies. So even a model that cannot yet predict every output accurately can still do plenty of useful work: rank a few design options, identify the handful of variables that most influence the result, and rule out the obviously hopeless regions before any prototypes are built.

With that in hand, engineers can concentrate their precious prototypes and test-rig time on the areas that are most promising, highest risk, or most uncertain.

But there is a precondition here that is often overlooked. Relative comparisons can be wrong too. If the model is missing a key physical mechanism, or has the direction of some parameter's effect backwards, the ranking it produces cannot be trusted either. I have heard "I only look at trends, I don't need absolute accuracy" far too many times, used as a justification for skipping validation. I don't think that argument holds up.

The sounder approach is to first state clearly which decision the model is meant to support, and then determine how credible it needs to be.

## Before Asking Whether a Model Is Accurate, Ask What It Is For

The same model may be good enough for screening concepts and nowhere near good enough for safety certification.

NASA's standard for models and simulations and ASME's verification and validation frameworks both repeatedly emphasize one concept: context of use—the specific situation in which a model will be used. A model used to judge which design option is worth pursuing further, and a model used to approve a design whose failure would have severe consequences, require completely different strengths of evidence. [[1]](#ref-1)[[2]](#ref-2)[[3]](#ref-3)

So the question "is the model accurate?" cannot be answered apart from its purpose. At a minimum, you need to know: which outputs it is supposed to predict; over what range of materials, geometries, loads, and environments it will be used; how much error is acceptable; what the consequences of a wrong call are; and how much weight it carries in the final decision.

Nor does validation stamp a model "accurate" with permanent validity. A new material batch, a drift in the manufacturing process, a software version upgrade, a change in boundary conditions or operating environment—any of these can invalidate the original validation conclusions. [[4]](#ref-4)[[5]](#ref-5)

What actually needs to be managed is the range over which the model is credible, and where the evidence runs out.

## Which Tests Get Cut

Simulation can, of course, reduce physical testing. Industry literature on complex product development shows that CAE and virtual testing can reduce the number of variants that need to be manufactured, expand the scenarios that can be studied, and shorten parts of the development cycle. [[6]](#ref-6)

Take a common situation. A product family has dozens of configurations. A company does not have to build complete prototypes of every one; it can pick a few representative configurations for physical testing, use that data to validate the model, and then let the model cover the rest of the design space. 【To be added: the configuration count of a real product family, and how many physical tests were actually run in the end】

But that is a different thing from "all testing will disappear." What gets cut is usually the highly repetitive design screening, the routine operating conditions already covered by mature models, the low-information tests that contribute little to decisions, and the tests that existing data can reliably replace.

Meanwhile, the weight of other tests is going up: the tests needed for parameter identification and model calibration; validation tests independent of the calibration data; extreme conditions and failure boundaries; the regions where the model is least confident; confirmation of new materials, new structures, and new manufacturing windows; and long-term aging, drift, and unit-to-unit variation—studies that used to languish at the bottom of the queue and have now become the basis for whether a model can keep being used at all.

So I am reluctant to say "simulation increases testing" or "simulation decreases testing." What simulation changes is not the quantity of testing but the mix.

## The Stronger the Simulation, the More It May Demand New Tests

When simulation could only study a few conventional designs, the test equipment on hand may well have been sufficient. But once computing power takes us to designs no one has ever tried before, new questions arise. Is the model being extrapolated into regions it was never validated in? Can the existing sensors even measure the state that matters most inside the model? Is the test precision good enough to tell two very similar designs apart? Can the measurement system capture transient, local, coupled effects? Can the correspondence between the physical specimen and the digital model be traced?

Answering these questions may require a company to buy more accurate instruments, install more sensors, manage specimen pedigrees more carefully, even develop new test methods. This is also why, once simulation capability rises, the test team's workload does not necessarily shrink. They are no longer just running fixed procedures; they are designing experiments so that each test eliminates as much critical uncertainty as possible. [[7]](#ref-7)

This still does not mean the total number of tests must go up. A mature program can perfectly well extract more useful information from fewer tests. The metric actually worth watching is: for each test performed, how much critical uncertainty was eliminated, and how much did the confidence in the decision improve?

## Testing Is Not the Truth Itself Either

In engineering discussions, it is customary to call simulation "prediction" and test results "ground truth." The label is convenient, but it easily leads people to assume that the test itself carries no assumptions and no errors.

Real-world physical tests are affected by many things: sensor accuracy, drift, and mounting; fixtures and boundary conditions; manufacturing variation in the specimens; temperature, humidity, and load history; data synchronization, filtering, and processing methods; and the one most easily overlooked—whether the few samples in hand actually represent the distribution of real-world use.

When simulation and test disagree, the problem may lie in the model, but it may also lie in the test rig, the specimen, the boundary conditions, or the data pipeline. A good validation process does not start by assuming one side must be right; it puts the assumptions and uncertainties of both sides on the table for examination. I myself used to default to assuming the test side was right. I changed.

There is still nothing that can replace physical testing, because only it can expose the physical mechanisms the model missed, the couplings nobody anticipated, and the variation of the real world. It is at its most valuable when it helps us understand why the model holds here and breaks down there. Using it only to grade the simulation is a waste.

## Connecting Two Departments into One Loop

Rather than seeing the simulation department and the test department as two rivals fighting over budget, it is better to connect them into a continuous chain of evidence.

First, define the decision: what judgment is this model supposed to support, and how bad are the consequences if the judgment is wrong? Then define the scope: materials, geometry, loads, environment, outputs, allowable error—written down on paper. Then let simulation explore: find the sensitive variables, the high-value designs, the regions of greatest uncertainty. Next, design the experiments: pick the physical tests that best discriminate between models, best expose the boundaries, and best reduce uncertainty. Once the results come in, compare and diagnose—checking the model, the test rig, the specimen, and the data processing together. Tweaking a few parameters until the curves line up and calling it done—I have seen that far too many times. Finally, update the evidence boundary: over what ranges the model is credible, what the known failure modes are, and what changes trigger revalidation.

The output of this loop should not be just a model marked "calibration complete." Data lineage, versions, range of applicability, uncertainty, validation date, fallback conditions—all of it has to be in there.

Once these things go missing, the model keeps getting more complex while the organization understands it less and less.

## A Word About Artificial Intelligence

There is a useful analogy between simulation and artificial intelligence, but it must not be pushed too far.

Both can generate candidate solutions quickly, expand the search space, and operate very efficiently within common operating conditions or within the data distribution; both also run into trouble at boundary conditions, under distribution shift, and in high-consequence decisions. So artificial intelligence likewise needs a defined context of use, established evaluation evidence, failure monitoring, and an escalation path to a human.

But artificial intelligence is, after all, not physical simulation. A physical model contains explicit equations, material models, and boundary conditions; the internal representations, stochasticity, and evidence traceability of generative AI are all different. The risk-based allocation of evidence from verification and validation can be borrowed; wholesale transplantation of the entire methodology cannot.

The common thread I value most is this one: generation has become cheap, but validation does not automatically become cheap along with it.

Simulation lets engineers propose more designs; artificial intelligence lets people produce more analyses, code, and reports. The stronger the capacity to produce, the more important it becomes to direct limited validation resources to the places that truly affect decisions.

This is the same point made in another essay on the industrial long-tail problem: as a system's capability expands, human value shifts from high-frequency execution toward boundary definition, anomaly judgment, validation, and the bearing of responsibility.

## Closing Thoughts

Looking back after writing this, the essay really just keeps saying one thing: simulation and testing are two bodies of evidence, each with its own assumptions and its own errors; the intended use determines how strong the evidence needs to be, and neither side is inherently closer to the truth.

There are two things I am not sure about. First, the metric "how much uncertainty does each test eliminate"—it sounds smooth when you say it, but actually computing it on a project and using it to prioritize a test plan, I have never seen anyone do thoroughly. Second, borrowing the verification-and-validation mindset for artificial intelligence—I only have a rough sense of where the boundary lies; as for how to actually write the "range of applicability" for a generative model, I cannot write it.

And one question I leave for the reader. The tests that were cut at your organization—where did the freed-up resources go afterward? Did they really move to calibration and boundary work, or did they just vanish?

## References

Titles and publication details of English-language references are kept in the original for ease of verification and citation.

<a id="ref-1"></a>[1] NASA. *NASA-STD-7009B: Standard for Models and Simulations*. 2024. <https://standards.nasa.gov/node/263>

<a id="ref-2"></a>[2] ASME. *Assessing Credibility of Computational Modeling through Verification and Validation: Application to Medical Devices (V&V 40)*. <https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices>

<a id="ref-3"></a>[3] ASME. *Verification, Validation and Uncertainty Quantification*. <https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty>

<a id="ref-4"></a>[4] Shao, G., Hightower, J., & Schindel, W. (2023). *Credibility Consideration for Digital Twins in Manufacturing*. Manufacturing Letters, 35, 24–28. <https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing>

<a id="ref-5"></a>[5] NIST. *Considerations for Digital Twin Technology and Emerging Standards*. NIST IR 8356, 2025. <https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8356.pdf>

<a id="ref-6"></a>[6] Tahera, K., Wynn, D. C., Earl, C., & Eckert, C. M. (2019). *Testing in the Incremental Design and Development of Complex Products*. Research in Engineering Design, 30, 291–316. <https://doi.org/10.1007/s00163-018-0295-6>

<a id="ref-7"></a>[7] Patterson, E. A., & Hack, E. (2023). *Validating out of the Box: Identifying a Campaign of Physical Tests*. The Journal of Strain Analysis for Engineering Design, 58(5), 422–424. <https://doi.org/10.1177/03093247221138344>

---

Further reading: [*Industrial AI and the Long-Tail Problem: Why Senior Engineers Still Matter*](/posts/ai-humans-simulation-and-physical-testing.html)
