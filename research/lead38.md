# 第38轮证明附录（正文与审查裁决见 gamma38.md）

双方向族、AB 投影猜想和 W 消元由用户提出。以下是主控在接收外部研究报告前的推导，非最终优先权或证明认证。沿用 37A 与 36C。

## M1 解析极值

记 $H=h+k,\ s=n+2H,\ Q_s=[x(1-x)y(1-y)]^s$，
$P=Q_n(xy)^{2H}(x-y)^{2h}(x+y-1)^{2k}$，
$J=e\int_{[0,1]^2}P e^{-xy}=A(e\gamma+\delta)+Be+C$。
指数支撑在 $[s,2s]^2$，总次数 $4n+6H$，系数绝对值和至多 $4^{n+h}9^k$。
用 $1-z^2\le e^{-z^2}$ 分别处理 $z=2x-1,2y-1$ 得
$Q_n\le16^{-n}\exp[-2n((x-y)^2+(x+y-1)^2)]$。两个方向各自求极大给
$J\le e16^{-n}(h/(2en))^h(k/(2en))^k$（零次按 1）。故用户的 $n=64H,h=k=H/2$ 与 $J(Q_s)\asymp16^{-s}/s$ 之比为 $O(H e^{-H})$。

**固定单变量次数的最优指数率。** 写 $a=h/s,b=k/s,c=n/s=1-2(a+b)$，
$$F=P^{1/s}=xy[(1-x)(1-y)]^c |x-y|^{2a}|x+y-1|^{2b}.$$
在 $(2/3,1/2)$ 恒为 $1/18$。若此为最大值，两偏导要求
$3/2-3c+12(a+b)=2-2c-12a+12b=0$，即 $n:h:k=30:2:1$。
对任意固定正比例，两条直线划出的每个开三角形上 $\log F$ 边界趋于负无穷，Hessian 负定（$\log x+\log y$ 严格贡献，其余半负定），各有唯一极大点。反射 $(x,y)\mapsto(1-y,1-x)$ 在 $x+y<1$ 上严格增大 F，因 $1>c$。交换变量给出两个等高主峰。故上述必要条件也充分。设其中一峰为 $(x_0,y_0)$，$T=-\nabla^2\log F$ 在该点取值，标准二维 Laplace 展开给出
$$J\sim\frac{4\pi e^{1-x_0 y_0}}{s\sqrt{\det T}}F(x_0,y_0)^s.$$
具体地，两峰外紧集有固定指数差，峰内按 $s^{-1/2}$ 缩放并用负定二次型支配。最优时对基准比为 $\Theta((8/9)^s)$。即使比例变化，在固定测试点取半径 $c_0/\sqrt{s}$ 的梯度非负半圆盘，因邻域二阶导数一致有界，仍有 $J\gg18^{-s}/s$。

**目标系数。** 由角平均
$$ A=\int_0^\infty e^{-t}\int_0^{2\pi}P(\sqrt t e^{i\theta},\sqrt t e^{-i\theta})\frac{d\theta}{2\pi}\,dt $$
得 $(-1)^h A>0$。令 $m=2n+3H$。总次数及系数和给上界，限制 $m<t<m+1,2\pi/3<\theta<3\pi/4$ 给下界（被积多项式绝对值至少 $t^m e^{-O(s)}$），故 $\log|A|=\log m!+O(s)$。

更精确地，固定正比例，写 $w=t/m,z=-\cos\theta$，定义
$$\phi=\log w-w+(h/m)\log(1-z^2)+(2k/m)\log|z|,\quad
L=(2nz+k/z)/(m\sqrt w),\quad G=(n(1-2z^2)-k/(4z^2))/(mw).$$
在 $p=(1,\sqrt{k/H})$ 取值，$T_1=-\phi''(p)=\mathrm{diag}(1,4H^2/(hm))$。则
$$|A|\sim\frac{2m^m4^H}{\sqrt{(1-p_z^2)\det T_1}}
\exp\{m\phi(p)+\sqrt m L(p)+G(p)+\tfrac12\nabla L(p)^tT_1^{-1}\nabla L(p)\}.$$
事实上提取 $m^{m+1}4^H/\pi$ 后，积分为权 $(1-z^2)^{-1/2}$ 乘
$w^m e^{-mw}(1-z^2)^h(z+1/(2\sqrt{mw}))^{2k}(1+2z/\sqrt{mw}+1/(mw))^n$。
在两峰邻域取对数即 $m\phi+\sqrt m L+G+O(m^{-1/2})$。负峰因 L 反号而可略。按 $m^{-1/2}$ 缩放后指数差受 $-c_1|v|^2+c_2|v|+O(1)$ 控制，高斯配方给所列常数。远离峰时，在紧的正 w 区间被积函数去权后的 m 次根一致趋于 $e^\phi$（含 $z=0$）。在两端用 $e^{-w} w^{1-(n+k)/m}(\sqrt w+1)^{2(n+k)/m}$ 控制该根，趋零且大 w 有指数尾。

## M2 移位格与额外整除

