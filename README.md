> 中文 | [English](README_EN.md)

# euler-gamma-research

[第42轮](research/gamma42.md) — 素数层倍增判据、精确局部阶梯及两个指定模的单芽分母障碍。γ 无理性仍未解决。

[第41轮](research/gamma41.md) — 单侧进位、稀疏采样与保余项对照。尚未证明单层叉积无穷多次非零。

## [第40轮](research/gamma40.md) · [前四十轮战略审计](research/audit40.md)

最小三阶递推不能分离余项。半阶阶乘上界对每个固定有理参数均成立。40Q 的单侧逼近尚未证明无穷多次命中。

[第39轮](research/gamma39.md) · [English](research/en/gamma39.md) — 单侧异常判据、本原方向成本、二阶相容性与 Euler 窗口。未证明无理性。

[第38轮](research/gamma38.md) · [English](research/en/gamma38.md) — 移位矩核改善三常数本原形式，混合行列式排除同步 Euler 消元，尚未证明无理性。

欧拉–马歇罗尼常数 $\gamma$ 的无理性与超越性研究笔记、代码和有限计算证书。

**本项目没有证明 $\gamma$ 无理或超越。** 研究的重点是哪些算术相容与几何比较条件能约束实端常数，以及哪些条件仍允许有理数或代数数对照。各篇为研究草稿，未经同行评审或完整形式化验证。

## 从这里开始

