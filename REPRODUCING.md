> 中文 | [English](REPRODUCING_EN.md)

# 复算指南

[第42轮](research/gamma42.md) — 运行 `python research/check42.py`，使用 SymPy 并启用断言。对照[验算快照](research/check42.txt)。

[第41轮](research/gamma41.md) — 运行 `python research/check41.py`，使用 SymPy 并启用断言。对照[完整输出](research/check41.txt)。

[第38轮](research/gamma38.md) · [English](research/en/gamma38.md) — 执行 `python research/check38.py`（Python 3.11+ 标准库）。288 组混合行列式、432 组单列整除及 15 个内容实例，均为有限证据。

归档时测试环境为 Windows、CPython 3.14.4、SymPy 1.14.0、mpmath 1.3.0 和 python-flint 0.9.0。建议新建虚拟环境，使用有对应 python-flint 安装包的 Python 版本。安装依赖后，验证不需要网络、平台账号或 API 密钥。

```sh
python -m pip install -r requirements.txt
python replay.py
```

脚本把研究目录复制到临时目录中运行，在第一个失败处退出。程序使用 assert，请勿启用 Python 优化选项。可只重放部分检查。

| 命令 | 主要范围 | 入口数 |
|---|---|---:|
| `python replay.py early` | 递推、Smith 约分、局部常数、插值与幂和 | 8 |
| `python replay.py tables` | 第十轮对数表、证书和格变换 | 6 |
| `python replay.py bounds` | 第十一轮共同表、界和有限分母 | 4 |
| `python replay.py signed` | 第十二轮差分、平移、精确分母、两路证书和固定对数 | 6 |
| `python replay.py jets` | 第十三轮局部反演、两种同时逼近、二进最优性与行列式 | 5 |
| `python replay.py rigidity` | 第十四轮最小分母、层间进位、固定核和整数形式 | 4 |
| `python replay.py grid` | 第十五轮连续平方节点微扰与预制二进字典降分母 | 2 |
| `python replay.py barriers` | 第十六轮正 Binet 核、循环移位漂移、势论极限与八次加速核 | 2 |
| `python replay.py confluent` | 第十七轮汇合超几何约分图谱、Sondow 精确对数分解、Arb 窗口证书与三维重置 | 2 |
| `python replay.py irregular` | 第十八轮 \(\operatorname{Sym}^d\) Dwork Smith 不变量、多素数纯整数反例、Stokes 恒等式与 Hermite–Padé | 2 |
| `python replay.py connection` | 第十九轮闭式 \(p\)-曲率、全局 \(R=1/2\) 全素数非 holonomic 反例与盲测六项定量恒等式 | 3 |
| `python replay.py bridges` | 第二十轮多类数 CM 恒等式、素数幂/非-Mahler/Gevrey-1/非整 \(q\)-Padé 与非分裂 Kummer 动机/\(C_{\mathcal P}=\log 2\) 反例 | 3 |
| `python replay.py lifting` | 第 21 至 35 轮关系提升、分支增长、相反绕行、双点 BVP、Stirling 阶乘塔、纯单项式 Shidlovskii/Casorati 行列式、素数区间、重叠尺度、散度证书、跨地方乘积公式与关系秩、双点联合 Padé、全素数基底数位同余及递推混合跨地方传递 | 15 |

## 如何核对结果

前十二轮的 24 个入口和第十三轮新增的 5 个入口均已通过，其中 run_checks.py 又调用多项子测试。signed 组中除了独立有理复核外，五个脚本的标准输出都与对应的同名 txt 按行比较。不同库版本可能影响区间的打印，若有差异应检查数值包含关系和版本。

* [correct12.py](research/correct12.py) 选取整数后再用内置常数交叉检查。gap 是未归一化的带符号误差取正值，error 除以绝对分母。
* [translate12.py](research/translate12.py) 验证各插值阶的矩，再记录整数化后前四阶误差。目标取 1/2。
* [support12.py](research/support12.py) 逐项分解整数，直接计算所有对数系数的最小公分母。
* [farey12.py](research/farey12.py) 产生区间和端点。[independent12.py](research/independent12.py) 读取保存的端点，以有理运算复核。
* [fixed12.py](research/fixed12.py) 检查局部线性同余、最简性和实端误差。

单独运行原始脚本时请切换到 research 目录。第十轮程序默认重放已存的变换矩阵，请勿将 generate 当作普通复核指令，它会重建并覆盖证书。旧的演示脚本中有浮点实验，只有正文明确给出的界和区间判定才用于严格结论。

