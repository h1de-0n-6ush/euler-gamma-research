> [中文](../gamma27.md) | English

# Round 27 — Global Arithmetic Structures & Cross-Theoretical Synthesis

**No irrationality or transcendence proof for Euler's constant.** Priorities A/B/C/D/R were 25/20/20/25/10, not billing data. B–C share a rational polynomial. A uses [21A](gamma21.md), [24B](gamma24.md) and [26B](gamma26.md). D used two isolated searches.

## 27B–C. Two limits of one product (proved application)

For an odd prime $p$, $N=p^h$, put
$$T_N(X)=\prod_{1\le a<N,\ p\nmid a}(1+X/a)\in\mathbb Q[X].$$
For rational $x>-1$ in $p\mathbb Z_p$ the same nonzero number satisfies $|T_N(x)|_\infty\prod_\ell|T_N(x)|_\ell=1$ at every finite stage. Removing multiples of $p$ gives
$$T_N(x)=\frac{\Gamma(N+x)\Gamma(N/p)\Gamma(1+x/p)}
{\Gamma(N)\Gamma(N/p+x/p)\Gamma(1+x)}.$$
Stirling gives $N^{-(1-1/p)x}T_N(x)\to p^{x/p}\Gamma(1+x/p)/\Gamma(1+x)$. Directly $T_N'(0)=H_{N-1}-H_{N/p-1}/p$. Subtracting $(1-1/p)\log N$ leaves the limit $(1-1/p)\gamma+\log(p)/p$.

Use Morita's $\Gamma_p(n)=(-1)^n\prod_{1\le a<n,p\nmid a}a$, $\Gamma_p(0)=1$. Cancellation for positive multiples of $p$, then continuity and local analyticity at $N=0$, give
$$T_N(x)=\frac{\Gamma_p(N+x)}{\Gamma_p(N)\Gamma_p(x)},\qquad
\lim_{h\to\infty}\frac{T_N(x)-1}{N}=\psi_p(x)-\psi_p(0),\quad \psi_p=\Gamma_p'/\Gamma_p.$$
Pairing $a,N-a$ gives $T_N'(0)\in N\mathbb Z_p$. For positive integers $x=pk$, swapping gives $T_N(x)=T_x(N)$ and the slope is $\sum_{a<x,p\nmid a}1/a$.

**Obstruction.** Multiplication on $p\mathbb Z_p$ by $\exp_p(cz)$ for $c\in\mathbb Z_p$ preserves all ratios but shifts $\psi_p(0)$ by $c$. This tests the ratios alone, without preserving Morita interpolation. At $x=p$, the product equals $\prod_{a=1}^{p-1}(1+N/a)$, growing at infinity and tending to 1 locally. The other finite norms have product tending to zero. Dropping them loses the product formula. No common height estimate follows.

## 27B–C follow-up. A denominator barrier at arbitrary depth (internal proof)

**Two layers.** Write $S_N=T_N'(0)$ for fixed odd prime $p$, $N=p^h$, $h\ge1$, and $b=h+1/(p-1)$. Set
$$
R_{h,1}=\frac p{p-1}\big((1+b)S_N-bS_{pN}\big).
$$
The rational weights use no target value. In $S_N$, the $1/N$ term cancels by $H_{N-1}=\log N+\gamma-1/(2N)-1/(12N^2)+O(N^{-4})$. The constant and logarithmic terms give $(1-1/p)(\gamma+b\log p)$. Thus
$$
R_{h,1}-\gamma=\frac p{12N^2}(1+b(1-p^{-2}))+O_p(hN^{-4}),\qquad
v_p(R_{h,1})\ge h+1 .
$$
The valuation follows by pairing. For each fixed nonzero rational $r$, eventually $v_p(R_{h,1}-r)=v_p(r)$. The local limit zero gives no increasingly accurate approximation to the same nonzero target.

