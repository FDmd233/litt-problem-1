# R6: a cyclic family in every order, with an exact first-denominator theorem

> Archival research draft, substantially AI-assisted, not independently refereed. See the [repository disclosure](../../../AI_ASSISTANCE.md). References to original-package scripts do not imply those scripts are included here.

## 1. Statements

Fix $`m\geq2`$, $`c\in\mathbb Q^\times`$, and $`\alpha_1,\ldots,\alpha_m\in\mathbb Q`$. Put $`D=d/dz`$, $`\theta=zD`$, and consider

**(1.1)**

```math
L=D^m-c\prod_{i=1}^m(\theta+m\alpha_i).
```

The coefficient of $`D^m`$ is $`1-cz^m`$, so $`z=0`$ is an ordinary point.

For $`g=Y'/Y`$, define

```math
B_0=1,\qquad B_{k+1}=DB_k+gB_k,\qquad
T_m(g)=\left[\prod_{i=1}^m(\theta+zg+m\alpha_i)\right](1).
```

The associated logarithmic-derivative equation is

**(1.2)**

```math
B_m(g)-cT_m(g)=0.
```

Its coefficient of $`g^{(m-1)}`$ is $`1-cz^m`$. It is therefore a scalar rational ODE of order $`m-1`$, ordinary at $`z=0`$ for every rational initial jet.

**Theorem A (algebraicity for the full cyclic family).** Every rational Taylor solution of (1.1) whose denominator primes form a finite set is algebraic. Every rational Taylor solution of (1.2) whose denominator primes form a finite set is algebraic.

Theorem A uses Lam–Litt, Proposition 5.2.2, for standard generalized hypergeometric series. Its nonlinear part uses the full-disc lifting argument in stronger_lift.md; in this family the required full-disc convergence has a direct elementary proof.

The next theorem uses neither an algebraicity criterion nor any Lam–Litt theorem.

**Theorem B (exact first bad coefficient on a positive-density prime set).** More generally, let $`1\leq r\leq m`$, and take the logarithmic-derivative equation of

**(1.3a)**

```math
L_{m,r}=D^m-c\prod_{i=1}^{r}(\theta+m\alpha_i).
```

Its logarithmic-derivative equation is $`B_m-cT_r=0`$, with $`T_r`$ defined by the product over these $`r`$ parameters. Its highest-derivative coefficient is $`1`$ for $`r<m`$, and $`1-cz^m`$ for $`r=m`$, so it is ordinary at the stated center.

Assume

**(1.3)**

```math
0<\alpha_i<1/m\quad(1\leq i\leq r),\qquad
N=\mathrm{lcm}\bigl(m,\mathrm{den}(\alpha_1),\ldots,\mathrm{den}(\alpha_r)\bigr).
```

For every rational initial jet of its ordinary order-$`(m-1)`$ logarithmic-derivative equation, let $`g(z)=\sum g_nz^n`$ be the unique Taylor solution. At every sufficiently large prime $`p\equiv-1\pmod N`$,

**(1.4)**

```math
g_0,\ldots,g_{p-1}\in\mathbb Z_p,\qquad v_p(g_p)=-1.
```

Every such solution is therefore transcendental and has infinitely many denominator primes. The supplied prime set has natural density $`1/\varphi(N)`$. The density is independent of the initial jet; the finite exclusions may depend on its denominators.

## 2. Exact decomposition into congruence classes of powers

Every solution has the unique expansion

**(2.1)**

```math
Y(z)=\sum_{j=0}^{m-1}C_jz^jF_j(cz^m),
```

where

**(2.2)**

```math
F_j(x)={}_mF_{m-1}
\left[
\begin{matrix}
\alpha_1+j/m,\ldots,\alpha_m+j/m\\ (j+1)/m,\ldots,(j+m)/m\quad\text{with }1\text{ removed}
\end{matrix};x
\right].
```

The removed entry corresponds to $`\ell=m-j`$. Equivalently,

**(2.3)**

```math
F_j(x)=\sum_{n\geq0}b_{j,n}x^n,\qquad
b_{j,n}=\frac{\prod_i(\alpha_i+j/m)_n}
{\prod_{\ell=1}^m((j+\ell)/m)_n}.
```

The denominator includes $`(1)_n=n!`$.

Substituting $`z^j\sum a_nz^{mn}`$ in (1.1) gives

**(2.4)**

```math
\frac{a_{n+1}}{a_n}
=c\,\frac{\prod_i(n+\alpha_i+j/m)}
{\prod_{\ell=1}^m(n+(j+\ell)/m)}.
```

