> [中文](../tannaka18.md) | English

# 18D: Exponential Motivic Galois Group of $E_\gamma$, Period-Torsor Genericity, and Explicit Linear Forms & Simultaneous Measure for $(1,e^{-z},\operatorname{Ein}(z))$

This paper integrates our Round 18 strategic shift toward **transcendence** (moving from [18A](tensor18.md)'s symmetric-power orbits to Fresán–Jossen's exponential motivic framework) with **explicit Hermite–Padé / Legendre linear forms and effective simultaneous approximation measures** around $\operatorname{Ein}(1)=\gamma+\delta e^{-1}$. All symbolic and high-precision numerical checks are archived in [tensor18.py](../tensor18.py) and [tensor18.txt](../tensor18.txt).

## 1. Tannakian Group and Period-Torsor Genericity of $E_\gamma$

In Fresán–Jossen's category $\mathbf{M}^{\exp}(\mathbb Q)$ of exponential motives, the Euler motive $E_\gamma$ sits in the non-split short exact sequence
$$
0\longrightarrow\mathbb Q(0)\longrightarrow E_\gamma\longrightarrow\mathbb Q(-1)\longrightarrow 0,
$$
with Betti–de Rham period matrix $C=\bigl(\begin{smallmatrix}1&\gamma\\0&2\pi i\end{smallmatrix}\bigr)$. Let $\mathcal G:=\mathcal G^{\exp}(\langle E_\gamma,\mathbb Q(1)\rangle)$ be its Tannakian exponential motivic Galois group.

**Proposition 18D.1 (Tannakian group structure and tensor representations).**
1. In a de Rham basis $(e_0,e_1)$ adapted to the extension, $\mathcal G$ is the 2-dimensional semidirect product
   $$
   \mathcal G=\mathbb G_m\ltimes\mathbb G_a,\qquad
   \rho_{E_\gamma}(t,u)=\begin{pmatrix}1&u\\0&t\end{pmatrix}\qquad(t\in\mathbb G_m,\ u\in\mathbb G_a),
   $$
   with group law $(t,u)(s,v)=(ts,\,v+us)$ (verified directly from $\rho_{E_\gamma}(t,u)\rho_{E_\gamma}(s,v)=\bigl(\begin{smallmatrix}1&v+us\\0&ts\end{smallmatrix}\bigr)$). Indeed, its quotient on $\mathbb Q(-1)$ is all of $\mathbb G_m$, and vanishing of the unipotent radical $\mathbb G_a$ would force the extension to split.
2. The dual representation $\rho_{E_\gamma^\vee}(t,u)=\rho_{E_\gamma}(t,u)^{-T}=\bigl(\begin{smallmatrix}1&0\\-u/t&t^{-1}\end{smallmatrix}\bigr)$ acts by columns on the dual basis $(f_0,f_1)$ as $f_0\mapsto f_0-\frac ut f_1$, $f_1\mapsto t^{-1}f_1$, inducing on $\operatorname{Sym}^d(E_\gamma^\vee)$:
   $$
   \operatorname{Sym}^d(\rho_{E_\gamma^\vee})(f_0^{d-j}f_1^j)=t^{-j}f_1^j\left(f_0-\frac ut f_1\right)^{d-j}\qquad(0\le j\le d),
   $$
   while on $E_\gamma^{\otimes m}$ each basis tensor $e_I=\bigotimes_{i=1}^m e_{I_i}$ ($I\in\{0,1\}^m$) transforms as $e_I\mapsto\sum_{J\subseteq I}u^{|I|-|J|}t^{|J|}e_J$.

**Proposition 18D.2 (Period-torsor genericity equivalences).** Let $\mathcal P:=\underline{\operatorname{Isom}}^\otimes(\omega_{\mathrm{dR}},\omega_{\mathrm B})\simeq\bigl\{\bigl(\begin{smallmatrix}1&X\\0&Y\end{smallmatrix}\bigr):Y\ne 0\bigr\}\simeq\mathbb A^1_{\mathbb Q}\times\mathbb G_{m,\mathbb Q}$ be the period torsor. Unconditionally:
1. $\gamma$ is transcendental $\iff$ $X(C)=\gamma$ is the generic point of $\mathbb A^1_{\mathbb Q}$ $\iff$ for every degree $d\ge 1$, no nonzero $\widetilde P\in\operatorname{Sym}^d(H_{\mathrm{dR}}^\vee)$ vanishes on the period vector $(1,\gamma)$ of the first Betti vector.
2. $\gamma$ and $\pi$ are algebraically independent over $\mathbb Q$ $\iff$ $C$ is a generic point of the 2-dimensional torsor $\mathcal P$ (Zariski closure dimension $2$).

