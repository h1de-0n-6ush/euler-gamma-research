> [中文](../stokes17.md) | English

# 17D: Irregular-Singularity Obstructions for the Euler Exponential Motive, Transcendence of $\{\gamma,\delta\}$, and Arithmetic Gevrey Boundaries

To ground our arithmetic-geometric line (Mainline II), this note gives a self-contained verification of Rivoal (2012) on the transcendence of at least one of $\gamma$ and the Euler–Gompertz constant $\delta=eE_1(1)$, and sharpens the irregular-singularity / arithmetic Gevrey gap left by [05C](../orbit05.md) and [14G](../layers14.md).

## 1. Self-Contained Verification of Rivoal (2012), Theorem 1

Recall from [05C §7](../orbit05.md) that
$$
\operatorname{Ein}(z)=\sum_{k=1}^\infty\frac{(-1)^{k-1}z^k}{k\cdot k!},\qquad
E_1(x)=\int_x^\infty\frac{e^{-t}}t\,dt\quad(x>0),\qquad
\delta=eE_1(1),
$$
satisfying $\operatorname{Ein}(x)=\gamma+\log x+E_1(x)$ for all $x>0$, and at $x=1$,
$$
\operatorname{Ein}(1)=\gamma+E_1(1)=\gamma+\delta e^{-1}.
$$

**Proposition (Rivoal 2012, Theorem 1).** At least one of $\gamma$ and $\delta=eE_1(1)$ is transcendental.

**Proof.** The three functions $1, e^{-z}, \operatorname{Ein}(z)$ are $E$-functions satisfying the first-order rational differential system
$$
\frac{d}{dz}\begin{pmatrix}1\\ e^{-z}\\ \operatorname{Ein}(z)\end{pmatrix}
=\begin{pmatrix}0&0&0\\0&-1&0\\1/z&-1/z&0\end{pmatrix}
\begin{pmatrix}1\\ e^{-z}\\ \operatorname{Ein}(z)\end{pmatrix}.
$$
They are **linearly independent over $\mathbb C(z)$** (no full differential Galois group computation is needed): if $A(z)+B(z)e^{-z}+C(z)\operatorname{Ein}(z)=0$ with $A,B,C\in\mathbb C(z)$, then along $x\to+\infty$, $E_1(x)=O(e^{-x}/x)$ gives $A(x)+C(x)(\gamma+\log x)+O(x^{O(1)}e^{-x})=0$. Since logarithmic growth cannot be cancelled by a rational function, $C\equiv0$; then $A(x)+B(x)e^{-x}=0$ forces $A\equiv B\equiv0$.

Because $z=1$ is a nonzero ordinary point of the system, the Siegel–Shidlovskii theorem (specifically its linear-independence form, Shidlovskii 1959 / Beukers 2006) implies that $1, e^{-1}, \operatorname{Ein}(1)$ are $\overline{\mathbb Q}$-linearly independent. If both $\gamma$ and $\delta$ were algebraic, then $\operatorname{Ein}(1)-\delta e^{-1}-\gamma\cdot1=0$ would be a nontrivial $\overline{\mathbb Q}$-linear relation, a contradiction. $\square$

**Logical Boundary:** If $\gamma\in\overline{\mathbb Q}$, both $E_1(1)$ and $\delta$ must be transcendental; proving transcendence of $\delta$ alone implies nothing about $\gamma$.

## 2. Arithmetic Gevrey-1 Divergence and the Irregular Comparison Gap

In [05C §6](../orbit05.md), the minimal ODE retaining the rapid-decay boundary condition is $u_r'-u_r=\log x+r$ ($u_r(0^+)=0$), whose unique solution is $u_r(x)=(r-\gamma)e^x-\log x-r-e^xE_1(x)$. Three distinct barriers prevent existing $E$-/$G$-function theorems from excluding $r=\gamma\in\mathbb Q$:

1. **Arithmetic Gevrey-1 divergence:** Setting $w=1/z$ at the irregular singularity $z=\infty$,
$$
e^zE_1(z)\sim\sum_{n=0}^\infty(-1)^n n!\,w^{n+1}
$$
is a divergent arithmetic Gevrey-1 series (neither a convergent $G$-function nor an $E$-function expanded at a finite point); its archimedean value is defined only via sectorial Borel–Laplace summation.
2. **Absence of an established $p$-adic–archimedean comparison:** Although $n!\to0$ $p$-adically makes the formal series converge on the disc $|w|_p<1$, in current theory there is no established canonical Frobenius comparison isomorphism linking that $p$-adic sum to the archimedean Borel–Laplace sum, nor a proven Frobenius-compatible arithmetic object housing both archimedean $\gamma$ and Morita's $\Gamma_p'(0)$.
3. **Pure Stokes jumps do not determine $\gamma$:** Analytic continuation around $0$ sends $\log x\mapsto\log x+2\pi i$ and $E_1(x)\mapsto E_1(x)-2\pi i$, giving the jump $u_r\mapsto u_r+2\pi i(e^x-1)$ completely independent of $r$. Thus pure Stokes jump data do not fix the constant normalization containing $\gamma$.

Consequently, the missing ingredient is not a routine technical lemma within $E$-operator theory, but a **period relation-lifting theorem** for irregular exponential motives:

> **Exact Gap (Relation Lifting & Exponential Period Conjecture).** For Fresán–Jossen's non-split Euler exponential motive $E_\gamma$, if every $\overline{\mathbb Q}$-linear relation among the entries of its numerical period matrix lifts to a motivic/de Rham structural relation (the relevant case of the Exponential Period Conjecture), then $\gamma=r\in\overline{\mathbb Q}$ would lift $\gamma-r=0$ to a splitting section of $E_\gamma$, contradicting non-splitting and proving $\gamma$ transcendental.

Note that this deduction uses only **relation lifting plus non-splitting**; constructing a Stokes-compatible $p$-adic Frobenius comparison that actually implies relation lifting remains a major open program rather than an independently checkable lemma.
