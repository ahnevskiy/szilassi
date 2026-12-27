# What changes when we go from 25 tilt values to 128?

**English** · [Русский](../../generator-results/tilt-study.md) · [All notes](../../../README.md)

27 December 2026 · Branch 02, step 2.2 · Series C

**In this sample 128 levels gave no convincing increase in hit rate.** We recorded 146 hits at 25 levels and 150 at 128. A convenient choice for finer spacing while preserving every previous value is 121 levels. This divides each old interval into five equal parts.

## Results for the 65 × 65 grid

Each row represents 20 million attempts, of which 10,132,703 yielded a base. Matching trial numbers use the same base and six shared random numbers to choose the tilts. The earlier five million attempts on 65 × 65 with 49 hits are excluded from this experiment.

| Levels | Step in k | Hits | Per million | 95% interval per million | Hits with a vertical side face |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 25 | 1 | 146 | 7.30 | 6.21–8.58 | 41 |
| 49 | 0.5 | 155 | 7.75 | 6.62–9.07 | 22 |
| 128 | 24/127 | 150 | 7.50 | 6.39–8.80 | 0 |
| 129 | 3/16 | 155 | 7.75 | 6.62–9.07 | 10 |
| 257 | 3/32 | 153 | 7.65 | 6.53–8.96 | 5 |
| 121* | 0.2 | 150 | 7.50 | 6.39–8.80 | 10 |

The asterisk denotes an additional experiment chosen after the main series. An independent program checked all 909 hits over the rationals. Each had exactly one common edge for every one of the 21 face pairs and genus 1. The table counts successful attempts, including possible repeats. The number of geometrically distinct shapes was not estimated here.

## Paired comparison

Of the 20 million paired attempts comparing 25 and 128 levels, 109 were successful in both modes, 41 only at 128 and 37 only at 25. One trial number may produce different polyhedra. The two-sided exact McNemar test for 41 versus 37 gives p ≈ 0.734. All four planned comparisons against 25 have p = 1 after Holm correction. These data support neither a claim that one mode is best nor a proof that the probabilities are equal.

At 128 levels degenerate triples of planes occurred less often. Such rejections fell from 68,346 to 5,979. Meanwhile rejections for self-intersection rose from 9,849,722 to 9,912,435. These are the first reasons for rejection in the order of the generator's checks.

## Tilt, vertical faces and scale

In the side plane equation `6ax + 6by + kMz = 6(ax₀ + by₀)` the base edge determines the coefficients a, b and M. Uniform spacing in k gives nonuniform angular spacing. At k = 0 the plane is vertical. A symmetric uniform grid of 128 distinct values omits zero. The grid of 129 includes zero but retains only nine of the old 25 values. With 121 levels all 25 remain. The old tuples can still be specified exactly, although random sampling makes each individual tuple less frequent.

Replacing all six k by λk for λ > 0 sends the vertex (x, y, z) to (x, y, z/λ). This transformation is invertible and preserves intersections. Thus for a fixed number of levels, widening the symmetric range and using finer spacing in the original range give the same outcomes for identical indices. Actual height, angles and curvature may change.

## Data and verification

[Protocol](../../../experiments/generator/results-02/tilt-study/protocol.en.md) · [Supplement for 121 levels](../../../experiments/generator/results-02/tilt-study/extension.en.md) · [All six modes](../../../experiments/generator/results-02/tilt-study/extended.json) · [Statistics](../../../experiments/generator/results-02/tilt-study/extended-summary.json)

Gluing A, a local variant based on revision 983c017, Go 1.24.13. Ten seeds 201–210, with 2 million trial numbers each. Repeating the first five modes in the additional run reproduced all original counts and successful samples exactly. The totals exclude repeated computations. Controls included the archived 100,000 trials with seed 20261227, comparisons with a direct call and checks with doubled coefficients.

For exact calculations we multiply the coefficient grid by a constant. For 128 levels the file stores odd numbers from −127 to 127, and for an odd number of levels n it stores integers from −(n−1)/2 to (n−1)/2. To return to the range from −12 to 12, multiply the coefficients by 12/K and the z coordinates by K/12, where K is the largest absolute coefficient on the entire grid. Including the doubling control, the bounds on the plane columns are 384, 384, 16,384 and 24,576. The upper bound on the absolute value of the equation at a homogeneous point is 1,424,967,069,597,696. Cross-product comparisons of rational coordinates use math/big.

[Overview and verification commands](../../generator-results.md#verification)
