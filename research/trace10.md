# 10A　用单位根上的级数提取共同常数

这一节以 [09A](jets09.md) 的两阶归一化为起点。目的在于把公共方向落实到具体的对数加权级数上，并检验 Frobenius 在哪些阶数可见。结果是本文的独立推导，不主张首创。实端背景可参看 [Blagouchine 对广义 Stieltjes 常数的研究](https://www.pdmi.ras.ru/~iaroslav/Blagouchine-A-theorem-for-the-closed-form-evaluation-of-the-first-Stieltjes-constant-%28JNT-2015%29.php)，有限处的相关背景见 [Furusho 等的 $p$ 进多重 L 函数](https://www.math.nagoya-u.ac.jp/~furusho/paper/FKMT-padic-SelectaMath.pdf)。

## 1　同一条求和公式

设 $u_\infty=1,\ u_p=1-1/p$。令
$$G_v(s)=F_v(s,1)/u_v,\qquad G_v(0)=1,\qquad -G_v'(0)=c_v.$$
因此 $c_\infty=\gamma$，$c_p=-\Gamma'_p(0)/u_p$。以下 $q>1$，有限处要求 $p\nmid q$，$z^q=1,\ z\ne1$。定义
$$L_\infty(s,z)=\sum_{n\ge1}z^n n^{s-1},\qquad
L_p(s,z)=\lim_{T=p^h\to0\ (p\text{ 进})}
\frac{\sum_{1\le n\le T,\ p\nmid n}z^n\exp_p(s\log_p n)/n}{1-z^T}.$$
实端在 $\Re s<1$ 的紧子集上由分部求和局部一致收敛，包括逐项求任意固定阶导数。有限处 $1-z^T$ 一直是单位，极限在零附近按幂级数系数成立。后者也将在下文证明。写 $q_v^s=\exp_v(s\log_v q)$，只考虑零附近。

**傅里叶公式**
$$\sum_{a=1}^q z^a F_v(s,a/q)=-s\,q_v^{-s}\,q L_v(s,z). \tag{1}$$
实端先令 $\Re s<0$，将 Hurwitz zeta 拆成剩余类，再延拓。有限处令 $f_s(x)$ 在单位上为 $\exp_p(s\log_p x)$，非单位上为零。在 Volkenborn 平均里把 $a+qt$ 排成 $1,\ldots,qT$，则左端是
$$q_p^{-s}\lim_h T^{-1}\sum_{i=1}^T z^i\sum_{r=0}^{q-1}z^{rT} f_s(i+rT).$$
因为 $\sum_r z^{rT}=0$，常数项消失。一次项用 $\sum_r r z^{rT}=-q/(1-z^T)$ 和 $f_s'(i)=s f_s(i)/i$（单位处）。单位盘上以 $i+rT=i(1+rT/i)$ 展开，使用 $\binom{s}{j}(rT/i)^j$，在 $|s|_p\le1$ 的系数范数中 $v_p(j!)\le j/(p-1)$，故 $j\ge2$ 的总误差除以 $T$ 后赋值至少 $h-O(1)$。非单位类始终为零。左端按 [09A](jets09.md) 的平均估计和[补证](audit09.md)逐系数收敛。两边常数项为零，除以 $s$ 只是系数移位，证明有限处的定义与 (1)。

在零阶，$L_\infty(0,z)=-\log(1-z)$。有限处由 [09B](transfer09.md) 有
$$L_p(0,z)=-\log_p(1-z)+p^{-1}\log_p(1-z^p).$$
这里可以直接读出 Frobenius 的 $z\mapsto z^p$。它在 $p$ 与 $q$ 互素时置换相同阶的单位根。此公式本身没有给出一阶导数在两处之间的比较映射。

## 2　按单位根阶数求和

令
$$P_v(d,s)=\frac1{u_v}\sum_{\operatorname{ord}z=d}L_v(s,z),\qquad d>1.$$
由 (1) 对全部非平凡 $q$ 次单位根求和。左端为 $qF_v(s,1)-\sum_{a=1}^qF_v(s,a/q)=q(1-q_v^{-s})F_v(s,1)$。因此
$$\frac1{u_v}\sum_{z^q=1,z\ne1}L_v(s,z)=G_v(s)\frac{1-q_v^s}{s}.$$
Möbius 反演立即给出
$$\boxed{P_v(d,s)=-\frac{G_v(s)}s\prod_{\ell^a\Vert d}
(\ell_v^{as}-\ell_v^{(a-1)s}).} \tag{2}$$
此处的求和是原始单位根求和，未假设它等于一个已构造的几何动机迹。

写 $h=\omega(d)$，$A_v(d)=\prod_{\ell\mid d}\log_v\ell$，
$B_v(d)=\sum_{\ell^a\Vert d}(a-1/2)\log_v\ell$。每个 $\log_v\ell\ne0$，有限处因 $\ell$ 为非扭单位。则
$$P_v(d,s)=-A_v(d)s^{h-1}+A_v(d)(c_v-B_v(d))s^h+O(s^{h+1}). \tag{3}$$
所以共同常数在哪一阶出现，恰由 $d$ 的不同素因子数决定。令 $K_v(d)=\partial_sP_v(d,0)$，有
$$K_v(d)=
\begin{cases}
c_v\log_v\ell-(a-\tfrac12)(\log_v\ell)^2 &d=\ell^a,\\
-\log_v\ell\log_v r &d=\ell^a r^b,\ \ell\ne r,\\
0&\omega(d)\ge3.
\end{cases}$$
特别地
$$\sum_{n\ge1}\frac{(-1)^n\log n}{n}=\gamma\log2-\tfrac12\log^22.$$
这是熟知的交错 zeta 导数恒等式。它在每个奇素数处有上述单位删项、归一化后的对应式。

## 3　只用两个阶数消去对数平方项

对素数 $\ell$，取
$$X_v(\ell)=-P_v(\ell,0),\qquad
Y_v(\ell)=\frac{3K_v(\ell)-K_v(\ell^2)}2.$$
则 $X_v(\ell)=\log_v\ell$，$Y_v(\ell)=c_v X_v(\ell)$。整数 $3,-1$ 的选择只用两个方程 $a+b=1,\ a+3b=0$，因此在归一化限制下唯一。只用 $2,4$ 阶的单位根，实端得到
$$\boxed{\gamma=\frac{3K_\infty(2)-K_\infty(4)}{2\log2}.}$$
这里 $K_\infty(4)=\sum_{n\ge1}(i^n+(-i)^n)\log n/n$。取偶数项即可独立检查该式。若 $\gamma=r$，则 $Y_\infty(\ell)-rX_\infty(\ell)=0$。有限端对应式等于 $(c_p-r)\log_p\ell$，对任意非零有理 $r$ 在几乎所有素数处非零。这说明传播这条特定等式会证明无理性，但尚未证明该传播。

## 4　一个可双向传递的张量族

对任意两个素数 $\ell,r$，
$$Y_v(\ell)X_v(r)-Y_v(r)X_v(\ell)=0.$$
把 $X,Y$ 作为形式变量，则所有将 $Y_i$ 换为同一个未知标量 $t$ 乘 $X_i$ 后恒为零的多项式，由 $X_iY_j-X_jY_i$ 生成。证明是把单项式中的 $Y$ 标记按索引顺序排列，利用上述关系可交换标记。化简后，一个单项式由每个索引处的总次数与总 $Y$ 数唯一确定，不同正规项映成不同的 $t^b\prod X_i^{a_i}$，故无其他形式关系。由此这类已知的共同张量关系确定共线性，无法读出斜率。没有断言它们生成实际数值之间的全部关系。

对 $d=\ell^a$，$K_v(d)=0$ 会强制 $c_v=(a-1/2)\log_v\ell$。不同素数处的此类候选在同一地方两两不同，因为两个素数对数的非平凡有理比将给出非平凡乘法关系（这些素数在所选有限处都是单位，单位群上的对数核只有根单位）。故固定 $v$ 时至多一个容许的素数幂给出零值。


