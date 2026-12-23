# m3 explicit global counterexample to unrestricted interpolation and to the p-adic first jet

This is a single global rational sequence (not a \(p\)-dependent modification).

Let \(p_k\) be the \(k\)-th prime (\(p_1=2,p_2=3,\dots\)). Put
\[
d_0=1,\qquad d_1=\frac12 ,
\]
and for \(k\ge2\), with \(v_2\) the \(2\)-adic valuation, set
\[
a_k=\left\lceil\frac12\log_2(k+1)\right\rceil,\qquad
E_k=k\,v_2(k!)-a_k\ge0,
\]
\[
d_k=\frac{(k!)^k}{p_k^{\,k^2}\,2^{E_k}} .
\]
Finally define, for every integer \(n\ge0\),
\[
f(n)=\sum_{k=0}^{n} d_k\binom{n}{k}\in\mathbb Q .
\tag{1}
\]
Equivalently, the Newton–Mahler interpolation is
\[
F(x)=\sum_{k\ge0}d_k\binom{x}{k}.
\tag{2}
\]

## Proposition 1 (all-prime continuity)

For every prime \(p\), the series (2) converges uniformly for \(x\in\mathbb Z_p\), and at nonnegative integers equals (1). Hence a continuous \(F_p:\mathbb Z_p\to\mathbb Q_p\) with \(F_p(n)=f(n)\) exists for **all** primes \(p\).

**Proof.** Since \(\binom{x}{k}\in\mathbb Z_p\) for every \(x\in\mathbb Z_p\), it suffices to show \(v_p(d_k)\to+\infty\) for fixed \(p\).

- If \(p=2\): for \(k\ge2\), \(p_k\) is odd, so
  \[
  v_2(d_k)=k\,v_2(k!)-E_k=a_k\to\infty.
  \]
- If \(p\) is odd, write \(p=p_j\). For \(k\ne j\),
  \[
  v_p(d_k)=k\,v_p(k!)\ge k\Big\lfloor\frac{k}{p}\Big\rfloor\longrightarrow\infty ;
  \]
  the single exceptional index \(k=j\) has finite valuation and does not affect the limit.

Thus the general term tends to \(0\) uniformly in \(\mathbb Z_p\), proving continuity. At \(n\in\mathbb N\), \(\binom{n}{k}=0\) for \(k>n\), giving (1). ∎

## Proposition 2 (real Newton series and real derivative)

For every real \(x\), the series (2) converges absolutely, locally uniformly on compacta, and is termwise differentiable at \(x=0\), with
\[
F'(0)=\sum_{k\ge1}\frac{(-1)^{k-1}}{k}\,d_k\in\mathbb R ,
\qquad \binom{x}{k}'_{x=0}=\frac{(-1)^{k-1}}{k}.
\tag{3}
\]
In particular \(f\) is non-polynomial (infinitely many \(d_k\) are nonzero).

**Proof.** Using \(k!\le k^k\),
\[
0<d_k\le \frac{k^{k^2}}{p_k^{k^2}}
   =\left(\frac{k}{p_k}\right)^{k^2}
   \le e^{-k^2\log\log k}
\]
for all sufficiently large \(k\) (e.g. by the elementary lower bound \(p_k>k\log k\)). For fixed \(x\),
\[
\left|\binom{x}{k}\right|
 \le \prod_{j=0}^{k-1}\left(1+\frac{|x|}{j+1}\right)
 \le C_x k^{|x|},
\]
so the super-polynomial decay of \(d_k\) gives absolute and locally uniform convergence. The same estimates, applied to the derivative formula
\(\binom{x}{k}'=\binom{x}{k}\sum_{j=0}^{k-1}(x-j)^{-1}\) away from integers and to its value \((-1)^{k-1}/k\) at \(0\), justify termwise differentiation at \(0\). ∎

## Proposition 3 (failure of the first p-adic jet at \(p=2\))

The formal coefficientwise \(2\)-adic derivative series at \(0\) is
\[
\sum_{k\ge1}\frac{(-1)^{k-1}}{k}\,d_k\in\mathbb Q_2 .
\tag{4}
\]
It diverges: along \(k=2^m\),
\[
v_2\!\left(\frac{d_{2^m}}{2^m}\right)
 = a_{2^m}-m
 = \left\lceil\frac12\log_2(2^m+1)\right\rceil-m
 = -\frac m2+O(1)\longrightarrow-\infty .
\tag{5}
\]
Thus its terms do not tend to zero. So although the global sequence has a genuine continuous interpolation at every prime and a convergent real Newton derivative (3), its natural first \(p\)-adic jet does not exist at \(p=2\). In particular, real differentiation cannot be transferred coefficientwise to the \(2\)-adic interpolation.

**Scope:** (5) proves divergence of the termwise/Mahler derivative series. It does not by itself prove that \(F_2\) is nowhere differentiable as a function on \(\mathbb Z_2\); a separate difference-quotient argument would be needed for that stronger assertion.

## Relation to the questions

- **Unrestricted interpolation question:** (1) is a single global rational sequence, continuous on \(\mathbb Z_p\) for every prime, and not polynomial. Hence some restriction on the class is essential. The warning about \(p\)-dependent functions is respected: \(f(n)\) is defined once in \(\mathbb Q\).
- **Single jet (Part 2):** (4)–(5) is a precise single-jet counterexample: all-prime continuity of \(f\) does not imply existence/convergence of its coefficientwise first p-adic jet even at one prime, while the real Newton derivative exists.
- **Iterated-sum class:** the denominators \(p_k^{k^2}\) with \(p_k\sim k\log k\) are specifically designed to be outside fixed hypergeometric products; a proof that (1) is not in the full finite-rank iterated-indefinite-sum class is not supplied here and remains open in this note.
