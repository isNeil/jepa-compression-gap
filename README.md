# A Sharp Dimension-Free Compression Gap for Predictive Representations

**Neil Wang** · [PDF](paper/compression_gap.pdf) · [Lean proof](lean/CompressionGap.lean)

We prove [Tianhao Chen’s compression gap conjecture](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/papers/I/paper.pdf#page=28) and determine the exact dimension-free compression gap.

## Result

With the notation and hypotheses of [the original specification](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/questions/Open172.lean), the bound is

$$
\lVert C\rVert_F^2 + (\lambda^2-s^4)\lVert R\rVert_F^2 + (a\Delta-2k^2)\lVert V\rVert_F^2 \le d\lambda^2.
$$

Both coefficients are simultaneously attainable and individually optimal. For fixed parameters in the conjecture, the largest common coefficient on the sum of the two energies is

$$
\delta_*=\min\{\lambda^2-s^4,\ a\Delta-2k^2\}.
$$

The earlier estimate in Chen’s Theorem 4.2 gives a residual coefficient of $\lambda^2-2s^4$, nonpositive throughout the range of the conjecture. The sharp coefficient stays positive down to the strict threshold $\lambda>s^2$.

**Why two dimensions suffice to establish optimality.**

- In dimension one, take $U=V=0$, $R=1$ and $H=s^2$. This isolates the residual energy and forces its coefficient to be at most $\lambda^2-s^4$.
- In dimension two, take $U=E_{11}$, $V=E_{12}$ and $R=H=0$, where $E_{ij}$ denotes a matrix unit. The compression has diagonal entries $\lambda,\mu$ and off-diagonal entries $k,-k$. The unit energy in $V$ then forces its coefficient to be at most $\lambda^2-\mu^2-2k^2=a\Delta-2k^2$.

Each witness forces its ceiling regardless of the other coefficient. The proof works in every dimension, so these two examples determine the exact uniform constant. Section 4 gives admissible parameters for which each branch is the smaller one.

**Proof idea.** The symmetric and skew parts of a general contraction need not commute. The proof tracks the resulting mixed term by using the norm bounds for both the contraction and its transpose. A completion of squares then controls the full expression without a simultaneous diagonalization assumption.

## Reproduce the Lean check

Install Git, curl, shasum and [Elan](https://github.com/leanprover/elan). Run from the repository root in a Bash environment with network access for setup.

```sh
bash lean/setup.sh
bash lean/verify.sh
```

Setup downloads Chen’s unmodified statement at revision `f194db5e445718a02d89e164c0434bbf58a406f0`, verifies its SHA-256 digest and fetches the pinned dependencies. The proof uses Lean 4.24.0. Verification builds the local modules in a fresh temporary directory with warnings treated as errors. It checks the target types of the conjecture and the optimal-gap equivalence, then audits the axiom lists. Use the script for verification since the Lake configuration only manages dependencies. A successful run ends with `Verified.` See the [verification log](verification/lean.txt).

| Declaration | Scope |
|---|---|
| [`Proof.decompose`, `Proof.correction`](lean/Algebra.lean) | Trace identities (4) and (5) |
| [`Proof.bound`](lean/Bounds.lean) | Nonnegativity of the completed squares |
| [`Proof.sharp`, `Proof.op1`](lean/CompressionGap.lean) | Two penalties and the original `Open172.CompressionGap` |
| [`Proof.residual_ceiling`, `Proof.threshold`](lean/Sharpness.lean) | Optimal residual coefficient and necessary threshold |
| [`Proof.linear_ceiling`](lean/Sharpness.lean) | Two-dimensional witness for the second coefficient |
| [`Proof.penalties_iff`](lean/Sharpness.lean) | Necessary and sufficient conditions on both coefficients |
| [`Proof.optimal_gap`](lean/Sharpness.lean) | Original uniform bound holds exactly when the common coefficient is at most the minimum above |

The seven audited declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. Lean covers the full matrix result. The padding observation and numerical examples are checked separately. The Gaussian application uses Chen’s reduction on page 28, outside this formalization. The witnesses establish optimality for arbitrary allowed contractions. They do not establish optimality for realizable Gaussian encoders. The second conjecture, `Open172.JointPrice`, is outside the scope of this note.

## Supporting files

- Run `python3 verification/check_certificate.py` for exact rational checks of the identities, both parameter examples and equality cases, including the block extension through dimension six. These examples use only the Python standard library.
- The checked-in algebra proof can be regenerated with `(cd lean && python3 gen.py)`. Python is optional for Lean verification.
- Run `tectonic paper/compression_gap.tex` to rebuild the [manuscript](paper/compression_gap.tex).

## Attribution and status

Tianhao Chen posed the conjecture in [*What Does a Predictive Objective Select?*](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/papers/I/paper.pdf#page=28) and supplied the [formal specification](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/questions/SPEC.md). AI assistants contributed to proof discovery, alternative derivations, Lean formalization, verification scripts and writing. This note has not undergone external peer review.

## Citation

Neil Wang (2026). *A Sharp Dimension-Free Compression Gap for Predictive Representations*. [Zenodo](https://doi.org/10.5281/zenodo.25551831).

For a specific code revision, include the commit hash. See [CITATION.cff](CITATION.cff).

## Licenses

Copyright © 2026 Neil Wang. The manuscript and documentation use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original Lean proofs and scripts use [MIT](LICENSES/MIT.txt). See the [license guide](LICENSE.md) for file coverage and third-party materials.
