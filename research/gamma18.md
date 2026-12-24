> 中文 | [English](en/gamma18.md)

# 第十八轮　高次对称幂 Dwork 轨道、多素数 Gevrey-1 反例、Stokes 中心化子盲视性与 \((\gamma,\delta)\) 联立测度

**本轮没有证明欧拉–马歇罗尼常数 \(\gamma\) 无理或超越。** 以下“证明”指在正文假设下给出的数学推导，尚未经同行评审或 Lean 形式化验证。按照本轮更新的研究优先级，研究目标由单纯无理性（\(d=1\)）正式拓展至**超越性**（控制任意次数对称幂 \(\operatorname{Sym}^d\) 与周期挠子 Zariski 闭包维数），并将算术张量几何向不规则奇点推广、欧拉指数动机、Gevrey-1 算术关系提升、Stokes 数据算术性质及排除 \(1/2\) 对照列为核心主线。

## 1　本轮核心成果总览

| 专题 | 本轮结果 | 边界与未决缺口 |
|---|---|---|
| [18A　高次对称幂 Dwork 轨道与 Smith 不变量](tensor18.md) | 将 [06A](local06.md)/[06C](tensor06.md) 从 \(d=1\) 推广至任意次数 \(d\ge 1\) 的 \(\operatorname{Sym}^d(H_{\mathrm{dR}}^\vee)\)：证明若 \(P(\gamma)=0\) 则实端降秩 \(\le d\)（\(P^k\) 余秩 \(\ge k\)），而在一切 \(c_p\ne 0\) 且 \(p>\max(d,|a_r|)\) 的素数（含 Wilson 素数）处 \(p\) 进满秩 \(d+1\)，并建立原整基下全部 Smith 不变量的精确组合公式 \(s_{t-1}=M_t-M_{t-1}\)；证明 \(2X-1\) 在全部素数 \(p\ge 2\) 无例外满秩 | 推出 \(\gamma\) 超越仍须把实端与 \(p\) 进轨道绑定为同一全局有理算子轨道的跨地方比较同构（条件命题 18A.3） |
| [18B　多素数与全局阿代尔 Gevrey-1 关系提升](gevrey18.md) | 将 [06B](stokes06.md) 单素数核推广至任意有限素数集 \(S\)，以局部到全局法证得 \(a_n^{(S)},z_n^{(S)}\in\mathbb Z\)、\(\mathcal S_\infty(Z_S)=0\) 与同步 \(\mathcal S_q(Z_S)=M\ne 0\)（\(\forall q\in S\)）；进一步构造**不含任何无理数的单一纯整数序列** \(k_n^{(S)}\in\mathbb Z\) 在同一统一矩阵公式下对任意正有理数 \(a/b\) 与不可约根式 \(D^{1/d}\) 在所有 \(q\in S\) 同步复现 \(\operatorname{Sym}^d\) 秩差；证明有理核模 \((1-\partial_t)\mathcal R_+^0\) 的唯一标准约化并定位汇合障碍 | \(h_S\) 在 \(S\to\mathbb P\) 时收敛半径坍缩至 \(0\)；是否存在非恰当的正收敛半径全局整系数 \(G\)-函数满足实端零、无穷多素数 \(p\) 进非零仍完全开放 |
| [18C　精确 Stokes–中心连接矩阵与 \(1/2\) 对照排除](stokes18.md) | 求出三维 \(E\)-函数系统 \((1,e^{-z},\operatorname{Ein}(z))\) 的精确矩阵 \(M_0,\widehat M_\infty,\operatorname{St}_\pi,C_{0\to\infty}(\gamma)\)，证得拓扑相容恒等式 \(\widehat M_\infty\operatorname{St}_\pi=C_{0\to\infty}(\gamma)M_0C_{0\to\infty}(\gamma)^{-1}\) 及**中心化子 \(\gamma\)-盲视定理**；厘清三个系统的局部/全局微分 Galois 群；体检排除 \(1/2\) 对照的三类判据，**更正“\(e^{\delta s}\) 平移 Borel 极点”的错误表述**为 Stirling 指数型 \(-1+\delta\) | 三个规范化系统的纯 Stokes 数据不携带 \(\gamma\)；快速衰减与 Stirling 指数型不限制真值 \(\gamma\) 的算术性，Dwork 满秩仍缺跨地方绑定 |
| [18D　欧拉指数动机 Galois 群与 \((\gamma,\delta)\) 联立测度](tannaka18.md) | 给出 \(E_\gamma\) 的 Tannakian 群 \(\mathbb G_m\ltimes\mathbb G_a\) 精确群律 \((ts,v+us)\)、对偶 \(\operatorname{Sym}^d\) 表示与周期挠子泛性等价；构造 \((1,e^{-z},\operatorname{Ein}(z))\) 的显式移位 Legendre 正号超指数线性型（渐近常数 \(\frac{\sqrt\pi e^{-1/2}}{2n^{3/2}4^n n!}\)）并精确计算 \(n\le 7\) 的 Type-I Hermite–Padé（相邻 \(3\times 3\) 行列式均非零）；由定量 Siegel–Shidlovskii 推出**无条件有效联立逼近测度** \(\max(|\gamma-p/q|,|\delta-r/q|)\ge c_\varepsilon' q^{-3-\varepsilon}\) | 联立测度受限于 \(\operatorname{Ein}(1)=\gamma+\delta e^{-1}\) 中的 \(e^{-1}\) 权重，不能推出 \(|u_0+u_1\gamma+u_2\delta|\) 下界或单独分离 \(\gamma\)；指数周期关系提升仍开放 |
| [18E　复核分歧与修正记录](audit18.md) | 独立复核 12 个并行 Kimi K3.1 Pro 会话（8 组研究 A–H + 4 组独立对抗审查 I–L，12/12 完成），纠正 C 组五处漏洞、G 组三处缺陷、E 组整函数单值与 Galois 群维数错误、B 组表示群律与对偶列作用错误、H 组边界项失效与联立测度误判，并吸纳 I–L 全部有效意见 | 全部结论为研究草稿，尚未经同行评审或 Lean 形式化验证 |

## 2　本轮进展的战略意义

本轮在“为什么几何路线指向超越性，以及当前缺口究竟在哪里”这一根本问题上给出了空前清晰的刻画：

* **为什么升级到超越性：** [18A](tensor18.md) 与 [18D](tannaka18.md) 表明，Dwork 对称幂轨道与指数动机周期挠子天然同时作用于**全部次数 \(d\ge 1\)**；在每个好素数（乃至 Wilson 素数）上，\(p\) 进满秩和精确 Smith 指数并非仅针对 \(d=1\) 成立，而是对任意次数不可约整多项式一致成立。
* **划清有限素数与全局阿代尔的红线：** [18B](gevrey18.md) 用单一纯整数序列对任意有限素数集 \(S\) 与任意不可约根式 \(D^{1/d}\)（含 \(1/2,\sqrt2,2^{1/3}\)）完整复现了 \(\operatorname{Sym}^d\) 秩差，彻底封死了“只依赖有限个素数处整数收敛与满秩即可推出超越性/无理性”的全部企图；真正的比较定理必须动用全局正收敛半径、整函数阶或真正跨地方的动机比较对象。
* **锁定真正的算术载体与基准测度：** [18C](stokes18.md) 通过精确中心化子定理证明纯 Stokes 乘子对 \(\gamma\) 盲视，将研究焦点精准锁定在正则端 \(z=0\) 到不规则端 \(z=\infty\) 的**中心连接矩阵 \(C_{0\to\infty}(\gamma)\)**；[18D](tannaka18.md) 则给出 \((\gamma,\delta)\) 的无条件有效联立有理逼近下界 \(q^{-3-\varepsilon}\)（条件 \(\mu\le 3\)），并标明打破 \((\gamma,\delta)\) 对称性所需的确切障碍。

## 3　第十九轮建议方向

1. **全局正收敛半径整系数 \(G\)-函数的 Gevrey-1 检验（18B 核心开放问题）：** 系统研究非恰当的全局 \(G\)-函数 Borel 核 \(B(t)\in\mathbb Z[[t]]\)（如代数函数或 Picard–Fuchs 周期）在 \(\int_0^\infty e^{-t}B(t)\,dt=0\) 时的 \(p\) 进赋值行为，寻找能否排除无穷多素数处非零和的阿代尔判据，或构造出首个全局正半径反例。
2. **指数动机中心连接矩阵与过收敛 \(F\)-等晶（overconvergent \(F\)-isocrystal）的跨地方比较：** 聚焦 [18C](stokes18.md) 锁定的中心连接矩阵 \(C_{0\to\infty}(\gamma)\) 与 [18A](tensor18.md) 的 Dwork Frobenius \(F_p\)，考察在 Crew / Kedlaya / Fresán–Jossen 框架下，能否将 \(\gamma\) 的快速衰减边界条件与过收敛 \(p\) 进 Frobenius 的斜率滤链纳入同一局部–全局高度或 Bost–Charles 型不等式。
3. **联立 \((1,e^{-z},\operatorname{Ein}(z))\) 与关联 \(E\)/\(G\)-函数的有效高次逼近：** 将 [18D](tannaka18.md) 的显式 Type-I Hermite–Padé 扩展到张量幂与高阶系统（如加入 \(e^{-2z}\) 或多对数/汇合项），检验能否显式优化 \((\gamma,\delta)\) 的有效联立测度常数并追踪 \(e^{-1}\) 的消除边界。

复算方法见[指南](../REPRODUCING.md)（`python replay.py irregular`），Open Math OS 并行分工与全部 12 组审查记录见[研究过程](../RESEARCH_LOG.md)。
