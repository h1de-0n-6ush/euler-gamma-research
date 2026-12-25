> [中文](../audit20.md) | English

# 20R: Round 20 Multi-Model Parallel Execution and Independent Adversarial Audit Record

This document records all **12 completed Open Math OS Platform sessions** in Round 20 (`Round 20 — Arithmetic Bridges & Transcendence Breakthrough`) across **5 distinct model families** (10 Stage-1 parallel research sessions + 2 Stage-2 independent cross-model adversarial audits), together with checkpoint interventions and all 11 substantive mathematical flaws intercepted and repaired before archiving. Per security policy, no account details, API keys, team IDs, session IDs, or private session logs are committed.

---

## 1. Completed 12-Session Attribution Across 5 Model Families

In compliance with the updated 31-Article Collaboration Rules ([COLLABORATION_RULES_EN.md](../../COLLABORATION_RULES_EN.md)), all completed sessions ran in `reasoning_mode: "standard"` with task-matched `reasoning_effort` (earlier initial Ultramath runs were cleanly halted upon the downgrade rule):

| Session | Track & Isolation Protocol | Model Used | Reasoning Tier | Outcome |
|---|---|---|---|---|
| **20A-1** | Universal arbitrary-$h(D)$ CM identity & weighted cancellation | Kimi K3.1 Pro | `standard / max` | Completed (18.5 KB): proved universal $h(D)\ge 1$ master formula & Dedekind $\zeta$ regularization |
| **20A-2** | Chudnovsky/Nesterenko transcendence audit & conditional caveats | Kimi K3.1 Pro | `standard / max` | Completed (21.1 KB): field dichotomy & explicit caveat on $X\in\overline{\mathbb Q}$ |
| **20A-3** | Colmez/KRY Arakelov heights & Ferrero–Greenberg comparison | Kimi K3.1 Pro | `standard / max` | Completed (24.8 KB): averaged Colmez cancellation, arbitrary-$\rho$ metric & 4-fold $p$-adic decoupling |
| **20B-1** | Prime-power twists & linear non-$k$-Mahler theory | DeepSeek V4.1 Flash 1214 | `standard / max` | Completed (36.8 KB): prime-power identity & $S(q)$ proof; 2 flaws intercepted (§2) |
| **20B-2** | Exact Gevrey-1 closed form & Baker–Richardson barrier | DeepSeek V4.1 Flash 1214 | `standard / max` | Completed (31.3 KB): exact $c_{2k}$, $k=7$ sign flip; Regime-4 inequality fixed |
| **20B-3** | Unconditional $q$-Padé denominator obstruction & $q$-reductions | DeepSeek V4.1 Flash 1214 | `standard / max` | Completed (34.0 KB): irreducible denominator $d^{(3n^2-n)/2}$ & standard $q$-reductions |
| **20C-1** | Fresán–Jossen exponential motives & 3 algebraic control motives | Kimi K3.1 Pro | `standard / max` | Completed (19.4 KB): caught $a=1$ splitting trap, built non-split $a=\frac12,\mu=4$ witness |
| **20C-2** | $p$-curvature, Robba-ring obstruction & Bridge Lemma $BL_*$ | Kimi K3.1 Pro | `standard / max` | Completed (27.4 KB): overconvergence barrier, zero-Arakelov-degree decoupling & $BL_*$ |
| **20D-1** | **Strictly isolated**: Holonomic integer $G$-functions & dichotomy | Mistral 5 Flash | `standard / max` | Completed (27.3 KB): independently proved Master Theorem 20D.2, $C_{\mathcal P}\in\{0,\infty\}$, & $C_{\mathcal P}=\log 2$ counterexample |
| **20D-2** | **Strict clean-room**: given ONLY $\gamma=-\Gamma'(1)$ | Inkling 2 Small | `standard / xhigh` | Completed (33.1 KB): Gauge Theorem & clean-room CM transcription; 3 flaws intercepted (§2) |
| **20R-1** | **Adversarial Audit 1** (attacking 20A + 20B) | **GLM 5.4** | `standard / high` | Completed (10.2 KB): triggered full universal-cover rewrite of $D(q)$ & exact scope tightening |
| **20R-3** | **Cross-Model Adversarial Audit 2** (attacking 20C + 20D) | **DeepSeek V4.1 Flash 1214** | `standard / high` | Completed (11.6 KB): true cross-model review (unseen 20C/20D), drove 5 rigorous refinements |

