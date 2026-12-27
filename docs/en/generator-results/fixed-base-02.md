# How many fresh bases admit a Szilassi polyhedron?

**English** · [Русский](../../generator-results/fixed-base-02.md) · [All notes](../../../README.md)

27 December 2026 · Branch 02 · Step 2.2 · fixed-base-02

**On 45 of 300 fresh bases we found at least one model within a million attempts.** Under the same conditions in the first experiment, 300 of 300 bases from the archive of successful attempts yielded another success. Previously successful bases were much more productive. The geometric groups have equal quotas, so 45/300 cannot be taken as an estimate for an arbitrary series C contour.

## How we selected the bases

After reviewing the fixed-base-01 summary, we registered a separate control. We first constructed fresh series C contours in trial order using seed 2026122704. The regular generator consumes six indices before drawing points. We retained those indices solely to reproduce the stream. Selection used only planar geometry in the original traversal order.

| Type | Vertices of planar convex hull | Qualified before stopping | First bases taken | Number of the 100th |
|---|---:|---:|---:|---:|
| Convex | 6 | 100 | 100 | C:22596 |
| One reflex vertex | 5 | 3,048 | 100 | C:624 |
| Two opposite reflex vertices | 3 | 314 | 100 | C:6944 |

The 22,596 attempts included 11,192 contour generator failures, 7,942 contours of other geometric types, 3,162 beyond filled quotas and 300 selected bases. We allowed repeats. No two ordered six-tuples of points were identical. The Go selection agreed with an independent Python reconstruction.

## Main result

Each base received exactly one million fresh trials. We count a base as successful if it yields at least one embedding. A single base could yield many successful sets of tilts.

| Base | Bases with a hit | 95% interval for the proportion | Without a hit | Successful sets | Mean per million |
|---|---:|---:|---:|---:|---:|
| Convex | 37/100 | 28.2–46.8% | 63 | 40,558 | 405.58 |
| One reflex vertex | 5/100 | 2.2–11.2% | 95 | 1,553 | 15.53 |
| Two opposite reflex vertices | 3/100 | 1.0–8.5% | 97 | 5,823 | 58.23 |

The group with two reflex vertices had fewer successful bases than the group with one reflex vertex, although it produced more successful sets of tilts. The concentration of hits on individual contours explains this difference well. For example, a single base, C:457, accounted for 1,333 of the 1,553 hits in the group with one reflex vertex. The ranking of these two groups by their means is unstable.

| Type | Median | Middle 50% | Min. and max. | Leader | Share of top ten | Mean without the leader |
|---|---:|---:|---:|---|---:|---:|
| Convex | 0 | 0–43.25 | 0–7,498 | C:22453 | 84.75% | 333.94 |
| One reflex vertex | 0 | 0–0 | 0–1,333 | C:457 | 100% | 2.22 |
| Two opposite reflex vertices | 0 | 0–0 | 0–3,338 | C:2981 | 100% | 25.10 |

| Mean or difference per million | Estimate | Descriptive 95% interval |
|---|---:|---:|
| Convex | 405.58 | 195.49 … 667.58 |
| One reflex vertex | 15.53 | 0.36 … 44.99 |
| Two opposite reflex vertices | 58.23 | 0 … 143.63 |
| Convex minus one reflex vertex | 390.05 | 178.88 … 653.43 |
| Convex minus two reflex vertices | 347.35 | 117.62 … 612.93 |
| One minus two reflex vertices | −42.70 | −132.42 … 25.39 |

We used Wilson intervals for the proportions. For means and differences we resampled whole bases with replacement within each group 10,000 times, with seed 2026122706. We used linear interpolation of quantiles and no adjustment for multiple comparisons. Types were not randomly assigned.

## Predictions from lines in the plane

During computation, before viewing the control results, we recorded a separate exploratory check. For the 8,264 archived hits we took the signs of all 20 determinants of triples of the six side lines. Allowing cyclic shifts and reflection with reversed traversal gave a dictionary of 25 patterns. Zero determinants imposed no restrictions. We recorded the hash of the prediction table in revision 3 of the Algebraic entry before comparing predictions with outcomes.

| Group | Match and hit | Match without a hit | No match, with a hit | No match or hit |
|---|---:|---:|---:|---:|
| Convex | 37 | 63 | 0 | 0 |
| One reflex vertex | 5 | 14 | 0 | 81 |
| Two opposite reflex vertices | 3 | 2 | 0 | 95 |
| All | 45 | 79 | 0 | 176 |

All five contours with a zero determinant were among the 176 ruled incompatible by the remaining signs. This feature distinguishes nothing within the convex group. A dictionary match does not guarantee success. The archive may have missed some patterns. We did not use this test to prune the search.

## Reproduction and limitations

Scheme A, 65 × 65 grid, six independent indices from −60 to 60, each coefficient equal to the index divided by 5. For zero-based slot s and one-based local trial t we took the first six draws of the counter-v1 stream with seed 2026122705 at zero-based number s × 1,000,000 + t − 1. The groups contain 100 bases each with 0, 1 and 2 reflex vertices, in that order.

All 300,000,000 outcomes were cross-checked between GPU and CPU, including direct recomputation of the candidates. The loop took 80.00 s while verification of the first experiment was running in parallel. These timings cannot be used to compare the speeds of the two runs. We rechecked the trial numbers and all 47,934 successes using rational arithmetic in Python. Every model is an embedded genus-1 torus with exactly one common edge per pair of faces.

[Protocol](../../../experiments/generator/results-02/fixed-base-02/protocol.en.md) · [Bases](../../../experiments/generator/results-02/fixed-base-02/bases.json) · [Outcomes by base](../../../experiments/generator/results-02/fixed-base-02/per-base.csv) · [Statistics](../../../experiments/generator/results-02/fixed-base-02/summary.json) · [Verification result](../../../experiments/generator/results-02/fixed-base-02/verification.json)

[Successful trial numbers and tilts](../../../experiments/generator/results-02/fixed-base-02/results.json.gz) · [Supplementary protocol](../../../experiments/generator/results-02/fixed-base-02/exploratory-protocol.en.md) · [Predictions](../../../experiments/generator/results-02/fixed-base-02/predictions.json) · [Comparison with outcomes](../../../experiments/generator/results-02/fixed-base-02/scored.json) · [Directed search](fixed-base-witness.md)

Zero successes in a million random trials do not imply that a construction is impossible. Examples found later by directed search are recorded separately in this step. The random experiment statistics remain unchanged.

[Overview and verification commands](../../generator-results.md#verification)
