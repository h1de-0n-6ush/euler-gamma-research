> [中文](COLLABORATION_RULES.md) | English

# Research Collaboration Rules for the Euler–Mascheroni Constant $\gamma$

These rules govern long-term mathematical research conducted with ChatGPT, Codex, Open Math OS, and other AI models. The core objective is to discover a rigorous proof of the irrationality or transcendence of the Euler–Mascheroni constant while upholding mathematical rigor, originality, and resource efficiency.

---

## Chapter 1. General Research Principles

**Article 1. Research Objective**
The long-term objective is to prove the irrationality or transcendence of the Euler–Mascheroni constant
$$\gamma=\lim_{n\to\infty}(H_n-\log n),$$
without confining the investigation to any single mathematical theory, proof method, or technical route.

**Article 2. Structure First**
Prioritize mathematical structures, key theorems, and intermediate lemmas that genuinely connect the analytic properties of $\gamma$ to its arithmetic properties, rather than merely increasing numerical precision, inflating construction complexity, or accumulating isolated local facts.

**Article 3. Efficiency Principle**
Measure research efficiency by the ratio of valid mathematical progress to resource consumption—not by model count, reasoning strength, runtime, paper count, or round number.

**Article 4. Honesty Principle**
Never assume in advance that a proof attempt will succeed, and never translate round numbers, local theorem counts, or finite computational checks into a percentage of completion toward the final proof.

---

## Chapter 2. Model Organization and Responsibilities

**Article 5. Leader-Model System**
High-capability closed-source models in principle serve as research leaders responsible for:
* Setting overall research strategy;
* Diagnosing core mathematical obstructions;
* Screening and eliminating research routes;
* Decomposing and assigning research tasks;
* Synthesizing findings across different models;
* Organizing focused attacks on key theoretical bottlenecks;
* Deciding when to escalate reasoning effort;
* Auditing the logical connection between intermediate results and the ultimate objective.

The leader model need not execute every derivation itself; its primary value lies in mathematical judgment and orchestration.

**Article 6. Executor-Model System**
Prefer cost-effective models such as DeepSeek for large-scale research execution, including:
* Theoretical derivations;
* Parallel exploration;
* Computational experiments;
* Counterexample construction;
* Literature analysis;
* Programmatic verification;
* Extensions of established theories.

Other models participate flexibly according to actual capability, task characteristics, cost, and track record.

**Article 7. Role of Open Math OS**
Open Math OS is a comprehensive mathematical research platform—not merely a review tool. Its responsibilities include, without limitation:
* Original mathematical exploration;
* Discovering new proof routes;
* Cross-domain theoretical transfer;
* Constructing conjectures and lemmas;
* Independent proofs;
* Adversarial auditing;
* Counterexample search;
* Precision computation and formal-verification support.

**Article 8. No Permanent Model Hierarchy**
No permanent hierarchy of model capability or leadership is fixed. Any model may assume greater responsibility based on actual mathematical output. No model—including the leader model—holds final authority over mathematical truth.

---

## Chapter 3. Resources and Reasoning Strength

**Article 9. Dynamic Reasoning Effort**
Select reasoning strength according to task difficulty and research value rather than defaulting every task to maximum effort:

| Task Type | Recommended Effort |
|---|---|
| Routine computation & literature sorting | Low to Medium |
| Standard mathematical derivations | Medium to High |
| Independent fresh-route exploration | Medium to High |
| Complex theoretical constructions | High |
| Key lemma breakthroughs | Maximum |
| Adversarial audits of candidate full proofs | High to Maximum |

**Article 10. Concentration of Key Resources**
Concentrate high-cost models and maximum reasoning strength on clearly valuable bottlenecks. Do not let multiple models redundantly repeat the same derivations merely for the sake of running at maximum effort.

**Article 11. Verification Standards Independent of Cost**
Never lower mathematical verification standards to save budget. When a finding may directly impact the ultimate proof, prioritize audit thoroughness over resource savings.

**Article 12. Dynamic Resource Scheduling**
Adjust task allocation, reasoning effort, and call frequency based on observed model performance. Reduce usage of expensive models with persistently low mathematical yield, and allocate more work to cost-effective models that reliably produce valid results.

---

## Chapter 4. Asynchronous Research Mechanism

**Article 13. No Unnecessary All-Hands Waiting**
Adopt an asynchronous, event-driven scheduling model. In principle, never stall ready research tasks simply because a few parallel sessions are still running.

**Article 14. Immediate Flow of Findings**
Once a session returns a substantive result, route it immediately rather than forcing lockstep synchronization across sessions:

```mermaid
flowchart LR
    A["Finding Returned"] --> B["Initial Triage & Logic Check"]
    B -->|Valid| C["Deepen Investigation"]
    B -->|Doubtful| D["Independent Audit"]
    B -->|Invalid| E["Stop or Archive"]
```

**Article 15. Active Work While Waiting**
While Open Math OS sessions are running, the leader model should actively pursue independent tasks:
* Auditing previously returned findings;
* Reviewing relevant literature;
* Sharpening mathematical statements;
* Carrying out independent derivations;
* Designing follow-up experiments;
* Cataloguing known obstructions;
* Preparing verification scripts.

