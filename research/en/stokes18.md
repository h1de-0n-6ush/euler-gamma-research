> [中文](../stokes18.md) | English

# 18C: Exact Stokes and Central Connection Matrices of Irregular Euler Modules and Structural Exclusion Boundaries for the $1/2$ Control

This paper addresses two high-priority Round 18 targets: (1) computing the exact formal monodromy, Stokes matrices, and central connection matrices of three irregular Euler differential systems and proving a **centralizer blindness theorem** explaining why pure Stokes data are algebraically blind to $\gamma$ while the central connection matrix carries $\gamma$; and (2) dissecting three geometric/analytic criteria that reject the $1/2$ rational control, separating genuinely $\gamma$-free structural checks from an earlier imprecise Borel-shift statement and delineating why none yet excludes arbitrary rational or algebraic values. All symbolic and Arb interval verifications are archived in [tensor18.py](../tensor18.py) and [tensor18.txt](../tensor18.txt).

## 1. Exact Monodromy–Stokes–Connection Identity for $(1,e^{-z},\operatorname{Ein}(z))$

Consider the three-dimensional first-order rational differential system from [17D](stokes17.md):
$$
Y'(z)=A(z)Y(z),\qquad
A(z)=\begin{pmatrix}0&0&0\\0&-1&0\\1/z&-1/z&0\end{pmatrix}.
$$
Its only singularities on $\mathbb P^1_{\mathbb C}$ are a regular singular point at $z=0$ (rank-1 nilpotent residue) and a slope-1 irregular singular point at $z=\infty$. Direct differentiation confirms that the three zero-end basis solutions $v_1,v_2,v_3$ and the alternative infinity solution $w_2$ all satisfy $Y'=AY$:
$$
v_1(z)=\begin{pmatrix}0\\0\\1\end{pmatrix},\qquad
v_2(z)=\begin{pmatrix}1\\e^{-z}\\\operatorname{Ein}(z)\end{pmatrix},\qquad
v_3(z)=\begin{pmatrix}1\\0\\\log z\end{pmatrix},\qquad
w_2(z)=\begin{pmatrix}0\\e^{-z}\\E_1(z)\end{pmatrix},
$$
where $E_1(z)=e^{-z}W(z)=\int_z^\infty\frac{e^{-t}}t\,dt$ for $z>0$ and $\operatorname{Ein}(z)=\gamma+\log z+E_1(z)$. Fix:
* the **canonical zero-end fundamental matrix** $\Phi_0(z)=[v_1,v_2,v_3]$ (note that both $v_1$ and $v_2$ are **entire functions**; Group E erroneously attributed nontrivial monodromy at $z=0$ to $\operatorname{Ein}(z)$ and $e^z\operatorname{Ein}(z)$, corrected in [18E](audit18.md));
* the **sectorial infinity fundamental matrix** $\Phi_\infty(z)=[v_1,w_2,v_3]$ (matching the formal solution $w_2\sim(0,e^{-z},e^{-z}\sum_{k\ge 0}(-1)^k k!z^{-k-1})^T$).

**Theorem 18C.1 (Exact matrix identity and centralizer blindness to $\gamma$).** Connecting $\Phi_0$ and $\Phi_\infty$ along the positive real ray $\arg z=0$:
1. **The monodromy $M_0$ around $z=0$, formal monodromy $\widehat M_\infty$ at $z=\infty$, Stokes matrix $\operatorname{St}_\pi$ across $\arg z=\pi$, and central connection matrix $C_{0\to\infty}(\gamma)$ are:**
   $$
   M_0=\widehat M_\infty=\begin{pmatrix}1&0&2\pi i\\0&1&0\\0&0&1\end{pmatrix},\qquad
   \operatorname{St}_\pi=\begin{pmatrix}1&-2\pi i&0\\0&1&0\\0&0&1\end{pmatrix},\qquad
   C_{0\to\infty}(\gamma)=\begin{pmatrix}1&\gamma&0\\0&1&0\\0&1&1\end{pmatrix},
   $$
   satisfying $\Phi_0(z)=\Phi_\infty(z)\,C_{0\to\infty}(\gamma)$ on $\arg z=0$ and, for a counterclockwise loop in the $z$-plane (using a positive loop in the local coordinate $w=1/z$ at $\infty$ inverts $\widehat M_\infty$ without affecting $\gamma$-cancellation), the topological consistency identity
   $$
   \boxed{\widehat M_\infty\,\operatorname{St}_\pi=C_{0\to\infty}(\gamma)\,M_0\,C_{0\to\infty}(\gamma)^{-1}.}
   $$
