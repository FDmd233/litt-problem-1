# Projective-to-linear integrality bridge

> Archival research draft, substantially AI-assisted, not independently refereed. See the [repository disclosure](../../../AI_ASSISTANCE.md). References to original-package scripts do not imply those scripts are included here.

Research date: 2026-11-19. This is a proof developed in the present research chain; no priority claim is made. It does not solve Litt #1 for arbitrary rational ODEs.

## 1. Setup

Let `A(z) ∈ Mat_r(Q(z))` be regular at `z=0`, and consider `Y'=AY`. Work in the projective chart whose last coordinate is nonzero. A projective formal horizontal solution is represented by

```math
v=(f_1,\ldots,f_{r-1},1)^T,\qquad
v'=Av-\lambda v,\qquad \lambda=(Av)_r.
```

The normalized horizontal lift is

```math
u'=\lambda u,\quad u(0)=1,\qquad Y=uv.
```

Thus `Y'=AY` and `Y(0)=v(0)`. For a prime `p` at which `A` has integral Taylor coefficients, write

```math
\nabla=\partial_z-A,\qquad \Psi_p=\nabla^p
```

on `F_p[[z]]^r`. Since `∂_z^p=0` on this ring, `Ψ_p` is an `F_p[[z]]`-linear matrix. Suppose `Ψ_p^e=0` for some `e≥1`; one may always take `e=r` if the p-curvature is nilpotent.

All integrality statements below concern ordinary Taylor coefficients, not divided-power coefficients. Number fields work identically after excluding the finitely many ramified primes.

## 2. Scalar lemma

**Lemma.** Let `λ∈Z_p[[z]]` and suppose the scalar connection `∂−λ` has zero p-curvature after reduction. If

```math
u'=\lambda u,\qquad u(0)=1,\qquad u=\sum_{n\ge0}u_nz^n,
```

then

**(S)**

```math
v_p(u_n)\ \ge\ \lfloor n/p\rfloor-v_p(n!)
=-\sum_{j\ge2}\lfloor n/p^j\rfloor.
```

In particular, `u_n` is p-integral for every `0≤n<p²`.

**Proof.** Put `L=∂+λ`. The elementary scalar p-curvature identity is

```math
(\partial+\bar\lambda)^p
=\partial^p+\bar\lambda^p+\partial^{p-1}\bar\lambda.
```

The analogous identity for `∂−λ` shows that its p-curvature vanishes exactly when that of `L` vanishes. Consequently `L^p` maps `Z_p[[z]]` into `pZ_p[[z]]`. Thus `T=L^p/p` is a well-defined `Z_p`-linear endomorphism of `Z_p[[z]]`. Writing `n=qp+s`, `0≤s<p`, gives

```math
L^n(1)=p^qT^qL^s(1)\in p^qZ_p[[z]].
```

Successive differentiation of `u'=λu` gives `u^{(n)}=uL^n(1)`, hence `n!u_n=(L^n1)(0)`. Legendre's formula for `v_p(n!)` proves (S). ∎

The local `p²` threshold is sharp for this lemma: take `λ=pz^{p-1}`. Then `u=exp(z^p)`, its coefficients below `p²` are p-integral, and `[z^{p²}]u=1/p!` is not. This local example is not a Litt counterexample and varies with `p`.

## 3. Full projective integrality

**Theorem A.** In §1, suppose all `f_i∈Z_p[[z]]` and `Ψ_p` is nilpotent. Then the normalized horizontal lift `Y=uv` has p-integral coefficients through degree `p²−1`.

**Proof.** The free rank-one direct summand `Z_p[[z]]v` is preserved by `∇`, with induced scalar connection `∂−λ`. After reduction, its p-curvature is multiplication by a scalar `β∈F_p[[z]]`. The ambient p-curvature is nilpotent, so `β^e=0`. The coefficient ring is a domain, so `β=0`. Apply the scalar lemma and multiply `u` by the integral vector `v`. ∎

This argument does **not** assert that `u` is p-integral to all orders.

## 4. Finite-prefix theorem

**Theorem B.** Suppose only the coefficients of all `f_i` through degree `N≥p−1` are p-integral. Assume `Ψ_p^e=0`. Set

