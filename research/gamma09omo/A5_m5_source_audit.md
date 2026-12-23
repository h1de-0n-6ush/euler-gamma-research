# A5 (m5) — Applicability audit of the OpenAI "Period orbit bound" and the Euler–Mascheroni exponential motive

Direction d7. Scope: source audit and exact hypothesis check; no new obstruction framework.

## 0. Verdict

**VERIFIED (sources):** the OpenAI preprint exists and contains the quoted theorem; Fresán–Jossen §12.8 contains the Euler–Mascheroni exponential motive and its conditional transcendence statements.

**PROVEN (logical audit):** the OpenAI "Period orbit bound" does **not** apply to the datum $(A_N,Z_N)$ or to the family $Q_{N,\lambda}=A_N+\lambda Z_N$ as it stands. The first missing hypothesis is categorical: the theorem is for compatibly presented systems built from Tate objects and cohomology of smooth quasi-projective varieties/divisor pairs, with compatible Betti, algebraic de Rham and arithmetic $2$-adic data. The Euler–Mascheroni object of Fresán–Jossen is an **exponential motive** (rapid-decay cohomology / irregular connection), not an ordinary motive, and moreover the theorem is about a single fixed comparison matrix, not an $N$-indexed sequence of rationals with separate real and $p$-adic limits.

**CONDITIONAL (exact implication):** if an object $U$ in the preprint's category existed whose comparison matrix encoded the Euler–Mascheroni extension and whose connected dyadic monodromy group $G$ contained the shear $I+tE_{12}$, then the period-orbit bound would rule out every rational relation $\gamma=r$, hence would prove $\gamma$ transcendental. Both hypotheses are unproved; the second is not supplied by the scale-connection computation of orbit05 §2.

## 1. Sources checked

1. OpenAI, *Monodromy and algebraic relations among periods*, OpenAI Math Release preprint, GitHub `openai/math`, path `preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex` (title page date December 9, 2026). The raw LaTeX (518,193 bytes) was fetched and searched. It contains **zero** occurrences of "exponential motive", "rapid decay", "irregular connection", "Euler–Mascheroni", or "Morita". Theorem `thm:period-orbit` (title "Period orbit bound") is present in the section "Mean orders of vanishing and period relations"; the category "compatibly presented system" is defined in Section `sec:M1`, "Systems and compatible maps" (`build/main.tex`, lines 3366–3390 of the fetched source).

2. J. Fresán and P. Jossen, *Exponential motives*, book manuscript, §12.8 "The Euler–Mascheroni constant", pp. 277–284 (PDF `expmot.pdf`, verified locally; pp. 283–284 give Prop. 12.8.7, Cor. 12.8.8, Cor. 12.8.12). The period table on p. 282 contains $\gamma$, $E_1(1)$, $e^{-1}$, and $2\pi i$.

3. `orbit05.md` and `bridge08.md` in `.scratch/gamma08/`. Their summary of the preprint theorem is accurate; their caveat that the $2\times2$ matrix is only numerical is also accurate and decisive.

## 2. Exact hypotheses of the Period orbit bound

