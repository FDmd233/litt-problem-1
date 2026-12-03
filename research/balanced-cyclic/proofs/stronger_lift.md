# R6: full arithmetic lifting for connections with full local convergence

> Archival research draft, substantially AI-assisted, not independently refereed. See the [repository disclosure](../../../AI_ASSISTANCE.md). References to original-package scripts do not imply those scripts are included here.

## Status and main improvement

This note proves an exact strengthening of the R5 projective-to-linear bridge for connections whose horizontal solutions converge on each good residue disc. In particular it applies to smooth proper Gauss–Manin connections at an ordinary algebraic initial point, and to their tensor constructions and subquotients.

For these connections, an $`S`$-integral projective solution has an **entirely $`S`$-integral normalized linear lift**, after enlarging the finite set $`S`$. There is no $`p^2`$ cutoff. Global nilpotence by itself is not used and is not asserted to imply the convergence hypothesis.

This is an elementary consequence of Dwork's full-disc convergence theorem and a nonarchimedean zero argument. It is recorded as an improvement in this research package, not as a claim of publication priority. It does not establish algebraicity of every such lifted linear solution.

## 1. A zero-free analytic function on a nonarchimedean disc

Let $`K`$ be a complete nonarchimedean field of characteristic zero, with valuation ring $`\mathcal O_K`$, and put

```math
\mathscr A_K=\left\{\sum_{n\geq0}a_nt^n:\ |a_n|\rho^n\longrightarrow0\text{ for every }0<\rho<1\right\}.
```

Thus $`\mathscr A_K`$ is the ring of analytic functions on the open unit disc.

**Lemma 1.** Suppose $`u,\lambda\in\mathscr A_K`$, $`u(0)=1`$, and $`u'=\lambda u`$. Then

```math
u\in 1+t\mathcal O_K[[t]],\qquad u^{-1}\in 1+t\mathcal O_K[[t]].
```

**Proof.** Extend scalars to the completed algebraic closure. The equality of convergent power series gives the same differential equation throughout the disc. If $`u`$ has a zero $`\alpha`$ of multiplicity $`m>0`$, its derivative has multiplicity $`m-1`$, whereas $`\lambda u`$ has multiplicity at least $`m`$. This contradicts characteristic zero. Hence $`u`$ has no zero in the disc.

Suppose some coefficient $`u_n`$ has $`|u_n|>1`$. Choose a radius $`\rho<1`$, in the value group of the completed algebraic closure, for which $`|u_n|\rho^n>1`$. On that closed disc, $`u`$ is a convergent restricted power series with Gauss norm greater than its constant coefficient. Its Newton polygon, or Weierstrass preparation, therefore gives at least one zero on that closed disc. This is impossible. Thus every coefficient of $`u`$ has absolute value at most one. Finally, inversion of a formal series with integral coefficients and constant term $`1`$ remains integral. $`\square`$

Only analyticity of $`\lambda`$ is needed in this lemma; boundedness is unnecessary.

## 2. Exact projective-to-linear lifting

Consider

```math
Y'=A(t)Y,\qquad A\in\operatorname{Mat}_r(\mathscr A_K).
```

Assume its normalized fundamental matrix $`\Phi(0)=I_r`$ has entries in $`\mathscr A_K`$. This is the **full local convergence hypothesis**. Let

```math
v=(f_1,\ldots,f_{r-1},1)^T,\qquad f_i\in\mathcal O_K[[t]],
```

be a formal projective horizontal solution, meaning

```math
v'=Av-\lambda v,\qquad \lambda=(Av)_r.
\tag{2.1}
```

**Theorem 2.** The unique linear horizontal vector

```math
Y(t)=\Phi(t)v(0)
```

has integral coefficients. More precisely,

```math
Y=u v,\qquad u(0)=1,\qquad u\in1+t\mathcal O_K[[t]].
\tag{2.2}
```

**Proof.** First solve $`u'=\lambda u`$, $`u(0)=1`$ formally. Equation (2.1) shows $`(uv)'=Auv`$, so formal uniqueness gives $`uv=\Phi v(0)`$. In particular, the last component of this analytic vector equals $`u`$. Thus $`u\in\mathscr A_K`$. Each $`f_i`$ belongs to $`\mathscr A_K`$, so $`\lambda=(Av)_r`$ is analytic on the whole open unit disc. Lemma 1 makes $`u`$ and its reciprocal integral. Consequently all components of $`Y=uv`$ are integral. $`\square`$

The converse holds without any convergence assumption: if $`Y\in\mathcal O_K[[t]]^r`$ and $`Y_r(0)=1`$, then the normalized ratios $`Y_i/Y_r`$ are integral. Hence, under full local convergence, the two integrality conditions are equivalent in a fixed normalized affine chart.

The proof applies to any chosen coordinate that is a unit initially, after reordering or applying a constant integral change of basis. It does not assume that this coordinate stays nonzero: its absence of zeros is a conclusion forced by the analytic projective solution.

## 3. Why Frobenius gives full local convergence

Here is an explicit version of Dwork's argument. Suppose $`K`$ has an isometric automorphism $`\sigma`$, $`q>1`$ is a power of its residue characteristic, and there is an analytic matrix $`F(t)`$, with $`F(0)`$ invertible, satisfying

```math
F'=AF-q t^{q-1}F\,\sigma(A)(t^q).
\tag{3.1}
```

If $`\Phi(0)=I`$ is the formal fundamental matrix, uniqueness implies

```math
\Phi(t)=F(t)\,\sigma(\Phi)(t^q)\,F(0)^{-1}.
\tag{3.2}
```

