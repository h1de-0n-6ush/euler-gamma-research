> [中文](../gamma28.md) | English

# Round 28 — Arithmetic Cancellation and Height Reduction

**Irrationality remains open.** The priorities A/B/C/D/E were 15/30/25/20/10 percent, not metered costs. A–C use the definitions and two-level expansion in [Round 27](gamma27.md). D and E are independent. We use the prime number theorem and positive reduced denominators throughout.

## 28A. Exact leading term at arbitrary depth [proved]

Fix an odd prime $p$, let $H=h+d\to\infty$ with $h,d\ge1$, $M=p^H$, and put
$$
U(k)=\sum_{1\le i\le k,\ p\nmid i}1/i,\quad S_N=U(N-1),\quad
R_{h,d}=\frac p{p-1}\sum_{j=0}^d w_j S_{p^{h+j}}.
$$
Write $u=p^{-2}$, $L(z)=\prod_{i=1}^{d-1}(z-u^i)/(1-u^i)$, $c=h+1/(p-1)+L'(1)$ and $W(z)=\sum w_jz^j=L(z)(1+c(1-z))$. For $\eta=1/(64\log p)$ and $\vartheta(x)=\sum_{\ell\le x,\ \ell\ {\rm prime}}\log\ell$ we obtain
$$
\log q_{h,d}=\log\operatorname{den}R_{h,d}
=\vartheta(M)+O_p(M^{1-\eta})\sim M.
$$
The power saving is relative to the prime sum. Replacing it by $M$ with the same error is unjustified.

The project initiator independently proposed the reversal and tail estimate. Set $K=\lfloor M^\eta\rfloor$. For $1\le k\le K$ apply the linear substitution $z^j\mapsto U(\lfloor k/p^j\rfloor)$ to
$$
z^dW(1/z)/w_d=(1-(1+1/c)z)\prod_{i=1}^{d-1}(1-u^iz)
$$
and call the result $C_k$. Dropping $1/c$ gives first differences $U(k)-U(\lfloor k/p\rfloor)$ between $1/3$ and $1+\log p$ for positive $k$, zero at zero. There are at least $k-2\lfloor k/p\rfloor$ terms of size at least $1/k$. For the upper bound keep the first term and integrate the rest. The sum of absolute nonconstant coefficients of the product is at most $\exp(1/(p^2-1))-1\le1/(p^2-2)$. Since $(1+\log p)/(p^2-2)$ decreases and $c\ge H-1$,
$$
C_k\ge1/3-(1+\log3)/7-e^{1/8}(1+\log K)/(H-1).
$$
The last loss tends to $e^{1/8}/64$, strictly below the margin. This gives simultaneous positivity for large $H$.

Let $\Lambda_n=\operatorname{lcm}(1,\ldots,n)$ and
$$
D_0=(p-1)^2\prod_{i=1}^{d-1}(p^{2i}-1)^2,\quad
B_k=D_0\Lambda_K\frac p{p-1}\sum_{j=0}^d w_{d-j}U(\lfloor k/p^j\rfloor).
$$
As $L'(1)=\sum_i p^{2i}/(p^{2i}-1)$, $D_0$ clears the weights including the prefactor. The sum is $w_dC_k$, so $B_k$ is a nonzero integer. We have $\sum|w_j|\le(1+2c)\prod_i(1+u^i)/(1-u^i)=O_p(H)$ and $\log\Lambda_K=O(K)$, giving $\log|B_k|=O_p(H^2+K)$. Every prime $M/(K+1)<\ell<M$ eventually exceeds $\sqrt M$ and differs from $p$. Thus $k=\lfloor M/\ell\rfloor=\lfloor(M-1)/\ell\rfloor$. Taking only multiples of $\ell$ in each sum gives
$$
\ell D_0\Lambda_K R_{h,d}\equiv B_k\pmod\ell .
$$
No modular division by $w_d$ occurs. Unless $\ell\mid B_k$, the original valuation is at most $-1$. The exceptional primes cost at most $\sum_{k\le K}\log|B_k|=O_p(K(H^2+K))$, and the discarded small primes cost $O(M/K)$. For the upper bound use $q_{h,d}\mid D_0\Lambda_M$ and $\log\Lambda_M-\vartheta(M)=O(\sqrt M\log M)$. This proves the estimate. The positive error lower bound in Round 27 and the weight norm give $\log(q_{h,d}|R_{h,d}-\gamma|)\sim M$.

