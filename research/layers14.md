# 14G　Coleman 数据、Iwasawa 层间公式和张量比较

## 1　有限商上的精确递推

固定 $p\ne q$，$q=2,3$。由 [11A](coleman11.md) 的范数相容单位 $f_q$ 取 $d\nu=\mathbf1_{\mathbb Z_p^\times}x^{-1}d\mu$，总质量 $b=-(1-1/p)\log_p q\ne0$。取 $g=1+p$（奇素数）或 $5$（二进端），$e=v_p(\log_p g)$。将 $\nu$ 按 $a(x)=\log_p x/\log_p g$ 推前为 $\eta$。在 $T=p^n$ 层取标准代表
$$
b_{n,a}=\eta(a+T\mathbb Z_p),\quad
P_n(Y)=\sum_{a=0}^{T-1} b_{n,a}Y^a,\qquad
J_{n,k}=[U^k]P_n(1+U).
$$
这些是精确的 $p$ 进质量，不把截断逆元当作精确积分。细分给出
$$
P_{n+1}(Y)-P_n(Y)=\sum_{a<T}\sum_{j=0}^{p-1}
 b_{n+1,a+jT}Y^a(Y^{jT}-1).
$$
这是整系数群环投影的标准代表之差，模 $Y^T-1$ 恒为零。于是
$$
J_{n+1,k}-J_{n,k}=\sum_{a,j} b_{n+1,a+jT}
\sum_{i=1}^k\binom a{k-i}\binom{jT}i.
$$
由 $\binom{jT}i=(jT/i)\binom{jT-1}{i-1}$（$j=0$ 单独为零），差的赋值至少 $\max(0,n-\lfloor\log_p k\rfloor)$，$k\ge1$。极限为 $\int\binom akd\eta$，由连续性得出。特别地
$$
c_p=\tfrac12\log_p q-\frac{\log_p g}{b}
\sum_{n\ge0}p^n\sum_{a<p^n,\ j<p}j\,b_{n+1,a+jp^n}.
$$
这里从 $P_0=b$ 开始，求和中的 $a,j$ 从零起。保留 $n<L$ 时误差赋值至少 $L+e-v_p(b)$。进位量属于 $\mathbb Z_p$，未必是 $0$ 到 $p-1$ 的普通数字。高阶层间差也包含低阶项，不能把普通求导当成有限群环投影上良定义的运算。

