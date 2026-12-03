# Full classification of algebraic initial jets in the balanced cyclic family

> Archival research draft, substantially AI-assisted, not independently refereed. See the [repository disclosure](../../../AI_ASSISTANCE.md). References to original-package scripts do not imply those scripts are included here.

For arbitrary rational parameters, the complete answer is the finite branch test in Section 8: determine which standard branches $`F_j`$ are algebraic, and set the Bell coordinate $`C_j`$ equal to zero for every other branch. If $`F_0`$ is not algebraic there are no algebraic rational initial jets. If $`F_0`$ is algebraic and exactly $`k`$ of the $`m`$ branches are algebraic, the algebraic initial jets form an explicitly parametrized copy of affine space $`\mathbb A^{k-1}`$.

Sections 1–7 give a simpler parameter-only version under $`m\alpha_i\notin\mathbb Z`$: the outcome is then all initial jets or none, decided by an equal-interval test.

## 1. A finite parameter test, independent of the initial jet

Let

```math
L=D^m-c\prod_{i=1}^m(\theta+m\alpha_i),
\qquad m\geq2,\quad c\in\mathbb Q^\times,\quad
\alpha_i\in\mathbb Q,
```

and assume

```math
m\alpha_i\notin\mathbb Z\quad(1\leq i\leq m).
\tag{1.1}
```

Write

```math
N=\operatorname{lcm}(m,\operatorname{den}(\alpha_1),\ldots,
\operatorname{den}(\alpha_m)).
```

For a nonintegral real number $`x`$, let $`\{x\}\in(0,1)`$ denote its fractional part. Define the following finite test:

> For every $`\Delta\in(\mathbb Z/N\mathbb Z)^\times`$, each open interval
>
> ```math
> \left(\frac{k-1}{m},\frac{k}{m}\right),\qquad 1\leq k\leq m,
> ```
>
> contains exactly one of the $`m`$ numbers $`\{\Delta\alpha_i\}`$, counted with multiplicity.

By (1.1), none of the tested numbers lies on an endpoint.

**Classification theorem.**

- If the test holds, every solution of $`LY=0`$ is algebraic. In particular every rational initial jet for its ordinary logarithmic-derivative equation gives an algebraic solution $`g=Y'/Y`$.
- If the test fails, no nonzero solution of $`LY=0`$ is algebraic. Every rational initial jet for the logarithmic-derivative equation gives a transcendental $`g`$ with infinitely many denominator primes.

Thus, in this nonresonant family, the algebraic/transcendental alternative is determined by the parameters alone. It does not depend on the rational initial jet.

The adjective “nonresonant” here means precisely (1.1), namely absence of integral differences between an upper parameter and a lower parameter in the descended hypergeometric equation. It is not a claim that all local exponents of $`L`$ differ nonintegrally.

## 2. The descended hypergeometric equation and its irreducibility

Consider

```math
\mathcal H=
\prod_{\ell=1}^m\left(\theta_t+\frac{\ell}{m}-1\right)
-t\prod_{i=1}^m(\theta_t+\alpha_i).
\tag{2.1}
```

Its lower parameters, including the implicit final $`1`$, are
$`(1/m,2/m,\ldots,1)`$.
Condition (1.1) is equivalent to

```math
\alpha_i-\ell/m\notin\mathbb Z
\quad\text{for all }i,\ell.
```

The hypergeometric monodromy group $`G\subset\operatorname{GL}_m(\mathbb C)`$ is therefore irreducible. This is the combination of Beukers–Heckman Proposition 3.2 and Proposition 3.3.

Under $`t=cz^m`$, one has $`\theta_t=\theta/m`$ and

```math
\prod_{\ell=1}^m(\theta+\ell-m)
=\theta(\theta-1)\cdots(\theta-m+1)=z^mD^m.
```

Consequently the pullback of (2.1), after removing the common factor $`z^m/m^m`$, is exactly $`L`$.

Over the complements of $`0,1,\infty`$ and their preimages, this is a finite étale cover of degree $`m`$. Its monodromy image $`H`$ has finite index, at most $`m`$, in $`G`$. The extension of $`L`$ over the ordinary point $`z=0`$ does not change this conclusion.

