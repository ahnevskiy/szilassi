# What can the generator find without the Szilassi gluing?

**English** · [Русский](../blind.md) · [All notes](../../README.md)

27–28 December 2026 · Branch 06 · Step 6.2 · blind-planes-01

**From 100 000 random sets of seven planes the program assembled 47 tori.** The first appeared on trial 285. All 47 surfaces passed verification with rational coordinates. We then compared them with the known model. The original labelling produced 36 distinct vertex lists. Up to relabelling, all 47 have the Szilassi gluing.

[Gallery of 47 models](../blind.html) · [Search results](../../experiments/blind/seven.json) · [Go source](../../cmd/blind) · [Comparing shapes and types](../blind-results.md)

The [GPU port](blind-gpu.md) documents how to run the search for seven and eight planes, how we compared each trial against the CPU version, and how search time differs from the time including independent verification.

## Main series after the pilot

Each main series now covers one billion trials. The table excludes pilots and control replays. The [eight-plane run](../blind-results.md#eight-billion) includes the original ten million trials.

| Planes | Seed | Trials | Degenerate | No model | Successes | Models |
|---|---:|---|---:|---:|---:|---:|
| 7 | 2026122717 | 100 001–1 000 100 000 | 1 064 989 | 998 558 337 | 376 674 | 376 674 |
| 8 | 2026122718 | 10 001–1 000 010 000 | 1 698 781 | 998 301 176 | 43 | 43 |

All 376 674 verified seven-face surfaces have genus 1. This count leaves the number of distinct gluings undetermined. **The 43 eight-face surfaces all have genus 3. Of these, 24 match Mizhaev V2 and 19 match Röst–Vígh.** The search allowed every genus and used no prescribed gluing.

[43 hits in 3D](../curvature-09-report.html) · [Planes and face cycles](../../experiments/curvature9/complete8.json) · [Types](../../experiments/curvature9/types8.json) · [Measurements with two additional references](../../experiments/curvature9/sample.csv)

[Note 47](47-eight-sample.md) checks all 43 saved hits. The [replay](reproduce.md#curvature9) regenerates their inputs from seed and trial number, checks geometry and gluings, and reconciles the recorded totals. It skips the unsuccessful draws. An independent check of all rejections would require repeating the full search.

The [index of one billion seven-plane trials](../../experiments/blind/seven-billion.jsonl) contains one line for each of the 2 019 blocks. The `hits` field lists the absolute numbers of all successful trials, and `sha256` gives the checksum of the original Go report including its LF line ending. The command `python -B -m experiments.blind.seven_index` checks range continuity, trial order and final totals. The index omits coordinates and genera. Its audit checks the format of the hashes. Recomputing the hashes and rechecking the geometry requires the original reports or a search replay. To reproduce a single model, specify `-faces 7 -seed 2026122717 -start NUMBER -trials 1`.

### Extending the eight-plane series to one billion trials

Both original `blind-billion-02` series finished on 27 December 2026 with sequential verification. We tested the [new parallel queue](blind-pipeline.md) on a copy of part of the data. The first 10 000 000 eight-plane trials, numbers 10 001–10 010 000, yielded 16 771 degenerate arrangements, 9 983 229 empty trials and no hits.

For `blind-eight-billion-03` we checked the hashes of those 200 blocks and counted each once. We added 19 800 blocks of 50 000 trials from number 10 010 001 in a separate database, keeping seed 2026122718 and `-bound 64 -genus -1`. In the pause test the queue wrote seven new blocks and then resumed at trial 10 360 001. All seven records matched the backup.

The [checkpoint at 582 400 000 trials](../blind-results.md#eight-prefix) covered numbers 10 001–582 410 000. Its 28 hits (16 Mizhaev V2 and 12 Röst–Vígh) are the first 28 of the final 43 and include both hits below.

<a id="eight-hits"></a>

### First two hits on eight planes

The [checkpoint at 15 100 000 trials](../../experiments/blind/eight-15100000.jsonl) preserves 302 original Go reports covering 50 000 trials each, including 200 blocks from the previous stage. For seed 2026122718 and trials 10 001–15 110 000 we recorded 25 433 degenerate arrangements, 15 074 565 empty trials and two successes. We chose the cutoff after the second hit.

| Trial and original block | Genus | Vertices | Edges | Isomorphisms to Mizhaev V2 | To Röst–Vígh |
|---|---:|---:|---:|---:|---:|
| [11 450 969](../../experiments/blind/eight-first.json) | 3 | 24 | 36 | 4 | 0 |
| [15 093 349](../../experiments/blind/eight-second.json) | 3 | 24 | 36 | 4 | 0 |

[Open the first hit in 3D](../eight.html) · [Open the second](../eight.html#15093349). The “Full” and “Center” views preserve the original proportions. In “Tetrahedron” mode a projective transformation changes lengths and angles while preserving planarity and face adjacency. In both models four vertices form the convex hull and the other 20 lie strictly inside. Building the page with `python -B -m experiments.blind.view_eight` verifies this using exact fractions.

Each model has eight nine-sided faces. Of the 28 pairs of faces, 20 share one edge and the other 8 share two. Two different sets of planes give one known combinatorial type. The [reference models](08-surfaces.md) enter only in the comparison after the search.

For each hit the [gluing comparison](../../experiments/blind/identify.py) enumerates all 8! face bijections to each reference. Three incident faces determine a vertex. After relabelling we check every edge of each cycle, allowing changes to the starting point and direction. For the first hit one correspondence maps faces 0–7 to F3, F6, F7, F2, F4, F5, F8, F1. For the second, F3, F7, F6, F4, F5, F1, F8, F2 works.

We replayed both blocks of 50 000 trials on the CPU. Each report matched the saved GPU report byte for byte. Python independently recounted the degenerate arrangements and checked the reported models. The following commands replay each successful trial and perform a complete search for embeddings on its eight planes. Supply new filenames for the two commands using `-out`.

~~~sh
go run ./cmd/blind -backend cpu -faces 8 -seed 2026122718 -bound 64 -genus -1 -start 11450969 -trials 1 -trace -out first-eight.json
go run ./cmd/blind -backend cpu -faces 8 -seed 2026122718 -bound 64 -genus -1 -start 15093349 -trials 1 -trace -out second-eight.json
python -B -m experiments.blind.compare first-eight.json
python -B -m experiments.blind.compare second-eight.json
python -B -m experiments.blind.identify experiments/blind/eight-first.json
python -B -m experiments.blind.identify experiments/blind/eight-second.json
~~~

The [Windows background queue](../../experiments/blind/background/README.en.md) lets you repeat the continuation from trial 10 010 001 in a separate folder and view the status of the local run.

## How to reproduce the search

Run from the project root using Go 1.22+ and Python 3.11+. The commands below replay one hit. For a new experiment, change the seed or choose a disjoint range of trial numbers with the same seed. The output filename must be unused.

~~~sh
go run ./cmd/blind -faces 7 -seed 2026122717 -start 285 -trials 1 -trace -out first.json
python -B -m experiments.blind.compare first.json
~~~

Run the full seven-face pilot, verify it independently and build a standalone gallery with the following commands.

~~~sh
go run ./cmd/blind -faces 7 -seed 2026122717 -bound 64 -genus -1 -trials 100000 -workers 12 -out seven.json
python -B -m experiments.blind.verify seven.json --check-degenerate
python -B -m experiments.blind.gallery seven.json gallery.html
python -B -m experiments.blind.identify seven.json
~~~

The last command compares previously saved results with the known gluing by checking the triples and edges of every boundary cycle. It also reports the mapping of labels from the reference to each hit. The generator never calls this command or reads model files. The SHA-256 digest of the seven-face report is `3abc932f53dcf6712029eaa40e9df002e949ce5d08c130fc7fbd76376f1dc4ad`.

For eight planes you can run both parts of the pilot together.

~~~sh
go run ./cmd/blind -faces 8 -seed 2026122718 -trials 10000 -out eight.json
python -B -m experiments.blind.verify eight.json --check-degenerate
~~~

## What is random here?

We specify only the number of planes from 4 to 8, the random stream parameters and the trial range. The default mode retains all genera. Optionally, `-genus 2` retains surfaces with two handles. For each plane ax + by + cz = d all four integer coefficients are drawn afresh from −64 to 64 inclusive. The maximum allowed bound is 128. The same rules apply to the first plane as to every other plane. We supply no base, vertex list, symmetries, face cycles or sign tables.

The coefficient values are equiprobable. Plane orientations and the shapes themselves have different probabilities. Within a chosen plane arrangement the enumeration is deterministic. It retains every passing solution, including models in which a pair of faces shares several disjoint edges.

**Scope of the search.** We assume general position. A linearly dependent triple of normals or four planes through one point marks the whole trial as degenerate. It counts without a redraw. This excludes, in particular, models with four or more faces at a vertex. Faces must be simple planar polygonal disks, and every pair must share an edge. A sample with zero hits does not prove that a model is impossible.

## How planes give rise to faces

1. Compute all intersections of triples of planes in homogeneous integer coordinates. Seven planes allow 35 triple points and eight planes allow 56. Which of them become vertices is unknown in advance.
2. Sort the triple points on the line of each pair of planes. Select any positive even number of endpoints. The only way to join them without overlap is to pair them consecutively in order. This yields one or more edges.
3. In each plane, make the selection of each point consistent on both lines passing through it. Reject intersections of edge interiors and require one simple closed cycle. In general position the intersection of two such lines is always a triple point.
4. Assemble a surface from cycles specifying identical endpoints on their common lines. To speed this up we group cycles by the exact set of vertices on the lines currently being matched. We keep all matches. This index reproduces the linear scan because equality of the sets is precisely the admission criterion at this step.
5. Check every pair of filled polygons. On their common line consider points and the intervals between them separately. Crossing parity determines the interior, and the whole boundary is included. The common part must equal the chosen edges. This rules out extra contacts and intersections even inside a cutout.
6. Each selected point belongs to three planes and has three outgoing edges. In each incident face two sides meet there. This gives a locally closed surface. Pairwise adjacency implies connectedness. For an embedded surface the equations 2E = 3V and 2 − 2g = V − E + F determine the genus. The chosen cycles determine the numbers of vertices, edges and handles.

At bound 128 every third-order determinant has absolute value at most 6 × 128³. When comparing two rational coordinates, the absolute difference of the cross products is less than 2⁴⁹. All geometric predicates in the search fit in int64. The independent verifier uses arbitrary-precision integers and rational fractions.

## Results

| Planes | Seed | Trials | Degenerate | No model | Successful trials | Embeddings |
|---|---:|---|---:|---:|---:|---:|
| 4 | 2026122714 | 1–100 | 0 | 0 | 100 | 100 |
| 7 | 2026122717 | 1–100 000 | 105 | 99 848 | 47 | 47 |
| 8 | 2026122718 | 1–100 | 0 | 100 | 0 | 0 |
| 8 | 2026122718 | 101–10 000 | 17 | 9 883 | 0 | 0 |

All hits on four planes are tetrahedra. On seven planes each of the 47 successful trials yielded one torus with 14 vertices and 21 edges. This accounts for 0.047% of all draws in that series. On eight planes we found no surface among the 9 983 arrangements in general position. We planned the extension to 10 000 after reviewing the first 100 results and recorded it separately in Algebraic.

## Checking the results and performance

In the first series Go 1.24.13 on a Ryzen 5 3600X with 12 workers processed 100 000 seven-plane trials in 20.33 s. Direct enumeration of the first hundred eight-plane trials took 138.74 s. After adding the index, the next 9 900 eight-plane trials took 109.47 s. These times cover the computation loop of the individual runs, excluding compilation, JSON output and independent verification. Other checks ran concurrently under varying conditions.

- Full traces of the direct scan and indexed version matched byte for byte on 100 four-plane, 100 000 seven-plane and 100 eight-plane trials. The comparison includes input planes, the outcome of every trial and each embedding.
- In a separate paired measurement with one worker, after warm-up and seven repetitions in alternating order, the first 512 seven-plane trials took median times of 545.60 and 275.14 ms. The ratio was 1.98. For a single eight-plane trial, number 2, the times were 3 127 and 47.77 ms. The latter result applies only to that trial.
- In Python we independently reproduced all saved successes and degenerate counts. For all 100 four-plane trials, the first 16 seven-plane trials, seven-plane trial 285 and eight-plane trial 1, we also checked for missed solutions using a second exhaustive algorithm. It enumerates the lines of the entire plane arrangement. We did not independently enumerate all 110 100 trials in full.
- A separate test on the eight planes of the [Röst–Vígh example](08-surfaces.md) checks that the solver can assemble a surface of genus 3 with multiple shared edges. This test example is excluded from the hit count.

## Reproducibility

Each trial number from 1 to 2⁴⁸ starts a separate SplitMix64 sequence. In `blind-planes-v1` the initial state is seed + 0x9e3779b97f4a7c15 × ((trial − 1) × 65536) modulo 2⁶⁴. Before mixing we add the same constant. Take the high 32 bits and reject values smaller than the remainder of 2³² divided by the range width. Reduce the accepted word modulo the width and add the lower bound. The index is independent of the worker count.

The `-trace` flag saves the planes and outcome of each trial. For small ranges `python -B -m experiments.blind.compare file.json` also solves every input from scratch. This check can take a long time for eight planes. Run the tests with `go test -count=1 ./cmd/blind` and `python -B -m unittest experiments.blind.test_verify`.

## Continuing the search on seven and eight planes

On 27 December 2026 we registered two consecutive series. The preceding pilot data are separate. The main queue uses the following ranges. Pilot and control replay counts are excluded from these series.

| Planes | Seed | First trial | Last trial | Target |
|---|---:|---:|---:|---:|
| 7 | 2026122717 | 100 001 | 1 000 100 000 | 1 000 000 000 |
| 8 | 2026122718 | 10 001 | 10 010 000 | 10 000 000 |

Before starting the main eight-plane series, we reduced its planned size from one billion to 10 million new trials. The range `blind-billion-02/8-10m` for this series consists of 200 blocks of 50 000. The first 10 000 pilot trials are counted separately.

The profile remains unchanged. Each block has its own `-start` and `-trials`, with common parameters `-bound 64 -genus -1 -workers 12`. The original indexed version processed the first 2 300 000 new seven-plane trials. Starting at trial 2 400 001 an extra boundary cycle check is used. For eight planes the cell check is active from the start of the series. These commands replay two blocks.

~~~sh
go run ./cmd/blind -faces 7 -seed 2026122717 -bound 64 -genus -1 -workers 12 -start 2400001 -trials 500000 -out batch7.json
go run ./cmd/blind -faces 8 -seed 2026122718 -bound 64 -genus -1 -workers 12 -start 10001 -trials 50000 -out batch8.json
python -B -m experiments.blind.verify batch7.json
python -B -m experiments.blind.verify batch8.json
~~~

The search uses no reference. Both filters receive a plane arrangement that has already been checked. If there are insufficient grounds for rejection, `solvePrepared` enumerates all embeddings in the original order. Successes undergo further verification with rational coordinates. Rejections have been independently checked only on control trials.

### Moving the main queue to the GPU

On 27 December 2026 after 875 800 000 new seven-plane trials, we saved a checkpoint of 1 770 blocks and 329 720 models. Including the 100 000 pilot numbers, the last CPU trial was 875 900 000. From trial 875 900 001 the queue uses the [GPU with CPU verification](blind-gpu.md). For eight planes this mode was selected from the first main-series trial, number 10 001. Block sizes, seeds and series boundaries remained unchanged.

At the transition each engine replayed one block from the other. For trials 875 400 001–875 900 000 the full reports agreed on 169 models, and for trials 875 900 001–876 400 000 they agreed on 179 models. The first streamed eight-plane block also matched the [control report](../../experiments/blind/gpu/verified-8-10001.json) byte for byte. Control replays are excluded from the main sample.

### Why the filters preserve all solutions

**[Seven planes](../../cmd/blind/filter7.go).** A face contains six lines. Choose one as the reference and number the remaining lines in the order of their intersections with it. For each line record the order of its five intersections up to reversal. These orders uniquely determine the endpoint pairs of segments, their intersections and the cycles. The sides relative to any line L can be recovered up to a common reversal of signs. On every other line the sign changes when crossing L, and the shared points of those lines make the signs consistent. Thus identical keys correspond to the same cycles, interior points and reflex angles. The table starts empty and the original enumeration fills it as it runs.

The sets of endpoints on a shared line must agree. If an unselected triple point lies strictly inside one face and belongs to the second, this is an extra contact. Two reflex angles at the end of a shared edge also give an extra contact because both faces contain the continuation of the edge beyond the endpoint. Other combinations proceed to further search. One face has 15 possible vertices and at most 2¹⁵ endpoint sets. Their indices fit in 16 bits. For hash collisions we keep the whole chain and compare full keys.

**[Eight planes](../../cmd/blind/cells.go).** An embedded closed surface bounds a solid. Each open cell of the plane arrangement lies entirely inside or entirely outside. On each connected face the inward normal points to a consistent side. We enumerate all 256 choices of sides. A segment joining two open cells can be chosen to avoid every edge. If for every sign that changes the segment crosses toward the inward normal, it cannot exit the solid. This gives the necessary consequences of selecting each cell. If an unbounded cell can be reached by such transitions, the initial cell cannot be occupied.

For each pair of planes at least one interval between triple points must lie on a shared edge. A transverse section has either one or three occupied sectors. We enumerate both cases in all five intervals, allowing multiple edges. There are eight octants at a triple point. Along a normal in sign coordinates, they form four pairs differing in one sign. The number of pairs with different occupancy equals the number of sectors of the face around that point. An odd count is possible only at a vertex of a simple polygon, where one or three sectors are occupied. This recovers vertices from the parity of the number of occupied octants. Two opposite sectors in one face are inadmissible. We check every fully determined face for a single cycle. At each branch we consider both values of the free flag.

In general position there are 35 bounded cells, 56 triple points and 28 pairs of planes. Cells and points use separate 64-bit masks, and 32 bits suffice for pairs. Each pair has at most ten ways to exhibit an edge. The geometric predicates are unchanged.

### Measuring the speedup

The baseline is the indexed version without the new filters. We compared the versions on a Ryzen 5 3600X with Go 1.24.13 and 12 workers. Each row used a warm-up and seven paired repeats with alternating order. Computation loop time excludes writing and external verification. On short blocks the cost of populating the tables is noticeable.

| Planes | Timed trials | Baseline median | Filtered median | Speedup | Trials with full trace |
|---|---|---:|---:|---:|---:|
| [7](../../experiments/blind/audit-filter7.json) | 100 001–124 000 | 2.2382 s | 0.3021 s | 7.41× | 202 000 |
| [8](../../experiments/blind/audit-filter8.json) | 10 001–10 096 | 1.2120 s | 0.0323 s | 37.58× | 740 |

On the control ranges the full JSON reports with the original equations, each trial's outcome and all embeddings matched byte for byte. Positive eight-plane tests include the Röst–Vígh and Mizhaev models with plane permutations and reversals of equation signs. Replaying the original 10 000 eight-plane trials with the filter took 2.508 s and gave the same 17 degenerate and 9 983 empty trials. This is a separate comparison of totals.
