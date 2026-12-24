> [中文](../audit19.md) | English

# 19D: Round 19 Ultramath Parallel Research & Independent Audit Record

This note logs the Open Math OS Platform parallel research (strictly enforcing Ultramath-only thinking strength), internal error corrections, and independent local symbolic/numerical verification for Round 19. All results remain research drafts; **irrationality and transcendence of $\gamma$ remain unproved**, and no peer review or complete Lean formalization has been performed. No API keys, credentials, team/session identifiers, or private transcripts are stored in this repository.

---

## 1. Ultramath Parallel Group Summary

All accepted Round 19 platform research ran under **Ultramath thinking strength** on Open Math OS Platform (**Kimi K3.1 Pro** for both coordinator and members), organized into 3 focused swarms (**26 Ultramath members** total):

| Swarm | Assigned Pillar | Members | Completion & Review Status | Adopted Contributions |
|---|---|---:|---|---|
| **Swarm U1** | Priority 1: [19A Central Connection Matrix Comparison](connection19.md) | 8 | **8/8 accepted** with final coordinator verdict | Unconditional basis-shear controls, normalized additive no-go theorem, constant-gauge family $A_c$ and common scalar ODE, exact closed-form $p$-curvature & Kurepa $\delta_p$, four-framework audit (Bost/Arakelov/Dwork/Siegel–Shidlovskii) and abstract independence countermodel |
| **Swarm U2** | Priority 2: [19B Global Positive-Radius Integer $G$-Functions](global19.md) | 8 | **4/8 coordinator-accepted + 7/8 completed written reports** (including a Lean 4 snippet check); remaining background tasks cleanly stopped at round budget | Exact $e^t$-defect decomposition & $C_{\mathcal P}$ denominator asymptotic, $p$-adic divisibility lemma & automatic integrality of rational/algebraic primitives, sharp $B_{1/2}$ mod-8 certificate & one-pole circularity, elementary $R=1/3$ Fredholm-gap example & Pólya–Carlson radius ceiling (paired with our local $R=1/2$ all-primes unit non-holonomic construction and 7-dim $E$-function disjunction) |
| **Swarm U3** | Task 3: [19C Strict Clean-Room Blind Experiment](blind19.md) | 10 | **10/10 accepted** (strictly zero Rounds 1–18 context) | Non-numerical positivity & convergent Laguerre–Hankel–Schur $\zeta$-approximants, Hadamard/Gauss rigidity & odd-$\zeta$ period $T$, CM Kronecker identity $G^4X^4=4\pi^3e^\gamma$, Dwork first-jet $1/2$-counterexample $Q(a)$ & $p=2$ scaling erasure, Barnes mixed-jet degeneracy, $q$-Gamma midpoint Baker–Mahler form $D(q)$ |

> **Execution discipline note:** An initial batch of low-effort single-agent test chats launched by mistake at the start of Round 19 was immediately terminated and discarded; the Ultramath-only rule was persisted in workspace instructions, and all three pillars were executed cleanly under Ultramath.

---

## 2. Intercepted Errors & Corrections

