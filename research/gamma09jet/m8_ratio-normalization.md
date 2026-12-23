# m8 audit: ratio $H(s,2)/H(s,1)$ (claim 6)

## Verdict

**Proved (modulo the differentiability/interpolation at $s=0$ asserted in claim 1).**
With $u_p=1-1/p$,
\[
R_p(s):=\frac{H_p(s,2)}{H_p(s,1)},\qquad R_p(0)=1,\qquad R_p'(0)=\frac1{u_p}=\frac p{p-1}.
\]
The sign is **plus**.  Over $\mathbb R$,
\[
R_\infty(s):=\frac{H_\infty(s,2)}{H_\infty(s,1)},\qquad R_\infty(0)=1,\qquad R_\infty'(0)=1.
\]
Thus the difference $1$ versus $1/u_p$ is **not a contradiction**.  It is the forced normalization effect of $H_p(0,x)=u_p$ versus $H_\infty(0,x)=1$.  It also gives neither a transfer to $\gamma$ nor a no-go: the ratio difference cancels the common derivative $\psi(1)=-\gamma$ (respectively $H_p'(0,1)$).  Hence ratio (6) is insensitive to the very constant under discussion and is only a consistency check.

## 1. Real side (proved)

For integer $x=2$, the Hurwitz zeta identity $\zeta(z,2)=\zeta(z)-1$ gives
\[
H_\infty(s,2)=-s\zeta(1-s,2)=-s(\zeta(1-s)-1)=H_\infty(s,1)+s.
\]
Consequently
\[
R_\infty(s)=1+\frac{s}{H_\infty(s,1)},\qquad
H_\infty(0,1)=1,
\]
so $R_\infty(0)=1$ and $R_\infty'(0)=1$.  Equivalently,
\[
H_\infty'(0,2)-H_\infty'(0,1)=\psi(2)-\psi(1)=(-\gamma+1)-(-\gamma)=1.
\]
This calculation is independent of the value of $\gamma$; it would be $1$ for any constant in $\psi(1)$.

## 2. $p$-adic moment difference (proved from the displayed distribution formula)

The Volkenborn measure of $x+p^n\mathbb Z_p$ is $p^{-n}$, so translation-invariant mass of $\mathbb Z_p$ is $1$, mass of $p\mathbb Z_p$ is $1/p$, and for every $x\in\mathbb Z_p$
\[
H_p(0,x)=\int_{\mathbb Z_p}\mathbf 1_{x+t\in\mathbb Z_p^\times}\,dt
=1-\frac1p=u_p\ne0\quad\text{in }\mathbb Q_p.
\]
Let $k>0$ be a multiple of $p-1$ (and even when $p=2$).  For $x=1$,
$a_p(1)=p-1$ and $(1+a_p(1))/p=1$, hence
\[
H_p(k,1)=(1-p^{k-1})B_k(1).
\]
For $x=2$, one has $a_p(2)=p-2$ if $p>2$, and $a_2(2)=0$; in both cases
$(2+a_p(2))/p=1$ (also when $p=2$). Therefore
\[
H_p(k,2)=B_k(2)-p^{k-1}B_k(1).
\]
Using $B_k(2)-B_k(1)=k\,1^{k-1}=k$ for $k\ge1$,
\[
\boxed{\,H_p(k,2)-H_p(k,1)=k\,}\qquad(k\ge1).
\]
This holds for every prime $p$, including $p=2$.  For $k=0$ both sides of the difference are $u_p-u_p=0$, so the difference formula also holds at $0$.

Choose any sequence of admissible positive $k_n\to0$ in $\mathbb Z_p$ (for example $k_n=(n!)^3$, or $k_n=(p-1)p^n$, with even terms at $p=2$).  Assuming $H_p(s,x)$ is differentiable at $s=0$,
\[
H_p'(0,2)-H_p'(0,1)
=\lim_n\frac{H_p(k_n,2)-H_p(k_n,1)}{k_n}
=\lim_n\frac{k_n}{k_n}=1.
\]
Equivalently, directly from the moment values,
\[
\frac{R_p(k_n)-1}{k_n}
=\frac{H_p(k_n,2)-H_p(k_n,1)}{k_n\,H_p(k_n,1)}
=\frac1{H_p(k_n,1)}\longrightarrow \frac1{u_p},
\]
since $\lim_n H_p(k_n,1)=H_p(0,1)=u_p$.

Now $H_p(0,2)=H_p(0,1)=u_p$, so the quotient rule gives
\[
R_p'(0)
=\frac{H_p'(0,2)H_p(0,1)-H_p(0,2)H_p'(0,1)}{H_p(0,1)^2}
=\frac{H_p'(0,2)-H_p'(0,1)}{u_p}
=\frac1{u_p}.
\]
There is no sign ambiguity: the difference of moments is $+k$, hence the derivative difference and $R_p'(0)$ are positive.

## 3. Why this is not a contradiction, and what it does/does not obstruct

Both sides have the same structural formula: if $H(s,2)-H(s,1)=s$, then
\[
\frac{H(s,2)}{H(s,1)}=1+\frac{s}{H(s,1)},\qquad
\left.\frac{d}{ds}\frac{H(s,2)}{H(s,1)}\right|_{s=0}
=\frac1{H(0,1)}.
\]
Over $\mathbb R$, $H_\infty(0,1)=1$, giving $1$.  Over $\mathbb Q_p$, the unit-measure normalization gives $H_p(0,1)=u_p$, giving $1/u_p$.

* **Not a contradiction.**  It is exactly what the two different normalizations predict.
* **Normalization mismatch, not a no-go.**  Rescaling $H_p$ by $u_p^{-1}$ makes $H_p(0,x)=1$ but leaves the ratio $R_p$ (and $R_p'$) unchanged; it changes the moment difference to $k/u_p$.  The factor $u_p$ in the denominator is unavoidable and is not an error.
* **No transfer and no obstruction to a $\Gamma_p'\!\leftrightarrow\gamma$ question.**  The derivative of $R$ uses only the difference of the two $x$-values: $\psi(2)-\psi(1)=1$ over $\mathbb R$, and $H_p'(0,2)-H_p'(0,1)=1$ over $\mathbb Q_p$.  It cancels the common derivative and therefore contains neither $\gamma$ nor $\Gamma_p'(0)$.  Equating $R_\infty'(0)=1$ with $R_p'(0)=1/u_p$ is an invalid identification of differently normalized $p$-adic and real functions, not a theorem and not a contradiction.

## 4. Special cases: $p=2$ and $x=1$

At $p=2$, the analytic decomposition is
\[
\mathbb Z_2^\times=\{\pm1\}\times(1+4\mathbb Z_2),\qquad
\langle u\rangle=\operatorname{sgn}_4(u)\,u\in1+4\mathbb Z_2,
\]
where $\operatorname{sgn}_4(u)=+1$ for $u\equiv1\pmod4$ and $-1$ for $u\equiv3\pmod4$.  For every positive even $k$, $\langle u\rangle^k=u^k$, so the Volkenborn moments above are unchanged.  Here $u_2=1/2$, nonzero in $\mathbb Q_2$, and
\[
R_2'(0)=\frac1{u_2}=2.
\]
The special $x=1$ is harmless: $a_2(1)=1$, $(1+a_2(1))/2=1$, and $H_2(0,1)=1/2\ne0$.  If one fails to remove the sign character at $p=2$, the integrand $u^s$ is not an analytic function of $s\in\mathbb Z_2$ on all of $\mathbb Z_2^\times$; the even moments would still hold, but the derivative statement would require the sign-stripped definition.  This is a regularity convention, not a failure of the displayed formulas.

## 5. Small exact checks

Using $H_p(k,x)=B_k(x)-p^{k-1}B_k((x+a_p(x))/p)$:

| $p$ | $k$ | $H_p(k,1)$ | $H_p(k,2)$ | $H_p(k,2)-H_p(k,1)$ | $1/u_p$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | $-1/6$ | $11/6$ | $2$ | $2$ |
| 2 | 4 | $7/30$ | $127/30$ | $4$ | $2$ |
| 3 | 2 | $-1/3$ | $5/3$ | $2$ | $3/2$ |
| 3 | 6 | $-121/21$ | $5/21$ | $6$ | $3/2$ |
| 5 | 4 | $62/15$ | $122/15$ | $4$ | $5/4$ |

All differences equal $k$, including $p=2$.

## 6. Caveat

The derivative conclusion is conditional on existence of the $p$-adic interpolation/differentiation of $H_p(s,x)$ at $s=0$ (the issue of claim 1): if $H_p$ were not differentiable, $R_p'(0)$ would simply be undefined.  The moment identity $H_p(k,2)-H_p(k,1)=k$ is exact regardless, and any putative homogeneous/periodic ambiguity in individual derivatives cannot change this difference, since the difference is fixed on the sequence $k_n\to0$ (equivalently by the quotient values $1/H_p(k_n,1)$).  Claim (2)'s Morita-$\Gamma_p$ identity is a separate question not verified in this report.
