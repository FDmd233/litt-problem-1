# R6：全部 balanced cyclic 族的正密度线性窗口定理

> Archival research draft, substantially AI-assisted, not independently refereed. See the [repository disclosure](../../../AI_ASSISTANCE.md). References to original-package scripts do not imply those scripts are included here.

2026-11-19。本稿加强 cyclic_descent.md 的 Theorem A：不仅有限分母素数迫使代数，连 $`\omega(p)`$-整性也迫使代数；每条超越解在一个正密度算术级数上的前 $`m^2p`$ 项必暴露分母。整数差、抵消参数和终止分支均在证明中处理。一般不可约情形还能使障碍素数级数独立于初值。

## 1. 定理

令 $`m\ge2`$、$`c\in\mathbb Q^\times`$、$`\alpha_1,\ldots,\alpha_m\in\mathbb Q`$，取

```math
 L=D^m-cP(\theta),\qquad
 P(T)=\prod_{i=1}^m(T+m\alpha_i),\qquad \theta=zD,
 \quad D=d/dz.                                         \tag{1}
```

其最高导数系数为 $`1-cz^m`$，故0为普通点。令 $`g=Y'/Y`$、$`Y(0)=1`$；对应的普通标量方程为 cyclic_descent.md 中阶数 $`m-1`$ 的对数导数方程。

置

```math
 N=\operatorname{lcm}
     \bigl(m,\operatorname{den}(\alpha_1),\ldots,
                           \operatorname{den}(\alpha_m)\bigr).
```

**定理 A。** 对任意有理初值所给出的超越线性解 $`Y`$，存在一个单位剩余类 $`r\bmod N`$，使每个充分大的 $`p\equiv r\bmod N`$ 都在 $`Y`$ 的某个次数 $`\le mp-1`$ 处出现非 $`p`$-整系数。

对任意有理初始 jet 所给出的超越对数导数解 $`g`$，存在这样的剩余类，使每个充分大的 $`p\equiv r\bmod N`$ 都在次数

```math
          \le (m^2-m+1)p+m-3 \ \le m^2p                \tag{2}
```

处出现非 $`p`$-整系数。例外素数仅有有限个；该剩余类的素数具有自然密度 $`1/\varphi(N)`$。

因此，若 $`\omega(p)/p\to\infty`$，并且 $`Y`$ 或 $`g`$ 对几乎所有 $`p`$ 的前 $`\omega(p)`$ 项均 $`p`$-整，则该解代数。

**定理 B：初值无关的版本。** 若下述零分支

```math
 F_0(x)={}_mF_{m-1}
 \left(\alpha_1,\ldots,\alpha_m;
                    1/m,2/m,\ldots,(m-1)/m;x\right)     \tag{3}
```

非代数，则定理 A 中用于 $`g`$ 的剩余类可以只依赖方程。对于每个有理初始 jet，均有同一个剩余类上的 (2)；因而这些 $`g`$ 全部超越。

特别地，在 $`m\alpha_i\notin\mathbb Z`$ 的不可约情形，若底层超几何单值无限，(3) 非代数，故定理 B 适用。该不可约族的有限/无限单值精确分类见同包分类稿；本稿的定量证明不依赖分类细节。

## 2. Christol 的一个有限窗口后果

设

```math
 F(x)=\sum_{n\ge0}b_nx^n,\qquad
 b_n=\frac{\prod_{i=1}^q(\gamma_i)_n}
             {\prod_{j=1}^q(\beta_j)_n},                 \tag{4}
```

其中各参数属于 $`\mathbb Q\setminus\mathbb Z_{\le0}`$，且底参数为正。令 $`N`$ 是公共分母。用 $`\langle x\rangle\in(0,1]`$ 表示模整数的代表，定义 Christol 次序

```math
 x\preceq y\iff
 \langle x\rangle<\langle y\rangle
 \quad\text{或}\quad
 \bigl(\langle x\rangle=\langle y\rangle,\ x\ge y\bigr).
```

对 $`1\le A\le N`$、$`(A,N)=1`$，置

```math
 \xi(A,x)=\#\{i:A\gamma_i\preceq x\}
           -\#\{j:A\beta_j\preceq x\}.                  \tag{5}
```

