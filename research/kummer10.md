# 10E　固定普通对数对象的下降与局部排除

## 1　一个对有理系数成立的下降引理

取有限 Galois 扩张 $K/\mathbb Q$，$G=\operatorname{Gal}(K/\mathbb Q)$，$W\in K^\times\otimes_\mathbb Z\mathbb Q$。对几乎所有素数 $p$，假定存在一个选定的 $p$ 进嵌入，算术 Frobenius 为 $\sigma$，使得
$$\log_p\left(\frac{1-p^{-1}\sigma}{1-p^{-1}}W\right)\in\mathbb Q_p.$$
括号内是乘法群张量空间上的线性作用。则 $W\in\mathbb Q^\times\otimes\mathbb Q$。

证明。去掉分歧素数和 $W$ 所有代表元及其共轭不为单位的素数。$\log_p$ 与分解群作用交换。在这些单位的有理张成空间上它单射，因为清分母后局部单位对数的核只有根单位。令 $T=(1-p^{-1}\sigma)/(1-p^{-1})$，它与 $\sigma$ 交换且可逆，因为 $\sigma$ 有限阶。局部有理性推出 $T(\sigma W-W)=0$，故 $\sigma W=W$。

由 [Chebotarev 密度定理](https://math.berkeley.edu/~apaulin/NumberTheoryNotes.pdf#page=36)，$H=\operatorname{Stab}(W)$ 与 $G$ 中每个共轭类相交。若 $H$ 真，则 $H$ 的所有共轭的并至多有 $1+[G:H](|H|-1)<|G|$ 个元素，矛盾。故 $W$ 是 $G$ 不变量。对任一代表取共轭平均，即是范数除以扩张次数，得到结论。

这一推论对不扭曲的 $\log_p(W)$ 也成立。不能直接推广到有代数系数的线性组合，因为系数本身也会受 Frobenius 作用。09B 的圆分傅里叶系数正是这种例子。

## 2　固定素数支持的可证伪模型

若试图用固定普通 Kummer 数据实现 $c_p=-\Gamma_p'(0)/(1-1/p)$，上节说明了一种需要检查的严格模型。允许有理平移，清分母后写成
$$a_0-b c_p+\sum_{\ell\le97\text{ 素数}}a_\ell\log_p\ell=0.$$
这里所有系数为整数，共 27 项。要求**同一组系数**在 $101,103,107,109$ 四处成立。若某个候选只要求几乎所有处成立但没有规定坏素数，不能用这四处的结果直接排除它。

[计算程序](kummer10.py) 与 [格证书](kummer10.json) 排除了非零解的系数绝对值全部不超过
$$95493881337983109959852473075402890297115501897402201.$$
这是有限高度与有限支持下的结论，没有对无限范围作外推。$b=0$ 也被纳入检验。

## 3　两条独立的模计算

各处用 $p^{180}$。第一条取 [06A](local06.md) 的 Dwork 递推 $d_0=1$，
$$d_j=d_{j-1}+(j-1)\cdots(j-p+1)d_{j-p},\qquad
c_p=\frac{p}{p-1}\sum_{j\ge1}\frac{d_j}j,$$
负下标项为零。取安全截断 $N=2^a$，使 $2^a(p-1)/p^2-2a-3\ge179$，此后该下界递增。使用循环数组并保留 $\lfloor\log_p N\rfloor$ 个保护位，详见 [原截断程序](local06.py)。第二条取 [09C](power09.md) 分盘展开，
$$c_p=-\frac1{p-1}\sum_{t=1}^{p-1}\left(\log_p t+
\sum_{j\ge1}\frac{(-1)^{j-1}p^j\mathcal B_j(0)}{jt^j}\right).$$
伯努利数赋值至少 $-1$，故 $j>362$ 余项足以忽略。普通对数从 $\log_p(t^{p-1})/(p-1)$ 计算。四组结果逐一在全部 180 位相等，保留的输出还显示了模 $p^3$ 的余数。

## 4　证书为何能排除关系

用中国剩余定理将四个线性同余合为模 $M=\prod p^{180}$ 的一条，记系数为 $(1,R_1,\ldots,R_{26})$。所有解的整数格由 $Me_0$ 和 $e_i-R_ie_0$ 张成，这里 $e_i$ 为标准基。证书记录一个行列式为 $\pm1$ 的整数变换。对变换后的基取精确 Gram–Schmidt 正交化。任意非零格向量投影到最后一个活跃正交方向后的长度至少为该基向量的正交长度。故若所有正交长度平方的向下取整最小值为 $g$，则 $27H^2<g$ 排除最大坐标绝对值至多 $H$ 的非零解。重放只做整数运算，不需要相信格约化的近似步骤。

## 5　与指数动机和算术张量几何的界限

[Fresán 与 Jossen 的指数动机讲义](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=283) 给出 Euler 常数的非分裂指数动机。根据 [普通周期轨道预印本](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)，应用该轨道结论需要一个相容呈现的系统及其实际的二进伽罗瓦作用。上面的下降引理只是对普通对数解释的检验。[10D](small10.md) 是一列变化的普通对数线性型，尚未给出所需的固定呈现。

若更强地假定来自定义在 $\mathbb Q$ 上、处处满足 Bloch–Kato 有限条件的 $\mathbb Q_2(1)$ 扩张，则标准 [Kummer 描述](https://www.math.ucla.edu/~jaswenberg/EulerSystemNotes.pdf#page=3) 给出 $H^1_f(\mathbb Q,\mathbb Q_2(1))=\mathbb Z^\times\otimes\mathbb Q_2=0$。在这样的极强假设下没有所需的非平凡平移。没有证明 Euler 指数动机满足这一假设，也不能用它排除允许坏素数的扩张。
