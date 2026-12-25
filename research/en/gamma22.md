> [中文](../gamma22.md) | English

# Round 22 — Polynomial relations and Euler factorial series

**No irrationality proof for Euler's constant.** The direction proved here goes from finite places to the real place. The converse remains conjectural. These are internal proofs without a priority claim. Dependencies run from [21A](gamma21.md) through 22A, 22B and 22C.

## 22A. Polynomial rigidity (proved)

Take finitely many D-finite integral Taylor kernels $B_i=\sum b_{in}t^n$ of positive radius continuing analytically along the nonnegative ray. Use vectors with entries $S_{ip}=\sum n!b_{in}$ and $S_{i\infty}=\int_0^\infty e^{-t}B_i(t)dt$. For any rational polynomial $P$,
$$
\sum_{p:P(S_p)\ne0}\frac{\log p}{p-1}<\infty
\quad\Longrightarrow\quad P(S_p)=0\ (\forall p),\qquad P(S_\infty)=0.
$$
Clear denominators and put $d=\max(1,\deg P)$. Integrality can fail after multiplication. Two copies of $1+t$ give normalized quadratic coefficient $1/2$.

Write $a_n=[x^n]P(\sum n!b_{in}x^n:i)$ and $B=\sum a_nt^n/n!$. For a monomial of degree $k>0$ the corresponding kernel is $D^{k-1}(B_{i_1}*\cdots*B_{i_k})$ by integration of monomials, with $f*g(t)=\int_0^t f(u)g(t-u)du$. Constants give constant kernels. The original kernels are G-functions, hence of moderate growth at infinity together with fixed derivatives by regular singularity. Segment convolution is analytic near compact positive segments and differentiation under the integral with boundary terms preserves polynomial growth. The convolution vanishes to order at least $k-1$ at zero. Integration by parts and Fubini therefore give the product rule for real values. Total degree regrouping works locally since at least one index grows. D-finiteness follows from formal product closure and termwise multiplication by the P-recursive sequences $n!$ and $1/n!$ (take tensor products of finite shift spaces).

Put $L_n=\operatorname{lcm}(1,\ldots,n)$ and $A_n=\sum_{j<n}a_j$. For indices summing to $n$ the multinomial coefficient divides $L_n^{d-1}$ by Legendre's formula, since each floor difference is at most $d-1$. For larger totals shrink indices to total $n$ to lower factorial valuations. Hence
$$
v_p(P(S_p)-A_n)\ge v_p(n!)-(d-1)\lfloor\log_p n\rfloor .
$$
The zero-initial solution of $g-g'=B$ has coefficients $-A_n/n!$. Its common denominator through $N$ divides
$$
L_N^{d-1}\prod_{p:P(S_p)\ne0}p^{v_p(N!)}.
$$
This grows at most exponentially by $\log L_N=O(N)$ and the assumed sum. Analyticity near zero, D-finiteness and rational coefficients now give all G-function conditions.

