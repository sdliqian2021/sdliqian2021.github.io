---
layout: default
title: "Industrial AI and the Long Tail: Why Senior Engineers Still Matter"
description: "AI automation will keep shifting the boundary between routine and exception; industrial organizations need to redesign their mechanisms for long-tail anomalies, human takeover, and accountability."
content_type: essay
lang: en
translation_key: "essay-01-ai-humans-simulation-and-physical-testing"
translation_url: "/zh/posts/ai-humans-simulation-and-physical-testing.html"
published: 2026-07-08
updated: 2026-11-03
permalink: /posts/ai-humans-simulation-and-physical-testing.html
nav: essays
page_class: article-page
display_order: 10
topics:
  - Industrial AI
  - Human factors engineering
  - Automation
  - Long-tail risk
---

# Industrial AI and the Long Tail: Why Senior Engineers Still Matter

_Last updated: {{ page.updated | date: "%Y-%m-%d" }}_

## Preface

A few days ago, I was chatting with a friend who has worked in the chemical industry for many years. He raised an interesting question: why are large companies willing to keep highly paid senior engineers on work that looks repetitive, tedious, and could seemingly be handed off to junior engineers or technicians? This seems quite common at big manufacturing companies. Large enterprises have spent decades, even a century, building standardized processes, and most of the time those processes run stably — individual ability doesn't seem to stand out in these settings. But I suspect the real reason companies put senior people in these roles is usually not for how the process runs in its normal state, but to handle anomalies that are rare, hard to predict, and severe in consequence.

## Why the Value of Senior Engineers Is Easily Underestimated

During the 99% of the time when things are normal, a mature process may not need a senior engineer at all. What the company fears is the remaining 1%: one line stoppage, one quality incident, one safety event, or one wrong judgment call, and the losses far exceed the extra salary paid day to day.

So the value of senior people doesn't necessarily show up in how many work orders they complete each day. It shows up more in whether, when something goes wrong, they can quickly judge what happened, where the impact will propagate, and how the system can recover safely.

This kind of value works much like insurance, or an option. You don't see it in normal times; only when you actually need it do you learn what it's worth. If an organization looks only at average handling time, daily operation counts, or utilization, it can easily conclude that "this role doesn't produce enough."

I should add: this doesn't mean every senior position is automatically justified, nor that a company can run indefinitely on a few "firefighting heroes." If only one person knows how to bring a process back up, that person is themselves a single point of failure.

A mature organization should do both: retain the expert capability to handle unknown problems, while turning problems that have already been solved into reusable diagnostic paths, fallback plans, training materials, and design improvements.

## Automation Keeps Pushing the Boundary Between Routine and Exception

Artificial intelligence can take on more and more routine work. Organizing documents, generating code, analyzing data, writing first drafts — and once connected to enterprise knowledge bases, sensors, and software tools, it can run end-to-end processes that used to require a human to operate step by step.

As capability improves, today's exception may become tomorrow's routine. The "last 1%" is not a fixed set of problems, let alone a territory permanently reserved for humans. It is a boundary that keeps moving.

