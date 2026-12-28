> [中文](../gamma39.md) | English

# Round 39 — Synthetic arithmetic cohomology, compatibility and nonvanishing

**Irrationality remains open.** Proofs below use [Round 38](gamma38.md). The synthetic comparison is conditional on the cited preprints. This is a research draft without a priority claim.

Write $S=\log m!$, $T=(xy)^{2m}[(1-x)(1-y)]^m$. For $T,xT,xyT$ use the coefficients of $e\int_{[0,1]^2}P e^{-xy}=A(e\gamma+\delta)+Be+C$, dividing each row by its content. Here $\delta=\int_0^\infty e^{-t}/(1+t)\,dt$. Let V have columns A,B,C and determinant D. Take $\Delta,R,Z$ from pair 01 in the cyclic vectors $A\times C,B\times A,B\times C$. We use $0<|D|\le e^{O(m)}$, $\Delta>eR>0$, $\log R,\log\Delta=2S+O(m)$ and $\eta=\Delta\gamma+Z+R\delta=e^{-S+O(m)}>0$.

## A. Exact alternative

Let $x=R\delta$. A reduced Dirichlet choice $1\le k\le K=\lfloor e^{S/2}\rfloor$, $|u-kx|\le1/K$ gives $L=k\Delta\gamma+kZ+u=k\eta+u-kx\to0$. The reduced denominator of $-(kZ+u)/(k\Delta)$ is divisible by k. Unbounded k would suffice. Under $\gamma=a/b$ reduced, $L=0$ eventually, so $u/k=x-\eta$ has denominator $b/\gcd(b,\Delta)$ and $\{bx\}=b\eta$. By Legendre this is a convergent, with next denominator between $1/(k\eta)-k$ and $1/(k\eta)$.

Failure of every subsequence with $0<u-kx\to0$, $1\le k\le e^{(1-\epsilon)S}$ for some fixed $0<\epsilon<1$, is equivalent to eventual $\{Bx\}\le e^{-S+o(S)}$ for one fixed positive integer B. Indeed, take consecutive Farey neighbors $a/b\le x<c/d$ at order $K=\lfloor e^{(1-\epsilon)S}\rfloor$, translating by the integer part. Use x itself on the left at a node. Then $bc-ad=1$, $b+d>K$. The minimum strict upper linear error is $r=c-dx$: in this unimodular basis an upper fraction has positive right coefficient and nonpositive left coefficient by the denominator cap. Since $d(bx-a)+br=1$, failure bounds b for each fixed exponent. All such left neighbors eventually coincide with the one for $\epsilon=1/2$ by separation of bounded denominator fractions and $0\le x-a/b<1/(bd)$. Take B the lcm of the latter bounded denominators and use $\epsilon/2$ to absorb constants. Conversely $x=a'/B+\tau$ with $0\le k\tau=o(1)$ forces strict upper errors at least $1/B-o(1)$. Success gives $0<L\to0$. Neither route to nonvanishing has been closed.

## B. Compatibility and projection

For $M=((0,\Delta),(R,Z))$, the Smith factors are $s_1=\gcd(\Delta,R,Z)$ and $s_2=|\Delta R|/s_1$. In Smith coordinates the preimage of zero modulo g has coordinate steps $g/\gcd(g,s_i)$, hence index their product and a primitive point exactly when $g\mid s_2$. Two independent points with $|d|\le D_0,|u-d\delta|\le E$ require twice $D_0 E$ at least this index by determinants. Since $s_1\mid D$, a fixed compatible $g\ge e^{(1/2+\epsilon)S}$ allows at most one primitive positive-denominator direction when $D_0E=e^{o(S)}$. An upper approximation of error at most $e^{-3S+o(S)}$ and $d=e^{3S/2+o(S)}$ with such a common divisor would give $0<(d\eta+R(u-d\delta))/g\le e^{-\epsilon S+o(S)}$. Existence is open.

For reduced $a/b$, set $w=aA+bB$, $h=\gcd(w_0,w_1)$ and $k=\gcd(a\Delta+bZ,bR)$. Then $h\mid k$, $k/h\mid bD$. Indeed $w_0V_1-w_1V_0=(bR,-aR,a\Delta+bZ)$. After division by h its content divides D by the adjugate identity. Dropping the middle entry costs at most a factor b by coprimality.

## C/K. Sharp factorial cost per primitive direction

Allow any finite number of additional rows with integer multipliers of degree $O(m/\log m)$ and coefficient absolute sum $e^{O(m)}$, uniformly. Discard zero rows. Support lies in $[2m,4m]^2$. By the Round 38 moment formulas A is divisible by $(2m)!$, B by $(2m)!/L_{2m}$ with L the lcm through its index. The double difference congruence $C+A\sum_{j\ge0}(-1)^j j!\in(m!)^2\mathbb Z_p$ gives $(m!)^2\mid C$ at every prime. Thus content is at least $(m!)^2/L_{2m}$. Raw height is at most $(3m+O(m/\log m))!e^{O(m)}$ and integral at most $e^{O(m)}$. Primitive heights and integrals are at most $e^{S+O(m)}$ and $e^{-2S+O(m)}$. Replacing C by the integral column bounds every three-row determinant by $e^{O(m)}$.

For integer skew W with $A^tWB=0$, put $u=A^tWC,v=B^tWC$. Expansion gives
$$A_i v-B_i u=\sum_{j<k}W_{jk}\det(V_i,V_j,V_k).$$
Solve at i=0,1 using R. Thus $\max(|u|,|v|)\le e^{-S+O(m)}\sum_{j<k}|W_{jk}|$. Every integral nonzero multiple of a primitive pair has maximum norm at least that of the pair, so dividing out output content preserves the lower bound on the original weights. For a primitive direction $(p,q)$ the minimum upper-triangle absolute sum producing a nonzero multiple is $e^{S+O(m)}\max(|p|,|q|)$: cyclic weights $qA-pB$ on the first three rows give $(Dp,Dq)$. Nonzero coefficients need not give a nonzero real form. For three rows the elimination plane has normal $B\times A$ of content h dividing D, covolume $\|B\times A\|/h$, by completing the primitive normal pairing to one. Independent A,B bound both successive minima above by $e^{S+O(m)}$, and area gives matching lower bounds.

