# How grid spacing affects the search for Szilassi polyhedra

**English** · [Русский](../../generator-results/grid-study.md) · [All notes](../../../README.md)

27 December 2026 · Branch 02, step 2.2 · Series C

**We chose the 65 × 65 grid for subsequent random searches.** The observed hit rate on this grid was 2.45 times that on the 17 × 17 grid. Further doubling of the resolution has shown no convincing improvement so far. We retain 17 × 17 for reproducing earlier experiments.

## What varied

On a unit square the 17 × 17 grid has spacing 1/16, while the 65 × 65 grid has spacing 1/64. For convenience the computation uses integer coordinates from 0 to the number of intervals. Only the six vertices of the base are restricted to the grid. The other eight vertices come from plane intersections and may lie outside the square. Gluing A is fixed. Each side still has 25 possible values of the tilt coefficient k, from −12 to 12.

We ran one million attempts for each of five seeds, 101–105. Each trial number receives the same stream of random numbers for contour construction on all seven grids and the same six tilts. The trial counts even if base construction fails. Hits include repeats. The original series with seed 20261227 serves only to check the code.

| Grid | Completed bases | Hits in 5 million | Per million attempts | 95% Wilson interval per million |
|---|---:|---:|---:|---:|
| 5 × 5 | 1,889,406 | 2 | 0.4 | 0.11–1.46 |
| 9 × 9 | 2,307,385 | 20 | 4.0 | 2.59–6.18 |
| 17 × 17 | 2,454,279 | 20 | 4.0 | 2.59–6.18 |
| 33 × 33 | 2,513,281 | 29 | 5.8 | 4.04–8.33 |
| 65 × 65 | 2,535,092 | 49 | 9.8 | 7.41–12.95 |
| 129 × 129 | 2,541,181 | 48 | 9.6 | 7.24–12.73 |
| 257 × 257 | 2,542,274 | 51 | 10.2 | 7.76–13.41 |

We checked 35,000,000 attempts in total. For each of the 219 hits we independently reconstructed the vertices in rational coordinates. Checking all 21 intersections of filled faces confirmed strictness and genus 1.

## Interpretation

On the 17 × 17 grid, a fourth plane through a vertex was the first reason for rejection in 406,716 attempts. On the 65 × 65 grid there were 52,567 such rejections. Degenerate triples were also less frequent. At the same time, self-intersections were detected more often. The distribution of shapes changes, so no single cause explains the entire gain. The respective hit rates were 8.15 and 19.33 per million successfully constructed contours.

For comparisons with 17 × 17 we used the two-sided exact McNemar test on matched trial numbers with Holm correction for six comparisons. For 65 × 65 the adjusted p ≈ 0.0025. The five series gave 6, 3, 3, 1, 7 hits at 17 × 17 and 6, 15, 8, 11, 9 at 65 × 65. The estimates for grids from 65 × 65 to 257 × 257 are close. This establishes neither equal probabilities nor an optimal grid size. The conclusion concerns hits per attempt with this generator. We did not measure throughput separately on each grid.

## A smaller grid suffices for existence

Doubling the base coordinates while keeping the same k doubles all three spatial coordinates. Thus when moving from 17 to 33 points per side, the old solutions persist at even coordinates. Their proportion among random samples can change.

We separately verified a constructed example on 4 × 4. In traversal order the base is (2,3), (1,3), (0,2), (0,0), (1,0), (2,1). The tilts are k = (1, −2, −12, 1, −2, −12). The volume is 22361/416. This example was obtained by enumerating symmetric tilts for a fixed contour and is excluded from the table. On 3 × 3 the one symmetric contour tested yielded no hit in this family. We have not established the minimum size.

## Data and verification

[Protocol](../../../experiments/generator/results-02/grid-study/protocol.en.md) · [Counters and 219 models](../../../experiments/generator/results-02/grid-study/grids.json) · [Statistics](../../../experiments/generator/results-02/grid-study/summary.json) · [Model on a 4 × 4 grid](../../../experiments/generator/results-02/grid-study/tiny.json)

The computation used Go 1.24.13 based on revision 983c017. Cross-product comparisons of coordinates use math/big. For maximum coordinate L = 256 the bounds on the plane columns are 6L, 6L, 12L, 6L². The determinant has six terms, so |W| ≤ 43,486,543,872, |X| and |Y| ≤ L·max|W|, and the bound for |Z| is half as large. The absolute value of the equation evaluated at a homogeneous point is at most 68,398,419,340,689,408, which fits in int64. Merely changing the size constant in the original generator would fail to account for these bounds.

[Overview and verification commands](../../generator-results.md#verification)