通过测试表示指定有限样例通过，不能自动证明渐近陈述。早期附带的 Lean 片段未在本轮重放，不能据此将项目视为完整的形式证明。

第十三轮 jets 组逐行对照五份同名输出。joint13 与 raw13 先从未取整的有限对数表构造，再以去极点 zeta 级数验证。det13 只计算有理目标的一阶，不依赖其余阶的浮点近似。

第十四轮的四份标准输出也逐行比较。若只复核第十三、十四轮，可用 python replay.py jets rigidity。原 raw13 的默认起点保持不变，新增的可选参数允许用最小分母起点重放同一个实端算法。

* [minimal14.py](research/minimal14.py) 检验 1088 个二进阶数和精度组合、八个共同分母样本及两种目标的原始导数区间。
* [layers14.py](research/layers14.py) 从圆柱集求六组 Iwasawa 系数，复核前五阶进位、局部斜率与 120 个三行组合。
* [kernel14.py](research/kernel14.py) 验证多项式整除、有限处第 0 至 6 阶同余及等行数的实误差区间。旧表截断参数比新表少 1。
* [integer14.py](research/integer14.py) 先用精确分数检查插值与大素数分母，再用 Arb 检查有限误差符号。这里没有测试任意素数的无穷极限、回返引理或动机比较猜想。

第十五轮 `grid` 组的两份标准输出同样逐行比较，可用 `python replay.py grid` 单独复核。

* [grid15.py](research/grid15.py) 精确复算 $n\in\{6,9,12,16,21\}$ 的微扰最简分母与有限域尾和，对 $n\le96$ 的 18268 对上半区 $(n,p)$ 扫描原始点 $u=0$ 的实际抵消，并用 Arb 核对鞍点标准化误差。
* [dict15.py](research/dict15.py) 先独立构建二进对数差分字典，再纯有理转换 14F 的固定核，验证线性版本（至 $N=576$）与较长输入版本（至 $N=144$）的联合最简性、有限处第 0 至 5 阶同余及带符号误差。这里没有形式化验证 15B、15C 的渐近定理。

第十六轮 `barriers` 组的两份标准输出同样逐行比较，可用 `python replay.py barriers` 单独复核。

* [binet16.py](research/binet16.py) 验证无对数调和格秩、A 组 $P_M(z)=(1-Mz)^2$ 反例的 $\Theta(M^2)$ 增长、$j_0=N/2$ 单点 Christoffel 下界、15A 单点 $T_k(n)$ 峰前非零性、三次节点最简分母以及 $d=3,4$ 循环移位矩阵的精确 $1/(k(p-1))$ 漂移。
* [kernel16.py](research/kernel16.py) 以高精度 Arb 核对 Saff–Varga 极限 $r_*(1/2;\zeta_3)$ 与 $r_*(1/2;-1)$，以闭式 62 次 Jacobi 多项式否证 $0.2495$ 下界，并验证八次核对 $(V_2,V_3)$ 在 $N=72,144$ 的第 0 至 5 阶局部同余与 $N\le432$ 的等行数实端加速。这里没有形式化验证 16A、16B 的一般渐近定理。

第十七轮 `confluent` 组的两份标准输出同样逐行比较，可用 `python replay.py confluent` 单独复核。

* [confluent17.py](research/confluent17.py) 精确复算广义汇合超几何族 \(b=2,3,4\) 至 \(n=80\) 的整性、互素性、总约分因子 \(\phi_n\) 与 \(A_n\) 约分因子 \(g_A\)，检验 1,047 组 Lucas 同余，并核验三维非三角化矩阵在 \(p\in\{5,7,11,13\}\) 处每长 \(2p\) 区间至少增 1。
* [sondow17.py](research/sondow17.py) 以 40 位二重数值积分核对 Sondow 精确对数公式与 \(n=1\) 经典核的 \(+2\log2\) 项、8 个素数独立基与 12 个对角恒等式，并以 70 个子区间的 Arb 严格区间算术认证 \([0.008,0.015]\) 上一致满足 \(F_{\mathrm{red}}<0.999\)。这里没有形式化验证 17C、17D 的一般渐近与超越数定理。

第十八轮 `irregular` 组的两份标准输出同样逐行比较，可用 `python replay.py irregular` 单独复核（全仓共 41 个复算入口）。

