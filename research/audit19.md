> 中文 | [English](en/audit19.md)

# 19D　第十九轮 Ultramath 并行研究调度与独立复核记录

本篇记录第十九轮 Open Math OS Platform 并行研究（严格执行 Ultramath 专用规则）的分组产出、内部纠错与本地独立符号/数值复核。所有结论均为研究草稿，**本轮没有证明 \(\gamma\) 无理或超越**，亦未经同行评审或完整 Lean 形式化验证。仓库不收录任何平台凭证、团队或会话 ID 及原始私有记录。

---

## 1　Ultramath 并行研究分组总览

本轮全部有效研究均采用 Open Math OS Platform 的 **Ultramath 思考强度**（协调器与成员均运行 **Kimi K3.1 Pro**），围绕三大聚焦任务共组建 3 个并行 Ultramath 群组（合计 **26 名**并行研究与审稿成员）：

| 群组 | 对应任务与专题 | 成员规模 | 完成与验收情况 | 核心采纳产出 |
|---|---|---:|---|---|
| **群组 U1** | 第一优先级：[19A 中心连接矩阵跨地方高度比较](connection19.md) | 8 名 | **8/8 全部通过协调器审稿验收**并生成终审综合裁决 | 无条件基切变对照、归一化加法禁行定理、常规范形族 \(A_c\) 与公共标量 ODE、精确闭式 \(p\)-曲率与 Kurepa \(\delta_p\)、Bost/Arakelov/Dwork/Siegel–Shidlovskii 四框架体检与跨地方独立反模型 |
| **群组 U2** | 第二优先级：[19B 全局正收敛半径整系数 \(G\)-函数](global19.md) | 8 名 | **4/8 协调器审稿验收 + 7/8 成稿报告**（含 Lean 4 片段检验），随后按时限优雅中止其余后台作业 | 精确 \(e^t\)-缺陷分解与 \(C_{\mathcal P}\) 分母渐近、\(p\)-进整除传递引理与有理/代数原函数自动整性、\(B_{1/2}\) 模 8 认证与单极点循环性、Fredholm-gap 初等 \(R=1/3\) 反例与 Pólya–Carlson 半径天花板（结合本地 \(R=1/2\) 全素数单位非 holonomic 反例与 7 维 \(E\)-函数析取） |
| **群组 U3** | 独立任务 3：[19C 严格零历史隔离盲测实验](blind19.md) | 10 名 | **10/10 全部通过协调器审稿验收**（严格零历史上下文） | 无数值正核排除与 Laguerre–Hankel–Schur \(\zeta\)-值收敛下界、Hadamard/Gauss 刚性与奇 \(\zeta\) 指数周期 \(T\)、CM 点 Kronecker 恒等式 \(G^4X^4=4\pi^3 e^\gamma\)、Dwork 一阶喷流 \(1/2\)-反例 \(Q(a)\) 与 \(p=2\) 缩放抹除、Barnes 混合喷流退化、\(q\)-Gamma 中点加速形式 \(D(q)\) |

> **执行纪律说明：** 第十九轮启动初期曾误发非 Ultramath 低强度测试会话，发现后已全部立即中止、未采纳任何结论，并将“Open Math OS 仅允许使用 Ultramath 思考强度”固化为永久工作区执行规则，随后全部以 Ultramath 群组重新完整执行。

---

## 2　独立复核拦截与纠正的错误清单