> **Transparent Checkpoint Log (Articles 17 & 30):**
> 1. One early 20C-1 session spontaneously spawned an Ultramath swarm despite `standard` mode; it was immediately halted via `chat_stop(..., stop_ultramath=True)` and replaced with a clean direct session.
> 2. During Stage 2, **GLM 5.4** at `max` effort exhibited 1800s provider timeouts and repetition loops (`hmm` loops) on multi-theorem audit prompts; per Article 17 we halted and adjusted to `high` effort. At `high`, `20R-1` (GLM 5.4) completed cleanly with high-signal catches, while `20R-2` (GLM 5.4 `high`) again hit the 1800s provider deadline; our parallel true cross-model audit `20R-3` (DeepSeek V4.1 Flash `high`, zero exposure to 20C/20D) completed cleanly, ensuring full independent cross-model adversarial coverage of all four tracks 20A–20D.

---

## 2. Eleven Substantive Mathematical Flaws Intercepted and Resolved

| # | Source | Intercepted Flaw | Caught By | Resolution in Final Papers |
|---|---|---|---|---|
| **1** | 20B-1 Thm. 3.2 | Used $c_s=h^s q_0$ ($k=2^a h$) for $T(q)$, which collapses when $k=2^a$ ($h=1$, $h^s-h^{s-1}=0$) | Local audit | Replaced with $c_s=2^{as}q_0$ giving non-singular upper-triangular $\sum_{i=s}^M k^{-i}P_i\equiv 0$ for all even $k$ |
| **2** | 20B-1 §4 | Claimed nonlinear algebraic $k$-Mahler proof for $S(q)$ evaluated $\mathbf R_\zeta$ at $\eta\ne\zeta$ and falsely claimed $F_D=\nabla F_D=0$ on a basis forces $F_D\equiv 0$ (refuted by $Y_0Y_1$) | Local audit | **Rejected outright**; nonlinear algebraic $k$-Mahler independence strictly kept **[OPEN]** |
| **3** | 20B-2 Eqs. (3.18)/(3.30) | Regime 4 ($m\ge c\sqrt N$) reversed the inequality $|D_m-\gamma|\le C'/N$ into $U_{m,N}\le\log N+O(1)$ | Local audit + numerics | Replaced with exact non-perturbative Borel floor $U_{m,N}\le m^2\log 2+2\pi^2 N+O(m)=O(m^2)$, preserving $B_{m,N}/U_{m,N}\to\infty$ |
| **4** | 20B.2 $D(q)$ branch | Draft omitted explicit universal-cover convention; principal branch $\operatorname{Arg}(\zeta^{2k^i})$ and $\sqrt{\zeta^{2k^i}}=\pm\zeta^{k^i}$ jump with $i$ | **20R-1 (GLM 5.4)** | **Rewritten rigorously** on the universal cover $x=-\operatorname{Log}q$ ($\operatorname{Re}x>0$) via exact $\operatorname{ord}(\eta^{k^i})$ parity for both odd & even $k$, certified in `mahler20.py` |
| **5** | 20A Thms. 20A.1 / 20A.4 | Needed explicit 4 hypotheses on $\chi_D$, exact Chudnovsky *algebraic independence* citation, explicit vacuity note for nonzero algebraic controls, and conjecturally-false caveat on $X\in\overline{\mathbb Q}$ | Local audit + **20R-1 (GLM 5.4)** | All incorporated in [20A](cm20.md) |
| **6** | 20B.5 remainder rate | Needed explicit distinction between raw remainder $R_n(p)$ ($-\frac32 n^2\log p$) and cyclotomic-cleared $d_n(p)R_n(p)$ ($-1.196 n^2\log p$) | **20R-1 (GLM 5.4)** | 3-line exact orthogonality derivation printed in [20B](mahler20.md) |
| **7** | Initial `bridge20.py` & 20C-1 | Initial $a=1$ witness for $1/2$ splits rationally (no Stokes jump); true split locus is all $a\in\mathbb Z_{>0}$; $a=\frac13$ needs rank-6 induced $M_{1/3}\oplus M_{2/3}$; $\mathbb Q^\times$-coset basis scaling | 20C-1 + **20R-2/20R-3 (GLM/DeepSeek)** | Upgraded to non-split $a=\frac12,\lambda=1,\mu=4$ for $1/2$; full $a\in\mathbb Z_{>0}$ locus, rank-6 bookkeeping, $\mathbb Q^\times$-coset note, and 1D torus $\mathbb G_a^2\rtimes\mathbb G_m$ added to [20C](rigidity20.md) |
| **8** | 20C-2 intro & §4.1 | Intro loosely called $\psi_p$ idempotent (`bridge20.py` `assert` caught Jordan type $J_2(0)\oplus J_1(1)$, $\psi_p^3=\psi_p^2\ne 0$); Robba basepoint is $z=\infty$ ($\mathcal R_\infty$, $w=1/z$), not regular point $0$ | Local `assert` + **20R-3 (DeepSeek)** | Fixed to exact $J_2(0)\oplus J_1(1)$, direct rank-1 $\mathcal R_\infty$ divergence of $h=\exp(w^{-1}-w^{-p})$, and explicit relation-lifting clause in $BL_*$ |
| **9** | 20D-1 Thm. 20D.4 | Needed explicit $C_{\mathcal P}(B)<\infty$ hypothesis for ACK on $g_0$ and explicit verification that minus signs in $-16t, -64t$ keep branch points on $(-\infty,0)$ | **20R-3 (DeepSeek)** | All hypotheses & integral representations explicitly printed in [20D](holonomic20.md) |
| **10** | 20D-2 Part IV (ML-CM) | Defined $W_0=u_D=\gamma+\log(2\pi)-S_D/V_D$, yet wrote "$\gamma=W_0$" in the Baker proof while dropping $S_D/V_D-\log(2\pi)$ (containing $\log\Gamma$ and $\log\pi$) | Local audit + **20R-3 (DeepSeek) confirmed** | **Intercepted & rejected** in [20D](holonomic20.md) §3 |
| **11** | 20D-2 Part I (iii) & V | Kummer formula dropped $\log 2$ and misprinted $\gamma\approx 0.577215577\dots$ (true: `0.5772156649...`) | Local audit + **20R-3 (DeepSeek)** | Logged and corrected |