* [tensor18.py](research/tensor18.py) 在原整基 \((X^m Y^{d-m})\) 中直接计算 \(2X-1\) 于全部 15 个素数（\(2\le p\le 47\)）及 5 个二次、三次整多项式在非 Wilson（\(w=1\)）与 Wilson（\(w=2\)）素数上的精确 \(p\) 进 Smith 不变量；符号核验三维 Stokes–单值–连接恒等式 \(\widehat M_\infty\operatorname{St}_\pi=C_{0\to\infty}(\gamma)M_0C_{0\to\infty}(\gamma)^{-1}\) 与中心化子不变性，并用 Arb 认证 \(\gamma-\frac12>0.07721566\)；核验移位 Legendre 正号线性型（至 \(n=16\)）及精确 Type-I Hermite–Padé（\(n=1,\ldots,7\)，相邻 \(3\times 3\) 行列式全部非零）。
* [gevrey18.py](research/gevrey18.py) 精确复算 \(S\in\{\{2,3\},\{3,5\},\{2,3,5\}\}\) 多素数核 \(Z_S(t)\) 的整性、裂项、30 位实端积分与同步估值下界（显式否证 \(v_q\ge\lceil n/2\rceil\)），验证单一纯整数序列 \(K_S(t)\) 对 \(r=1/2,\sqrt2,2^{1/3}\) 在 \(S=\{3,5\}\) 上的同步 \(q\)-进收敛、28 位直接实积分与 \(\operatorname{Sym}^d\) 秩差，并核对有理函数模 \((1-\partial_t)g\)（\(g(0)=0\)）的精确约化及极点赋值边界。这里没有形式化验证 18A–18D 的一般渐近、动机与超越数定理。

第十九轮 `connection` 组的三份标准输出同样逐行比较，可用 `python replay.py connection` 单独复核（全仓共 44 个复算入口）。

* [connection19.py](research/connection19.py) 符号核验常规范共轭 \(T_c A_0 T_c^{-1}=A_c\)、\(p\in\{2,3,5,7,11,13\}\) 精确闭式 \(p\)-曲率与特征多项式 \(\lambda^2(\lambda-1)\)、全部 25 个素数 \(p\le 97\) 上的 Kurepa \(1-2\delta_p\bmod p\) 扫描（零点为 \(\{3,7,17\}\)）、跳出加法框架的秩-3 有理对照 \(B(z)\)、公共标量 ODE 与递推、Bost 商方程 \(D^p=1\ne 0\) 失效及 Dwork 极限幂等元。
* [global19.py](research/global19.py) 验证精确 \(e^t\)-缺陷分解（恰当、有理 \(B_{1/2}\)、代数 \(1/\sqrt{1+4t}\)）、\(B_{1/2}\) 模 8 证书（\(\delta_2\equiv 4\pmod 8\)）、Fredholm 矩递推（\(m\le 8\)，45 位精度）、7 维 \(E\)-函数恒等式（48 位精度）、Arb 严格认证 \(\delta<3/5\implies\mu_1/\mu_2<2\)，以及 \(N=100\) 阶零积分与目标 \(1/2\) 全素数单位非 holonomic 构造（覆盖全部 25 个素数 \(p\le 97\) 与 74 对合数周期对角化）。
* [blind19.py](research/blind19.py) 独立核验严格盲测 10 条路线的全部六组定量恒等式：无数值正核矩与 \(N=1,\dots,6\) 的 Laguerre–Hankel–Schur 收敛残差、奇 \(\zeta\) 指数周期 \(T\)（45 位）、CM 点 Kronecker 恒等式 \(G^4X^4=4\pi^3e^\gamma\)（50 位相对误差 \(0.0\)）、Dwork 一阶喷流 \(Q(a)=1-\frac a2\Gamma(a+1)\) 与 \(p=2\) 缩放、Barnes 混合喷流 \(J_1,\dots,J_5\) 退化与 \(J_{x+1}<0\)、以及 \(q\)-Gamma 中点展开 \(D(e^{-\varepsilon})\) 的符号系数与 Clausen–Lambert 50 位双认证。这里没有形式化验证 19A–19C 的一般渐近、动机与超越数定理。

第二十轮 `bridges` 组的三份标准输出同样逐行比较，可用 `python replay.py bridges` 单独复核（截至第二十轮共 **47** 个复算入口）。

