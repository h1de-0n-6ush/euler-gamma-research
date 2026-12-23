# 08C　用整数幂和提取所有有限处的一阶参数常数

采用 [06A](local06.md) 的约定 $\Gamma_p(0)=1$，$\Gamma_p(n)=(-1)^n\prod_{1\le j<n,\ p\nmid j}j$，$B_p=-p\Gamma_p'(0)$。这里使用 Morita 函数在零点局部解析这一已知性质。下述构造不用任何局部常数作输入，也不逐素数选取同余类。

## 1　消去单位根和非单位项

令 $N=n!$，$L=N^3$，$S_k=\sum_{j=1}^N j^k$，定义有理数
$$Z_N=\frac{S_L/S_{2L}-1}{L}.$$
实端 $-1/L\le Z_N\le0$。对每个固定素数 $p$，当 $n$ 充分大时，写 $m=v_p(N)$，则
$$Z_N=-\frac{\log_p\Gamma_p(N)}{N(1-1/p)}+O_p(p^{2m})
\ \longrightarrow\ -\frac{\Gamma_p'(0)}{1-1/p}=\frac{B_p}{p-1}.$$
本文的 $O_p(p^b)$ 表示赋值至少为 $b-O_p(1)$。误差指幂和与有限阶乘对数之间的差。与最终导数比较还要加上差商误差。

证明。对奇素数有 $p-1\mid L$，对 $p=2$ 有 $2\mid L$。每个单位 $j$ 满足 $j^L=\exp_p(L\log_p j)$，包括二进符号已消去的情形。记
$$U=N(1-1/p),\qquad T=\sum_{p\nmid j,\ 1\le j\le N}\log_p j=\log_p\Gamma_p(N).$$
对 $a=1,2$，一致地有
$$S_{aL}=U+aLT+O_p(p^{6m}).$$
这是因为 $v_p(L)=3m$，指数尾项从二次开始，$\log_p j$ 属于 $p\mathbb Z_p$，且非单位项的赋值至少为 $L$。有限项相加不会降低最小赋值。由 $v_p(U)=m-1$ 知 $v_p(S_{2L})=m-1$。从差式除以 $L S_{2L}$ 得 $-T/S_{2L}+O_p(p^{2m})$。由于 $T=O_p(p^m)$，可将分母换为 $U$。最后在零点展开 $\log_p\Gamma_p$ 即得所述极限。

还可以从前面的有理差商读出更强界。Morita 反射公式给出 $\Gamma_p(x)\Gamma_p(1-x)=\pm1$，在 $x\in p\mathbb Z_p$ 又有 $\Gamma_p(1-x)=-\Gamma_p(-x)$。所以 $\log_p\Gamma_p(x)$ 在零点附近为奇函数，差商误差也为 $O_p(p^{2m})$。即使只使用一阶可微性，原极限仍成立。

## 2　一个同列极限和一族不同的局部结果

设
$$A_N=\sum_{j=1}^N\frac{N}{1+jN}
-\sum_{k=1}^{N^2}\frac1k\left(\frac{N}{1+N}\right)^k.$$
第一和是把 $H_N$ 的每项分母平移 $1/N$，第二和来自 $-\log(1-t)$。实端有
$$A_N=\gamma-\frac{\zeta(2)+1/2}{N}+O(N^{-2}).$$
具体地，第一和为 $H_N-\zeta(2)/N+O(N^{-2})$，第二和与 $\log(N+1)$ 的差不超过 $(N+1)(N/(N+1))^{N^2+1}/(N^2+1)$。代入 $H_N=\log N+\gamma+1/(2N)+O(N^{-2})$ 即得。在每个固定 $p$，第一和各项赋值至少为 $m$，第二和各项赋值至少为 $km-v_p(k)\ge m$，所以 $A_N\to0$。

因此对每个固定 $\lambda\in\mathbb Q$，
$$Q_{N,\lambda}=A_N+\lambda Z_N
\longrightarrow\gamma\quad(\mathbb R),\qquad
Q_{N,\lambda}\longrightarrow \lambda B_p/(p-1)\quad(\mathbb Q_p).$$
这里没有用到 $\gamma$ 的算术性质。取 $\lambda=1$ 得到希望看到的有限处常数。取 $\lambda=0$ 得到的实端主项和一阶误差完全相同，有限处全部为零。二者在 $p=2$ 可区分，见 [06A](local06.md) 和核验脚本。甚至可将 $L$ 换为 $N^b$，任取固定整数 $b\ge3$，把实端差别推到任意指定的代数阶之后。该族的成员在各自内部固定，成员之间的有理样本不同。

## 3　约分也不能解决的高度问题

设 $\operatorname{den}$ 为最简正分母。由于 $S_L/S_{2L}=1+LZ_N$，有
$$\operatorname{den}(Z_N)\ge\operatorname{den}(S_L/S_{2L})
\ge S_{2L}/S_L\ge N^{L-1}.$$
而 $A_N$ 的分母整除
$$\prod_{j=1}^N(1+jN)\,(N+1)^{N^2}(N^2)!.$$
对固定非零 $\lambda=u/v$，由 $Z_N=(v/u)(Q_{N,\lambda}-A_N)$ 知
$$\log\operatorname{den}(Q_{N,\lambda})\ge (L-1)\log N-O_\lambda(N^2\log N).$$
由于实误差的首项不为零，$\operatorname{den}(Q_{N,\lambda})|Q_{N,\lambda}-\gamma|\to\infty$。这个构造确立了同列收敛，却无法给出趋零的整数线性型。

## 4　一个更窄的下一步

单纯提高实逼近阶数不会阻止以上变形。应研究具体几何构造是否强制某个共同的有理子空间在比较映射下保持。设 $N_0=E_{12}$，则 $I+tN_0$ 的剪切能改变候选直线。若要套用 [OpenAI 的周期轨道定理](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)，需先验证兼容几何呈现，再证明相应连通群确实含有这条剪切。仅靠 $Z_N$ 的有限处非零不产生该群。参见 [05C](orbit05.md)。