**Theorem (Period orbit bound, `thm:period-orbit`).** Let $U$ be a compatibly presented system at a number field point, with Betti-to-de Rham comparison $c_U$. In the Betti marking the identity component of the Zariski closure of the dyadic Galois image is defined over $\mathbb Q$. Write $G$ for this rational group. Every polynomial over $\overline{\mathbb Q}$ vanishing at $c_U^{-1}$ vanishes on $G(\mathbb C)c_U^{-1}$; in particular
\[
 \operatorname{trdeg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(c_U)\ \ge\ \dim G .
\]

**What "compatibly presented system" means (Section `sec:M1`, verbatim content).** Start with Tate objects and the cohomology of smooth quasi-projective varieties or pairs $(Z,D)$ with $D$ a smooth divisor. Take rational Betti cohomology with its mixed Hodge structures, algebraic de Rham cohomology with filtration and connection, and arithmetic $\mathbb Q_2$-local systems, with comparison maps horizontal/filtered and compatible at $2$. A compatibly presented system is a **subquotient of a finite sum of tensor products** of these systems, with a presentation in all three realizations; defining subobjects must be rational subvariations of mixed Hodge structure with horizontal algebraic de Rham subbundles and corresponding arithmetic dyadic subsystems. Compatible maps consist of a rational map of variations and corresponding horizontal algebraic and arithmetic maps on a common spread.

Consequences used in the audit:
- The theorem's input is **one fixed system** $U$ (with fixed weights/Hodge indices), not a sequence $U_N$ or a limit of matrices.
- Every period entry of $c_U$ is a period of an ordinary smooth quasi-projective variety/pair (and Tate factors $2\pi i$), by construction of the category.
- The output is an assertion about algebraic relations among the complex entries of $c_U$; it has no $p$-adic local limits for varying $p$, no $\lambda$, and no $n!$.

## 3. Exact facts for the Euler–Mascheroni object

Fresán–Jossen construct an exponential motive $M(\gamma)$ as a quotient of $H^2(X,Y,f)$ for $X=\mathbb A^2$, $Y=\{xy(x-1)(y-1)=0\}$, $f=xy$, using **rapid-decay cohomology**. They prove:

- **Prop. 12.8.7.** $0\to\mathbb Q(0)\to M(\gamma)\to\mathbb Q(-1)\to 0$ is a non-split short exact sequence **of exponential motives**, and $\operatorname{Hom}(M(\gamma),\mathbb Q(0))=0$.
- **Cor. 12.8.8.** The motivic fundamental group of $M(\gamma)$ (in the exponential category) is $\{ \begin{smallmatrix}1&b\\0&a\end{smallmatrix}: a\in\mathbb G_m,\ b\in\mathbb G_a\}$ (up to the printed basis convention); hence the **exponential period conjecture** implies that $\gamma$ and $2\pi i$ are algebraically independent.
- **Cor. 12.8.12.** The exponential period conjecture implies that $\gamma$ is transcendental over the field of usual periods.

The book explicitly separates exponential periods from periods of usual motives; its introduction describes $\gamma$ as an exponential period among numbers "not expected to be periods of usual motives". The object $M(\gamma)$ is not a cohomology group of a smooth quasi-projective algebraic variety with its ordinary algebraic de Rham/Gauss–Manin structure: the exponential twist $e^{-f}$ and rapid-decay growth condition are essential to its construction.

## 4. Hypothesis-by-hypothesis applicability table

| # | Hypothesis needed by `thm:period-orbit` | Status for the $\gamma$ / $Q_{N,\lambda}$ datum | Reason |
|---|---|---|---|
| H0 | A compatibly presented system $U$ in the category generated by Tate objects and $H^*$ of smooth quasi-projective varieties/pairs | **FAILS / UNVERIFIED** | $M(\gamma)$ is an exponential motive (rapid decay, irregular connection), not an object of this category; no embedding of exponential motives into that category is proved. $\gamma$ is not known to be a period of an ordinary motive. |
| H1 | A single comparison matrix $c_U$ in rational Betti and algebraic de Rham bases | **FAILS** | $A_N,Z_N$ are an $N$-indexed sequence of rationals; the limits $\gamma$ and $B_p/(p-1)$ are taken in different completions. No single $U$, no finite-dimensional de Rham cohomology, and no $c_U$ is supplied. The $2\times2$ matrix $C=\begin{pmatrix}1&\gamma\\0&2\pi i\end{pmatrix}$ is only a numerical matrix. |
| H2 | Compatible Betti, de Rham and arithmetic $2$-adic maps on a common spread | **FAILS / UNVERIFIED** | For $M(\gamma)$ as an exponential motive there is no presentation in the ordinary category. Even in the exponential setting, orbit05 §2 shows the scale connection $\nabla_{\partial_a}=\partial_a+N/a$ has curvature $-a^{-p}N$ in characteristic $p$ for every constant $c$; it does not supply a $2$-adic Galois image or distinguish $c=0$ from $c=\gamma$. |
| H3 | $G$ = identity component of Zariski closure of the dyadic Galois image, defined over $\mathbb Q$ | **UNVERIFIED for the needed object** | Fresán–Jossen compute a **motivic** fundamental group in the exponential Tannakian category; this is not identified with the dyadic Galois image of a compatibly presented ordinary system from `sec:M1`, nor shown to act on a common complex comparison matrix. |
| H4 | $G(\mathbb C)$ contains a nontrivial unipotent shear $I+tE_{12}$ in the direction of the extension | **UNPROVED / INDEPENDENT** | A $G_a$ in the exponential motivic group (Cor. 12.8.8) does not imply a $2$-adic Galois shear in the ordinary category. Conversely, if $G=1$ the orbit bound is vacuous for $\gamma$: even a genuine matrix $C$ would give no contradiction to $\gamma\in\mathbb Q$. |
| H5 | Fixed finite-dimensional $U$ with uniform weights/Hodge indices | **FAILS for the limit** | `thm:period-orbit` has no uniformity in $N$ and no passage to limits of varying comparison matrices. Even if each truncation $Q_{N,\lambda}$ were realized by some rank-$2$ object $U_N$, the theorem bounds each fixed $U_N$ only; $G_N$ and the presentation may vary with $N$. |

## 5. Exact conditional statement (what the theorem *would* give)

**Proposition (PROVEN conditional implication).** Suppose there exists a compatibly presented system $U$ in the sense of Section `sec:M1` whose Betti-to-de Rham comparison matrix $c_U$ has, in suitable bases, the form
\[
 c_U=\begin{pmatrix}1&\gamma\\0&2\pi i\end{pmatrix}
\]
(up to multiplication by a matrix in $\mathrm{GL}_2(\overline{\mathbb Q})$ and inversion/transpose depending on convention), and suppose the connected dyadic monodromy group $G_U$ contains the one-parameter subgroup $t\mapsto I+tE_{12}$. Then $\gamma\notin\overline{\mathbb Q}$, and in particular no rational $r$ satisfies the putative period-orbit relation $e\,c_Uv_r=0$ with $v_r=(-r,1)^T$.

**Proof.** Assume $\gamma=r\in\overline{\mathbb Q}$. Let $e=(1,0)$ and $N_0=E_{12}$, so $(I+tN_0)c_Uv_r=\gamma-r+2\pi i\,t$. The equation $e\,c_Uv_r=0$ is a $\overline{\mathbb Q}$-linear relation among entries of $c_U$ (equivalently, of $c_U^{-1}$ after multiplying by the algebraic matrix $c_U$). The Period orbit bound propagates it: $e\,g\,c_Uv_r=0$ for every $g\in G_U(\mathbb C)$. Taking $g=I+tN_0$ gives $2\pi i\,t=0$ for every $t\in\mathbb C$, impossible since $2\pi i\ne0$. $\square$

**Remark.** The proposition isolates the whole obstruction: it says nothing unless both the ordinary compatible presentation (H0–H2) and the shear in the dyadic Galois image (H4) are proved. These are exactly the two gaps flagged in orbit05 §4; verifying the preprint does not close either gap.

## 6. Where the argument stops / next step

1. **First false hypothesis:** H0. The only verified construction containing $\gamma$ as a period is Fresán–Jossen's **exponential** motive $M(\gamma)$, and the OpenAI preprint's category does not include exponential motives. No theorem is currently available that upgrades $M(\gamma)$ to an ordinary compatible presentation; Cor. 12.8.12 in fact states a conditional transcendence of $\gamma$ over usual periods, the opposite direction.
2. **Second independent gap:** H4. Even granting H0–H3, one must prove that the dyadic Galois image (not merely the exponential motivic Galois group) contains a shear $I+tE_{12}$ acting on the relevant two-dimensional quotient. orbit05 §2 proves that the scale connection's characteristic-$p$ curvature is identical for all values of the integration constant, so it cannot produce this shear.
3. **Third gap (specific to $\lambda$):** the preprint theorem concerns algebraic relations among complex periods of one fixed system. It says nothing about the all-prime limits $\lambda B_p/(p-1)$ of $Z_N$ or about selecting a rational $\lambda$. Any argument that fixes $\lambda$ must construct a global compatible object whose $2$-adic realization sees the Morita constant; none is supplied by `thm:period-orbit`.

## 7. Status labels

- **PROVEN (source verification):** existence and exact statement of `thm:period-orbit`; exact definition of "compatibly presented system"; absence of exponential motives from the preprint; Fresán–Jossen Prop. 12.8.7, Cor. 12.8.8, Cor. 12.8.12.
- **PROVEN (audit):** the hypothesis table and the conditional Proposition of §5.
- **UNVERIFIED / OPEN:** any ordinary compatible presentation containing $\gamma$; any identification of the dyadic Galois image with a group containing $I+tE_{12}$; applicability of the preprint theorem to the sequence $Q_{N,\lambda}$.
- **CONJECTURAL (Fresán–Jossen):** algebraic independence of $\gamma$ and $2\pi i$ and transcendence of $\gamma$ over usual periods, conditional on the exponential period conjecture.

No claim of irrationality or transcendence of $\gamma$ is proved here.