For any same-base combination, merge repeated layers. If the highest surviving layer is $M$ and both the common denominator and the absolute cleared top coefficient have logarithms $o(M)$, only that layer contributes on $(M/p,M)$. This retains the lower bound $(1-1/p-o(1))M$ by Round 27. Exact cancellation changes the effective top layer. Different bases fall outside this argument.

## 28B–C. Joint cancellation and its price [proved]

Take $p=3$, $h\ge2$, $N=3^h$, $M=3N$, $b=h+1/2$ and $R_h=R_{h,1}=\tfrac32((1+b)S_N-bS_M)$. The target-free combination
$$
T_h=(4h-2)R_h+(3-2h)R_{h-1}
$$
satisfies
$$
T_h-(2h+1)\gamma\sim-28h^2/(9N^2),\qquad
\log\operatorname{den}T_h\sim 11M/12.
$$
Indeed $R_h-\gamma\sim2h/(9N^2)$ and the preceding error is asymptotically nine times larger. Nonvanishing is eventual. Dividing by $2h+1$ preserves the leading logarithmic denominator.

More generally take $T=aR_h+cR_{h-1}$ with variable integers $a\ne0$, $a+c\ne0$, $\log(2+|a|+|c|)=o(M)$. Put
$$
y=c/a,\quad D=(1+b-(b-1)y)/b,\quad K=\lfloor(M-1)/\ell\rfloor,\quad
J=\lfloor K/3\rfloor,\quad I=\lfloor J/3\rfloor .
$$
For fixed $K\ge1$, eventually $\ell^2>M$ and the layer cutoffs divided by $\ell$ round down to $K,J,I$ since $\lfloor(M-1)/3^i\rfloor=M/3^i-1$ for the three layers. Thus
$$
\ell T\equiv\tfrac32 ab F_K,\qquad F_K=-U(K)+D U(J)+y U(I)\pmod\ell .
$$
Combine the right side before reduction to avoid dividing by $a$. A zero removes the whole band. Otherwise clearing fixed denominators gives a nonzero integer of logarithmic size $o(M)$, bounding the cost of incidental cancellations. Each band has weight $M/(K(K+1))+o(M)$. After any fixed cutoff $K_0$ the residual contribution is at most $M/(K_0+1)+o(M)$ since the denominator divides $4\Lambda_M$ and higher prime powers cost $o(M)$. Sending the cutoff to infinity yields, even for varying zero sets,
$$
\log\operatorname{den}T/M=1-\sum_{K\ge1:F_K=0}1/(K(K+1))+o(1).
$$
Our weights give $D=3/2$, $y=(3-2h)/(4h-2)$. Below 9 only $K=3$ vanishes, removing $(M/4,M/3)$. For fixed $K\ge9$, $U(I)>0$ and $y$ varies strictly, allowing at most one occurrence. Truncation proves the claimed $11/12$.

**Optimality.** Each triple $3J,3J+1,3J+2$ for $J\ge1$ has at most one zero by strict increase within the triple. Neither 1 nor 2 vanishes. For $3\le K\le8$ a zero fixes $D=U(K)/U(J)$. The first triple gives at least $3/2$, the second at most $U(8)/(3/2)=207/140<3/2$. Thus there is at most one early zero. For fixed such $D$, $y=-1+b(2-D)/(b-1)$ varies injectively since $D=2$ would force $a+c=0$. No fixed later band can then vanish simultaneously for arbitrarily large $h$. Without an early zero the loss is bounded by $\sum_{J\ge3}(3J)^{-2}\le4/81<1/12$. Hence $\liminf\log\operatorname{den}T/M\ge11/12$.

