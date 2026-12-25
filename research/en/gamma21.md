> [中文](../gamma21.md) | English

# Round 21 — Global Arithmetic Rigidity & Relation Lifting

**No irrationality proof for Euler's constant is claimed.** A feeds B, which feeds C. D tests the hypotheses and E is a separate exploration. The intended allocation was 20/35/25/10/10 percent, not a billing measurement.

## 21A. Audit and single-coefficient criterion (proved)

For $B=\sum b_nt^n\in\mathbb Z[[t]]$ put $A_n=\sum_{k<n}k!b_k$ and $S_p=\sum_{k\ge0}k!b_k$ in $\mathbb Z_p$. The solution $g_0-g_0'=B$, $g_0(0)=0$ has coefficients $-A_n/n!$. Since $S_p-A_n\in n!\mathbb Z_p$, $g_0+S_pe^t$ is locally integral. Suppose $Lg_0=0$ for a rational polynomial differential operator with $Le^t=P(t)e^t\ne0$. Applying it gives a series of bounded denominators at $p$. Yet $[t^n]Pe^t=Q(n)/n!$ with $Q$ a nonzero falling-factorial combination. For large $n$, $v_p(Q(n))=O_p(\log n)$ by clearing fixed denominators and bounding its ordinary size. Thus $S_p=0$ for every prime and rational coefficients give global integrality. No convergence assumption is needed here. D-finiteness alone fails for $B=-1$, $g_0=e^t-1$.

**Individual denominators.** $d_n=\operatorname{den}(A_n/n!)$ is already the common denominator through $n$ since $A_n\equiv A_j\bmod j!$ for $j\le n$. More precisely
$$
v_p(d_n)=(v_p(n!)-v_p(S_p))_+,\qquad
\lim_n n^{-1}\log d_n=\sum_{S_p\ne0}\frac{\log p}{p-1}.
$$
Use infinite valuation at zero. For the lower bound first restrict to an arbitrary finite set, apply Legendre's formula, then take the supremum. The upper bound follows termwise from $v_p(n!)\le n/(p-1)$.

