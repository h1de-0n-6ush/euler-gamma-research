# Third independent audit: jets09.md / transfer09.md

Swarm `audit` hit its deadline before any member submitted a report or wrote a file; this is the coordinator's direct audit. Only this file was written.

## Verdict

The main formulas in jets09 §§2–3 and transfer09 §§2–3 check out, including the p=2 case and the Fourier normalization. I found no counterexample to the zero-sum comparison theorem. There are repairable proof-detail gaps (below), §4 of transfer09 is only conditional on unverified preprints, and the restriction `sum c_a = 0` cannot be removed unconditionally.

## Checked and correct

- **jets09 §1.** `S'_k(X)=B_k(X+1)` is correct. The displayed difference and distribution equations characterize `B_k(x)` (not `S_k(x)`): `B_k(x+1)-B_k(x)=k x^{k-1}` and `sum_{j=0}^{d-1}B_k((x+j)/d)=d^{1-k}B_k(x)`. The difference of two solutions is a constant, and the distribution equation kills it.
- **jets09 §2.** `F_infty(s,x)=-s zeta(1-s,x)` gives `F_infty(0,x)=1`, `partial_s F_infty(0,x)=psi(x)`, and `F_infty(k,x)=B_k(x)`. For p=2, killing roots of unity puts the unit logarithm in `4 Z_2`, so `exp_2(s log_2 u)` converges. The Volkenborn moments are `B_j(0)` and have average valuation at least `-1`. The formula `F_p(k,x)=B_k(x)-p^{k-1}B_k((x+a)/p)` is correct under `p-1|k` (p odd) or `2|k` (p=2). Also `D_p(1)=Gamma_p'(0)` follows from `Gamma_p(p^h)` near 0.
- **jets09 §3.** The distribution factor is `d exp_p(-s log_p d)` (real version `d^{1-s}`), and the translation formula has the stated unit/nonunit split. For a difference `s f+s^2 g`, the equations give `Tf=f`, `Tg=g-ell f`. Continuity+periodicity makes `f,g` constant on `Z_p`, so `f=0`; on the real side `T^a` is a Riemann average and the same conclusion follows. Only `D` is unique; the `s^2` coefficient `E` may shift by a constant.
- **jets09 §4.** The signs are consistent: `R_infty(0)=gamma`, `R_p(0)=-Gamma_p'(0)/u_p=B_p/(p-1)`. Along `k=(n!)^3`, the comparison is p-adic; the missing estimate is `v_p(r_k-R_p(k)) >= k-1-v_p(k) -> infinity`. The `N=4, lambda=1` statement invokes 08C/08D, which are not in this repository, so it is not independently checkable here.
- **transfer09 §2.** Both (1) and (2) follow by the stated block/Fourier summation. The key limit is correct: with `z=xi^b != 1`, `G(z)=(1/p)log_p(1-z^p)-log_p(1-z)`. In `G(X)=p^{-1}log(1+pA(X)/(1-X)^p)`, the `j`-th term has valuation at least `j-1-v_p(j)`, justifying finite truncation mod `p^h`. Coefficient periodicity mod `p^h` gives the finite periodic sum; `1-z` and `1-z^T` are p-adic units because `p∤q`. This works at p=2 too. The zero-frequency term is `-u_p log_p q+D_p(1)`, matching (2).
- **transfer09 §3.** For `p∤q`, all `q` and `1-xi^b` are p-adic units. The p-adic logarithm is injective on the Q-space `V` modulo roots of unity, and Baker–Brumer upgrades this to algebraic coefficients. `T_p=(1-p^{-1}sigma_p)/(1-p^{-1})` is invertible and fixes `[q]`. Consequently, for `sum c_a=0`, local vanishing is equivalent to `sum c_a W_a=0`. Complex vanishing implies the same formal relation; conversely a local relation leaves only a branch term in `Qbar*pi`. Under `c_a=c_{q-a}`, pairing `b` with `q-b` gives `C_{q-b}=C_b`, and the arguments of `1-xi^b` and `1-xi^{-b}` cancel, so the reverse implication is strict. The q=3 example is correct: `Y_infty(1)-Y_infty(2)=pi/sqrt(3)` while the p-adic difference vanishes for every `p!=3`.

## Gaps / cautions (not counterexamples)

1. **Volkenborn convergence in jets09 §2 is under-proved as written.** The sentence saying each lift agrees with `p` times the previous sum modulo `p^{h-1}` does not by itself show that averages converge (division by `p^h` only gives valuation `>= -1`). One needs the stronger Taylor bound on local analytic discs, e.g. `v_p(S_h-pS_{h-1}) >= h+` (in fact `2h-O(1)` for the linear Taylor term), which follows from the stated local expansions and repairs the proof.
2. **Notation in jets09 §1.** `P_k` must be identified with `B_k`; `S_k` itself satisfies `S_k(x+1)-S_k(x)=(x+1)^k`, not `k x^{k-1}`. As written this could be misread.
3. **p-adic vs real in jets09 §4.** `"r_k` and `R_p(k)` tend to zero"` can only mean p-adically after embedding the rational `r_k`; the text should say so and include the `-v_p(k)` in the bound.
4. **External inputs.** Baker/Baker–Brumer are used as standard black boxes with the right unit hypotheses. The two Schanuel preprints in transfer09 §4 were not checked and cannot be treated as proved; §4 is a conditional proposal only.
5. **transfer09 §3 wording.** The injectivity statements should explicitly choose a Q-basis of `V` modulo roots of unity; with that convention they are valid.

## Removing `sum c_a = 0`?

No unconditional extension is available. Let `S=sum c_a` and `C=sum c_a W_a`. The identities above give

`sum c_a Y_infty(a) = S*gamma - L_infty(C)`,
`sum c_a Y_p(a) = S*Y_p(q) - log_p(T_p C)`.

Thus a complex relation with `S != 0` forces

`gamma in Qbar-span{log(alpha): alpha in Qbar^×, pi}`.

No known theorem rules this out: Baker's theorem says a nonzero element of that span is transcendental, so such a relation would force `gamma` to be transcendental, which is not contradicted by assuming only that `gamma` is irrational. (If `gamma` were algebraic and nonzero, Baker would exclude it.) On the p-adic side a local relation with `S != 0` would similarly put `B_p/(p-1)` into the span of p-adic logarithms of algebraic units. Both are open arithmetic statements. The distribution identity gives the check `sum_{a=1}^q Y_v(a)-qY_v(q)=q log_v q` (real and p-adic), but its coefficient sum is zero, so it does not extend the theorem.

To go beyond `S=0` one would have to adjoin `gamma` (and `B_p`) as new formal periods and prove their linear independence from algebraic logarithms/pi. This is a new proposal, not a consequence of §4: Schanuel-type hypotheses concern logarithms/exponentials of algebraic numbers and do not cover Euler's constant.
