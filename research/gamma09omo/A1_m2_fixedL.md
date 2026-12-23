# A1 (m2) — Fixed exponent $L$, variable endpoint $X$: triangular rigidity and its exact limits

## 0. Summary

For fixed $L\ge 1$, the sequence $X\mapsto S_L(X)=\sum_{j=1}^X j^L$ is a polynomial of degree $L+1$ and satisfies the triangular difference equation $\Delta S_L=X^L$. This forces uniqueness **up to one additive constant** $c=f(0)$, and no more. Adding any $c\in\mathbb Q$ preserves the difference equation, preserves $p$-adic continuity at almost all/all good primes, and is invisible to the large-$X$ asymptotic coefficients of $f_c/S_{2L}$ through order $X^{-2L}$. Thus fixed-exponent endpoint variation does not canonically fix $c$; a separate boundary condition such as $f(0)=0$ is required. For the diagonal sequence $Q_{N,\lambda}$ ($N=n!$, $L=N^3$), we prove for every $\lambda\in\mathbb Q^\times$ that it lies outside every finite-dimensional $\mathbb Q(n)$-difference module (hence outside the class of rigidity08/08A) because its denominators grow super-exponentially in $n$. We also record the exact diagonal asymptotics $Z_N=-N^{-3}+N^{-N^3-3}(1+O(e^{-N^2}))$, locating $\lambda$ as the coefficient of $N^{-3}$.

## 1. Fixed-exponent triangular rigidity (PROVEN)

**Theorem 1.1.** Fix an integer $L\ge 1$, and let $f:\mathbb Z_{\ge 0}\to\mathbb C$ satisfy
$$f(X)-f(X-1)=X^L\qquad(X\ge 1).$$
Then $f(X)=S_L(X)+c$ with $c=f(0)$ and $S_L\in\mathbb Q[X]$ the unique polynomial of degree $L+1$ with $S_L(0)=0$ and $\Delta S_L=X^L$. Explicitly,
$$S_L(X)=\sum_{k=1}^{L} k!\,{L\brace k}\binom{X+1}{k+1}
=\frac{1}{L+1}\sum_{k=0}^{L}\binom{L+1}{k}B_k^+\,X^{L+1-k},$$
where ${L\brace k}$ are Stirling numbers of the second kind and $B_1^+=+1/2$.

**Proof.** Any two solutions of the difference equation differ by a sequence killed by $\Delta$, hence a constant. Existence follows from the binomial identity $\Delta\binom{X+1}{k+1}=\binom{X}{k}$ and the standard expansion $X^L=\sum_{k=0}^L k!{L\brace k}\binom{X}{k}$. The Bernoulli form is the usual Faulhaber formula. $\square$

**Consequence.** The entire sequence $(f(X))_{X\ge0}$ is determined by the single number $c=f(0)$; conversely every $c\in\mathbb C$ gives a solution. The "triangular" system is triangular with a one-dimensional kernel spanned by the constant sequence $1$. No variation of the endpoint $X$, however far, reduces this one-dimensional freedom.

## 2. The integration constant is invisible to 08A-type hypotheses (PROVEN)

**Proposition 2.1.** Fix $L\ge1$ and $c\in\mathbb Q$, and put $f_c(X)=S_L(X)+c$.
1. For every prime $p\nmid\operatorname{den}(c)$ (indeed for all $p$ if $c\in\mathbb Z$), $X\mapsto f_c(X)$ extends continuously to $\mathbb Z_p$. Hence every rational $c$ (and all $c\in\mathbb Z$) satisfies the continuity hypothesis of 08A at almost all primes; 08A's conclusion only says "eventually polynomial", which $f_c$ already is.
2. For fixed $L$ and $X\to\infty$,
$$ \frac{f_c(X)}{S_{2L}(X)}=\frac{S_L(X)}{S_{2L}(X)}+\frac{c}{S_{2L}(X)},\qquad \frac{c}{S_{2L}(X)}=O(X^{-2L-1}),$$
while
$$ \frac{S_L(X)}{S_{2L}(X)}=\frac{2L+1}{L+1}X^{-L}\bigl(1+O(X^{-1})\bigr).$$
Thus adding $c$ changes no asymptotic coefficient through order $X^{-2L}$; the leading large-endpoint asymptotics cannot select $c$.
3. To fix $c$ one needs an extra finite-point boundary condition, e.g. $f(0)=0$ (equivalently $S_L(0)=0$) or $f(1)=1+c$. 08A leaves all polynomials free and supplies no such condition.

