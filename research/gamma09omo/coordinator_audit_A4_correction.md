# Coordinator audit correction for `A4_m3_mellin_bernoulli.md`

`A4_m3_mellin_bernoulli.md` was written by m3 before the 8-minute cutoff but was **not submitted/accepted**; m3 timed out. Its central homogeneity observation is useful, but one stated lemma is false as written and must be corrected before citing the file.

## False claim

In Lemma 1(2) the report asserts
$$|\mu_{p,1}(a+p^n\mathbb Z_p)|_p=|B_1(a/p^n)|_p\le1,$$
and concludes that $\mu_{p,1}$ is a bounded $p$-adic measure. This is false. For example, with $p=2,n=2,a=1$,
$$\mu_{2,1}(1+4\mathbb Z_2)=B_1(1/4)=\frac14-\frac12=-\frac14,\qquad |-1/4|_2=4>1.$$
In general $|a/p^n|_p$ can be as large as $p^n$. Thus $\mu_{p,1}$ is an **unbounded distribution** (of finite order), not a bounded measure. Consequently the unregularized integral in display (2) cannot be treated as an ordinary measure integral for this distribution; a character twist or distributional regularization is needed.

## What survives

- The finite-additivity relation $\sum_{b=0}^{p-1}B_1((x+b)/p)=B_1(x)$ is correct.
- The total mass $\mu_{p,1}(\mathbb Z_p)=-1/2$ and unit mass $\mu_{p,1}(\mathbb Z_p^\times)=0$ are correct in the distributional sense.
- Adding a Dirac mass at $0$ changes the total mass by $1$ and illustrates endpoint-convention ambiguity.
- Mellin transforms/distribution relations are homogeneous of degree one in the distribution, so they cannot by themselves select a global scalar $\lambda$.
- The report's main conclusion remains a qualitative obstruction: $p$-local distribution laws do not compare different primes and do not by themselves relate $\gamma$ to the Morita vector $b_p=B_p/(p-1)$.

## Status

The global nonuniqueness conclusion is a heuristic/conditional obstruction until the distributional Mellin pairing is specified. The bounded-measure claim and any proof depending on it should not be cited.
