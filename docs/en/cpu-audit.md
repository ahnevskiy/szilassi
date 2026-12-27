# CPU performance audit of the random search

**English** · [Русский](../cpu-audit.md) · [All notes](../../README.md)

27 December 2026 · Branch 02, step 2.2 · Series C, gluing A

**In standard mode, 4 million attempts took 444 ms, down from 1 135 ms.** The ratio of medians over seven runs gave a 2.56× speedup. Another series of 2 million attempts gave 2.35×. About 2.4× is a reasonable planning estimate on this computer. The experiment used no GPU.

## Comparison baseline

The baseline is a saved working version from immediately before the audit, already supporting three profiles and parallel execution. It includes the counter-v1 generator, an array of six points, arithmetic range checks and exact 128-bit comparisons. The archived 2020 program played no part in estimating the speedup.

AMD Ryzen 5 3600X, 6 cores and 12 logical processors, Windows amd64, Go 1.24.13. We shuffled the order of the versions in each round. Each version had a warm-up of 32 768 attempts before timing. We timed the regular batch search from dispatching work to sorting the finds, including random number generation, boundary construction and geometry. Compilation, JSON output and the additional control comparison ran separately.

| Profile | Attempts | Before, ms | After, ms | Speedup | Successes in both versions |
|---|---:|---:|---:|---:|---:|
| Standard, 65 × 65, 121 tilts | 4 000 000 | 1 135.0 | 443.6 | 2.56× | 38 |
| High resolution, 257 × 257, 257 tilts | 2 000 000 | 536.2 | 234.8 | 2.28× | 19 |
| Historical, 17 × 17, 25 tilts | 250 000 | 470.9 | 348.3 | 1.35× | 1 |

The new version won all seven rounds in the first two rows and six in the last. Historical mode was very sensitive to background load. In an additional series of 200 000 attempts, the speedup was only 1.05×. Profiling after the first five changes showed that repeatedly reinitializing the old Go generator consumed about 75% of CPU time in this mode. Its sequence is needed to reproduce the archive.

For standard mode a separate single-threaded experiment on 300 000 indices with seed 42 reduced the median from 595.6 to 208.6 ms, a 2.85× speedup. All comparisons in the table use 12 workers.

## Eight changes tested

Before optimization, profiling 12 million attempts attributed about 44% of CPU time to hexagon construction and 38% to spatial classification. These shares include callees. For example, boundary construction already accounts for some of the time spent generating random numbers.

We measured the first seven variants separately against a single baseline. Each used one million standard attempts with seed 0 on 12 threads and seven repetitions. Seven further repetitions on 250 000 attempts with one thread helped check the direction of the effect. Differences between individual short runs are noisy. The speedups cannot be added or multiplied.

| Variant | Median on 12 threads, ms | Relative to baseline, 12 threads | One thread | Decision |
|---|---:|---:|---:|---|
| Baseline | 265.6 | 1.00× | 1.00× | Control |
| Segment intersection using four orientations | 233.9 | 1.14× | 1.37× | Accepted |
| Divisors 65, 121 and 257 known at compile time | 242.2 | 1.10× | 1.27× | Accepted |
| Edge pair table and reuse of 56 signs | 249.0 | 1.07× | 1.32× | Accepted |
| Reuse of known vertices and base simplicity | 253.5 | 1.05× | 1.26× | Accepted |
| Passing the model and vertices without extra copies | 253.8 | 1.05× | 1.17× | Accepted |
| Shared minors in four Cramer determinants | 279.2 | 0.95× | 1.05× | Kept the original formula |
| Increasing block size from 512 to 4 096 attempts | 287.5 | 0.92× | 0.99× | Kept 512 |

Together the five accepted changes gave a 2.03× speedup on 2 million attempts. Profiling this combination revealed additional copying of segments in the boundary traversal loop. The **eighth experiment** tested reading segment endpoints directly from the array. We compared the same 2 million attempts in each of three versions. The baseline took 616.5 ms, the first five changes took 301.3 ms and adding the sixth reduced this to 262.1 ms. This was a further 1.15× gain over the previous combination and 2.35× over the baseline. At high resolution the additional speedup was 1.13×. In historical mode this step showed no consistent effect.

