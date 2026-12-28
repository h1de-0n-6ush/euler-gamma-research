> [中文](../gamma40.md) | English · [Strategic audit of rounds 1–40](audit40.md)

# Round 40 — Persistent arithmetic resonance, recurrence rigidity and global nonvanishing

**Irrationality remains open.** We obtain a minimal recurrence, rule out separation in a specified class and reduce the problem to a polynomially bounded one-sided approximation test. We have no independent proof of infinitely many hits.

## Setup

Use the rows $T,xT,xyT$ with $T=(xy)^{2m}[(1-x)(1-y)]^m$. By [38T and 38Y](../lead38.md),
$$J(P)=e\int_{[0,1]^2}P e^{-xy}\,dx\,dy=A f+B e+C,\qquad f=e\gamma+\delta,\quad S=\log(m!).$$
Take column cross products $R=B\times A,\Delta=A\times C,Z=B\times C$ in order 12,20,01. Put $\eta=\Delta\gamma+Z+R\delta$, $E=\Delta-eR$, $H=Z+fR$. Primitive rows are divided by their individual contents. Tildes divide raw minors by $(m!)^4$. Hats and circles multiply the tildes by $L_{2m}^2$ and $L_{2m}$ respectively, where $L_j$ is the lcm through j. Multiplier caps depend on normalization.

## Theorems and proof outline

**I and IV.** [Formal integration by parts](../transfer40.md) gives a three-dimensional transfer T* and its normalized cofactor transfer W. Iterating the third observation row of W gives four rows whose signed maximal minors give a recurrence. [Minimality](../minimal40.md) follows by excluding rational invariant lines for both transfers. A hypothetical line gives a rational consecutive quotient. The two double-root branches fail at the next coefficient. For the remaining simple branches, divisibility by the cleared determinant leaves a constant or a linear polynomial coordinate, excluded by the two exact certificates. Duality excludes invariant planes. Thus every rational recurrence over $\mathbb Q(m)$ annihilating $\widetilde R_{01}$ also kills $\widetilde\eta_{01}$. Separately, if $\sum cR=0$ and $\sum|c|(|E|+|H|)<1$, both integral outputs vanish by integrality. Small total absolute eta alone does not give this hypothesis. [Mixed-index minors](../window40.md) also degenerate for subfactorial total weights and an index ratio bounded strictly below 3/2. General independent small outputs remain open.

**III.** For every fixed reduced $r=a/b$, write $h=\gcd(aA_0+bB_0,aA_1+bB_1)$ on primitive rows. The rational number $-(a\Delta+bZ)/(bR)$ approximates $f-re$ within $\exp(-3S+O_r(m))$ and has reduced denominator at most $bR/h$. By [30F](../gamma30.md) and [Fischler–Rivoal, Theorem 1](https://arxiv.org/abs/2312.12043), this irrational value of a rational-coefficient E-function at 1 has irrationality exponent two. Thus $\limsup\log h/S\le1/2$ unconditionally. [Local tests](../projection40.md) strip the common prime power before testing the projected slope. The bound does not cover varying parameters.

**II and 40Q.** Choose a signed X among $R^\circ_{01},R^\circ_{02},R^\circ_{12}+R^\circ_{01}$. Then
$$\gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
\text{infinitely many }m\text{ admit such }X,\quad k,u\in\mathbb Z,\quad
1\le k\le m^4,\quad 0\le u-kX\delta\le m^{-1/4}.$$
Adding the corresponding positive $k\eta^\circ$ gives a strictly positive vanishing integral form. Conversely, assume eventual failure. Take lower Farey neighbors of order $m^4$ in all three directions. The determinant identity gives denominators $b<m^{1/4}$ and errors at most $2/(bm^4)$. Restore the negative sign on direction 02. In the [changed basis](../rate40.md) the second transfer equation involves four denominators. Clearing them gives an integer residual of size $O(m^{3+3/4-4})$, hence zero eventually. In the other equations use that exact second equation for integrality and the original errors for size. The additional term is $O(m^{2+4/4-4})$. Thus the rational neighbors follow the exact transfer. Its invertible solution basis gives fixed integers $b>0,u,v,w$ with $b\delta=u+ve-wf$. The signed defect is $(w\gamma-v)E^\circ-w\eta^\circ$. By [opposite signs](../pair40.md) on 01 and 02 and $\eta/|E|\to0$, a nonzero leading coefficient forces an upper hit. For irrational gamma a zero coefficient forces $w=v=0$, giving an exact hit. This proves necessity without minimality or the E-value theorem.

The real x for which all three $bxR^\circ$ approach integers within $o(m^{-3})$ for some fixed positive integer b form precisely $\mathbb Q+\mathbb Qe+\mathbb Qf$. Indeed nearest integers satisfy the transfer eventually by its cubic coefficient bound. Conversely clear the rational coefficients and use E and H. The original one-sided anomaly implies a constant relation by the scalar recurrence. When $b+w=0$ one must retain $\gamma=-v/b-u/(be)$. No general exclusion follows.

## Open mechanisms and verification

[V and the two auxiliary constructions](../lattice40.md) give a deformation quotient $(\mathbb Z/s_1)^3\oplus\mathbb Z/s_2$ by reducing each Smith entry modulo the gcd of its row and column factors. No rationality-driven lift beyond classical constraints was found. Prescribing a denominator factor or prescribing a numerator residue still requires extra approximation accuracy. The Euler case $N=2m$ survives. A testable conjecture is that lower-neighbor transfer defects are nonzero infinitely often. The rational control 1/2 cannot admit nonzero vanishing forms. Substituting the square or cube root of two does not preserve the moment identities.

The user proposed normalization, integer propagation and the conditional threshold. The lead supplied the linked proofs, certificates and interval program. Open Math OS delivered 15/16 explorations, 6/6 fusion reports and 7/7 audits. One GLM provider timeout was excluded. Review clarified Farey uniformity, sign domination, invariant-line exclusions, local scaling and Smith coordinates. The E-function objection was checked against the theorem's hypotheses. Arbitrary lacunary entire functions are not admissible. No priority or external peer review is claimed.

Run python research/check40.py with SymPy and assertions enabled. The [script](../check40.py) checks rational-function identities and uses [certified delta intervals](../check39.py) for $3\le m\le30$. Both original and changed bases gave 28/28 hits at exponents 1/6 and 1/4 respectively. These finite observations do not prove infinitely many hits.
