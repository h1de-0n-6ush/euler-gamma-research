# 07B　同一列有理导数的 2 进聚点全集

沿用 [07A](interpolation07.md) 的 $P_N,R_N$。记 $C=-\Gamma_2'(0)$。本篇证明
$$\boxed{\operatorname{Acc}_{\mathbb Q_2}(R_N)
=(C+8\mathbb Z_2)\ \cup\ (C+4+32\mathbb Z_2).}$$
由 [06A](local06.md) 的模 $2^{32}$ 整数计算 $2C\equiv3883981006$，有 $C\equiv7\pmod{32}$。所以也可写成 $7+8\mathbb Z_2$ 与 $11+32\mathbb Z_2$ 的并。实端只有一个极限 $\gamma$。这个结论完全针对所给的插值求导规则，未对 γ 的有理性作假设。

## 1. 控制半整数处的值与导数

置
$$t_n=d_n\binom{1/2}n,\qquad
L_n=\left.\frac{d}{ds}\log\binom sn\right|_{s=1/2}
=\sum_{j=0}^{n-1}\frac2{1-2j},\qquad
J_N=P_N'(1/2)/P_N(1/2).$$
对数导数只表示导数除以函数值。由 07A 的赋值，
$$v_2(t_{2k})=-k-v_2((2k)!),\qquad
v_2(t_{2k+1}/t_{2k})=2+v_2(k)\quad(k\ge1).$$
$t_1=0$。每个偶数项都比之前全部项的赋值更低，下一奇数项也不能抵消它。故 $P_{2k}(1/2)$ 和 $P_{2k+1}(1/2)$ 的赋值都等于 $v_2(t_{2k})$，所有分母非零。

## 2. 一致的局部递推

写
$$c_k=\frac{d_{2k+1}}{8d_{2k}},\quad
A_k=\frac{P_{2k}(1/2)}{t_{2k}},\quad
S_k=\frac{P'_{2k}(1/2)-L_{2k}P_{2k}(1/2)}{32t_{2k}}.$$
本篇 $c_k$ 与 07A 的 Laguerre 多项式不同。初值 $(c_0,A_0,S_0)=(0,1,0)$，并设
$$b_k=\frac{4c_k(1-4k)}{2k+1},\qquad
u_k=-\frac{4k-1}{(5-4k)(3-4k)(1+16c_{k-1})}\quad(k\ge1).$$
代入差分递推得
$$c_k=-\frac{k}{4k+1}\left(1-\frac{2(4k-1)c_{k-1}}{(2k-1)(1+16c_{k-1})}\right),$$
$$A_k=1+4ku_k(A_{k-1}+b_{k-1}),$$
$$S_k=ku_k\left(4S_{k-1}+\frac{2(k-1)A_{k-1}}{16(k-1)^2-1}
-\frac{c_{k-1}(5-4k)}{(2k-1)(3-4k)}\right).$$
核算时可用 $t_{2k-2}/t_{2k}=4ku_k,\ t_{2k+1}/t_{2k}=b_k$。由最后一奇数项的贡献得到
$$J_{2k}=L_{2k}+32S_k/A_k,\qquad
J_{2k+1}=L_{2k}+\frac{32S_k+8c_k/(2k+1)}{A_k+b_k}.$$
这些递推在局部只除以奇单位，可直接作模 $2^h$ 实验。

## 3. 值和差分同时成立的同余

令 $\mathcal L$ 为从非负整数到 $\mathbb Z_2$ 的 1-Lipschitz 函数环，即 $v_2(f(k)-f(l))\ge v_2(k-l)$。若函数恒取单位，其倒数仍在这个环。下文 $f\equiv g\bmod 2^e\mathcal L$ 指差除以 $2^e$ 后仍在该环，强于逐点同余。

$c,A,S$ 都在 $\mathcal L$。先看 $c$。两个正下标同时减一，差的下界仍保持，因为递推右侧只用整数运算及奇单位的逆。与下标 0 比较，递推外因子 $k$ 已保证下界。对 $A-1,S$ 依次同理。这也证明 $A-1\in4\mathcal L$，且 $b\in4\mathcal L$。使用移位时只在正下标上运算，乘以 $k$ 后在 0 补零仍在该环。

先模 2 得 $c_k\equiv k$，再模 4 得 $c_k\equiv-k+2k(k-1)$。须注意 $k(k-1)$ 逐点为偶数但除以 2 未必 1-Lipschitz。因而第二式不能随意改写。保留多项式项代入原递推，模 $8\mathcal L$ 得
$$c_k\equiv-k+4k^2+
2k(1+2k)\big[-(k-1)+2(k-1)(k-2)\big]\pmod{8\mathcal L}.$$
展开为 $k+2k^2+8k(k^3-3k^2+k+1)$，故 $c_k\equiv k(1+2k)$。另外 $S_k\equiv k(k-1)\pmod{2\mathcal L}$ 及 $A_k+b_k\equiv1\pmod{8\mathcal L}$，最后一式由 $u_k\equiv1$ 及 $c_k\equiv k$ 模 $2\mathcal L$ 得到。

恰有
$$L_{2k}=16\sum_{j=0}^{k-1}\frac{j}{1-16j^2}.$$
任一 $f\in\mathcal L$ 在一段长度 $2^h$ 的连续整数上的和被 $2^{h-1}$ 整除（$h\ge1$）。把前后半段配对后归纳即得，对长度为 $2^h$ 的整数倍也成立。把上式的被加项写成 $j+16j^3/(1-16j^2)$，得到
$$L_{2k}/8\equiv k(k-1)\pmod{16\mathcal L}.$$
由此
$$\boxed{J_{2k}/8\equiv k(k-1)\pmod{4\mathcal L},\qquad
J_{2k+1}/8\equiv5k^2-4k\pmod{8\mathcal L}.}$$

## 4. 恰好两个球

若 $k,l$ 同奇偶且不同，则 $k+l-1$ 为奇数，故
$$v_2(J_{2k}-J_{2l})=3+v_2(k-l).$$
所以 $m\mapsto J_{4m}/16$ 是进入 $\mathbb Z_2$ 的等距映射。在每个有限商上单射即满射，每个剩余类又能由任意大的下标实现。故 $J_{4m}$ 的聚点集恰为 $16\mathbb Z_2$。其余偶下标也落入此球。

对奇下标，若 $k$ 偶，$J_{2k+1}\in16\mathbb Z_2$。若 $k$ 奇，$5k^2-4k\equiv1\bmod8$，故 $J_{2k+1}\in8+64\mathbb Z_2$。对于 $k,l\equiv1\bmod4$，$5(k+l)-4$ 赋值恰为 1，因而
$$v_2(J_{2k+1}-J_{2l+1})=4+v_2(k-l).$$
由 $k=4m+1$ 得 $m\mapsto(J_{8m+3}-8)/64$ 也是进入 $\mathbb Z_2$ 的等距映射，覆盖第二个球。最后 $P_N'(0)/2\to C$，代入 $R_N$ 即得结论。

特别地 $J_0=0,\ J_3=-8/207$，从等距关系直接推出
$$R_{2^h}\longrightarrow C,\qquad R_{2^h+3}\longrightarrow C-4/207\qquad(\mathbb Q_2).$$
两条子列在实数端同时趋于 γ。这个现象与 γ 是否有理无关。它说明不能只凭同一整数点数据、相同的插值规则及实数收敛，就给半整数求导指定一个唯一的 2 进极限。

