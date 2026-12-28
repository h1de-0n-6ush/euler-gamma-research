# 40D/E　主控证明稿五：变形商与两种受限辅助分数（内部审查修订版）

由 [39M4](m4_39.md)，Smith 因子 $s_1\mid s_2$ 给
$$\mathcal T_M\simeq(\mathbb Z/s_1)^3\oplus\mathbb Z/s_2.$$
因为 Smith 基下第 ij 项可独立改变 $s_i\mathbb Z+s_j\mathbb Z$。类的局部阶指数为 $\max_{ij}(\min(v_p(s_i),v_p(s_j))-v_p(N'_{ij}))_+$，这是各模数连接映射的最大像指数（此处指数指群的 exponent 的 p 赋值，不指基数），逐项取模 $p^{\min(v_p(s_i),v_p(s_j))}$ 即可检测。实际两参数积分变形若在 $p\nmid D$ 且 $p\mid R,p\nmid\Delta$，则至少一个偏方向非平凡，由 39J 一阶必要条件，否则 $p\mid\gcd(R,\Delta)$。未证明有理性迫使提升。

对一段连续指标，以帽子递推的整数带状矩阵 P 作两项复形。模 g 的核、余核由 Smith 因子给出，极大子式之一为首项系数之积（取左端方阵），故扭结阶整除此积。首项均非零时，固定长度给多项式界。原点取整异常迫使 N 属于整数核，但帽子 R、Δ、Z 自身已经在核中，未产生额外约束。乘 $z\zeta(1+z)$ 只在一阶加入整剪切的路线仍由 39M4 排除。没有直接应用阿贝尔簇比较。

**方案一（分母预置）。** 取 $g\mid R$，以 $g\delta$ 的上方 Farey 邻居 $u/k$，置 $d=gk$，要求 $(u,g)=1$。则 $g\mid G$，$u-d\delta=u-kg\delta$。若 $\log g=\alpha S$，取 $\log k\sim(3/2-\alpha)S$，线性误差需至多 $e^{-3S/2+o(S)}$ 才能进入目标二次区间。相对通常 $1/k$ 多出 $e^{-\alpha S}$ 的精度要求，未保证命中。

**方案二（剩余类预置）。** 取 $g\mid\Delta,(g,R)=1$，解 $tR\equiv-Z\pmod g$。对 $(\delta-t)/g$ 取上方邻居 $w/d$，令 $u=gw+td$，要求 $(d,g)=1$。则 $(u,d)=1,g\mid G$，且 $u-d\delta=g(w-d(\delta-t)/g)$。当 $\log d\sim1.5S$ 时原线性误差要求变为 $e^{-1.5S+o(S)}/g$。两方案均不使用 γ 数字，均未解决大因子和超额精度同步出现。对 Euler 指标 $2m$，若要本原形式有界，由 38Z 必有 $\log q\le4\sqrt{2m}+O(1)$ 且 $d/\gcd(d,R)\mid q$，另需 $\Delta/\gcd(\Delta,(dZ+uR)/\gcd(d,R))\mid q$，两商乘积即 q。尚未排除该例外。

取 $PMQ=\operatorname{diag}(s_1,s_2)$，则 $N'=PNQ$。平凡变形在模任意整数的核到余核上诱导零映射，故像的指数整除变形类的阶。反过来，选取得到最大局部阶的 ij，模 $p^{\min(v_p(s_i),v_p(s_j))}$，第 j 个基向量在核内，其像第 i 分量保留全部所需阶。最大局部阶为零时无需检测。
