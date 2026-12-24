> [中文](../bridge16.md) | English

# 16D: Transcendence Gap, Inter-Layer Collapse of Pure Log Tables, and Shift Boundaries

Round 15's [15D](../dict15.md) produces jointly primitive integer tables satisfying $0<|A_N\gamma-L_N|\to0$ without reading $\gamma$ or total real residuals, where $L_N=\sum_{\ell\le B_N}C_{\ell,N}\log\ell$ ($C_{\ell,N}\in\mathbb Z$). This note explains rigorously why neither one-logarithm transcendence bounds, nor inter-layer logarithm elimination, nor one-sided shift rejection can extract irrationality of $\gamma$ from such pure log tables.

## 1. Single- vs. Double-Exponential Transcendence Gap

Assume $\gamma=u/v\in\mathbb Q$ in lowest terms, and set
$$
\alpha_N=\prod_{\ell\le B_N}\ell^{C_{\ell,N}}\in\mathbb Q_{>0},\qquad
E_N:=A_N\gamma-L_N=\frac{u}{v}A_N-\log\alpha_N.
$$
With $P_N=\sum_{C_{\ell,N}>0}C_{\ell,N}\log\ell$ and $Q_N=\sum_{C_{\ell,N}<0}(-C_{\ell,N})\log\ell$, the exact logarithmic Weil height of $\alpha_N$ is $h(\alpha_N)=\max(P_N,Q_N)$. In 15D, $|A_N|=\exp((\mu+o(1))N)$ and the available coefficient bounds give only an upper bound $h(\alpha_N)\le\exp(O(N))$ (without proving a matching lower bound on $h(\alpha_N)$), while $h((u/v)A_N)=(\mu+o(1))N$.

For a nonzero one-logarithm linear form $|\log\alpha_N - r|$ ($r=(u/v)A_N$), standard Mahler and Baker–Waldschmidt lower bounds have the schematic shape
$$
\left|\log\alpha_N-\frac{u}{v}A_N\right|\ge\exp\!\big(-C\,h(\alpha_N)\max(N,\log h(\alpha_N),1)\big),
$$
which under the available upper bound $h(\alpha_N)\le\exp(O(N))$ is at best doubly exponentially small, $\exp(-\exp(O(N)))$. By contrast, 15D (even with [16C](kernel16.md)'s potential-limited acceleration kernels) gives only singly exponential decay $|E_N|=\exp(-(\tau-\mu+o(1))N)$. Existing transcendence bounds are thus vastly too weak to contradict $\gamma\in\mathbb Q$.

## 2. Unconditional Collapse of Inter-Layer Logarithm Elimination

Consider taking $K$ layers $N_1,\ldots,N_K$ of 15D and seeking a nonzero **integer** vector $x=(x_1,\ldots,x_K)\in\mathbb Z^K\setminus\{0\}$ eliminating every prime logarithm:
$$
\sum_{i=1}^K x_i C_{\ell,N_i}=0\qquad(\forall\ell).
$$
If the joint support contains $s\le\pi(\max B_{N_i})$ primes, full row rank requires $K>s$ (roughly $N/\log N$ layers in the linear-support version). Crucially, because each layer of 15D is a **pure logarithmic form** with zero rational constant term, eliminating all $\log\ell$ produces
$$
\boxed{Q\gamma=\sum_{i=1}^K x_i E_{N_i},\qquad Q:=\sum_{i=1}^K x_i A_{N_i}\in\mathbb Z,}
$$
with **no constant term $-B$**. Consequently, for integer coefficients $x_i\in\mathbb Z$—without even assuming $\gamma\in\mathbb Q$—any elimination satisfying the **strict inequality** $\sum_{i=1}^K|x_i|\,|E_{N_i}|<\gamma$ ($\gamma\approx0.5772$) forces $|Q|\gamma<\gamma$, hence unconditionally
$$
Q=\sum_{i=1}^K x_i A_{N_i}=0.
$$
(For rational $x_i$ one must first clear denominators before testing the strict threshold; large-coefficient eliminations with error sum $\ge\gamma$ are outside this criterion.) Thus every strict small-error integer elimination across pure log tables collapses to the trivial identity $0=0$. Producing a nontrivial linear form $Q\gamma-B$ requires coupling log tables with objects carrying an independent rational constant term (such as harmonic numbers $h_j$ or Sondow integrals).

## 3. Shift-Rejection vs. Irrationality and the Sondow Threshold

Writing $\log G_\infty(s)=\sum_{n\ge1}c_n s^n/n!$ and $G_\delta(s)=e^{\delta s}G_\infty(s)$:

* $c_n(G_\delta)=c_n(G_\infty)$ for all $n\ge2$, while $c_1(G_\delta)=\gamma+\delta$; no functional depending only on logarithmic derivatives of order $\ge2$ can detect $\delta$.
* Reflection formulas for $\zeta(1+s)$ and $\Gamma(1+s)$, Borel–Laplace support shifts, and exact distribution/norm compatibility (as in [14D](../source14.md)) can reject all $\delta\ne0$ by fixing the first moment or support origin.
* **Rejecting every $\delta\ne0$ imposes zero constraint on whether $\gamma$ is irrational:** if $\gamma=r\in\mathbb Q$, the true germ itself satisfies $\delta=0$. Only an independent implication "$\gamma\in\mathbb Q\Rightarrow\delta\ne0$ for a fixed normalized construction" would yield irrationality.

Finally, for constant-term log-free integral constructions (such as Sondow double integrals $\iint_{[0,1]^2}\frac{P_n(x,y)}{(1-xy)(-\log(xy))}\,dx\,dy$ constrained to the log-free subspace; note that the classical kernel $x^n(1-x)^ny^n(1-y)^n$ actually retains prime logarithms, see the [17B erratum](sondow17.md)), nonvanishing together with $\mathcal R=\kappa/C>1$ (where $\kappa$ is the integral decay rate and $C$ is the arithmetic cost from $\operatorname{lcm}(1,\ldots,cn)$) is a **sufficient criterion** for clearing common denominators to imply irrationality (not a general necessary condition). None of the explicit log-free integral or interpolation families examined across Rounds 1–16 has crossed $\mathcal R=1$.