* [研究协作规则（38 条正式版）](COLLABORATION_RULES.md)（[English](COLLABORATION_RULES_EN.md)）明确长期目标、领导/执行模型分工（**禁止使用闭源模型作为子代理，只能使用 Open Math OS**）、动态推理强度、异步流转、五类成果分级与对照组验证规范。
* [第 37 轮](research/gamma37.md)（[English](research/en/gamma37.md)）证明消强迫组合最终为正，给出既约分母双边界、共同矩格和精确二进赋值律。
* [第 36 轮](research/gamma36.md)（[English](research/en/gamma36.md)）给出同步余项正积分，锁定唯一普通指标并排除预定阶乘窗口。
* [第 35 轮](research/gamma35.md)（[English](research/en/gamma35.md)）证明 Euler 内容与 Aptekarev 公共因子的有效均值界、非对称素数幂间距、改核插值例外集界及 Euler 指标隔离定理。
* [第 34 轮](research/gamma34.md)（[English](research/en/gamma34.md)）证明投影公因子临界上界、相邻 Euler 行公因子公式和倒 Gamma 插值本原余项的密度一指数下界。
* [第 33 轮](research/gamma33.md)（[English](research/en/gamma33.md)）转向递推混合线性形式与跨地方算术传递（全程严格仅用 Open Math OS 异构模型，无闭源子代理）：以双路初等证明证出全素数 Aptekarev–Euler 阶乘平方桥接 $q_nU_p-s_n\in(n!)^2\mathbb Z_p$ 及纯有限整数式 $s_n=\sum\binom nk^2(n+k)!T_{n-k}$，建立自包含二维正积分与归一化 $p$-进数位律（$p=3$ 精确 $v_3=2v_3(n!)$，配 $(3,4)$ 反例，`33A`）；证出消去 $e$ 恒等式、全局整数 $Z_{ij,N}$ 三连非零定理、由 Casorati–积分恒等式推出的三类相邻子式无条件精确渐近（$D_{n,n+1}\sim\frac{4}{\pi e^{3/4}}16^n(n!)^4$）、同号无抵消、三层高度–整除障碍账本（保证 33A+33D 除子最优 $N\approx n/2$ 处净余量 $+\frac32 n\log n+O(n)$）、$(4,0,2)$ 剩余整除反例与一般融合门槛 $\mu>2-\alpha$（`33B`）；证出全阶 Stirling 塔参数镜像与生成函数精确消去族 $L_n^{(m)}$（分母整除 $L_n^{\max(m-1,0)}$，$m=0,1$ 纯整数），并证明 $(m+2)$ 重 $\Delta^N$ 作用 $\mathscr A[r_0,\dots,r_{m+1}]$ 与 [30E-I](research/gamma30.md) 精确统一（含 $(-1)^{N(m+1)}$ 符号与纯整数 Double-$\Delta$，`33C`）；证出全指标对 $(n!)^2\mid g_{n,m}$、$3\mid n+1\Rightarrow 3(n!)^2\mid g$、周期 4 奇偶律 $R_n\equiv\binom{n+1}{2}\pmod 2$（一切偶 $n\ge 4$ 有 $2(n!)^2\mid g$，$n=0,2$ 为唯一偶数例外）及 Smith 规范型 Casorati 界与非平衡 32A 诊断（`33D`）；零历史干净室完成错排–Newton 级数精确 Borel 和与周期歧义反例（`33E`），并经 Open Math OS 多模型独立对抗审查闭环（`33R`）。
* [第 32 轮](research/gamma32.md)（[English](research/en/gamma32.md)）完成平衡双点联合 Hermite–Padé 构造的显式反对称 Lagrange 归约、上升阶乘正积分全阶定号引理（对全部 $v\ge 1$ 有 $(-1)^v R_{\infty,n}(1)>0$）、$(v!)^2$ 局部 $p$-进整除与实端发散障碍（`32A`，含 $r=19/12$ 变号反例修正）；建立 Stirling 塔任意秩 $c$ 整矩阵的无损有限精度秩不等式、Smith 规范型饱和精化与由 31D 辅助阵任意 $c$ 行构成的可达族（`32B`）；证出 $2e^2(F_r(2)-G_r(2))-(F_r(4)-G_r(4))=e^4(\gamma-r)$ 的逐点 $p$-进收敛域不交性（`32C`）；将 31V 本原分母障碍推广至超线性阶 $1\le\beta<4/3$ 及**无原像重数限制**的 $N(n)=o(n/\log n)$（`32D`）；并对 Aptekarev 序列证出**全素数 $p\ge 2$、全指标 $n\ge p$** 普适基底数位同余律 $p^a P_n\equiv 3H_k Q_{d_0}\pmod p$ 与精确充要判据 $v_p(g_n)=v_p(n!)-a\iff 3H_k Q_{d_0}\not\equiv 0\pmod p$（含全部 $n\ge 2$ 无例外二进精确公式，`32E`），经多模型跨平台独立对抗审查闭环（`32R`）。
* [第 31 轮](research/gamma31.md) 证明混合截断的二进与三进障碍，以及归一化后自然密度为一的既约分母下界，算出 Aptekarev 素数幂指标的底素数公因子赋值，并证明 Stirling 塔固定秩 $c$ 关系的 $(d-c)/d$ 加权界。
* [第 30 轮](research/gamma30.md)（[English](research/en/gamma30.md)）以三波架构推进本原丢番图形式、算术正交与跨地方全局比较，并完成前 30 轮全局依赖总审计：确立本原形式 $\mathcal L(T,A)=D|T-A\gamma|/\gcd(|B|,|A|)$ 的逐素数余体积与广义 Minkowski 坍塌（`30A`）及跨底数 Binet 自素数赋值下界（`30B`）；建立 Mellin–Gamma 的 Newton–Laguerre–尾和素数带字典、乘法嫁接/$K$ 阶零点/顶带不变量精度障碍与 Van Assche–Wolfs 双结构辨析（`30C`, `30W2-2`）；以显式符号散度证书与二重积分 $I_n$ **无条件封闭** Aptekarev 第三解整性条件 `[R]` 并证出无条件三连 $\gcd$ 整除定理（`30D`, `30W2-2`）；对**任意阶 Stirling 塔 $(1,G_0,\dots,G_m)$** 证出完全初等的 Type-I 点态（正立方体积分，$\le\frac{1}{m+2}$）与 Type-II 有理超平面（步进多重 Laguerre + 精确纯单项式 Casorati 行列式，$\le\frac{m+1}{m+2}$）跨地方乘积公式定理（`30E`, `30W2-1`）；将固定有理 $r$ 混合交点阈值收紧至精确 $2+\varepsilon$ 并订正 `29F` 指数（`30F`）；证得 $G(p)=-1/2$ 与奇次幂渐近（`30G`）及干净室 Delannoy–Legendre 矩不可孤立障碍（`30H-2`）；并完成两路异构对抗审查与 30 轮全局依赖账本（`30I`）。
* [第 29 轮](research/gamma29.md)（[English](research/en/gamma29.md)）推进非几何重叠尺度、素数区间消元、多底数级联、整数格同余、特定混合交点 $F_r(1)=r+\delta$ 与非线性全局刚性：构造次线性 $\log q=o(M)$ 族并证出带高度控制的有效尺度下界 $\Omega(N)$，无条件证得 $C_3^{(3)}=163/180$ 与全维下界 $C_k^{(3)}>0.900066$（含双胞胎碰撞反例），证得双底数精准限值 $1/p$、修正三底数上界 $1/\min(q,p^2,pr)$ 及级联 $\inf\limsup=0$，给出 $E$-测度与 Van Assche–Wolfs 逼近不相交及三性质共存反例，通过 Bernoulli–Dirichlet 因子分解证得 $\{G(p^{2j}z)\}_{j\in\mathbb Z}$ 在 $\mathbb C(z)$ 上代数无关（配 $e^{e^z}/\sin z$ 双指数留数 ADE 反例），并在零历史干净室中证出 Beurling 公理盲视障碍与定号地板，同时按 `29H` 三模型对抗审查修补 [26B.1](research/gamma26.md) 估值底数笔误。
* [第 28 轮](research/gamma28.md) 对固定奇素数底和任意变深度证明 $\log q_{h,d}\sim p^{h+d}$。底数 3 的相邻两个一阶逼近在次指数权重、最高层与目标系数均非零时，对数分母最优主项为 $11M/12$。
* [第 27 轮](research/gamma27.md) 比较同一单位乘积的实端与有限处极限，检验 ζ 插值的约束力，订正素数 3 的例外并区分符号约定。
* [第 26 轮](research/gamma26.md)（[English](research/en/gamma26.md)）拦截原稿逆向整除漏洞并证得对 Euler 尾项的**无条件永非混合定理**与 Fischler–Rivoal 猜想 2 $\equiv$ 缺失引理 X 精确 Borel 字典（配精确 3/2/4/5 阶算子），将 25C 深化为任意阶无符号 Stirling 阶乘塔 $(G_0,\dots,G_m)$ 的 Kolchin–Ostrowski 代数无关、自包含定量 $p$-进非消失、**零根纯单项式 Shidlovskii 行列式**及多项式级有效 BCY 常数 $n_0\le 2dM+4M^2$（同时证明 $e\Gamma(-u,1)$ 与 Morita $\Gamma_p$ 桥接障碍），完成第 20–25 轮六大支柱综合审计，并由 4 组零历史干净室证出 digamma Borel 零模盲视、抽象差分域刚性及 Morita $\gamma_5\equiv20\pmod{25}$ 的 CRT 阴影障碍。
* [第 25 轮](research/gamma25.md)（[English](research/en/gamma25.md)）修复第 24 轮两处公式勘误并确认主定理无损，建立广义双点对数边值分类与绕行支指数爆发，给出 $(F_1,F_2)$ 代数无关的纯代数自包含证明及 $(U_p(1),V_p(1))$ 定量 $p$-进非消失下界（$S_p(B_r)\ne a$ 密度 $\ge1/3$），以 $t=0$ 交点重证 Fischler–Rivoal 定理 2（$\mathbf E\cap\mathbf D=\overline{\mathbb Q}\Rightarrow\gamma\notin\overline{\mathbb Q}$）并证出混合 Padé 双尺度鞍点分离障碍。
* [第 24 轮](research/gamma24.md) 用相反绕行编码欧拉常数，分类对数核的局部共同值，确定反向提升的逻辑强度（第 25 轮已勘误 $8\pi i$ 与 $-m\lambda$）。
* [第 23 轮](research/gamma23.md) 从 2004 年的辅助线性形式引理推出定量下界，给出反向提升的有限分支判据。
* [第 22 轮](research/gamma22.md) 证明从有限处到实端的多项式关系提升，以及多点 Euler 阶乘级数的加权非消失。反向仍开放。
* [第 21 轮](research/gamma21.md) 将全素数缺陷消失化为带初值的有理微分系统，证明加权留数全零的有理核满足 X。混合编码仍缺实端提升。
* [研究过程](RESEARCH_LOG.md) 记录第 1 至 35 轮的问题、方法、反例和改换方向的依据。
* [第二十轮总览](research/gamma20.md) 与 [二十轮研究路线淘汰会议](research/triage20.md) 证明整系数 holonomic \(G\)-函数**零–无穷二分定理**（\(C_{\mathcal P}(B)\in\{0,\infty\}\)）及非 holonomic \(C_{\mathcal P}=\log 2\) 反例，彻底查明 CM 恒等式与 \(q\)-Gamma 线性 Mahler / Baker–Richardson / 非整 \(q\)-Padé 的算术障碍，并给出全 20 轮三组路线淘汰与第 21 轮主攻引理。
* [第十九轮总览](research/gamma19.md) 聚焦中心连接矩阵 \(C_{0\to\infty}(\gamma)\) 的跨地方高度比较、全局正收敛半径整系数 \(G\)-函数与全素数非 holonomic 反例，以及严格零历史隔离的 10 路线盲测实验。
* [第十八轮总览](research/gamma18.md) 给出高次对称幂 Dwork Frobenius 轨道与精确 Smith 公式、纯整数多素数 Gevrey-1 反例、Stokes 中心化子盲视性与 $(\gamma,\delta)$ 无条件联立逼近测度。
* [第十七轮总览](research/gamma17.md) 给出汇合超几何约分图谱、Sondow 精确对数分解、三维非三角化秩一重置定理与不规则奇点障碍。
* [第十六轮总览](research/gamma16.md) 给出正 Binet 核障碍、任意维隐状态递推、势论速度极限与八次加速核。
* [第十五轮总览](research/gamma15.md) 给出连续平方节点微扰、奇异低维递推障碍和预制二进字典降分母。
* [第十四轮总览](research/gamma14.md) 给出可逆递推的限制、最小分母、连续高层和固定核加速。
* [第十三轮总览](research/gamma13.md) 给出固定素数支撑下的全部导数构造、二进精确分母和高度下界。
* [第十二轮总览](research/gamma12.md) 介绍差分修正和有限证书。
* [复算指南](REPRODUCING.md) 说明环境、脚本、证书和检查范围。
* [上一轮的原始模型](research/short11.md) 定义共同对数表以及全文沿用的符号。