Christol 判据断言：$`F`$ 全局有界当且仅当全部 $`\xi(A,x)\ge0`$。
这里整数差参数也允许；相等分数部分时的逆向实数排序不可删除。

**引理 2.1。** 若 (4) 不全局有界，则存在固定 $`A`$ 和一个底参数 $`\beta_*`$，使每个充分大的
$`p\equiv A^{-1}\bmod N`$ 上，都存在 $`1\le n_p\le p`$ 满足

```math
                         v_p(b_{n_p})<0.              \tag{6}
```

若底参数中唯一的整数是1，则可取 $`n_p<p`$。

**证明。** 某个 $`\xi(A,x)`$ 为负。按 Christol 次序排列有限参数集，第一次出现负值的事件必包含一个底参数，所以可固定 $`\beta_*`$ 使

```math
                         \xi(A,A\beta_*)<0.            \tag{7}
```

对每个参数 $`\gamma`$ 及上述剩余类内的大素数，令
$`\rho_p(\gamma)\in\{0,\ldots,p-1\}`$ 是 $`-\gamma\bmod p`$ 的代表。准确公式为

```math
                 \rho_p(\gamma)=p\langle A\gamma\rangle-\gamma.
                                                               \tag{8}
```

它是整数，因为 $`pA\equiv1\bmod N`$。对固定的非整数参数，$`p`$ 足够大时右侧位于 $`[0,p-1]`$；对正整数参数，它就是 $`p-\gamma`$。

这些 $`\rho_p`$ 的排序恰是 Christol 次序：不同分数部分之间的间距至少 $`1/N`$，乘 $`p`$ 后超过全部固定参数差；相等分数部分时，(8) 按 $`-\gamma`$ 排序。因此

```math
 \rho_p(\gamma)\le\rho_p(\beta_*)
             \quad\Longleftrightarrow\quad
                       A\gamma\preceq A\beta_* .        \tag{9}
```

取 $`n_p=\rho_p(\beta_*)+1\le p`$。长度至多 $`p`$ 的 Pochhammer 乘积中至多有一个 $`p`$ 因子；若有，它就是

```math
                 \gamma+\rho_p(\gamma)
                       =p\langle A\gamma\rangle.
```

其赋值恰为1，因为 $`\langle A\gamma\rangle`$ 的分子、分母均为固定的非零整数，并且 $`p`$ 足够大。故

```math
 v_p(b_{n_p})
  =\#\{i:\rho_p(\gamma_i)<n_p\}
    -\#\{j:\rho_p(\beta_j)<n_p\}
  =\xi(A,A\beta_*)<0.                                   \tag{10}
```

若底参数唯一整数为1，所有整数顶参数都为正整数，因而至少为1。在 $`x=A`$ 处，所有顶、底参数均已被 (5) 计入，故 $`\xi(A,A)=0`$。所以负值见证不可能是 $`\beta_*=1`$，必为非整数。此时 $`\langle A\beta_*\rangle<1`$，由 (8) 得大素数上 $`n_p<p`$。证毕。

这实际上是 Christol 原文 Proposition1 反向证明的定量内容；这里将有界窗口和剩余类明确写出。整数参数抵消不需要另作猜测，因为 (9) 已完整保留其先后次序。

### 一个说明整数差为何不能省略的例子

对

```math
 F(x)=\sum_{n\ge0}
        \frac{(1/2)_n^2}{(3/2)_n(1)_n}x^n
```

只比较分数部分会遗漏障碍。在 Christol 次序中，$`3/2\prec1/2`$，所以有一个负跳跃。每个大奇素数取 $`n=(p-1)/2`$，底部 $`(3/2)_n`$ 已含一个 $`p`$，两个顶部 $`(1/2)_n`$ 都尚未含 $`p`$，于是 $`v_p(b_n)=-1`$。本稿的引理涵盖这类可约/抵消参数。

## 3. 将坏系数放回原普通点

每个线性解唯一分解为

```math
 Y(z)=\sum_{j=0}^{m-1}C_jz^jF_j(cz^m),                  \tag{11}
```