Now assume positive radius and D-finiteness of $B$. An annihilator of $B$ composed with $1-D$ annihilates $g_0$. The local integral formula $-e^t\int_0^t e^{-u}B(u)du$ gives exponential coefficient bounds and rationality handles every conjugate. Finite limit above gives the exponential common denominator bound. These are precisely the G-function requirements. By [Fresán–Jossen, Theorem 1.8 and the G-operator criterion](https://arxiv.org/pdf/2012.11005#page=7), its minimal operator is regular singular even at infinity, precluding the exponentially growing solution $e^t$. Clear denominators and apply the preceding argument. This recovers the [20D](holonomic20.md) dichotomy, with the zero function immediate. Regularity concerns the minimal operator, not every left multiple. This is an application of existing theory.

**Repair of the single-pole argument.** For $B=a-b/(1+t)$ with $b\ne0$, integrality would make $g_0$ a G-function. Continuation around $-1$ adds $2\pi i b e\,e^t$ by residues. Both branches solve the same regular singular equation, impossible. Thus the defect sum diverges. For $b=0,a\ne0$, use $S_p=a$. More generally for rational kernels all residues of $e^{-t}B$ must vanish. Conversely cancel the highest polar terms successively by subtracting $(1-D)$ of principal parts. The residues determine the remaining simple poles. Invert on polynomials by summing derivatives. This gives $B=(1-D)h$ with rational $h$ by uniqueness and descent. Then $g_0=h-h(0)e^t$ is integral exactly when $h(0)=0$, using 20D.2 for sufficiency.

## 21B. A restricted lifting test (proved equivalence, conditional implication)

Assume also analytic continuation on the positive ray and subexponential growth. Put $S_\infty=\int_0^\infty e^{-t}B(t)dt$. Clear denominators in a finite rational relation to reduce to one kernel. The positive Borel–Laplace sum of $F_B(z)=\sum k!b_k z^{-k}$ at 1 equals $S_\infty$. The coefficient of $z^{-n}$ in $F_B/(z-1)$ is $A_n$. Thus all finite defects vanish iff $d_n\le K^n$ for infinitely many indices with fixed $K$, iff the inverse-factorial normalized quotient is a G-function. This implies $S_\infty=0$ by moderate growth of $g_0$ at infinity. Conversely, on the residue-free rational class, $S_\infty=h(0)$, proving X there. One ray alone need not control other branches by regularity arguments. Using regularity to supply the missing G-function bound would be circular. Compare [Fischler–Rivoal, Conjectures 2 and 3](https://arxiv.org/pdf/2301.13518#page=5). The sparse test is logically equivalent here.

**Rational differential system (proved).** Under A's analytic, integral and D-finite hypotheses take nonzero $B$ of minimal order $m$, $Y=(B,\ldots,B^{(m-1)})^T$, $Y'=MY$. A further equivalent condition is a rational row $u$ satisfying
$$
u'+uM-u=-e_1^T,\qquad uY\text{ regular at zero with value zero},
$$
where $e_1$ is the first coordinate column. If all defects vanish, A gives a minimal operator $L$ for $g_0$ with $Le^t=Pe^t$, $P\ne0$. Right division gives $L=Q(1-D)+P$, hence $g_0=-QB/P$. Reduce to $uY$ by the minimal equation. Independence over the rational function field gives the row equation. Conversely uniqueness at zero gives $g_0=uY$. Derivatives have integral coefficients. After extracting powers of the variable, successive powers of each integral denominator polynomial's nonzero constant term clear Taylor denominators by coefficient comparison. Pole orders shift indices by fixed amounts. Common denominators thus grow at most exponentially, so A applies. Independence also gives uniqueness with the initial condition. X still needs to infer this rational solution from a real zero.

**A class allowing lifting without prescribing an initial value (proved).** Suppose only that the row equation has a rational solution. Put $h=uY$. A pole on the ray, including zero, is impossible since $h-h'=B$ would have a pole of higher order. Thus $a=h(0)\in\mathbb Q$. At infinity the minimal equation of $B$ is regular singular, so $h$ has moderate growth. Integration gives $S_\infty=a$. Clear a fixed denominator $q$ of $a$. The primitive $q(h-a)$ for $q(B-a)$ has zero initial value and exponential denominator bounds by the same coefficient argument. A yields
$$
S_p(B)=a=S_\infty(B)\quad\text{for every prime},\qquad a\in\mathbb Z
$$
by local integrality. This lifts every rational relation among such kernels. For instance $h=t/\sqrt{1+4t}$, $B=h-h'$ has integral Taylor coefficients by the central binomial expansion and $h/B$ is rational. Adding any integer to both gives a nonzero common value when that integer is nonzero. The remaining case of X concerns **inconsistent rational row equations**. Even for $B=a-b/(1+t)$ with nonzero integer $b$, exclusion of a real zero for all integers $a,b$ would imply irrationality of the Euler–Gompertz constant.

**Rigidity with exceptional primes (proved, consequence of 21A–B).** Under 21B's hypotheses for nonzero $B$, the row equation without prescribed initial value is solvable iff there exists $a\in\mathbb Q$ such that
$$
\sum_{p:S_p(B)\ne a}\frac{\log p}{p-1}<\infty.
$$
Necessity follows above. Conversely write $a=m/q$, $q>0$. The integral kernel $qB-m$ has exactly the indicated exceptional support. By 21A all its defects vanish. Its zero-initial primitive $g$ is a G-function, hence so is $h=(g+m)/q$. Since $h-h'=B$, right division of the minimal operator of $h$ as in 21B gives the row solution. Thus even the exceptional primes agree and $a=S_\infty(B)\in\mathbb Z$. This includes finite exceptions. No real zero alone has been shown to give the hypothesis. Density zero alone does not supply the required summability.

## 21C. Mixed encoding and one-sided obstruction

Set $E(z)=\sum_{k\ge1}(-1)^{k-1}z^k/(k\,k!)$, $F=F_{1/(1+t)}$ and $\Psi_r=e^z(E(z)-r)-F(z)$. The identity $zE'=1-e^{-z}$ and the exponential bound for $\operatorname{lcm}(1,\ldots,n)$ give the E-function conditions. Integrate $\Gamma'(1)$ by parts with a lower cutoff to obtain $E(1)=\gamma+\int_1^\infty e^{-t}dt/t$. Thus $\Psi_r(1)=e(\gamma-r)$ by directional summation. This known mixed representation does not supply a single integral Taylor G-kernel.

**Proved obstruction.** For any bilateral coefficient solution $(z-1)H=\Psi_r$ write $c=[z^0]H-r$. Since $[z^0]\Psi_r=-r-1$, comparison gives
$$
[z^{-n}]H=c-\sum_{k<n}(-1)^k k!.
$$
For algebraic $c$, let $D_n$ be the least positive integer making this coefficient divided by $n!$ an algebraic integer. Then $\log D_n/n\to\infty$. For rational $c$ clear a fixed denominator and apply A to the single pole. Otherwise subtract two distinct conjugates. The nonzero algebraic integer $D_n(c-c')/n!$ gives $D_n\gg n!$ by taking norms.

**Conditional theorem.** It would suffice for rational $r$ that a zero at 1 imply the existence of algebraic $c$ with $D_n\le K^n$ infinitely often. Mixed division would imply this. As its consequent is impossible, this restricted implication is itself equivalent to the desired irrationality. It diagnoses a missing step rather than solving it.

## 21D–E. Controls and obstructions

For $r=\gamma,1/2,\sqrt2,\sqrt[3]2$ the signs are zero, positive, negative, negative by $1/2<\gamma<1$. The negative-side obstruction is identical. Replacing the target by $s$ via $E+s-\gamma$ presupposes arithmetic information on its coefficients. If arbitrary complex constants are allowed, $\delta-F$ with $\delta=S_\infty(1/(1+t))$ vanishes at 1 without satisfying the arithmetic bound. This refutes only unrestricted lifting.

For polynomial $U$, put $h=\sum D^jU$ through its degree and $a=h(0)$. Then
$$U\log t=(1-D)((h-a)\log t)+a\log t+(h-a)/t.$$
The boundary term vanishes. The integral equals $-a\gamma$ plus a rational for rational $U$. Removing the log by this rule also removes the gamma coefficient. The Bernoulli kernel $1/(1-e^{-t})-1/t$ has infinitely many poles, excluding D-finiteness.

**Correction.** The product in 20D §3 at parameter $\gamma$ is $1/\Gamma(z)$, see [DLMF 5.8.2](https://dlmf.nist.gov/5.8#E2). Exponential twists need not preserve Fourier coefficients. A–D do not use that claim. [Tests](../lift21.py) and [output](../lift21.txt) check finite cases only.

## Review status

Open Math OS confirmed completion of A (Kimi), D (Mistral) and E (Inkling). A's concern about the regularity step is addressed by the minimal operator argument. D's exact derivative example is consistent with X. E's Bernoulli candidate fails D-finiteness. B, B2, C, C2 and the two Kimi/DeepSeek reviews lacked confirmed final responses at this checkpoint. No endorsement is inferred. Independent coefficient checking corrected the constant shift in 21C. No priority claim or formal verification.

All six sessions resumed and returned final answers, bringing the total to nine. R1 supported the row criterion and common integer corollary. R2 confirmed the shift and norm argument (take the norm in a common normal closure). B and B2 proposed local bounds on the primitive. Integrality is equivalent to all defects vanishing by 21A, so this alone cannot prove X. If the primitive itself has a regular singular annihilator at infinity, 21A already applies. C and C2 identified the boundary gap but supplied neither a direct kernel nor a counterexample. The exceptional-prime corollary was derived separately after these assignments and was not part of the original review.