## 3. One algebraic solution after the cover forces finite monodromy

Suppose a nonzero solution $`Y`$ of $`L`$ is algebraic. At an ordinary complex base point, let $`v`$ be its vector in the solution space. Its orbit $`H\cdot v`$ is finite, because an algebraic function and all its derivatives have only finitely many analytic branches.

Take finitely many left coset representatives $`g_1,\ldots,g_d`$ for $`H`$ in $`G`$. Then

```math
G\cdot v=\bigcup_{j=1}^d g_j(H\cdot v)
```

is finite. Its linear span is nonzero and $`G`$-invariant, so irreducibility makes that span the whole solution space. The action of $`G`$ on this finite orbit is faithful: an element fixing every vector of the orbit fixes its span. Hence $`G`$ is finite.

Conversely, finite monodromy for a regular-singular equation implies algebraicity of every solution. After a finite cover killing monodromy, the regular-singular local expansions extend meromorphically at all punctures; on the resulting compact algebraic curve the solutions are meromorphic algebraic functions.

We have proved

```math
\exists\,Y\ne0\text{ algebraic for }L
\quad\Longleftrightarrow\quad
G\text{ finite}
\quad\Longleftrightarrow\quad
\text{every solution of }L\text{ is algebraic}.
\tag{3.1}
```

In particular the $`m`$ standard branches in cyclic_descent.md are simultaneously algebraic or simultaneously transcendental.

## 4. Reduction of Beukers–Heckman to equal intervals

Beukers–Heckman Theorem 4.8 says that the irreducible rational hypergeometric group is finite exactly when the exponentials of the upper and lower parameters interlace on the unit circle after every cyclotomic Galois automorphism.

The lower exponentials here are all $`m`$-th roots of unity. Multiplication of the parameters by a unit $`\Delta\bmod N`$ permutes this set. Strict interlacing is therefore equivalent to putting exactly one upper fractional part in each open interval between consecutive points of the fixed $`m`$-division grid.

This is precisely the finite test in Section 1. Together with (3.1), it proves the linear part of the classification.

Primary source: F. Beukers and G. Heckman, *Monodromy for the hypergeometric function* $`{}_nF_{n-1}`$, Inventiones Mathematicae 95 (1989), 325–354, Propositions 3.2–3.3 and Theorem 4.8:
<https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf>.

## 5. The logarithmic-derivative assertion has no projective-character gap

For any rational initial jet of the logarithmic-derivative equation, normalize the associated linear solution by $`Y(0)=1`$. The proof of cyclic_descent.md, Theorem A, established the stronger implication

```math
g\text{ has finite denominator support}
\quad\Longrightarrow\quad
Y\text{ has finite denominator support}
\quad\Longrightarrow\quad
Y\text{ is algebraic}.
\tag{5.1}
```

If the test holds, every $`Y`$ is algebraic and therefore $`g=Y'/Y`$ is algebraic.

If the test fails, (3.1) says that this normalized $`Y`$ cannot be algebraic. Equation (5.1) then says that $`g`$ has infinitely many denominator primes. It is consequently transcendental by Eisenstein's theorem.

Equivalently, if one starts by supposing that $`g`$ is algebraic, Eisenstein first supplies finite denominator support for its rational Taylor series, and (5.1) would force $`Y`$ algebraic, a contradiction.

This avoids an unjustified shortcut. Regular singularities and rational local exponents alone do not make a rank-one character on a positive-genus finite cover finite; a holomorphic differential on that cover can have nontrivial periods. No such assertion is needed here.

## 6. The branch $`F_0`$ supplies one obstruction for every initial jet

With $`Y(0)=1`$, the coefficient decomposition is

```math
Y(z)=F_0(cz^m)+\sum_{j=1}^{m-1}C_jz^jF_j(cz^m).
```

The coefficient of the $`F_0`$ branch is always exactly one. If the finite test fails, $`F_0`$ is transcendental by Section 3. Every coefficient of $`Y`$ whose degree is divisible by $`m`$ is supplied only by $`F_0`$, independently of $`C_1,\ldots,C_{m-1}`$.