The factor $`m^m`$ from the $`m`$-th derivative cancels that from the product of Euler operators. Also $`C_j=[z^j]Y=Y^{(j)}(0)/j!`$. Each summand of (2.1) is obtained by retaining exponents congruent to $`j`$ modulo $`m`$; roots of unity need not be adjoined.

## 3. Linear algebraicity

If $`Y\in\mathbb Z[S^{-1}][[z]]`$ and $`C_j\ne0`$, then

```math
b_{j,n}=\frac{[z^{j+mn}]Y}{C_jc^n}
```

belongs to a fixed ring of $`S'`$-integers. Thus each nonzero branch $`F_j`$ has finite denominator support.

Lam–Litt Proposition 5.2.2 states that a standard $`{}_rF_{r-1}`$ with rational parameters, lower parameters outside $`\mathbb Z_{\leq0}`$, and finitely many denominator primes can be transcendental only if its operator's local monodromy about zero has infinite order.

All the lower parameters in (2.2) are positive. Together with the omitted $`1`$, their residues modulo integers are exactly $`0,1/m,\ldots,(m-1)/m`$. The local exponents $`1-\beta`$ are therefore distinct modulo integers. There are no logarithmic terms at zero, and local monodromy is diagonalizable with order dividing $`m`$. The cited proposition makes every nonzero $`F_j`$ algebraic. Their finite sum (2.1) is algebraic.

**Scope of the input.** Proposition 5.2.2 is stated for arbitrary rational upper parameters; it does not require irreducibility or a full basis of integral solutions. We apply it separately to explicit normalized standard series. If one retains only the nonresonant case of its underlying interlacing argument, the sufficient condition $`m\alpha_i\notin\mathbb Z`$ for all $`i`$ ensures that no upper parameter differs integrally from any lower parameter in any branch. Theorem B lies in this range automatically.

Primary source: Y. H. J. Lam and D. Litt, *Algebraicity and integrality of solutions to differential equations*, arXiv:2501.13175, Proposition 5.2.2, printed p.25:
<https://arxiv.org/pdf/2501.13175>.

## 4. Full local convergence and nonlinear algebraicity

For fixed $`a\in\mathbb Q\setminus\mathbb Z_{\leq0}`$, at a prime not dividing its denominator,

**(4.1)**

```math
v_p((a)_n)=\frac{n}{p-1}+O_{a,p}(\log(n+2)).
```

For every $`p^k`$, the progression $`a,a+1,\ldots,a+n-1`$ has $`n/p^k+O(1)`$ zero residues. After the fixed denominator is cleared, its nonzero integers have archimedean size $`O_a(n+1)`$, so only $`O_{a,p}(\log(n+2))`$ levels contribute. Summing proves (4.1). A nonpositive integral upper parameter makes the series terminate.

Formula (2.3) has $`m`$ Pochhammer factors in both numerator and denominator; their linear terms cancel. Thus

**(4.2)**

```math
v_p(b_{j,n})=O(\log(n+2)).
```

Outside finitely many primes, $`c`$ is a unit and all branches $`F_j(cz^m)`$ have radius of convergence at least one. Consequently every solution of (1.1) with fixed rational initial data is analytic on the whole open $`p`$-adic unit disc.

Let $`g`$ solve (1.2) with rational initial jet, and formally solve $`Y'=gY,\ Y(0)=1`$. The identities

```math
Y^{(k)}/Y=B_k(g),\qquad
Y^{-1}(\theta+m\alpha_i)Y=\theta+zg+m\alpha_i
```

show $`LY=0`$. Its initial derivatives are rational. The preceding convergence statement applies to $`Y`$.

If $`g\in\mathbb Z_p[[z]]`$, then $`g`$ and $`Y`$ are analytic on the whole open unit disc. The equation $`Y'=gY`$ forbids any zero of $`Y`$ there: at a zero of positive order, the derivative has one lower order, whereas $`gY`$ does not. Since $`Y(0)=1`$, its Newton polygon now forces every coefficient of $`Y`$ to be integral; otherwise it would have a zero in a smaller closed disc. Hence finite denominator support for $`g`$ implies finite denominator support for $`Y`$. Section 3 makes $`Y`$, and then $`g=Y'/Y`$, algebraic. This proves Theorem A.

## 5. Exact valuations in the positive-parameter subfamily

For the operator $`L_{m,r}`$ in (1.3a), the same coefficient computation as in Section 2 gives

**(5.0)**

```math
Y(z)=\sum_{j=0}^{m-1}C_jz^j
\sum_{n\geq0}
\frac{\prod_{i=1}^{r}(\alpha_i+j/m)_n}
{\prod_{\ell=1}^{m}((j+\ell)/m)_n}
\bigl(c\,m^{r-m}z^m\bigr)^n.
```

