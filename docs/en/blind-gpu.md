# Blind search over random planes on the GPU

**English** · [Русский](../blind-gpu.md) · [All notes](../../README.md)

27 December 2026 · Branch 06, step 6.2 · `blind-gpu-port-01`

On an RTX 3070 the seven-plane search ran **10.26 times faster**. Including independent verification of every hit, the speedup was **3.28×**. For eight planes we obtained **3.01×**. Both modes preserve the [blind-planes-v1](blind.md) sample and passed comparison against the original CPU version. We accepted the GPU implementation as an opt-in mode for both profiles.

For long runs use the [resumable queue with parallel verification](blind-pipeline.md). Its timings include writing each block to SQLite.

## Measured times

| Planes and block size | Measurement | CPU | GPU with CPU completion | Speedup | GPU trials/s |
|---|---|---:|---:|---:|---:|
| [7 · 500 000](../../experiments/blind/gpu/audit-7.json) | Search | 3.415 s | 0.333 s | 10.26× | 1 501 678 |
| 7 · 500 000 | Search, JSON, verification | 4.033 s | 1.229 s | 3.28× | 406 690 |
| [8 · 50 000](../../experiments/blind/gpu/audit-8.json) | Search | 12.120 s | 4.027 s | 3.01× | 12 417 |
| 8 · 50 000 | Search, JSON, verification | 12.131 s | 4.027 s | 3.01× | 12 415 |

The seven-plane block contained 204 models. After the GPU port, reading JSON and independently checking rational coordinates took a median of 0.871 s. This was the longest stage for this block in the sequential verification benchmark. The eight-plane block contained no models. Verification time will change with the hit rate.

Test system — Ryzen 5 3600X, 12 Go 1.24.13 workers, Windows amd64, GeForce RTX 3070, driver 610.88, Python 3.12.10. The main CPU series continued in the background. After warm-up we ran seven timed pairs on each block, alternating the order. The speedup is the ratio of medians. With verification, seven-plane times ranged from 3.838 to 4.574 s on the CPU and from 1.061 to 1.588 s on the GPU. Eight-plane times ranged from 11.060 to 13.107 s on the CPU and from 3.951 to 4.275 s on the GPU.

- `searchNs` includes generation, transfers to and from the device, synchronization, all CPU replays and model assembly. It excludes device setup, compilation and table construction.
- `wallNs` is measured externally. This benchmark launched a new CPU process for every block. The GPU served consecutive blocks in one process. The [current queue](blind-pipeline.md) uses one Go process with `-stream` for either backend. Timing includes receipt of JSON and [independent verification](../../experiments/blind/verify.py). It excludes building the Go binary, comparison with the control result, compression and writing to SQLite.
- `oneShot` was measured separately in a single run including process startup and shutdown and device initialization. With verification, seven planes took 4.088 s on the CPU and 2.247 s on the GPU. Eight planes took 12.865 and 4.310 s. The driver may already have cached the compilation result. For short runs the preparation costs can exceed the savings.

## Verifying the port

All ranges use `-bound 64 -genus -1 -workers 12`. The seed for seven planes is 2026122717 and for eight planes 2026122718. These are control runs excluded from the main queue counters.

| Planes | Trials | Degenerate | Empty | Models | Discrepancies |
|---|---|---:|---:|---:|---:|
| 7 | [1–100 000](../../experiments/blind/seven.json) | 105 | 99 848 | 47 | 0 |
| 7 | [2 400 001–2 900 000](../../experiments/blind/gpu/verified-7-2400001.json) | 516 | 499 280 | 204 | 0 |
| 8 | [1–10 000](../../experiments/blind/gpu/verified-8-1.json) | 17 | 9 983 | 0 | 0 |
| 8 | [10 001–60 000](../../experiments/blind/gpu/verified-8-10001.json) | 73 | 49 927 | 0 | 0 |

The full JSON reports matched byte for byte, including the outcomes of **all 660 000 trials**, 18 720 000 coefficients, the counters and the ordered models. We independently verified each of the 251 models in Python. In every benchmark we also compared reports from ordinary runs without tracing. The [final build](../../experiments/blind/gpu/final-control.json) reproduced the checksums of all four traces on both CPU and GPU. We did not perform an independent exhaustive search on every rejected input.

