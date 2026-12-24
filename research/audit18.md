> 中文 | [English](en/audit18.md)

# 18E　复核分歧、平台错误修正与检验边界

第十八轮在 Open Math OS Platform 上使用 **Kimi K3.1 Pro** 共完成 **12 个独立并行会话**：第一阶段 8 组专题研究（A 至 H）与第二阶段 4 组针对成品文稿 18A–18D 的独立对抗审查（I 至 L）。**12/12 均返回实际模型调用记录、完整正文与 `turn_complete` 事件。** 所有数学结论均经本地精确推导与 [tensor18.py](tensor18.py)、[gevrey18.py](gevrey18.py) 独立核验；不把平台意见或审查赞成票当作证明标准。

## 1　18A（高次对称幂 Dwork Frobenius 轨道与 Smith 不变量）

* **修正 A 组关于 \(c_p=0\) 的边界注记。** A 组正确给出了 \(\beta_{d-m}\) 精确赋值、行列式赋值与极小子式 Smith 公式 \(s_{t-1}=M_t-M_{t-1}\)，但在末段称“若 \(c_p=0\) 则 \(\beta_{d-m}=a_m\) 全为单位”。当存在中间零系数 \(a_m=0\) 时，\(c_p=0\) 会直接导致 \(\beta_{d-m}=0\) 而降秩。[18A](tensor18.md) 明确将定理前提固定为 \(c_p\ne 0\)（对非 Wilson 素数无条件有 \(w_p=1\)，且 [local06.csv](local06.csv) 认证 \(p=2,3,5,13\) 亦非零）。
* **采纳对抗审查 I 组的列集极小值修正。** I 组独立复算了全部 6 组多项式的 Smith 指数，证实定理 18A.1–18A.3 主体无误，但精准指出 18A.2(3) 中“对固定 \(K\) 最小值**唯一**在 \(J=\{0,\ldots,t-1\}\) 取到”不成立（如 \(t=2,K=\{0,1\}\) 时任一 \(J=\{0,j\}\) 均取到最小值 \(0\)）。[18A](tensor18.md) 已删除“唯一”，仅保留最小值由 \(J=\{0,\ldots,t-1\}\) 取到，不影响 \(M_t\) 与 Smith 公式。

## 2　18B（多素数 Gevrey-1 核、纯整数 \(\operatorname{Sym}^d\) 反例与有理约化）

