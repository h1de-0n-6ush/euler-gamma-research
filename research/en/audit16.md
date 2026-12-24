> [中文](../audit16.md) | English

# 16E: Audit Discrepancies, Refuted Counterexamples, and Verification Boundaries

In Round 16 we ran **12 direct parallel sessions** on the Open Math OS Platform using **Kimi K3.1 Pro** (Groups A–H for parallel research, Groups I–L for independent adversarial audits of the completed drafts 16A–16D). All 12/12 returned model-call records, complete reports, and `turn_complete` events. One additional 8-member Ultramath swarm session (Group U) investigating the high-index ($j_0\asymp N$) integer positive-kernel regime was stopped cleanly via `chat_stop` (`stop_ultramath=true`) at the 20-minute budget and is not counted as completed.

Every claim below was checked algebraically and computationally by hand and locally; platform votes are never treated as proofs.

## 1. Audit of 16A (Positive Binet Kernels & Log-Free Lattice)

* **Refutation of Group A's invalid counterexample.** Group A claimed that $N=3$, $P_M(z)=(1-Mz)^2$ with $M\equiv29\pmod{60}$ makes all $c_j\in\mathbb Z$ and $I(c^{(M)})=O(M^{-3})\to0$, purportedly disproving our $j_0=1$ bound. Independent verification found two fatal errors:
  1. At $M=29$, $c_1=30^2/24=75/2\notin\mathbb Z$ and $c_2=-117^2/15=-4563/5\notin\mathbb Z$; the true integrality congruence is $M\equiv11\pmod{60}$.
  2. Group A misestimated the $[1/M,\infty)$ tail integral as $O(e^{-\pi/M})$, whereas $\int_{1/M}^\infty\frac{2t^5\,dt}{(e^{2\pi t}-1)(t^2+1)(t^2+4)(t^2+9)}$ converges to the positive constant $\approx4.8557\times10^{-5}$, giving $I(c^{(M)})\sim4.8557\times10^{-5}M^2\to+\infty$ (confirmed in [binet16.py](../binet16.py) for $M=11,71,491,5951$).
* **Adoption of Group B's $T_k(n)$ peak correction.** Group B corrected the unimodal peak of $a_r=\binom{2n}{r}(n-r)^{2n}$ from a rough $0.27n$ estimate to the exact root $\rho\approx0.1663$ of $\log\frac{2-\rho}{\rho}=\frac{2}{1-\rho}$, proved the $2n\log n$ size obstruction against upgrading 15A at $u=0$, and analyzed higher-power nodes $a\ge3$.
* **Adversarial Audit I of 16A.** Verified all constants and steps of the log-free lattice basis, pigeonhole bound, Lukács–Chebyshev inequality (including $(m+1)^2/(R-j^2)$, $\exp(2m\sqrt{2\delta})$, prefactor $c_0(jN)^{-1/2}$, and $\delta_0=0.008$ giving $0.99892N<0.9991N$), finding no mathematical errors; added the minor note that $a_r$ can have at most two tied adjacent maxima.

## 2. Audit of 16B (Hidden-State & High-Dimensional Singular Recurrences)