**如何有限计算。** 在 $H\ge L+e$ 时按 $x\bmod p^H$ 求和。单位代表的逆元模 $p^H$ 不变，$a(x)\bmod p^L$ 也不变。令 $T'=p^H$，$0<x<T'$，11A 的单位根和给出
$$
\mu(x+T'\mathbb Z_p)=
\begin{cases}
(-1)^x/2&q=2,\\
\mathbf1_{3\mid x}-\mathbf1_{3\mid x-T'}&q=3 .
\end{cases}
$$
三次根情形用 $(1-z^{T'})(1-z^{-T'})=3$。乘 $x^{-1}$ 后就能聚合全部有限商质量模 $p^H$。[程序](layers14.py) 对六组 $(p,q)$ 验证前五阶进位并与 [06 的局部计算](local06.py) 核对，另对 120 组三层检验 [14A](det14.md) 的整除式。见[输出](layers14.txt)。

**不能要求旧整数行冻结。** 11B 的 $q=2,j=1$ 有 $b_{2,1}^{(N)}=-1+2^{-N-1}$。相邻两层 $2b_{2,1}$ 的差为 $-2^{-N-1}$，是三进单位。故从 $N\ge9$ 起，同一个整数无法在相邻层同时满足该行的三进要求。精确投影对应圆柱质量相加，不对应旧表逐行不变。

## 2　张量作用能否固定斜率

[11D](obstruction11.md) 中 $J(g)=\exp(\log_p\chi_p(g)B)$，$B=E_{12}$。在 $\operatorname{End}(J)$ 上左乘 $I+cB$ 与共轭作用交换，所以它的确是等变线性自同构。但从等变算子到整个张量系统的比较，还差对收缩和单位的相容性。

**引理。** 在同一个纤维函子上，张量自然自同构若在 $J$ 上为 $A$，则在 $J^\vee$ 上必为 $A^{-t}$，在 $J\otimes J^\vee$ 上必为 $X\mapsto AXA^{-1}$。特别地不能在 $c\ne0$ 时诱导 $X\mapsto(I+cB)X$。

证明是对评价映射 $J^\vee\otimes J\to\mathbf1$ 写自然性，得到 $A_\vee^tA=I$。也可以只看余评价的像 $I$，左乘会把它送到 $I+cB$。进一步，在 $\langle I,B\rangle$ 上若 $A=I+\lambda B$，整个共轭作用平凡。若给数个已识别的副本分别指定 $I+\lambda_iB$，要求保留副本 $i$ 和副本 $j$ 的对偶配对，就有 $\lambda_i=\lambda_j$，沿连通的配对图依次传播。此结论仅约束有这些识别与配对的模型。在两个不同函子间比较时，必须先指明两端的单位张量与配对，不能任意把两个矩阵等同。

这补充了 [Sen 判据](https://www.math.u-bordeaux.fr/~dbenoua/Documents/p-adic-Hodge-final.pdf#page=75) 的限制。权重变形的非零幂零生成元不半单，不能直接作为 Hodge–Tate 实现。张量引理不要求 Hodge–Tate，但只否定指定的单侧作用作为张量自然自同构。

## 3　指数动机与未证条件

[Fresán–Jossen §12.8](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=277) 构造含 $\gamma$ 的非分裂指数动机。其 [推论与猜想的关系](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=283) 不能简化为“非分裂推出无理”。[05C](orbit05.md) 的正实积分行与另一条周期行也须区分。直接对 $R_q$ 作 Mellin 积分仍会引入 $\Gamma(1+s)$ 并抵消一阶量。

**条件命题。** 若能独立构造一个有理代数比较空间和两个坐标 $X,Y$，在实点上 $X\ne0,Y/X=\gamma$，在无穷多个好素数的点上 $X\ne0,Y/X=c_p$，且实点上消失的每个有理线性式 $uX+vY$ 都在这些点消失，则 $\gamma$ 无理。因为若 $\gamma=r\in\mathbb Q$，将 $Y-rX$ 传播便得 $c_p=r$；而 [10A](trace10.md) 使用的 $c_p\in p\mathbb Z_p$ 对几乎所有素数成立，非零有理数做不到，$\gamma>0$。

这里可直接核对 $c_p$ 的赋值，不必假定 2 或 3 在 $p$ 处不是 Wieferich 底数。对每个奇素数另取辅助整数 $q=p+1$，使用 10A 的全部非平凡 $q$ 次根求和式。11A 的圆柱测度构造对任意 $p\nmid q$ 仍成立，因为取 $p$ 次幂置换这些根，每个非平凡根的 $1-z^{p^h}$ 都是单位。故居中矩的质量 $-(1-1/p)\log_p(1+p)$ 是单位，而一阶被积函数 $\tfrac12\log_p(1+p)-\log_p x$ 处处属于 $p\mathbb Z_p$。其比值由 10A 等于 $c_p$，故 $c_p\in p\mathbb Z_p$。这里变化的 $q$ 只用于证明已知局部常数的性质，并未更换条件命题中的比较对象。

关键的传播条件没有证明，甚至在所述数值前提下它与目标无理性等价。它只是标明缺口。若另有一般比较定理说明实点在代数空间中稠密（指其概形像为泛点），则所有这样的消失关系自然传播。不能从已经给出的局部进位公式推出泛性，也没有在这里构造出指数动机到 Coleman 权重导数的比较映射。
