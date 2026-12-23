# 12E　只用两个固定对数的对照

灵感来自 Open Math OS 第十二轮 B 组 m6 的工作稿。以下重新选分母，用连分数收敛分数直接控制网格，同时保证分母最简和误差符号。只讨论一阶目标，不要求原 Coleman 函数、原始质量或全部高阶矩。

**命题。** 对固定实数 $r$，存在 $U,V,Q\in\mathbb Z$，$Q>0$，$\gcd(U,V,Q)=1$，三者对数高度 $O_r(N)$，使
$$
2^{-N}<Qr-U\log 2-V\log 3<2^{1-N},
$$
$$
v_p((U\log_p2+V\log_p3)/Q-c_p)\ge m_p \quad(p\le\sqrt N).
$$
局部常数和精度取自 [11B](short11.md)。下述 $Q$ 与 $r$ 无关且 $Q\ge2^N$。在 $r=\gamma$ 与 $r=1/2$ 时都有显式算法。一般 $r$ 的存在性不包含可计算性断言。

## 局部剩余类

设 $d_p=\min(v_p(\log_p2),v_p(\log_p3))$，零的赋值取无穷。$d_2=2,d_3=1$。对 $p>3$，用 $\log_p(x^{p-1})$ 得 $d_p=\min(v_p(2^{p-1}-1),v_p(3^{p-1}-1))$。取
$$
Q=2^N\prod_{3\le p\le\sqrt N}p^{d_p},\qquad W=QM.
$$
因 $d_p\log p\le(p-1)\log2$ 对奇素数成立，$\log W=O(N)$。

在模 $p^{m_p+v_p(Q)}$ 下解 $a\log_p2+b\log_p3\equiv Qc_p$。右侧被 $p^{d_p}$ 整除，左侧有一个系数除去此因子成为单位。把另一个未知数置为 1 再求解，保证两者不同时被 $p$ 整除。中国剩余定理给出 $0\le a,b<W$。任取 $U=a+iW,V=b+jW$ 均保持局部结论与最简性。

## 实端网格

令 $\theta=\log3/\log2$，由素因子分解它无理。取第一个分母 $k\ge16W2^N$ 的连分数收敛分数 $h/k$。前一分母 $k_0$ 满足
$$
|k_0\log3-h_0\log2|<\log2/k .
$$
[Matveev 的对数线性型下界](https://www.mathnet.ru/eng/im314) 对固定的 2、3 给出左边至少为 $(2+k_0)^{-C}$，常数可取充分大。于是 $\log k=O(N)$。这里只用到固定两个对数之比的有限无理性度量。

取 $\eta=3\cdot2^{-N-1}$，
$$
y=(Qr-a\log2-b\log3-\eta)/(W\log2).
$$
选整数 $l$ 使 $|ky-l|<0.51$，再取 $0\le j<k$ 满足 $jh\equiv l\bmod k$，$i=(l-jh)/k$。由 $|\theta-h/k|<1/k^2$ 得
$$
|y-i-j\theta|<1.51/k .
$$
乘上 $W\log2$ 后误差小于 $0.1\cdot2^{-N}$，故符号和双边界成立。$|i|=O_r(k+1)$，高度满足所需限制。对 $r=\gamma$ 用 [12A](signed12.md) 的 $T_K$ 代替实目标，取 $K=N+\operatorname{bitlength}(Q)+12$，额外误差小于 $0.01\cdot2^{-N}$。

[程序](fixed12.py) 在 $N=16,32,64,128,256$ 上逐个检查，输出见 [fixed12.txt](fixed12.txt)。程序通过舍入求得同一个 $i$，最后直接用区间检验误差。并未得到原始解析构造落在固定对数空间内的表达式。两个固定对数前的有理系数随层数变化，层间没有强制的代数过渡。
