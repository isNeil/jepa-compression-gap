# A Sharp Dimension-Free Compression Gap for Predictive Representations

**Neil Wang** · Technical note · v1.0 · December 2026 · [DOI 10.5281/zenodo.25551831](https://doi.org/10.5281/zenodo.25551831)

[Read the proof (4-page PDF)](paper/compression_gap.pdf) · [Lean theorem](lean/CompressionGap.lean) · [Sharpness](lean/Sharpness.lean) · [Verification log](verification/lean.txt)

This note proves [Conjecture 1](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/questions/SPEC.md) of Tianhao Chen’s [*What Does a Predictive Objective Select?*](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/papers/I/paper.pdf#page=28). It gives an explicit penalty for leaving the preferred subspace, uniform over all positive dimensions and all allowed residual contractions.

## Result

With the notation and hypotheses of [the original specification](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/questions/Open172.lean), the bound is

$$
\lVert C\rVert_F^2 + (\lambda^2-s^4)\lVert R\rVert_F^2 + (a\Delta-2k^2)\lVert V\rVert_F^2 \le d\lambda^2.
$$

Taking the smaller coefficient gives the conjectured positive gap. The earlier estimate in Theorem 4.2 gives a residual coefficient of $\lambda^2-2s^4$, which is nonpositive throughout the range of the conjecture. The new coefficient stays positive down to the strict threshold $\lambda>s^2$.

**Why the threshold is sharp.** Take $d=1$, $U=V=0$, $R=1$ and $H=s^2$. The residual coefficient can be at most $\lambda^2-s^4$. This witness concerns arbitrary matrix contractions. Sharpness for realizable Gaussian encoders and optimality of the second coefficient remain separate questions.

**Proof idea.** The symmetric and skew parts of a general contraction need not commute. The proof tracks the resulting mixed term by using the norm bounds for both the contraction and its transpose. A completion of squares then controls the full expression without a simultaneous diagonalization assumption.

## Reproduce the Lean check

Install Git, curl, shasum and [Elan](https://github.com/leanprover/elan). Run from the repository root in a Bash environment with network access for setup.

```sh
bash lean/setup.sh
bash lean/verify.sh
```

Setup downloads Chen’s unmodified statement at revision `f194db5e445718a02d89e164c0434bbf58a406f0`, verifies its SHA-256 digest and fetches the pinned dependencies. The proof uses Lean 4.24.0. Verification builds the local modules in a fresh temporary directory with warnings treated as errors. It checks the exact target type and the axiom list of each result. A successful run ends with `Verified.`

| Declaration | Scope |
|---|---|
| [`Proof.decompose`, `Proof.correction`](lean/Algebra.lean) | Trace identities (4) and (5) |
| [`Proof.bound`](lean/Bounds.lean) | Nonnegativity of the completed squares |
| [`Proof.sharp`, `Proof.op1`](lean/CompressionGap.lean) | Two penalties and the original `Open172.CompressionGap` |
| [`Proof.residual_ceiling`, `Proof.threshold`](lean/Sharpness.lean) | Optimal residual coefficient and necessary threshold |

The four final declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. The verification covers the matrix result. The Gaussian application uses Chen’s reduction on page 28. The second conjecture, `Open172.JointPrice`, is outside the scope of this note.

## Supporting files

- Run `python3 verification/check_certificate.py` for exact rational checks of the identities and equality cases. These examples use only the Python standard library.
- The checked-in algebra proof can be regenerated with `(cd lean && python3 gen.py)`. Python is optional for Lean verification.
- Run `tectonic paper/compression_gap.tex` to rebuild the [manuscript](paper/compression_gap.tex).

## Attribution and status

Tianhao Chen posed the conjecture and supplied the formal statement. AI assistants contributed to proof discovery, alternative derivations, Lean formalization, verification scripts and writing. This note has not undergone external peer review. For reproducible references, cite the revision used according to [CITATION.cff](CITATION.cff).

## Licenses

Copyright © 2026 Neil Wang. The manuscript and documentation use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original Lean proofs and scripts use [MIT](LICENSES/MIT.txt). See the [license guide](LICENSE.md) for file coverage and third-party materials.