## 第二十轮的结果

[CM 点、Dirichlet \(L\)-函数与 Arakelov 高度（20A）](research/cm20.md) 证明任意负基本判别式（任意类数 \(h(D)\ge 1\)）普适主恒等式 \(u_D+\frac{w_D}{2h(D)}S_D=\gamma+\log(2\pi)\) 及完全加权抵消律，证明 Chudnovsky 代数独立性仅给出对非零代数对照空泛的析取“\(X,e^\gamma\) 至少其一超越”，同时证出平均 Colmez 证明中 \(\log(4\pi e^\gamma)\) 精确抵消、任意 \(\rho\)-度量反模型及 Ferrero–Greenberg 四重脱耦，确认 19C `d5` 不能单独约束 \(\gamma\)。

[\(q\)-Gamma、Lambert 级数 \(S(q)\) 与 Mahler–Baker–Padé 障碍（20B）](research/mahler20.md) 证出素数幂扭曲恒等式 \(\mathcal E_{p^a}S=(a+1)S(q^{p^a})-aS(q^{p^{a+1}})\) 与**无条件线性非-\(k\)-Mahler 定理**（\(S,T,\gamma_q\) 及万有覆盖上的 \(D\) 对一切 \(k\ge 2\) 无解）；求出精确 Gevrey-1 闭式 \(c_{2k}=\frac{B_{2k}(1-B_{2k})}{2k(2k)!}\)、\(k=7\) 定号律与全四区段 Baker–Richardson 障碍（\(B_{m,N}/U_{m,N}\to\infty\)）；证出非整倒数 little-\(q\)-Legendre 不可约分母 \(d^{(3n^2-n)/2}\) 障碍，彻底关闭 19C `d7` 的 Mahler/Baker/Padé 升级路线。