The usual local existence theorem supplies a positive convergence radius $`R`$. Because $`\sigma`$ is isometric, the right side of (3.2) converges on every disc of radius less than $`\min(1,R^{1/q})`$. Iteration makes the radius at least $`R^{1/q^j}`$ for every $`j`$, hence at least one. This proves full local convergence. No integrality of the entries of $`F`$, and no unit-root condition on its determinant, is required.

For an arbitrary Frobenius lift, the same conclusion is Dwork's trick. A convenient primary exposition is Kedlaya's lecture note *Frobenius structures on differential modules*, Corollary 3. Proposition 4 there permits changing the Frobenius lift, and Theorem 6 supplies Frobenius structures for smooth proper Picard–Fuchs modules on good residue discs. In a centered local coordinate one may therefore use the lift $`t\mapsto t^q`$ above.

Reference: K. S. Kedlaya, *p-adic differential equations*, MIT 18.787 lecture note, 2007, §§3–5, especially Corollary 3, Proposition 4, Theorem 6:
<https://kskedlaya.org/18.787/frob-struct.pdf>.

## 4. Arithmetic consequence for geometric connections

Let $`k`$ be a number field, let $`s\in k`$ be an ordinary point of a connection $`Y'=A(t)Y`$ defined over $`k(t)`$, and center the parameter at $`s`$. Assume that, outside a finite set of finite places, this connection has full local convergence on the open residue disc centered at $`s`$.

**Corollary 4.1.** If a normalized projective horizontal solution at $`s`$ has coefficients in $`\mathcal O_k[S^{-1}]`$, then its normalized linear lift also has coefficients in $`\mathcal O_k[S'^{-1}]`$ for a finite set $`S'\supset S`$.

**Proof.** Enlarge $`S`$ to include bad reduction, nonintegral initial data, and denominators of the chosen local frame. At every remaining place, apply Theorem 2. The intersection of the valuation rings at those places is $`\mathcal O_k[S'^{-1}]`$. $`\square`$

This applies in particular to Gauss–Manin connections of smooth proper families with good reduction above the initial point. For a fixed algebraic family and fixed ordinary algebraic initial point, all the spreading-out and good-reduction exclusions involve only finitely many primes. It also applies to their duals, tensors, symmetric and exterior powers, and direct summands. More generally it applies to subquotients defined by algebraic differential subbundles: after trivializing the ambient analytic connection by a full-disc horizontal basis, a differential subbundle becomes a constant subspace; a quotient is constant as well.

Integral lattices are not being silently identified. Choose a frame regular at the initial point and spread that frame over a ring of $`S`$-integers. Any fixed algebraic change between two such local frames, together with its inverse, has integral Taylor expansion outside finitely many places. Such changes preserve the asserted finite support of denominator primes. If a rational differential isomorphism between two ordinary systems is initially presented with a possible pole at the initial point, it actually has no pole: the leading polar term in its derivative would have order one higher than the poles in $`AG-GB`$. The same argument applies to its inverse.

For irreducible rational Gauss hypergeometric equations, the usual cyclic-cover geometric realization gives this full-convergence property on every good ordinary residue disc. Frobenius may permute the character factors. This does not obstruct the argument: one may use the full Gauss–Manin module, or iterate Frobenius until it fixes the chosen character factor. Thus the corollary covers the nonresonant example $`{}_2F_1(1/7,2/7;4/7;t)`$ as well as the resonant families treated in R5.

## 5. Consequences for further work

1. In the geometric situation, there is no need to seek successively longer $`p^r`$ windows. The analytic argument gives the whole series at every good prime at once.

2. For a second-order scalar equation $`y''+P y'+Qy=0`$, a fully $`S`$-integral ordinary-point Riccati solution $`f=y'/y`$, normalized by $`y(0)=1`$, forces $`y\in\mathcal O_k[S'^{-1}][[t]]`$. Conversely such a normalized integral $`y`$ gives an integral $`y'/y`$. Thus at full-convergence ordinary points the Riccati finite-denominator question is equivalent to the corresponding normalized single-linear-solution question.

3. A known single-solution algebraicity theorem for a geometric connection transfers directly to its projectivization. The R5 $`\omega(p)`$ bridge remains useful for finite-prefix statements, while the present result gives a strictly stronger full-series conclusion from full projective integrality.

4. The remaining issue for arbitrary nonresonant Gauss systems is arithmetic algebraicity of a **single globally bounded linear solution at an ordinary point**. Standard interlacing criteria for the distinguished hypergeometric expansion at a singular point do not answer this ordinary-point question. Nor does a theorem requiring a full basis of globally bounded solutions apply to one selected initial vector.

## 6. Precise boundary

The scalar local example

```math
u(t)=\exp(t^p),\qquad u'/u=p t^{p-1}
```

has integral logarithmic derivative and fails integrality first at degree $`p^2`$. Its radius is $`p^{-1/(p(p-1))}<1`$; hence it fails exactly the hypothesis used here. It is not a counterexample to Theorem 2.

The conclusion cannot be inferred from nilpotence of the mod-$`p`$ curvature alone. R5's scalar divided-iterate estimate only gives the $`p^2`$ window under that weaker assumption. Full local convergence, or a source of it such as geometric Frobenius, is the genuinely additional input in this note.

No assertion here proves that all globally nilpotent connections are geometric, that all their ordinary solutions have full $`p`$-adic radius at every good prime, or that a single ordinary-point globally bounded linear solution is automatically algebraic.