**Why geometric methods naturally target transcendence:** Degree $d=1$ detects only linear relations $\gamma-r=0$; Tannakian geometry acts simultaneously on all symmetric and tensor powers $\operatorname{Sym}^d$, governing the entire algebraic-relation ideal and Zariski closure dimension of $C$. However, ordinary motivic period theorems (Grothendieck/André/Bost–Charles) do **not** apply directly to $E_\gamma$ because of its irregular singularity and rapid-decay Betti homology. Non-splitting fixes $\dim\mathcal G=2$ without implying that the numerical point $C$ is generic; bridging this gap is precisely the Exponential Period Conjecture for $E_\gamma$.

## 2. Explicit Legendre Integral Forms and Type-I Hermite–Padé for $(1,e^{-z},\operatorname{Ein}(z))$

### 2.1. Explicit shifted-Legendre positive linear forms

Let $P_n^*(u):=\frac{1}{n!}\frac{d^n}{du^n}\bigl(u^n(1-u)^n\bigr)\in\mathbb Z[u]$ ($P_n^*(0)=1$), $Q_n(u):=\frac{P_n^*(u)-1}{u}\in\mathbb Z[u]$ ($\deg Q_n=n-1$), and $L_n:=\operatorname{lcm}(1,2,\ldots,n)$. Consider $I_n(z):=\int_0^1 P_n^*(u)\frac{1-e^{-zu}}{u}\,du$.

**Theorem 18D.3 (Explicit positive linear forms and exact superexponential decay).** For every $n\ge 1$:
1. **Integral decomposition:** Put $B_n:=\sum_{j=0}^{n-1}Q_n^{(j)}(1)\in\mathbb Z$, $A_n:=\int_0^1 Q_n(u)\,du-\sum_{j=0}^{n-1}Q_n^{(j)}(0)\in\frac{1}{L_n}\mathbb Z$, and $\widetilde A_n=L_n A_n,\widetilde B_n=L_n B_n\in\mathbb Z$. Then
   $$
   \boxed{L_n I_n(1)=L_n\operatorname{Ein}(1)+\widetilde A_n+\widetilde B_n e^{-1}\in\mathbb Z\cdot\operatorname{Ein}(1)+\mathbb Z+\mathbb Z\cdot e^{-1}.}
   $$
2. **Strict positivity and exact asymptotics:**
   $$
   I_n(1)=\frac{1}{n!}\int_0^1\int_0^1 u^n(1-u)^n t^n e^{-ut}\,du\,dt>0,
   \qquad
   I_n(1)\sim\frac{\sqrt\pi\,e^{-1/2}}{2\,n^{3/2}\,4^n\,n!}\quad(n\to\infty).
   $$
   Hence after clearing denominators, $L_n I_n(1)=\exp\bigl(-n\log n+(2-\log 4+o(1))n\bigr)\to 0$.

**Proof.** Substituting $P_n^*(u)=1+uQ_n(u)$ and integrating $\int_0^1 Q_n(u)e^{-u}\,du$ by parts $n$ times proves (1), since $\int_0^1 Q_n(u)\,du\in\frac{1}{L_n}\mathbb Z$. For (2), $u^n(1-u)^n$ vanishes to order $n$ at both $0$ and $1$, so $n$-fold integration by parts together with $\frac{d^n}{du^n}\frac{1-e^{-u}}u=(-1)^n\int_0^1 t^n e^{-ut}\,dt$ yields the strictly positive double integral. Scaling $u=\frac12+x/\sqrt n$, $t=1-y/n$ ($x\in\mathbb R,y\ge 0$) gives $u^n(1-u)^n\,du\sim 4^{-n}e^{-4x^2}dx/\sqrt n$, $t^n\,dt\sim e^{-y}dy/n$, and $e^{-ut}\to e^{-1/2}$, yielding the exact constant $\frac{\sqrt\pi e^{-1/2}}{2n^{3/2}4^n n!}$. $\square$

**Scale limitation:** Because the coefficient of $\operatorname{Ein}(z)$ is constant while $H_n=\max(L_n,|\widetilde A_n|,|\widetilde B_n|)=\exp(n\log n+O(n))$, we have $\log(L_n I_n(1))/\log H_n\to -1$, which does not beat the threshold $-1$ needed for a 3D measure. Group H's attempt to use an asymmetric Rodrigues polynomial $\frac1{n!}\frac{d^n}{dt^n}(t^{n+1}(1-t)^m)$ ($m<n$) fails because $(1-t)^m$ vanishes only to order $m<n$ at $t=1$, leaving nonzero boundary terms (see [18E](audit18.md)).

### 2.2. Exact Type-I Hermite–Padé linear forms