[中心连接矩阵规范刚化与跨地方高度比较（20C）](research/rigidity20.md) 构造 \(\mathbb Q(z)\)-定义、有理 Frobenius 且在 \(\infty\) 具**真非分裂 Stokes 跃迁**的秩-3 Kummer 动机精确实现全部三代数对照数 \(\{\frac12,\sqrt2,2^{1/3}\}\)（以 \(a=\frac12,\mu=4\) 实现 \(1/2\) 并刻画完整分裂轨迹 \(a\in\mathbb Z_{>0}\)）；证出 \(\psi_p(A_a)\) 精确 Jordan 型 \(J_2(0)\oplus J_1(1)\) 与固定连接在无穷远 Robba 环 \(\mathcal R_\infty\) 上的不可解/无过收敛 \(F\)-等晶障碍；构造零 Arakelov 次数解耦丛 \(H_r\) 并隔离单动机周期猜想与规范引理 \(BL_*\)。

[Holonomic 整系数 \(G\)-函数零–无穷二分律与干净室探索（20D）](research/holonomic20.md) 取得本轮核心全局算术突破：严格证明**主定理 20D.2**（代数、Fuchsian 与 \(G\)-函数原函数自动全局整）与**零–无穷二分定理 20D.3**（一切整系数 holonomic \(G\)-函数必满足 \(C_{\mathcal P}(B)\in\{0,\infty\}\)），用显式 \(R\ge 1\) 非 holonomic 反例达到 \(C_{\mathcal P}=\log 2\) 证明 ACK 正则性不可或缺，并无条件证明平方根、椭圆与 K3 核均满足 \(C_{\mathcal P}=+\infty\)；干净室 20D-2 证出规范禁行定理并拦截 ML-CM 混同错误。详见多模型对抗审查总录 [20R](research/audit20.md) 与[二十轮研究路线淘汰会议 20T](research/triage20.md)。

