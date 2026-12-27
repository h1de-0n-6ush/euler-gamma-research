# Round 36 · Synchronized approximation, exceptional indices and arithmetic rigidity

[中文](../gamma36.md) · **The irrationality of Euler's constant remains open.** The bounds concern the specified kernel and prescribed divisors.

## 36A · Positive integral and cancellation to all orders (proved)

Let $H_0=T_0=0$, let $H_j$ denote harmonic numbers, and put $T_j=\sum_{i=0}^{j-1}(-1)^ii!$, $\delta=\int_0^\infty e^{-t}/(1+t)\,dt$. Define

$$
(B_n,U_n,R_n)=\sum_{k=0}^n k!\binom nk^2(1,T_{n-k},2H_{n-k}-H_k),\qquad
M_n=B_n(e\gamma+\delta)-eR_n-U_n.
$$

Theorems 1 and 2 of [K. and T. Hessami Pilehrood](https://arxiv.org/pdf/1010.1420) treat these approximations and the underlying recurrence. We give an elementary integral argument and claim no priority. Write $\mathcal LX_n=X_{n+2}-2(n+2)X_{n+1}+(n+1)^2X_n$. Use $\mathcal LB=\mathcal LU=0$ from [33B](gamma33.md).

$$
F(n,t)=\frac{(n!)^2}{\Gamma(t+1)\Gamma(n-t+1)^2},\qquad
G(n,t)=\frac{F(n+2,t)}{(n+2)^2}t[t^2-(2n+3)t+n(n+2)].
$$

Expanding with the Gamma recurrence gives $\mathcal LF(n,t)=G(n,t+1)-G(n,t)$. Differentiate in $t$ and sum at integers $0,\ldots,n+2$. Double zeros beyond each row give $\mathcal L(R-\gamma B)_n$ on the left and $-G_t(n,0)=-n/(n+2)$ on the right. Thus $\mathcal LM_n=en/(n+2)$.

Set $I_{a,b}=\int_{[0,1]^2}e^{-xy}(1-x)^a(1-y)^b\,dx\,dy$ and $J_n=I_{n,n}$. Integration by parts in $x$ gives, for $a\ge1$,

$$
I_{a,b+1}=I_{a,b}-1/(b+1)+aI_{a-1,b}.
$$

Apply twice using symmetry and substitute $I_{n-1,n}=J_n+1/n-nJ_{n-1}$. Then $J_{n+1}=(2n+2)J_n-n^2J_{n-1}+(n-1)/(n+1)$ for $n\ge1$. Splitting $\Gamma'(1)$ at one and integrating by parts yields $J_0=\int_0^1(1-e^{-x})dx/x=\gamma+\delta/e$. Since $\int_0^1(1-e^{-y})dy=e^{-1}$, we have $I_{0,1}=J_0-e^{-1}$ and $J_1=2J_0-1-e^{-1}$. These match $M_0/e,M_1/e$.

Uniform absolute convergence permits expansion and two beta integrals, giving

$$
\boxed{M_n=eJ_n=\frac e{(n+1)^2}\sum_{j\ge0}\frac{(-1)^j j!}{(n+2)_j^2}>0}.
$$

Here $(x)_j$ is rising. The absolute term ratio is $(j+1)/(n+2+j)^2<1$. Truncation at $h$ costs at most $(h+1)!/(n+2)_{h+1}^2$ inside the sum. Thus $M_n\sim e/n^2$ with expansion to any fixed order. Since $B_n\ge n!$, the ratio of $M_n/B_n$ to $e^{-4\sqrt n}$ decays faster than every inverse power.

## 36E · Size after guaranteed division (proved)

Use the integral rows $(p_i,q_i,s_i)$ of [33A–D](gamma33.md). Take minors $D,P,S$ on rows $n,n+1$ in column order $pq,ps,qs$. Put $L_n=\operatorname{lcm}(1,\ldots,n)$ and $L_0=1$.

$$
C_n=L_n(DU_n-B_nP+R_nS),\qquad (n!)^3\mid C_n.
$$

Fix a prime $\ell$ and set $V=\sum_{j\ge0}(-1)^jj!\in\mathbb Z_\ell$. The identity $k!\binom nk^2(n-k)!=n!\binom nk$ gives $n!\mid U_n-B_nV$. By 33A and 33D, $(i!)^2\mid s_i-q_iV$, $i!\mid q_i,L_ip_i$ and $(n!)^2\mid D$. Since $L_{n+1}/L_n\mid n+1$, also $n!\mid L_np_{n+1}$. Expansion gives $(n!)^3\mid L_n(P-DV),S$. Now use $L_nR_n\in\mathbb Z$ and all primes.

Write $A=e\gamma+\delta$, $I_i=Aq_i-ep_i-s_i=O(16^{-i})$. By 33B, $D\sim c16^n(n!)^4$, $c=4/(\pi e^{3/4})$. Expansion gives

$$
\frac{C_n}{L_nD}=-M_n+
\frac{(R_nq_{n+1}-B_np_{n+1})I_n-(R_nq_n-B_np_n)I_{n+1}}D.
$$

Using $B_n\le n!e^{2\sqrt n}$, $|R_n|\le3H_nB_n$ and $|p_i|+|q_i|\le(i!)^2e^{O(i)}$, the correction is bounded by $e^{O(n)}/n!$. Consequently

$$
\boxed{\frac{C_n}{(n!)^3}\sim-\frac{4e^{1/4}}{\pi}\frac{L_n16^n n!}{n^2}}.
$$

The sign is eventually negative. The prime number theorem and Stirling give log magnitude $n\log n+n\log16+o(n)$. Further divisibility remains possible.

Specifically, for $Y_n=C_n/(L_nD_n)$ the two terms in $n(n+3)\mathcal LY_{n+1}-(n+1)(n+2)\mathcal LY_n$ have identical forcing $-en(n+1)$, which cancels. Four distinct $L_iD_i$ enter. Clearing by their absolute product costs $16n\log n+O(n)$ logarithmically. This gives neither the minimal denominator nor nonvanishing.

## 36B · Unique index and critical window (proved)

Take reduced $a/b=R_n/B_n$ with $b>0$, $x=(bP-aS)/(bD)$ and $u_N=U_N/B_N$. By 36E,

$$
x-u_n=-C_n/(L_nDB_n)\sim e/(n^2B_n).
$$

By [35E](gamma35.md), the gaps $w_N=u_{N+1}-u_N=(N!)^2/(B_NB_{N+1})$ are positive and decreasing. Hence $(x-u_n)/w_n\sim eB_{n+1}/(n^2(n!)^2)\to0$. The open intervals $(u_N-w_N/2,u_N+w_N/2)$ are disjoint, so eventually only $N=n$ qualifies. For fixed $K>0$ consider

$$
|x-u_N|\le K(n!)^3/(b|D|B_N).
$$

Dividing the right side by $w_N$ gives at most $O_K((N+1)e^{2\sqrt{N+1}}/(16^n n!N!))$, uniformly tending to zero. At $N=n$ the actual distance divided by that bound in the displayed inequality is asymptotic to $ecb16^n n!/(Kn^2)\to\infty$. Thus all indices eventually fail. On a finite range binary search in $u_N$ and test the insertion point and predecessor for ordinary membership. No decision on $x=\delta$ is required.

## 36C/D/F · Scope

**Mean bound and conditional transfer.** For $c_i=\gcd(B_i,U_i)$ the per-prime spacing and large-prime estimates of [35B+](gamma35.md) give

$$
\sum_{X\le i<2X}\log c_i\ll\pi(Y)X\log^2 X+X^2Y^{-1/3}
\ll X^{7/4}(\log X)^{1/4}
$$

Take $Y=(X/\log X)^{3/4}$ and use $\pi(Y)\ll Y/\log Y$. Only $O_\epsilon((X/\log X)^{3/4})$ indices exceed $\epsilon X\log X$. On $T\le n<2T$ any partial map $N(n)\asymp T^{4/3}$ of maximum multiplicity $m_T$ therefore has $O_\epsilon(m_T T/(\log T)^{3/4})$ bad preimages by a bounded dyadic cover. Bounded multiplicity suffices relative to all rows. Relative to a sparse candidate set its size also matters. Scale alone permits a constant map on each block. Multiplicity for the cubic kernel is open.

**Large primes.** Fix reduced $a/b$, $\ell>n+1$, $\ell\nmid b(16n+17)$. The absolute three-row determinant $((n+1)!n!)^2(16n+17)$ from [30D](gamma30.md) makes the columns a basis modulo $\ell^j$. Replace $p$ by $bp-aq$. Its first two minors with $q,s$ are $bD,bP-aS$. If both vanish, expansion along row three forces $S$ to be a unit. Hence

$$
\ell^j\mid\gcd(bD,bP-aS)\iff bp_i-aq_i\equiv0\bmod\ell^j\quad(i=n,n+1).
$$

The third projected entry cannot vanish as well. This argument excludes primes in the factorials and gives no aggregate large-prime bound. Independent exploration encountered harmonic denominators again. For integral $c_j$ and primes $m/2<\ell\le m$, $\ell\sum_{j=0}^m c_jH_j\equiv\sum_{j=\ell}^m c_j\bmod\ell$ since only $1/\ell$ contributes. No new family combines tail cancellation with small error.

## Audit and next step

Seven initial Open Math OS reports and reviews A/C/D arrived. Review E timed out. A replacement covered triple divisibility and the remainder despite corruption in the appended instructions. Fixed-parameter density and full primitive reduction remain open. The moving projection uses no fixed rationality assumption and cannot distinguish substitute hypotheses such as $1/2,\sqrt2,\sqrt[3]2$. Next measure actual denominators after eliminating the forcing term, particularly cancellation across distinct $D$.

Run `python research/check36.py` from the repository root. Finite checks do not replace proofs. In the tested range $2\le n\le48$, the index $N=n$ misses the ordinary window at $n=2,3$ and lies inside for the rest.