| 来源 | 原始表述或笔误 | 复核拦截与精确修正 | 核验方式 |
|---|---|---|---|
| **U2 m4（初稿）** | 误写 \(\delta_2\equiv 1\pmod 2\)（忽略 \(n=0,1\) 项 \(1-1=0\) 抵消） | 自查并经 U2 m5/m3/m2 及本地脚本独立认证：\(\delta_2\equiv 1-1+2-6=-4\equiv 4\pmod 8\)（\(v_2(\delta_2)=2\)），从而 \(\mathcal S_2(B_{1/2})=1-2\delta_2\equiv 1\pmod 8\) | [global19.py](global19.py) |
| **U2 d4（边界表述）** | 对单极点族 \(B=c_0+d/(1+t)\) 将非恰当充要条件略写为 \(d\ne 0\) | U2 m3 更正为 \((c_0,d)\ne(0,0)\)（当 \(d=0,c_0\ne 0\) 时常数核同样非恰当，原函数 \(c_0(1-e^t)\)）；同时澄清形式 \(\mathbb Q[[t]]\) 与有理函数 \(\mathbb Q(t)\) 的“有理恰当”区分 | 理论核验 |
| **U3 d7（初稿）** | 将 \(D(e^{-\varepsilon})=2\gamma_{e^{-\varepsilon/2}}-\gamma_{e^{-\varepsilon}}\) 的 \(\varepsilon^4\) 系数误写为 \(+31/46080\)（并遗漏一处行内负号） | 由 \(2c_4/16-c_4=-\frac78 c_4\) 与 \(c_4=-\frac{31}{86400}\) 修正为精确的 \(+\frac{217}{691200}\)，同时以符号级数展开及 Clausen–Lambert 50 位数值双重认证 | [blind19.py](blind19.py) |
| **U3 d9 / d10（局部笔误）** | `d9` 曾混写 \(L[F_r]=1\) 与 \(L[\operatorname{Ein}-r]=1\)；`d10` 远离 \(a=1\) 时的 \(Z_{x+1}(s,a)\) 常数项 | 修正为 \(L[F_r]=1-re^{-z}\) 及 \(Z_{x+1}(s,a)=\zeta(s-1,a)+(2-a)\zeta(s,a)\)（在 \(a=1\) 处一致，且不影响 \(J_{x+1}=\frac12-\gamma<0\)） | 理论核验 + [blind19.py](blind19.py) |
| **U1 符号约定与标量递推** | 报告间并存 \(A_a=A_0+aE_{32}\) 与 \(A_c=A_0-cE_{32}\) 两种符号；初稿标量递推漏写因子 \(n\) | 全文统一采用 \(A_c=A_0-cE_{32}=T_c A_0 T_c^{-1}\)（\(a=-c\)），精确校验公共标量 ODE \(zF'''+2(z+1)F''+(z+2)F'=1\) 的系数递推为 \(n(n+1)^2a_{n+1}+2n^2a_n+(n-1)a_{n-1}=0\)（\(n\ge 2\)） | [connection19.py](connection19.py) |
| **本地 Kronecker 数值求导** | 初版脚本使用 `mp.diff` 对 `mp.dirichlet` 数值差分求 \(\beta'(1)\)，仅达 11 位精度 | 改用解析导数接口 `mp.dirichlet(1, [0,1,0,-1], derivative=1)`，将 \(G^4X^4=4\pi^3 e^\gamma\) 独立核验提升至 50 位相对误差 \(0.0\) | [blind19.py](blind19.py) |

---

## 3　本地独立复算证书清单

本轮在 `replay.py` 新增 `connection` 复算组（3 个脚本，全部逐行比对 `.txt` 证书；全仓总计 **44 个**复算入口）：

* [connection19.py](connection19.py) / [connection19.txt](connection19.txt)：常规范共轭 \(T_cA_0T_c^{-1}=A_c\)、\(p\in\{2,3,5,7,11,13\}\) 精确闭式 \(p\)-曲率及特征多项式、\(p\le 97\) 的 Kurepa \(1-2\delta_p\bmod p\) 扫描（零点恰为 \(\{3,7,17\}\)）、跳出加法框架的秩-3 有理对照 \(B(z)\)、公共标量 ODE 与递推、Bost 商方程 \(p\)-曲率非零核验、Dwork 极限幂等元。
* [global19.py](global19.py) / [global19.txt](global19.txt)：精确 \(e^t\)-缺陷分解（恰当、\(B_{1/2}\)、代数 \(1/\sqrt{1+4t}\)）、\(B_{1/2}\) 的模 8 证书、Fredholm 矩递推（\(m\le 8\)，45 位精度）、7 维 \(E\)-函数恒等式（48 位精度）、Arb 认证 \(\delta<3/5\) 与 \(\mu_1/\mu_2<2\)，以及 \(N=100\) 阶（全部 25 个素数 \(p\le 97\) 与 74 对合数周期对角化）的零积分与目标 \(1/2\) 全素数单位非 holonomic 构造。
* [blind19.py](blind19.py) / [blind19.txt](blind19.txt)：无数值正核矩公式与 \(N=1,\dots,6\) 的 Laguerre–Hankel–Schur 收敛残差、奇 \(\zeta\) 指数周期恒等式 \(T\)（45 位）、CM 点 Kronecker 恒等式 \(G^4X^4=4\pi^3e^\gamma\)（50 位相对误差 \(0.0\)）、Dwork 一阶喷流 \(Q(a)\) 反例与 \(p=2\) 缩放、Barnes 混合喷流 \(J_1,\dots,J_5\) 退化与 \(J_{x+1}<0\)、\(q\)-Gamma 中点展开 \(D(e^{-\varepsilon})\) 符号与 Clausen–Lambert 50 位双验证。
