> 中文 | [English](en/confluent17.md)

# 17A　汇合超几何无对数线性型的算术约分图谱与统一基准

为落实向“同尺度无对数线性型与系统性素数约分”的转向，本篇首先汇总现有主要无对数（及最小耦合）\(\gamma\) 逼近族的统一基准，再对广义 Aptekarev–Hessami Pilehrood 汇合超几何族证明适用于全部 \(b\ge1\) 的精确整性、Lucas 周期性与互素约分限制，并阐明汇合导数抵制 Zudilin 向下取整约分的根本原因。

## 1　现有无对数与最小耦合 \(\gamma\) 逼近族的统一基准

下表统一比较各族的实际尺度（\(D_n=\operatorname{lcm}(1,\ldots,n)\sim e^n\)，\(b_n\) 为最简分母）：

| 构造族 | 线性型结构 | 实端误差尺度 \(|p_n/q_n-\gamma|\) | 原始/有效最简分母对数 \(\log b_n\) | 无理性判据缺口 |
|---|---|---|---|---|
| 14E 分离平方节点 | \(A_n\gamma-B_n\)（无对数） | \(\exp(-\Theta(n))\) | \((3+o(1))n^2\le\log b_n\le(4+o(1))n^2\) | 二次分母远超单指数误差 |
| 15A 连续平方微扰 | \(A_n\gamma-B_n\)（无对数） | \(4\sqrt\pi s_0 n^{-1/2}e^{-cn}\)（\(c\approx3.054\)） | 几乎全部参数 \(n^2+o(n^2)\)；单点 \(u=0\) 至少 \(\limsup\ge2n\) | 几乎必然二次发散 |
| 16A 高次幂节点（\(a\ge3\)） | \(A_n^{(a)}\gamma-B_n^{(a)}\) | \(\exp(-(a-1)n\log n+O_a(n))\) | 至少 \(\limsup\log b_n/n^{a-1}\ge a\) | \(n^{a-1}\gg n\log n\)，严格更劣 |
| Aptekarev / Hessami Pilehrood（\(b=2\)） | \(b_n\gamma-a_n\)（无对数） | \(2\pi e^{-2\sqrt{2n}}(1+O(n^{-1/2}))\) | \(n\log n+O(n)\)（\(A_n=q_n/n!\) 无显著额外约分） | 阶乘分母对次指数误差 |
| 广义汇合超几何族（\(b=3,4\)） | \(b_n^{(b)}\gamma-a_n^{(b)}\)（无对数） | 数值观测 \(\exp(-c_b n^{(b-1)/b})\) | \(n\log n+O_b(n)\)（实测 \(g_A\) 极小） | 仍为阶乘分母对次指数误差 |
| Sondow 二重积分（经典 \(x^n(1-x)^ny^n(1-y)^n\)） | 含 \(\log m\)（**非无对数**） | 积分衰减 \(\le(1/4)^{2n}\) | 强制无对数后须额外满足 \(\pi(N)\) 方程（见 [17B](sondow17.md)） | 经典核不消去对数 |

**结构共性：** 平衡的有理级数 \(\sum_{k\ge1}R(k)\) 收敛必然要求留数和 \(\sum A_j=0\)，从而连带消去 \(\gamma\)；要保留 \(\gamma\) 而不引入 \(\log m\)，目前已知的解析机制主要分为两类——带指数衰减权 \(e^{-t}\) 的汇合超几何/拉普拉斯导数（产生阶乘分母与次指数误差的不规则奇点失配），以及离散对数消去约束（16A 无对数格与 17B 无对数 Sondow 子空间）。

## 2　广义汇合超几何族的精确整性、Lucas 周期与互素限制

