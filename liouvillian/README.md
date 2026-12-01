# Arithmetic rigidity of Liouvillian differential germs

Research draft v0.1, 1 December 2026. Author: Zhijie He (author review pending).

[Manuscript (LaTeX)](main.tex)

## Mathematical scope

The manuscript treats the finite-denominator assertion of Litt Problem 1 for ordinary rational ODEs of arbitrary order under the Liouvillian hypothesis. It also formulates a stronger differential-field rigidity theorem: a globally bounded Laurent–Puiseux germ generates, under algebraic and differential operations, no transcendental Liouvillian germ over the algebraic germ field.

The proof has three principal components:
1. A first-order affine witness obtained by Puiseux descent through a finite Liouvillian tower.
2. Stability of globally bounded germs under algebraic and differential operations; positive radii for ordinary ODE solutions.
3. Global nilpotence for G-functions and coefficientwise reduction, yielding zero full p-curvature for an affine rank-two connection, followed by the established solvable p-curvature theorem.

The unrestricted Litt Problem 1 and the superlinear finite-window Lam–Litt conjecture are not claimed solved.

## Build

With a standard TeX Live installation:
```sh
cd liouvillian
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The GitHub Actions build is separate from the existing Painleve II paper. A successful build provides a PDF artifact, but compilation does not certify the mathematical proof.

## Editorial status

This is an AI-assisted research draft, not a submission-ready or refereed paper. AI materially contributed to the mathematical reasoning, proof reconstruction, literature triage and manuscript text. Author review, independent expert verification, source-by-source checking and priority review are outstanding. The author must supply contact information and verify compliance with the target journal's authorship and AI rules before submitting. See [ANT submission guidelines](https://msp.org/ant/about/journal/submissions.html). No claim of exclusive novelty is made.

The original repository paper and its checksum manifest have not been replaced.
