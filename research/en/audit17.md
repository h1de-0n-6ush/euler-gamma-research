> [中文](../audit17.md) | English

# 17E: Audit Discrepancies, Error Corrections, and Verification Boundaries

In Round 17 we ran **12 direct parallel sessions** on the Open Math OS Platform using **Kimi K3.1 Pro** (Groups A–H for parallel exploration and benchmarking, Groups I–L for independent adversarial audits of drafts 17A–17D). All **12/12** returned model-call records, complete texts, and `turn_complete` events. Every item below was independently checked algebraically and via local Python/Arb code.

## 1. Audit of 17A (Confluent Benchmark & Prime Spectra)

* **Corrected Group A's derivative sign error.** Group A differentiated $-2\log\Gamma(n-k+1-s)$ at $s=0$ as $+2H_{n-k}+2\gamma$ instead of $+2(H_{n-k}-\gamma)=+2H_{n-k}-2\gamma$, erroneously claiming $F_n'(0)=p_n+3\gamma q_n$. For all $b\ge1$, the exact $\gamma$-coefficient is $-1+b-b=-1$, giving $F_n^{(b)\prime}(0)=p_n^{(b)}-q_n^{(b)}\gamma$ (verified in [confluent17.py](../confluent17.py)).
* **Corrected Group D's $q_n$ growth typo.** Group D wrote $\log q_n=n\log n-n+2\sqrt{2n}+O(\log n)$; since the $k=n$ term already contains $(2n)!$, the true scale is $\log q_n\sim2n\log n$, whereas $A_n=q_n/n!$ satisfies $\log A_n\ge n\log n+O(n)$.
* **Corrected Group F's conflation of $\phi_n$ and $g_A$.** Group F wrote $b_n=D_nA_n/\gcd(A_n,C_n)$ and asserted all cancellation is coprime to $n$. Our local `assert` immediately caught a counterexample at $n=20,\ell=5$: because $v_5(H_{20})\ge0$, $5$ divides $\gcd(D_{20},C_{20})\mid\phi_{20}=\gcd(D_{20}A_{20},C_{20})$, while $\gcd(g_A,n)=1$ holds strictly for $g_A=\gcd(A_n,C_n)$. [17A](confluent17.md) cleanly separates $\phi_n$ and $g_A$ and adopts Group F's harmonic-pole explanation of why confluent derivatives resist Zudilin cancellation.
* **Adversarial Audit I of 17A.** Confirmed all four core arguments; it again queried the $s_0$ factor in the 15A benchmark entry, which was already proved exact and verified to `0.9986558` in [15E](../audit15.md) and [grid15.txt](../grid15.txt), so $s_0$ is retained. Adopted Audit I's caveat noting that $n$-coprimality does not exclude primes $\ell\nmid n$.

## 2. Audit of 17B (Sondow Log Structure & Tightened Positive-Kernel Window)

* **Corrected 16D's Sondow wording.** Combined Group B's derivation with 40-digit quadrature in [sondow17.py](../sondow17.py) confirming $x(1-x)y(1-y)$ gives $2\gamma-\frac52+2\log2$ (not log-free), proved exact log-free dimension $N^2+2N-\pi(N)$, and updated [16D](bridge16.md) accordingly.
* **Tightened 16A window & closed Audit J's interval gap.** Group C pushed $\delta_0$ to $0.0101$ on $[a^2,R]$ and proved smooth-support constraints remove only $o(N)$ indices; integrating on $[1,bN^2]$ pushed this to $\delta_0=0.015$. Audit J correctly flagged that a single pointwise check at $u=0.015$ does not prove uniformity on $[0.008,0.015]$; we closed this completely in [sondow17.py](../sondow17.py) with a 70-subinterval Arb ball-arithmetic certificate verifying $\sup_{u\in[0.008,0.015]}\inf_{b>0}F_{\mathrm{red}}(u,b)\le0.99802<1$ together with uniform $O(\log N/N)$ compact-set remainders.

## 3. Audit of 17C (Non-Triangularizable 3D Rank-1 Reset)

* **Closed Group G's gap in $d=3$ & adopted Audit K's number-field fix.** Group G identified the missing universal lower drift lemma for non-triangularizable orbits; 17C proved the $1/(2p)$ rank-1 reset theorem for $d=3, r_p(a)=0$. Audit K caught that a Galois extension $K/\mathbb Q$ need not embed into $\mathbb Q_p$ and recommended working uniformly in the unramified completion $K_{\mathfrak p}/\mathbb Q_p$ ($\mathcal O_{\mathfrak p}$, residue field $\mathbb F_q$, normalized $v_p(z)=\min_i v_p(z_i)$) while stating explicitly that the fixed basis changes lie in $\mathrm{GL}_3(\mathcal O_{\mathfrak p})$ and $p\in\mathcal P_0$. All of Audit K's revisions were incorporated into [17C](rank17.md).

## 4. Audit of 17D (Irregular Singularity & Arithmetic Gevrey Boundary)

* **Adopted Group E & Audit L refinements; excluded Group H's trivial rounding.** Group H only constructed trivial integer rounding $\lfloor q_n\delta+1/2\rfloor$; Group E supplied the crisp $\mathbb C(z)$-linear-independence proof of Rivoal (2012) Theorem 1. Per Audit L, [17D](stokes17.md) specifies the $p$-adic convergence disc $|w|_p<1$, qualifies the absence of a canonical comparison as a current literature assessment, and states clearly that the final deduction rests on relation lifting plus non-splitting rather than an independently actionable Frobenius–Stokes lemma.