## Why the candidate set is preserved

- **Random numbers.** We preserved bit mixing, request order, the remainder operation and the resampling rule that prevents distribution bias. The divisors are known at compile time. A separate test supplies a zero first word and checks the number of words consumed, including the mandatory retry.
- **Planar segments.** For nonzero orientations, the old condition requires two pairs of opposite signs. The same signs are checked without multiplication. For a zero orientation, we check whether the collinear point lies within the closed bounds of the segment. This covers touching, overlapping and degenerate point cases. Passing endpoints by pointer leaves their coordinates unchanged. A test compares 456 161 ordered quadruples of points with the old formula.
- **Six known vertices.** The generator accepts only a simple closed boundary with no three consecutive collinear points. In the base plane, adjacent sides intersect uniquely at the already known vertex. We substitute the same rational points with positive denominator 1 in place of solving the first six systems again. The nine pairs of nonadjacent base sides were checked during construction. Arbitrary sets of planes still undergo all 14 system checks and all 63 pair checks.
- **Signs.** For each of the 14 vertices, the four nonincident planes are already checked for passing through that vertex. After excluding zeros, the saved signs suffice to test nonadjacent edges for intersection. If the gluing assigned an endpoint of one such edge to the other supporting plane, the edges would share a vertex. The table of 63 pairs is derived from the gluing at startup. The new check is compared with direct traversal of the face cycles on 7 331 configurations.
- **Data handling.** Each attempt populates its own model. Every worker saves all successes. The priority of rejection classes, subdivision of the range into blocks and sorting by index are unchanged. We retained the final check of 21 pairs of filled faces and the exact arithmetic.

## What we compared

Every measurement included a comparison of all counts and the complete ordered solution lists. We also compared the six tilts, base coordinates when available and outcome code byte for byte before and after the changes for **each of the 6 950 002 attempts**. The lists of all 66 successful attempts matched, including the plane equations. These counts cover six series and exclude repeated runs for timing.

| Profile | Seed | Attempts | Successes | Mismatches |
|---|---:|---:|---:|---:|
| standard | 0 | 4 000 000 | 38 | 0 |
| standard | 42 | 500 000 | 4 | 0 |
| high | 0 | 2 000 000 | 19 | 0 |
| high | −31 | 150 001 | 2 | 0 |
| historical | 20261227 | 250 000 | 1 | 0 |
| historical | 42 | 50 001 | 2 | 0 |

For each of the first seven changes and three intermediate combinations, we performed the same comparison on 250 000 standard indices, 500 000 high indices and 100 000 historical indices. These control prefixes were not added to the final sample.

The enumeration preserves the specified indices of the original algorithm. The algorithm itself randomly selects bases and tilts for a fixed gluing. It does not enumerate every conceivable polyhedron. The original protocol conditions still apply, including rejection if a fourth plane passes through a vertex.

## Reproduction

From the project root, run the tests and benchmark the current version. Each benchmark invocation uses 100 000 attempts per batch. The `-cpu` flag specifies the thread counts to test.

~~~sh
go test -count=1 ./...
go test -run '^$' -bench '^BenchmarkProfileBatch$' -benchtime=1s -count=7 -cpu=1,12 ./cmd/szilassi
~~~

The file `experiments/generator/cpu-audit.json` contains individual timings, run order, counts and indices of finds. In the raw data, base denotes the version before the audit, final the first five improvements and points the final version after the sixth. The main comparison table uses the confirm series. The `baseline` and `optimized` fields contain source file checksums at measurement time. The separate local snapshot of the earlier variants and their scripts is outside this repository. The commands above run the current implementation. To recompute the historical speedup from the saved measurements, divide the median of `timesMs.base` by the median of `timesMs.points` in the corresponding `confirm-*` series.
