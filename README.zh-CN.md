# Litt 问题 1 的算术结果：Painlevé II 特殊族与 Liouvillian 情形

**Zhijie He · 研究预印本 · 2026**

本仓库包含两项与 Litt 问题 1 相关的不同结果。两者均不声称解决原题的一般情形。

## 一、零初值 Painlevé II 族

研究方程
\[
y''=2y^3+ty+A,\qquad y(0)=y'(0)=0.
\]

对每个素数 $p>3$，论文将首个可能的分母障碍写成参数 $A$ 的显式多项式：
\[
H_p(A)=C_p A\prod_{j=1}^{\lfloor p/6\rfloor}(A^2-9j^2),
\]
其中 $C_p\in\mathbb F_p^\times$ 有明确公式。

对既约有理参数 $A=a/b$，当 $b\ge3$ 时，充分大的首障碍素数由模 $3b$ 的有限个剩余类决定；当 $b=2$ 时由模 $6$ 的剩余类决定。论文给出相应的自然密度，并证明该零初值族中的有限分母分类。

- [论文 PDF](paper/main.pdf)
- [LaTeX 源码](paper/main.tex)
- [首障碍精确核验](verification/verify_pii_obstruction.py)
- [素数同余分类核验](verification/verify_prime_sieve.py)

有限计算用于检查具体实例及程序实现；全称的素数结论由论文证明。

## 二、Liouvillian 微分芽

第二篇论文在 Liouvillian 假设下，证明 Litt 问题 1 的有限分母蕴含代数性结论，适用于任意阶的普通有理常微分方程。

其结构性结果针对全局有界的 Laurent–Puiseux 微分芽。论文通过有限 Puiseux 下降，在特定的非平凡代数闭微分中间域中构造一阶仿射微分方程，再利用 G-函数微分模的全局幂零性以及 Bost 关于可解中性结构群平坦主丛的定理完成论证。

- [论文 PDF](liouvillian/main.pdf)
- [完整 LaTeX 源码](liouvillian/main.tex)
- [引用元数据](liouvillian/CITATION.cff)

这只解决了 Liouvillian 特殊情形，并未证明任意普通有理 ODE 的有限分母蕴含代数性。

## 既有工作与适用范围

Painlevé II 论文区分了本文的首障碍多项式、经典有理解分类，以及 Yablonskii–Vorob'ev 多项式的模素数同余结果。[文献对照](PRIOR_ART.md)记录了相关来源及比较边界。

## 复现

安装 Python 3、TeX Live 和 latexmk 后执行：

~~~sh
make verify
make pdf
make liouvillian-pdf
~~~

核验目标会在普通和优化 Python 模式下运行两项精确算术程序，然后检查 SHA-256 清单。GitHub Actions 会重新编译论文并更新 PDF 与清单。

## 引用与 AI 使用披露

- [Painlevé II 引用元数据](CITATION.cff)
- [Liouvillian 论文引用元数据](liouvillian/CITATION.cff)
- [AI 使用披露](AI_ASSISTANCE.md)

AI 工具实质性参与了数学探索和证明草拟，相关贡献已如实披露；署名作者对数学内容负责。
