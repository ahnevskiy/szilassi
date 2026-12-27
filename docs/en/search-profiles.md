# Three search modes for the Szilassi polyhedron

**English** · [Русский](../search-profiles.md) · [All notes](../../README.md)

Before starting a new experiment, record the run parameters and code version as specified in the [project rules for searches and optimizations](search-rules.md).

For new experiments we chose **standard — 65 × 65 with 121 tilts**. In all three modes the generator chooses six tilt indices, attempts to construct a random hexagon and checks for an embedding with the fixed gluing A. This is series C. The grid constrains only the six vertices of the base. We compute the other eight as intersections of planes.

| Mode | Key | Grid | Tilts | Coefficient step | Default attempts | Seed |
|---|---|---:|---:|---:|---:|---:|
| Historical | `historical` | 17 × 17 | 25 | 1 | 100 000 | 20261227 |
| Standard | `standard` | 65 × 65 | 121 | 1/5 | 1 000 000 | 0 |
| High resolution | `high` | 257 × 257 | 257 | 3/32 | 1 000 000 | 0 |

In all modes the coefficient ranges from −12 through 12 inclusive. Zero corresponds to a vertical side plane. Uniform steps in the coefficient give nonuniform angular steps. Standard mode divides each old interval into five parts, retaining all 25 previous values. High-resolution mode has its own tilt grid. It includes only some of the values from standard mode.

## Running the search

Run one of the three commands from the project root. You need Go 1.22 or later.

~~~sh
go run ./cmd/szilassi -profile historical
go run ./cmd/szilassi -profile standard
go run ./cmd/szilassi -profile high
~~~

The command `go run ./cmd/szilassi -experiment search` starts standard mode. Specifying `-attempts` without a mode also selects it. Running the command without arguments still builds the symmetric model and the HTML file. The archived `-experiment main` option reproduces the original series A, B and C. A batch run with this option overwrites the archived files by default, including their timings. Add `-dir experiments/generator/replay` to preserve them.

The following example runs the search with six CPU workers. Repeating it with a different number of workers gives the same outcomes and the same solution order.

~~~sh
go run ./cmd/szilassi -profile standard -attempts 2000000 -seed 42 -workers 6 -dir experiments/generator/replay
~~~

By default GOMAXPROCS sets the parallelism limit. Fewer workers are used if there are fewer blocks. On a 64-bit system a run can contain up to 2³² attempts. Increasing the count with otherwise unchanged parameters repeats the beginning of the previous run. For a new sample, choose a different stream. In `historical`, seeds congruent modulo $2^{31}-1$ give identical Go `math/rand` sequences.

The program uses the CPU by default. For `standard` and `high` on Windows x64, you can specify `-backend gpu`. The [GPU guide](gpu-search.md) covers verification of every trial, resuming after an interruption and measurements on an RTX 3070.

## Reference results and replaying one attempt

With the parameters in the table, historical mode reproduces all counts from the archived series C and its single find. The first million attempts in each of the standard and high-resolution modes yielded nine successes. These numbers serve as implementation checks. They do not establish equal success probabilities.

| Profile | Boundary construction failed | Degenerate triple | Fourth plane | Self-intersection | Extra contact | Success | First successful index |
|---|---:|---:|---:|---:|---:|---:|---:|
| historical | 50 936 | 1 465 | 7 984 | 39 585 | 29 | 1 | 65 952 |
| standard | 493 040 | 382 | 10 305 | 496 009 | 255 | 9 | 3 493 |
| high | 492 513 | 20 | 1 011 | 506 148 | 299 | 9 | 384 356 |

Numbering starts at one. For replay, specify the profile and seed of the original run. You can omit the seed if you used the default. Passing `-trial C:3493` alone produces an error. Replay runs on the CPU and prints JSON to the terminal without changing the batch report. For an archived experiment, use e.g. `-experiment main -trial C:65952`.

~~~sh
go run ./cmd/szilassi -profile historical -trial C:65952
go run ./cmd/szilassi -profile standard -trial C:3493
go run ./cmd/szilassi -profile high -trial C:384356
~~~

For the historical series we repeat the original Go math/rand calls up to the requested index. In the two new modes, the counter-v1 generator computes the starting point of the sequence directly from the seed and attempt index. It first chooses six tilts, then coordinate pairs x, y. An attempt that fails to construct a boundary remains in the denominator. Duplicates and mirror images count.

## Files and exact verification