**Proof.** (1) $S_L\in\mathbb Q[X]$; clear its denominator, then evaluation on $\mathbb Z_p$ is continuous; adding $c\in\mathbb Z_p$ preserves continuity. (2) Faulhaber expansion gives $S_L(X)=\frac{X^{L+1}}{L+1}+\frac{X^L}{2}+O(X^{L-1})$ and $S_{2L}(X)=\frac{X^{2L+1}}{2L+1}+\frac{X^{2L}}{2}+O(X^{2L-1})$ for fixed $L$, so the ratio is $\frac{2L+1}{L+1}X^{-L}(1-\frac{L}{2X}+O(X^{-2}))$. (3) Immediate from Theorem 1.1. $\square$

*Remark (p-adic boundary).* Evaluating at $X=0$ p-adically does see $c$: $f_c(0)=c$. In the bridge construction $N=n!\to0$ in $\mathbb Z_p$, so the local information there is exactly a value at the boundary $X=0$, i.e. a normalization condition; it is not a consequence of triangular rigidity.

## 3. The ratio $R_L$ and sharpness of the continuity hypothesis (PROVEN)

**Proposition 3.1.** For fixed $L\ge1$, $R_L(X)=S_L(X)/S_{2L}(X)\in\mathbb Q(X)$ is not a polynomial. It belongs to the localized class $\mathcal C$ of 08A (cleared by the fixed denominator $D=S_{2L}$), but it fails $p$-adic continuity on $\mathbb Z_p$ for infinitely many primes $p$; hence 08A's polynomial conclusion is not contradicted, because its continuity hypothesis fails.

Explicitly for $L=1$: $S_2(X)=X(X+1)(2X+1)/6$. For every prime $p\ge5$, put $X_p=(p-1)/2\in\mathbb Z_{\ge1}$. Then $2X_p+1=p$, so $v_p(S_2(X_p))\ge1$ (as $6$ is a $p$-adic unit), while $S_1(X_p)=X_p(X_p+1)/2=(p^2-1)/8$ is a $p$-adic unit. Hence $v_p(R_1(X_p))\le-1$, so $R_1$ is unbounded and not continuous on $\mathbb Z_p$.

**Proof.** Non-polynomiality is clear from $\deg S_L=L+1<2L+1=\deg S_{2L}$ when written in lowest terms? (Even if a common factor cancels, limit at infinity is $0$ whereas a nonconstant polynomial is unbounded and a constant is not $0$.) The explicit computation gives failure of continuity. For general $L$, if $R_L$ were continuous at almost all $p$, 08A applied to the trivial block $\mathbb Q(X)$ would force it to be eventually polynomial, contradiction; hence failure occurs at infinitely many $p$. $\square$

## 4. Diagonal $Q_{N,\lambda}$ lies outside every finite difference module for $\lambda\ne0$ (PROVEN)

**Lemma 4.1 (denominator growth).** Let $y_n\in\mathbb Q$ satisfy a nontrivial fixed-order recurrence
$$\sum_{i=0}^{d}P_i(n)\,y_{n+i}=0\qquad(n\ge n_0),$$
with $P_i\in\mathbb Q[n]$, $P_d\not\equiv0$. Then for some $C>0$ and all $n\ge n_0$,
$$\log\operatorname{den}(y_n)\le C\,n\log n.$$

**Proof.** Clear denominators in the $P_i$ so $P_i\in\mathbb Z[n]$, and let $D$ bound their degrees and coefficient sizes. For $n$ beyond the finitely many zeros of $P_d$, solve for $y_{n+d}$: $\operatorname{den}(y_{n+d})$ divides $\operatorname{den}(\text{previous }y_j)$ times $\prod_{i<d}P_d(n)$ up to a fixed power; since $|P_i(n)|,|P_d(n)|\le C_1 n^D$, induction gives $\log\operatorname{den}(y_n)\le C n\log n$. $\square$

**Theorem 4.2.** Put $N=n!$, $L=N^3$. For every fixed $\lambda\in\mathbb Q^\times$, the sequence $y_n=Q_{N,\lambda}=A_N+\lambda Z_N$ satisfies
$$\log\operatorname{den}(y_n)\ \ge\ (L-1)\log N-O_\lambda(N^2\log N)
=\Omega\bigl((n!)^3\log(n!)\bigr),$$
hence $\log\operatorname{den}(y_n)/(n\log n)\to\infty$. Consequently $y$ satisfies no fixed-order linear recurrence with rational-function coefficients; in particular it is not in the finite-block class of 08A.

**Proof.** From bridge08, $\operatorname{den}(Z_N)\ge S_{2L}/S_L\ge N^{L-1}$ and $\operatorname{den}(A_N)$ divides $\prod_{j=1}^N(1+jN)\,(N+1)^{N^2}(N^2)!$, so $\log\operatorname{den}(A_N)\le O(N^2\log N)$. Since $Z_N=(Q_{N,\lambda}-A_N)/\lambda$,
$\operatorname{den}(Z_N)\le |\lambda|\operatorname{den}(Q_{N,\lambda})\operatorname{den}(A_N)$, giving the displayed lower bound. Any sequence in a finite sum of 08A-blocks is annihilated by a fixed-order recurrence over $\mathbb Q(n)$ (apply $\sigma^0,\dots,\sigma^D$ in a $D$-dimensional $\mathbb Q(n)$-space), contradicting Lemma 4.1. $\square$

