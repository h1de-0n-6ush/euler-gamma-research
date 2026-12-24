> [中文](../audit18.md) | English

# 18E: Audit Discrepancies, Platform Error Corrections, and Verification Boundaries

In Round 18 we ran **12 independent parallel sessions** on the Open Math OS Platform using **Kimi K3.1 Pro**: 8 research groups (A–H) in Stage 1 and 4 independent adversarial audits (I–L) of the finished drafts 18A–18D in Stage 2. All **12/12** returned model-call records, complete texts, and `turn_complete` events. Every claim was independently verified by hand and via [tensor18.py](../tensor18.py) and [gevrey18.py](../gevrey18.py); platform votes are never treated as proof.

## 1. Audit of 18A ($\operatorname{Sym}^d$ Dwork Frobenius Orbits & Smith Invariants)

* **Corrected Group A's $c_p=0$ edge remark.** Group A derived the exact $\beta_{d-m}$ valuations, determinant valuation, and Smith formula $s_{t-1}=M_t-M_{t-1}$, but remarked that "$c_p=0$ makes all $\beta_{d-m}=a_m$ units." When some intermediate $a_m=0$, $c_p=0$ forces $\beta_{d-m}=0$ and drops the rank. [18A](tensor18.md) explicitly assumes $c_p\ne 0$ (unconditionally $w_p=1$ for non-Wilson primes, and certified nonzero at $p=2,3,5,13$ in [local06.csv](../local06.csv)).
* **Adopted Adversarial Audit I's minimizing-column fix.** Audit I independently recomputed all six Smith tuples and confirmed Theorems 18A.1–18A.3, while catching a false "uniquely attained at $J=\{0,\ldots,t-1\}$" phrase in Theorem 18A.2(3): when $k_0=0$ (e.g., $t=2,K=\{0,1\}$), every $J=\{0,j\}$ achieves the same minimum $0$. Removing "uniquely" keeps $M_t$ and the Smith formula intact.

## 2. Audit of 18B (Multi-Prime Gevrey-1 Kernels, Pure-Integer $\operatorname{Sym}^d$ Counterexamples & Rational Reduction)