其中

```math
 F_j(x)=\sum_{n\ge0}b_{j,n}x^n,\qquad
 b_{j,n}=
 \frac{\prod_{i=1}^m(\alpha_i+j/m)_n}
      {\prod_{\ell=1}^m((j+\ell)/m)_n}.                 \tag{12}
```

底参数正，恰有一个整数1，其余模整数的分数部分互异。各 $`F_j`$ 的标准超几何算子在0的局部指数互异模整数，且均为有理数；因此0处局部单值有限阶。

若某个顶参数是非正整数，则该分支终止，是多项式，不能成为超越分支。其余分支符合引理2.1的全部参数假设。

若 $`Y`$ 超越，至少一个活跃分支 $`C_j\ne0`$ 的 $`F_j`$ 超越。否则有限个代数分支的和仍代数。Lam–Litt Proposition5.2.2 与其0处有限单值说明这个 $`F_j`$ 不可能全局有界。引理2.1因此给出一个固定剩余类，以及每个充分大的该类素数上的

```math
                    1\le n_p<p,\qquad v_p(b_{j,n_p})<0.
```

再排除 $`C_jc`$ 的有限个分母及分子素数，(11) 在指数
$`j+mn_p`$ 的系数恰为 $`C_jc^{n_p}b_{j,n_p}`$，没有其他分支混入。因此该系数非整，而

```math
                      j+mn_p\le mp-1.                 \tag{13}
```

这证明线性结论。若 $`Y(0)=1`$，则 $`C_0=1`$ 恒定。因此只要 $`F_0`$ 非代数，就始终可使用零分支的同一个 Christol 见证，剩余类与任何初始 jet 无关。

## 4. 整个伴随模的幂零：直接 Ore 算子证明

这里不从某一个分支是 G-函数推断整个任意阶消去算子为 G-算子，也不需要外加几何实现。

取 $`p\nmid m`$，排除参数分母。模 $`p`$ 在微分算子环
$`K\langle D\rangle`$、$`K=\mathbb F_p(z)`$ 中取循环微分模

```math
                 M=K\langle D\rangle/
                             K\langle D\rangle L,
                 \qquad y=[1].
```

因 $`L`$ 的最高导数系数 $`1-cz^m`$ 在 $`K`$ 中非零，
$`y,Dy,\ldots,D^{m-1}y`$ 为基。$`D`$ 是 $`M`$ 上的连接算子，其 $`p`$ 次幂为 $`K`$-线性曲率算子。

由 $`D\theta=(\theta+1)D`$ 得

```math
 D^mP(\theta)=P(\theta+m)D^m.
```

结合模关系 $`D^my=cP(\theta)y`$，归纳得到

```math
                 D^{km}y=
                 c^k\prod_{\ell=0}^{k-1}P(\theta+\ell m)y.
                                                               \tag{14}
```

取 $`k=p`$。每个 $`m\alpha_i\bmod p`$ 属于 $`\mathbb F_p`$，且
$`\ell m`$ 跑遍 $`\mathbb F_p`$，所以

```math
 \prod_{\ell=0}^{p-1}P(\theta+\ell m)
 =\prod_{i=1}^m\prod_{\ell=0}^{p-1}
                   (\theta+m\alpha_i+\ell m)
 =(\theta^p-\theta)^m.
```

Weyl 代数恒等式

```math
                    \theta^p-\theta=z^pD^p
```

以及 $`z^p,D^p`$ 的交换性给出

```math
                  D^{mp}y=c^pz^{mp}D^{mp}y.
```

因此

```math
                     (1-cz^m)^pD^{mp}y=0,
                     \qquad D^{mp}y=0.                 \tag{15}
```

$`D^{mp}`$ 与 $`D`$ 交换，故它也杀死全部基元素。因此

```math
                            \boxed{\Psi_p^m=0}          \tag{16}
```

在整个循环模上成立。通常标量解的伴随系统是其对偶；曲率在对偶下取负转置，所以同一幂零指数界对所用伴随系统成立。这一证明适用于所有 balanced 参数，包括可约和终止情形。

## 5. 从有限的 g 系数窗口提升到 Y

