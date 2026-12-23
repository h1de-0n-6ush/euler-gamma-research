# 11B　长度线性、各处指数收敛的共同对数表

[10D](small10.md) 按阶乘上限制作前缀。本篇在固定的 Coleman 函数上改用同一组 Taylor 系数和有限差分，长度降为 $2(N+1)$，不使用目标常数作输入。$N$ 是新的截断参数，不是上一轮的阶乘。

## 1　统一的有限表

沿用 [11A](coleman11.md) 的 $q=2,3$ 和 $f_q,A_q$。在 $X=1$ 展开
$$\frac{A_q(1+T)}{1+T}=-\frac{f_q'(1+T)}{f_q(1+T)}=\sum_{k\ge0}\alpha_{q,k}T^k.$$
显式地
$$\alpha_{q,k}=(-1)^{k+1}\sum_{z^q=1,z\ne1}(1-z)^{-k-1}.$$
对 $q=2$ 得 $(-1)^{k+1}/2^{k+1}$。对 $q=3$ 得 $-1,1/3$ 开头，其后 $\alpha_k=-\alpha_{k-1}-\alpha_{k-2}/3$。置
$$b_{qj}=\frac1j\sum_{k=j-1}^N(-1)^{k-j+1}\binom{k}{j-1}\alpha_{q,k},\quad 1\le j\le N+1.$$

令 $m_p=\lfloor N/p^2\rfloor$，
$$M=\prod_{p\le\sqrt N}p^{m_p},\qquad D=1+2^N M.$$
在整数 $a_{qj}$ 中选离 $2(q-1)D b_{qj}$ 最近的一个，等距取较大者，要求对每个 $p\mid M$ 满足
$$a_{qj}\equiv
\begin{cases}q b_{qj}\bmod p^{m_p},&p\nmid qj,\\
0\bmod p^{m_p},&p\mid qj.
\end{cases}$$
第一支 $b_{qj}$ 是当地整数。由中国剩余定理唯一，且 $|a_{qj}/D-2(q-1)b_{qj}|\le2^{-N-1}$。两支分别对应 [10B](global10.md) 实端与有限处权重的两倍，乘二避免在二进地方除以二。

记 $A=\sum a_{qj}$，$X_N=A/D$，并定义
$$Y_{N,v}=\frac1D\sum a_{qj}(\tfrac12\log_v q-\log_v j),\qquad
Z_{N,v}=Y_{N,v}/X_N.$$
对充分大 $N$，各处共用同一有理系数表，$Z_{N,\infty}\to\gamma$，$Z_{N,p}\to c_p$。以下证明还适用于所有固定阶参数导数。

## 2　实端的 Newton 级数

令 $g_s(x)=(1+x)^{-1-s}$。有限差分公式给出
$$\sum_{j=1}^{N+1}b_{qj}j^{-s}=\sum_{k=0}^N\alpha_{q,k}\Delta^k g_s(0),\qquad
\Delta^k g_s(0)=\frac{(-1)^k}{\Gamma(1+s)}
\int_0^1(1-t)^k(-\log t)^s\,dt.$$
因为 $|1-z|=2$ 或 $\sqrt3$，在 $|s|\le1/2$ 上可绝对一致求和。完整级数等于
$$\frac1{\Gamma(1+s)}\int_0^1\frac{A_q(t)}t(-\log t)^s\,dt
=(q^{-s}-1)\zeta(1+s).$$
最后一步先在 $\Re s>0$ 由 Dirichlet 级数成立，再解析延拓。乘 $q^{s/2}$ 正好得到 $M_{\infty,q}(s)$。截断误差在每个固定导数上为 $O_k(3^{-N/2})$，取整误差为 $O_k((N+1)(1+\log(N+1))^k2^{-N})$。故实端生成函数的各阶导数收敛到 $2\sum_q(q-1) M_{\infty,q}$ 的相应导数，$X_N\to -2\log18$。

## 3　有限处的差分估计

对 $p\ne q$，将 11A 测度的变量 $x$ 平移成 $t=x-1$，所得测度的 Amice 变换就是 $A_q(1+T)/(1+T)$。因而 $\alpha_{q,k}=\int\binom{x-1}k d\mu$。对 $d\ge0$ 取
$$h(t)=\mathbf1_{p\nmid(1+t)}(1+t)^{-1}
(\tfrac12\log_p q-\log_p(1+t))^d,$$
非单位支定义为零。令 $E$ 为平移一步，$\Delta=E-1$。在每个 $t+p\mathbb Z_p$ 盘，$h(t+py)$ 的 $y^i$ 系数赋值至少 $\lceil i/2\rceil$。单位支上由逆元几何级数和 $v_p(p^i/i)=i-v_p(i)\ge i/2$ 得到，二进 $\tfrac12\log_2 q\in2\mathbb Z_2$。乘积保持此界。故 $(E^p-1)^r h$ 赋值至少 $\lceil r/2\rceil$，因为低阶幂被差分消去，所有起点一致。

由 $\Delta^p=E^p-1+pB(E)$，$B$ 为整数多项式，展开 $k$ 次差分得
$$v_p(\Delta^k h(0))\ge\left\lceil\frac{\lfloor k/p\rfloor}{2}\right\rceil.$$
对 $k>N$ 此下界至少 $m_p$。Newton 级数在 $\mathbb Z_p$ 一致收敛，整数点由二项反演等于 $h$，故处处等于 $h$。逐项积分得
$$\sum_{\substack{1\le j\le N+1\\p\nmid j}} b_{qj}
(\tfrac12\log_p q-\log_p j)^d
\equiv M_{p,q}^{(d)}(0)\pmod{p^{m_p}}.$$
取整后，$D\equiv1\bmod M$。对 $q=p$ 的整组系数模 $p^{m_p}$ 为零。因此共同表的第 $d$ 阶导数模 $p^{m_p}$ 等于 $\sum_{q\ne p}q M_{p,q}^{(d)}(0)$。零阶极限
$$x_p=-u_p\sum_{q\ne p}q\log_p q\ne0.$$
由 $c_p\in\mathbb Z_p$ 得一旦 $m_p>v_p(x_p)$，
$$\boxed{v_p(Z_{N,p}-c_p)\ge m_p-v_p(x_p).}$$
这里 $\sum_{q\ne p}$ 只遍历 $\{2,3\}$。如 [10B](global10.md)，同处所有 $M_{v,q}$ 都分解成共同的 $G_v(-s)$ 乘偶函数，故该表也恢复所有奇阶对数导数。

## 4　高度

有 $\log M\le N\sum_{n\ge2}(\log n)/n^2=O(N)$。又
$$\sum_j|b_{qj}|\le\sum_{k=0}^N2^k|\alpha_{q,k}|=O((2/\sqrt3)^N).$$
故系数绝对值的对数至多 $O(N)$。按素数展开对数后，最小公分母整除 $2|A|$，且
$$\lim_{N\to\infty}\frac{\log(2|A|)}N=\log2+\sum_p\frac{\log p}{p^2}.$$
由支配收敛及 $X_N\to-2\log18$ 可得。该式不声称约分后的最小公分母具有同样下界。表的长度与各处精度同为 $N$ 的线性量级。代价是对数输入的支持仍随 $N$ 变化，清分母后整数线性型也很大。