对任意固定正整数 \(b\ge1\) 与 \(n\ge0\)，定义参数化有限超几何和
$$
F_n^{(b)}(s)=\sum_{k=0}^n\frac{(n!)^b\,\Gamma(n+k+1+s)}{\Gamma(k+1+s)^b\,\Gamma(n-k+1-s)^b}.
$$
在 \(s=0\) 处，记 \(q_n^{(b)}=F_n^{(b)}(0)\)，并由 \(\psi(m+1)=H_m-\gamma\) 求导：
$$
\frac{d}{ds}\log\frac{\Gamma(n+k+1+s)}{\Gamma(k+1+s)^b\Gamma(n-k+1-s)^b}\Bigg|_{s=0}
=(H_{n+k}-\gamma)-b(H_k-\gamma)+b(H_{n-k}-\gamma)
=(H_{n+k}+bH_{n-k}-bH_k)-\gamma .
$$
故精确成立（**零对数**）
$$
F_n^{(b)\prime}(0)=p_n^{(b)}-q_n^{(b)}\gamma,
$$
其中
$$
q_n^{(b)}=\sum_{k=0}^n\binom nk^b(n+k)!,\qquad
p_n^{(b)}=\sum_{k=0}^n\binom nk^b(n+k)!\bigl(H_{n+k}+bH_{n-k}-bH_k\bigr).
$$
当 \(b=2\) 时恰恢复 [Aptekarev–Hessami Pilehrood 序列](aptekarev_gap.md)。

**定理 1（统一整性、Lucas 周期性与 \(n\)-互素限制）。** 对任意正整数 \(b\ge1\) 及 \(n\ge0\)，置
$$
A_n^{(b)}:=\frac{q_n^{(b)}}{n!}=\sum_{k=0}^n k!\binom nk^b\binom{n+k}k,\qquad
B_n^{(b)}:=\frac{p_n^{(b)}}{n!},\qquad
C_n^{(b)}:=D_n B_n^{(b)},
$$
其中 \(D_n=\operatorname{lcm}(1,\ldots,n)\)。则：

1. \(A_n^{(b)}\in\mathbb Z\) 且 \(B_n^{(b)}-(b+1)H_n A_n^{(b)}\in\mathbb Z\)；特别地 \(C_n^{(b)}\in\mathbb Z\)，且最简分母满足
$$
b_n^{(b)}:=\operatorname{den}\!\left(\frac{p_n^{(b)}}{q_n^{(b)}}\right)
=\frac{D_n A_n^{(b)}}{\phi_n^{(b)}},\qquad
\phi_n^{(b)}:=\gcd\!\bigl(D_n A_n^{(b)},\,C_n^{(b)}\bigr).
$$
2. 对任意素数 \(\ell\)，写 \(n=\ell m+r\)（\(0\le r<\ell\)），有精确 Lucas 同余
$$
A_n^{(b)}\equiv A_r^{(b)}\pmod\ell .
$$
3. 记 \(g_A^{(b)}(n):=\gcd\!\bigl(A_n^{(b)},\,C_n^{(b)}\bigr)\) 为真正约去 \(A_n^{(b)}\) 的公因子。则对一切 \(n\ge1\) 有
$$
\boxed{\gcd\!\bigl(A_n^{(b)},\,n\bigr)=1,\qquad \gcd\!\bigl(g_A^{(b)}(n),\,n\bigr)=1.}
$$
因此不可能存在支撑在 \(n\) 的素因子上的系统性约分因子从 \(A_n^{(b)}\) 中消去（本条互素性不自动排除不整除 \(n\) 的其余素数上的约分）。

**证明。** 将调和因子改写为
$$
H_{n+k}+bH_{n-k}-bH_k-(b+1)H_n
=(H_{n+k}-H_n)+b(H_{n-k}-H_n)-bH_k .
$$
对每一项 \(0\le k\le n\)：\(H_{n+k}-H_n=\sum_{j=1}^k(n+j)^{-1}\) 的每个分母均整除 \((n+k)!/n!=k!\binom{n+k}k\)；\(H_{n-k}-H_n=-\sum_{j=0}^{k-1}(n-j)^{-1}\) 的每个分母均整除 \(n!/(n-k)!=k!\binom nk\)；\(H_k\) 的每个分母均整除 \(k!\)。故乘以 \(k!\binom nk^b\binom{n+k}k\) 后逐项为整数，得 (1)。