People in the automation field noticed a paradox long ago: systems typically automate the parts that are easy to describe and happen frequently first, leaving the hardest-to-predict states, recovery after system failure, and accountability to humans. Bainbridge called this the "ironies of automation" in 1983. [[1]](#ref-1)

This cannot be used to prove that AI will only ever do simple things. What it says is that any automated system has a range of applicability, and beyond that range, the system must know it is no longer reliable and hand the problem over to someone with sufficient information and authority.

That's why I'm not very interested in debating "whether AI will replace humans." The more useful questions are: in which situations can AI execute on its own, which require it to request confirmation first, which signals must be escalated mandatorily, how does the system fall back safely when it fails, and where are the final decision and accountability recorded.

## The Work That Remains Will Only Get Harder

Once people are no longer involved in operations every day, taking over during anomalies does not automatically become easier.

Human factors research calls this the out-of-the-loop performance problem. Experiments by Endsley and Kiris showed that the higher the degree of automation, the worse an operator's situation awareness may become; when the automation suddenly fails and a human has to take over, human performance may actually be worse. [[2]](#ref-2)

The reason is not mysterious. A person who normally only approves the system's recommendations will gradually lose three things: a continuous understanding of the system's current state, hands-on proficiency in diagnosis and operation, and sensitivity to the early signs of anomalies.

A 2026 systematic review on automation, AI, skill degradation, and organizational resilience puts it even more bluntly: when technology substitutes for skills that still need to be retained, the organization's ability to implement manual alternatives after a technology disruption is also weakened. [[5]](#ref-5)

This means an automation project can't be justified only by counting how much operating time it saves. You also have to ask some uncomfortable questions. How often does a person need to actually operate the system to keep their skills from decaying? Are there regular failure simulations and takeover drills? Can the person taking over see all the information needed to form a judgment? Do they have the authority to actually stop the process and override the system? Does incident experience flow back into the models, rules, and training?

If none of these conditions are met, "human in the loop" is just a box on a process diagram.

## AI as a New Hire: A Metaphor I Now Only Half Believe

I used to compare today's artificial intelligence to a highly capable but inexperienced new hire. It can quickly handle a large volume of routine tasks, but doesn't necessarily understand the historical context, implicit constraints, and lines of accountability in complex legacy processes.

I still use this metaphor, but it needs two patches.

One is that AI does not grow its experience through lived, on-site exposure. It may exceed most new hires or even experts on certain specialized tasks, yet fail on a boundary condition that looks trivial. Its capability distribution is extremely uneven; new hires are not like that.

The other is that AI does not bear responsibility in the organizational or legal sense. The model gives a recommendation, but the company still has to decide who approves the action, on what basis, and how consequences are traced afterwards.

So trusting AI can't be based only on whether the answer reads fluently. NIST's AI Risk Management Framework places validity, reliability, safety, transparency, explainability, and accountability within a single governance system; the more severe the consequences of a scenario, the stronger the evidence, monitoring, and human intervention capability it demands. [[3]](#ref-3)[[4]](#ref-4)

I'm not saying humans must always make the final decision. For low-risk tasks with clear boundaries and ample evidence, a very high level of automation authority is entirely appropriate. The key is that decision authority must be matched to risk, evidence, and recoverability.

## Legacy Processes Are the Most Realistic Test

There is a phenomenon everyone in industry knows: when a process breaks, the most effective fix is often to find the person who originally developed it. The people who use it every day now often can't explain why it was built that way. When the original developer can't be found, the time later engineers spend modifying and debugging the legacy system is sometimes greater than building a new one. 【To be added: an example of a legacy process that was only fixed by finding the original developer】

AI can do two very different things here.

One is to keep patching old processes: automatically organizing documentation, generating interfaces, assisting diagnosis, keeping existing systems running. For established companies with enormous investments in equipment and processes, this is usually the most realistic starting point.

The other is to help engineers understand old systems, extract rules, and rebuild data relationships, then design new ways of working step by step. Small companies, new plants, or teams that have just brought in new equipment carry less historical baggage and have a better chance of building AI-native processes from the start.

But the claim that "established companies can only patch, while small companies can surely rebuild" is something I myself treat only as a hypothesis to be tested. What really determines the outcome may be the degree of system modularity, data quality, decision authority, downtime tolerance, and the transformation budget — company size comes second.

One more thing to be wary of: don't treat all "legacy knowledge" as treasure. Some of that experience genuinely protects critical processes; some of it is just technical debt, historical compromise, or habits that stopped making sense long ago. One of the values of an AI project is precisely to help the organization sort out which knowledge should be kept and which complexity should simply be deleted.

## Don't Keep a "Human in the Loop" in Name Only

A common practice in high-risk scenarios is to "retain human review." But if the human can only see the AI's final answer — not the inputs, evidence, confidence bounds, and alternatives — that so-called review quickly degenerates into rubber-stamping.

I think effective human-machine collaboration must satisfy at least five conditions.

The person must be able to see what state the system is in right now, what the key inputs are, and what anomaly signals exist. Without visibility there is no judgment.

The system's output must be challengeable. Sources, assumptions, and known limitations all have to come with it; an output that gives only a conclusion cannot be challenged.

The person must have real intervention authority: pause, modify, veto, safe rollback — missing any one of these means they don't have it.

The team must regularly drill automation failures and extreme scenarios; practicing only after an incident arrives is too late.

Every exception handled should update the processes, models, knowledge base, and training materials. This is the condition most easily skipped, and the one most regrettable to skip.

Only when these five things come together does "human in the loop" turn from an approval step into an organizational capability for handling anomalies.

## Where Senior Engineers Should Go

If AI takes over more and more high-frequency execution work, senior engineers shouldn't just stay at the end of the process signing off on models. Their more valuable position is as designers of the exception system.

Concretely, that means: defining AI's range of applicability and escalation conditions, identifying high-consequence failure modes, designing observable and recoverable processes, building diagnostic trees, fallback paths, and takeover drills, turning tacit experience into reusable organizational knowledge, establishing traceable chains of accountability for critical judgments, and continuously adjusting the boundaries of automation using anomalies that actually occur.

How companies measure them has to change accordingly. Beyond day-to-day output, you can also look at mean time to recovery, repeat failure rate, escalation success rate, coverage of critical knowledge, and whether the system genuinely improves after major incidents.

I'm not trying to shield certain jobs from automation. What worries me is that, in pursuing efficiency in the normal state, companies casually delete their capability to face unknown problems along with it.

## Afterword

This note started from my friend's question, and having written this far, my own answer is roughly this. The long-tail value of senior engineers is real, and it is indeed easily underestimated, but it cannot be used to excuse individual heroics. Automation will make the work left to humans harder; situation awareness, skill retention, and takeover capability all have to be deliberately designed. Keeping a human approval step is not the same as keeping safety — that person needs information, capability, authority, and practice. Legacy processes contain both valuable experience and technical debt, and AI should help us sort out what to extract and what to refactor. Endless patching, I don't believe, is a way forward.

There are two things I'm unsure about. One is how much the "99% versus 1%" metaphor varies across industries. The frequency and consequences of anomalies in chemicals, tires, and semiconductors are obviously different, and so is the speed at which the boundary moves — I don't have the data. The other is how fast skill degradation actually happens. Experiments like Endsley's were done in controlled environments; whether an engineer who approves AI recommendations every day can still bring a process back up by hand a few years later — I haven't seen longitudinal results on that.

AI is not just replacing tasks. It is forcing companies to re-answer an old question: when something goes wrong, who knows what to do, who has the authority to act, and who is responsible. That question used to be held up by the minds of a few veteran engineers. What holds it up next, I'd like to hear what others think.

## References

Titles and publication information of English-language references are kept in the original for verification and citation.

<a id="ref-1"></a>[1] Bainbridge, L. (1983). *Ironies of Automation*. Automatica, 19(6), 775–779. <https://doi.org/10.1016/0005-1098(83)90046-8>

<a id="ref-2"></a>[2] Endsley, M. R., & Kiris, E. O. (1995). *The Out-of-the-Loop Performance Problem and Level of Control in Automation*. Human Factors, 37(2), 381–394. <https://doi.org/10.1518/001872095779064555>

<a id="ref-3"></a>[3] NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. <https://www.nist.gov/itl/ai-risk-management-framework>

<a id="ref-4"></a>[4] NIST. (2024). *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*. NIST AI 600-1. <https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf>

<a id="ref-5"></a>[5] Avery, A., Dinger, M., & Maier, C. (2026). *Technology-Driven Skill Degradation and Organizational Resilience in the Era of Automation and AI: An Integrated Systematic Review and Research Agenda*. ACM SIGMIS Database, 57(3), 42–80. <https://doi.org/10.1145/3822165.3822168>

---

Further reading: [Engineering Simulation and Physical Testing: Why They Are Not Enemies](/posts/07-simulation-physical-testing-and-validation.html)