* **集中纠错 C 组的五处代数漏洞。** C 组尝试证明多素数核 \(Z_S(t)\) 与有理约化，但连续出现五处错误：
  1. 误写 \(G_S=\prod_{p\in S}G_p\)（实际 \(G_S=e^t\prod_{p\in S}h_p\)，二者相差 \(e^{(|S|-1)t}\)）；
  2. 由此错断言对全部 \(q\in S\) 均有 \(v_q(a_n^{(S)})\ge\lceil n/2\rceil\)（[gevrey18.py](gevrey18.py) 在 \(S=\{3,5\}\) 显式否证：\(v_3(a_1)=0<1\)，\(v_5(a_{44})=10<22\)；正确下界由局部到全局拆分 \(G_S=G_q R_{S,q}\) 给出 \(\min_m(\lceil m/2\rceil+v_q((n-m)!))\)）；
  3. 误写 \(Z_S=(M-1)-G_S'\) 而非 \((M-1)+G_S-G_S'\)，导致 \(z_0=M-1-a_1\) 裂项至 \(M-1\) 而非 \(M\)；
  4. 误算 \(a_1^{(S)}=\sum(p^p-p)\)（漏掉 \(e^t\) 的导数项 \(+1\) 且错算 \(h_p'(0)=p^p-1\)）；
  5. 有理约化中未强加 \(g(0)=0\)，导致 \((1-\partial_t)(c_0)=c_0\) 破坏常数项唯一性。
  [18B](gevrey18.md) 给出了完全重写并经精确验证的证明。
* **修正 G 组的三处构造缺陷并升级为纯整数序列。** G 组在 \(\infty\) 与 \(q\) 两处采用了**不同公式**、将 \(\mathcal S_q(Z_S)\) 误写为 \(1\)（实际为 \(M\)，且 \(Z_S/M\) 非整系数），并错取 \(\beta=-\xi\)（正确符号为 \(+\xi\)）。[18B 定理 18B.2](gevrey18.md) 通过整幂级数因子 \(u(t)\in\mathbb Z[[t]]\) 构造出单一纯整数序列 \(k_n^{(S)}\in\mathbb Z\) 与单一统一矩阵公式，彻底消除上述三处缺陷。
* **采纳对抗审查 J 组的三项收紧。** J 组独立验证了 18B.1、18B.3 与 \(C_d=d\prod_{p\mid d}p\) 在素数幂 \(p^e\mid d\) 及 \(p=2\) 时的整性，并指出 18B.2 须显式补全一般正有理数 \(a/b\) 的构造（\(u(t)=\frac{1+at}{1+bt}\)）、明确 \(X^d-D\) 不可约性前提，并在第四节注明 Dwork 核 \(\Theta_a\) 的参数条件 \(a=b-1/p\)。[18B](gevrey18.md) 已全部采纳。
* **保留 D 组关于汇合极限破坏 \(E\)-函数与 \(G\)-函数假设的严谨综述**，将其整理为 18B 第四节对照表。

## 3　18C（Stokes–中心连接矩阵与 \(1/2\) 对照排除）

* **纠正 E 组的整函数单值错误与微分 Galois 群维数错误。** E 组误称整函数 \(F(z)=e^z\operatorname{Ein}(z)\) 与 \(\operatorname{Ein}(z)\) 绕 \(z=0\) 具有非平凡单值 \(+2\pi i e^z\) 与 \(+2\pi i\)（实际上二者均为整函数，单值恒等；真正携带 \(M_0=I+2\pi i E_{13}\) 的是解列 \(v_3=(1,0,\log z)^T\)），同时误将 \(W\)-系统与 \(u_r\)-系统的全局微分 Galois 群维数多算了一维。
* **采纳 F 组对“Borel 极点平移”谬误的纠错。** F 组正确指出乘以整函数 \(e^{\delta s}\) 不会移动 \(\Gamma(1+s)\) 的 \(s\)-极点、Stirling 余项的 \(2\pi i\mathbb Z\setminus\{0\}\) 极点或 \(W(x)\) 的 \(t=-1\) 极点。[18C](stokes18.md) 明确收回该错误说法，改以精确的 **Stirling 指数型极限** \(\lim_{s\to+\infty}(\log(e^{\delta s}\Gamma(1+s))-s\log s)/s=-1+\delta\) 替代。
* **采纳对抗审查 K 组的修正，并独立纠正 K 组对纯 \(W\)-系统全局群的误判。** K 组确认定理 18C.1 的符号、\(\gamma\)-中心化子消去与反时针定向恒等式全部无误，捉出 18C 第二节表中的复制笔误 \(\operatorname{St}_\pi=I-2\pi i E_{13}\)（应为 \(I-2\pi i E_{12}\)），并确认 \(u_r\) 系统的全局群为三维 \(\mathbb G_a^2\rtimes\mathbb G_m\)（而非 \(\mathbb G_a^3\rtimes\mathbb G_m\)）。同时我们独立复核发现，K 组将纯 \(W\)-系统的全局群误写为 \(\mathbb G_a^2\rtimes\mathbb G_m\)：因方程 \(W'-W=-1/z\) 的 Picard–Vessiot 域 \(\mathbb C(z)(e^z,W)\) 仅由两个函数生成且不含 \(\log z\)，其超越次数至多为 \(2\)，故纯 \(W\)-系统的局部（\(\infty\) 处）与全局微分 Galois 群均为二维 \(\mathbb G_a\rtimes\mathbb G_m\)。[18C](stokes18.md) 已修正全部表格项并补明定向与结论适用范围。

## 4　18D（欧拉指数动机 Galois 群与 \((1,e^{-z},\operatorname{Ein}(z))\) 联立测度）

* **采纳对抗审查 L 组对 18D.1（源自 B 组）两处表示论错误的纠正。** B 组将 \(\rho_{E_\gamma}(t,u)=\bigl(\begin{smallmatrix}1&u\\0&t\end{smallmatrix}\bigr)\) 的群律误写为 \((ts,u+tv)\)（直接矩阵乘法给出 \((ts,v+us)\)），并将对偶阵 \(\rho_{E_\gamma^\vee}=\bigl(\begin{smallmatrix}1&0\\-u/t&t^{-1}\end{smallmatrix}\bigr)\) 按行而非按列读取，写错了 \(\operatorname{Sym}^d(\rho_{E_\gamma^\vee})\) 的基作用。L 组捉出这两处错误，并独立验证了定理 18D.3 的精确双变量 Laplace 渐近常数 \(\frac{\sqrt\pi e^{-1/2}}{2n^{3/2}4^n n!}\) 与推论 18D.4 的无条件联立逼近指数 \(3+\varepsilon\)。[18D](tannaka18.md) 已修正 18D.1 并明写 18D.2 的周期向量 \((1,\gamma)\)。
* **否证 H 组的非对称 Rodrigues 构造并纠正其联立测度误判。** H 组提出 \(P_{n,m}(t)=\frac1{n!}\frac{d^n}{dt^n}(t^{n+1}(1-t)^m)\)（\(0<m<n\)）并声称得到 \(H_n^{-2+o(1)}\)，存在四处致命错误：（i）积分 \(R_{n,m}(z)=\int_0^1 Q_{n,m}(t)(1-e^{-zt})\,dt\) 缺少 \(1/t\) 因子，根本不含 \(\operatorname{Ein}(z)\)；（ii）补回 \(1/t\) 后 \(\int_0^1 \frac{Q_{n,m}(t)-Q_{n,m}(0)}t\,dt\) 具有分母 \(\operatorname{lcm}(1,\ldots,m)\)，故 \(A_{n,m}(1)\) 非整数；（iii）因 \((1-t)^m\) 在 \(t=1\) 仅 \(m<n\) 阶消失，\(n\) 次分部积分的边界项**不消失**，在 \(n=2,m=1\) 处即有 \(P_{2,1}^{\mathrm H}(t)=3t-6t^2\) 且 \(\int_0^1(3t-6t^2)\,dt=-1/2\ne 0\)，故 \(R_{n,m}(z)=O(z^{n+1})\) 彻底不成立；（iv）H 组第三节误称定量 Siegel–Shidlovskii 不能推出 \((\gamma,\delta)\) 的联立逼近测度，而令 \((h_0,h_1,h_2)=(-p,-r,q)\) 即可三行导出无条件推论 18D.4。

## 5　检验边界总结

本轮所有有限脚本（[tensor18.py](tensor18.py)、[gevrey18.py](gevrey18.py)）已纳入 `replay.py irregular` 组并逐行核对。全部结果均为未经同行评审与 Lean 形式化验证的研究草稿；**目前仍未证明欧拉常数 \(\gamma\) 的无理性或超越性。**
