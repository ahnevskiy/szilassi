# Blind search queue with exact verification

**English** · [Русский](../blind-pipeline.md) · [All notes](../../README.md)

27 December 2026 · Branch 06, step 6.2 · `blind-pipeline-01`

**On seven planes the queue writes verified results 2.48 times faster.** Over three million trials with 1 120 hits, the median fell from 5.066 to 2.041 s. This was a control replay of six archived blocks from the [main series](blind.md). The repeated hits were excluded from the research statistics.

## How to run

Run the commands in PowerShell from the project root. You need Go 1.22+, Python 3.11+ and, for GPU mode, [OpenCL on Windows x64](blind-gpu.md). The queue defaults to GPU search and the standalone Go program defaults to CPU search. The commands reproduce the control range. The database file must be new on the initial run. For a new series specify a separate database file, seed and range in accordance with the [project rule](search-rules.md).

~~~powershell
go build -o blind.exe ./cmd/blind
$db = 'experiments/blind/replay/demo-7.sqlite3'
python -B -m experiments.blind.queue --exe .\blind.exe --db $db --faces 7 --seed 2026122717 --start 875900001 --trials 3000000 --block-size 500000
~~~

To pause, run the following in a second terminal in the same directory.

~~~powershell
python -B -m experiments.blind.queue --db experiments/blind/replay/demo-7.sqlite3 --pause
~~~

Wait for `paused` or `complete`. To resume after a pause or failure, use a snapshot of the same sources and the same executable.

~~~powershell
python -B -m experiments.blind.queue --exe .\blind.exe --db experiments/blind/replay/demo-7.sqlite3 --resume
~~~

Each `committed` line reports `start` and `trials` for the newly saved block and cumulative counts of saved trials and models in `done` and `hits`. The default block size is 500 000 trials for seven planes and 50 000 for eight. The `--backend cpu` option selects CPU search. Mode `--full` enables additional geometric calculations. For a sequential control, specify `--processes 0 --window 1 --full`. The `--workers` flag sets the number of Go workers and `--processes` the number of Python processes.

## How verification works

1. One [request stream](../../experiments/blind/stream.py) keeps the Go process open with `-stream`. While the GPU searches the next block, three Python processes independently verify previous blocks. The [queue](../../experiments/blind/pipeline.py) holds up to four blocks, including those requested, being computed or awaiting storage. This bounds the amount of data in memory.
2. Each process receives a whole block with all its reported models. The [verifier](../../experiments/blind/verify.py) reconstructs each successful arrangement from the seed and trial number, checks cycles, incidence and genus, and detects duplicate embeddings. The [surface checks](../../experiments/surfaces/verify.py) cover exact intersections, contacts, topology, nonzero volume and any available certificates. In `validation_only` mode the function returns after all these checks. Angles, folds, curvature and extra report fields play no part in any decision about admissibility. Outside the queue the default remains the full calculation.
3. [A single writer](../../experiments/blind/queue.py) receives results in trial order even if processes finish out of order. Each block uses one SQLite transaction with WAL and `synchronous=FULL`. The `blocks` table retains the original Go JSON compressed with zlib, its SHA-256 digest, parameters, counts and timing. The primary key prevents overwriting. The sum of parallel verification times may exceed elapsed time.
4. A pause prevents new requests while allowing outstanding requests to finish. On verification failure, the problematic JSON is saved alongside the database. Later blocks are excluded from the database. On resumption the program checks the parameters, Python sources, SHA-256 digest of the executable, range continuity and checksums of the saved reports. Work begins at the first unconfirmed trial. A second writer is blocked. Resumption is disabled for old databases without the `blind_plan` table.

## Measurements

Ryzen 5 3600X, 6 cores and 12 threads, RTX 3070, driver 610.88, Windows x64, Go 1.24.13, 12 Go workers, Python 3.12.10, SQLite 3.49.1. All variants use identical inputs — `blind-planes-v1`, SplitMix64, seed 2026122717, trials 875 900 001–878 900 000, `-bound 64 -genus -1`. No grids, angles or gluing are specified in advance.

We warmed up each variant, then ran seven series alternating forward and reverse order. Speedup is the ratio of medians within a single table. Timing excludes device setup, opening the database, process startup and control comparisons. The baseline uses full sequential verification within the same measurement code. The original verifier modules were saved separately and compared against the new mode.