For each fixed prime the coefficients of $g+P(S_p)e^t$ have valuations bounded below by $-O_p(\log(n+2))$. Clear denominators in the minimal operator $T$ of $g$. By [regular singularity](https://arxiv.org/pdf/2012.11005#page=7), $Te^t=R(t)e^t\ne0$ (take the identity if $g=0$). Finite differentiation multiplies by integers and shifts indices by fixed amounts, so polynomial differential operators preserve the lower bound. Yet the resulting coefficients equal $P(S_p)Q(n)/n!$ for a nonzero rational polynomial $Q$. Its ordinary size after clearing denominators gives $v_p(Q(n))=O_p(\log n)$ eventually. A nonzero local value would give $-n/(p-1)+O_p(\log n)$, impossible. Finally $e^{-t}g(t)\to0$ gives the real conclusion.

## 22B. Several Euler factorial series (proved)

For distinct positive integers $m_i$ set $U_p(m)=\sum_{n\ge0}n!(-m)^n$. Every nonzero rational polynomial satisfies
$$
\sum_{p:P(U_p(m_1),\ldots,U_p(m_r))\ne0}\frac{\log p}{p-1}=\infty .
$$
This gives no algebraic independence at a specified prime. Rescale variables by nonzero rationals to use $K_a=1/(t+a)$ with $a=1/m$, corresponding to $mU_p(m)$. Nonzero constants are immediate. Assuming summability makes the primitive in 22A a G-function.

For a nonempty multiset $M$ write $C_M$ for the convolution of its kernels. The integration variables sum to $t$, giving for length at least two
$$
(t+\sum_{a\in M}a)C_M(t)=\sum_{i\in M}\int_0^t C_{M\setminus\{i\}}(u)du
$$
with occurrences counted separately. Possible singularities occur only at negatives of nonempty subset sums.

Choose the smallest parameter $a$ among terms still having at least two factors. For these terms the counterclockwise branch difference about $-a$, approached from the right, is
$$
\Delta C_M(t)=2\pi i\,\mathrm{mult}_M(a)\,C_{M\setminus\{a\}}(t+a)
$$
with zero understood for absent $a$. For length two use the logarithm increment. Inductively the integrands on the right of the recurrence have at worst an analytic term plus an analytic multiple of a logarithm there. The primitive differences therefore tend to zero there. Integrate the inductive differences starting at $-a$. Counting a distinguished occurrence of $a$ and then all other entries gives the recurrence for the remaining multiset at $t+a$. The denominator is nonzero there. This also establishes the local logarithmic form inductively.

Apply this difference to both sides of $g-g'=B$. Constants and singleton rational terms disappear. Derivatives commute with continuation. All surviving terms acquire the same translation and retain their original derivative orders. Repeat at the nearest point for nonsingletons adjusted by the accumulated translation, detouring around singleton poles and extraneous operator singularities. Deleting a specified entry is injective among multisets containing it. At least one term survives, and maximum length decreases. Eventually only distinct translated singleton derivatives remain. Each has form $cD^j(1/(t+b))$, $c\ne0$, with residue $ce^b$ after multiplication by $e^{-t}$. One more loop around one such pole produces a nonzero multiple of $e^t$ in the primitive. Every iterated difference satisfies the same regular singular operator, a contradiction.

**Check for a square.** For $K=1/(1+t)$, $C_2=2\log(1+t)/(t+2)$ is meromorphic near $-2$ on each local branch. Looping directly there need not change the kernel. Instead $\Delta_{-1}DC_2=4\pi i D(1/(t+2))$. Write $w=\Delta_{-1}g$ for this monomial. Then $(e^{-t}w)'=-e^{-t}\Delta_{-1}DC_2$, so $\Delta_{-2}w=-2\pi i\,4\pi i\,e^2 e^t$. The contradiction comes from exponential growth at infinity, not the local logarithm.

## 22C. Conditional consequence

A converse sending real polynomial zeros to local zeros outside a summable exceptional set would imply real algebraic independence by 22B. Even $m=1$ involves the Euler–Gompertz constant. No such converse or polynomial encoding of $\gamma$ has been obtained. Even given $\gamma=Q(U_\infty)$ for nonconstant rational polynomial $Q$, one would still need the converse for $Q-r$ with rational $r$.

## 22D. Controls and limits

The controls $1/2,\sqrt2,\sqrt[3]2$ satisfy $2X-1,X^2-2,X^3-2$ respectively. The theorem excludes universal local relations of these types on the specified vectors but cannot exclude real algebraic controls. The constant kernel 1 satisfies $X-1$ everywhere. The pole structure matters. The unrestricted complex shift from Round 21 remains a control.

## Literature and checks

[Bertrand, Chirskii and Yebbou](https://www.numdam.org/item/AFST_2004_6_13_2_241_0.pdf) study effective nonvanishing for global relations on Euler-type series. [Euler's factorial series and global relations](https://arxiv.org/abs/1703.02633) uses Padé approximations. The present argument uses the G-function criterion and successive branch differences. No comparison of optimal bounds or claim of priority is made. [Tests](../lift22.py) cover 69 multisets through degree four and order 32, including $1/2+1/3+1/6=1$. [Output](../lift22.txt) checks finite arithmetic and the recurrence only.

**Adversarial review.** All ten Open Math OS tasks completed. A supported the previous exceptional-set argument. B and H questioned closure and the local loss, addressed by the explicit bounds in 22A. C, G, I and J challenged the monodromy argument. To specify the dependency, take the homogeneous minimal operator $T$ of the original $g$ from 22A. Its rational coefficients are single-valued, so continuation along any permitted loop commutes with $T$. Thus $T\Delta_k\cdots\Delta_1g=0$ by linearity, regardless of the arithmetic of the continued branches. For the last loop the difference equals $-2\pi i\operatorname{Res}(e^{-t}B_{\rm last})e^t$. This forces $Te^t=0$, excluded by 22A. D, E and F supplied no verified direct encoding, counterexample to 22A or real converse. The responses to objections are the author's arguments, without subsequent panel approval or formal verification.
