# 02 · Random search · Repeated completion of a base

**English** · [Русский](protocol.md) · [All notes](../../../../README.md)

27 December 2026 · Step 2.2 · fixed-base-01 · Protocol before the run

**Question.** If we have once constructed a Szilassi polyhedron on a random hexagon, how often can we do so again with six fresh tilts? Our initial hypothesis is that previously successful convex bases have a higher mean yield than bases with one or two reflex vertices.

## Sample

Take 8,264 previously successful bases from the first billion standard attempts with seed 0. They include 2,536 convex contours, 5,296 with one reflex angle and 432 with two. Within each type sort the bases in ascending order by the SHA-256 of the string `fixed-base-01/N`, where N is the one-based decimal C number without spaces. Take the first 100 without replacement. Assign the groups slots 0–99, 100–199 and 200–299, respectively. Preserve vertex order, axes and coordinates. Check the previously successful tilts separately as positive controls. Do not force their inclusion in the fresh trials.

- The original catalog `experiments/generator/base-catalog.json` has SHA-256 `2059b092eedbd2d2d22cdea7b03db955cfa5ca572eb5bd0e99a624a029b67a29`.
- The sample `bases.json` has SHA-256 `78c05860eb887d7240886863456b6fa793c1674a5dfa1219778f3da64d91dad8`.

## Trial

Scheme A, 65 × 65 grid, six independently drawn indices from −60 to 60, coefficient step 1/5. Each side plane rotates about its own side. Draw coefficients uniformly, which gives a nonuniform distribution of angles. Use counter-v1 with seed 2026122702. For each slot s run exactly 1,000,000 attempts, with t from 1 to 1,000,000. The zero-based stream index is s × 1,000,000 + t − 1. The contour is fixed in this experiment, so use the first six draws of the stream. Record the original base numbers and the new trial numbers separately.

Run 300,000,000 attempts in total. No early stopping, adaptive selection of bases or removal of repeated successful tilts. Save the rejection reasons and every successful trial number with its parameters. Compare GPU and CPU at every trial number. On any discrepancy interrupt the run for investigation. Use rational arithmetic to check the controls and all new hits for genus 1, absence of extra intersections and exactly one common edge for each of the 21 face pairs.

## Comparison

The unit of comparison is a base. The primary metric is the number of successful draws per million averaged over 100 bases. Compare the differences in means for all three pairs of groups. Also report the median, interquartile interval, minimum, maximum, proportion of bases with another hit and share of hits contributed by the ten most productive bases in each group. For means and differences give descriptive 95% intervals from 10,000 bootstrap samples, resampling whole bases with replacement within each type (Python random.Random, seed 2026122703, linear interpolation of quantiles). The intervals have no adjustment for multiple comparisons. Report the sensitivity of the mean to removing the single most productive base of each type.

Bases were selected by previous success. Types were not randomly assigned. The results cannot be used as a success probability for an arbitrary contour, proof of a causal effect of reflex vertices, an estimate of the number of geometrically distinct shapes or grounds for pruning future searches. Zero hits in a million attempts is compatible with the existence of solutions.

## Implementation

Local Algebraic experiment with no paid calls. Windows amd64, Ryzen 5 3600X, 12 logical workers, GeForce RTX 3070, driver 610.88, Go 1.24.13. The source is working copy 983c0178ba59e36156ee516717aafd9b743b4e3f with local changes. Preserve a snapshot of it, the experiment code, the results and the measured times. This is a separate experiment with a new sampling method. The production generator and selection criteria remain unchanged.