* **Refutation of Group C's universal $1/(p-1)$ drift claim in $d\ge3$.** Group C correctly added $\det\overline T\not\equiv0$ to the Frobenius condition (with the counterexample $B=\bigl(\begin{smallmatrix}0&1\\0&X\end{smallmatrix}\bigr)$), but asserted without proof that nontrapped orbits in $d\ge3$ always satisfy $\liminf v_p(z_n)/n\ge1/(p-1)$. Our cyclic-shift family $T(X)=1\oplus B_k(X)\in M_{k+1}(\mathbb Z[X])$ explicitly refutes this, achieving exact rate $\frac{1}{k(p-1)}<\frac{1}{p-1}$ at every prime $p\nmid k$ (checked in [binet16.py](../binet16.py) for $d=3,4$). [16B](hidden16.md) restores the $1/(p-1)$ drift and height lower bounds only in the simultaneously triangularizable case.
* **Adoption & generalization of Group D.** Adopted Group D's constant-coefficient hidden-state obstruction and 4D variable-coefficient continued-fraction counterexample, strengthening the proof via 14A's consecutive high segments and Vandermonde inversion to permit arbitrary projective rescaling $\lambda_n\in\mathbb C^\times$.
* **Adversarial Audit J of 16B.** Flagged two missing hypotheses: explicit $z_0\in\overline{\mathbb Q}^d$ and $N_m\to\infty$ in Theorem 1, and base-field globalization for $a(X)\in\mathbb Q_p[X]$ in Theorem 2. Both were closed in [16B](hidden16.md), using the fixed characteristic polynomial $\chi_T(X,Y)=\det(YI-T(X))\in\mathbb Q[X,Y]$ to lock $a(X),W,\overline T(X),D(X)$ into a fixed finite Galois extension $K/\mathbb Q$ independent of $p$, and clarifying quotient vs. full projective coordinates in the cyclic counterexample.

## 3. Audit of 16C (Potential-Theoretic Limit & Degree-8 Kernel)

* **Correction of two errors in Group E.**
  1. Group E applied unweighted Bernstein–Walsh to the signed measure $\frac{N}{N-k}\mu_E-\frac{k}{N-k}\delta_1$, obtaining an invalid lower bound $r_*(1/2)\approx0.2495$. [kernel16.py](../kernel16.py) directly refutes this via a closed-form degree-62 Jacobi polynomial achieving $0.245472<0.2495$. The exact Saff–Varga limit $r_*(1/2;\zeta_3)\approx0.2303114919$ is proved self-containedly in [16C](kernel16.md).
  2. Group E's degree-20 kernel $P(t)=((1-t)^3(80t^2-t-1))^4$ evaluates to $3^{22}\zeta_3^2$ at $\zeta_3$, so dividing by $3^{22}\zeta_3^2$ produces non-real coefficients outside $\mathbb Z[1/3][t]$ (eliminating $\zeta_3^2$ requires cubing to degree 60). 16C instead uses our explicit real degree-8 pair $(V_2,V_3)$ with base $0.341565<0.3581<1/(1+\sqrt3)$.
* **Adversarial Audit K of 16C.** Verified Theorem 1's subharmonic proof, Theorem 2's derivative identity, and all algebraic/local/Laplace properties of $(V_2,V_3)$; per its recommendations, 16C explicitly attributes real-polynomial achievability to classical Saff–Varga / Saff–Totik theory, covers both odd and even $b$ in the $\mathbb Z[1/3]$ density argument, and specifies 15D's convention $\mu=\sum_p\frac{\log p}{p^2}\approx0.4931$ (Audit K had used $\sum_p\frac{\log p}{p^2-1}\approx0.570$, giving $0.0885$ rather than $0.165$).

## 4. Audit of 16D (Transcendence Gap, Collapse & Shift Boundaries)

* **Sharpening of Group F's inter-layer elimination.** Group F analyzed $Q\gamma=\sum x_i E_{N_i}$ under $\gamma=u/v$; since pure log tables carry no rational constant term, $\gamma\in\mathbb Q$ is not even needed—any integer elimination with $\sum|x_i||E_{N_i}|<\gamma$ immediately forces $Q=0$.
* **Adoption of Groups G, H & Audit L.** Per Audit L, [16D](bridge16.md) marks $h(\alpha_N)\le\exp(O(N))$ explicitly as an upper bound (stating that available lower bounds are too weak rather than claiming a proved double-exponential lower bound), restricts the collapse statement strictly to integer coefficients and the strict inequality $<\gamma$, and labels $\mathcal R=\kappa/C>1$ as a sufficient criterion for clearing common denominators rather than a necessary condition.