**Real cost.** Along any subsequence with $\log\operatorname{den}T/M\le1-\epsilon$ for fixed $\epsilon>0$, eventually some bounded $K\ge3$ must vanish. Thus $y$ belongs to a finite list
$$
y=\frac{b(U(K)-U(J))-U(J)}{U(J)-b(U(J)-U(I))}.
$$
These functions are bounded at infinity with possible poles only on the positive axis. With $\alpha=8/9$, Round 27 gives
$$
4N^2(T-(a+c)\gamma)/a=1+b\alpha+9y(1+(b-1)\alpha)+O(hN^{-2}).
$$
Identical cancellation would force $y=-(1+b\alpha)/(9(1+(b-1)\alpha))$ with a pole at $-1/8$. Thus the finitely many nonzero rational main terms are eventually bounded below in magnitude by some $h^{-C}$. Since $|a|\ge1$, the cleared absolute error is at least $\exp((11/12-o(1))M)$. This leaves open unusually fine real cancellation without a fixed fractional height saving.

## 28D. Differential obstruction [proved]

For $G(z)=\sum_{h\ge1}S_{p^h}z^h$, Euler–Maclaurin leaves $O_{p,k}(p^{-(2k+2)h})$ after removing the affine part and $k$ even powers. The residual series is analytic for $|z|<p^{2k+2}$, giving compatible meromorphic continuations. There is a double pole at 1 and simple poles at $p^{2n}$ with coefficients $A_n=(p^{2n-1}-1)B_{2n}/(2n)$ in the normalization $1-z/p^{2n}$. Infinitely many poles exclude D-finiteness and hence direct E- or G-function membership.

Suppose a nontrivial finite linear combination of $(d/dz)^r G(p^jz)$ with integer shifts and rational function coefficients $P_{j,r}$ is rational. At maximal order $r$ choose $P_{j_0,r}\ne0$. At $z_n=p^{2n-j_0}$, remove the common factor $r!/z_n^r$ from the highest principal part. For large $n$,
$$
\sum_{j\equiv j_0\bmod 2}P_{j,r}(z_n) A_{n+(j-j_0)/2}=0.
$$
Among the nonzero terms choose maximal numerator degree minus denominator degree, then largest shift. Lower degrees lose exponentially against fixed polynomial factors. Equal degrees with smaller shifts lose at least a factor $O(n^{-2})$ by $|B_{2k}|=2(2k)!\zeta(2k)/(2\pi)^{2k}$. The dominant term cannot cancel. Nonlinear relations remain outside the claim. For the mixed object $e^z(\log z+\gamma-r)$ one loop adds $2\pi i e^z$ independently of $r$, while the principal value at 1 is $e(\gamma-r)$. This jump alone cannot detect vanishing.

## 28E. Independent control [proved obstruction]

Harmonic expansion gives $-2H_n+4H_{2n}+3H_{n^2}-4H_{2n^2}=\gamma+7/(12n^2)+O(n^{-4})$. An LCM upper bound alone is inconclusive. For large primes $n^2<\ell<2n^2$ multiplication by $\ell$ leaves only $-4$ modulo $\ell$. The logarithmic denominator is at least $(1-o(1))n^2$, defeating direct clearing.

Replacing the target by $1/2,\sqrt2,\sqrt[3]2$ preserves all denominators. Each differs from $\gamma$, so $T_h-(2h+1)s$ grows linearly in magnitude for these controls. This comparison does not exclude arbitrary rational targets. [Code](../check28.py) and [output](../check28.txt) give finite checks only.

## Review and provenance

All five Open Math OS groups returned, including the requested follow-ups. Kimi checked the fixed cutoff and DeepSeek the growing cutoff. DeepSeek separately reviewed the adjacent-pair construction and optimum. Kimi flagged the growth estimates, continuation and the failure of the estimate at 2, excluded here. Mistral proposed the independent control. The real cost proof and the dominant-pole argument are project derivations. No formal verification or external peer review is claimed.

[Shiu](https://arxiv.org/abs/1607.02863) studies denominators of individual harmonic numbers and missing prime factors. Our arguments apply related divisibility ideas to weighted layers. See also [rational approximations](https://arxiv.org/abs/0708.2771) and the [digamma integral](https://dlmf.nist.gov/5.9#E15) underlying Round 27. Priority for these specific bounds is unverified.
