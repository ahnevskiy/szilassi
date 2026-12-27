# How often can a success be repeated on the same base?

**English** · [Русский](../../generator-results/fixed-base-01.md) · [All notes](../../../README.md)

27 December 2026 · Branch 02 · Step 2.2 · fixed-base-01

**All 300 previously successful bases yielded another Szilassi polyhedron.** The hardest base gave 90 solutions per million attempts and the most productive one gave 32,211. We count successful six-tuples of tilts, including repeats. We did not estimate the number of geometrically distinct polyhedra.

## What we fixed before the search

We used the archive of the first billion standard attempts with seed 0. Of 8,264 successful bases, 2,536 were convex, 5,296 had one reflex angle and 432 had two opposite reflex angles. Within each type we ranked the bases by the SHA-256 of the string `fixed-base-01/N`, where N is the one-based series C trial number, and took the first 100. We kept the original coordinates, labeling and axes. All 300 shapes are distinct up to similarity. We separately checked the original successful tilts as positive controls.

We used scheme A, a 65 × 65 grid and 121 values per side. On each trial we drew six fresh indices uniformly from −60 to 60, independently across sides. The coefficient is the index divided by 5. This gives a nonuniform distribution of angles. Each base received exactly 1,000,000 attempts without early stopping. The groups occupy slots 0–99, 100–199 and 200–299. In the counter-v1 stream with seed 2026122702 we take the first six draws for number s × 1,000,000 + t − 1, where s is the slot and t the one-based local trial number.

## Results

| Base type | Bases with a hit | Total hits | Mean per million | Median | Middle 50% | Minimum to maximum |
|---|---:|---:|---:|---:|---:|---:|
| Convex | 100/100 | 720,027 | 7,200.27 | 5,463.5 | 2,626.5–8,976.25 | 102–32,211 |
| One reflex vertex | 100/100 | 573,915 | 5,739.15 | 4,161.5 | 2,065–8,307 | 161–27,283 |
| Two opposite reflex vertices | 100/100 | 311,947 | 3,119.47 | 2,697 | 1,729–4,551.5 | 90–8,428 |

In this sample convex bases averaged 2.31 times as many hits as bases with two reflex vertices. The estimated difference between convex bases and those with one reflex vertex is less certain. The descriptive interval for the difference contains zero.

| Type | 95% interval for the mean | Share of top ten | Leading C number | Mean without the leader |
|---|---:|---:|---|---:|
| Convex | 5,933–8,573 | 32.61% | C:843098616 | 6,947.64 |
| One reflex vertex | 4,737–6,827 | 30.80% | C:921559657 | 5,521.54 |
| Two opposite reflex vertices | 2,747–3,499 | 22.18% | C:793694843 | 3,065.85 |

| Difference of means per million | Estimate | 95% interval |
|---|---:|---:|
| Convex minus one reflex vertex | 1,461.12 | −208 … 3,155 |
| Convex minus two reflex vertices | 4,080.80 | 2,750 … 5,498 |
| One minus two reflex vertices | 2,619.68 | 1,555 … 3,757 |

The unit of analysis is a base. We calculated the intervals from 10,000 bootstrap samples, resampling whole bases with replacement within each type, using seed 2026122703 and linear interpolation of quantiles, with no adjustment for multiple comparisons. The intervals describe variation in the estimates. Types were not randomly assigned.

## Cross-checks and reproduction

The RTX 3070 and Ryzen 5 3600X, with 12 Go workers, completed 300,000,000 trials with GPU/CPU cross-checks in 47.38 s. This time covers the computation loop, excluding setup, output and the subsequent audit. Contours, tilts and filter outcomes agreed for every trial number. The CPU also checked the candidates by direct calculation. Python replayed the trial numbers and independently checked all 1,605,889 hits and 300 controls in rational coordinates. Every case yielded an embedded genus-1 torus with exactly one common edge for each of the 21 face pairs.

[Protocol](../../../experiments/generator/results-02/fixed-base-01/protocol.en.md) · [Bases](../../../experiments/generator/results-02/fixed-base-01/bases.json) · [Outcomes by base](../../../experiments/generator/results-02/fixed-base-01/per-base.csv) · [Statistics](../../../experiments/generator/results-02/fixed-base-01/summary.json) · [Verification result](../../../experiments/generator/results-02/fixed-base-01/verification.json)

The [compressed list](../../../experiments/generator/results-02/fixed-base-01/trial-gaps.json.xz) stores the gaps between consecutive successful trial numbers for each slot. Trials are numbered from one, with the first gap measured from zero. With `--replay-archive` the verification script recovers all tilts from the trial numbers and checks the hash of the full report.

## Scope of the conclusion

This experiment addresses repeatability on bases that have already worked once. Contours admitting more sets of tilts are more likely to enter the archive. The 100/100 proportions cannot be extrapolated to fresh hexagons. For comparison, the fixed-base-02 control in this step selects bases before checking their spatial realizations.

[Overview and verification commands](../../generator-results.md#verification)
