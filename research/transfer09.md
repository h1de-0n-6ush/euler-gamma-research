# 09B　哪些参数导数的线性关系可以真正传递

本文给出一个正面结果，不假设欧拉常数的任何超越性。记号沿用 [09A](jets09.md)。在复端取通常复对数主值，在有限处选定代数数到 $\mathbb C_p$ 的嵌入。

## 1　结论

固定 $q\ge2$，$x_a=a/q$，$1\le a\le q$，并记
$$Y_v(a)=-D_v(x_a)/u_v,\qquad
Y_\infty(q)=\gamma,\quad Y_p(q)=B_p/(p-1).$$

**定理。** 若代数系数 $c_a$ 满足 $\sum c_a=0$，则
$$\sum c_aY_\infty(a)=0\quad\Longrightarrow\quad
\sum c_aY_p(a)=0\qquad(p\nmid q).$$
反向对任意一个 $p\nmid q$，局部等式推出实端的和属于 $\overline{\mathbb Q}\pi$。若再有 $c_a=c_{q-a}$ 对所有 $1\le a<q$ 成立，反向得到严格的零。因此在对称且总系数为零的子空间，任意一个好素数就能判定全部线性关系。

该结论的出发点是经典 Gauss 和 Diamond 型公式。以下直接从平均推出本模型所需的版本，避免混用不同文献的 Gamma 记号。背景可见 [Murty 与 Saradha](https://www.impan.pl/shop/en/publication/transaction/download/product/82486)。证明的超越数论输入是 [Baker 线性无关定理](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf) 及 [Baker–Brumer 的有限处版本](https://ems.press/content/serial-article-files/31139#page=4)。没有声称这些经典公式或定理具有本稿的原创性。

## 2　同一张傅里叶系数表

令 $\xi=\exp(2\pi i/q)$。有
$$D_\infty(a/q)-D_\infty(1)
=-\log q+\sum_{b=1}^{q-1}\xi^{-ab}\log(1-\xi^b). \tag{1}$$
可从 $\psi(x)-\psi(1)=\sum_{n\ge0}(1/(n+1)-1/(n+x))$ 对 $a$ 作离散傅里叶变换。非平凡频率 $z=\xi^b$ 给出 $-q\sum_{j\ge1}z^j/j=q\log(1-z)$，零频率由分布式给出。有限端对应为
$$D_p(a/q)-D_p(1)
=-u_p\log_p q+\sum_{b=1}^{q-1}\xi^{-ab}
\left(\log_p(1-\xi^b)-p^{-1}\log_p(1-\xi^{pb})\right). \tag{2}$$

**有限端推导。** 设 $T=p^h$，$z=\xi^b\ne1$。对 $a=1,\dots,q$ 作加权和，按 $j=a+qt$ 排序得到
$$\sum_a z^aD_p(a/q)=
\lim_{h\to\infty}T^{-1}\sum_{1\le j\le qT,\ p\nmid j}z^j(\log_p j-\log_p q).$$
每个 $j=i+rT$，$1\le i\le T$，$0\le r<q$。常数项因 $\sum_r z^{rT}=0$ 消去。展开 $\log_p(i+rT)$，一次项用 $\sum_r r z^{rT}=-q/(1-z^T)$，高次项除以 $T$ 后一致趋零。故结果为
$$-q\lim_h \frac{\sum_{1\le i\le T,\ p\nmid i}z^i/i}{1-z^T}.$$

为严格求极限，在形式幂级数中写
$$G(X)=\frac1p\log\frac{1-X^p}{(1-X)^p}
=\sum_{i\ge1,\ p\nmid i}\frac{X^i}{i}.$$
分式是 $1+pA(X)/(1-X)^p$，$A\in\mathbb Z[X]$ 且 $A(0)=0$。对数级数截到模 $p^h$ 只需有限项，因为第 $j$ 项赋值至少为 $j-1-v_p(j)$。故模 $p^h$ 得到分母为 $(1-X)$ 幂的有理式。另一方面形式系数模 $p^h$ 以 $T$ 为周期，故
$$G(X)\equiv \frac{\sum_{1\le i\le T,\ p\nmid i}X^i/i}{1-X^T}\pmod{p^h}.$$
清分母即为多项式同余，可代入 $X=z$，两个分母均为单位。代入后对数级数收敛，即使 $p=2$ 也成立。因而极限为 $\log_p(1-z^p)/p-\log_p(1-z)$。零频率由分布公式在 $x=1,d=q$ 处求一阶导数给出。傅里叶反演即得 (2)。

## 3　形式对数空间和真正成立的比较

令 $V$ 为 $q,1-\xi^b$ 在 $\overline{\mathbb Q}^{\times}\otimes_\mathbb Z\mathbb Q$ 中生成的空间，元素以 $[\alpha]$ 记。根单位在其中为零。$\sigma_p$ 把 $\xi$ 送到 $\xi^p$，它按有理线性作用在 $V$ 上，外加的代数系数保持固定。令
$$T_p=(1-p^{-1}\sigma_p)/(1-p^{-1}).$$
这是可逆映射，因为 $\sigma_p$ 有限阶，且 $T_p[q]=[q]$。在 $\overline{\mathbb Q}\otimes V$ 中令
$$W_a=-[q]+\sum_{b=1}^{q-1}\xi^{-ab}[1-\xi^b].$$
(2) 除以 $u_p$ 即为 $\log_p(T_p W_a)$，此处 $\log_p$ 按系数线性延拓。注意复对数本身在 $V$ 上有分支问题。这里每个 $1-\xi^b$ 的辐角均为 $\pi$ 的有理倍数，故 (1) 在去掉 $\overline{\mathbb Q}\pi$ 后是 $W_a$ 的实绝对值对数。所有生成元都是正实代数数乘根单位。绝对值对数在 $V$ 上有理线性单射，且其基向量的对数连同 $i\pi$ 仍有理线性无关。Baker 定理把这一点提升到代数系数。

有限处所有生成元均为单位。有限扩张的单位群中对数核为根单位，故 $V$ 的基向量的 $p$ 进对数有理线性无关。Baker–Brumer 定理提升到代数系数。由此
$$\sum c_aY_p(a)=0
\quad\Longleftrightarrow\quad
\sum c_a W_a=0\qquad(\sum c_a=0).$$
复端的严格等式蕴含右边。反方向只可能剩下辐角项。在对称组合中成对的辐角相消，证明完毕。例子 $q=3$ 的两点差在每个 $p\ne3$ 为零，复端 $Y_\infty(1)-Y_\infty(2)=\pi/\sqrt3$，说明一般情形确实有损失。

## 4　高次张量的条件版本

只考虑对称差值 $Y_v(a)+Y_v(q-a)-2Y_v(q)$。上一节在这些量上给出完全相同的线性关系空间。把它们写成一个固定形式向量空间的线性形式。若采纳 [复 Schanuel 预印本](https://github.com/openai/math/tree/main/preprints/Schanuels-conjecture-December-11-2026) 的结论，正实代数数基的对数代数独立，故复端的多项式关系理想由线性关系生成，所有此类多项式关系传到有限处。若再采纳 [有限处 Schanuel 预印本](https://github.com/openai/math/tree/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026)，反向也成立。使用有限处猜想时把每个对数乘适当整数送入指数收敛盘并确保指数为代数数。这里没有独立验证两份预印本，此节只作条件推论。在线性结论中不需要这些假设。

## 5　留下的方向

对任意系数向量，恒有
$$\sum c_aY_v(a)=\left(\sum c_a\right)Y_v(q)
+\sum c_a(Y_v(a)-Y_v(q)).$$
第二部分由上文处理，第一部分恰好保留 Euler 常数。不能把总系数为零的条件删去。特别是 $\gamma-r=0$ 含有系数和为一的方向。即使把上节的两份预印本当作输入，也没有得到这个新方向的算术相容性。