令 $u_i=i!\sum_{j=0}^i1/j!$。对单项式 $i<j$，37A 三元组为
$(0,(i!-j!)/(j-i),(u_j-u_i)/(j-i))$，对角为 $(i!,-i!H_i,c_i)$，$c_0=0,c_{i+1}=(i+1)c_i+u_i$。下降阶乘和表示 $u_i$，故差商整数。
支撑方框内三元组的像恰为
$$s!\mathbb Z\times(s!/L_s)\mathbb Z\times\mathbb Z,\quad L_s=\mathrm{lcm}(1,\dots,s),\quad s\ge1.$$
包含性由 $i!H_i$ 的每项分母 $j\le s$ 或 $s<j\le i$ 分别处理，后者可从 $i!/s!$ 中删去。反向，对 $s\ge2$ 用 $(s+1)eK_{s,j}-eK_{s+1,j+1}=eE_j$ 得 $(0,j!,-u_j)$，取 $j=s,s+1$ 作前者乘 $s+1$ 减后者，得纯第三单位。清掉第三坐标后已有纯第二 $s!$。对每个 $p\le s$ 令 $d$ 为不超过 s 的最大 p 幂，取 $i=s,j=s+d$，第二坐标除以 $s!$ 后为 $(1-\prod_{l=1}^d(s+l))/d$，分子为 p 单位。Bézout 给所求纯第二坐标，最后用对角 s 补第一坐标。$s=1$ 的三行 $(1,-1,1),(0,-1,3),(2,-3,4)$ 行列式绝对值 1。

**双差分同余。** 对含因子 $(1-x)^n(1-y)^n$ 的整数多项式，在每个素数处有
$$ C+A V_p\in(n!)^2\mathbb Z_p,\qquad V_p=\sum_{j\ge0}(-1)^j j!. $$
令 $u(z)=\sum_{m\ge0}z^{\underline m}$。在 $\mathbb Z_p$ 上各项及一阶导数项赋值至少 $\lfloor m/p\rfloor-1$，因为至多删去一个因子。用逐项形式导数，$u(z)=1+zu(z-1)$ 给 $u'(0)=V_p$ 及 $u'(i)=c_i+i!V_p$。所以 C 加 A 乘 $V_p$ 是单项式指标上 u 的差商，对角取上述导数。每个有限部分和的差商为整系数二元多项式，分别取 n 阶差分均贡献 $n!$（下降阶乘基）。有限个指标取极限即证。因 $s\le2n$ 时 $s!/L_s\mid(n!)^2$（Legendre 每层至多差 1），原核有 $s!/L_s\mid g=\gcd(A,B,C)$。纯第三单位表明仅靠支撑没有此结论。

## M3 全向量高度与本原区间

关键实积分为
$$B+\gamma A=-\int_0^\infty e^{-t}\log t\int_0^1 P(t^v,t^{1-v})\,dv\,dt.$$
对单项式积分后即阶乘差商，对角用 $\Gamma'(i+1)$。$t<1$ 部分绝对值至多 1。$t>1$ 两个端点因子同号，P 非负。限制 $2s\le t\le2s+1$、$2\le y=t^{1-v}\le3$，此时 $x=t/y$，$|\log t\,dv|=dy/y$，多项式下界为 $t^{2s}e^{-O(s)}$。上界用系数和与单项式公式。故固定 $H/s>0$ 时，A 比此量小，且 $C=J-e(B+\gamma A)-\delta A$，从而
$$\log|B|=\log((2s)!)+O(s),\qquad\log|C|=\log((2s)!)+O(s).$$
第一坐标的阶乘优势不传到全向量。

