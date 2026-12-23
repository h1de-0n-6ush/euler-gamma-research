# A8 (m1, direction d8): Complex-analytic interpolation in the factorial index — a rigorous no-go for Carlson-type normalization

**Status.** PROVEN (elementary): the factorial subsequence has exponent of convergence 0, its canonical product is entire of order 0, and entire interpolation on it is surjective with kernel `P·O(C)`. CONSEQUENCE (proven): no uniqueness/Carlson theorem, and no natural order/growth class containing `P`, can canonically fix the parameter `λ` in `Q_{N,λ}=A_N+λZ_N`. This is an obstruction for the analytic-interpolation route only; it does not by itself exclude an arithmetic comparison (see gap).

## 1. Sparsity of the nodes `n!`

Let `λ_n=n!`. The exponent of convergence is
`ρ = limsup_{n→∞} log n / log(n!) = limsup log n/(n log n - n) = 0`.
Hence the genus-0 canonical product
`P(z) = ∏_{n≥1} (1 - z/n!)`
converges locally uniformly in C, is entire of order 0, has simple zeros exactly at `n!`, and `P(0)=1`.

Elementary growth bound: for `|z|=r`, splitting at `m!≤2r<(m+1)!`,
`log|P(z)| ≤ Σ_{n≤m} log(2r/n!) + Σ_{n>m} 2r/n!`
`= O((log r)^2/log log r) + O(1) = o(r^ε)` for every `ε>0`.
(Along `x=m!`, the first sum is asymptotic to `(log x)^2/(2 log log x)` and the tail is `O(1)`, so the order is exactly 0, not negative.) Thus `P` is a nonzero entire function of exponential type 0 vanishing on every factorial.

## 2. Interpolation is surjective with an explicit kernel

For any sequence `(c_n)∈C^N`, the standard Weierstrass/Mittag-Leffler interpolation theorem for a sequence with no finite accumulation point gives an entire `f` with `f(n!)=c_n` (proof: disjoint discs around the `n!` and Runge approximation, or Newton series in the basis `∏_{j≤k}(1-z/j!)`). Evaluation at the nodes is therefore a surjection
`ev: O(C) → C^N`, `f ↦ (f(n!))_n`.
Because all zeros of `P` are simple and exhaust the node set, `ker(ev) = P·O(C)`.

## 3. No analytic rigidity for `Q_{N,λ}`

Choose entire interpolants `f_0,f_1` with `f_0(n!)=A_{n!}`, `f_1(n!)=Z_{n!}`. For every `λ∈Q`,
`f_λ = f_0 + λ f_1` satisfies `f_λ(n!)=Q_{n!,λ}`.
By §2, the set of ALL entire interpolants of `Q_{n!,λ}` is exactly
`E_λ = f_0 + λ f_1 + P·O(C)`.
Since `Z_N=(S_L/S_{2L}-1)/L<0` for every `N≥2`, `f_1` is not identically zero (and `f_1(n!)≠0` for all `n≥2`). For `λ≠μ`, `E_λ∩E_μ=∅`, because their difference would interpolate `(λ-μ)Z_{n!}≠0` and could not vanish identically.

Consequences:
1. **Carlson-type rigidity fails.** Carlson's theorem needs a node sequence of finite density (e.g. `Z`) plus an exponential-type bound. Here `ρ=0`; `P` is a nonzero entire function of order 0 (hence exponential type 0) vanishing on all nodes. No bound of the form `|f(z)|≤C_ε exp(|z|^ε)` can force uniqueness.
2. **Growth normalization cannot select λ.** Every growth class closed under multiplication by order-0 entire functions and containing one interpolant contains a whole affine space `f_λ+P·O(C)`. Since `P` has the minimal possible order 0, excluding it requires an ad hoc bound with no input from the definitions of `A_N,Z_N`.
3. **Continuation adds a second infinite-dimensional freedom, not a normalization.** The sequence is only given on `n!`; passing to `N∈C` introduces the free entire function `P·h`, which can be chosen to modify any non-factorial value without changing any `Q_{n!,λ}`. Thus analytic continuation cannot canonically compare the real limit `γ` with the p-adic limits `λB_p/(p-1)`.

## 4. Finite exact checks (illustrating the definitions)

- `N=1`: `A_1=1/2-1/2=0`, `Z_1=(1/1-1)/1=0`: `Q_{1,λ}=0`.
- `N=2`: `A_2=4/135≈0.0296296`; `S_8=257`, `S_16=65537`, `Z_2=(257/65537-1)/8=-8160/65537≈-0.1245098`.
- `N=6`: `A_6≈0.2848240588582154`; `S_216/S_432≈6^{-216}` so `Z_6=-1/216+6^{-216}/216+O(6^{-432})≈-0.0046296296...`. None of these finite exact rationals selects `λ`: `A_N,Z_N` are independent rational sequences (`aA_N+bZ_N=0` for all `N` forces `a=b=0` by taking `N→∞` in R and using `Z_N≠0`).

## 5. Exact scope and gap

PROVEN: analytic continuation in `N=n!` is maximally underdetermined; no uniqueness theorem based on sparsity/growth can remove `λ`. The obstruction is structural (`ρ=0`, kernel `P·O(C)`), not numeric.
NOT PROVEN / NEXT STEP: this does not prove that no *arithmetic* construction can fix `λ`. To force `λ`, one needs a condition whose solution space on `C` is finite-dimensional (e.g. a functional equation `Lf=0` with finite-dimensional kernel) or a genuine arithmetic comparison between the real limit `γ` and the p-adic limits `λB_p/(p-1)`. Any such condition must exclude the entire ideal `P·O(C)` by an argument not available from the factorial–subsequence structure alone.
