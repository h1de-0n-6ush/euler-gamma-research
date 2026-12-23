# Coordinator note: global shears and finite-tensor normalization (A2/A6)

Status: elementary obstruction, conditional only on the stated meaning of "finite tensor normalization" (constructions functorial under rational changes of basis). It does not rule out normalization by additional arithmetic data.

Let $N_0=E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ and $S(t)=I+tN_0$, $t\in\mathbb Q$. Since $N_0^2=0$,
$$S(t)S(u)=S(t+u),\qquad S(t)^{-1}=S(-t),\qquad \det S(t)=1,\qquad \operatorname{tr}S(t)=2.$$

## 1. Shear and torus action (A2)

For $a\in\mathbb Q^\times$ and $D_a=\operatorname{diag}(a,1)$,
$$D_a\,S(t)\,D_a^{-1}=S(at).$$
Thus changing a rational basis rescales the shear coordinate by any prescribed nonzero rational. Every tensor, exterior, symmetric, determinant or trace construction is functorial under this change of basis. A scalar invariant produced without choosing an additional vector/covector must therefore be unchanged under $t\mapsto at$ for all $a\in\mathbb Q^\times$.

Any polynomial invariant of the entries of $S(t)$ that is homogeneous in the weight of the off-diagonal entry is a sum of monomials $C_i t^i$. Invariance under $t\mapsto at$ for all $a$ forces every $C_i$ with $i>0$ to vanish; hence the invariant is independent of $t$. Concretely:
- all elementary symmetric functions of the eigenvalues are $(1,1)$, independent of $t$;
- every trace $\operatorname{tr}(S(t)^{\otimes r})=(\operatorname{tr}S(t))^r=2^r$ is independent of $t$;
- $\det S(t)=1$ and all exterior powers are independent of $t$.

A contraction such as $e_1^T S(t)e_2=t$ does detect $t$, but it uses the distinguished rational vectors $e_1,e_2$. Under $D_a$ it changes to $e_1^T D_a^{-1} S(at)D_a e_2=a t$; selecting $t=1$ is then just choosing the original basis, not deriving a canonical normalization from the tensor category.

## 2. Finite-tensor counterexample (A6)

For every $\lambda\in\mathbb Q$, the endomorphism $S(\lambda)$ has the same characteristic polynomial $(X-1)^2$, the same determinant, trace, exterior powers and tensor-character data as $S(0)=I$. More generally, if an admissible finite tensor operation is functorial under rational basis changes and has no distinguished external tensor contracted into it, then its scalar output is a polynomial invariant under the one-dimensional torus acting by $t\mapsto at$, hence cannot distinguish any nonzero $\lambda$ from any other $\lambda'$ with $\lambda'/\lambda\in\mathbb Q^\times$.

For the gamma-bridge family $Q_{N,\lambda}=A_N+\lambda Z_N$, changing $\lambda$ changes precisely the class of the extension/shear coordinate in the local comparison data. Therefore no toral/GL$_2$-functorial finite tensor invariant can select a preferred nonzero value of $\lambda$; at most it can impose an equation involving an independently supplied vector, covector, or period. Supplying such a vector is additional structure and must be justified geometrically.

## 3. Exact gap

This is a no-go statement for normalization by basis-independent finite tensor invariants of a unipotent $2\times2$ shear. It does **not** prove that every future geometric construction fails: a geometric object equipped with a canonical tangent vector, boundary cycle, polarization, or arithmetic Kummer class breaks the torus symmetry and can in principle fix $\lambda$. Producing and verifying such a canonical object is the missing step.