对任意素数 \(\ell\)，和式中 \(k\ge\ell\) 的项均含因子 \(\ell\mid k!\) 而模 \(\ell\) 为零；对 \(0\le k<\ell\)，Lucas 定理给出 \(\binom{m\ell+r}k\equiv\binom rk\) 且 \(\binom{m\ell+r+k}k\equiv\binom{r+k}k\pmod\ell\)，从而 \(A_n^{(b)}\equiv\sum_{k=0}^r k!\binom rk^b\binom{r+k}k=A_r^{(b)}\pmod\ell\)，得 (2)。若 \(\ell\mid n\) 则 \(r=0\)，故 \(A_n^{(b)}\equiv A_0^{(b)}=1\pmod\ell\)，立即推出 \(\gcd(A_n^{(b)},n)=1\) 与 \(\gcd(g_A^{(b)}(n),n)=1\)，得 (3)。

**注记（区分 \(\phi_n\) 与 \(g_A\)）。** 不可把 \(\phi_n^{(b)}=\gcd(D_n A_n^{(b)},C_n^{(b)})\) 误写为 \(g_A^{(b)}(n)=\gcd(A_n^{(b)},C_n^{(b)})\)：当某些素数 \(\ell\mid n\) 在 \(H_n\) 自身分母中发生抵消（如 \(n=20,\ell=5\) 时 \(v_5(H_{20})\ge0\)），\(\ell\) 可整除 \(\gcd(D_n,C_n)\) 而进入 \(\phi_n\)，但此类约分至多削减 \(D_n\sim e^n\)，绝不触及阶乘尺度的 \(A_n^{(b)}\)（其末项即给出 \(\log A_n^{(b)}\ge n\log n+O_b(n)\)，而 \(\log q_n^{(b)}\sim2n\log n\)）。

## 3　精确约分实测与 Zudilin 型对称抵制的本质

[程序](confluent17.py) 与[记录](confluent17.txt) 对 \(b=2,3,4\)、\(n\le80\) 进行了精确有理复算并核验了 1,047 组 Lucas 同余：

| \(b\) | \(n=80\) 时 \(\log|p_n/q_n-\gamma|\) | \(\log A_n^{(b)}\) | \(\log D_n\) | \(\log\phi_n^{(b)}\) | \(\log g_A^{(b)}(n)\) |
|---:|---:|---:|---:|---:|---:|
| 2 | \(-23.620\)（\(\sim-2\sqrt{2n}\)） | \(391.97\) | \(79.46\) | \(4.60\) | \(0.00\)（\(g_A=1\)） |
| 3 | \(-59.111\)（\(\approx-3.18n^{2/3}\)） | \(418.11\) | \(79.46\) | \(4.88\) | \(0.00\)（\(g_A=1\)） |
| 4 | \(-67.618\)（\(\approx-2.53n^{3/4}\)） | \(454.67\) | \(79.46\) | \(7.05\) | \(1.95\)（\(g_A=7\)） |

数据清晰显示：增大重数 \(b\) 虽将误差从 \(e^{-2\sqrt{2n}}\) 加速到 \(e^{-c_b n^{(b-1)/b}}\)，但在 \(n=80\) 处 \(\log g_A\) 仍几乎为零，完全没有出现系统性 Rhin–Viola 素数约分。

**为何汇合导数抵制 Zudilin 向下取整约分：** 在平衡超几何族（如 \(\zeta(3)\) 或奇 \(\zeta\) 值）中，置换群对称把阶乘比的 \(p\) 进赋值转化为非负向下取整和；但在 \(\gamma\) 的参数求导中，微分算子破坏单参数对称性，并引入带极点 \(v_p(H_m)\ge-\lfloor\log_p m\rfloor\) 的调和数。乘以 \(D_n\) 仅能清掉这些极点而不产生新的公因子。要让大素数乘积 \(\Phi_n=\prod_p p^{e_p}\) 同时整除 \(A_n\) 与 \(C_n=D_n B_n\)，对称群必须不仅保 \(F_n(0)\)，还须**保导数方向并把同余提升到微分后的分子 \(Z_n\)**；此外即便获得指数级约分 \(\log g_A=O(n)\)，对阶乘尺度的 \(A_n\ge n!\binom{2n}n\) 依然远远不够。
