# How different are the 47 tori? Which eight-face surfaces appeared?

**English** · [Русский](blind-results.ru.md) · [All notes](../README.md)

Branch 06 · Step 6.2 · Algebraic research notes, 27–28 December 2026

The [seven-plane pilot](en/blind.md) produced 47 realizations of the same Szilassi gluing. **No two of them are affinely equivalent.** In a separate billion eight-plane trials we found **43 models of genus 3, comprising 24 Mizhaev V2 and 19 Röst–Vígh realizations**.

[Seven-plane measurements](../experiments/blind/results-06/seven.csv) · [All 1,081 pairs](../experiments/blind/results-06/pairs.csv) · [All 43 hits in 3D](curvature-09-report.html) · [Curvature measurements](en/47-eight-sample.md)

## How thin are the tori?

We used every hit from [the original pilot](../experiments/blind/seven.json), seed `2026122717`, trials 1–100,000. The separate [reference model](../experiments/surfaces/models/szilassi.json) is marked `ref` in the table. It contributes to none of the sample statistics.

Let *D* be the largest distance between vertices and *w* the least separation of two parallel planes enclosing the whole surface. For a model scaled to *D* = 100 mm, its width in millimetres equals its width as a percentage of *D*.

| Model | Trial | Width at 100 mm diameter |
|---|---:|---:|
| Thinnest | 35,884 | 0.289 mm |
| First hit | 285 | 4.044 mm |
| Median | 39,637 | 7.203 mm |
| Thickest | 76,552 | 41.114 mm |
| Reference | — | 60.000 mm |

Sixteen models have *w/D* below 5%, and 30 fall below 10%. Edge disparity measures a different feature. If the **longest edge** is scaled to 360 mm, the shortest edge is under 7 mm in 45 cases. Its median is 1.013 mm, attained by trial 73,747.

### Why seven directions suffice