Therefore any arithmetic-progression denominator obstruction constructed for $`F_0`$ is uniform over all rational initial jets. The coefficients of the initial jet may enlarge the finite excluded prime set, but cannot change this branch or cancel its coefficients. The finite-prefix transfer to $`g`$ is treated in quantitative_cyclic.md.

Combining that proof with the present classification gives the following quantitative form. If the finite test fails, there is a reduced residue class $`a\bmod N`$, depending only on the equation, such that for every rational initial jet and every sufficiently large prime $`p\equiv a\bmod N`$, at least one of $`g_0,\ldots,g_{m^2p}`$ is nonintegral at $`p`$. The residue class is uniform in the jet; only the finite exclusions can depend on it. The supplied prime set has density $`1/\varphi(N)`$.

The stronger exact degree $`p`$ and valuation $`-1`$ statement remains available under the positive-parameter hypothesis of cyclic_descent.md, Theorem B. The general classification does not claim that stronger exact location.

## 7. Examples and the necessity of the hypothesis

### A family for which the test holds

Take

```math
\alpha_i=\frac{2i-1}{2m},\qquad 1\leq i\leq m.
```

Multiplication by any unit modulo $`2m`$ permutes the odd residues; exactly one of the resulting fractional parts lies in each interval of the $`m`$-division grid. The test holds.

There is also an explicit algebraic basis. Choose $`\kappa^m=c`$ and an $`m`$-th root of unity $`\zeta`$. The $`m`$ functions

```math
(1-\kappa\zeta^jz)^{-1/2},\qquad 0\leq j<m,
```

solve $`LY=0`$ and are linearly independent. To check the equation, successively use
$`(\theta+b)(1-az)^{-b}=b(1-az)^{-b-1}`$; independence follows from the Vandermonde matrix of their first $`m`$ Taylor coefficients.

### A family for which the test fails

If all $`0<\alpha_i<1/m`$, the test already fails for $`\Delta=1`$: all $`m`$ points lie in the first interval. This recovers the transcendence alternative of Theorem B in cyclic_descent.md. That theorem additionally gives the exact first bad coefficient at every sufficiently large $`p\equiv-1\bmod N`$.

### Why (1.1) cannot simply be removed

For $`m=2,c=1,\alpha_1=0,\alpha_2=1/2`$, the equation is

```math
(1-z^2)Y''-2zY'=0.
```

Its solutions include the algebraic constant $`1`$ and the transcendental $`\operatorname{arctanh}z`$. Thus the all-or-nothing conclusion fails in the resonant case, even though the finite-denominator implication proved for the full balanced family remains valid.

## 8. Complete branch-by-branch classification, including resonant parameters

Now remove hypothesis (1.1); retain only $`m\geq2`$, $`c\ne0`$, and rational $`\alpha_i`$.
For $`0\leq j<m`$, use the standard series

```math
F_j(x)=
\sum_{n\geq0}
\frac{\prod_i(\alpha_i+j/m)_n}
{\prod_{\ell=1}^{m}((j+\ell)/m)_n}\,x^n
```

from cyclic_descent.md, and define

```math
I_{\mathrm{alg}}=\{j: F_j\text{ is algebraic}\},
\qquad k=|I_{\mathrm{alg}}|.
```

The set $`I_{\mathrm{alg}}`$ is determined by a finite rational calculation, described below.

Let the initial jet of the logarithmic derivative be

```math
(x_0,\ldots,x_{m-2})
=(g(0),g'(0),\ldots,g^{(m-2)}(0)).
```

Let $`\mathcal B_j`$ denote the complete exponential Bell polynomial giving $`Y^{(j)}/Y`$ when $`Y'/Y=g`$. Put

```math
C_0=1,\qquad
C_j=\frac{\mathcal B_j(x_0,\ldots,x_{j-1})}{j!}
\quad(1\leq j<m).
\tag{8.1}
```

For example,
$`C_1=x_0`$, $`C_2=(x_1+x_0^2)/2`$, and
$`C_3=(x_2+3x_0x_1+x_0^3)/6`$.

**Full classification theorem.** For a rational initial jet, the following are equivalent:

1. The corresponding logarithmic-derivative solution $`g`$ is algebraic.
2. It has only finitely many denominator primes.
3. Its normalized linear lift $`Y(0)=1`$ is algebraic.
4. $`C_j=0`$ for every $`j\notin I_{\mathrm{alg}}`$.