* [cm20.py](research/cm20.py) 以 42 位精度独立核验全部 9 个 \(h=1\) 与 3 个 \(h=2\)（\(D\in\{-15,-20,-24\}\)）负基本判别式的普适 CM 主恒等式、Dedekind \(\zeta\) 正则化、81 对 \(\gamma\)-抵消及四目标形变。
* [mahler20.py](research/mahler20.py) 核验除数递推、素数幂扭曲 \(\mathcal E_{p^a}S\) 与 \(\mathcal E_6S\)（40 位）、符号行列式 \(\det A=\det\widetilde A=(1-1/k)^M\)、单位根两项径向奇点与万有覆盖 \(D(e^{-x})\) 奇偶抵消、精确闭式 \(c_{2k}/d_{2k}\) 与 \(k=7\) 定号变号及 Borel 比值、四目标 \(q\)-中点对照、以及 \(p\in\{3/2,4/3,5/4\}\) 的 little-\(q\)-Legendre 不可约分母 \(d^{(3n^2-n)/2}\)。
* [bridge20.py](research/bridge20.py) 42 位验证三代数对照非分裂 \(\mathbb Q(z)\)-动机（含 \(a=\frac12,\mu=4\) 实现 \(1/2\) 与 \(a=1\) 分裂检验）、\(\psi_p^3=\psi_p^2\ne 0\) 符号验证与零 Arakelov 次数正定阵 \(\det H_r=1\)、三类代数/Picard–Fuchs 核模 \(p<200\) 零点与精确 Laplace 积分、主定理 20D.2 符号递推、以及 \(R\ge 1\) 非 holonomic \(C_{\mathcal P}=\log 2\) 边界反例（至 \(n=60\)）。这里没有形式化验证 20A–20D 的一般超越数、ACK 正则性与动机定理。

第 21 轮新增 `python replay.py lifting`，逐行核对 [lift21.txt](research/lift21.txt)。截至该轮共 48 项。

第 22 轮将 [lift22.py](research/lift22.py) 加入 `python replay.py lifting`，逐行比对 [lift22.txt](research/lift22.txt)。截至该轮共 49 项。

第 23 轮将 [check23.py](research/check23.py) 加入 `python replay.py lifting`，逐行比对 [check23.txt](research/check23.txt)。截至该轮共 50 项。

第 24 轮将 [check24.py](research/check24.py) 加入 `python replay.py lifting`，逐行比对 [check24.txt](research/check24.txt)。截至该轮共 51 项。

第 25 轮将 [check25.py](research/check25.py) 加入 `python replay.py lifting`，逐行比对 [check25.txt](research/check25.txt)（核验第 24 轮两处勘误修复、广义双点 BVP 约化与单值、`24B` 尾项估值、耦合 $(F_1,F_2)$ 系统与 BCY 多项式分母界、Shidlovskii 行列式非退化、$p\le500$ 模 $p^2$ 非消失、25E 不规则系统与规范变换、$E/D$ 混合鞍点障碍、双原点 Padé 族及 $\mathcal B(Y_1^2)$ 对数次数拦截）。截至第 25 轮共 52 项。

第 26 轮将 [check26.py](research/check26.py) 加入 `python replay.py lifting`，逐行比对 [check26.txt](research/check26.txt)（核验 26A 秩-2 $L_{\mathrm{mix}}$ 与精确 3/2/4/5 阶算子及 4×4 行列式、证伪 `26A` 原稿 $n=4,6$ 整除步骤并验证 $G_c$ 精确 Borel 不规则 ODE、26B 任意阶 Stirling 塔 ODE/Borel 变换与 $F_3$ 的 $\operatorname{Li}_2(-s)$ 纠偏、42 位 $e\Gamma(-u,1)$ 恒等式、Kolchin–Ostrowski 下三角变换、Kummer 多项式分母界、纯单项式 Shidlovskii 行列式 $M=3\ (n\le5)$ 与 $M=4\ (n\le3)$、精确矩阵高度 $H(\operatorname{Sym}^dD_m)=d$、$p\le300$ 的 $U_p(1),V_{p,2}$ 非消失，以及 26D-1 digamma Borel/Binet 与 26D-4 Morita $\gamma_5\equiv20\pmod{25}$ 及 CRT 算例 $A=65,30095$（3 处仅为 Wilson 数据，见第 27 轮））。全仓共 **53** 项。

第 27 轮新增 [check27.py](research/check27.py)，全仓共 54 项。运行 `python replay.py lifting` — [check27.txt](research/check27.txt)

第 27 轮另核对三个素数上的两层分母约化、深度至 9 的有理核恒等式，并将三组 Binet 数值积分与有限有理和对照。渐近结论依赖正文证明。