Passive waiting must not be the default mode of operation.

**Article 16. Dynamic Task Management**
Branch tasks may be added, merged, redirected, or terminated before a round ends. Upon discovering a key lemma, resources may be reallocated immediately without being bound by the initial plan.

**Article 17. Checkpoint System**
For long-running tasks lacking substantive output, set explicit checkpoints to evaluate:
* Whether further progress remains plausible;
* Whether the session is trapped in repetitive derivations;
* Whether a change of theoretical framework is needed;
* Whether reasoning strength should be raised or lowered;
* Whether the task should be terminated.

Long runtime alone is not grounds to declare a line of inquiry failed.

**Article 18. Final Synchronized Archival**
Require synchronized completion only when hard logical dependencies exist, joint cross-review is needed, or final archival is being prepared.

---

## Chapter 5. Research Routes and Original Exploration

**Article 19. History-Isolated Experiments**
Periodically schedule independent explorations partially or completely isolated from prior round history to prevent route dependence, collective tunnel vision, repetition of past mistakes, and over-reliance on earlier constructions. Isolated explorers are free to draw on completely different branches of mathematics.

**Article 20. Open Theoretical Scope**
Research is not confined to classical rational approximation or integer linear forms; it welcomes:
* Transcendence theory;
* Arithmetic and algebraic geometry;
* Differential algebra and differential Galois theory;
* Exponential periods and motive theory;
* $p$-adic analysis and Frobenius structures;
* Special functions and analytic number theory;
* Mahler theory;
* Any other mathematical structure with genuine potential.

**Article 21. Route Elimination System**
Periodically classify research routes:

| Category | Handling Policy |
|---|---|
| Fundamental obstruction proved | Archive to prevent futile repetition |
| Clear isolated missing lemma | Retain and target the lemma directly |
| New theoretical connection | Prioritize for deeper study |
| Substantive arithmetic progress | Concentrate verification and push forward |
| No clear link to final objective | Deprioritize |

**Article 22. Counterexample-Driven Research**
Counterexamples and negative theorems are valuable mathematical outcomes. Whenever a class of methods is rigorously proved insufficient for $\gamma$, record it as a documented obstruction rather than discarding it as mere failure.

---

## Chapter 6. Mathematical Rigor and Auditing

**Article 23. Five-Tier Result Classification**
Every mathematical output must be explicitly classified into one of five categories, never conflated:
* **Proved Theorem**: supported by a complete, checkable proof;
* **Conditional Theorem**: dependent on explicitly stated unproved hypotheses;
* **Research Conjecture**: a proposition lacking a rigorous proof;
* **Numerical Evidence**: supported only by finite computation or experiment;
* **Counterexample / Obstruction**: refuting a specific claim or proof framework.

**Article 24. Independent Auditing**
Key results must undergo independent review insulated as far as possible from the original author's and leader model's framing, specifically checking for:
* Circular reasoning;
* Hidden hypotheses;
* Quantifier errors;
* Scope and applicability conditions of cited theorems;
* Boundary and limit-exchange errors;
* Denominator growth;
* Nonvanishing;
* Normalization traps;
* Local-vs.-global conflation;
* Unjustified extrapolation from finite numerical data.

**Article 25. Cross-Model Verification**
For major candidate proofs, prefer distinct models for independent derivation or adversarial auditing. Agreement among multiple models never substitutes for a mathematical proof.

**Article 26. Mandatory Control-Set Testing**
Any new criterion claiming to detect arithmetic properties of $\gamma$ must be tested against rational and algebraic irrational controls appropriate to its scope—such as
$$\frac12,\qquad \sqrt2,\qquad \sqrt[3]{2}$$
—explicitly verifying whether the criterion genuinely separates $\gamma$ from the controls.

**Article 27. Formal Verification**
Whenever key lemmas or candidate proofs are amenable to formalization, pursue verification in Lean or comparable proof assistants. Strictly distinguish computational scripts, AI model audits, formal verification, and peer review.

---

## Chapter 7. Archiving and Open-Source Stewardship

**Article 28. Reproducibility**
Important findings must preserve: mathematical statements and proofs, citations and theoretical sources, verification scripts, execution outputs, discovered counterexamples, independent audit logs, and unresolved gaps.

**Article 29. Bilingual Version Control**
Maintain Chinese and English research documentation in GitHub under version control, documenting substantive revisions, error corrections, and strategic pivots.

**Article 30. Preservation of Negative Results**
Archive refuted routes, flawed constructions, and their corrections so future researchers avoid repeating dead ends.

**Article 31. Caution on Final Claims**
Never claim that the irrationality or transcendence of $\gamma$ has been proved until a complete proof has undergone thorough verification. Every public release must accurately state result status, scope, and level of verification.

---

## Core Research Creed

> * **The leader model chooses which paths are worth walking; executor models explore them in depth; independent auditors verify whether each path actually holds.**
> * **Let mathematical findings—not waiting for every session to finish—drive task flow.**
> * **Never sacrifice rigor to save resources, and never sacrifice efficiency merely to burn compute.**
> * **Better one genuine key lemma advancing the ultimate goal than a pile of pretty results disconnected from it.**
> * **The final arbiter of research is rigorous mathematical proof—never any AI model.**
