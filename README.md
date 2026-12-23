# A Sharp Dimension-Free Compression Gap for Predictive Representations

**Neil Wang** · Research draft · Lean verification pending

This repository is for a proposed resolution of Conjecture 1 in Tianhao Chen’s [*What Does a Predictive Objective Select?*](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/papers/I/paper.pdf#page=28). The target is [`Open172.CompressionGap`, specification v1](https://github.com/jsmy-CTH/predictive-representations/blob/f194db5e445718a02d89e164c0434bbf58a406f0/questions/SPEC.md).

## Proposed bound

Under the assumptions of the conjecture, the proposed inequality is

$$
\|C\|_F^2 + (\lambda^2-s^4)\|R\|_F^2
+ (a\Delta-2k^2)\|V\|_F^2 \le d\lambda^2.
$$

The smaller of the two penalty coefficients gives a positive gap independent of the dimension. In the abstract matrix problem, taking $U=V=0$, $R=I$ and $H=s^2I$ shows why a positive gap requires $\lambda>s^2$.

## Status

The written proof is under review. The manuscript, Lean formalization and numerical checks have yet to be added to this repository. AI assistants contributed to proof discovery and review.