If $`0\notin I_{\mathrm{alg}}`$, this set of jets is empty. If $`0\in I_{\mathrm{alg}}`$, it is the inverse image of the coordinate subspace

```math
C_j=0\quad(j\notin I_{\mathrm{alg}})
```

under a polynomial automorphism over $`\mathbb Q`$. It is therefore isomorphic to $`\mathbb A_{\mathbb Q}^{k-1}`$, with an explicit polynomial parametrization.

### 8.1. Why algebraic branches cannot cancel transcendental branches

For an $`m`$-th root of unity $`\zeta`$, coefficient projection is

```math
\Pi_jY(z)=\frac1m\sum_{\ell=0}^{m-1}
\zeta^{-j\ell}Y(\zeta^\ell z)
=C_jz^jF_j(cz^m).
\tag{8.2}
```

If $`Y`$ is algebraic, every term and hence the finite sum in (8.2) is algebraic. For $`C_j\ne0`$, division by $`C_jz^j`$ and the finite change $`x=cz^m`$ then make $`F_j(x)`$ algebraic. Conversely, if every active branch is algebraic, their finite sum $`Y`$ is algebraic. Thus (3) and (4) are equivalent.

Algebraicity of $`g`$ implies finite denominator support by Eisenstein. The full-radius lifting theorem and the linear part of cyclic_descent.md give (2) implies (3). Finally, (3) implies (1) because $`g=Y'/Y`$. This proves the equivalences without any irreducibility requirement.

### 8.2. The finite test for an individual branch

First check whether one of the upper parameters $`\alpha_i+j/m`$ is a nonpositive integer. If so, $`F_j`$ terminates and is algebraic.

Otherwise let

```math
A=(\alpha_i+j/m)_{i=1}^m,\qquad
B=((j+\ell)/m)_{\ell=1}^{m}.
```

All parameters lie in $`\mathbb Q\setminus\mathbb Z_{\leq0}`$, and $`B`$ includes exactly one $`1`$. Write $`\langle x\rangle\in(0,1]`$ for the representative of $`x\bmod\mathbb Z`$. The exact ordering needed in resonant cases is

```math
x\preceq y
\quad\Longleftrightarrow\quad
\langle x\rangle<\langle y\rangle
\quad\text{or}\quad
\bigl(\langle x\rangle=\langle y\rangle\ \text{and }x\geq y\bigr).
\tag{8.3}
```

Let $`d`$ be the least common multiple of the denominators in $`A,B`$. For every $`a\in\{1,\ldots,d\}`$ coprime to $`d`$, sort the signed multiset

```math
\{aA_i:\text{weight }+1\}\quad\cup\quad
\{aB_\ell:\text{weight }-1\}
```

using (8.3), grouping exactly equal entries. Check that every cumulative sum after a whole equal-entry group is nonnegative. There are finitely many such checks.

Christol's criterion says that these inequalities hold exactly when $`F_j`$ is globally bounded, equivalently when it is integral at almost every prime. This version includes integral parameter differences; the tie-order is essential.

For these particular $`F_j`$, local monodromy at zero has finite order. Lam–Litt Proposition 5.2.2 and Eisenstein therefore identify the outcome of the same finite test with algebraicity. This determines $`I_{\mathrm{alg}}`$ completely.

Primary source for the full tie-order criterion and the equivalence of the two integrality formulations: E. Delaygue, T. Rivoal and J. Roques, *On Dwork's p-adic formal congruences theorem and hypergeometric mirror maps*, arXiv:1309.5902, Proposition 1 and Theorem A, printed p.3:
<https://arxiv.org/pdf/1309.5902>.

### 8.3. Dimension and explicit parametrization

For $`j\geq1`$,

```math
\mathcal B_j(x_0,\ldots,x_{j-1})
=x_{j-1}+\text{a polynomial in }x_0,\ldots,x_{j-2}.
```

Consequently the map

```math
(x_0,\ldots,x_{m-2})\longmapsto(C_1,\ldots,C_{m-1})
```

is a triangular polynomial automorphism over $`\mathbb Q`$. Its inverse is obtained successively, with no division by a variable.