令

```math
 R_j=\frac{Y^{(j)}}Y,\quad R_0=1,\quad
 R_{j+1}=R_j'+gR_j .
```

对阶数 $`m`$ 的伴随系统，正规化射影坐标为
$`R_1,\ldots,R_{m-1}`$。若 $`g`$ 整至次数 $`N_g`$，则这些坐标均整至

```math
                            N_v=N_g-(m-2).              \tag{17}
```

这是固定次求导造成的全部损失；乘法不损失已知精度。

R5 projective_linear_bridge.md 的 Theorem B 说：当曲率满足
$`\Psi_p^e=0`$，射影坐标整至 $`N_v\ge p-1`$ 时，归一化线性提升整至

```math
 M=\min\left\{p^2-1,\quad
       p-1+\left\lceil\frac{N_v-p+1}{e}\right\rceil\right\}.
                                                               \tag{18}
```

由 (16) 可取 $`e=m`$。现在取

```math
 N_g=(m^2-m+1)p+m-3,\qquad
 N_v=(m^2-m+1)p-1.
```

则 (18) 中的第二项恰为 $`mp-1`$。当 $`p\ge m`$ 时，
$`p^2-1\ge mp-1`$，故 $`M=mp-1`$。

若 $`g`$ 超越，则 $`Y`$ 不可能代数，因为代数函数的对数导数代数。第3节已在一个固定算术级数上给出 $`Y`$ 前 $`mp-1`$ 项的非整系数。所以在这些素数上，$`g`$ 不可能整至 $`N_g`$。这证明 (2)。

当 $`F_0`$ 非代数时，第3节的线性障碍对任何初始 jet 都成立，因此同样的反证适用于所有 $`g`$，不用先假设 $`g`$ 超越。它们都具有正密度分母素数；Eisenstein 定理使它们全部超越。这证明定理 B。

## 6. 不可约族的方程统一性

当 $`m\alpha_i\notin\mathbb Z`$ 时，顶、底参数没有整数差，底层超几何单值表示不可约。映射 $`x=cz^m`$ 给有限指数的拉回单值子群。

若拉回后的任一个非零线性解代数，其单值轨道在该有限指数子群下有限，从而在全群下也有限。不可约性使该有限轨道的线性张成是整个解空间，于是全群有限。因此在该情形：

* 有限单值：全部线性解及其对数导数代数；
* 无限单值：$`F_0`$ 非代数，所有有理初始 jet 的对数导数都在同一个素数剩余类上的前 $`m^2p`$ 项暴露分母。

这比只对每个初值分别选一个素数集合更强。Beukers–Heckman 的精确 interlacing 判据及其 $`m`$ 等分区间写法由同包分类稿给出。

## 7. 引用和范围

1. [Christol, Fonctions hypergéométriques bornées](https://www.numdam.org/item/GAU_1986-1987__14__A4_0.pdf)，Proposition1，印刷 pp.7–8。其反向证明已选择算术级数并在小于等于 $`p`$ 的指数找到非整系数。
2. [Delaygue–Rivoal–Roques, arXiv:1309.5902](https://arxiv.org/pdf/1309.5902)，§1 的 Proposition 1、Theorem A 及其次序定义，明确包含整数差参数；后附 Remark 说明 Christol 的原始假设。我们的分支也满足原始 balanced、底整数1和整数参数至少1的条件。
3. [Lam–Litt, arXiv:2501.13175](https://arxiv.org/pdf/2501.13175)，Proposition5.2.2，印刷 p.25。它仅在这里对显式标准分支使用；不是直接用于任意普通点。
4. [R5 projective_linear_bridge.md](../prior_selected/R5_projective_linear_bridge.md)，Theorem B：有限射影精度向有限线性精度的转移。
5. 同包 cyclic_descent.md：循环分支分解、普通标量方程和全整提升。

新的组合步骤是将 Christol 的算术级数有限证书放回原普通点，再用全模幂零的直接恒等式和有限精度射影提升得到 (2)。结论覆盖全部 balanced cyclic 参数；一般有理 ODE 和任意普通点的非共振 Gauss 例仍未得到这种分支分解。
