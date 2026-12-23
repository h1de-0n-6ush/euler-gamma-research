# 10C　非零系数和关系的分母限制

本文区分两个问题。完整网格允许 $1\le a\le q$，因而包括 $x=1$ 及没有约分的分数。既约分数问题只用 $(a,q)=1$。系数均在 $\overline{\mathbb Q}$，关系为齐次，系数和要求非零。推导不依赖任何预印本的猜想结论，不作原创性断言。

## 1　完整网格与对数空间

固定 $q\ge2$，$\zeta_q=e^{2\pi i/q}$。令
$$V_q=\operatorname{span}_{\overline{\mathbb Q}}\{\log(1-\zeta_q^j):1\le j<q\},\qquad
W_q=\operatorname{span}_{\overline{\mathbb Q}}\{\log|1-\zeta_q^j|:1\le j<q\}.$$
取主值对数，设 $W_1=0$。由 [09B](transfer09.md) 的傅里叶公式
$$w_q(a)=\psi(a/q)+\gamma=-\log q+\sum_{j=1}^{q-1}\zeta_q^{-aj}\log(1-\zeta_q^j).$$
$q=\prod_{j=1}^{q-1}(1-\zeta_q^j)$，成对辐角相消。反过来，$\sum_{a=1}^q\zeta_q^{aj}w_q(a)=q\log(1-\zeta_q^j)$。故 $w_q(a)$ 张成 $V_q$。并且 $w_q(q)=0$，可用 $a=q$ 调整系数和到一。因此
$$\exists\,\sum c_a\psi(a/q)=0,\quad\sum c_a\ne0
\quad\Longleftrightarrow\quad \gamma\in V_q.$$
这一等价也由 Open Math OS 第一组独立给出。若存在，则 $\gamma$ 是非零代数系数对数线性型，由 Baker 定理超越。尚未证明它存在。

对 $q\ge3$，成对相加与相减给 $V_q=W_q\oplus\overline{\mathbb Q}\pi$。直和性由实正代数数的实对数与 $i\pi$ 的有理线性无关性及 [Baker 定理](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf) 得到。对 $q=2$，$V_2=W_2$。

## 2　完整网格的交集

有
$$\boxed{ W_q\cap W_r=W_{\gcd(q,r)}. }$$
因此若 $q,r\ge3$，则
$$V_q\cap V_r=W_{\gcd(q,r)}\oplus\overline{\mathbb Q}\pi.$$

**证明。** 用 $[x]$ 表示非零代数数在 $\overline{\mathbb Q}^\times\otimes_\mathbb Z\mathbb Q$ 中的像。令 $U_q$ 为 $[1-\zeta_q^j]$ 的有理张成空间。因为所有辐角都是 $\pi$ 的有理倍数，生成元在去扭后等于其绝对值。实对数在这些空间的和上单射，Baker 定理说明扩张到代数系数后仍单射。故只需证明 $U_q\cap U_r=U_g$，$g=\gcd(q,r)$。

在 $\mathbb Q(\zeta_{\mathrm{lcm}(q,r)})$ 上，交集中的向量同时被固定 $\zeta_q$ 和固定 $\zeta_r$ 的两个子群固定，因而被固定 $\zeta_g$ 的子群固定。这一群等式可按素数幂分量直接由中国剩余定理核对。故该向量等于自身在 $U_q$ 中向第 $g$ 层的 Galois 平均。

从第 $d$ 层降到 $d/\ell$，$\ell$ 为素因子。对原始 $d$ 次根 $z$，当 $\ell^2\mid d$ 时，$1-z$ 的相对范数是 $1-z^\ell$。当 $d=\ell e$，$\ell\nmid e,e>1$，写 $z=\xi\eta$，其中 $\xi,\eta$ 分别为原始 $\ell,e$ 次根。相对范数是 $(1-\eta^\ell)/(1-\eta)$。当 $e=1$ 时范数为 $\ell$。对非原始根，取实际阶数；群投影在相应的剩余类核上满射，相对平均仅改变为与实际降层相同的平均，或者该根已在下层。由此逐层投影到 $g$，所得必在
$$U_g+\sum_{\ell\mid q,\ \ell\nmid g}\mathbb Q[\ell]$$
中。对 $\ell\nmid g$，$U_g$ 各生成元在 $\ell$ 上方是单位；若同时 $\ell\mid q$ 则 $\ell\nmid r$，所以 $U_r$ 在该处也全由单位生成。取赋值即排除额外 $[\ell]$。反向包含由单位根嵌套直接得到。

**后果。** 如果两个互素的完整网格 $q,r\ge3$ 都有目标关系，则 $\gamma/\pi$ 是代数数。如果至少有一个网格为 2 且另一个为奇数，二者不可能都有目标关系。对 $q\ge3$ 的所有可能网格，若非空，取它们的最大公约数 $g$（有限个已可达到），则其集合恰为所有不小于三的 $g$ 的倍数。包括 $g=1,2$ 的情况，不能误写成最小网格一定为 $g$。

## 3　既约分母的排他性

在上述对数空间上定义 $\nu_\ell(\log\alpha)=v_{\mathfrak l}(\alpha)$，赋值归一化为 $v_{\mathfrak l}(\ell)=1$，并令 $\nu_\ell(i\pi)=0$。清分母后取指数可见有理关系保持；由 Baker 可代数线性延拓。对 $a/q$ 的最简分母 $d$，
$$\boxed{\nu_\ell(w_q(a))=-v_\ell(d)-\frac{\mathbf1_{\ell\mid d}}{\ell-1}.}$$
直接对约分后的 $b/d$ 应用傅里叶公式。非 $\ell$ 幂阶的 $1-\zeta$ 为 $\ell$ 进单位。原始 $\ell^j$ 次根各贡献 $1/\varphi(\ell^j)$，因为它们的差乘积为 $\ell$ 且赋值相同。对 $\ell\nmid b$，这些根的 $-b$ 次幂之和在 $j=1$ 为 $-1$，在 $j>1$ 为零。加上 $-\log d$ 即得。

假如两组既约分母各为 $q,r$ 的关系都成立，将每组归一化为系数和一。两组 $w$ 的线性组合同时等于 $\gamma$。逐个素数取赋值，得到 $v_\ell(q)+\mathbf1_{\ell\mid q}/(\ell-1)=v_\ell(r)+\mathbf1_{\ell\mid r}/(\ell-1)$。所以 $q=r$。

**因此，在所有既约分母中至多一个能发生目标关系。** 这里没有证明存在例外，也没有定位任何例外。对混合分母，若存在两组关系，则其归一化系数对上面每一条赋值公式的加权和必须相同。这个条件不要求系数为实数或同号。

## 4　有限处的平行结论

固定 $p$，只取 $p\nmid q$。用 09B 的未归一化导数 $D_p$，局部条件是 $\sum c_aD_p(a/q)=0$ 且 $\sum c_a=1$。等价于
$$c_p=\sum_a c_a\log_p(T_p W_a),\qquad
T_p=(1-\sigma_p/p)/(1-1/p),$$
这里 $W_a$ 为 09B 中 $w_q(a)$ 的形式对数向量，$\sigma_p$ 在单位根上作 $p$ 次幂，在外加系数上不作用。若有两组，移到共同层。由 Baker–Brumer 和 $T_p$ 可逆，两组形式向量相同；对其取 $\nu_\ell$ 仍推出 $q=r$。所以每个固定有限处也至多有一个这样的既约分母。此处不保证它与实端的候选相同。

以上限制不代表任意固定分母内的所有 digamma 值都线性无关。系数和为零的关系已从问题中剔除，整数平移到区间外还会产生有理加项。