When $`0\in I_{\mathrm{alg}}`$, choose arbitrary rational values for $`C_j`$ at the $`k-1`$ indices in $`I_{\mathrm{alg}}\setminus\{0\}`$, set all other $`C_j`$ to zero, and apply this inverse triangular map. This produces exactly all rational initial jets whose solutions are algebraic.

Equivalently one may write the algebraic solutions directly as

```math
g(z)=
\frac{d}{dz}\log\!\left(
F_0(cz^m)+
\sum_{\substack{j\in I_{\mathrm{alg}}\\j>0}}
C_jz^jF_j(cz^m)
\right).
\tag{8.4}
```

The expression inside the logarithmic derivative has constant term one; the logarithm is only notation for its derivative divided by itself.

### 8.4. An intermediate locus really occurs

For $`m=2,c=1,\alpha=(0,1/2)`$,

```math
F_0(x)=1,\qquad
zF_1(z^2)=\operatorname{arctanh}z.
```

Thus $`I_{\mathrm{alg}}=\{0\}`$, $`C_1=g(0)`$, and the algebraic locus is exactly $`g(0)=0`$, a copy of $`\mathbb A^0`$. The normalized linear solution is

```math
Y=1+C_1\operatorname{arctanh}z.
```

At $`C_1=0`$, $`g=0`$; at every nonzero rational $`C_1`$, $`g`$ is transcendental and has infinitely many denominator primes.

More generally, each active nonalgebraic branch supplies one of finitely many parameter-dependent arithmetic-progression obstructions, as proved in quantitative_cyclic.md. The resonant classification thus allows intermediate algebraic loci, while the nonresonant condition of Section 1 collapses the answer to the all-or-nothing alternative.

### 8.5. A nontrivial one-dimensional algebraic locus

For $`m=3,c=1,\alpha=(0,-1/3,1/6)`$, the operator and scalar equation are

```math
(1-z^3)Y'''-\frac52z^2Y''=0,
```

```math
g''=-3gg'-g^3+
\frac{5z^2}{2(1-z^3)}(g'+g^2).
```

The branches $`F_0`$ and $`F_1`$ terminate at their constant terms. The remaining branch is

```math
F_2(x)={}_3F_2(2/3,1/3,5/6;4/3,5/3;x).
```

Its Christol test fails already at multiplier $`a=1`$: $`4/3`$ precedes $`1/3`$ in the tie-order and gives a negative cumulative sum. Therefore

```math
I_{\mathrm{alg}}=\{0,1\},\qquad
C_2=\frac{g'(0)+g(0)^2}{2}=0
```

is the exact algebraic initial locus. It is a copy of $`\mathbb A^1`$, with solutions

```math
g(z)=\frac{\lambda}{1+\lambda z},\qquad \lambda\in\mathbb Q.
```

Outside this locus, one can even locate the first bad coefficient exactly. For $`p=6q+1`$, put $`n=(p-1)/3=2q`$. The $`F_2`$ coefficient is

```math
[x^n]F_2(x)=
\frac{2}{(3n+1)(3n+2)}
\frac{(5/6)_n}{n!}
=\frac{2}{p(p+1)}\frac{(5/6)_n}{n!}.
```

For all sufficiently large such $`p`$, the last Pochhammer quotient is a $`p`$-adic unit: the residue of $`5/6`$ is $`q+1`$, whose first zero factor occurs beyond $`n`$. Thus $`Y_{p+1}=C_2[x^n]F_2`$ has valuation $`-1`$ whenever $`C_2\ne0`$, outside its finitely many numerator and denominator primes. Also $`Y_p=0`$, since $`p\equiv1\bmod3`$ and the $`j=1`$ branch is just $`C_1z`$. The ordinary recurrence and the logarithmic-derivative argument then give

```math
g_0,\ldots,g_{p-1}\in\mathbb Z_p,\qquad v_p(g_p)=-1
```

at every sufficiently large $`p\equiv1\bmod6`$.

The script src/classify_cyclic_jets.py implements the finite test with exact rational arithmetic. Its checks include this intermediate locus, the point locus in Section 8.4, a family with no algebraic jets, and the midpoint family with every initial jet algebraic.
