# Gamma09 Ultramath run summary (8 members, 8 minutes)

Swarm `audit`, model `deepseek/deepseek-v4.1-flash`, 8 members, 8-minute limit. Four reports were submitted and accepted by the coordinator; one additional report was written before timeout and is included with a correction. No public posting was made. Temporary input extraction is under `.scratch/gamma08/`.

## Accepted reports

1. **A1 — fixed exponent / variable endpoint** (`A1_m2_fixedL.md`, accepted)
   - Solutions of $f(X)-f(X-1)=X^L$ are exactly $S_L(X)+c$, $c=f(0)$; 08A-style continuity and large-$X$ ratios cannot fix $c$.
   - $R_L=S_L/S_{2L}$ is rational non-polynomial and fails $p$-adic continuity at infinitely many primes (explicit $L=1$ witness $X=(p-1)/2$).
   - For $\lambda\ne0$, $Q_{N,\lambda}$ has super-exponential denominator growth, hence lies outside every fixed-order $\mathbb Q(n)$-difference module and outside 08A's class.
   - Diagonal endpoint asymptotic: $Z_N=-N^{-3}+N^{-N^3-3}(1+O(e^{-N^2}))$.

2. **A7 — all-prime $p$-adic bounds and product formula** (`A7_m4_allprime.md`, accepted)
   - $v_p(B_p/(p-1))\ge1$ for every $p$.
   - $v_p(Z_N-B_p/(p-1))=2m-1$ for $p=2,3$; for $p\ge5$, $v_p(Z_N-B_p/(p-1))\ge2m+1$, where $m=v_p(N)$.
   - If one rational $r$ had to equal simultaneously $\gamma$ in $\mathbb R$ and $\lambda B_p/(p-1)$ in every $\mathbb Q_p$, then $r=0$, contradicting $\gamma\ne0$. Thus the all-prime product-formula route cannot select a rational $\lambda$.

3. **A8 (asymptotic renormalization)** (`A8_m7_asymptotic_renormalization.md`, accepted)
   - Exact real expansion:
     $$A_N=\gamma-\frac{\zeta(2)+1/2}{N}+\frac{\zeta(3)+17/12}{N^2}
     -\frac{\zeta(4)+5/6}{N^3}+\frac{\zeta(5)-3/40}{N^4}+O(N^{-5}).$$
   - The first $\lambda$-sensitive coefficient is $a_3-\lambda$ at $N^{-3}$, with $a_3=-(5/6+\zeta(4))$ transcendental. No rational $\lambda$ cancels it or makes it algebraic.
   - Height minimality uniquely selects $\lambda=0$, which kills all finite-place Morita constants $B_p$; every nonzero $\lambda$ pays denominator height $\ge N^3\log N-O(N^2\log N)$.
   - Varying $L=N^b$ shifts the sensitive order to $N^{-b}$; cases $b=1,2,3$ exclude rational cancellation, $b\ge4$ depends on open odd-zeta irrationalities (e.g. $\zeta(5)$).

4. **A5 — period-orbit theorem audit** (`A5_m5_source_audit.md`, accepted)
   - The OpenAI "Period orbit bound" exists, but its category requires a compatibly presented ordinary system with Betti/de Rham/dyadic data. The verified Euler-gamma construction is Fresán–Jossen's **exponential motive**, which is outside that category.
   - Even granting a rank-2 presentation, one still needs a dyadic monodromy group containing the shear $I+tE_{12}$; this is not supplied by local scale connections.
   - Conditional implication is clearly stated; neither missing hypothesis is proved.

## Additional report and coordinator checks

- **A4 — Mellin/Bernoulli** (`A4_m3_mellin_bernoulli.md`): written before cutoff, not submitted. Useful homogeneity and distribution-relation discussion, but the bounded-measure claim is false; see `coordinator_audit_A4_correction.md`.
- **A8 (complex interpolation)** (`A8_m1_interpolation.md`): m1 ended without submitting, but the file proves factorial-node interpolation is maximally underdetermined (entire canonical product of order 0; kernel $P\cdot\mathcal O(\mathbb C)$), so Carlson/growth normalization cannot select $\lambda$.
- **A2/A6 shears and finite tensors** (`coordinator_shears_tensors.md`): unipotent shear $S(t)=I+tE_{12}$ is conjugated by $D_a=\operatorname{diag}(a,1)$ to $S(at)$; basis-independent finite tensor invariants are independent of $t$. Any normalization of $\lambda$ needs additional structure (fixed vector/covector/arithmetic class).
- **Real/p-adic cross-checks** (`coordinator_check_real_asymptotics.md`, `coordinator_check_padic_valuations.md`): reproduce the $N^{-3}$ expansion and the all-prime valuation bounds; the $p\ge5$ valuation is only a lower bound because higher-order terms can cancel.

## Bottom line

The 8-minute run did **not** produce a canonical lambda-free geometric construction or a proof of $\gamma\notin\mathbb Q$. It did produce:

- several independent no-go statements showing why the obvious normalizations fail (fixed-endpoint rigidity, denominator height, real asymptotics, all-prime product formula, complex interpolation, finite tensors);
- exact real and $p$-adic asymptotics;
- a precise audit showing the period-orbit theorem cannot currently be applied to the Morita/exponential-gamma datum.

The remaining gap is unchanged and sharp: one must construct a **single global compatibly presented arithmetic-geometric object** with a canonical vector/cycle or a proven dyadic shear, whose comparison relation links the archimedean $\gamma$ to the $p$-adic constants $B_p/(p-1)$. None of the present sequences or local limits supplies that object.