### Verification of saved reports

Timings include reading JSON from memory, verification, communication between processes, compression and returning blocks in order. [All repetitions and parameters](../../experiments/blind/pipeline-audit/replay.json).

| Mode | Median | Models/s | Speedup |
|---|---:|---:|---:|
| Full verification in the main process | 3.364 s | 333 | 1.00× |
| Only skip additional metrics | 2.487 s | 450 | 1.35× |
| Only use three processes, full metrics | 1.364 s | 821 | 2.47× |
| Three processes without additional metrics | 0.988 s | 1 134 | 3.41× |

### From the GPU request to the last SQLite write

Timings include search, candidate processing in Go, JSON transfer, all verification stages and committing six blocks. [All repetitions and parameters](../../experiments/blind/pipeline-audit/gpu.json).

| Mode | Median | Min–max | Trials/s | Speedup |
|---|---:|---:|---:|---:|
| Sequential | 5.066 s | 4.994–5.140 s | 592 199 | 1.00× |
| GPU overlapping with one verification process, full metrics | 3.752 s | 3.673–3.786 s | 799 604 | 1.35× |
| GPU overlapping with three processes without additional metrics | 2.041 s | 2.024–2.127 s | 1 470 161 | 2.48× |

We accept all three changes for the queue. Speedups from separate tables cannot be multiplied. We chose the window size and process count based on these experiments without claiming a global optimum. The first 10 000 000 trials of the main eight-plane series had no hits. Search accounted for nearly all of that runtime. The hits in the [extended series](../blind-results.md) came later. This experiment did not measure end-to-end speedup for eight planes.

## Cross-checks and recovery

- The [CPU and GPU traces](../../experiments/blind/pipeline-audit/traces.json) matched byte for byte in 61 pairs of blocks of 50 000 trials each. In addition to seven-plane trials we checked eight planes with seed 2026122718, trials 10 001–60 000. Totals were 85 600 000 coefficients, 3 359 degenerate arrangements, 3 045 521 empty trials and 1 120 successes. The original generator and distribution remained unchanged.
- The [verifier comparison](../../experiments/blind/pipeline-audit/validation.json) covered all 1 120 models. Trial numbers, planes, cycles, genus, incidence and edge keys agreed. Both versions rejected 15 corrupted examples for identical reasons. Python independently checks the reported models. For rejected trials we compare the traces of the two search implementations.
- In every measurement we checked the decompressed reports, order and counters against the archive. The [pause test](../../experiments/blind/pipeline-audit/resume.json) wrote four blocks containing 762 models and resumed at trial 877 900 001. The first four records remained unchanged. All six blocks matched the archive. Tests also simulate device failure, report corruption, incorrect ordering and a competing writer.

## How to repeat the audit

Each run requires a new directory. Tracing reconstructs the full control reports. Without `--data` the benchmarking tool generates them on the CPU outside the timed interval. For comparison with the frozen sources, pass `audit_validation` the option `--base` with the path to a snapshot containing the `experiments` directory. By default the comparison uses both modes of the current version.

~~~powershell
go build -o blind.exe ./cmd/blind
$dir = 'experiments/blind/replay/audit-01'
$env:BLIND_EXE = (Resolve-Path .\blind.exe).Path
$env:BLIND_GPU_TEST = '1'
go test -count=1 ./cmd/blind
python -B -m unittest experiments.surfaces.test_verify experiments.blind.test_verify experiments.blind.test_stream experiments.blind.test_pipeline experiments.blind.test_queue
python -B -m experiments.blind.trace_pipeline --exe .\blind.exe --out "$dir/traces"
python -B -m experiments.blind.audit_validation --data "$dir/traces" --out "$dir/validation"
python -B -m experiments.blind.benchmark_pipeline --mode replay --exe .\blind.exe --data "$dir/traces" --out "$dir/replay"
python -B -m experiments.blind.benchmark_pipeline --mode gpu --exe .\blind.exe --data "$dir/traces" --out "$dir/gpu"
~~~

The local Algebraic directory `blind-pipeline-01` holds the protocol, a baseline snapshot from working tree `983c0178`, SHA-256 digests, the original blocks, measurements and a deployed copy of the queue. Both completed studies are stored separately in `blind-billion-02`.
