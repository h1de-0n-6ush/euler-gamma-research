# 40Q　单层清分母与有速率的单侧判据（主控独立稿，待异构审查）

依赖 [转移稿](transfer40.md) 的 W、[双方向证明](pair40.md) 的正性和相反符号。不用最小性。下文的 S 为 $\log m!$，$f=e\gamma+\delta$。始终分清两种方向：上侧检测为 01、02、12，转移列按 12、20、01 排列，故第二坐标取负。

## 降阶

取 $R^\circ=L_{2m}\widetilde R$，其他子式及误差同此缩放。它们的三组子式均整：每项至多含一次 B，原始 A、C 均被 $(m!)^2$ 整除，$L_{2m}B$ 也被它整除。此处有理缩放相对各本原子式未必是整数，但其大小是 $e^{O(m)}$，所以
$$0<\eta^\circ\le e^{-S+O(m)},\quad |E^\circ|+|H^\circ|\le e^{-S+O(m)},\quad \log R^\circ_{01}=2S+O(m).$$

设 $l=m+1$，用下列行变换替代逐项乘公分母：
$$U=\begin{pmatrix}m+2&-9ml&m+2\\0&l&0\\0&3l(l+1)&l(l+1)\end{pmatrix},\qquad V=UW.$$
$\det U=l^2(l+1)^2$，而 V 三行分别为
$$\begin{pmatrix}
918m^2+1372m+494&612m^2+762m+228&408m^2+408m+102\\
81m^2+120m+43&54m^2+67m+20&36m^2+36m+9\\
198m^2+288m+102&132m^2+162m+48&88m^2+88m+22
\end{pmatrix}.$$
于是每个转移列 X 满足 $U_m X_{m+1}=t_m V_m X_m$，其中 $t_m=L_{2m+2}/L_{2m}\le 2(2m+1)$，因为 $m+1\mid L_{2m}$，再加 2m+2 最多补一个因子 2。故系数阶为 $O(m^3)$。特别，
$$\{x:\exists b\ge1\text{ 整数},\max_{ij}\|b x R^\circ_{ij}\|_{\mathbb R/\mathbb Z}=o(m^{-3})\}=\mathbb Q+\mathbb Qe+\mathbb Q f.$$
必要性：最近整数列代入的整数残差是 $o(1)$，最终恒零；在一个充分大指标处以三列 $R^\circ,\Delta^\circ,Z^\circ$ 解出固定有理系数（三列组成带符号及缩放的可逆余子式矩阵）。U 可逆，故等式逐步传递。除以 01 的 R 分量取极限即可。充分性：清分母后以 $\Delta^\circ,Z^\circ$ 替代 $eR^\circ,-fR^\circ$，误差按上式阶乘衰减。

## 定量定理

固定 $a>0,\ d>3+5a$，则 γ 无理当且仅当无穷多个 m 存在某个上侧检测方向和整数 u,k 满足
$$1\le k\le K_m=\lfloor m^d\rfloor,\qquad 0\le u-k R^\circ_{ij}\delta\le m^{-a}.$$
特别可取 $d=4,a=1/6$。充分性由 $0<k\eta^\circ+u-kR^\circ\delta=k\Delta^\circ\gamma+kZ^\circ+u\to0$。

必要性反设只有有限次命中。每个充分大 m 及每个方向令 $x=R^\circ_{ij}\delta$，取 K 阶 Farey 左右邻 $p/b<x<q/c$，整数部分平移。若是节点，已经命中。由 $q-cx>m^{-a}$ 及 $b(q-cx)+c(bx-p)=1$ 得
$$b<m^a,\qquad c>K_m-b,\qquad 0<x-p/b<1/(bc)\le 2/(bK_m).$$
这些 b **无需固定**。将三个左邻按转移方向带符号组成有理列 Y。考虑
$$D_m=U_m Y_{m+1}-t_m V_m Y_m.$$
乘以两个相邻指标共六个分母的积得整数列。以真列 $\delta R^\circ$ 相减，每项自身的分母从误差界中约去，仅剩至多五个分母，故该整数列为 $O(m^{3+5a-d})=o(1)$。于是 Y 最终精确满足同一递推。解基与极限同前，得固定整数 $b_0>0,u_0,v,w$ 满足
$$b_0\delta=u_0+ve-wf.$$
从而 $b_0 R^\circ\delta-(u_0R^\circ+v\Delta^\circ+w Z^\circ)=(w\gamma-v)E^\circ-w\eta^\circ$。若 γ 无理且 $w\gamma=v$，则 $w=v=0$，固定 $k=b_0$ 等号命中。否则取 01 或 02 使第一项为负，由 $\eta/|E|\to0$ 得固定 k 的上侧误差最终在 $(0,m^{-a}]$，矛盾。

同一论证以固定正下界替代 $m^{-a}$ 即给 $K_m=\lceil m^3\log(m+2)\rceil$ 的趋零版本。使用的是不同整数倍，未断言本原序列有同样的多项式上限。若目标取有理数 1/2，非零整数形式不能趋零；替换成平方根或立方根时原始矩恒等式不自动保留。此等价没有独立证明无穷多命中。

[check40.py](check40.py) 对 U,V 作整多项式断言，以实际三行验证递推，用 39 轮 δ 区间和 Farey 右邻验证 $m=3,\ldots,30$，28 个指标均有命中。有限证据而已。