[Fischler–Rivoal 定理 1](https://arxiv.org/pdf/2301.01158) 取有理域、点 1、三个 E 函数 $1,e^z,f=e^z\operatorname{Ein}(z)$，其中 $f'=f+(e^z-1)/z$，$f$ 的指数生成系数为 $H_j$，分母由 $L_j$ 控制。因 $J>0$，定理给 $J/g\gg_\epsilon \mathcal H^{-2-\epsilon}$，$\mathcal H=\max(|A|,|B|,|C|)/g$。因而对上述固定比例且 $s\le2n$，令 $\lambda=\log g/(s\log s)$，
$$1-o(1)\le\lambda\le4/3+o(1),\qquad
\frac{\log\mathcal H}{s\log s}=2-\lambda+o(1),\quad
\frac{-\log(J/g)}{s\log s}=\lambda+o(1).$$
这里先固定任意正 $\epsilon$ 再取极限。没有证明 $\lambda$ 收敛或优于基准。核验脚本 check38.py 只提供有限证据。

## M4 与 M6 消元后的精确障碍

取整数三元组 P,Q，Euler 既约数 $u/d=U_N/B_N$。记
$\Delta=A_PC_Q-A_QC_P,\ Z=B_PC_Q-B_QC_P,\ R=B_PA_Q-B_QA_P$。
用 $W_i=dC_i+uA_i$ 交叉消元，再除全部内容，与直接本原化
$$(d\Delta,dZ+uR)$$
完全相同。若 $\Delta=0$ 则无目标，若 $R=0,\Delta\ne0$ 则本原方向固定（固定核对）。对 $\Delta R\ne0$，内容
$$G=\gcd(d\Delta,dZ+uR)\mid |\Delta|\gcd(d,R).$$
因为 $\gcd(d,dZ+uR)=\gcd(d,R)$。于是本原第一坐标至少 $d/\gcd(d,R)$。原方框内 $W=0$ 的像由 $A\in\mathrm{lcm}(s!,d)\mathbb Z,\ B\in(s!/L_s)\mathbb Z,\ C=-uA/d$ 精确描述，但像格不保证实现多项式有小积分。

**固定核对的密度一障碍。** 设 $E=\delta-u/d>0$。本原形式为
$$\frac dG(\Delta\gamma+Z+\delta R-ER).$$
若括号内的常数部分非零，则绝对值趋于无穷，因为 Euler 分数严格递增且有界，既约分母趋于无穷。若常数部分为零，则由 36C 在密度一上 $\log d\sim N\log N$，而 $\log E=-4\sqrt N+O(1)$，仍趋于无穷。故固定核对不能给全序列突破。对变核对，
$$eG(A_{\rm prim}\gamma+B_{\rm prim})=W_Q J(P)-W_P J(Q)-d\Delta E.$$
若前两项之差绝对值至多末项一半，则形式绝对值至少 $dE/(2e\gcd(d,R))$。因此在此区域要趋零，必须 $\gcd(d,R)/(dE)\to\infty$。另一条开放路线是三项发生定量相消。此判据在替换目标时仅为形式代数，不区分 $1/2,\sqrt2,\sqrt[3]2$，没有推出目标专属同余。

## M5 两个再设计

从 $n:h:k=30:2:1$ 出发，分别乘以 $(xy)^{2l}D^{2l}$，
$$D=3xy-1\quad\text{或}\quad D=(2x-1)(2y-1).$$
令 $s'=s+2l$。均支撑于 $[s',2s']^2$，角平均同号非零，系数和至多另乘 $4^{2l}$ 或 $9^{2l}$，总次数增加 $8l$，最高对角增加 $4l$，保留 $s'!/L_{s'}$ 整除（$s'\le2n$）。两种 D 在两主峰均为零。取其邻域使 $18xy|D|<1/2$，补集上 $18F\le1-\eta$。对充分小固定正有理数 $l/s$，全域 $(18F)^s(18xy|D|)^{2l}$ 指数衰减，故同次数下严格超越原族最佳解析率。上节实积分下界区域两种 D 的绝对值均至少常数乘 t，第二、三坐标仍为 $(2s')!e^{O(s')}$。净成果限于解析率，实际公因子和移动消元需另证。

## M5–M6 主控新增主方案 T，阶乘上下界闭合

**选择移位而非提高方向重数。** 令
$$T_m=(xy)^{2m}[(1-x)(1-y)]^m,\qquad m\ge1.$$
一般下端 r 与端点重数 m 给最高次数 $r+m$，前述两条整除链的共同阶乘主阶为 $\min(r,2m)$，比值在 $r=2m$ 唯一最大。这里只优化保证量。此时最大单变量次数 $3m$，若 m 偶则与 $Q_{3m/2}$ 相同。设 $g_m$ 为三元组内容。主张
$$\log g_m=2\log(m!)+O(m),\qquad
\log\mathcal H_m=\log(m!)+O(m),\qquad
\log(J(T_m)/g_m)=-2\log(m!)+O(m).$$
所以本原三常数形式达到高度负二次的对数主阶。Fischler–Rivoal 给出指数上限，但以下直接证明还控制 O(m) 项。

取三行 $P_i=T_m, xT_m,xyT_m$。分量整数，因支撑在 $[2m,3m+1]^2$ 且 $m+1\le2m$。每行的 A 为 $(2m)!$ 的倍数，B 为 $(2m)!/L_{2m}$ 的倍数。由双差分同余，C 为 $(m!)^2$ 的倍数。因此三行分别可除以
$$q_m=\gcd((2m)!/L_{2m},(m!)^2)\ge(m!)^2/L_{2m}.$$
所有行高至多 $(3m+1)!\exp(O(m))$，由单项式公式及 $u_i\le e i!$ 得。第一行 $A_0=\sum_{j=0}^m\binom mj^2(2m+j)!\ge(3m)!$。

**非零证书。** 把三列改为 $A,I=-B-\gamma A,J$，变换行列式绝对值为 1。由对角提取得 $A_1<0,\ A_2\ge(2m+1)A_0$（x 行配对相邻二项系数，xy 行各项乘以对角指标加一）。令 $r_i=J_i/J_0$，则 $0<r_1,r_2<1$。把第 1、2 行各减第 0 行的 $r_i$ 倍，A 列一负一正。I 列均严格正于充分大 m。事实上 M3 表示在 $t<1$ 部分的绝对值至多 1，$t>1$ 时两乘子 $x-r_1,xy-r_2$ 非负，$T_m$ 非负；限制 $3m<t<3m+1,\ 2<y<3$ 得下界 $(3m)!\exp(-O(m))$。故二阶余子式两项同号，原整数行列式非零。

**高度夹逼。** 用 J 替换最后一列，$|J_i|\le e$，故
$$g_m q_m^2\le|\det|\le ((3m+1)!)^2\exp(O(m)).$$
因 $\log L_{2m}=O(m)$ 且 $\log(3m)!=3\log m!+O(m)$，得所称公因子与本原高度。又 $J_0$ 在 $\mathrm{Beta}(2m+1,m+1)^2$ 与其 e 倍之间，故本原余项结论成立。更精确地，两独立 Beta 变量集中到 $2/3$，有 $J_0\sim e^{5/9}\mathrm{Beta}(2m+1,m+1)^2$。

**同次数比较与界限。** 该族把 $3m$ 次下的保证公因子从基准支撑法的 $3m/2$ 阶提升到 $2m$ 阶。且对任意正积分、整三元组、$J\le e$ 且原高为 $(3m)!\exp(O(m))$ 的比较族，M3 定理给 $\log g\le (2+o(1))m\log m$，故 T 达到允许上限。下节进一步给出密度一严格比较，尚不能宣称每个指标都严格改善。

**移动消元的符号与内容。** 上述 T 和 xT 配对，$R=A_0 I_1-A_1 I_0>0$ 对充分大 m 成立，且 $\Delta=eR+A_0J_1-A_1J_0>eR$。于是 $\log R=\log\Delta=2\log((3m)!)+O(m)$。对 $N\to\infty,\sqrt N=o(m\log m)$，$|W_Q J_P-W_P J_Q|\le d(3m)!\exp(O(m))=o(d\Delta E)$。因此所得直接形式严格负，绝对值渐近 $d\Delta E/(eG)$。特别地，若 $N\asymp m$，两行先各自本原化后 $|R_{\rm prim}|\le(m!)^2\exp(O(m))$（行列式证明对另两行同样适用）。在 $N\ge(2+\epsilon)m,\ N=O(m)$ 且 Euler 内容满足 $\log c_N=o(N\log N)$ 的指标上，M4 下界给本原形式发散。同步 $N=m$ 时，最小剩余问题是证明或否证
$$G/(d\Delta E)\longrightarrow\infty$$
于独立指定子列。等价地，需要消元后本原第一系数为 $o(\exp(4\sqrt N))$。这是所需约分的定量定位，未产生这种约分，不能宣称无理性。

## 数值证据

check38.py 不读取目标常数。程序用有理 Beta 和精确计算质量 $b=\int P$，所以 $b/g\le J/g\le eb/g$，只在显示时取浮点对数。H=2 时单方向与双方向的 $\log(b/g)$ 约为 −776.087、−768.684，H=4 时约为 −1727.655、−1719.655。两个样本的区间分离，单方向本原积分更小。T 在 m=128 时 $\log g$ 约 920.974，$\log\mathcal H$ 约 994.606。有限结果不代替证明。

## M6 补证，利用 35B+ 闭合密度一严格比较

设 $f_j$ 为基准核 $Q_j$ 的实际三坐标公因子。由 [30D](gamma30.md) 展开其行是 $(q_j,-p_j,-s_j)$。也可由 37A 逐项得到 A 为 $q_j$，B 为 $-p_j$（用 $1/\prod_{i=0}^j(z-i)$ 的部分分式在各极点比较常数项，得 $\sum_{l\ne i}(-1)^l\binom jl/(i-l)=(-1)^i\binom ji(H_{j-i}-H_i)$），再由积分恒等式确定 C。令 $G_j$ 为此行及下一行的三个二阶子式的公因子。有
$$f_j f_{j+1}\mid G_j,\qquad j!/L_j\mid f_j.$$
故
$$-\log L_j\le\log(f_j/j!)\le\log(G_j/(j!)^2)+\log L_{j+1}-\log(j+1).$$
由 [35B+](gamma35.md) 的非负超额对数和界，$\sum_{j\le X}|\log(f_j/j!)|=O(X^2)$。这只用上游的均值界，不要求任何单素数猜想。限制到 $j=3l,m=2l$，异常集原像在 l 中仍为零密度，故 $\log f_{3l}=3l\log l+o(l\log l)$ 在自然密度一成立。原高的对数两者均为 $\log((6l)!)+O(l)$，两原积分对数均为 $O(l)$，因此同最大单变量次数、同总次数下
$$\log\frac{\mathcal H(Q_{3l})}{\mathcal H(T_{2l})}
= l\log l+o(l\log l),\qquad
\log\frac{J(Q_{3l})/f_{3l}}{J(T_{2l})/g_{2l}}= l\log l+o(l\log l).$$
两式误差绝对值对 $l\le X$ 求和均为 $O(X^2)$。这是三常数形式的严格本原净收益，不能移植到已经消去两个未知数的二坐标形式。

## M6 再补证，三行证书限制二次约分

将 T、xT、xyT 各自除三坐标内容得整数矩阵 V，前两行仍记 P,Q，以下字母均在此规范下计算。行列式非零且 $|\det V|\le\exp(O(m))$。令 $w=\gcd(W_P,W_Q)>0$，$z=(W_Q,-W_P,0)/w$。因 z 本原，$zV$ 的三坐标内容整除 $\det V$（右乘伴随矩阵）。前两坐标的内容至多再多因子 d，因为 $d(zV)_3=-u(zV)_1$。所以
$$G\mid d w|\det V|,\qquad
w\le d\,m!\exp(O(m)),\qquad
\frac{d\Delta}{G}\ge\frac{m!}{d}\exp(-O(m)).$$
这里 $\Delta=(m!)^2\exp(O(m))$ 由前述正下界及两行内容得。Euler 原分母 $B_N=N!\sum_{j=0}^N\binom Nj/j!\le N!\exp(2\sqrt N)$（指数级数平方）。故 $1\le N\le(1-\epsilon)m$ 时，本原直接形式绝对值至少 $\exp(\epsilon m\log m-O_\epsilon(m))$，对所有这些指标一致成立。M6 的误差比较对有界 N 也有效，因 $E_N>0$。此处不需要 Euler 内容密度假设。

更精确，设 $t=G/w$，则 $t\mid d|\det V|$ 且 $t\mid dZ+uR$，故 $t\mid\gcd(d,R)|\det V|$。所以若 $N=m$ 时本原形式趋零，必须同时满足
$$\log\gcd(d,R)\ge\log m!-O(m),\qquad
\log w\ge2\log m!-O(m).$$
这是由 $G\gg d\Delta E$、$E=\exp(-O(\sqrt m))$、w 上界和 $t\le d\exp(O(m))$ 分别推出。两个 W 的共同整除与 d 对 R 的整除需要同时接近各自允许的阶乘上界。只获得其中一条不足以证明目标。

## M6 新补证，固定 Euler 指标时的唯一性（主控）

固定常数 $C>0$。对充分大 N，在
$$\sqrt N\le m\le2N$$
内，至多一个整数 m 使 T 与 xT 消元后的本原一次形式绝对值不超过 C。这个结论也适用于保留任意有限个同步偏移的联合搜索。它不排除每个 N 都取唯一的 m=N。

**证明。** 回到未约分的 T、xT 两行，记 $E=\delta-u/d$，
$$X_m=\frac{(W_1/d)J_0-(W_0/d)J_1}{\Delta},\qquad
r_m=-\frac{dZ+uR}{d\Delta}=\gamma+\frac{E-X_m}{e}.$$
以下比较在同一个 N 下进行。由二项式平方和
$$A_0\le(3m)!\sum_{j=0}^m\frac{(m/2)^j}{(j!)^2}
\le(3m)!\exp(\sqrt{2m}),$$
因为倒序 j 项的阶乘比至多 $(2m)^{-j}$。角积分 Cauchy–Schwarz 给
$|A_1|\le\sqrt{A_0 A_2}\le\sqrt{3m+1} A_0$。在 M3 实积分中限制 $3m<t<3m+1$ 和 $1/2<v<1/2+1/(\log m)^2$，则 $x,y=(1+o(1))\sqrt{3m}$，且
$$I_0\ge(3m)!\exp(-(2/\sqrt3+o(1))\sqrt m).$$
这里 $T_m=t^{3m}[(1-1/x)(1-1/y)]^m$，区间宽度与 Stirling 因子只产生对数损失，$t<1$ 的贡献有界。因此 $EA_0=o(I_0)$ 一致成立，因为 $2\sqrt2>\sqrt2+2/\sqrt3$ 且 $E=\exp(-4\sqrt N+O(1))$。

令 $r=J_1/J_0\to2/3$，由 $x\ge1$ 在 $t>1$ 成立得 $I_1\ge I_0-O(1)$。于是
$$X_m=\frac{J_0[e(I_1-rI_0)+E(rA_0-A_1)]}
{e(A_0I_1-A_1 I_0)+A_0J_1-A_1J_0},\qquad
\frac{J_0}{\sqrt m A_0}\ll X_m\ll\frac{J_0}{A_0}.$$
下界用 $I_1-rI_0\gg I_1$ 及分母 $\ll\sqrt m A_0 I_1$，上界用分母 $\ge e A_0 I_1$。将 $A_0(m)$ 的第 i 项和 $A_0(m+1)$ 的第 $i+1$ 项逐项比较，得 $A_0(m+1)\ge(2m)^3 A_0(m)$。又 $J_0$ 随 m 递减，故 $X_{m+1}/X_m\ll m^{-5/2}$，严格下降。

在整个窗口 $X_m\ll1/(3m)!=o(\exp(-8\sqrt N))$，由 Stirling 公式可知。若 $r_m$ 既约分母为 q 且 $q|\gamma-r_m|\le C$，则 $q\ll_C\exp(4\sqrt N)$。两个这样的不同有理数间距至少 $\gg_C\exp(-8\sqrt N)$，与严格单调及上述窗口总宽度矛盾。证毕。

**可检验后果。** 固定 N 时只需计算有理数 $r_{\lceil\sqrt N\rceil}$ 与 $r_{2N}$，利用连分数寻找闭区间内最小分母有理数，再用有理数二分匹配 m（仅在已证渐近范围）。不需要用 $\gamma$ 的小数。即使最小分母很小，也仍需检查是否为某一行实际产生的值。

## M6 主控续研，三连基准行排除同步窗口

以下独立于前面的唯一性引理与 35B+ 密度估计。令 $F=e\gamma+\delta$，$D=B_N,\ U=U_N$ 为**未约分** Euler 行，$\xi_N=(F-U/D)/e$。对固定 $K>0$，整数 $q>0,p$ 满足 $|p|\le Kq$。对任意正整数 j，成立
$$
qD\big(1+((2j)!)|\xi_N-p/q|\big)
\ \ge\ e^{-O_K(j)}\gcd(j!,(N!)^2).
\tag{38X}
$$

**证明。** 取整数行 $L=(qD,-pD,-qU)$。另取 $Q_i$ 的系数行 $v_i=(q_i,-p_i,-s_i)$，$i=j,j+1,j+2$（这里小写带下标者为 Aptekarev 序列）。由 30D，三行行列式绝对值为 $(j!(j+1)!)^2(16j+17)$，故可取其中两行与非零 L 构成非零整数行列式 Z。此选择只涉及整数运算。

在每个素数处把第三列加 $V_p$ 倍第一列（此处下标 p 表示素数）。对基准行，所得第三项被 $(j!)^2$ 整除，前两项均被 $j!/L_{j+2}$ 整除，后一句按有理商理解，亦可先把两行各乘 $L_{j+2}$ 再取整数整除。对 L 行，第三项被 $(N!)^2$ 整除。为核查最后一点，写 $D=\sum_{k=0}^N k!\binom Nk^2$，$U$ 同和各项再乘 $\sum_{l<N-k}(-1)^l l!$。抽尾后
$$
D V_p-U=\sum_{a\ge0}(-1)^a N!\sum_{b=0}^N(-1)^b\binom Nb (b+1)\cdots(b+a)
=(N!)^2\sum_{a\ge0}(-1)^{a+N}\binom aN a!/N!.
$$
第二式 $a<N$ 的项按零处理，利用 $\binom{a+b}a$ 对 b 的 N 阶差分。级数在每个有限地方收敛。

按新第三列展开，L 贡献的项含 $(N!)^2(j!)^2$，任一基准行贡献的项含 $(j!)^3$，这里已乘两行的清分母因子。因此
$$
(j!)^2\gcd(j!,(N!)^2)\mid L_{j+2}^2 Z.
$$
实端第三列改为第三列加 F 倍首列和 e 倍次列。基准行该项为 $J(Q_i)\le e$，其余项至多 $(2j)!\exp(O(j))$。L 第三项为 $eqD(\xi_N-p/q)$，余项为 $O_K(qD)$。展开得
$$|Z|\le qD e^{O_K(j)} (2j)!\big[1+(2j)!|\xi_N-p/q|\big].$$
用 $(2j)!/(j!)^2\le4^j$ 和 $L_{j+2}=\exp(O(j))$ 即证。这里没有假设 $\gamma$ 有理，也没有用目标实数来选择行。

**应用。** 对 T 与 xT 消元所得 $r_m=p/q$，取 $N\asymp m$。由 M6 的正下界 $\Delta\ge\exp(-O(m))((3m)!)^2$ 及 $|W_i|/d\le(3m)!\exp(O(m))$，
$$|\xi_N-r_m|\le \exp(O(m))/(3m)!.$$
这一步不依赖 $X_m$ 的符号。取 $j=\lfloor3m/2\rfloor$。若 $N\ge 3m/4$，则 $j\le2N$，所以 $j!/\gcd(j!,(N!)^2)\le\binom{2N}N\le4^N$。由 38X 和 $D\le N!e^{2\sqrt N}$ 得
$$q\ge \frac{\lfloor3m/2\rfloor!}{N!}\exp(-O(m)).$$
尤其 $N=m$ 时 $q\ge (m!)^{1/2}\exp(-O(m))$。因 $\xi_N-\gamma=(\delta-U/D)/e=\exp(-4\sqrt N+O(1))$，上式给出的逼近误差远小于此量，故
$$q|r_m-\gamma|\ge\exp((3m/2-N)\log m-O(m)).$$
这在 $3m/4\le N\le(3/2-\epsilon)m$ 一致发散。结合前述伴随矩阵论证，排除 $1\le N\le(3/2-\epsilon)m$，包括所有固定同步偏移。甚至 38X 自身取 $j=\min(2N,\lfloor3m/2\rfloor)$ 就能覆盖增长的较小 N（当 $2j\le(3-\epsilon)m$ 时 $(2j)!\exp(O(m))/(3m)!$ 有界）。这里 j 较小时显式代入 $j=2N$，公因子为 $(N!)^2$，38X 损失是 $e^{O(N)}$ 而非 $e^{O(m)}$，故 $N\to\infty$ 时有效。也可直接用伴随矩阵界覆盖小 N。仅 38X 在临界斜率主阶消失。

**范围。** 任何有界有理数列只要以 $\exp(O(m))/(3m)!$ 精度逼近同一 $\xi_N$，都受此约束。这是混合值的有限精度分母下界，不是对 $\gamma$ 单独的无理性度量。原先同步双公因子问题无需分别解出就能排除小形式。

## 38Y 主控续研，保留指数常数后越过临界斜率

**审查补充。** T1 收到的摘录没有 M3。这里同时补强其所需正性。对
$P=(xy)^r[(1-x)(1-y)]^n$，$r=n$ 或 $2n$，置 $d=r+n$，乘子为 $1,x,xy$，三行按 0、1、2 编号。令 $b_i=J_i/J_0\in(0,1)$（$i=1,2$）。对 $I=-B-\gamma A$ 的 M3 积分，在 $t<1$ 时 $P$ 及乘子 $1,x-b_1,xy-b_2$ 的绝对值均不超过 1，且 $\int_0^1|\log t|\,dt=1$。在 $t>1$ 时三种乘积均非负。限制到 $d<t<d+1$、$|v-1/2|\le 1/\log d$，两个变量在 $e^{-2}\sqrt d$ 与 $e^2\sqrt d$ 之间，三种乘子最终均至少 1。故
$$\min(I_0,I_1-b_1I_0,I_2-b_2I_0)\ge d!\exp(-O(\sqrt d)),$$
因为 $P=t^d[(1-1/x)(1-1/y)]^n$，两端点因子合计损失至多 $\exp(O(\sqrt d))$，用 Stirling 公式再减 1 即可。这独立保证两族三行的非零性，包括 $I_0>0$。

同一三行的 $|A|,|B|,|C|$ 均至多 $d!\exp(O(\sqrt d))$。事实上 $A_0=\sum_{l=0}^n\binom nl^2(d-l)!\le d!\sum_{l\ge0}n^l/(l!)^2\le d!e^{2\sqrt n}$，$A_2\le(d+1)A_0$，$|A_1|\le\sqrt{A_0A_2}$。在 $t>1$ 上 $P\le t^d$，乘子至多 t，所以 $|I_i|\le 1+(d+2)!$。由 $C_i=J_i+e I_i-\delta A_i$ 完成。对 T 与 xT，$\Delta\ge e A_0 I_1\ge((3m)!)^2\exp(-O(\sqrt m))$。因 $\max x^2(1-x)=4/27$，有
$$|\xi_N-r_m|\le (4/27)^{2m}\exp(O(\sqrt m))/(3m)!$$
一致于 $N\ge1$，仅用 $U/D$ 有界。

**38X 加强。** 为独立于三连递推，改取 $Q_j,xQ_j,xyQ_j$。三行独立由上段正性和 M5–M6 的 A 列符号证明。与 L 构成非零行列式 Z 的两行，第一列均被 $j!$ 整除。只乘**第二列**以 $L_{j+1}$ 即使两行第二项也被 $j!$ 整除。对角 $i!H_i$ 中分母大于 j 的项可从 $i!/j!$ 中消去，非对角指标差至多 $j+1$。C 是整数，第三列全素数双差分不变。这里 Z 可为有理数，例如 $xQ_1$ 的 B 为 $1/2$。先乘第二列，再在各有限地方变换第三列。所得非零整数是 $L_{j+1}Z$，满足
$$(j!)^2\gcd(j!,(N!)^2)\mid L_{j+1}Z.$$
实端两辅助余项均至多 $e16^{-j}$。合并两端及 $\binom{2j}j\le4^j$，
$$qD\left(1+16^j(2j)!\,|\xi_N-p/q|\right)
\ge\gcd(j!,(N!)^2)\frac{4^j}{L_{j+1}}\exp(-O_K(\sqrt j)).\tag{38Y}$$
这里 $p/q$ 为任意有界有理数，估计对 N 一致。该式不假设 $\gamma$ 有理。

**参数优化。** 令
$$a=\tfrac34\log16-\log(27/4)=\log(32/27),\qquad
j=\left\lfloor\tfrac32m-a\,m/\log m\right\rfloor.$$
因为 $\log((2j)!/(3m)!)=-2am+o(m)$，
$16^j(2j)!|\xi_N-r_m|\le\exp(o(m))$。对 $N\asymp m$ 有
$$\log\gcd(j!,(N!)^2)=\min(j,2N)\log m+O(m)$$
（当 $j\le2N$ 用中心二项式，当 $j>2N$ 则直接整除）。在 $N=(3/2+o(1))m$ 还可精确到 $o(m)$ 损失：若 $N\ge j$ 则公因子就是 $j!$；若 $N<j$，置 $h=j-N=o(m)$，因 $h!\mid N!$，$j!/\gcd(j!,(N!)^2)$ 整除 $\binom jh$，其对数为 $o(m)$。

取 $N=\tfrac32m+\beta m/\log m+o(m/\log m)$，由素数定理 $\log L_{j+1}=j+o(j)$、$\log D\le\log N!+2\sqrt N$，
$$
\log q\ge(\kappa-\beta)m+o(m),\qquad
\kappa=\tfrac32(\log4-1)-a=\log(27/4)-\tfrac32=0.4095425\ldots.
$$
此处 q 为 $r_m$ 的既约分母。由于 $|\xi_N-\gamma|=\exp(-4\sqrt N+O(1))$，同一下界也适用于 $\log(q|r_m-\gamma|)$。尤其在 $N=\lfloor3m/2\rfloor$ 仍指数发散。对所有 $N\le\lfloor3m/2+(\kappa-\epsilon)m/\log m\rfloor$，固定 $\epsilon>0$，结论一致为发散。证明时 $N\ge j$ 用 $j!$ 和窗口上端对 $D$ 的界，$N<j$ 且 $N/j\to1$ 用二项式损失 $o(m)$ 和 $N!\le j!$，其余子列由 38X 或伴随矩阵界处理。$\kappa$ 是本估计可达的常数，未证明为实际最佳边界。

**BASE 量词。** 35B+ 第二步的非零性指观测多项式在 $\mathbb F_\ell[S]$ 非零，不保证每个 S 的值非零。逐个固定 $0<h<k\le H<\ell$，可行起点为该非零多项式的根，在一个长度 $\ell$ 的块中至多 $O(k)$ 个，故合计 $\sum_{k\le H}\sum_{h<k}O(k)=O(H^3)$，仍需另计长间隔和被删的点。这是 BASE 所指出的计数环节。A 组复审支持 M1 比例，第一阶段 $n=h=0$ 的多项式级余项没有最小化积分。

## L 审查的适用范围与补证

M3 单独断言 C 高度的条件是原双方向核且 $H/s$ 固定为正。不能只由全向量上界推断 C。具体地，令 $I=-B-\gamma A$。M3 的区域下界和角平均上界给
$$\frac{|\delta A|+J}{eI}\ll \exp(O(s))\frac{(2s-H)!}{(2s)!}\le \exp(O(s))s^{-H}=o(1).$$
这里 $H\le s/2$，$0<J\le e$。所以 $C=eI(1+o(1))$，不可能同阶相消。对 $H=o(s)$ 不据此推出该结论。M3 的本原积分估计用 M1 的统一半圆盘下界及 $J\le e$ 得 $\log J=O(s)$。对 T 核则只用最大高度与三行行列式，完全不要求 C 有相同的单坐标下界。

## 38Y 的整数边界与第二项（主控补推，Z1 已复核，第三项见正文）

令 $j_m$ 为满足
$$16^j(2j)!\,4^{2m}\le(3m)!\,27^{2m}$$
的最大非负整数，令 $N_*(m)$ 为满足
$$N!\,L_{j_m+1}\le j_m!4^{j_m}$$
的最大非负整数（充分大 m）。两者均可用整数比较计算。38Y 给出，在 $N\ge j_m,\ N=O(m)$ 内，
$$\log(q|r_m-\gamma|)\ge\log(N_*!/N!)-O(\sqrt m).$$
因为 $j_m\sim3m/2$，括号 $1+16^{j_m}(2j_m)!|\xi_N-r_m|$ 至多 $\exp(O(\sqrt m))$，且 $j_m!\mid N!$。因此当 $(N_*-N)\log m/\sqrt m\to+\infty$ 时一致排除小形式。此计算界不含隐含常数的数值，不能据此直接判决单个有限指标。它不是实际成功与失败的分界。

写 $t=\log m$，$a,\kappa$ 同上。由最大性，两不等式取对数后误差都是 $O(\log m)$。用 Stirling 公式在 $3m$ 附近展开第一式，再在 $3m/2$ 附近展开第二式，结合 $\log L_{j+1}=j+o(j/\log j)$（[经典带余项素数定理](https://people.math.harvard.edu/~elkies/M229.18/pnt.pdf)），有
$$j_m=\tfrac32m-a m/t+a\log(12)m/t^2+o(m/t^2),$$
$$N_*=\tfrac32m+\kappa m/t+\nu m/t^2+o(m/t^2),$$
$$\nu=a\log12-(a+\kappa)\log(3/2)-a(\log4-1)=0.1216088791\ldots.$$
具体地，首式中令 $u=j_m-3m/2$，得到 $2am+2u(t+\log12)=O(m/t^2+\log m)$；次式为 $(N_*-j_m)(t+\log(3/2))=j_m(\log4-1)+o(m/t)$。两处偏移为 $O(m/t)$ 由阶乘单调性及相邻对数增量 $\asymp t$ 即得。因此即使取 $N=\lfloor3m/2+\kappa m/t\rfloor$，也有 $\log(q|r_m-\gamma|)\ge(\nu+o(1))m/t$。这是 38Y 成立时的推论。