Since the two eight-plane control samples (trials 1–60 000) produced no successes, we separately supplied the GPU with the equations of two [known models](08-surfaces.md), Röst–Vígh and Mizhaev V2. After scaling the second model, permuting planes and reversing equation signs, all 16 positive controls reached the candidate stage. Both degenerate inputs were recognized. Tests also cover the first rejected random word, the largest seed and trial number 2⁴⁸, partial groups and forced CPU fallback on reaching the work limit.

## How to run

You need Windows x64, Go 1.22 or later, and a graphics driver with an OpenCL C 1.2 compiler. Independent verification requires Python 3.11+. The executable contains the kernels. The standalone Go program defaults to CPU search. When GPU mode is explicitly requested, unsupported parameters or an OpenCL error stop the run. Use the CPU for other sizes and bounds.

Run the following in PowerShell from the repository root.

~~~powershell
go build -o blind.exe ./cmd/blind
.\blind.exe -backend gpu -faces 7 -seed 2026122717 -start 1 -trials 100000 -workers 12 -out pilot7.json
python -B -m experiments.blind.verify pilot7.json
.\blind.exe -backend gpu -faces 8 -seed 2026122718 -start 10001 -trials 50000 -workers 12 -out block8.json
python -B -m experiments.blind.verify block8.json
~~~

Paths passed to `-out` must be new. The code defines the GPU profile limits explicitly — 7 or 8 planes with `-bound 64`. The `-genus` flag applies in the final solver. The default retains every genus. For a single-trial trace use `-start 285 -trials 1 -trace` with the first seed.

### Several consecutive blocks

The `-stream` flag retains the GPU context and tables in memory. Supply one JSON object per line. Each output line is a standalone report in the usual format. The diagnostic stream gives graphics card parameters and timings. Here is an example for two blocks of 500 thousand trials.

~~~powershell
@('{"start":2400001,"trials":500000}', '{"start":2900001,"trials":500000}') |
    .\blind.exe -backend gpu -faces 7 -seed 2026122717 -workers 12 -stream |
    ForEach-Object { ($_ | ConvertFrom-Json).counts }
~~~

This example only prints the counters. For a persistent queue the calling process reads stdout and stderr, verifies each response and saves the confirmed block. After a failure it replays the unconfirmed range. The CLI itself keeps no log and removes no duplicates. An invalid input line stops the stream. You cannot combine `-stream` with `-start`, `-trials` or `-out`. For a large study it is prudent to limit the size of one request. The response and any requested trace remain in RAM until the block finishes.

## What the GPU computes

Both kernels use the [same SplitMix64 stream and general-position criterion](blind.md). The trial number determines the input independently of block size. The GPU draws every coefficient, repeating the draw if a random word is too small. The search uses no grids of bases or angles, no fixed gluing and no previously found surfaces.

The [shared Go code](../../cmd/blind/gpu.go) breaks each block into consecutive chunks of at most 65 536 trials. The GPU returns one state per trial. Two outcomes are final — degeneracy and impossibility of assembling a surface. A candidate, an unknown configuration or exhaustion of the work budget triggers a full replay of the trial with the standard [Go solver](../../cmd/blind/solve.go). In an ordinary run the CPU reconstructs the equations from the seed and trial number. With `-trace` all coefficients are read back from the GPU, including those of rejected inputs. A missing buffer or unknown state code is treated as an error. Results are merged in trial order, preserving the order of the models within each trial.

### Seven planes

1. [Preparation](../../cmd/blind/prepare7.cl) determines the order of the five triple points on each of the 21 lines. We take the first coordinate in which the direction vector of the line is nonzero. That coordinate distinguishes any two points on the line. A zero denominator indicates a dependent triple, and equality of two fractions with nonzero denominators indicates a fourth plane through the same point.
2. The standard enumerator populates the [boundary cycle cache](../../cmd/blind/gpu7_atlas.go) on a separate sequence of 4 500 trials with seed 10717. The table stores the admissible cycles for a single face. The [CPU description](blind.md) explains why the orders suffice. For each arrangement we account for all 120 permutations relative to the reference line. A hash match requires comparison of all five rows. If the full list of cycles will not fit, we skip the entire key and send the corresponding inputs to the CPU.
3. A [group of 128 threads](../../cmd/blind/join7.cl) partitions the boundary cycles of the first face by the remainder of the cycle index. The [remaining loops](../../cmd/blind/gpu7.go) match vertices and contacts. For a face with zero-based index f the first 15 − C(6 − f, 2) local pairs are known. An index on the first 0, 5 or 9 bits only selects a range. The comparison covers all known bits and both contact masks. A single compatible set suffices to send the trial to the CPU. If one thread reads more than 4 096 records, the entire trial also goes to the CPU. An atomic maximum preserves a replay request from any thread.