2. **Centralizer invariance ($\gamma$-blindness):** For every $\delta\in\mathbb C$, set $U(\delta):=I+\delta E_{12}=\bigl(\begin{smallmatrix}1&\delta&0\\0&1&0\\0&0&1\end{smallmatrix}\bigr)$. Then $U(\delta)$ lies in the **centralizer** of $M_0$ ($U(\delta)M_0=M_0 U(\delta)$), so replacing $C_{0\to\infty}(\gamma)$ by $C_{0\to\infty}(\gamma+\delta)=U(\delta)C_{0\to\infty}(\gamma)$ leaves $M_0$, $\widehat M_\infty$, and $\operatorname{St}_\pi$ **completely invariant**.

**Proof.**
(1) Under counterclockwise continuation around $z=0$ ($\log z\mapsto\log z+2\pi i$), the entire columns $v_1,v_2$ are fixed while $v_3\mapsto v_3+2\pi i v_1$, yielding $M_0$; the formal solution $w_2^{\mathrm{formal}}$ has no logarithm, so $\widehat M_\infty=M_0$. Across $\arg z=\pi$ ($z=-s\pm i0$, $s>0$), $\log(-s\pm i0)=\log s\pm i\pi$ gives $E_1(-s+i0)-E_1(-s-i0)=-2\pi i$, i.e. $w_2^+-w_2^-=-2\pi i\,v_1$, whence $\Phi_\infty^+=\Phi_\infty^-\operatorname{St}_\pi$. Finally $v_2=\gamma v_1+w_2+v_3$ yields $C_{0\to\infty}(\gamma)$, and direct multiplication gives
$$
C_{0\to\infty}(\gamma)\,M_0\,C_{0\to\infty}(\gamma)^{-1}
=\begin{pmatrix}1&-2\pi i&2\pi i\\0&1&0\\0&0&1\end{pmatrix}
=\widehat M_\infty\,\operatorname{St}_\pi,
$$
with the $(1,2)$ entry $\gamma\cdot 1+2\pi i(-1)-\gamma\cdot 1=-2\pi i$ cancelling identically for every free complex parameter $\gamma$. (2) $E_{12}E_{13}=E_{13}E_{12}=0$ gives $U(\delta)M_0=M_0 U(\delta)$. $\square$

## 2. Classification of the Three Irregular Euler Differential Systems

Extending the same analysis across all three Euler differential models from [06B](../stokes06.md) and [05C](../orbit05.md):

| Differential system | Monodromy $M_0$ at $z=0$ | Stokes jump at $\arg z=\pi$ | Central connection & evaluation at $z=1$ | Differential Galois group ($0$ / $\infty$ / global) |
|---|---|---|---|---|
| $W'-W=-1/z$ (Picard–Vessiot field $\mathbb C(z)(e^z,W)$) | $W\mapsto W-2\pi i e^z$ ($F=e^z\operatorname{Ein}$ entire, trivial monodromy) | $W^+-W^-=-2\pi i e^z$ (formal series $S$) | $W=F-e^z(\gamma+\log z)$; $W(1)=\delta$ | $\mathbb G_a$ / $\mathbb G_a\rtimes\mathbb G_m$ / $\mathbb G_a\rtimes\mathbb G_m$ ($\dim 2$) |
| Minimal model $u_r'-u_r=\log z+r$ (field $\mathbb C(z)(\log z,e^z,W)$) | $L\mapsto L+2\pi i$, $u_r\mapsto u_r+2\pi i(e^z-1)$ ($r$-independent) | $W^+-W^-=-2\pi i e^z$; $u_r^+-u_r^-=2\pi i(e^z-1)$ ($r$-independent) | $u_r=(r-\gamma)e^z-L-r-W$; growth coefficient $r-\gamma$ | $\mathbb G_a$ / $\mathbb G_a^2\rtimes\mathbb G_m$ / $\mathbb G_a^2\rtimes\mathbb G_m$ ($\dim 3$) |
| $E$-function system $(1,e^{-z},\operatorname{Ein}(z))$ (field $\mathbb C(z)(\log z,e^{-z},\operatorname{Ein})$) | $M_0=I+2\pi i E_{13}$ ($v_2$ entire, trivial monodromy) | $\operatorname{St}_\pi=I-2\pi i E_{12}$ | $C_{0\to\infty}(\gamma)=I+\gamma E_{12}+E_{32}$; $v_2(1)=(1,e^{-1},\gamma+\delta e^{-1})^T$ | $\mathbb G_a$ / $\mathbb G_a^2\rtimes\mathbb G_m$ / $\mathbb G_a^2\rtimes\mathbb G_m$ ($\dim 3$) |