By default reports are stored in `experiments/generator/replay/`. The filename includes the profile, seed and attempt count. Repeating a run with the same parameters updates the file. The archived `summary.json` and `solutions.json` stay unchanged. The `totalNs` time includes generation and geometric checks. The file is written after timing ends.

The JSON records the profile, grid and tilt parameters, random number algorithm (`random`), `seed`, attempt count, outcome counts and models of all finds with their indices. Rejected attempts can be replayed by index with `-trial`. GPU reports also contain device information and checksums for the kernel and program. Git excludes the `replay/` directory, and the report omits the source code version. For publication, save the report together with the exact code version, including any local changes.

In a repeat check on 27 December 2026, runs of `standard` with `-seed 0 -attempts 1000000` on 1 and 12 workers produced the same `counts` and `solutions` as the saved report. All nine models matched. A separate call with `-profile standard -trial C:3493` reproduced the entire first `solutions` entry.

In the report, `tilts` contains integer tilt indices. Multiply an index by `tiltStep` to obtain the coefficient. The `planes` field already contains equations with the correct height scale. For a step t/d and index j, the plane row is `[6da, 6db, tjM, 6d(ax + by)]`, where a = Δy, b = −Δx and M = max(|a|, |b|). No further rescaling of the model is needed.

During the search we use the integer index j in place of the fractional coefficient. This amounts to an invertible rescaling of the z coordinate that preserves intersections. We restore the original scale before exporting. For the 257 × 257 grid the bounds on the integer columns inside the search are 1 536, 1 536, 32 768 and 393 216. Determinants and equation evaluations fit in signed 64-bit integers. Comparisons of rational coordinates use 128-bit products.

After running all three profiles with their defaults, you can independently verify the reports with Python 3.12 and the standard library.

~~~sh
python -B -m experiments.generator.verify_search experiments/generator/replay/search-historical-20261227-100000.json
python -B -m experiments.generator.verify_search experiments/generator/replay/search-standard-0-1000000.json
python -B -m experiments.generator.verify_search experiments/generator/replay/search-high-0-1000000.json
~~~

The verifier checks the grid and tilt parameters, count totals, index order and consistency of the plane equations with the contour and tilts. For each stored solution it reconstructs the rational vertices and verifies genus 1 and all 21 face intersections. It does not regenerate the sample from the seed or check rejected attempts. Use `go test -count=1 ./...` to replay control samples.

## Checking the base boundary

When adding an edge or closing the boundary, the [generator](../../internal/polygon/polygon.go) checks the new edge against all nonadjacent edges. The sign of the determinant

$$T(A,B,P)=(B_x-A_x)(P_y-A_y)-(B_y-A_y)(P_x-A_x)$$

shows which side of the directed line AB contains P. If C and D lie on opposite sides of AB and A and B on opposite sides of CD, then the segments intersect in their interiors. [`CheckIntersection` already performed this test in 2020](https://github.com/ahnevskiy/szilassi/blob/adb2c0d89c7673d8df4d44352ee4474a68506402/segment.go#L127-L140). The [`angleBetweenVectors` function using `Acos`](https://github.com/ahnevskiy/szilassi/blob/adb2c0d89c7673d8df4d44352ee4474a68506402/vector.go#L18-L20) played no role in this check.

Today [`intersectsPoints`](../../internal/polygon/segment.go) computes all four determinants using integers. For a zero value it checks whether the point lies within the bounds of the segment in both coordinates. This rejects touching and overlapping edges while allowing a point on the extension of an edge. Adjacent edges may share a vertex, but three consecutive vertices cannot be collinear.

## How Szilassi conducted his search

[Lajos Szilassi’s recollections, pp. 372–373](https://acta.bibl.u-szeged.hu/64235/1/tudomanyos_es_muveszeti_muhelymunkak_370-374.pdf#page=3) describe a BASIC program for a Wang 2200/C with 16 KB of memory. The initial check ruled out self-intersecting hexagons. On one occasion all seven faces passed this check, but assembly revealed intersections beyond the shared edges. Szilassi added a second check and obtained a valid model on 8 March 1977.

In an [English-language presentation, p. 460](https://archive.bridgesmathart.org/2008/bridges2008-459.pdf#page=2), the author explains that he varied the positions of the seven vertices of the Császár polyhedron. Polarity mapped each point $(a,b,c)$ to a plane $ax+by+cz=1$. Intersections of prescribed triples gave the 14 vertices. In our [series C](07-generator.md) a random hexagon specifies the six base vertices, six tilts determine the side planes, and eight vertices remain to be computed from triples of planes. These sources document an early computer search. Priority for the specific random-base method remains an open question.