第 28 轮新增 [check28.py](research/check28.py) → [check28.txt](research/check28.txt)，归入 lifting 组。全仓共 55 项，包括清分母同余的精确检查及实端有限计算。渐近结论依赖正文证明。

第 29 轮新增 [check29.py](research/check29.py) → [check29.txt](research/check29.txt)，归入 lifting 组。全仓共 **56** 项，涵盖重叠尺度偶极与缩放反例、$C_3^{(3)}=163/180$ 与全维下界及双零点/双胞胎碰撞、$\Phi_r>\Phi_{r+1}$ 有限底（$3\le r\le14$）与修正三底数级联、19 素数二维 Gauss 模格与 $M-1$ 边界、$T=8/3$ 反例、3 阶算子 $\mathcal A_r$、Dirichlet 因子分解与 $e^{e^z}/\sin z$ 符号 ADE、以及 Bernstein 定号地板与 Beurling 介值对照。渐近结论依赖正文证明。

第 30 轮新增 [check30.py](research/check30.py) → [check30.txt](research/check30.txt)，归入 `lifting` 组。全仓共 **57** 项，涵盖第 29 轮三处勘误复算、本原形式 $\mathcal L$ 缩放不变性与余体积及 $T_h$ 精确三项渐近、跨底数 Binet $r=1,2$ 自素数赋值与余子式高度、Mellin–Gamma 字典/$(t-1)^m$/$L_n^2$/Van Assche–Wolfs 非单一 Mellin 反例与顶带不变量、Aptekarev 22 项符号散度证书与二重积分 $I_n$ 及无条件 $G_n^{(2)}/G_n^{(3,\mathrm{pair})}\mid D_{n+2}$ 与 `GAP L`/Hessami–Pilehrood 局部反例、任意阶 Stirling 塔定理 30E-I（正积分与 $L_N^m$ 清分母）及定理 30E-II（精确纯单项式 Casorati 行列式与 Vandermonde 整除）、固定 $r$ 符号 Lagrange/Green 恒等式、$G(p)=-1/2$ 与奇次幂渐近、以及二进 Bertrand 素数与 Delannoy–Legendre 矩求值。渐近结论依赖正文证明。

第 31 轮 [check31.py](research/check31.py) → [check31.txt](research/check31.txt) (`python replay.py lifting`). 全仓 58 项，仅作有限核验。

第 32 轮新增 [check32.py](research/check32.py) → [check32.txt](research/check32.txt)，归入 `lifting` 组。全仓共 **59** 项，涵盖 32A 平衡（$v\le 10$，含正积分引理 32A.2 35 位核验与 $(v!)^2$ 整除）/非平衡（$u+v=10$）/四目标对照/$r=19/12$ 变号、32B 辅助阵可达族与 Smith 饱和、32C 多点恒等式与 $p$-进不交、32D 模零点与超线性 $N=\lfloor n^{5/4}\rfloor$、32E 全部素数 $2\le p\le n\le 120$ 普适基底数位同余与充要判据（含必要性反例与等号见证），以及 32F 核检验。渐近结论依赖正文证明。

第 33 轮新增 [check33.py](research/check33.py) → [check33.txt](research/check33.txt)，归入 `lifting` 组。全仓共 **60** 项，涵盖 33A 有限整数和/全素数 $(n!)^2\mathbb Z_p$ 桥接/归一化数位律与 $(3,4)$ 反例、33D 全指标对 $(n!)^2\mid g_{n,m}$/周期 4 奇偶律 $R_n\equiv\binom{n+1}{2}\pmod 2$/精确素数律/Smith 不变量与非平衡 32A 本原检验、33B 消去恒等式/$3\times 3$ 行列式三连非零/Casorati–积分精确恒等式/二维正积分/账本与 $(4,0,2)$ 剩余整除反例及四目标对照、33C 全阶 $m=0..4$ 生成函数镜像/Double-$\Delta$/Triple-$\Delta=(-1)^{N(m+1)}$30E-I 核验，以及 33E 错排–Newton 与 55 位 Borel 求和。渐近结论依赖正文证明。

第 34 轮新增 [check34.py](research/check34.py) → [check34.txt](research/check34.txt)，归入 lifting 组。全仓 61 项通过。有限复算覆盖投影子式、相邻公因子、六数整除、留数、递推、可去极点与素数区间。

第 35 轮新增 [check35.py](research/check35.py) → [check35.txt](research/check35.txt)，归入 lifting 组。全仓 62 项，新增有限检查覆盖外积递推、局部内容、间距、非对称转移、新核和联合除子。