No convergence claim is needed for this identity or the argument below. Set $`\widetilde c=c\,m^{r-m}`$, which is a unit at every sufficiently large good prime.

Assume (1.3), take $`p\equiv-1\bmod N`$, and set

```math
k=(p+1)/m,\qquad A_i=\alpha_i(p+1)=m\alpha_i k.
```

The $`A_i`$ are integers. For all sufficiently large $`p`$, $`1\leq A_i\leq k-2`$. Exclude primes dividing the numerator or denominator of $`c`$, or the denominators of the fixed initial coefficients. Also make $`p`$ large enough that every contributing factor has valuation at most one. This is a finite exclusion: after clearing fixed denominators all factors below have archimedean size at most a fixed multiple of $`p`$.

Normalize $`Y(0)=1`$, so $`C_0=1`$.

### 5.1. Coefficient $`p+1`$

Only the $`j=0`$ branch contributes at exponent $`p+1=mk`$:

**(5.1)**

```math
Y_{p+1}=\widetilde c^{\,k}
\frac{\prod_{i=1}^{r}(\alpha_i)_k}{\prod_{\ell=1}^m(\ell/m)_k}.
```

The residue of $`\alpha_i`$ is $`A_i`$. Its first zero factor has offset $`p-A_i>k-1`$, so there is no numerator factor divisible by $`p`$.

For $`\ell<m`$, the residue of $`\ell/m`$ is $`\ell k`$. The first zero offset $`p-\ell k`$ equals $`k-1`$ precisely when $`\ell=m-1`$, and exceeds $`k-1`$ otherwise. The final denominator $`(1)_k=k!`$ contains no $`p`$. Exactly one denominator factor therefore contributes, with valuation one:

**(5.2)**

```math
v_p(Y_{p+1})=-1.
```

This coefficient is independent of all higher initial derivatives.

### 5.2. Coefficient $`p`$

Only the $`j=m-1`$ branch contributes at $`p=m(k-1)+(m-1)`$:

**(5.3)**

```math
Y_p=C_{m-1}\widetilde c^{\,k-1}
\frac{\prod_{i=1}^{r}(\alpha_i+(m-1)/m)_{k-1}}
{\prod_{\ell=1}^m((m-1+\ell)/m)_{k-1}}.
```

A numerator starts at residue $`(m-1)k+A_i`$. Its first zero offset is $`k-1-A_i`$, which lies between $`0`$ and $`k-2`$. Hence every one of the $`r`$ numerators contributes one $`p`$.

The denominators are $`(1)_{k-1}`$ and $`(1+\ell/m)_{k-1}`$, $`1\leq\ell\leq m-1`$. The first zero offset of $`1+\ell/m`$ is $`p-1-\ell k`$. Only $`\ell=m-1`$ contributes, at offset $`k-2`$. The hypergeometric coefficient in (5.3) therefore has valuation $`r-1\geq0`$. Since $`C_{m-1}`$ is integral at the chosen primes,

**(5.4)**

```math
Y_p\in\mathbb Z_p.
```

If $`C_{m-1}=0`$, this assertion holds because $`Y_p=0`$.

### 5.3. The logarithmic derivative

Writing $`Y=\sum a_nz^n`$, the exact ordinary-point recurrence for $`L_{m,r}`$ is

```math
a_{n+m}=
c\,\frac{\prod_{i=1}^{r}(n+m\alpha_i)}
{(n+1)(n+2)\cdots(n+m)}\,a_n.
```

Starting from the integral initial coefficients $`a_0,\ldots,a_{m-1}`$, this makes every $`a_n`$ with $`n<p`$ integral. By (5.4), $`Y`$ is integral through degree $`p`$. Its reciprocal, with constant term one, is integral through that degree as well.

In $`g=Y'/Y`$, every coefficient of degree less than $`p`$ is consequently integral. At degree $`p`$, the only nonintegral contribution is $`(p+1)Y_{p+1}`$. Equation (5.2) gives

**(5.5)**

```math
v_p(g_p)=-1,\qquad p\,g_p\equiv p\,Y_{p+1}\ne0\pmod p.
```

This proves Theorem B. Dirichlet's theorem and the prime number theorem in arithmetic progressions give the asserted prime set and density. Eisenstein's theorem then gives transcendence.

## 6. Reflection-symmetric Gauss equations

Set $`m=2,\ \alpha_1=a/2,\ \alpha_2=b/2,\ c=4`$. Equation (1.1) becomes

**(6.1)**

```math
(1-4z^2)Y''-4(a+b+1)zY'-4abY=0.
```