---

## 3. Local Reproducible Certificates (47/47 Clean-Index Replay)

Round 20 adds the `bridges` group (3 scripts) to [replay.py](../../replay.py), bringing the repository to **47 reproducible entries**, all passing line-by-line on a clean Git-index export:
* [cm20.py](../cm20.py) ([cm20.txt](../cm20.txt)): 42-digit verification of all 9 $h=1$ and 3 $h=2$ ($D\in\{-15,-20,-24\}$) discriminants, 81 pairwise cancellations, and 4-target deformations;
* [mahler20.py](../mahler20.py) ([mahler20.txt](../mahler20.txt)): 40-digit $\mathcal E_{p^a}S$ & $\mathcal E_6S$, symbolic $\det A=\det\widetilde A=(1-1/k)^M$, radial $S(\zeta e^{-\varepsilon})$ and universal-cover $D(e^{-x})$ parity, exact $c_{2k}/d_{2k}$ & $k=7$ sign flip, 4-target $q$-midpoint controls, and irreducible denominators $d^{(3n^2-n)/2}$;
* [bridge20.py](../bridge20.py) ([bridge20.txt](../bridge20.txt)): 42-digit verification of all three non-split $\mathbb Q(z)$-motives, $a=1$ splitting check, $\psi_p^3=\psi_p^2\ne 0$, positive-definite $\det H_r=1$, mod-$p<200$ scans & exact Laplace integrals, symbolic Master Theorem 20D.2 check, and the $R\ge 1$ non-holonomic $C_{\mathcal P}=\log 2$ counterexample to $n=60$.