**Reduced denominator.** Put $M=pN$. An upper bound is a fixed multiple of $\operatorname{lcm}(1,\ldots,M)$. Fix $0<\epsilon<1$. For primes $\epsilon M<\ell<M$ put $K=\lfloor(M-1)/\ell\rfloor$, $J=\lfloor K/p\rfloor$ and $U(k)=\sum_{1\le j\le k,p\nmid j}1/j$. Eventually $\ell^2>M$, so only multiples of $\ell$ contribute to
$$
\ell R_{h,1}\equiv \frac p{p-1}[U(J)+b(U(J)-U(K))]\pmod\ell .
$$
There are finitely many possible $K$, with $U(K)>U(J)$ (use 1 for $J=0$, otherwise the interval contains consecutive integers). Clearing fixed denominators gives a nonconstant linear expression eventually nonzero of size $O_{\epsilon,p}(h)<\ell$. All these primes survive. The prime number theorem followed by $\epsilon\downarrow0$ gives $\log\operatorname{den}R_{h,1}\sim M$. Compare work on ordinary harmonic denominators by [Wu and Chen](https://www.sciencedirect.com/science/article/pii/S1631073X18300207).

**Variable depth.** For any $d\ge1$, including unbounded $d=d(h)$, let $u=p^{-2}$ and define
$$
L(z)=\prod_{i=1}^{d-1}\frac{z-u^i}{1-u^i},\quad c=b+L'(1),\quad
W(z)=L(z)(1+c(1-z))=\sum_{j=0}^d w_jz^j,\qquad
R_{h,d}=\frac p{p-1}\sum_{j=0}^d w_j S_{Np^j}.
$$
The conditions $W(1)=1,W'(1)=-b,W(u^i)=0$ for $1\le i<d$ uniquely specify the weights. They cancel the logarithm and the first $d-1$ even error terms. Each factor of $L$ is $(p^{2i}z-1)/(p^{2i}-1)$, giving $p$-integral weights and $v_p(R_{h,d})\ge h+1$.

**Exact remainder.** Apply [Binet's differentiated formula](https://dlmf.nist.gov/5.9#E15) to $H_{n-1}=\psi(n)+\gamma$ and rescale the integration variable in the $n/p$ term. Then
$$
R_{h,d}-\gamma=\frac{2p}{p-1}\int_0^\infty E(t^2/N^2)
\left(\frac1{p(e^{2\pi t/p}-1)}-\frac1{e^{2\pi t}-1}\right)\frac{dt}t,
$$
$$
E(a)=\sum_{j=0}^d w_j\frac{au^j}{1+au^j}
=\frac{a^d(A+aB)}{\prod_{j=0}^d(1+au^j)},\quad
A=u^{d(d-1)/2}(1+c(1-u^d)),\quad B=u^{d(d+1)/2}.
$$
The numerator vanishes through order $d-1$. Its next coefficient is $(-1)^{d-1}W(u^d)=A$, and the leading coefficient follows from $\sum w_j=1$. Strict convexity makes the bracket positive. On $[1,2]$ the denominator is at most $\exp(4/(1-u))$, hence
$$
R_{h,d}-\gamma\gg_p N^{-2d}u^{d(d-1)/2}>0.
$$
Dropping the denominator, using $c=O_p(h+d)$ and the bounded bracket at zero with exponential decay at infinity gives an upper bound $O_p((1+h+d)N^{-2d}u^{d(d-1)/2}K_p^{2d+2}(2d+1)!)$ with fixed $K_p$. Stirling gives convergence to zero as $h+d\to\infty$.

**Height.** Now $M=Np^d$. Clear all weights including the outer factor by $(p-1)^2\prod_{i=1}^{d-1}(p^{2i}-1)^2$, using $L'(1)=\sum_{i=1}^{d-1}p^{2i}/(p^{2i}-1)$. The last cleared weight $a_d$ is a nonzero integer of log size $O_p(d^2+\log(h+1))$. For primes $M/p<\ell<M$ all earlier layers are integral locally, while $\ell S_M\equiv H_K$ with $1\le K\le p-1$. Unless $\ell$ divides $a_d\prod_{k=1}^{p-1}\operatorname{num}(H_k)$, the cleared sum has valuation $-1$, and the original sum has valuation at most $-1$. Thus the possible loss in summed log primes is at most the log absolute value of that nonzero integer, $o(M)$. With $q_{h,d}=\operatorname{den}R_{h,d}$ the prime number theorem and the LCM upper bound give
$$
(1-1/p-o(1))M\le\log q_{h,d}\le(1+o(1))M.
$$
Consequently $\log(q_{h,d}|R_{h,d}-\gamma|)\ge(1-1/p-o(1))M$ since $d(h+d)=o(M)$. Direct denominator clearing cannot give small integer linear forms at any depth for these weights. Other combinations of approximants remain outside this argument.

## 27C. Finite parts and erratum

Write $I(f)=\lim_h N^{-1}\sum_{1\le a<N,p\nmid a}f(a)$ for Volkenborn integration over units. Use the trivial branch $\zeta_p(s)=I(\langle x\rangle^{1-s})/(s-1)$ with Teichmüller part removed. At $1-n$ for positive multiples $n$ of $p-1$, Bernoulli power sums give $-(1-p^{n-1})B_n/n$. The residue is $1-1/p$. The finite part equals
$$C_p=-I(\log_p x)=-\Gamma_p'(0)=\Gamma_p'(1).$$
Indeed the average is the limit of $\log_p\Gamma_p(N)/N$ and $\Gamma_p(1+z)=-\Gamma_p(z)$ on $p\mathbb Z_p$. Expand on each unit disc using the full Volkenborn moments $B_j$, $B_1=-1/2$:
$$C_p=-\log_p((p-1)!)/p+\sum_{j\ge1}\frac{(-1)^j B_j p^{j-1}}j\sum_{a=1}^{p-1}a^{-j}.$$
The terms have valuations at least $j-2-v_p(j)$ by von Staudt–Clausen. Finite normalized power sums also have valuations at least $-1$ by induction grouping lifts modulo successive powers. This permits termwise integration and differentiation near 1. See [Morita](https://cir.nii.ac.jp/crid/1390853649532240000) and [Diamond](https://doi.org/10.1090/S0002-9947-1977-0498503-9).

Round 26 uses $\gamma_p=-C_p$. For $p\ge5$ the inverse sum vanishes mod $p$, $B_2=1/6$ and higher terms vanish mod $p$, so $\gamma_p\equiv-W_p\bmod p$, $W_p=((p-1)!+1)/p$. At 3 the second term contributes $5/16$. Keeping through $j=3$ suffices mod $p^2$ for 3 and 5, yielding $\gamma_3=3\bmod9,\gamma_5=20\bmod25$. Together with $2,10,0$ mod $7,11,13$, CRT gives least positive solution 5070. The old 65 and 30095 test Wilson data. An alternative divergent double sum and the rigid cohomology inference based on it were rejected.

**Interpolation obstruction.** Add $c\sin(\pi s)/[\pi s(1-s)]$ to $\pi^{-s/2}\Gamma(s/2)\zeta(s)$. The perturbation is entire, symmetric under $s\mapsto1-s$, equals $c$ at both endpoints and vanishes at all other integers. Undo completion. The functional equation, residue and values at nonpositive integers and integers above one survive (reciprocal Gamma vanishes at zero), while the finite part becomes $\gamma+c$. The Euler product and usual vertical growth are not preserved. Expanding the original functional equation yields $\zeta''(0)=\gamma_1+\gamma^2/2-\log^2(2\pi)/2-\pi^2/24$ with $\zeta(1+u)=1/u+\gamma-\gamma_1u+\cdots$, retaining another unknown.

## 27A. Mixed functions (proved reduction, open converse)

The jump of $e^z(\log z+\gamma-r)$ is $2\pi i e^z$ independent of $r$. Exponential period representations alone supply no nonvanishing argument. We restrict [Fischler–Rivoal Conjecture 2](https://arxiv.org/abs/2301.13518) to positive-direction summation, separately from mixed Conjecture 3.

For algebraic-coefficient rational kernels without poles on the ray including zero, cancel highest principal parts successively and invert polynomials by finite derivative sums. Then $B=(1-D)R+\sum_a\rho_a/(t-a)$ with $\rho_a=e^a\operatorname{Res}_a(e^{-t}B)$. The integral is $R(0)+\sum_a\rho_a e^{-a}E_1(-a)$ with branches given by the ray. Its zero-initial primitive is G iff the residues and $R(0)$ vanish, since nonzero residues generate exponential solutions by continuation. Thus real zeros imply division for residue-free kernels. For arbitrary fixed poles the converse amounts to algebraic-coefficient linear independence of 1 and these values. For $f(w)=\sum n!b_n w^n$ the Borel kernel of $wf(w)/(1-w)$ is minus the zero-initial primitive. Removing $w$ differentiates the kernel.

In $\mathbb Q[1+t,\log(1+t)]$ through log degree $m$, the 24B recursion gives $(1-D)h+\sum_{j=1}^m a_j\log^j(1+t)$. The highest surviving degree gives leading winding term $-ea_j(2\pi i k)^j$, so at a real zero division holds iff all $a_j$ vanish. Integration by parts gives moments $j!(-1)^{j-1}[u^{j-1}]e\Gamma(-u,1)$. Real reverse transfer amounts to rational linear independence of 1 and the first $m$ coefficients. Local nonvanishing in 26B does not suffice.

## 27B. Height barrier

For $F=\sum(-1)^jj!z^j$, $Q_n=\sum_{j=0}^n\binom nj n!z^j/(n-j)!$, let $P_n$ truncate $Q_nF$ below degree $n$. Taking the order $n$ finite difference of the rising factorial $(m-j)!/(n-j)!$ gives
$$Q_nF-P_n=\sum_{m\ge2n}(-1)^m(m-n)!^2z^m/(m-2n)!.$$
Each term is divisible by $(n!)^2$. Thus $\Delta=aQ_n(1)-bP_n(1)$ is congruent to $Q_n(1)(a-bU_p)$ modulo $(n!)^2\mathbb Z_p$. Even if $\delta=a/b$, Rodrigues and $n$ integrations by parts give $\Delta=bn!\int_0^\infty e^{-t}t^n/(1+t)^{n+1}dt$. Restrict to $[\sqrt n,\sqrt n+1]$ to get $|\Delta|\ge|b|n!e^{-2\sqrt n-O(\log n)}$. Local nonvanishing gives no divisibility lower bound. For Stirling $c(n+1,k+1)$ the elementary symmetric sum in reciprocals times $n!$ gives valuation at least $v_p(n!)-k\lfloor\log_p n\rfloor$. The tail can lose at most another $k(k-1)/2$ by counting drops at $p^r,r<k$. This controls truncation, not proximity to a rational target.

## 27D and review

Positive moments miss an atom at zero. For $\lambda dx$ on $[0,1]$ the smallest zeroth moment compatible with positive semidefiniteness through matrix index $n+1$ is $\lambda(1-(n+2)^{-2})$. The minimal squared norm at constant coefficient 1 is the reciprocal of the shifted Legendre kernel at zero, whose diagonal is $\sum_{j=0}^{n+1}(2j+1)/\lambda$. Excluding atoms removes this example.

For Dirichlet beta use symmetry of $(4/\pi)^{(s+1)/2}\Gamma((s+1)/2)\beta(s)$, the difference of [Hurwitz zeta values](https://dlmf.nist.gov/25.11) at $1/4,3/4$ times $4^{-s}$, to obtain $\beta'(1)/\beta(1)=\gamma+\log(2\pi)-2\log(\Gamma(1/4)/\Gamma(3/4))$. An independence statement involving logarithms of CM periods is missing. A singleton supplies no counting family.

All six research groups and the independent reviewer returned results. Follow-up reviews covered the product, two-layer construction and variable-depth integral. The final bound on lost primes responds to an objection and has not been independently re-reviewed. In the interpolation test $c=s-\gamma$ works for $s=\gamma,1/2,\sqrt2,\sqrt[3]2$ without identifying these controls with the actual finite part. No priority or formal verification claim. [Tests](../check27.py) and [output](../check27.txt) are finite only.
