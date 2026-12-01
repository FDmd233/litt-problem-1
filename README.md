# Arithmetic Results for Litt Problem 1

**Zhijie He · Research preprints · 2026**

This repository contains two distinct results related to Litt Problem 1. Neither is claimed to solve the unrestricted problem.

## 1. The zero-initial Painlevé II family

We study
\[
y''=2y^3+ty+A,\qquad y(0)=y'(0)=0.
\]

For every prime $p>3$, the manuscript determines the first possible denominator obstruction as an explicit polynomial in the parameter:
\[
H_p(A)=C_p A\prod_{j=1}^{\lfloor p/6\rfloor}(A^2-9j^2),
\]
with $C_p\in\mathbb F_p^\times$ given explicitly.

For rational $A=a/b$ in lowest terms, the first obstruction is eventually determined by finitely many residue classes of $p$ modulo $3b$ when $b\ge3$, and modulo $6$ when $b=2$. The paper gives the corresponding natural densities. It also proves the finite-denominator classification within this zero-initial family.

- [PDF](paper/main.pdf)
- [LaTeX source](paper/main.tex)
- [Exact recurrence and obstruction checks](verification/verify_pii_obstruction.py)
- [Prime-congruence checks](verification/verify_prime_sieve.py)

The finite computations check instances and implementation consistency; the all-prime statements are proved in the manuscript.

## 2. Liouvillian differential germs

The second manuscript proves the finite-denominator implication of Litt Problem 1 for Liouvillian formal solutions of ordinary rational differential equations of arbitrary order.

Its main structural statement concerns globally bounded Laurent–Puiseux germs. A finite Puiseux descent through a Liouvillian tower produces a first-order affine differential equation in every nontrivial algebraically closed differential intermediate field of the type specified in the paper. The resulting rank-two module is controlled by global nilpotence of G-function modules and Bost's theorem for flat principal bundles with solvable neutral structural group.

- [PDF](liouvillian/main.pdf)
- [Complete LaTeX source](liouvillian/main.tex)
- [Citation metadata](liouvillian/CITATION.cff)

This is a Liouvillian case, not a solution of the unrestricted problem. In particular, it does not establish the finite-denominator implication for arbitrary ordinary rational ODEs.

## Prior work and scope

The Painlevé II manuscript distinguishes its first-obstruction polynomial from the classical classification of rational Painlevé II solutions and from the modular congruences for Yablonskii–Vorob'ev polynomials. The [prior-art map](PRIOR_ART.md) records the relevant sources and the limits of the comparison.

## Reproduction

With Python 3, TeX Live, and latexmk installed:

~~~sh
make verify
make pdf
make liouvillian-pdf
~~~

The verification target runs both exact-arithmetic programs in normal and optimized Python modes, then checks the SHA-256 manifest. The GitHub Actions workflows rebuild the manuscripts and update the generated PDF and manifest.

## Citation and disclosure

- [Painlevé II citation metadata](CITATION.cff)
- [Liouvillian manuscript citation metadata](liouvillian/CITATION.cff)
- [AI assistance disclosure](AI_ASSISTANCE.md)

AI tools materially contributed to mathematical exploration and proof drafting; the contribution is disclosed in the repository. The named human author is responsible for the mathematical content.
