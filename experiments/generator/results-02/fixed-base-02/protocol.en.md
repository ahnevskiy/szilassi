# 02 · Random search · Bases selected without regard to success

**English** · [Русский](protocol.md) · [All notes](../../../../README.md)

27 December 2026 · Step 2.2 · fixed-base-02 · Protocol before the run

**Question.** Given only the planar geometry of a fresh contour, on how many bases can we construct a Szilassi polyhedron within a million random sets of tilts? We expect selection by previous success in fixed-base-01 to inflate the proportion of productive bases. We planned the control after viewing the first sample summary. The new trials use independent choices of trial numbers and seed.

## Sample

Generate standard series contours in order of C number, starting at one, with seed 2026122704 and counter-v1. As in regular series C, first consume six tilt indices, then construct the contour. Keep these indices to reproduce the stream. Do not test for success during selection. Take the first 100 contours of each class in their original traversal order and placement. Keep repeats.

| Role | Interior angles greater than 180° | Vertices of planar convex hull | Slots |
|---|---:|---:|---:|
| Convex contour | 0 | 6 | 0–99 |
| One reflex vertex | 1 | 5 | 100–199 |
| Two opposite reflex vertices | 2 separated by three edges | 3 | 200–299 |

Stop selecting contours when all three groups are full. Record the last contour number examined and the exclusions by reason. This sample is conditional on planar geometry and has equal quotas. It cannot directly estimate the overall hit rate in regular series C or compare the prevalence of the three types from these quotas. The check adds no filters to the generator.

The SHA-256 of sample `bases.json` is `b22d2bbd3fbd2aa2d13e3b69dba168d5d675a31ba8fc07b8043b22540bb65bd3`.

## Trial

Gluing A, 65 × 65 grid, 121 values for each of six sides. Indices from −60 to 60 are equally likely, with coefficient equal to index divided by 5. The angles are nonuniform. Use a counter-v1 stream with a separate seed 2026122705. For slot s and trial t from 1 to 1,000,000 take six indices from the beginning of the stream with zero-based index s × 1,000,000 + t − 1. The contour stays fixed. Count all 300 million tuples. Include repeat successes, zero outcomes and rejection reasons.

Compare the GPU filter with the CPU for every trial number. For all candidates also cross-check the full geometry by direct calculation. Stop on any discrepancy for investigation. Independently reproduce the sample, trial numbers and tilts of all hits in Python. Use rational arithmetic to check each hit for absence of self-intersections, genus 1 and exactly one common edge for each of the 21 face pairs.

## Analysis

The primary metric is the count of bases with at least one hit out of 100 in each class, including the 95% Wilson interval. Compare with the corresponding proportions in fixed-base-01. Also compute the mean per million, median, quartiles, minimum, maximum, share of the ten most productive bases and mean without the leader. For means and pairwise differences use the same groupwise bootstrap of whole bases, 10,000 samples, seed 2026122706 and descriptive 95% intervals without adjustment for multiple comparisons. Retain all zeros in the calculations. If there are no successes at all, leave the share of the leaders undefined.

A single hit supplies a constructive example for the given contour. Zero hits in a million attempts cannot prove that completion is impossible. Types were not randomly assigned, so we draw no conclusions about a causal effect of a reflex vertex.

## Run

Independent local Algebraic experiment. Windows amd64, Ryzen 5 3600X, 12 Go 1.24.13 workers, GeForce RTX 3070, driver 610.88. Snapshot of working copy 983c0178ba59e36156ee516717aafd9b743b4e3f with local changes. Keep the exact code and data. From the snapshot root run `python -B runner.py --select`, followed by `python -B runner.py`, `python -B verify.py` and `python -B summary.py`, using paths to the scripts in the experiment directory. Measure time inside Go from the start of the first block to the end of the last block including the CPU cross-check. This excludes separate Python verification and file output. There are no paid calls.

> **Publication note.** The commands under “Run” refer to the local research snapshot. Its launch scripts are outside this archive. From the repository root, use the [verification commands](../../../../docs/generator-results.md#verification) to check the published data.