| Source | Original Slip or Typo | Intercepted Fix | Verification |
|---|---|---|---|
| **U2 m4 (draft)** | Wrote $\delta_2\equiv 1\pmod 2$ (overlooking $n=0,1$ cancellation $1-1=0$) | Self-corrected and confirmed by U2 m5/m3/m2 + local script: $\delta_2\equiv 1-1+2-6=-4\equiv 4\pmod 8$ ($v_2(\delta_2)=2$), hence $\mathcal S_2(B_{1/2})=1-2\delta_2\equiv 1\pmod 8$ | [global19.py](../global19.py) |
| **U2 d4 (edge case)** | Stated non-exactness for $B=c_0+d/(1+t)$ as $d\ne 0$ | Corrected by U2 m3 to $(c_0,d)\ne(0,0)$ (constant $c_0\ne 0$ is also non-exact with primitive $c_0(1-e^t)$); disambiguated formal $\mathbb Q[[t]]$ vs. rational-function $\mathbb Q(t)$ primitives | Analytical audit |
| **U3 d7 (draft)** | Wrote $+31/46080$ for the $\varepsilon^4$ coefficient of $D(e^{-\varepsilon})$ (plus an omitted inline minus sign) | Corrected via $2c_4/16-c_4=-\frac78 c_4$ ($c_4=-\frac{31}{86400}$) to exact $+\frac{217}{691200}$; independently verified both symbolically and to 50 digits via Clausen–Lambert quadrature | [blind19.py](../blind19.py) |
| **U3 d9 / d10 (local slips)** | Conflated $L[F_r]=1$ with $L[\operatorname{Ein}-r]=1$; omitted $(2-a)$ shift in $Z_{x+1}(s,a)$ away from $a=1$ | Fixed to $L[F_r]=1-re^{-z}$ and $Z_{x+1}(s,a)=\zeta(s-1,a)+(2-a)\zeta(s,a)$ (unchanged at $a=1$, $J_{x+1}=\frac12-\gamma<0$) | Analytical audit + [blind19.py](../blind19.py) |
| **U1 sign convention & scalar recurrence** | Mixed $A_a=A_0+aE_{32}$ and $A_c=A_0-cE_{32}$; draft recurrence dropped a factor $n$ | Standardized to $A_c=A_0-cE_{32}=T_cA_0T_c^{-1}$ ($a=-c$) and verified exact recurrence $n(n+1)^2a_{n+1}+2n^2a_n+(n-1)a_{n-1}=0$ ($n\ge 2$) for $zF'''+2(z+1)F''+(z+2)F'=1$ | [connection19.py](../connection19.py) |
| **Local Kronecker derivative** | Initial script used finite-difference `mp.diff` on `mp.dirichlet` (11-digit precision) | Switched to exact analytic derivative `mp.dirichlet(1, [0,1,0,-1], derivative=1)`, verifying $G^4X^4=4\pi^3e^\gamma$ to 50 digits (relative error $0.0$) | [blind19.py](../blind19.py) |

---

## 3. Local Independent Verification Certificates

Round 19 adds the `connection` group to `replay.py` (3 scripts with line-by-line `.txt` verification; **44 total** replay entries repository-wide):

* [connection19.py](../connection19.py) / [connection19.txt](../connection19.txt): constant-gauge conjugation $T_cA_0T_c^{-1}=A_c$, exact closed-form $p$-curvature for $p\in\{2,3,5,7,11,13\}$ and characteristic polynomial $\lambda^2(\lambda-1)$, Kurepa $1-2\delta_p\bmod p$ scan over all $25$ primes $p\le 97$ (zeros $\{3,7,17\}$), non-additive rank-3 rational control $B(z)$, common scalar ODE & recurrence, Bost $D^p=1\ne 0$ failure, and Dwork limiting idempotent.
* [global19.py](../global19.py) / [global19.txt](../global19.txt): exact $e^t$-defect decomposition (exact, $B_{1/2}$, algebraic $1/\sqrt{1+4t}$), sharp $B_{1/2}$ mod-8 certificate, Fredholm recurrence ($m\le 8$, 45 digits), 7-dim $E$-function identity (48 digits), Arb certificate $\delta<3/5\implies\mu_1/\mu_2<2$, and $N=100$ zero-integral and target-$1/2$ all-primes unit non-holonomic constructions (all $25$ primes $p\le 97$ and $74$ composite-step period diagonalizations).
* [blind19.py](../blind19.py) / [blind19.txt](../blind19.txt): non-numerical positivity moments and $N=1,\dots,6$ Laguerre–Hankel–Schur residuals, odd-$\zeta$ period identity $T$ (45 digits), CM Kronecker identity $G^4X^4=4\pi^3e^\gamma$ (50 digits, relative error $0.0$), Dwork first-jet $Q(a)$ counterexample and $p=2$ scaling, Barnes mixed-jet degeneracy $J_1,\dots,J_5$ and $J_{x+1}<0$, and symbolic + 50-digit Clausen–Lambert verification of $D(e^{-\varepsilon})$.