**(B)**

```math
M=\min\!\left\{p^2-1,\ p-1+\left\lceil\frac{N-p+1}{e}\right\rceil\right\}.
```

Then all coefficients of the normalized lift `Y` through degree `M` are p-integral.

**Proof.** Let `v_N` be the degree-`N` truncation of `v`, keeping its last coordinate identically `1`, and put `λ_N=(Av_N)_r`. Both are integral formal series. Because `v_N−v=O(z^{N+1})` and `λ_N−λ=O(z^{N+1})`,

**(1)**

```math
\nabla v_N=-\lambda_Nv_N+R,
\qquad R\in z^N Z_p[[z]]^r.
```

Inductively, application of `∇` lowers the order of an error term by at most one. Therefore

**(2)**

```math
\nabla^p v_N=(\partial-\lambda_N)^p(1)v_N+O(z^{N-p+1}).
```

Reduce (2) modulo `p`. Write `L_0=N−p+1`, `β=(∂−\bar λ_N)^p(1)`. Then

```math
\Psi_p\bar v_N\equiv\beta\bar v_N\pmod{z^{L_0}}.
```

Since `Ψ_p` is linear over `F_p[[z]]`, its `e`-th power gives `β^e \bar v_N≡0 mod z^{L_0}`. The last coordinate of `v_N` is `1`, hence

**(3)**

```math
\mathrm{ord}_z\,\beta\ge K:=\left\lceil L_0/e\right\rceil.
```

Write `\bar λ_N=Σ_{j≥0}a_jz^j`. The scalar p-curvature formula gives, up to a sign irrelevant here,

**(4)**

```math
\beta=\pm\sum_{j\ge0}
\bigl(a_j^p-a_{p(j+1)-1}\bigr)z^{pj}.
```

Set `T=K+p−1`. If `p(j+1)−1<T`, then `pj<K`, and (3)–(4) imply the relation

**(5)**

```math
a_{p(j+1)-1}=a_j^p.
```

One can consequently extend the first `T` coefficients `a_0,...,a_{T−1}` to a formal series `\lambda^* mod p` satisfying (5) for **every** `j`: process coefficient indices in increasing order; at index `m≡p−1 mod p`, prescribe the coefficient from the already chosen index `(m+1)/p−1`; all other new coefficients are free. Compatibility at already fixed indices is exactly what was just checked.

Lift this extension to `λ*∈Z_p[[z]]`, choosing its first `T` coefficients to equal those of `λ_N` exactly. Its scalar p-curvature vanishes, so the scalar lemma gives p-integrality of the coefficients below `p²` of `u*`, defined by `(u*)'=λ*u*`, `u*(0)=1`. Since `λ*` and `λ_N` agree through degree `T−1`, their normalized scalar solutions agree through degree `T`. Since `T≤N` for `N≥p−1`, those coefficients also agree with the original `u`. Thus `u` is integral through degree `M` in (B). Because `M≤N`, multiplication by `v` proves the same assertion for `Y`. ∎

Two points are essential: (i) the auxiliary `λ*` is used only to prove a finite-prefix assertion and need not arise from `A`; (ii) no nonintegral tail of the original `f_i` has been reduced modulo `p`.

## 5. Consequences

### 5.1 Transfer of omega-integrality

Suppose `A` has nilpotent p-curvature at almost all primes. If the projective solution is `ω(p)`-integral with `ω(p)/p→∞`, Theorem B shows that its normalized linear lift is `\widetilde\omega(p)`-integral with

```math
\widetilde\omega(p)=
\min\!\left\{p^2-1,\ p-1+
\left\lceil\frac{\omega(p)-p+1}{r}\right\rceil\right\},
\qquad \widetilde\omega(p)/p\to\infty.
```

The converse is immediate: if a normalized linear solution has last coordinate `1+O(z)` and is integral through degree `N`, formal division preserves integrality through `N`. Thus, for globally nilpotent ordinary connections, projective omega-integrality and normalized linear omega-integrality are equivalent.

### 5.2 Transfer of a linear denominator window