## D/J. First and second jets

See the [numbered source audit and four original PDFs](../m3_39.md). Paper I, 2.8–2.9 uses the forest hypothesis for the determinant formula. II, 1.5 has a degree cutoff, and 7.10 concerns Haar shifts. III, 48.4 requires compatible star data and truncations. No derivative of a density limit is used. Conditional on IV, 11.3 and 32.5 for the split torus, take the continuous harmonic representative
$$H(z)=\log|z\zeta(1+z)\prod_{p\in S_f}(1-p^{-1-z})/(1-p^{-1})|$$
where the quotient is taken inside each factor. The first cosine coefficient divided by the radius equals $\gamma+\sum_{p\in S_f}\log p/(p-1)$ by the Taylor series of the holomorphic logarithm. Curvature and center value alone allow adding $\Re(cz)$. The full open-set normalization matters. This gives no divisibility theorem.

Modulo g, lifting x in the kernel of M along $M+\epsilon N$ requires $My=-Nx$, so the extra index is the image size of $x\mapsto[Nx]$ in the cokernel. In Smith bases this map vanishes for all moduli iff each transformed entry $N_{ij}$ is divisible by $\gcd(s_i,s_j)$: test the smaller factor on the j-th basis vector, then apply Bézout entrywise to get $N=UM+MV$. Such changes are invertible first-order basis changes. Adding $b(z\zeta(1+z)-1)d\Delta$ to output two under $b\gamma=a$ gives just $N=aE_{21}M$.

Instead deform rows to $V_0+sV_2,V_1+tV_2$. Each minor F is affine with coefficients $F_{01},F_{21},F_{02}$. If a primitive input lifts modulo g through total degree two, the adjugate forces the product of the two affine minors for $\Delta,R$ to vanish: locally one input coordinate is a unit. This sees all coefficients including the mixed term. Gauss's lemma gives $g\mid h_\Delta h_R$ for their contents. Their coefficient cross product is a signed permutation of $DA$, hence $h_\Delta h_R\mid D\gcd(A_i)\mid D^2$. Conversely if $\gcd(g,s_1)=1$, a local unit pivot reduces the system to a unit and determinant times a unit, so the content condition suffices. No lifting hypothesis follows from rationality here.

## E. Pairwise Euler window bound

Fix m and $3m/2<i<j\le2m$. By [35A](gamma35.md), $c_i=\gcd(B_i,U_i)=\gcd(B_i,(i!)^2)$. Write $d_i=B_i/c_i,u_i=U_i/c_i$ and let $q_i$ be the denominator of $(d_iZ+u_iR)/(d_i\Delta)$. The positive integer $T_{ij}=(B_iU_j-B_jU_i)/(i!)^2$ starts at 0,1 as j runs from i and follows the Euler recurrence. Monotonicity of the fractions and the recurrence give $T_{ij}\le(5m)^{j-i-1}$. At primes dividing both reduced denominators, $v_p(B_l)=v_p(d_l)+2v_p(l!)$ for both indices. At these primes the numerator has valuation at least $2v_p(i!)+v_p(\gcd(d_i,d_j))$. At all other primes use integrality of T. Hence $\gcd(d_i,d_j)\mid T_{ij}$. Clearing denominators gives $d_l\mid Rq_l$, so $Rq_iq_j\ge B_iB_j/(c_ic_jT_{ij})$. Since $B_l\ge l!$,
$$\log(q_iq_j)\ge(2i/m-2)S-\log(c_ic_j)-O(m).$$
For fixed $0<\epsilon<1/2$, exclude $\log c_i>\epsilon S/2$, at most $O_\epsilon((m/\log m)^{3/4})$ indices by [36C](gamma36.md). At most one remaining index has $\log q_i\le(1/2-\epsilon)S$. Round 38 gives net log size $\log q_i-4\sqrt i+O(1)$. This does not settle the sequence $i=2m$.

**Sharper threshold with a different exception count.** Bound the uniform loss above by $Cm$. For fixed $K>0$, discard $\log c_l>Km$. The 36C sum divided by $Km$ removes at most $O_K(m^{3/4}(\log m)^{1/4})=o(m)$ indices. Among those retained, at most one satisfies
$$\log q_l\le S/2-(K+C/2+1)m.$$
Two such indices would give a sum at most $S-(2K+C+2)m$, below the lower bound $S-(2K+C)m$.

## Attribution and finite evidence

The user proposed the one-sided test, congruence lattice and deformation problem. Lead proofs include the Farey alternative, jet test, mixed-output bounds and Euler window. Open Math OS delivered 12 explorations, four syntheses and five reviews, followed by one targeted review (22 reports in total). XE checked the Euler bound and the direction construction and suggested the sharper threshold below. SB provided the projection lemma, SC the single-coordinate precursor. Review refined endpoint conventions, local units, row contents and the harmonic representative. The isolated zeta cutoff lacks denominator control, and the period route needs a conjecture. Rational controls can give zero forms. Nonvanishing for square and cube roots of two relies on independently known irrationality.

Run `python research/check39.py` from the repository root. Exact interval tests for m=3 through 30 found no consecutive repeated selected targets. Further checks cover moduli 2–20, projections, jets, fourth rows and Euler pairs. These are finite checks only. The fixed-denominator exception remains open.