*Scope and gap.* For $\lambda\ne0$ this is a complete algebraic exclusion, independent of any continuity question. For $\lambda=0$, the bridge only gives an upper bound on $\operatorname{den}(A_N)$; a matching lower bound is not proved there and is left open by this argument. Also, a fixed-$L$ Faulhaber block cannot contain the diagonal family, because its degree $L+1=N^3+1$ and recurrence coefficients depend on $N=n!$; the difference operator in $N$ does not preserve a fixed $L$.

## 5. Exact diagonal asymptotics: where $\lambda$ enters (PROVEN)

**Proposition 5.1.** Let $N\ge2$ and $L=N^3$. Then
$$S_L(N)=N^L\bigl(1+O(e^{-L/N})\bigr)=N^L\bigl(1+O(e^{-N^2})\bigr),$$
and similarly $S_{2L}(N)=N^{2L}(1+O(e^{-2N^2}))$. Hence
$$\frac{S_L(N)}{S_{2L}(N)}=N^{-L}\bigl(1+O(e^{-N^2})\bigr),$$
$$Z_N=-\frac1L+\frac{N^{-L}}{L}\bigl(1+O(e^{-N^2})\bigr)
=-N^{-3}+N^{-N^3-3}\bigl(1+O(e^{-N^2})\bigr),$$
$$Q_{N,\lambda}=A_N-\lambda N^{-3}+\lambda N^{-N^3-3}\bigl(1+O(e^{-N^2})\bigr).$$

**Proof.** Write $j=N-k$:
$S_L(N)=N^L\sum_{k=0}^{N-1}(1-k/N)^L$. For $k\ge1$, $(1-k/N)^L\le e^{-kL/N}$, so the tail is bounded by $\sum_{k\ge1}e^{-kL/N}=e^{-L/N}/(1-e^{-L/N})=O(e^{-L/N})$ when $L/N=N^2\to\infty$. Same for $2L$. The formulas follow from $Z_N=(S_L/S_{2L}-1)/L$. $\square$

*Caution.* The fixed-$L$ expansion $S_L(X)/S_{2L}(X)\sim\frac{2L+1}{L+1}X^{-L}$ is valid for fixed $L$, $X\to\infty$, but **not** on the diagonal $L=N^3\gg X=N$; there the sum is endpoint-dominated and the correct asymptotic is $N^{-L}$, not $\frac{2L+1}{L+1}N^{-L}$. This was checked numerically for $N=2,3,4$ (relative error $3.9\cdot10^{-3}$, $1.76\cdot10^{-5}$, $1.01\cdot10^{-8}$ matching $O(e^{-N^2})$).

Thus $\lambda$ is exactly the coefficient of the $N^{-3}$ term in $Q_{N,\lambda}$ (up to a super-exponentially small correction). Removing $\lambda$ canonically is equivalent to prescribing that third-order coefficient canonically. Nothing in the fixed-exponent power-sum data does so; this overlaps with the independent asymptotic-renormalization direction A8.

## 6. Comparison with rigidity08 (08A) and exact gaps

1. **08A hypotheses.** $y$ lies in a finite sum of triangular blocks over $K=\mathbb Q(n)$ with diagonal $R\in K^\times$, and $y$ is continuous on $\mathbb Z_p$ for almost all $p$; conclusion: $y$ is eventually polynomial. Fixed-$L$ $S_L+c$ lies in $K$ and passes the hypothesis for almost all $p$ whenever $c\in\mathbb Q$; 08A says nothing about the value of $c$.
2. **Ratio observables.** $R_L\in K\subset\mathcal C$ but is non-polynomial and violates continuity at infinitely many $p$; this shows the continuity hypothesis is essential even for the trivial diagonal block $R=1$, and explains why passing to ratios does not create rigidity.
3. **Diagonal family.** $Q_{N,\lambda}$ ($\lambda\ne0$) fails the algebraic hypothesis itself (Theorem 4.2): super-exponential denominators exclude membership in every fixed finite difference module, a fortiori in 08A's class. So one cannot invoke 08A on $Q_{N,\lambda}$ to force $\lambda$.
4. **Gap / next step.** A canonical removal of $\lambda$ requires an independent normalization: either (i) a finite-point boundary condition $f(0)=0$ in a genuine fixed-exponent realization of the arithmetic object, or (ii) a geometric/arithmetic compatibility condition that fixes the $N^{-3}$ coefficient of $Q_{N,\lambda}$. The present fixed-exponent data contains neither; constructing such a realization and proving it forces the boundary/coefficient value is the open step. Separate real and $p$-adic limits alone cannot do it, as the $\lambda$-family in bridge08 shows.
