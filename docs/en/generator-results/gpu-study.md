# Searching for Szilassi polyhedra on an RTX 3070

**English** · [Русский](../../generator-results/gpu-study.md) · [All notes](../../../README.md)

27 December 2026 · Branch 02, step 2.2 · First prototype

**The speedup on the same 16,777,216 attempts was 32.9×.** Over five repetitions the median was 4.754 s on 12 CPU threads and 0.145 s with GPU prefiltering and final CPU verification. Both methods found the same 146 solutions. On this machine the hybrid search took 5.518 s for one billion attempts.

## Measurements

The machine had an AMD Ryzen 5 3600X with 6 cores and 12 threads, an NVIDIA GeForce RTX 3070 with 8 GB and 16 GB of system RAM. Windows, driver 610.88, OpenCL C 1.2, Go 1.24.13. Local prototype based on revision 983c017, series C, scheme A, 65 × 65 grid, 121 tilt values. Tilts are stored as integers from −60 to 60. To restore the step of 0.2, divide k by 5 and multiply heights z by 5.

| Attempts | CPU, 12 threads | GPU with CPU verification | Hits |
| ---: | ---: | ---: | ---: |
| 16,777,216 | 4.754 s | 0.145 s | 146 |
| 100,000,000 | 28.250 s | 1.015 s | 872 |
| 1,000,000,000 | Unmeasured | 5.518 s | 8,264 |

The first row gives medians of five repetitions with alternating run order. Speedup is the ratio of the medians. CPU times ranged from 4.472 to 4.835 s and hybrid search times from 0.131 to 0.410 s. The second row shows one paired check on 100 million attempts, with a 27.8× speedup. All 872 successful trial numbers matched. A separate series of five hybrid runs of 100 million attempts each had a median of 0.574 s and a range of 0.560 to 0.638 s. The third row is one long measurement. The samples are nested, so their hit counts cannot be added.

## What the GPU does

1. Each trial number has a separate pseudorandom stream. The GPU chooses six tilts, constructs a hexagon and checks its closure.
2. It builds the planes, rejects degenerate triples and vertices lying on a fourth plane, and checks for self-intersections of face boundaries. The computations use integer arithmetic.
3. Only the surviving candidate numbers are sent to the CPU. Go reconstructs each model and tests the intersections of the filled faces for all 21 pairs. Comparisons of rational coordinates use exact products via math/big.

Of one billion attempts the GPU stage passed 288,801, or 0.02888%. Including transfer of the numbers, this took 3.994 s. Preparing the file of numbers, starting the Go program and verification took another 1.524 s. This amounts to 181.2 million attempts per second after initialization. Timing stops when the list of successful numbers is available. Creating the OpenCL context, preparing the program and allocating buffers separately took 0.237 s on a repeat run. The first compilation of the kernel itself took 0.667 s. The measurement excludes saving the full model archive and logging.

## Correctness checks

We checked individual statuses for the first 16,777,216 trial numbers, including rejection reasons. After final CPU verification the results agreed byte for byte. For 100 million attempts we compared every successful number. For one billion we checked every candidate passed to the CPU. A separate Python program regenerated all 8,264 successful trials by number and checked them with exact rational arithmetic, including genus 1 and the intersections of 21 face pairs. This extra check took 7.059 s beyond the search time. The count is of successful trials and may include geometrically equivalent models. Cases rejected by the GPU outside the control sample were not exhaustively rechecked.

Both methods in the comparison used the same counter-based generator and identical criteria. The trial stream differs from the historical algorithm with a separate seed for each contour. The prototype used zero-based numbering. Add one to a prototype index to obtain the series C index in the current `standard` profile with seed 0. On small runs we separately measured 0.728 million attempts/s with rand.Seed and 3.862 million/s on the optimized CPU. The GPU speedup estimate excludes the gain from changing the generator and using a fixed array for points.

## Prototype limitations

The prototype was tied to this GPU, a fixed scheme and zero-based numbering. Each stream has a 32-bit trial number. Before running series of multiple billions of trials, the numbering must be extended and the streams separated to prevent repetition. Other grid sizes and coefficient ranges require recalculating the integer arithmetic bounds.

## Data and verification

[Check on 16,777,216 attempts](../../../experiments/generator/results-02/gpu-study/equal.json) · [100 million](../../../experiments/generator/results-02/gpu-study/equal-100m.json) · [Measurements](../../../experiments/generator/results-02/gpu-study/bench.json) · [Zero-based numbers](../../../experiments/generator/results-02/gpu-study/billion-hits.json) · [Separate verification](../../../experiments/generator/results-02/gpu-study/verification.json)

The measurement includes waiting for the GPU to finish through blocking reads and [clFinish](https://registry.khronos.org/OpenCL/specs/unified/refpages/man/html/clFinish.html). These timings apply to the first prototype. For new experiments see the [current GPU search implementation](../gpu-search.md).

[Overview and verification commands](../../generator-results.md#verification)
