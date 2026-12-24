> 中文 | [English](en/tensor18.md)

# 18A　高次对称幂 \(\operatorname{Sym}^d(E_\gamma^\vee)\) 上的 Dwork Frobenius 轨道、精确 Smith 不变量与超越性框架

本文把 [06A](local06.md) 与 [06C](tensor06.md) 中针对有理性（\(d=1\)）的二维 Dwork Frobenius 轨道升级到**任意代数次数 \(d\ge 1\)** 的对偶对称幂 \(\operatorname{Sym}^d(H_{\mathrm{dR}}^\vee)\)，给出任意整数多项式 \(P\in\mathbb Z[X]\) 在全部好素数（含 Wilson 素数）处的精确 \(p\) 进 Smith 不变量闭式公式，并严格界定将此秩差升级为 \(\gamma\) 超越性证明所需的全局比较前提。全部有限验证由 [tensor18.py](tensor18.py) 完成，输出见 [tensor18.txt](tensor18.txt)。

## 1　记号与对偶对称幂作用

沿用 [06A](local06.md) 与 [06C](tensor06.md) 的二维 Frobenius 矩阵：对素数 \(p\)，令
$$
F_{\infty,p}=\begin{pmatrix}1&(p-1)\gamma\\0&p\end{pmatrix},\qquad
F_p=\begin{pmatrix}1&B_p\\0&p\end{pmatrix},
$$
其中 \(B_p=-p\Gamma_p'(0)=p\,C_p(0)\in p\mathbb Z_p\)，记固定斜率
$$
c_\infty=\gamma,\qquad c_p=\frac{B_p}{p-1}\in p\mathbb Z_p,\qquad w_p:=v_p(c_p)=v_p(B_p).
$$
由 [06A](local06.md) 已知，对所有非 Wilson 素数 \(p\ge 5\) 有 \(w_p=1\)；而 [local06.csv](local06.csv) 认证 \(w_2=1\)，且 \(p=3\) 及 Wilson 素数 \(p=5,13\) 满足 \(w_p=2\)（特别地 \(c_p\ne 0\)）。

对任意次数 \(d\ge 1\) 的非零整系数多项式
$$
P(X)=\sum_{m=0}^d a_m X^m\in\mathbb Z[X]\qquad(a_0 a_d\ne 0),
$$
令其齐次化 \(\widetilde P(X,Y)=\sum_{m=0}^d a_m X^m Y^{d-m}\in\operatorname{Sym}^d(H_{\mathrm{dR}}^\vee)\)。在 \(F_v\)（\(v\in\{\infty,p\}\)）的对偶拉回作用
$$
F_v^*(X)=X+(p-1)c_v Y,\qquad F_v^*(Y)=pY
$$
下，记 \((d+1)\times(d+1)\) 对偶轨道矩阵为
$$
\mathcal O_d(\widetilde P;F_v)
=\bigl[\widetilde P,\ F_v^*\widetilde P,\ \ldots,\ (F_v^*)^d\widetilde P\bigr],
$$
其列向量取在标准整基 \((X^m Y^{d-m})_{0\le m\le d}\) 中。

## 2　实端降秩与 \(p\) 进满秩定理

引入特征基 \(u=X-c_v Y\)、\(y=Y\)，则 \(F_v^*(u)=u\)、\(F_v^*(y)=py\)。在特征基中作 Taylor 展开：
$$
\widetilde P(u+c_v y,y)
=\sum_{m=0}^d \beta_{d-m}(v)\,u^m y^{d-m},\qquad
\beta_{d-m}(v):=\frac{P^{(m)}(c_v)}{m!}=\sum_{r=m}^d\binom rm a_r c_v^{r-m}.
$$
对任意 \(0\le j\le d\)，有 \((F_v^*)^j\widetilde P=\sum_{m=0}^d \beta_{d-m}(v)p^{j(d-m)}u^m y^{d-m}\)。在 \(v=p\) 处，由 \(c_p\in p\mathbb Z_p\subset\mathbb Z_p\) 可知基变换 \(X=u+c_p y,\ Y=y\) 属于 \(\mathrm{SL}_2(\mathbb Z_p)\)，其 \(d\) 次对称幂 \(\operatorname{Sym}^d\bigl(\begin{smallmatrix}1&c_p\\0&1\end{smallmatrix}\bigr)\) 为对角元全为 \(1\) 的上三角阵，属于 \(\mathrm{SL}_{d+1}(\mathbb Z_p)\)。**因此，标准整基 \((X^m Y^{d-m})\) 与特征基 \((u^m y^{d-m})\) 下 \(\mathcal O_d(\widetilde P;F_p)\) 的 \(p\) 进 Smith 不变量与行列式赋值完全相同。**

**定理 18A.1（实端降秩与高次幂余秩）。** 若 \(P(\gamma)=0\)，则 \(\beta_d(\infty)=P(\gamma)=0\)，故轨道矩阵在特征基中第 \(m=0\) 行恒为零，从而
$$
\operatorname{rank}\mathcal O_d(\widetilde P;F_{\infty,p})\le d.
$$
一般地，对任意整数 \(k\ge 1\)，\(u^k\mid\widetilde P^k\) 使至少 \(k\) 行恒为零，故 \(\operatorname{corank}\mathcal O_{kd}(\widetilde P^k;F_{\infty,p})\ge k\)。

**定理 18A.2（\(p\) 进满秩与精确 Smith 不变量公式）。** 设素数 \(p\) 满足 \(c_p\ne 0\)（记 \(w=v_p(c_p)\ge 1\)）且
$$
p>d,\qquad p>|a_r|\quad(0\le r\le d).
$$
对每个 \(0\le m\le d\)，定义 \(r_*(m):=\min\{r\ge m:a_r\ne 0\}\) 及 \(\varepsilon_{d-m}:=w\bigl(r_*(m)-m\bigr)\)。则：
1. 每个系数 \(\beta_{d-m}(p)\) 均严格非零，且具有精确赋值
   $$
   v_p\bigl(\beta_{d-m}(p)\bigr)=\varepsilon_{d-m}=w\bigl(r_*(m)-m\bigr).
   $$
2. 轨道矩阵 \(\mathcal O_d(\widetilde P;F_p)\) 在 \(\mathbb Q_p\) 上**满秩 \(d+1\)**，且行列式满足
   $$
   v_p\bigl(\det\mathcal O_d(\widetilde P;F_p)\bigr)
   =\binom{d+1}{3}+w\sum_{m=0}^d\bigl(r_*(m)-m\bigr).
   $$
3. 设 \(\mathcal O_d(\widetilde P;F_p)\) 在原整基 \((X^m Y^{d-m})\) 中的 \(p\) 进 Smith 不变量为 \(p^{s_0}\mid p^{s_1}\mid\cdots\mid p^{s_d}\)。令 \(M_0=0\) 及
   $$
   M_t:=\min_{\substack{K=\{k_0<\cdots<k_{t-1}\}\subseteq\{0,\ldots,d\}}}
   \left[\sum_{k\in K}\varepsilon_k+\sum_{i=0}^{t-2}(t-1-i)k_i\right]\qquad(1\le t\le d+1),
   $$
   则精确有
   $$
   \boxed{s_{t-1}=M_t-M_{t-1}\qquad(1\le t\le d+1).}
   $$
   特别地，当所有系数 \(a_m\ne 0\)（即 \(\varepsilon_k\equiv 0\)）时，\(M_t=\binom t3\) 且 \(s_k=\binom k2\)，恢复并推广了 [06C](tensor06.md) 的无缺失项结论。

**证明。**
（1）由 \(p>d\) 及 \(p>|a_r|\)，对一切满足 \(a_r\ne 0\) 的 \(r\ge m\)，\(\binom rm a_r\in\mathbb Z_p^\times\)。展开式 \(\beta_{d-m}(p)=\sum_{r\ge m,\,a_r\ne 0}\binom rm a_r c_p^{r-m}\) 中各项的 \(p\) 进赋值 \(w(r-m)\) 随 \(r\) 严格递增，故强超度量不等式立即给出 \(v_p(\beta_{d-m}(p))=w(r_*(m)-m)\)，特别地 \(\beta_{d-m}(p)\ne 0\)。

（2）改写行标 \(k=d-m\in\{0,\ldots,d\}\)，特征基中的矩阵元为 \(\beta_k(p)\,p^{jk}\)。提出各行因子 \(\beta_k(p)\) 后余下 Vandermonde 阵 \((p^{jk})_{0\le k,j\le d}\)，其行列式为 \(\prod_{0\le i<j\le d}(p^j-p^i)\)，赋值为 \(\sum_{0\le i<j\le d} i=\binom{d+1}{3}\)。结合基变换在 \(\mathrm{SL}_{d+1}(\mathbb Z_p)\) 中即得（2）。

（3）对任意 \(t\) 元行集 \(K=\{k_0<\cdots<k_{t-1}\}\) 与 \(t\) 元列集 \(J=\{j_0<\cdots<j_{t-1}\}\)，对应 \(t\times t\) 子式的 Leibniz 展开为
$$
\Bigl(\prod_{k\in K}\beta_k(p)\Bigr)\sum_{\sigma\in S_t}\operatorname{sgn}(\sigma)\,p^{\sum_{i=0}^{t-1}k_i j_{\sigma(i)}}.
$$
因 \(k_0<\cdots<k_{t-1}\) 与 \(j_0<\cdots<j_{t-1}\) 均严格递增，由严格排序不等式，反序置换 \(\sigma_0(i)=t-1-i\) 给出**唯一严格最小**指数 \(\sum_{i=0}^{t-1}k_i j_{t-1-i}\)。于是该子式的精确赋值为 \(\sum_{k\in K}\varepsilon_k+\sum_{i=0}^{t-1}k_i j_{t-1-i}\)。固定 \(K\) 后对 \(J\) 取极小，由 \(k_i\ge 0\) 与 \(j_r\ge r\) 知其在 \(J=\{0,1,\ldots,t-1\}\) 取到最小值 \(\sum_{k\in K}\varepsilon_k+\sum_{i=0}^{t-2}(t-1-i)k_i\)（当 \(k_0=0\) 时该最小值也可由其他含 \(0\) 的列集同时取到，但不影响极小值本身）。由 \(\mathbb Z_p\) 上 Smith 标准形的极小子式刻画即得 \(\sum_{i=0}^{t-1}s_i=M_t\)，从而 \(s_{t-1}=M_t-M_{t-1}\)。\(\square\)

**注记（边界情形与特例）。**
* 定理 18A.2 适用于所有非 Wilson 素数 \(p>\max(d,|a_r|)\)（此时无条件有 \(w=1\)），也适用于任何已认证 \(c_p\ne 0\) 的 Wilson 素数或小素数（如 \(p=5,13\) 时 \(w=2\)）。若某假设情形出现 \(c_p=0\) 且存在中间零系数 \(a_m=0\)，则 \(\beta_{d-m}=a_m=0\) 会导致降秩（这是对平台 A 组末段一句话的修正，见 [18E](audit18.md)）。
* 对 \(1/2\) 对照多项式 \(P(X)=2X-1\)（\(d=1\)），\(p\ge 3\) 时虽不要求 \(p>2\) 之外的更大素数条件，但 \(c_p\in p\mathbb Z_p\) 直接给出 \(\beta_1(p)=2c_p-1\equiv -1\pmod p\) 及 \(\beta_0(p)=2\in\mathbb Z_p^\times\)，故在**每一个奇素数 \(p\ge 3\)**（含 \(p=3\) 及全体 Wilson 素数，甚至不依赖 \(c_p\ne 0\)）处 Smith 指数恒为 \((0,0)\)；而在 \(p=2\) 处 \(\beta_1(2)=2c_2-1\equiv 1\pmod 2\)、\(v_2(\beta_0(2))=1\)，Smith 指数为 \((0,1)\)。因此 \(\mathcal O_1(\widetilde{2X-1};F_p)\) 在**全部素数 \(p\ge 2\)** 处均无例外满秩。

## 3　有限验证摘要

[tensor18.py](tensor18.py) 读取 [local06.csv](local06.csv) 并以 [local06.py](local06.py) 提升精度，在**原整基 \((X^m Y^{d-m})\)** 中直接模 \(p^K\) 计算 Smith 标准形，独立核验了全部 15 个素数上 \(2X-1\) 的满秩性，以及 5 个二次、三次整多项式在非 Wilson 素数 \(p\in\{7,11,17,19\}\)（\(w=1\)）和 Wilson 素数 \(p\in\{5,13\}\)（\(w=2\)）上的 Smith 指数：

| 多项式 \(P(X)\) | 缺失项 | 非 Wilson 素数 (\(w=1\)) Smith 指数 | Wilson 素数 (\(w=2\)) Smith 指数 |
|---|---|---|---|
| \(2X-1\) | 无 | \((0,0)\)（\(p=2\) 为 \((0,1)\)） | \((0,0)\)（全部奇素数） |
| \(X^2-X-1\) | 无 | \((0,0,1)\) | \((0,0,1)\) |
| \(X^2-2\) | \(a_1=0\) | \((0,0,2)\) | \((0,0,3)\) |
| \(X^3+X^2-X+1\) | 无 | \((0,0,1,3)\) | \((0,0,1,3)\) |
| \(X^3-X-1\) | \(a_2=0\) | \((0,0,2,3)\) | \((0,0,2,4)\) |
| \(X^3-2\) | \(a_1=a_2=0\) | \((0,0,2,5)\) | \((0,0,3,7)\) |

同时符号验证了实端 \(P(\alpha)=0\implies\det\mathcal O_d(\widetilde P;F_{\infty,p})=0\) 且 \(\operatorname{corank}\mathcal O_2(\widetilde{(X-\alpha Y)^2};F_{\infty,p})=2\)。

## 4　超越性条件推论与严格边界

**条件命题 18A.3（跨地方等变比较推出 \(\gamma\) 超越）。** 设对某个满足 \(P(\gamma)=0\) 的非零整多项式 \(P\in\mathbb Z[X]\) 及某个满足定理 18A.2 条件的素数 \(p\)，存在一个定义在 \(\mathbb Q\) 上的有限维向量空间 \(V\)、其上的有理算子 \(T\)（或半群作用）以及保秩的实端与 \(p\) 进比较同构，使得 \(\mathcal O_d(\widetilde P;F_{\infty,p})\) 与 \(\mathcal O_d(\widetilde P;F_p)\) 分别为同一全局轨道向量组在 \(\mathbb R\) 与 \(\mathbb Q_p\) 上的标量扩张。则由定理 18A.1 与 18A.2 得同一全局矩阵的秩同时 \(\le d\) 与 \(=d+1\)，矛盾；从而 \(\gamma\) 必为超越数。

**严格逻辑边界：** 定理 18A.1–18A.2 是无条件成立的局部分析定理，但它们本身**不证明** \(\gamma\) 无理或超越。如 [18B](gevrey18.md) 将用单一纯整数序列对任意有限素数集 \(S\) 与任意次数 \(d\) 构造的显式反例所表明的，缺少上述跨地方全局比较对象时，实端降秩与 \(p\) 进满秩的并存不产生任何矛盾。
