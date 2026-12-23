# m5 audit: Volkenborn moments, general x, Γ_p limit, and the ratio obstruction

## 1. H_p(k,x): exact formula and a correction (proved)

For integer k ≥ 1 and x ∈ Z_p, Volkenborn moments give
  ∫_{Z_p} (x+t)^k dt = B_k(x).
The non-unit set is x+t ∈ pZ_p, i.e. t ∈ -x+pZ_p. Putting x+t = pz (z ∈ Z_p),
  ∫_{x+t∈pZ_p} (x+t)^k dt = p^{-1}∫_{Z_p}(pz)^k dz = p^{k-1} B_k(0) = p^{k-1}B_k.
Hence
  H_p(k,x) = B_k(x) - p^{k-1} B_k,   **independent of x in the second term**.

The displayed general formula in the proposal,
  H_p(k,x) = B_k(x) - p^{k-1} B_k((x+a_p(x))/p),
is **false for general x** (it is true at x=1 since (1+p-1)/p=1 and, for even k≥2, B_k(1)=B_k).
Counterexample: p=3, k=2, x=4 (a_3(4)=2):
  H_3(2,4) = B_2(4) - 3B_2 = 73/6 - 1/2 = 35/3,
whereas the proposed formula gives B_2(4)-3B_2(2)=73/6-39/6=17/3. So the general identity is wrong by
p^{k-1}[B_k((x+a_p(x))/p)-B_k]. The special case x=1 is correct:
  H_p(k,1) = (1-p^{k-1})B_k(1)  for k a positive multiple of p-1 (k even ≥2 at p=2),
since B_k(1)=B_k for even k≥2. Checked at p=3,k=2: H_3(2,1)= (1-3)(1/6)=-1/3, matching the
direct unit sum.

## 2. Limit (2): sign and factors (proved, modulo Γ_p'(0)=H_p'(0,1))

Let k→0 in Z_p through positive multiples of p-1 (even at p=2). Then v_p(p^{k-1})=k-1→∞,
so 1-p^{k-1}→1. With u_p=1-1/p=H_p(0,1) and a=H_p'(0,1),
  H_p(k,1)=u_p + k a + O(k^2),
  B_k(1)=H_p(k,1)/(1-p^{k-1}) = u_p + k a + O(k^2),
and similarly B_{2k}(1)=u_p+2ka+O(k^2). Therefore
  B_k(1)/B_{2k}(1) = 1 - k a/u_p + O(k^2),
  lim (B_{k_n}(1)/B_{2k_n}(1)-1)/k_n = -H_p'(0,1)/u_p.
Numerically (exact p-adic Riemann sums over units vs. Γ_p(p^m)=(-1)^{p^m}∏_{j<p^m,p∤j}j):
for p=3 and p=5 the difference quotients (Γ_p(p^m)-1)/p^m and the Volkenborn sums for H_p'(0,1)
agree to p-adic precision increasing with m (e.g. p=3: agreement to 3^2,3^4,3^5,3^6 for m=1,2,3,4;
p=5: 5^3,5^4,5^5,5^6). This supports Γ_p'(0)=H_p'(0,1) (Morita Γ_p, not Kubota–Leopoldt L_p).
Thus the sign and the factor 1/u_p in (2) are **consistent**; no extra Euler factor appears, because
1-p^{k-1}→1 rather than contributing a derivative. This identity Γ_p'(0)=H_p'(0,1) is numerically
verified here; a short Mahler-expansion proof is standard.

## 3. Ratio obstruction (item 6): no contradiction, a normalization factor

Volkenborn translation: ∫ f(t+1)dt = ∫ f(t)dt + lim_n (f(p^n)-f(0))/p^n.
For g_s(v)=1_{v∈Z_p^×}⟨v⟩^s one has g_s locally constant 0 near 0, and g_s'(1)=s. Hence
  H_p(s,2) = H_p(s,2-1) + g_s'(1) = H_p(s,1) + s.
(Check at integer k≥2: B_k(2)-B_k(1)=k.) Therefore
  H_p(0,2)=H_p(0,1)=u_p,   R_p(s):=H_p(s,2)/H_p(s,1)=1+s/H_p(s,1),
  R_p(0)=1,   R_p'(0)=1/u_p (not 1).
Over R, H_∞(s,2)-H_∞(s,1)=s as well, so R_∞(0)=1 and R_∞'(0)=1/H_∞(0,1)=1.
Thus there is **no contradiction**: the discrepancy 1 vs. 1/u_p is exactly the normalization
obstruction H_p(0,1)=u_p≠1=H_∞(0,1). It is not a no-go for the p-adic formula; it explains the
1/u_p in item 2. The proposal should state that the p-adic ratio compares to the real ratio only
after multiplying H_p by u_p^{-1}.

## 4. Items 3 and 5 (status)

Γ_p'(0) ∈ Q_p depends on p; γ ∈ R. p-adic convergence gives no real approximation or transfer.
The real identity H_∞'(0,1)=-γ (since H_∞(s,x)=-sζ(1-s,x), H_∞'(0,x)=ψ(x)) is an analytic
analogy, not an arithmetic bridge. I found no primary-source theorem called an "Artin–Tate /
Gross–Koblitz period-orbit theorem" relating Γ_p'(0) to γ; Gross–Koblitz relates Γ_p to Gauss sums,
not to the real Euler constant. This part is reported as unverified literature/conceptual no-go.
