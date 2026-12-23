# m3 audit: ATG/period-orbit, Gross–Koblitz, and Euler gamma

## 1. Identification / literature audit

No standard theorem called the **“ATG period-orbit theorem”** (or Artin–Tate/Gross–Koblitz period-orbit theorem) was found in the searched literature. Three distinct objects are being conflated:

1. **Artin–Tate conjecture/theorem** concerns special values of zeta functions of varieties (especially surfaces) over finite fields and the Tate conjecture; it has no direct formulation for Euler's constant.
2. **Gross–Koblitz formula** (Gross–Koblitz, *Gauss sums and the p-adic Γ-function*, Ann. of Math. 109 (1979), 569–581) is an exact formula for Gauss sums via Morita's p-adic gamma:
   for \(q=p^f\), \(1\le r\le q-1\), with \(r^{(i)}\equiv r p^i\pmod{q-1}\), \(1\le r^{(i)}\le q-1\),
   \[
   \tau_q(r)=-\pi_p^{\,s_p(r)}\prod_{i=0}^{f-1}
      \Gamma_p\!\left(\frac{r^{(i)}}{q-1}\right),
   \qquad \pi_p^{p-1}=-p,
   \]
   up to the usual Gauss-sum character/sign convention; \(s_p(r)\) is the base-\(p\) digit sum. This is a finite-level identity at rational arguments in \((0,1)\), hence in \(\mathbb Z_p\).
3. The **“Period orbit bound”** invoked in the earlier local notes is a statement in an unpublished manuscript on monodromy and algebraic relations among periods. It is not Gross–Koblitz and not an established theorem named ATG. Treating it as applicable to Euler gamma requires hypotheses not verified there (see the gap below).

**Verdict:** the only established arithmetic statement among these is Gross–Koblitz. It does not by itself say anything about \(\gamma\).

## 2. Why Morita gamma does not interpolate \(n!\)

Morita's \(\Gamma_p\) extends
\[
\Gamma_p(n)=(-1)^n\prod_{\substack{1\le j<n\\p\nmid j}}j ,
\]
i.e. the product with multiples of \(p\) deleted, not \(n!\).

In fact \(n!\) has **no** continuous interpolation \(F_p:\mathbb Z_p\to\mathbb Q_p\) for any prime \(p\). If it did, density of \(\mathbb N\subset\mathbb Z_p\) and \((n+1)!=(n+1)n!\) force
\[
F_p(x+1)=(x+1)F_p(x)\quad(x\in\mathbb Z_p).
\]
At \(x=p^k-1\to-1\), taking \(k\to\infty\) gives
\[
F_p(p^k)=(p^k)F_p(p^k-1)\longrightarrow 0,
\]
whereas continuity at \(0\) requires \(F_p(p^k)\to F_p(0)=1\), a contradiction. Thus the \(p\)-adic gamma cancellation cannot make a global rational sequence continuous just by dropping the parity sign.

Likewise \(H_n=\sum_{j=1}^n j^{-1}\) has no continuous \(\mathbb Z_p\)-interpolation for any \(p\): \(v_p(H_{p^k})=-k\) (the unique highest-denominator term is \(1/p^k\)), so \(H_{p^k}\) is unbounded while \(p^k\to0\).

## 3. Consequence for \(\gamma\)

Euler's constant is the archimedean limit
\[
\gamma=\lim_{n\to\infty}\left(H_n-\log n\right)\in\mathbb R,
\]
while Gross–Koblitz lives in finite extensions of \(\mathbb Q_p\) and uses products of \(\Gamma_p\) at denominator \(p^f-1\). No canonical comparison map sends this archimedean limit to those values. Taking logarithmic derivatives of Gross–Koblitz yields \(p\)-adic logarithmic derivatives of \(\Gamma_p\) and \(p\)-adic harmonic sums over \(p\)-adic unit residues, not \(-\Gamma'(1)=\gamma\).

**Concrete gap for a gamma route:** one needs a single global rational sequence whose integer values are from the same diophantine approximation as \(\gamma\) and which satisfies the \(p\)-adic continuity inequality at almost every \(p\). The two natural candidates fail already at \(n=p^k\): \(n!\) by the sign/valuation obstruction above, \(H_n\) by the pole at \(p^k\). Any proposed Gross–Koblitz argument must supply an independent bridge (or a fixed-level limit formula for \(\gamma\)) and at present none is known. This is a genuine gap, not merely a missing estimate.

## 4. Unverified leads

- The unpublished “Period orbit bound” may be internally meaningful in its manuscript, but its compatibility with the archimedean period \(2\pi i\) and the Euler exponential motive was not verifiable from primary published sources; mark as **unverified**.
- Gross–Koblitz is verified from standard secondary descriptions; the exact sign/character convention should be checked against the original Annals paper before quotation in a formal manuscript.