*(Note: For the pure $W$-system $W'-W=-1/z$, the Picard–Vessiot field $\mathbb C(z)(e^z,W)$ does not contain $\log z$ and has transcendence degree at most $2$, so its global differential Galois group is 2-dimensional $\mathbb G_a\rtimes\mathbb G_m$; only upon adjoining $\log z$ in the $u_r$ or $E$-system does the global group enlarge to 3-dimensional $\mathbb G_a^2\rtimes\mathbb G_m$; see [18E](audit18.md).)*

**Arithmetic takeaway:** In all three normalized differential systems, the Stokes matrices depend solely on the residue of $1/(1+t)$ at $t=-1$ (purely in $2\pi i\mathbb Q$) and are blind to $\gamma$ by Theorem 18C.1(2). Hence **pure Stokes data of these systems cannot prove irrationality or transcendence of $\gamma$**; the actual carrier of $\gamma$ is the **central connection matrix $C_{0\to\infty}(\gamma)$** linking the regular singular point $z=0$ to the irregular singular point $z=\infty$.

## 3. Three Exclusion Criteria for the $1/2$ Control and Their Exact Boundaries

Rounds 12–16 proved that all finite-order $p$-adic logarithmic derivative congruences (even with simultaneous minimal denominators) still admit the $1/2$-shifted real control $G_{1/2}(s)=e^{(1/2-\gamma)s}\Gamma(1+s)$. We audit three geometric/analytic exclusion mechanisms:

### Criterion 1: Rapid-decay boundary condition (valid analytic separation, equivalent to the original problem)
In $u_r'-u_r=\log x+r$ ($u_r(0^+)=0$), the unique solution $u_r(x)=(r-\gamma)e^x-\log x-r-e^xE_1(x)$ ($0<e^xE_1(x)<1/x$) satisfies $u_r(x)=O(\log x)\iff r=\gamma$. The growth condition itself does not read $\gamma$ numerically. For $r=1/2$, [tensor18.py](../tensor18.py) certifies via Arb that
$$
\gamma-\frac12\in[0.0772156649015\pm 3.29\times 10^{-14}]>0.07721566,
$$
and verifies $u_{1/2}(x)$ against its series to 35 digits at $x=1,2,5$, confirming exponential growth $(1/2-\gamma)e^x$. **Boundary:** Proving exponential growth for *every* $r\in\mathbb Q$ is logically identical to proving $\gamma\notin\mathbb Q$.

### Criterion 2: Refutation of "Borel pole translation" and the true Stirling exponential-type invariant
**Explicit correction:** Earlier discussion hypothesized that multiplying $\Gamma(1+s)$ by $e^{\delta s}$ translates Borel singularities off an arithmetic lattice. Group F correctly refuted this: $e^{\delta s}$ is entire and nonvanishing, so the $s$-poles of $e^{\delta s}\Gamma(1+s)$ remain at $-1,-2,\ldots$, the Borel poles of the Stirling asymptotic remainder remain at $2\pi i\mathbb Z\setminus\{0\}$, and the Borel pole of $W(x)$ remains at $t=-1$.

What $e^{\delta s}$ actually alters is the **Stirling exponential type** (rescaling the Mellin weight $e^{-t}dt$ by $t\mapsto e^{-\delta}t$):
$$
\lim_{s\to+\infty}\frac{\log\bigl(e^{\delta s}\Gamma(1+s)\bigr)-s\log s}{s}=-1+\delta.
$$
Within this one-parameter shifted family, only $\delta=0$ attains the normalized type $-1$. This analytically rejects $G_{1/2}(s)$ ($\delta=1/2-\gamma\ne 0$) as a gauge/normalization mismatch, without yielding arithmetic constraints on $\gamma$.

### Criterion 3: $p$-Adic Dwork Frobenius full rank (purely $\gamma$-free, but conditional on comparison)
By [18A](tensor18.md), for $P(X)=2X-1$, every odd prime $p\ge 3$ has $P(c_p)=2c_p-1\equiv -1\pmod p\in\mathbb Z_p^\times$, and $p=2$ has $P(c_2)\equiv 1\pmod 2$, so $\mathcal O_1(\widetilde{2X-1};F_p)$ has **full rank $2$ at every prime $p\ge 2$**—a purely $p$-adic structural property completely independent of $\gamma$. **Boundary:** As shown by the pure-integer counterexample for $r=1/2$ in [18B Theorem 18B.2](gevrey18.md), without a cross-place comparison theorem binding $F_{\infty,p}$ and $F_p$ to one global object, $p$-adic full rank alone cannot exclude $r=1/2$ (or general algebraic numbers) at $\infty$.
