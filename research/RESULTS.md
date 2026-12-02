# Litt Problem 1 and Lam–Litt (2025): research results

Collection date: 2 December 2026. These are substantially AI-assisted research materials, not independently refereed results. [Disclosure](../AI_ASSISTANCE.md). No priority claim is made.

## Exact scope

For an ordinary rational ODE with rational initial jet, let (A) denote algebraicity, (B) finite denominator-prime support, and (C) integrality through degree \(M_p\), with \(M_p/p\to\infty\). Eisenstein gives (A) implies (B), and (B) implies (C) asymptotically. [Litt Problem 1](https://www.problemsilike.com/1) asks for (B) implies (A). [Lam–Litt, Conjecture 1.1.1](https://arxiv.org/abs/2501.13175) asks for the stronger (C) implies (A). Neither unrestricted implication has been established by this project.

## Manuscripts and recovered proof texts

| Result | Evidence and scope |
|---|---|
| Arbitrary-order Liouvillian solution and differential-field rigidity (L1-01, 34, 35) | [Latest PDF](../liouvillian/main.pdf), [source](../liouvillian/main.tex), [audit](../liouvillian/PROOF_AUDIT.md). The v0.2.0 manuscript uses independent Puiseux descent, globally bounded germs and solvable-group p-curvature. The intermediate-field lemma, constant-field descent and arithmetic argument require independent expert review. It does not establish the general superlinear-window claim. |
| Painlevé II zero-initial family (L1-05) | [Latest PDF](../paper/main.pdf), [source](../paper/main.tex), [checks](../verification/verify_pii_obstruction.py). For \(y''=2y^3+ty+A\), zero initial jet, the three conditions are equivalent precisely at \(A\in3\mathbb Z\). The manuscript includes exact first-obstruction polynomial and density classification. |
| Balanced cyclic hypergeometric family (L1-61) | [Proof collection](balanced-cyclic/README.md). Every rational initial jet at the specified ordinary center, every order, with finite classification including resonance and termination and a positive-density linear bad window. Specialist audit pending. |
| Projective-to-linear bridge (L1-12) | [Finite-window proof](balanced-cyclic/prior_selected/R5_projective_linear_bridge.md) and [full-disc strengthening](balanced-cyclic/proofs/stronger_lift.md). Nilpotent curvature of exponent \(e\) gives the stated finite lift \(\min(p^2-1,p-1+\lceil(N-p+1)/e\rceil)\); full-disc convergence is a separate hypothesis for all-order lifting. |
| Inverse-power clock equations (L1-26) | [Proof draft](inverse-powers.md). Rank-two rational linear source, ordinary nonlinear time equation; all-rank extension requires additional primitive/state integrality. |
| Structural and affine results (L1-30, 46–50) | [Detailed note](structural-and-affine.md). No-algebraic-solution and linear-observation results, fixed-observation precision, and exact affine/Euler reduction. The cubic denominator problem and the general superlinear-window problem remain open. |

The Painlevé II and Liouvillian PDF, TeX, and existing verification files are unchanged. The current Liouvillian manuscript is later than the earlier Srinivasan-dependent proof draft; the latter is not substituted for it.

## Further research-draft results

The following records summarize additional developed results in their original restricted scope. They are not new independent proof releases; the source PDFs and supporting certificates for these rows have not all been imported. All require source-level audit before being used as established theorems.

| Archive ID | Reported result and limitations |
|---|---|
| L1-02 / R30 | Transversely affine codimension-one foliations on algebraic surfaces: ordinary S-integral leaves algebraic. Depends on the precise foliation classification, invariant multisections and finite covers. A Liouvillian first integral is not a Liouvillian solution. |
| L1-03 / R29 | Fixed finite algebraic cover with a closed rational one-form multiplier; S-integral algebraization and proposed linear bad-window theorem. Higher dimension requires an appropriate independent system of closed forms. Cartier, Bost and ramification precision need audit. |
| L1-04 / R5 | Solvable identity component of the minimal D-finite differential Galois group; S-integral algebraicity. Not general nonlinear ODEs. |
| L1-06, 13 | Airy–Riccati, polynomial Riccati and specified irreducible resonant Gauss–Riccati denominator obstructions. Retain parameter and ordinary-center hypotheses. |
| L1-07 | Meromorphic-continuation algebraization for selected Painlevé families, not general PVI. |
| L1-08, 09, 29 | Picard-type Painlevé VI, Picard/Hitchin Okamoto orbits and specified integral/half-integral exponent sectors. Check phase-space charts and parameter conventions. |
| L1-10 | Specified PVI positive-density integrality example and second-layer dormant/Witt descent. All-order return needs audit; positive-density integrality does not refute cofinite-prime integrality. |
| L1-11, 14, 15 | Fixed-degree algebraization, curvature kernel and spectral/Hankel height criteria. These have uniform degree, precision and prime-weight hypotheses; no general cross-prime bridge follows. |
| L1-16 / R31 | Polarized weight-one geometric systems of arbitrary rank, ordinary algebraic initial line: claimed algebraicity or \(O(p)\) first bad coefficient at positive upper weighted density. Genuine compatible geometric realization and fixed-vector escape/Verschiebung are essential. |
| L1-17 / R32 | High-rank adjoint initial values \(\operatorname{End}_0(V)\) for simple connected monodromy. Fixed-tensor geometric argument; scalar line excluded. |
| L1-18 / R33 | Grassmann initial planes for full standard symplectic monodromy and certain same-side SL signatures. Crossing signatures not covered. |
| L1-19, 32 | Weight-two rank-three cyclotomic models \(\theta^3-z(\theta+b)^3\), \(b=1/3,2/3\). Specified centers and weighted prime divergence, not arbitrary weight two. |
| L1-20 / R34 | Primitive K3 weight-two Kuga–Satake approach. Actual relative crystalline-compatible embedding and strong divisibility, not merely complex flat embedding. |
| L1-21 / R35 | Effective tensor systems from arbitrary tensor powers of abelian weight-one variations with no Tate shift. Requires compatible relative Frobenius and filtration hypotheses. |
| L1-22 / R36 | Nonmaximal Tate displacement \(V\hookrightarrow W^{\otimes d}(s)\), \(d>\max(2,g)s\), and specified invariant-tensor improvements. General high displacement not covered. |
| L1-23, 59 | Newton slope intersection; genus-six cyclic family \(y^7=x^5(1-x)^5(1-zx)\); Gauss parameters \((1,2;4)/7\). Single-prime \(2339\) certificate is not an infinite-prime result; global conclusions depend on R29–31. |
| L1-25 | Generalized Chazy ordinary-jet classification draft, subject to parameter conditions. |
| L1-27 | Ordinary-ization and ramification obstruction for proposed singular-center counterexamples. |
| L1-28 | Algebraic independence of distinct cubic-ODE solutions, draft. This is not a denominator-infinitude theorem. |
| L1-31 / R29–30 | Mixed CM signatures, high even rank and special rank-two geometry. Frobenius compatibility and fixed-subspace arguments require audit. |
| L1-36–40 | Lucas compression, elliptic inverse integrals and autonomous flows, rank-one slopes, height gaps and full-rank KS. Explicit additional hypotheses remain essential. |
| L1-41 / R20 | Arbitrary-codimension closed rational form kernels and solvable Maurer–Cartan superlinear-window algebraization. Fixed ordinary etale cover, Bost and truncation estimates; not general semisimple systems. |
| L1-42 | Quintic cyclic-cover geometric case and nilpotent linearization, with actual compatible geometry. |
| L1-51 | \(f'=f^2Q(tf)\), rational \(Q\) regular at zero, reduced by inversion to a rank-one logarithmic derivative; nonzero initial value, zero solution separately algebraic. |
| L1-52 / R13 | Low-dimensional abelian period mixtures: fixed finite collection of Q-defined abelian schemes of dimension at most two, fixed algebraic center, algebraic period observations; symplectic envelope. Precise normalized period field and arithmetic hypotheses; not arbitrary dimension or source field. |
| L1-53, 54, 56, 57 | Cubic characteristic-p Frobenius curves, ordinary-output and finite-state restrictions, stagewise lifts and Witt towers. Local lifting is not a fixed global integral initial value. |
| L1-55 / R17 | Autonomous \(f'=R(f)\), \(R(a)\ne0\), nonexact \(dy/R\): claimed first bad index \(p(\nu_p+1)\le rp\), valuation \(-1\), in the finite-residue-pole setup. Audit Cartier and Chebotarev hypotheses and separate general-curve bounds. |
| L1-58, 60 | Abelian-surface logarithm lemma and geometric deformation bounds; genuine compatible geometry only. |
| L1-62 | Conditional local degree and precision criterion for a fixed jet. Uniform bounds have not been obtained for arbitrary rational ODEs. |

Unrecovered historical fragments and unsupported solution claims are not presented as results. The above is a mathematical status index, not a claim that all original files have been transferred or that all listed draft claims are correct.

## Main remaining proof obligations

1. For a genuinely nonlinear ordinary ODE without covered Liouvillian or geometric structure, show infinitely many denominator primes or exhibit an admissible fixed transcendental integral solution. In particular \(y'=y^3+t,\ y(0)=0\) is still unresolved in this sense.
2. For the superlinear window, even the Euler equation \(y'=y+1/(1-t)\) reduces to excluding \(v_p(a+\sum_{k\ge0}k!)\to\infty\) for one fixed \(a\in\mathbb Q\); the finite-prime case does not settle it.
3. Verify the compatible geometric and density arguments before using the later R29–36 claims as general tools.

The intended endpoint is a proof or admissible counterexample for the fully quantified problem, not an accumulation of exclusions. 