For fixed positive integer `C` and sufficiently large `p`, integrality of the projective coordinates through `eCp` implies integrality of the linear lift through `Cp`: insert `N=eCp` into (B), and use `Cp<p²`.

Consequently, any theorem forcing a nonintegral coefficient of the fixed normalized linear solution before `Cp` at infinitely many primes forces a nonintegral coefficient of a projective coordinate before `eCp` at those primes (after discarding finitely many primes).

### 5.3 G-function lift under full S-integrality

Under full projective S-integrality, (S) bounds the good-prime contribution to the logarithm of the common denominator of `u_0,...,u_n` by

```math
n\sum_p\frac{\log p}{p(p-1)}=O(n).
```

At the finitely many bad primes, the ordinary rational linear system `Y'=AY` gives an exponential bound on the denominators of its Taylor coefficients. The same applies to `u=Y_r`. Complex convergence gives an exponential archimedean bound. Therefore `u` is a G-function. In fact every coordinate of `Y` is a G-function: at good primes multiplication by the integral vector `v` preserves the same monotone bound (S), while at the finitely many bad primes the linear system itself supplies the exponential denominator bound; all coordinates satisfy linear ODEs and converge near the ordinary initial point.

This conclusion is weaker than S-integrality of `Y`, but the stronger finite window `p²−1` is already enough for known omega-integrality algebraicity theorems.

## 6. Application to known linear results

Lam–Litt, *Algebraicity and integrality of solutions to differential equations*, arXiv:2501.13175, proves omega-integrality algebraicity results for linear connections. Their Theorem 4.1.1 states that for a non-isotrivial family of genus-one curves and `n>0`, every nonzero horizontal solution in `Sym^n H^1_dR` fails omega-integrality.

Whenever such a known linear omega-integrality theorem applies to `A`, Theorem B transfers it to the associated projective differential equation. A fully supported class is the tensor category generated by **one** non-isotrivial genus-one Gauss–Manin connection: its differential Galois group is `SL_2`, so its representations decompose into the trivial representation and positive symmetric powers. A horizontal section with omega-integrality has zero projection to every positive symmetric-power summand, by Theorem 4.1.1. Its remaining trivial part is algebraic. These decompositions preserve local integrality outside finitely many primes because their rational horizontal change-of-basis maps extend invertibly at an ordinary point. Therefore arbitrary-rank projectivizations in this single-family tensor category satisfy the desired algebraicity criterion. This is broader than the rank-two elliptic Riccati equation.

Litt's May 2025 slides state a broader tensor-category formulation involving families of genus-one curves. The present application does not need that broader slide statement and does not claim that Theorem 4.1.1 alone proves every tensor-product assertion for several unrelated families.

This transfer is a deduction from a known theorem plus the elementary bridge above; it is not a solution to the unresolved general linear omega-integrality conjecture.

### Grassmannians and matrix Riccati equations

The same argument applies to horizontal `k`-planes by the Plücker embedding into `P(∧^k E)`. In a Grassmannian graph chart, the entries of the graph matrix determine the normalized Plücker coordinates by minors, so S-integrality and omega-integrality of the graph matrix imply the same properties for the Plücker line. The induced p-curvature on `∧^k E` is nilpotent whenever that on `E` is nilpotent (it is the exterior-power Lie-algebra action, a sum of commuting nilpotent actions). Apply Theorem B to that linear representation. Thus an applicable linear omega-integrality theorem for the tensor category transfers to the associated matrix Riccati equation and, by compatible Plücker embeddings, to horizontal flags. This adds no assumption about an algebraic particular solution of the nonlinear system.

### Cycle-class initial conditions in arbitrary degree

There is a separate application beyond genus-one families. Lam–Litt Theorem 3.1.1 states linear omega-integrality algebraicity for a Gauss–Manin horizontal section whose initial value is the de Rham class of an algebraic cycle, in its stated smooth projective setup. Suppose a projective initial line contains such a nonzero cycle class, and the projective horizontal section through that line is omega-integral. Choose the normalized horizontal lift, and multiply it by the fixed nonzero scalar needed to give the cycle-class initial value. After enlarging the number field and excluding finitely many primes if necessary, multiplication by this scalar preserves omega-integrality. Gauss–Manin p-curvature is nilpotent; Theorem B supplies linear omega-integrality; Theorem 3.1.1 makes the linear section algebraic. Its projectivization is therefore algebraic. The exact cycle-class hypothesis from the cited theorem remains essential; it is not replaced by an arbitrary de Rham vector.