## 第十九轮的结果

[中心连接矩阵跨地方比较](research/connection19.md) 构造了保方程的无条件基切变 \(C(q)\)-对照，证明**归一化加法禁行定理**（常规范形族 \(A_c\in M_3(\mathbb Q(z))\iff c\in\mathbb Q\)，从而取 \(r=q\in\mathbb Q\) 与 \(\gamma\in\mathbb Q\) 精确循环），给出公共有理标量 ODE 与跳出加法框架的秩-3 有理对照 \(B(z)\)，求出精确闭式 \(p\)-曲率 \(\psi_p(A_c)\)（\((3,2)\) 项于 \(z=1\) 处即 Kurepa \(\delta_p\bmod p\)），并逐项否证 Bost 代数叶（\(y_2'=-y_2\) 在一切素数处 \(D^p=1\ne 0\)）、纯 Arakelov 度量与解耦 Dwork 局部满秩对 \(1/2\) 的辨别能力。

[全局正收敛半径整系数 \(G\)-函数](research/global19.md) 证出精确 \(e^t\)-缺陷分解 \(g_0(t)=-\mathcal S_p(B)(e^t-1)+g_p^{\mathrm{int}}(t)\) 与 \(g_0\) 为 \(G\)-函数的精确充要判据（\(\lim\frac{\log d_n}{n}=C_{\mathcal P}<\infty\)，阻断 Bombieri–André/Chudnovsky 半径乘积矛盾），以整除引理证明有理恰当自动整恰当及代数原函数几乎处处整；进一步构造**无条件全局正收敛半径（\(R=1/2\)）非 holonomic 全素数单位反例**（自然边界 \(\operatorname{Re}t=-1/2\)、\(|B|\le 3(1+t)\)、\(\mathcal S_\infty=0\)、全部素数 \(p\ge 2\) 同时满足 \(\mathcal S_p\in\mathbb Z_p^\times\)），并由 7 维 \(E\)-函数恒等式无条件推出 \(\delta^{(1)},\delta^{(2)},\delta^{(4)}\) 至少其一超越。

[严格零历史隔离盲测实验](research/blind19.md) 在完全屏蔽前 18 轮上下文的条件下由 10 名 Ultramath 成员全部验收，独立产出无数值正核证明与收敛的 Laguerre–Hankel–Schur \(\zeta\)-值逼近族（误差 \(\le\frac1{2(N+1)}\)）、奇 \(\zeta\) 指数周期恒等式 \(\gamma=1-\frac12\log 2-T\)、CM 点 Kronecker 恒等式 \(G^4X^4=4\pi^3e^\gamma\)、Dwork 一阶喷流 \(1/2\)-反例 \(Q(a)=1-\frac a2\Gamma(a+1)\) 与 \(p=2\) 缩放抹除、Barnes 混合喷流退化（\(\forall N\ge 2,\ J_N\in\mathbb Q\)），以及 \(q\)-Gamma 中点 Baker–Mahler 加速形式 \(D(e^{-\varepsilon})=\gamma-\frac{5}{288}\varepsilon^2+\frac{217}{691200}\varepsilon^4+O(\varepsilon^6)\)。复核记录见 [19D](research/audit19.md)。

## 第十八轮的结果

[高次对称幂 Dwork 轨道](research/tensor18.md) 将 06A/06C 的二维轨道推广至任意次数 $d\ge 1$ 的 $\operatorname{Sym}^d(H_{\mathrm{dR}}^\vee)$，证明 $P(\gamma)=0$ 时实端降秩 $\le d$，而在全部好素数（及已认证非零的 Wilson 素数 $p=5,13$）处 $p$ 进满秩 $d+1$，建立原整基下全部 Smith 不变量的闭式组合公式 $s_{t-1}=M_t-M_{t-1}$，并证明 $2X-1$ 在全部素数 $p\ge 2$ 无例外满秩。

[多素数与全局阿代尔 Gevrey-1 关系提升](research/gevrey18.md) 将 06B 推广至任意有限素数集 $S$，并构造**不含任何无理数的单一纯整数序列**，在同一统一矩阵公式下对任意正有理数 $a/b$ 与不可约根式 $D^{1/d}$ 同步复现全部 $q\in S$ 上的 $\operatorname{Sym}^d$ 秩差；同时证明有理 Borel 核模 $(1-\partial_t)\mathcal R_+^0$ 的唯一标准约化并定位汇合障碍。

[精确 Stokes–中心连接矩阵与 $1/2$ 对照排除](research/stokes18.md) 证得 $(1,e^{-z},\operatorname{Ein}(z))$ 的拓扑相容恒等式 $\widehat M_\infty\operatorname{St}_\pi=C_{0\to\infty}(\gamma)M_0C_{0\to\infty}(\gamma)^{-1}$ 与中心化子 $\gamma$-盲视定理，厘清三个欧拉微分系统的局部/全局微分 Galois 群，并将 $e^{\delta s}\Gamma(1+s)$ 的“Borel 极点平移”误说更正为 Stirling 指数型 $-1+\delta$。[欧拉指数动机与联立测度](research/tannaka18.md) 给出 $\mathcal G^{\exp}(\langle E_\gamma,\mathbb Q(1)\rangle)=\mathbb G_m\ltimes\mathbb G_a$ 的精确群律与对偶 $\operatorname{Sym}^d$ 作用、显式移位 Legendre 正号超指数线性型及 Type-I Hermite–Padé（相邻 $3\times 3$ 行列式均非零），并推出无条件联立逼近测度 $\max(|\gamma-p/q|,|\delta-r/q|)\ge c_\varepsilon' q^{-3-\varepsilon}$。复核记录见 [18E](research/audit18.md)。

## 第十七轮的结果

[汇合超几何约分图谱](research/confluent17.md) 汇总了主要无对数 \(\gamma\) 逼近族的统一基准，对广义 Aptekarev–Hessami Pilehrood 族 \(F_n^{(b)}\)（\(\forall b\ge1\)）证明精确整性 \(B_n^{(b)}-(b+1)H_nA_n^{(b)}\in\mathbb Z\)、Lucas 周期性与互素限制 \(\gcd(A_n^{(b)},n)=\gcd(g_A^{(b)}(n),n)=1\)，实测 \(n\le80\) 几乎无额外素数约分。

[Sondow 对数结构与正 Binet 核](research/sondow17.md) 给出一般 Sondow 二重积分的精确对数分解并更正 16D 表述（经典核 \(x(1-x)y(1-y)\) 含 \(+2\log2\)），确定无对数子空间维数 \(N^2+2N-\pi(N)\)；并以 Arb 严格区间证书将 16A 正核发散窗口收紧至 \(\delta_0=0.015\)，证明光滑数零约束仅删 \(o(N)\) 下标。

[三维秩一重置定理](research/rank17.md) 在不要求可三角化的前提下证明 \(d=3\) 且 \(r_p(a)=0\) 时非捕获轨道必有普遍漂移 \(\liminf v_p(z_n)/n\ge\frac{1}{2p}\)，推出超指数与 \(\frac{1}{2D_F(2+\beta)}n\log n\) 高度下界。[不规则奇点边界](research/stokes17.md) 核验 \(\gamma,\delta\) 至少其一超越并定位算术 Gevrey 比较缺口。复核记录见 [17E](research/audit17.md)。

## 第十六轮的结果

[正 Binet 核障碍](research/binet16.md) 刻画了无对数调和格 $\Lambda_N$ 的精确秩与抽屉非零缺口，并用 Lukács–Chebyshev 证明凡在 $j\le0.008N$ 处非零的正核整向量必有 $L_N I(c)\to+\infty$，同时界定了 15A 单点 $T_k(n)$ 峰前非零性与高次幂节点的劣势。

[任意维隐状态与高维奇异递推](research/hidden16.md) 利用连续高层段和 $\log2/\log3$ 的超越性，排除了任意维常系数隐状态递推（允许奇异与任意射影缩放）；并在高维 $M_d(\mathbb Q(X))$ 中建立 Frobenius–Smith 障碍 $r_p(\det\overline T)>r_p(a)$，以循环移位矩阵证明 $d\ge3$ 时普遍 $1/(p-1)$ 漂移下界失效。

[势论速度极限与八次加速核](research/kernel16.md) 用初等次调和极大值原理求得 $\theta=1/2$ 处精确 Saff–Varga 下确界 $r_*(1/2;\zeta_3)\approx0.230311$ 及其在 $\mathbb Z[1/q][t]$ 中的可达性，并给出严格突破 $1/(1+\sqrt3)$ 的显式八次加速核对 $(V_2,V_3)$。[对数表边界](research/bridge16.md) 则量化了单指数对双指数的超越数缺口，并证明纯对数共同表的跨层小误差消去必无条件坍缩为 $Q=0$。复核记录见 [16E](research/audit16.md)。

## 第十五轮的结果

[连续平方节点](research/grid15.md) 去掉了分离节点，求出精确鞍点主项，并证明在极小有理微扰族中除 $O(n^{-1/2})$ 例外外，最简分母对数均达 $n^2+o(n^2)$，同时给出原始点 $u=0$ 在 $n=8$、$p=37,41$ 处抵消的有限反例。

[三坐标递推障碍](research/projective15.md) 利用连续高层段和 $\log2/\log3$ 的超越性，排除了允许奇异层的一阶有理函数射影递推。[二阶矩阵收敛代价](research/rank15.md) 证明在几乎所有素数处指数收敛的非恒定射影轨道必具超指数高度，并在统一局部精度下给出 $\frac{1}{2(2+\beta)}n\log n$ 的对数高度下界。

[预制二进字典](research/dict15.md) 在不读取 $\gamma$ 与总误差的条件下将 14F 的固定核转为联合最简整数表，使 $0<|A\gamma-L|\to0$，但 $L$ 仍含普通实对数，不能直接导出无理性矛盾。复核分歧记录见 [15E](research/audit15.md)。

## 第十四轮的结果

[精确局部分母](research/minimal14.md) 把原始导数的同余分解成独立条件。在二进处，前 $r$ 阶、精度 $2^m$ 所需的最小分母指数为 $a+v_2(a!)$，其中 $a=\min(r,m-1)$。即使各地同时达到最小分母，实端一阶目标仍可取 $1/2$。[高度定理](research/det14.md) 则把上极限下界加强为连续长段下界。

[固定圆分来源](research/source14.md) 在一个好素数处可由有限阶导数识别。[可逆递推](research/return14.md) 解释了何时局部收敛迫使有理系数比恒定。这些结论有明确的来源、维数或可逆性前提。

[固定核递推](research/kernel14.md) 提高了共同对数表的实端收敛速度，仍含普通对数。[平方节点构造](research/integer14.md) 消去了对数，所得本原整数线性形式却因大素数分母而发散。

## 第十三轮的结果

[两个素数上的同时逼近](research/raw13.md) 已能在清除分母后同时控制前 N 阶原始导数。两组目标的一阶分别为欧拉常数与 1/2，更高阶对数导数相同。两组都满足所需的有限处同余。由此可以排除仅凭这些条件推断无理性的方案。

[二进分母定理](research/dyadic13.md) 给出了偶数阶的精确局部代价。[连续三层的高度下界](research/det13.md) 则证明归一化系数的总变差不能始终保持次指数增长。

## 第十二轮的结果

设 $L=\sum_\ell C_\ell\log\ell$，系数为整数，$\ell$ 遍历素数。第十二轮在原表的位置内构造了修正，使 $L/A$ 的对数系数最小公分母为 $|A|$，且 $0<|A\gamma-L|\to0$。详见[精确分母的推导](research/support12.md)。

这个小量仍含实对数。即使假设 $\gamma$ 是有理数，清除分母后也没有得到非零整数。更具体地，[平移对照](research/translate12.md) 可以把一阶极限换成有理数，同时保留有限处各阶同余与实端较高阶的对数导数极限。[两个固定对数的对照](research/fixed12.md) 则只要求一阶逼近。

独立的[有限证书](research/certificates12.md) 给出

$$
\left|\gamma-\frac{a}{d}\right|>10^{-4005}
\qquad(a\in\mathbb Z,\ 1\le d\le 10^{2000}).
$$

这项有限排除无法直接外推到任意分母。

## 资料说明

研究目录保留原文件的相对位置，便于已有脚本互相导入。正文含来源链接、相关审查意见与更正。仓库没有收录第三方论文全文、私有平台的原始会话或本机运行环境。研究过程使用了 Open Math OS 并行探索和本地独立计算，具体分工见[记录](RESEARCH_LOG.md)。
