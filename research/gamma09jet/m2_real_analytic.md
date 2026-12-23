# m2 audit — the real-analytic side: H∞(s,x) = −s ζ(1−s,x)

## Verdict

All real-analytic identities displayed in the proposal are **correct**, including every sign:
for every x > 0,
- H∞(s,x) := −s ζ(1−s,x) extends to an **entire** function of s ∈ C;
- H∞(0,x) = 1;
- H∞′(0,x) = ψ(x) = Γ′(x)/Γ(x) (the digamma function), with no minus sign;
- at x = 1, H∞′(0,1) = ψ(1) = −γ, hence the claimed H∞′(0,1) = −γ is correct;
- for every integer n ≥ 1, H∞(n,x) = B_n(x) (Bernoulli polynomial, B_1(x)=x−1/2).

No analytic-continuation ambiguity occurs at s = 0. The only qualification is that
H∞(0,x)=1 is the continuous extension of −sζ(1−s,x) across the simple pole of ζ(w,x) at w=1;
it is not obtained by substituting s=0 into the product literally. Also H∞(0,x)=B_0(x)=1,
while for n=0 the formula −nζ(1−n,x) is the indeterminate 0·ζ(1,x) and must be read as the limit.

## Proof (self-contained derivation)

Let ψ(x) = Γ′(x)/Γ(x). The standard Laurent expansion of the Hurwitz zeta function at its
only pole w=1 is
  ζ(w,x) = 1/(w−1) − ψ(x) + O(w−1),     w → 1.                    (1)
Equivalently, ζ(w,x) − 1/(w−1) → −ψ(x). (Check at x=1: ζ(w)=1/(w−1)+γ+O(w−1)
and −ψ(1)=γ.) Putting w=1−s in (1) gives, as s → 0,
  ζ(1−s,x) = −1/s − ψ(x) + O(s).
Hence
  H∞(s,x) = −s ζ(1−s,x) = 1 + s ψ(x) + O(s²).                   (2)
Thus H∞(0,x)=1 and H∞′(0,x)=ψ(x). Since ψ(1)=−γ (Euler–Mascheroni constant),
  H∞′(0,1) = −γ.                                                 (3)
The sign in (3) is therefore correct and opposite to any claim H∞′(0,1)=+γ.

Entirety in s: ζ(w,x) is meromorphic in w with a single simple pole at w=1 and no other
singularities (for fixed x>0). Under w=1−s this becomes a single simple pole at s=0;
multiplication by −s removes it, so H∞(s,x) is entire in s. In particular no regularity or
analyticity hypothesis at s=0 is missing.

Moments: for every integer n ≥ 1, ζ(1−n,x) = −B_n(x)/n (standard; B_1(x)=x−1/2,
B_n(x+1)−B_n(x)=n x^{n−1}). Therefore
  H∞(n,x) = −n ζ(1−n,x) = B_n(x),   n ≥ 1.                      (4)
At n=1 this is −ζ(0,x)=−(−B_1(x))=B_1(x)=x−1/2, and H∞(1,1)=B_1(1)=+1/2.
(Equation (2) is a Taylor expansion at s=0; it is not used at s=1.)

Consistency with translation: from ζ(w,x+1)−ζ(w,x)=−x^{−w},
  H∞(s,x+1)−H∞(s,x) = s x^{s−1}.
Differentiating at s=0 gives ψ(x+1)−ψ(x)=1/x, the correct digamma recurrence. This
also confirms signs.

## Numerical verification (mpmath, 40 decimal digits)

Using mpmath.diff on H(s,x)=−s ζ(1−s,x) at s=0:
- x=0.3: H′(0,x) = −3.502524222200132989, ψ(0.3) = −3.502524222200132989 (agreement 1e−41);
- x=1.0: H′(0,1) = −0.57721566490153286061 = −γ (agreement 1e−42);
- x=2.0: H′(0,2) = +0.42278433509846713939 = ψ(2)=1−γ (agreement 1e−42);
- x=3.7: H′(0,3.7) = 1.1671535393615113859 = ψ(3.7) (agreement 1e−42).
Moments n=1,…,6 at x=1.3 agree with sympy.bernoulli(n,x) to 1e−40:
  H∞(1,x)=0.8, H∞(2,x)=0.556666…, H∞(3,x)=0.312, H∞(4,x)=0.118766…,
  H∞(5,x)=0.01768, H∞(6,x)=0.00707852380952….

## Status of claim (3): is there an arithmetic transfer to γ?

Proved (real side): the identity γ = −H∞′(0,1) = −d/ds[−sζ(1−s,x)]_{s=0,x=1}
is an exact theorem of complex analysis. It is a definition/representation of γ on the
real/archimedean side.

Not proved / not implied: nothing in this real identity produces a relation between
Γ_p′(0) (a p-adic number in Q_p) and γ (a real number). The two objects live in different
topological fields; there is no canonical comparison map Q_p → R. A genuine bridge would
require an arithmetic comparison theorem (a period isomorphism, p-adic L-function
special-value formula, or an explicit p-adic limit equalling a rational expression in γ
under a fixed embedding). None is exhibited in the proposal.

For orientation only (finite-moment analogy, not a function identity): for positive integers
k divisible by p−1 one has H∞(k,1)=B_k(1) and H_p(k,1)=(1−p^{k−1})B_k(1)
= (1−p^{k−1})H∞(k,1). As k→0 in Z_p, 1−p^{k−1}→1−p^{−1}=u_p, matching H_p(0,1)=u_p
while H∞(0,1)=1. The factor u_p is thus a p-adic normalized-measure factor (the p-adic
first derivative is normalized by Volkenborn measure of Z_p^×), not a contradiction with
H∞(0,1)=1 and not a transfer of γ. The real and p-adic H-functions agree only in the
sense of interpolating Bernoulli moments with different normalizations; the limit
Γ_p′(0) is a p-adic analogue of ψ(1)=−γ, not an arithmetic proof of any relation to γ.

## Claims in the proposal affected by this audit
- H∞(0,x)=1, H∞′(0,x)=ψ(x), H∞′(0,1)=−γ: **proved correct** (all signs checked).
- H∞(n,x)=B_n(x) for n≥1: **proved correct**.
- “Real analytic continuation at s=0 recovers γ”: **true as the archimedean identity
  H∞′(0,1)=−γ**, but this is analytic representation, not a p-adic arithmetic transfer.
  Any reading of it as proving a relation between Γ_p′(0) and γ is **conjectural/unjustified**.