With $`t=1/2+z`$, this is the Gauss equation with parameters $`(a,b;(a+b+1)/2)`$. The normalized solution $`Y(0)=1,Y'(0)=d`$ is

**(6.2)**

```math
Y(z)={}_2F_1\!\left(\frac a2,\frac b2;\frac12;4z^2\right)
+d z\,{}_2F_1\!\left(\frac{a+1}2,\frac{b+1}2;\frac32;4z^2\right).
```

Theorem A applies at this specific ordinary reflection center. It asserts nothing about an arbitrary initial point of an arbitrary nonresonant Gauss equation.

For $`0<a,b<1`$, Theorem B applies. In particular $`(a,b,c_{\rm Gauss})=(1/7,2/7,5/7)`$ gives

**(6.3)**

```math
g'=-g^2+\frac{40z}{7(1-4z^2)}g+
\frac{8}{49(1-4z^2)},\qquad g(0)=d\in\mathbb Q.
```

For every fixed rational $`d`$, every sufficiently large $`p\equiv13\bmod14`$ first enters the denominator in coefficient $`g_p`$, with valuation $`-1`$. The Gauss exponent differences are $`2/7,2/7,-1/7`$; none is an integer. Thus this example lies outside R5's resonant Gauss class. The coefficient argument proves the conclusion without any classification of complex monodromy.

## 7. Scope

These theorems cover explicit ordinary scalar equations of every order. They prove the Litt integrality-to-algebraicity assertion for the cyclic family, and locate the first bad coefficient on a positive-density prime set in its positive-parameter subfamily.

A balanced example of scalar order two is obtained from $`m=3,c=1`$ and $`(\alpha_1,\alpha_2,\alpha_3)=(1/15,2/15,4/15)`$:

```math
g''=-3gg'-g^3+
\frac{(22/5)z^2(g'+g^2)+(74/25)zg+8/125}{1-z^3}.
```

For every rational initial pair, each sufficiently large prime $`p\equiv14\bmod15`$ first occurs in the denominator at degree $`p`$, with valuation $`-1`$.

Theorem A depends on cyclic symmetry separating the ordinary solution into balanced standard hypergeometric branches with finite local monodromy at the branch point. Theorem B also covers the unbalanced range $`1\leq r<m`$ directly by its coefficient proof; full $`p`$-adic radius is not asserted in that range.

For instance, $`m=3,r=1,c=3,\alpha_1=1/9`$ gives

**(7.1)**

```math
Y'''-3zY'-Y=0,\qquad
g''=-3gg'-g^3+3zg+1.
```

For every rational pair $`g(0),g'(0)`$, every sufficiently large prime $`p\equiv8\bmod9`$ first enters the denominator exactly at degree $`p`$, with valuation $`-1`$.

General rational ODEs, and nonresonant Gauss equations at arbitrary ordinary initial points, need not have this cyclic symmetry. Nothing here supplies it universally.

## 8. A legitimate transport extension

The results survive rational local changes of independent variable and scalar rational gauges. Let

```math
\phi(x),h(x)\in\mathbb Q(x),\qquad
\phi(0)=0,\quad \phi'(0)\ne0,\quad h(0)\ne0,
```

with both functions regular at zero. Replace $`Y(z)`$ by
$`\widetilde Y(x)=h(x)Y(\phi(x))`$. Its logarithmic derivative is

**(8.1)**

```math
\widetilde g(x)=\frac{h'(x)}{h(x)}
+\phi'(x)g(\phi(x)).
```

The transformed scalar equation remains rational and ordinary at zero. Its rational initial jets correspond bijectively to those of the original equation. Algebraicity is preserved in both directions; so is finite denominator support. For the reverse direction, the inverse local series of $`\phi`$ is algebraic, has nonzero linear term, and has finite denominator support by Eisenstein's theorem.

The exact degree-$`p`$ obstruction also persists. Outside finitely many primes, $`h,h^{-1},\phi`$ are integral series and $`a=\phi'(0)`$ is a unit. If $`g`$ is integral through degree $`p-1`$ and $`v_p(g_p)=-1`$, then (8.1) is integral through degree $`p-1`$, and

```math
p\,\widetilde g_p\equiv
a^{p+1}\,p\,g_p\ne0\pmod p.
```

Only the leading term of $`\phi'(x)\phi(x)^p`$ contributes a nonintegral coefficient at that degree; all lower-index contributions are integral.

This gives rationally transformed families with additional singularities and without a visibly monomial equation. It still transports the distinguished center. It does not transport an arbitrary solution of a fixed equation from one ordinary initial point to another: that would require information about analytic continuation values that integrality at the first point does not provide.