### Scalar nonlinear realization

Let

```math
w^{(r)}+c_{r-1}w^{(r-1)}+\cdots+c_0w=0
```

be ordinary at the initial point, and set `g=w'/w` with `w(0)=1`. Each ratio `w^{(j)}/w` is the differential polynomial `B_j(g)` defined by

```math
B_0=1,\quad B_{j+1}=B_j'+gB_j.
```

The generalized Riccati equation is

```math
B_r(g)+c_{r-1}B_{r-1}(g)+\cdots+c_0=0.
```

It is an ordinary rational scalar ODE of order `r−1` because `B_r` has leading derivative `g^{(r−1)}` with coefficient `1`. S-integrality of `g` implies S-integrality of all projective ratios. Omega-integrality also transfers to the ratios with only the fixed loss `r−2` in the truncation length. Thus the bridge gives genuine scalar ordinary nonlinear families of arbitrary order covered by the applicable linear omega-integrality theorem.

For example, the symmetric-square equation of `y''+ay'+by=0` is

```math
w'''+3aw''+(a'+4b+2a^2)w'+(2b'+4ab)w=0.
```

Its logarithmic derivative satisfies the explicit second-order ordinary nonlinear equation

```math
g''+3gg'+g^3+3a(g'+g^2)
+(a'+4b+2a^2)g+(2b'+4ab)=0.
```

Taking the Legendre Picard–Fuchs coefficients `a=(1−2z)/(z(1−z))`, `b=−1/(4z(1−z))`, and any rational ordinary initial point `z=s≠0,1`, Theorem 4.1.1 and the bridge imply that **every rational initial pair `(g(s),g'(s))` has infinitely many denominator primes**, and indeed fails omega-integrality. This is a nonlinear order-two statement; it is not restricted to the Veronese image of rank-two initial data.

Explicitly, writing `Q=z(1−z)`, this second-order equation is

```math
\boxed{\quad
g''=-3gg'-g^3-3\frac{Q'}Q(g'+g^2)
-\frac{(Q')^2-3Q}{Q^2}g+\frac{Q'}{2Q^2}.
\quad}
```

Its right-hand side is regular at every `(s,d,e)` with `s∈Q\setminus{0,1}` and `d,e∈Q`. The associated normalized linear solution has jet `w(s)=1`, `w'(s)=d`, `w''(s)=e+d²`, so its initial vector is always nonzero. This checks the actual ordinary-point hypothesis and the initial condition in the cited theorem, rather than only a formal elimination identity.

For each fixed rational initial pair, failure of omega-integrality means there exist a constant `C>0` and infinitely many primes `p` for which some coefficient of the Taylor series of `g` at `s` of index at most `Cp` is not p-integral. This conclusion follows from Theorem B and the linear theorem; the present proof does not calculate an effective numerical `C`.

## 7. Remaining obstruction

For a general globally nilpotent rank-two connection with no algebraic particular solution, the bridge reduces the single-integral-projective-solution problem to the still-unresolved linear omega-integrality problem for its normalized lift. It does not prove the latter for arbitrary connections.

Outside global nilpotence, an invariant formal line may have nonzero scalar p-curvature, so the scalar lemma does not apply without additional work.

## References

1. Yeuk Hay Joshua Lam and Daniel Litt, *Algebraicity and integrality of solutions to differential equations*, https://arxiv.org/pdf/2501.13175, especially §4 and Theorem 4.1.1.
2. Daniel Litt, *On the converse to Eisenstein's last theorem*, May 15, 2025, https://www.math.ucdavis.edu/static/thurston2025/litt-slides-2.pdf, slides 39, 46–48.
3. Alin Bostan, Xavier Caruso, Julien Roques, *Algebraic solutions of linear differential equations: An arithmetic approach*, https://doi.org/10.1090/bull/1835, for standard p-curvature conventions and background.
