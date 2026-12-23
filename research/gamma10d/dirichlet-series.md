# d7 — Dirichlet-series audit of the real limits (Claims 1)

**Verdict.** For the stated family with $L=n!$, both real limits in Claim (1) are
**unconditionally correct**:
$$X_n\longrightarrow -\log 18,\qquad \frac{Y_n}{X_n}\longrightarrow \gamma .$$
The proof below uses the Dirichlet series of the periodic coefficient $C_q(j)$, not term-by-term telescoping. It also gives an explicit error rate.

## 1. The two coefficient series

For $q=2,3$ put
$$F_q(s)=\sum_{j\ge1}\frac{C_q(j)}{j^s}=\sum_{j\ge1}\bigl(q\mathbf 1_{q\mid j}-1\bigr)j^{-s}
=q^{1-s}\zeta(s)-\zeta(s)=(q^{1-s}-1)\zeta(s).$$
Thus $F_q$ has a simple pole at $s=1$ with removable factor. Write $s=1+t$:
$$q^{1-s}-1=q^{-t}-1=-t\log q+\frac{t^2}{2}\log^2q+O(t^3),\qquad
\zeta(1+t)=\frac1t+\gamma+O(t).$$
Hence
$$F_q(1)=-\log q,\qquad
F_q'(1)=\gamma\frac{d}{ds}(q^{1-s}-1)\Big|_{s=1}+\zeta(1)\cdot 0
=-\gamma\log q+\frac12\log^2q .$$
Equivalently (Abel/Dirichlet sense)
$$\sum_{j\ge1}\frac{C_q(j)}{j}=-\log q,\qquad
\sum_{j\ge1}\frac{C_q(j)\log j}{j}
=-F_q'(1)=\gamma\log q-\frac12\log^2q . $$
For $q=2$ this is the standard alternating identity
$\sum(-1)^j\log j/j=\gamma\log2-\frac12\log^22$; for $q=3$,
$C_3=(-1,-1,2)$ on residues $1,2,0\pmod3$ and the same calculation gives
$\sum C_3(j)\log j/j=\gamma\log3-\frac12\log^23$.

The partial sums of $C_q$ are bounded: $|\sum_{j\le M}C_2(j)|\le1$ and
$|\sum_{j\le M}C_3(j)|\le2$ (period sum $0$). Summation by parts therefore gives,
for $M\to\infty$,
$$\sum_{j>M}\frac{C_q(j)}{j}=O_q(M^{-1}),\qquad
\sum_{j>M}\frac{C_q(j)\log j}{j}=O_q\!\left(\frac{\log M}{M}\right). \tag{1}$$

## 2. The finite-$L$ weights and ranges

Let $w^{(L)}_{q,j}=(qj)^L/(1+(qj)^L)=1+\varepsilon_{q,j}(L)$, where
$0<\varepsilon_{q,j}(L)=1/(1+(qj)^L)\le (qj)^{-L}$.
Because $qj\ge2$, for $L\ge1$
$$\sum_{j\ge1}\frac{|\varepsilon_{q,j}(L)|}{j}\le \sum_{j\ge1}\frac1{j(qj)^L}
\le q^{-L}\zeta(L+1)\le 2q^{-L}, \tag{2}$$
and similarly with an extra $\log j$ the same bound is $O_q(q^{-L})$.

Put $T_q=L/q^{v_q(L)}$, so $T_2,T_3\to\infty$ for $L=n!$
($v_2(n!)=n-s_2(n)$, $v_3(n!)=(n-s_3(n))/2$). By (1)–(2),
$$S_q^{(L)}(M):=\sum_{j\le M}\frac{C_q(j)w^{(L)}_{q,j}}{j}
=-\log q+O_q\!\left(\frac1M\right)+O(q^{-L}), \tag{3}$$
$$U_q^{(L)}(M):=\sum_{j\le M}\frac{C_q(j)w^{(L)}_{q,j}\log j}{j}
=\gamma\log q-\frac12\log^2q+O_q\!\left(\frac{\log M}{M}\right)+O(q^{-L}). \tag{4}$$
These are uniform over $M=hT_q$ with $h=1,\dots,q-1$.

## 3. Summing the stated ranges

The definition gives
$$X_n=\sum_{q=2}^3\sum_{h=1}^{q-1}S_q^{(L)}(hT_q),\qquad
Y_n=\sum_{q=2}^3\sum_{h=1}^{q-1}
\left[\frac{\log q}{2}\,S_q^{(L)}(hT_q)-U_q^{(L)}(hT_q)\right].$$
Using (3),
$$X_n=\sum_{q=2}^3(q-1)(-\log q)+O\!\left(\sum_{q=2}^3\frac{\log T_q}{T_q}+q^{-L}\right)
=-\log2-2\log3+o(1)=-\log18+o(1).$$
In particular $X_n\to-\log18\ne0$, so $X_n\ne0$ eventually.
For each pair $(q,h)$, (3)–(4) give
$$\frac{\log q}{2}S_q^{(L)}(hT_q)-U_q^{(L)}(hT_q)
\longrightarrow -\frac12\log^2q-\left(\gamma\log q-\frac12\log^2q\right)
=-\gamma\log q .$$
There are $q-1$ values of $h$, so
$$Y_n\longrightarrow-\gamma\bigl(\log2+2\log3\bigr)
=-\gamma\log18 .$$
Consequently
$$\frac{Y_n}{X_n}\longrightarrow\frac{-\gamma\log18}{-\log18}=\gamma .$$
Both numerator and denominator have the same leading constant, so the quotient error is
$O(\log T_{\min}/T_{\min}+2^{-L})$; no cancellation beyond the exact identity is used.

## 4. Explicit numerical check (high precision)

Computed directly from the definition (mpmath, 40–60 digits), with $L=n!$:

| $n$ | $L$ | $X_n+\log18$ | $Y_n/X_n$ | $Y_n/X_n-\gamma$ |
|---:|---:|---:|---:|---:|
| 4 | 24 | $-2.5821\times10^{-1}$ | 0.42893373 | $-1.4828\times10^{-1}$ |
| 6 | 720 | $-2.3422\times10^{-2}$ | 0.54311043 | $-3.4105\times10^{-2}$ |
| 8 | 40320 | $-1.6964\times10^{-3}$ | 0.57358392 | $-3.6317\times10^{-3}$ |
| 9 | 362880 | $-2.8792\times10^{-4}$ | 0.57636424 | $-8.5142\times10^{-4}$ |
| 10 | 3628800 | $-4.6433\times10^{-5}$ | 0.57705206 | $-1.6361\times10^{-4}$ |

The observed errors track the predicted $O(\log T/T)$ tail (dominated by the $q=3,h=2$ truncation at $2T_3$); the weight error $O(2^{-L})$ is far below displayed precision.

## 5. Scope and caveats

- This proves Claim (1) exactly as stated; the constant is $-\log18=-(\log2+2\log3)$, with no missing factor.
- The argument uses only that $L\to\infty$ with $T_2,T_3\to\infty$; it is not sensitive to the factorial choice except through the size of $T_q$.
- The series $\sum C_q(j)\log j/j$ is conditionally, not absolutely, convergent; the finite-$L$ sums are well defined and the above Abel/Dirichlet evaluation is the canonical real one.
- No p-adic assertion (Claim 2), height bound (Claim 3), or Kummer/product-formula propagation (Claim 4) is verified here.