Solving $R_n(z)=A_n(z)+B_n(z)e^{-z}+C_n(z)\operatorname{Ein}(z)=O(z^{3n+2})$ with $\deg A_n,\deg B_n,\deg C_n\le n$ in [tensor18.py](../tensor18.py) produces primitive integer vectors for $n=1,\ldots,7$ whose consecutive $3\times 3$ determinants at $z=1$ for $(n,n+1,n+2)$ ($1\le n\le 5$) are all strictly nonzero:

| $n$ | Legendre $I_n(1)/I_n^{\mathrm{asy}}$ | Type-I HP height $H_n$ | $|R_n(1)|$ | $\log|R_n(1)|/\log H_n$ |
|---:|---:|---:|---:|---:|
| 2 | $0.652693$ | $4020$ | $1.14735\times 10^{-5}$ | $-1.3707$ |
| 4 | $0.805789$ | $106850520$ | $4.47157\times 10^{-11}$ | $-1.2891$ |
| 6 | — | $25510805119800$ | $1.26584\times 10^{-16}$ | $-1.1858$ |
| 7 | — | $191223494593560$ | $1.64709\times 10^{-21}$ | $-1.4553$ |

(The Legendre ratio reaches $0.949072\to 1$ at $n=16$, while exact Type-I Hermite–Padé pushes the ratio strictly below $-1$.)

## 3. Unconditional Simultaneous Approximation Measure for $(\gamma,\delta)$ and the Separation Barrier

Combining the $\mathbb Q(z)$-linear independence of $(1,e^{-z},\operatorname{Ein}(z))$ proved in [17D](stokes17.md) with the effective quantitative Siegel–Shidlovskii theorem (Shidlovskii 1959 / Lang 1962 / Galochkin 1974 / Nesterenko–Shidlovskii 1996) at the ordinary point $z=1$ yields: for every $\varepsilon>0$, there exists an effective constant $c_\varepsilon>0$ such that for all nonzero $(h_0,h_1,h_2)\in\mathbb Z^3\setminus\{0\}$ ($H=\max|h_j|$),
$$
\bigl|h_0+h_1 e^{-1}+h_2\operatorname{Ein}(1)\bigr|\ge c_\varepsilon H^{-2-\varepsilon}.
$$

**Corollary 18D.4 (Unconditional effective simultaneous rational approximation measure for $(\gamma,\delta)$).** From the quantitative Siegel–Shidlovskii bound and $\operatorname{Ein}(1)=\gamma+\delta e^{-1}$, for every $\varepsilon>0$ there exists an effective constant $c_\varepsilon'>0$ such that for all integers $p,r\in\mathbb Z$ and $q\ge 1$,
$$
\boxed{\max\!\left(\left|\gamma-\frac pq\right|,\ \left|\delta-\frac rq\right|\right)\ge\frac{c_\varepsilon'}{q^{3+\varepsilon}}.}
$$
In particular, if $\delta\in\mathbb Q$ (or $\gamma\in\mathbb Q$), the other constant unconditionally has effective irrationality measure $\mu\le 3$. *(This directly corrects Group H's claim that no simultaneous approximation measure for $(\gamma,\delta)$ follows; see [18E](audit18.md).)*

**Proof.** Set $(h_0,h_1,h_2)=(-p,-r,q)\in\mathbb Z^3\setminus\{0\}$. If $\max(|\gamma-p/q|,|\delta-r/q|)\ge 1$ the bound is trivial; otherwise, since $\gamma,\delta\in(0,1)$, $|p|,|r|<2q$ so $H=\max(|p|,|r|,q)\le 2q$, and
$$
c_\varepsilon(2q)^{-2-\varepsilon}\le\bigl|-p-re^{-1}+q\operatorname{Ein}(1)\bigr|
=q\left|\left(\gamma-\frac pq\right)+e^{-1}\left(\delta-\frac rq\right)\right|
\le(1+e^{-1})q\max\!\left(\left|\gamma-\frac pq\right|,\ \left|\delta-\frac rq\right|\right).
$$
Dividing by $(1+e^{-1})q$ completes the proof. $\square$

**Exact separation barrier:** Corollary 18D.4 controls only the weighted combination $(\gamma-p/q)+e^{-1}(\delta-r/q)$; it gives neither an unweighted linear-independence measure $|u_0+u_1\gamma+u_2\delta|$ nor an individual irrationality bound for $\gamma$ alone (leaving open the alternative $\gamma\in\mathbb Q$ or $\overline{\mathbb Q}$ with $\delta$ transcendental). Breaking this symmetry requires a genuine cross-place or exponential-period comparison theorem beyond the current $E$-function ring.
