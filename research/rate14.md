# 14C　最小分母的精确指数

采用 [14B](minimal14.md) 的 $Q^*$ 和 [13A](local13.md) 的 $d_p,h_p,m_p,r_p$。下式求和不假定同时满足两个 Wieferich 同余的素数存在或不存在。

**定理。** 有
$$
\lim_{N\to\infty}\frac{\log Q^*}{N}
=\rho=\frac{\log2}{6}
+\sum_{\substack{p\ge5\\d_p>1}}
\frac{d_p-1+1/(p-1)}{d_p+1}\frac{\log p}{p^2}.
$$
其中 $d_p>1$ 等价于 $2^{p-1}\equiv3^{p-1}\equiv1\bmod p^2$。特别地 $\rho<\mu$。求和只描述线性主项，不能据此丢掉有限层的其他奇素因子。

## 1　固定地点的上界

在 2 处 $r_2=N/12+O(1)$，由 14B 及 Legendre 公式贡献 $\log2/6$。对奇素数固定 $p$，写 $d=d_p,h=h_p,r=r_p$。把 [11A](coleman11.md) 的各 $q\ne p$ 的测度 $q\nu_{q,p}$ 按
$$
z=(\tfrac12\log_p q-\log_p x)/p
$$
推到 $\mathbb Z_p$ 并相加，记所得整值测度为 $\sigma$，总质量为 $b$，$v_p(b)=h$。于是
$$
t_k=\frac{p^k}{b}\int P_k(z)\,d\sigma,\quad
P_k(z)=\prod_{j=0}^{k-1}(z-jw),\quad w=u/p.
$$
若 $d=1$，则 $z/w$ 处处为整数环元素，$P_k/(w^k k!)$ 整值，故 $e_p^*\le h$。这涵盖 $p=3$。若 $d>1$，则 $v_p(t_k)\ge k-h$，故
$$e_p^*\le (d-1)r+v_p(r!)+h.$$

## 2　单位部分不为零

下证 $p\ge5$ 时 $\sigma|_{\mathbb Z_p^\times}\ne0$。此处必须检查不同 $q$ 与扭分支之间的抵消。

把 $z$ 换为 $y=\exp_p(-pz)$，这是从 $\mathbb Z_p$ 到 $1+p\mathbb Z_p$ 的同胚。取 $B=1+p+p^2\mathbb Z_p$，对应的 $z$ 都为单位。写 $c_q=\exp_p(\log_p q/2)$，则 $c_q^2=q/\omega(q)$，其中 $\omega$ 为 Teichmüller 代表。对固定 $q$，$y$ 的原像分为
$$x=\beta y,\qquad \beta=\omega c_q,\quad\omega\in\mu_{p-1}.$$
设 $T=p^2$，取 $1\le a<T$ 代表 $\beta(1+p)\bmod T$。在 $B$ 上用 $y$ 乘推前测度并取形式指数矩，来自该支的贡献为
$$
\frac q\beta\int_{a+T\mathbb Z_p}e^{tx/\beta}d\mu_{q,p}(x)
=\frac q\beta\sum_{\zeta^q=1,\ \zeta\ne1}
\frac{\zeta^a e^{at/\beta}}{1-\zeta^T e^{Tt/\beta}} .
$$
等号可把圆柱细分为 $p^j$ 份后作几何求和。附加因子
$(1-\zeta^{Tp^j}e^{Tp^jt/\beta})/(1-\zeta^{Tp^j})$
逐系数趋于 1。这里 $y/x=1/\beta$，正好消去了 $\nu$ 中的逆元。

右端各系数属于同一数域，故若总形式级数为零，取复嵌入后也应为零。嵌入后的各项为原点正则的亚纯函数。相反两支 $\beta,-\beta$ 的贡献相等，由 $\mu_{q,p}(-U)=-\mu_{q,p}(U)$ 和 $1/\beta$ 同时换号得出。其余不同支的 $\beta$ 比值不在 $\mathbb Q$ 中。同一 $q$ 时比值是非 $\pm1$ 的单位根，不同 $q$ 时复绝对值是 $\sqrt{2/3}$ 或其倒数。每个极点都形如 $2\pi i\beta$ 乘非零有理数，故这些支之间没有公共极点。同一支内不同 $\zeta$ 的极点也不相交，因为 $(T,q)=1$。分子在极点非零。由此总和有极点，不可能是零函数。于是限制在 $B$ 上的推前测度非零，结论成立。

## 3　有界间隔内取到下界

现在 $d>1$，故 $w\in p\mathbb Z_p$。因 $P_k$ 首一且次数为 $k$，它们（含 $P_0=1$）张成全部多项式。多项式在 $\mathbb Z_p$ 的连续函数中稠密（Mahler 展开），故存在 $k_0\ge0$，使
$$
v_p\left(\int_{\mathbb Z_p^\times}P_{k_0}(z)d\sigma\right)=b_0<\infty.
$$
取 $a=b_0+1$，$L=p^a\varphi(p^a)$。在单位 $z$ 上，任意连续 $L$ 个因子之积模 $p^a$ 为 1，因为每 $p^a$ 个因子模 $p^a$ 重复一次，且全是单位。在非单位上 $P_k$ 被 $p^k$ 整除。故充分大的 $k\equiv k_0\bmod L$ 上恰有
$v_p(t_k)=k+b_0-h$。

取不超过 $r$ 的最后一个这样的 $k$，则 $k=r-O_p(1)$，且 $m_p\sim(d+1)r$，所以该项不会被精度截断。代入 14B，再用 $v_p(k!)=k/(p-1)+O_p(\log(k+1))$，得到
$$
e_p^*=(d-1+1/(p-1))r+O_p(\log(r+1)).
$$
间隔常数只对固定素数有效。

## 4　从逐点到全局

由 $e_p^*\le m_p+d_p+h_p$，所有 $d_p+h_p$ 的加权总代价为 $O(N/\log N)=o(N)$，见 13A。其余尾项除以 $N$ 至多为 $\sum_{p>P}\log p/p^2$。先固定 $P$ 再令 $P\to\infty$，即得主式。

**高度推论。** 对固定 $p$，随 $N$ 增大，同余要求只会加强，故 $Q_N^*\mid Q_{N+1}^*$。将 [14A](det14.md) 的假设改为最小分母、局部误差赋值至少 $m_p+e_p^*$，可将 $C$ 换为 $\mu+\rho+\log2$，并据此重算 $R_*$。具体地，三行的整除指数和改为 $(\mu+2\rho)i+o(i)$（允许单个 $m_p+2e_p^*-d_p$ 为负，逐素数取与零的较大值只会加强）。实上界的分母指数改为 $\rho$。晚差向量的二进下界改为 $(1/4+1/6)k\log2-O(\log k)$，因此 $R_*$ 分母中的 $3\lambda/2$ 应改成 $17\lambda/12$。其余不等式中控制分母比的 $\mu$ 相应换成 $\rho$。归一化总变差的长段指数下界仍为 $\mu+\log2$。
