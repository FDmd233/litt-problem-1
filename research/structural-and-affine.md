# Structural obstructions and the affine finite-window problem

Collected research arguments, 2 December 2026 (L1-30, 46–50). Substantially AI-assisted; independent expert review remains outstanding. [Disclosure](../AI_ASSISTANCE.md).

## No algebraic solution for $`y'=y^d+t^m`$

Let $`d\ge2,m\ge1`$ be integers. Suppose $`y`$ is algebraic over $`\mathbb C(t)`$ with $`n`$ conjugate branches. At a finite point, each pole branch has leading term $`c(t-a)^{-1/(d-1)}`$, $`c^{d-1}=-1/(d-1)`$, by balancing the derivative with $`y^d`$. Thus the coefficient of $`(t-a)^{-1}`$ in $`y^{d-1}`$ is either $`-1/(d-1)`$ or zero. The rational trace $`T=\operatorname{Tr}(y^{d-1})`$ has nonpositive finite residues.

At infinity put $`s=m/d`$. Leading balance forces $`y=ct^s+h,\ c^d=-1,\ h=o(t^s)`$; the next balance gives $`h=(s/d)c^{2-d}t^{-(d-2)s-1}`$ plus lower terms. Consequently the coefficient of $`t^{-1}`$ in each branch of $`y^{d-1}`$ equals $`(d-1)s/d`$, and in $`T`$ it equals $`n(d-1)m/d^2>0`$. This coefficient of a rational function is the sum of the finite residues of $`T\,dt`$, a contradiction.

This establishes transcendence, not infinite denominator support.

## No transcendental linear observation

Let $`k=\overline{\mathbb C(t)}`$, $`D=\partial_t+P(t,Y)\partial_Y`$, $`P\in k[Y]`$ of degree $`d\ge2`$, with no solution $`a\in k`$ of $`a'=P(t,a)`$. Extend the derivation to $`\overline{k(Y)}`$. If an element $`H\notin k`$ were D-finite over $`k`$, take a pole on the smooth projective curve of a finite extension of $`k(Y)`$. At a finite point with $`Y-a=z^e`$, one has $`Dz=(P(t,a+z^e)-a')/(ez^{e-1})`$ of order $`1-e`$. Above infinity take $`Y^{-1}=z^e`$, so $`Dz=-z^{e+1}P(t,z^{-e})/e`$ of order $`1-e(d-1)`$. In both cases the term $`(Dz)\partial_z H`$ increases the pole order strictly (by $`e`$ or $`e(d-1)`$), ahead of the coefficientwise derivative. Successive derivatives have distinct pole orders and cannot obey a nonzero linear differential relation. With the affine-witness lemma in the [Liouvillian manuscript](../liouvillian/main.tex), this excludes transcendental Liouvillian observations under its hypotheses.

A related transverse-affine obstruction follows from $`\omega=dY-P\,dt,\ \eta=A\,dt+B\,dY`$: if $`d\eta=0,\ d\omega=\omega\wedge\eta`$, then $`DB+P_YB=-P_{YY}`$. Finite poles of $`B`$ cannot cancel, so $`B`$ is polynomial in $`Y`$. For a nonzero polynomial of degree $`h`$, the left side has leading degree $`h+d-1`$ with coefficient proportional to $`h+d`$; the right side has degree $`d-2`$. The case $`B=0`$ is also impossible. This excludes the indicated rational transverse-affine structure.

## Fixed observation preserves superlinear windows

For a fixed algebraic differential observation $`H`$ of $`f`$, suppose $`f`$ is integral through $`M_v`$ at good finite places of a number field, with $`M_v/p(v)\to\infty`$. After a fixed ramification $`t=s^e`$ and finite constant-field extension, $`H`$'s Laurent series is integral through $`eM_v-C`$, for a constant $`C`$ independent of the place. Fixed derivatives and rational operations lose only fixed orders, using the leading unit for inversion and Eisenstein for algebraic coefficient germs. For a separable polynomial relation for $`H`$, subtract a sufficiently long fixed jet $`H_0`$, write $`H=H_0+s^hV`$, and divide by the power determined by $`h`$ and the order of the derivative of the relation at $`H`$. The resulting ordinary implicit-function equation has fixed nonzero initial linear coefficient, a unit at good places. Its recurrence preserves the window up to a fixed loss. This argument does not allow the observation itself to vary with the prime.

Using the affine-witness lemma, a superlinearly integral germ with a transcendental Liouvillian observation thus gives a transcendental affine germ $`u'=au+b`$ over a fixed algebraic function field. At a good prime and separating parameter $`\delta=d/ds`$, $`\delta^p`$ is zero on the function field and the affine recurrence gives $`\delta^pu=C_pu+D_p`$; the pole degrees of $`C_p,D_p`$ are $`O(p)`$. The right side vanishes through the reduced marked jet to order $`M_p-p-O(1)`$. If $`b=0`$, dividing by the unit leading factor forces $`C_p=0`$ because the zero order exceeds the pole budget. Rank-one Grothendieck–Katz gives algebraicity. If the homogeneous equation already has almost-everywhere zero curvature, division by an algebraic homogeneous solution reduces to an additive primitive and the same pole-budget argument. The nonhomogeneous case with $`C_p\ne0`$ yields the mod-$`p`$ particular solution $`-D_p/C_p`$, of degree $`O(p)`$ only. Long contact with such moving particular solutions is not a uniform fixed-degree characteristic-zero relation.

## Exact Euler reduction

For $`y'=y+1/(1-t)`$, $`y(0)=a\in\mathbb Q`$,

```math
[t^n]y=\frac{a+\sum_{j=0}^{n-1}j!}{n!}.
```

Writing $`E_p=\sum_{j\ge0}j!\in\mathbb Q_p`$, the tail from $`j=n`$ is divisible by the $`p`$-part of $`n!`$. Hence

```math
[t^n]y\in\mathbb Z_p\iff v_p(a+E_p)\ge v_p(n!).
```

The factorial valuation formula implies existence of windows $`M_p/p\to\infty`$ if and only if $`v_p(a+E_p)\to\infty`$. This is a fixed rational initial value, not an independently chosen value at each prime.

No algebraic solution exists: its normalized field trace would be a rational particular solution, but at $`t=1`$ a pole would give a higher-order pole in the derivative, and a regular rational function could not absorb the simple forcing pole. The finite-denominator case is excluded by the affine rigidity argument (the rank-one quotient of the G-function module would have the nonzero curvature of the exponential equation). The superlinear window remains open in this project.

The finite sum $`S_p=\sum_{j=0}^{p-1}j!`$ satisfies $`E_p\equiv(1-p)S_p\bmod p^2`$ by Wilson's theorem; higher tails cannot be discarded at arbitrary precision.

The prior constant-matrix affine draft uses Fitting decomposition, rational pole elimination and the identity $`z^2F_v'+(z-1)F_v=-1`$, $`F_v(z)=\sum_{j\ge0}j!z^j`$, to reduce to finitely many fixed algebraic arguments of the factorial series. This is a reported reduction, not a proof of the multipoint arithmetic assertion. The full constant-matrix problem is not equivalent merely to the single Euler value.

The unrestricted Litt #1 and LL25 remain unsolved. In particular no proof of infinite denominator primes for $`y'=y^3+t,\ y(0)=0`$ is supplied here.