Taking a convex hull preserves the supporting planes. The exact [hull test](../experiments/hull/check.py) found four extreme points in each of these 48 cases. For a tetrahedron with corners *pᵢ*, consider all vectors *n* satisfying |*n* · (*pᵢ* − *pⱼ*)| ≤ 1 for every pair. These vectors form a bounded polytope because the differences span three dimensions. Its maximum norm is 1/*w* and is attained at a vertex by convexity.

At that vertex, three linearly independent differences attain equality. They must involve all four corners, since differences among three points span at most a plane. Each active difference joins opposite supporting planes. The four corners therefore split either 1 + 3 or 2 + 2. This gives the four face normals and the three common perpendiculars to opposite edge pairs. We compare squared ratios as exact fractions. The table rounds only for display.

## What survives an affine change of coordinates?

Write *P* for the bounded solid and *T* for its convex hull. Every invertible affine map with linear part *A* multiplies both volumes by |det *A*|. Distinct values of *V(P)/V(T)* therefore rule out affine equivalence, including reflections. Equal values alone would be inconclusive.

| Occupied fraction of the hull | Trial | Percentage |
|---|---:|---:|
| Minimum | 41,744 | 8.404091% |
| Median | 62,634 | 38.946406% |
| Maximum | 38,472 | 82.573022% |
| Reference | — | 46.255144% |

All 47 rational fractions differ from one another and from the reference value 562/1215. As a second check, we expressed the ten remaining vertices in barycentric coordinates of the four corners, then compared unordered vertex sets under all 24 permutations of the corners. No two sets coincide even when edges are ignored.

To measure the differences, we mapped every hull to the regular tetrahedron with vertices (±1, ±1, ±1) whose coordinate product is 1. We rechecked each surface and its occupied fraction with rational coordinates. Of the 42 automorphisms preserving the seven boundary cycles, two match the corner sets for each model. We fixed one correspondence for the first member of each pair and minimized over both correspondences for the second. Changing both simultaneously acts by a symmetry of the regular tetrahedron.

The [pair table](../experiments/blind/results-06/pairs.csv) gives root mean square distance over the ten corresponding non-corner vertices, as a percentage of the tetrahedron edge length (`rms_pct_of_edge`). Squared distances are compared exactly. The closest pair, 67,066 and 81,748, differs by 9.07% of an edge. The median is 32.72% and the largest distance is 74.02% for 24,313 and 38,472. This measure depends on the prescribed gluing. The calculation does not determine the connected components of the realization space.

<a id="eight-billion"></a>

## Eight planes after one billion trials

The completed `blind-eight-billion-03` run used `blind-planes-v1`, seed `2026122718`, coefficient bound 64 and no genus restriction. Trials **10,001–1,000,010,000 inclusive** exclude the pilot. Each successful trial produced exactly one model. The first ten million trials and all earlier checkpoints are already included.

| Outcome | Trials |
|---|---:|
| Degenerate arrangement | 1,698,781 |
| No model | 998,301,176 |
| Mizhaev V2 | 24 |
| Röst–Vígh | 19 |
| **Total** | **1,000,000,000** |

[Planes and face cycles](../experiments/curvature9/complete8.json) · [Gluing and genus by trial](../experiments/curvature9/types8.json) · [Measurements for 43 hits and two separate references](../experiments/curvature9/sample.csv)

The [verification in Note 47](en/47-eight-sample.md) regenerates the planes for every saved hit, checks the geometry, matches each gluing to the two references and checks the totals. Empty and degenerate counts come from the run log. Auditing every rejection or looking for missed models requires replaying the search. These observations leave open the existence of other gluings.

<a id="eight-planes-at-582400000-trials"></a>
<a id="eight-prefix"></a>

## Historical checkpoint at 582,400,000 trials

This is the **27 December checkpoint** of `blind-eight-billion-03`. We used `blind-planes-v1`, seed `2026122718`, coefficient bound 64, any genus, trials **10,001–582,410,000 inclusive**. The first 10,000 pilot trials are excluded. The initial ten million main-series trials and the [earlier two-hit checkpoint](en/blind.md#eight-hits) are both contained in this prefix and count once.

| Outcome | Trials |
|---|---:|
| Degenerate arrangement | 988,793 |
| No model | 581,411,179 |
| One model | 28 |
| **Total** | **582,400,000** |

Each hit has 8 nine-sided faces, 36 edges and 24 vertices. The Euler characteristic is −4, giving genus 3. Of the 28 pairs of faces, 20 share one edge and eight share two. Joining face labels for those eight double contacts gives a quick way to distinguish the two types.

| Gluing | Hits | First trial | Double-contact graph | Isomorphisms per hit to this reference |
|---|---:|---:|---|---:|
| Mizhaev V2 | 16 | 11,450,969 | One 8-cycle | 4 |
| Röst–Vígh | 12 | 31,670,895 | Two 4-cycles | 8 |

For trial 31,670,895 the cycles are 0–4–5–6–0 and 1–2–3–7–1. Its hull corners are `016`, `017`, `235`, `345`, where each triple names the incident planes. For every hit, the [classifier](../experiments/blind/identify.py) tries all 8! face bijections against **each** [reference](en/08-surfaces.md), checking vertex incidences and every boundary cycle up to rotation and reversal. Every hit has zero isomorphisms to the other reference. The search uses neither reference to generate candidates.

The [snapshot](../experiments/blind/results-06/eight-582400000.json) combines the recorded counters with the 28 saved models. It contains no per-trial trace of rejected draws. The verifier regenerates each successful draw from its seed and number, checks exact geometry, and checks that the counts add up. The empty and degenerate totals come from the run log. Independently verifying those totals requires replaying the range. Neither the sample nor the general-position assumption rules out other types.

We also replayed all 28 successful trials individually on the CPU using `-backend cpu -faces 8 -seed 2026122718 -bound 64 -genus -1 -trials 1 -trace`. For each trial we specified its number with `-start` and compared the `hits` array with the corresponding entry in the snapshot. All fields matched in all 28 cases, including plane coefficients and face cycles. This control covers successful trials only.

## Preliminary performance measurements

These are historical controls from 27 December. They repeat earlier draws and add no observations. The later [GPU audit](en/blind-gpu.md) and [pipeline audit](en/blind-pipeline.md) use different measurement boundaries. Use those reports for the integrated implementation.

Both probes used seven planes, seed `2026122717`, bound 64, any genus, a Ryzen 5 3600X and seven timed repetitions after warm-up, alternating the order. The regular queue ran in the background. The figures below are medians.

**GPU prototype.** Go 1.24.13, 12 workers, Windows x64, RTX 3070 with OpenCL driver 610.88. Timing includes status transfer and CPU completion of candidates, excluding device and table initialization. The recorded CPU and hybrid traces agreed byte for byte over 600,000 trials, including 16,800,000 coefficients, rejections and all 251 hits.

| Trials and raw timings | CPU | GPU + Go | Speedup |
|---|---:|---:|---:|
| [1–100,000](../experiments/blind/results-06/probe-gpu-100k.json) | 678.83 ms | 67.83 ms | 10.01× |
| [2,400,001–2,900,000](../experiments/blind/results-06/probe-gpu-500k.json) | 2,971.30 ms | 415.75 ms | 7.15× |

**Verification prototype.** Python 3.12.10 read six archived blocks of 500,000 trials each, numbers 875,900,001–878,900,000, with 1,120 hits. This [timing series](../experiments/blind/results-06/probe-check.json) covers JSON decoding, verification, process communication and ordered return. It excludes search, pool startup, database access and decompression. The reduced report skips optional geometric metrics after all acceptance checks. Both modes agreed on all hits and rejected ten deliberately corrupted inputs.

| Report | 1 process | 2 processes | 3 processes | 6 processes |
|---|---:|---:|---:|---:|
| Full | 3.443 s | 1.873 s | 1.416 s | 0.930 s |
| Reduced | 2.543 s | — | 1.040 s | — |

<a id="reproduce-the-tables"></a>

## Reproduce the classifications and tables

Run from the repository root with Python 3.11 or later. No GPU, external packages or running database are required. The first command checks all 43 saved hits and lists the face bijections to each reference. To recompute the measurements in `sample.csv` as well, follow the [branch 09 instructions](en/reproduce.md#curvature9).

~~~sh
python -B -m experiments.blind.identify experiments/curvature9/complete8.json
~~~

The [historical script](../experiments/blind/results-06/reproduce.py) covers the seven-plane pilot and the [first 28 eight-plane hits](../experiments/blind/results-06/eight.csv).

~~~sh
python -B experiments/blind/results-06/reproduce.py
~~~

The default command compares all three CSV tables with fresh calculations and recomputes the medians from the archived probe timings. It does not rerun the historical hardware benchmarks. Append `--output DIR` to write the tables into a new directory. Append `--oracle` for the slower independent enumeration of all allowed embeddings on trial 31,670,895. The [Python enumerator](../experiments/blind/oracle.py) finds exactly one solution there.

To repeat that draw with the CPU search using Go 1.22+ and compare its full trace, choose an unused output filename.

~~~sh
go run ./cmd/blind -backend cpu -faces 8 -seed 2026122718 -bound 64 -genus -1 -start 31670895 -trials 1 -trace -out rost-first.json
python -B -m experiments.blind.compare rost-first.json
~~~
