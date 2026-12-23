# A4 (m3): Mellin transforms, Bernoulli distributions, and normalization of the lambda coefficient

Status: self-contained derivation; local p-adic statements PROVEN, global statements labeled CONDITIONAL/OPEN. Conventions from `bridge08.md`, `precision08.md`, `local06.md` rechecked below.

## 1. The p-adic objects and their limits

Fix a prime $p$. Write $B_1(x)=x-\frac12$ for the first Bernoulli polynomial and $B_p=-p\Gamma_p'(0)$ as in 08C. Put
$$b_p:=\frac{B_p}{p-1}=-\frac{\Gamma_p'(0)}{1-1/p}\in\mathbb Q_p .$$
From 08C/08D, for $N=n!$ and for every fixed prime $p$,
$$A_N\longrightarrow 0\quad(\mathbb Q_p),\qquad Z_N\longrightarrow b_p\quad(\mathbb Q_p),$$
while $Z_N\to0$ in $\mathbb R$ (in fact $-1/L\le Z_N\le0$). Hence
$$Q_{N,\lambda}=A_N+\lambda Z_N\longrightarrow \gamma\ (\mathbb R),\qquad
Q_{N,\lambda}\longrightarrow \lambda b_p\ (\mathbb Q_p).\tag{1}$$
The only dependence on $\lambda$ in (1) is the scalar $\lambda$ in front of the $p$-adic vector $(b_p)_p$.

Numerical certificate: 08C/06A gives $B_2\equiv3883981006\pmod{2^{32}}$, so $B_2\ne0$ and $b_2\ne0$. Thus the $p=2$ coordinate alone detects every nonzero rational $\lambda$. (This fixes no canonical nonzero value of $\lambda$; it only shows the map $\lambda\mapsto(\lambda b_p)_p$ is injective.)

## 2. Mellin conventions

For a $p$-adic measure (or bounded distribution) $\mu$ on $\mathbb Z_p^\times$, a continuous character $\chi:\mathbb Z_p^\times\to\mathbb C_p^\times$, and $s$ in a small $p$-adic disc, use the standard decomposition
$$x=\omega(x)\langle x\rangle,\qquad \langle x\rangle\in 1+p\mathbb Z_p\ (p\ {\rm odd}),\qquad
\langle x\rangle\in1+4\mathbb Z_2\ (p=2),$$
and put
$$M_\mu(\chi,s):=\int_{\mathbb Z_p^\times}\chi(x)\langle x\rangle^s\,d\mu(x).\tag{2}$$
Then
$$M_\mu(\chi,0)=\int\chi\,d\mu,\qquad
\partial_sM_\mu(\chi,0)=\int\chi(x)\log_p\langle x\rangle\,d\mu(x).\tag{3}$$
(For trivial $\chi$, $\log_p\langle x\rangle=\log_p x$ with $\log_p p=0$.) The essential point is linearity:
$$M_{c\mu}(\chi,s)=c\,M_\mu(\chi,s)\qquad(c\in\mathbb Q_p).\tag{4}$$
Thus Mellin transforms and all distribution relations are homogeneous of degree $1$ in the measure. They cannot by themselves select a nonzero scalar; a normalization must fix one value, and the chosen value is an external convention.

## 3. Bernoulli distribution: exact conventions and nonuniqueness

Define, for $p$ prime, $n\ge0$ and $0\le a<p^n$,
$$\mu_{p,1}(a+p^n\mathbb Z_p):=B_1\!\left(\frac a{p^n}\right)=\frac a{p^n}-\frac12.\tag{5}$$
(For order $k$ the standard formula is $p^{n(k-1)}B_k(a/p^n)$; for $k=1$ the exponent is $0$.)

**Lemma 1 (PROVEN).**
1. The values (5) satisfy finite additivity:
   $$\mu_{p,1}(a+p^n\mathbb Z_p)=\sum_{b=0}^{p-1}\mu_{p,1}(a+bp^n+p^{n+1}\mathbb Z_p).\tag{6}$$
   Indeed, with $x=a/p^n$, (6) is $\sum_{b=0}^{p-1}B_1((x+b)/p)=B_1(x)$.
2. $|\mu_{p,1}(a+p^n\mathbb Z_p)|_p\le1$; hence $\mu_{p,1}$ is a bounded $p$-adic measure.
3. Its total mass is
   $$\mu_{p,1}(\mathbb Z_p)=B_1(0)=-\frac12,\qquad
   \mu_{p,1}(\mathbb Z_p^\times)=\sum_{a=1}^{p-1}\left(\frac ap-\frac12\right)=0.\tag{7}$$
   Both formulas are independent of $p$ (the second because $\sum_{a=1}^{p-1}a/p=(p-1)/2$).
4. For every $c\in\mathbb Q_p$, $c\mu_{p,1}$ satisfies (6), has total mass $-c/2$, and unit mass $0$.
5. The distribution relation (6) alone is far from unique: the Dirac distribution $\delta_0$ (value $1$ on every ball containing $0$, $0$ otherwise) also satisfies (6). Consequently
   $$\mu_{p,1}^+:=\mu_{p,1}+\delta_0\tag{8}$$
   satisfies (6), has total mass $+1/2$, and unit mass $0$. Equivalently, choosing the endpoint convention $B_1(0)=+1/2$ instead of $B_1(0)=-1/2$ flips the sign of the total mass while preserving additivity. Any normalization based on total mass must first fix this endpoint convention.

The explicit proportionality condition $\mu=c\mu_{p,1}$ is much stronger than (6). If one imposes it and normalizes total mass to $1$, one gets $c=-2$, a rational number independent of $p$. So the standard Bernoulli measure of order one does admit a canonical scale. The problem is that this scale is attached to the *mass* $M_\mu(\chi,0)$ at $\chi=1$, not to the constant $b_p$ of (1). For the untwisted measure, $M_{\mu_{p,1}}(1,0)=0$ by (7), and its first Mellin derivative is a different $p$-adic number; the corpus contains no identity equating either with $b_p$. Twisting by a nontrivial character $\chi$ produces the mass
$$\int_{\mathbb Z_p^\times}\chi\,d\mu_{p,1}
 =\sum_{a=1}^{p-1}\chi(a)\left(\frac ap-\frac12\right)
 =\frac1p\sum_{a=1}^{p-1}a\chi(a),\tag{9}$$
which is a generalized Bernoulli-type number depending on $p$ and $\chi$ (in particular not a fixed rational constant as $p$ varies).

## 4. What a Mellin/distribution normalization can and cannot force

**Criterion (PROVEN, purely linear).** Suppose that at each prime $p$ one represents the local limit (1) as a Mellin value
$$\lambda b_p=\lambda L_p,\qquad L_p\in\mathbb Q_p,\tag{10}$$
where $L_p$ is either $M_{\mu_p}(\chi,0)$ or $\partial_sM_{\mu_p}(\chi,0)$ for some chosen base distribution $\mu_p$; the factor $L_p=1$ is allowed by choosing $\mu_p$ with that Mellin value. Let $C_p\in\mathbb Q_p$ be a prescribed normalization target. Then
$$\lambda L_p=C_p\ \hbox{ for every }p
\quad\Longleftrightarrow\quad
\lambda=\frac{C_p}{L_p}\ \hbox{is independent of }p.\tag{11}$$
In particular:
- If $C_p=C\in\mathbb Q^\times$ is a *uniform* nonzero target (e.g. total mass $1$), then a rational solution exists iff $L_p/C$ is a single rational number independent of $p$.
- For $L_p=b_p=B_p/(p-1)$ (the Morita normalization), this says
  $$B_p=\frac{p-1}{\lambda}C\quad\hbox{for every }p,\tag{12}$$
  a simultaneous rationality and cross-prime linear relation among all $p$-adic Euler constants $B_p$. No such relation is proved in the supplied corpus, and distribution relations are $p$-local and linear, so they cannot imply (12).
- If $C_p=0$ for all $p$, then $\lambda=0$ is the unique solution (using $b_2\ne0$). This is the zero distribution; it selects the member $A_N$ with all finite-place limits zero. It is canonical only in the trivial sense that $0$ is the origin of the vector space, not because a nontrivial distribution normalization is satisfied.
- If one instead deliberately takes the $p$-dependent target $C_p=b_p$, then (11) gives $\lambda=1$. This is exactly the choice of matching the Morita vector $(b_p)_p$; it imports the p-specific constants $B_p$ and is not a consequence of any distribution relation or of a single uniform rational normalization.

**Consequence for Bernoulli measures (PROVEN conditional form).** Using the standard measure (5) and normalizing its total mass to $1$ fixes its scalar $c=-2$ independently of $p$, but its Mellin value is then $-2M_{\mu_{p,1}}(\chi,s)$; at $\chi=1,s=0$ this is $1$, independent of $p$. Matching this to $\lambda b_p$ at all $p$ would require $\lambda b_p=1$ for every $p$, i.e. $\lambda=(p-1)/B_p$, which is a single rational only under the unproved relation (12). With the convention (8) the target is $-1$ and the same conclusion holds. Twisted masses (9) are $p$-dependent themselves, so normalizing them to a fixed rational again produces a $p$-dependent candidate for $\lambda$.

## 5. Morita Gamma: what is canonical locally

Morita's $\Gamma_p$ is uniquely characterized by $\Gamma_p(0)=1$, the finite-difference rules on $p\mathbb Z_p$ and $\mathbb Z_p^\times$, and local analyticity. Hence $\Gamma_p'(0)$ and $B_p=-p\Gamma_p'(0)$ are canonical $p$-adic constants; no free parameter occurs in a single local Morita distribution. Thus, at a fixed $p$, requiring the limiting value to be the canonical Morita constant $b_p$ forces $\lambda=1$ (and $p=2$ already suffices because $b_2\ne0$). This is a genuine *local* uniqueness statement. It is not a global removal of $\lambda$: the real place sees $\gamma$ independently of $\lambda$ (since $Z_N\to0$ in $\mathbb R$), while each finite place sees its own canonical constant $b_p$, and no distribution law on $\mathbb Z_p$ compares different primes or compares with the archimedean limit. Choosing $\lambda=1$ merely aligns the family with the already-given Morita vector; choosing $\lambda=0$ gives the zero vector; both are compatible with the real asymptotics.

## 6. Explicit gaps

1. **Gap G1 (cross-prime relation).** One needs a proof of (12) for some rational $\lambda,C$, i.e. a relation among the $p$-adic constants $B_p=-p\Gamma_p'(0)$ for all primes $p$. Distribution/Mellin theory is local at each $p$ and cannot produce it. This is the exact arithmetic obstruction.
2. **Gap G2 (Mellin identification).** Even if one wants to identify $b_p$ with a derivative/integral of the standard Bernoulli measure $\mu_{p,1}$ or a twist, one must prove the corresponding $p$-adic identity (Leopoldt/Diamond-type formula) rather than assume it; the present corpus only supplies the Morita limit, not such an identification. Any such identity would still be linear and subject to (11).
3. **Gap G3 (endpoint/normalization ambiguity).** The total mass of the standard order-one Bernoulli distribution is $-1/2$ with $B_1(0)=-1/2$ and $+1/2$ after adding $\delta_0$; this changes the sign of any mass normalization. This is not a proof of anything about $\gamma$; it shows the normalization must be stated explicitly.

**Conclusion.** Distribution relations and Mellin transforms are homogeneous and $p$-local. They prove nonuniqueness up to local scalar and reduce any canonical global fixing of $\lambda$ to the cross-prime rationality relation (12). The only unconditional global selections are the degenerate $\lambda=0$ (zero finite-place distribution) and the tautological $\lambda=1$ (match the Morita vector $b_p$). No distribution-law argument alone eliminates the free parameter or links $\gamma$ to a rigid global arithmetic object.