* **Refuted five algebraic errors in Group C.** Group C's draft contained five separate bugs:
  1. falsely wrote $G_S=\prod_{p\in S}G_p$ (missing $e^{(|S|-1)t}$ vs. $G_S=e^t\prod_{p\in S}h_p$);
  2. falsely deduced $v_q(a_n^{(S)})\ge\lceil n/2\rceil$ for all $q\in S$ (explicitly refuted in [gevrey18.py](../gevrey18.py) at $S=\{3,5\}$: $v_3(a_1)=0<1$, $v_5(a_{44})=10<22$; the true bound from $G_S=G_q R_{S,q}$ is $\min_m(\lceil m/2\rceil+v_q((n-m)!))$);
  3. wrote $Z_S=(M-1)-G_S'$ instead of $(M-1)+G_S-G_S'$, yielding $z_0=M-1-a_1$ (which telescopes to $M-1$, not $M$);
  4. wrote $a_1^{(S)}=\sum(p^p-p)$ (dropping the $+1$ from $e^t$ and miscomputing $h_p'(0)=p^p-1$);
  5. omitted $g(0)=0$ in Theorem 18B.3 uniqueness (without $g(0)=0$, $(1-\partial_t)(c_0)=c_0$ kills $c_0$).
  [18B](gevrey18.md) replaces this with a verified local-to-global proof.
* **Fixed three flaws in Group G and upgraded to pure-integer sequences.** Group G used **two different formulas** at $\infty$ vs. $q$, wrote $\mathcal S_q(Z_S)=1$ instead of $M$ (note $Z_S/M\notin\mathbb Z[[t]]$), and had a sign error $\beta=-\xi$ instead of $+\xi$. [18B Theorem 18B.2](gevrey18.md) eliminates all three flaws via a single pure-integer sequence $k_n^{(S)}\in\mathbb Z$ and one unified matrix formula across all places.
* **Adopted Adversarial Audit J's three tightenings.** Audit J independently verified 18B.1, 18B.3, and the integrality of $C_d=d\prod_{p\mid d}p$ (including prime powers $p^e\mid d$ and $p=2$), while flagging two scope tightenings in 18B.2—explicitly supplying $u(t)=\frac{1+at}{1+bt}$ for arbitrary positive rationals $a/b$ and explicitly assuming $X^d-D$ is irreducible over $\mathbb Q$—plus specifying the Dwork normalization $a=b-1/p$ for $\Theta_a$ in Section 4. All three were incorporated into [18B](gevrey18.md).
* **Retained Group D's confluence survey** in the Gevrey hierarchy table of 18B Section 4.

## 3. Audit of 18C (Stokes–Central Connection Matrices & $1/2$-Control Criteria)

* **Refuted Group E's monodromy and Galois-group dimension errors.** Group E falsely claimed that the entire functions $F(z)=e^z\operatorname{Ein}(z)$ and $\operatorname{Ein}(z)$ have nontrivial monodromy $+2\pi i e^z$ and $+2\pi i$ around $z=0$ (both are entire with trivial monodromy; the $M_0=I+2\pi i E_{13}$ jump comes solely from $v_3=(1,0,\log z)^T$), and overstated the global differential Galois dimensions of both the $W$- and $u_r$-systems by $1$.
* **Adopted Group F's refutation of "Borel pole translation."** Group F rightly showed that multiplying $\Gamma(1+s)$ by the entire nonvanishing factor $e^{\delta s}$ moves neither the $s$-poles, the Stirling Borel poles $2\pi i\mathbb Z\setminus\{0\}$, nor the $W(x)$ pole $t=-1$. [18C](stokes18.md) withdraws that phrasing and replaces it with the exact **Stirling exponential type** $-1+\delta$.
* **Adopted Adversarial Audit K's fixes and corrected Audit K's global $W$-group dimension.** Audit K confirmed all signs, centralizer cancellation, and orientation in Theorem 18C.1, caught our Section 2 table typo $\operatorname{St}_\pi=I-2\pi i E_{13}$ (fixed to $I-2\pi i E_{12}$), and confirmed the global $u_r$-group is $\mathbb G_a^2\rtimes\mathbb G_m$. We independently corrected Audit K's table entry for the pure $W$-system: its Picard–Vessiot field $\mathbb C(z)(e^z,W)$ has only two generators and excludes $\log z$, so $\operatorname{trdeg}_{\mathbb C(z)}\mathbb C(z)(e^z,W)=2$ and its global differential Galois group is 2-dimensional $\mathbb G_a\rtimes\mathbb G_m$ (not $\mathbb G_a^2\rtimes\mathbb G_m$). All clarifications and orientation notes are now in [18C](stokes18.md).

## 4. Audit of 18D (Euler Exponential Motivic Galois Group & $(\gamma,\delta)$ Simultaneous Measure)

* **Adopted Adversarial Audit L's two fixes to Proposition 18D.1 (from Group B).** Group B miswrote the group law of $\rho_{E_\gamma}(t,u)=\bigl(\begin{smallmatrix}1&u\\0&t\end{smallmatrix}\bigr)$ as $(ts,u+tv)$ instead of $(ts,v+us)$, and read the dual matrix $\rho_{E_\gamma^\vee}=\bigl(\begin{smallmatrix}1&0\\-u/t&t^{-1}\end{smallmatrix}\bigr)$ by rows instead of columns, producing a wrong $\operatorname{Sym}^d(\rho_{E_\gamma^\vee})$ action. Audit L caught both errors and independently verified the exact coupled-Laplace asymptotic constant $\frac{\sqrt\pi e^{-1/2}}{2n^{3/2}4^n n!}$ in Theorem 18D.3 and the unconditional simultaneous measure exponent $3+\varepsilon$ in Corollary 18D.4. Both fixes and the explicit $(1,\gamma)$ wording in 18D.2 were incorporated into [18D](tannaka18.md).
* **Refuted Group H's asymmetric Rodrigues construction and simultaneous-measure denial.** Group H's proposal $P_{n,m}(t)=\frac1{n!}\frac{d^n}{dt^n}(t^{n+1}(1-t)^m)$ ($0<m<n$) contained four fatal errors: (i) $R_{n,m}(z)=\int_0^1 Q_{n,m}(t)(1-e^{-zt})\,dt$ lacked a $1/t$ factor and contained no $\operatorname{Ein}(z)$ term; (ii) restoring $1/t$ introduces denominator $\operatorname{lcm}(1,\ldots,m)$ in $A_{n,m}(1)$, so $A_{n,m}(1)\notin\mathbb Z$; (iii) because $(1-t)^m$ vanishes only to order $m<n$ at $t=1$, $n$-fold integration by parts leaves nonzero boundary terms (at $n=2,m=1$, $P_{2,1}^{\mathrm H}(t)=3t-6t^2$ has $\int_0^1 P_{2,1}^{\mathrm H}(t)\,dt=-1/2\ne 0$), breaking $R_{n,m}(z)=O(z^{n+1})$; and (iv) Group H denied any simultaneous approximation measure for $(\gamma,\delta)$, whereas setting $(h_0,h_1,h_2)=(-p,-r,q)$ immediately yields unconditional Corollary 18D.4.

## 5. Verification Boundaries

Both new verification scripts ([tensor18.py](../tensor18.py), [gevrey18.py](../gevrey18.py)) are integrated into `replay.py irregular` with exact line-by-line stdout matching. All results remain unrefereed research drafts without Lean formalization; **neither irrationality nor transcendence of $\gamma$ has been proved.**