### Eight planes

The [kernel](../../cmd/blind/cells8.cl) implements the [cell occupancy conditions](../../cmd/blind/cells.go). A group of 256 threads builds 56 triple points, sorts them along 28 lines and reconstructs the cells from their signs. If the counts of bounded or exterior cells differ from 35 and 58, respectively, the CPU decides the outcome. The geometry buffer is reused in batches of 512 trials.

Each of the 256 choices of inward sides has its own group of 32 threads. For each pair of faces we check five intervals and both edge configurations, with one or three occupied sectors. If every admissible way of exhibiting an edge requires the same value for a cell, that value is mandatory. Otherwise branching explores both values. Occupancy propagates inward, emptiness outward. These implications are monotone because crossing a plane along the inward normal cannot take a point out of the solid.

For a fully determined face, parity of occupancy of the eight octants identifies the vertices. We check for one closed cycle and exclude configurations with six edge rays at a triple point. Each branch fixes at least one new cell, so depth is at most 35. If any orientation takes more than 32 768 steps or produces a candidate, [Go replays the entire trial](../../cmd/blind/gpu8.go).

**Arithmetic bounds.** For coefficients of absolute value at most 64, Cramer's rule gives numerators and denominators bounded by 6 × 64³ = 1 572 864. Substitution into a fourth equation is bounded by 24 × 64⁴ = 402 653 184. Both values fit in signed 32 bits. Products for comparing fractions are formed after widening to signed 64 bits. Each product has absolute value below 2⁴². The geometric calculations require no rounding.

## How to repeat the comparison

The [audit tool](../../experiments/blind/benchmark_gpu.py) saves the control reports, trace SHA-256 digests and, in case of a discrepancy, the first mismatching trial number and both outputs. For an ordinary replay both implementations are already in one executable. Use new output directories.

~~~powershell
go build -o blind.exe ./cmd/blind
$env:BLIND_GPU_TEST = '1'
go test -count=1 ./cmd/blind
python -B -m unittest experiments.blind.test_verify
python -B -m experiments.blind.benchmark_gpu --exe .\blind.exe --faces 7 --out experiments/blind/replay/run7
python -B -m experiments.blind.benchmark_gpu --exe .\blind.exe --faces 8 --out experiments/blind/replay/run8
~~~

For the measurements in the table we built the baseline before the changes. The [checksum list](../../experiments/blind/gpu/sources.json) records the working tree including new files. Only the eight-plane kernel and tests changed between the seven-plane and eight-plane builds. The [original main.go](../../experiments/blind/gpu/cpu-main.go.txt) is preserved separately. The other Go sources in the baseline CPU build match the current sources. Two Python modules changed after the measurements, `experiments/blind/verify.py` and `experiments/surfaces/verify.py`. The [version comparison](../../experiments/blind/pipeline-audit/validation.json) belongs to the subsequent queue audit. To build this baseline without changing the working code, run the following from the project root.

~~~powershell
$dir = 'experiments/blind/replay/base'
New-Item -ItemType Directory -Path $dir -ErrorAction Stop | Out-Null
Copy-Item experiments/blind/gpu/cpu-main.go.txt "$dir/main.go"
Copy-Item cmd/blind/arrangement.go,cmd/blind/cells.go,cmd/blind/filter7.go,cmd/blind/solve.go $dir
go build -o experiments/blind/replay/base.exe ./experiments/blind/replay/base
~~~

Add `--base experiments/blind/replay/base.exe` to the audit commands and select new directories. The build path and Go metadata can affect the executable hash. The input file hashes and matching traces are what matters for reproduction. Working snapshots and raw experiment data are stored separately in the local `blind-gpu-port-01` directory.
