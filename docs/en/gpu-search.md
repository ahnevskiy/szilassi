# Searching for the Szilassi polyhedron on a GPU

**English** · [Русский](../gpu-search.md) · [All notes](../../README.md)

27 December 2026 · Branch 02, step 2.2 · Series C, gluing A

**100 million attempts on an RTX 3070 took 0.212 s including final verification on the CPU.** The search was 54.5 times as fast as the optimized version on 12 threads of a Ryzen 5 3600X. The full command time fell from 11.586 to 0.557 s, a 20.8× speedup. All 872 finds matched the CPU results, including coordinates and plane equations.

## Running the search

On Windows x64, you need a driver with OpenCL C 1.2 support. We tested on an NVIDIA GeForce RTX 3070 with driver 610.88. Building requires Go 1.22 or later. The compiled executable and driver suffice to run the search. The program embeds the OpenCL kernel. In PowerShell from the repository root, run

~~~powershell
go build -o szilassi.exe ./cmd/szilassi
.\szilassi.exe -backend gpu -profile standard -seed 0 -attempts 100000000
~~~

The program saves the report to `experiments/generator/replay/search-standard-0-100000000-gpu.json`. For a new sample, specify a different seed. To replay a single find, run `.\szilassi.exe -profile standard -seed 0 -trial C:3493`. This command runs on the CPU without a graphics card.

| Option | Effect |
|---|---|
| `-backend cpu` | Default mode. The CPU supports all three profiles. |
| `-backend gpu` | Requires an available GPU. Supports `standard` and `high`. For `historical` the original Go math/rand sequence is preserved on the CPU. |
| `-backend auto` | Tries to open the GPU and build the kernel. If unavailable, it switches to the CPU and reports the reason. A verification failure stops the run. |
| `-gpu-check` | Compares every attempt with the CPU. In this mode `totalNs` includes the full comparison. The benchmark script measures speed in separate runs without this flag. The report filename ends in `-gpu-check.json`. |
| `-gpu-batch 2097152` | Default number of attempts per batch. Accepts values from 1 to 4 194 304. The `-attempts` option sets the size of the original sample. |
| `-gpu-resume` | Saves progress after the first complete batch and approximately once a second thereafter. To resume, repeat the same command with the same executable. |
| `-workers 12` | Upper bound on the number of CPU workers. Does not affect the OpenCL work-group size. |

The `-gpu-*` options enable strict GPU mode. On a machine with multiple graphics cards, the program selects the first available little-endian OpenCL device with a compiler. Other systems can use the CPU. A single series is limited to indices from 1 through 2³² inclusive.

On resumption, the program checks the checksum of the `.partial` file, the experiment parameters, program and kernel versions, graphics card and driver. Processing resumes at the first attempt after the saved batch. Any unfinished work is recomputed. The progress file is deleted after the final JSON is written. Do not run two copies simultaneously with the same report filename in the same directory.

## Seven paired measurements per sample

| Mode and sample size | Finds | CPU search | GPU + CPU search | Search speedup | Full command, CPU → GPU | Command speedup |
|---|---:|---:|---:|---:|---:|---:|
| [standard · 1 million](../../experiments/generator/gpu-1m.json) | 9 | 114.0 ms | 2.66 ms | 42.8× | 126 → 270 ms | 0.47× |
| [standard · 16 777 216](../../experiments/generator/gpu-standard.json) | 146 | 1 929 ms | 38.20 ms | 50.5× | 1 946 → 314 ms | 6.19× |
| [standard · 100 million](../../experiments/generator/gpu-100m.json) | 872 | 11 564 ms | 212.26 ms | 54.5× | 11 586 → 557 ms | 20.79× |
| [high · 4 000 003](../../experiments/generator/gpu-high.json) | 27 | 424.0 ms | 9.08 ms | 46.7× | 435 → 253 ms | 1.72× |

For one million attempts the CPU is faster overall on this machine. For the long series of 100 million attempts the search itself reached about 471 million attempts per second. Across seven runs this time ranged from 184 to 303 ms. The full GPU command took 449 to 801 ms. The first compilation on a different driver may take additional time.

We saved the CPU baseline before integrating the GPU, after the [CPU audit](cpu-audit.md). Both builds use identical source code for generation, classification and batched CPU search. We used the hardware listed above with Windows amd64, Go 1.24.13 and 12 workers. The `standard` samples use seed 0 and are nested. For `high` we used seed −31 and a partial final batch. Different successful attempt indices can represent geometrically equivalent models.

We warmed up both versions and performed a full comparison before timing. The order of programs alternated between consecutive pairs. The table gives medians of seven runs and ratios of medians. The search time `totalNs` includes generation, waiting for OpenCL, transferring results, sorting and final verification of all candidates. The command time `wallNs` was measured externally for a separate invocation of the compiled executable, including opening the device, preparing the program, a control run and writing JSON. It excludes Go compilation. OpenCL preparation time is recorded separately in `gpu.initNs`. Each experiment report contains checksums of the executables and kernel.

## Preserving the enumeration

1. For index C:i, the `counter-v1` sequence starts at `((i-1) << 32) + mix64(seed)` modulo 2⁶⁴. Each work-item receives one index. Padding work-items at the end of the last batch participate only in synchronization. The zero-based GPU index is converted to the series index after widening it to 64 bits.
2. The [kernel](../../cmd/szilassi/search.cl) chooses six tilts and constructs the base. Call order, resampling for uniformity, the limit of 64 candidates per vertex, contact checks, closure and orientation match the CPU implementation. Intersection checks compare signs because multiplying two determinants can overflow 32 bits in high mode.
3. The [OpenCL code generator](../../cmd/szilassi/gpu_kernel.go) uses the gluing tables from Go. Six base vertices are already known. The kernel computes the remaining eight intersections and 56 signs relative to nonincident planes. A degenerate triple takes precedence over a fourth plane through a vertex. The nine pairs of nonadjacent base sides were checked during construction, leaving 54 pairs. Intermediate values stay within the bounds of the [CPU integer arithmetic](../../cmd/szilassi/experiment.go).
4. In normal mode the GPU returns five counts and the indices of all candidates for the last check. The buffer can hold even an entire batch. The [Go code](../../cmd/szilassi/gpu.go) checks the sum of the counts, index range and absence of duplicates, restores index order and reconstructs every candidate. Rational coordinate comparisons in the check of 21 pairs of filled faces use exact 128-bit products. Of 100 million attempts, 28 783 candidates returned to the CPU. Of these, 27 911 were rejected for extra contact and 872 passed verification.

### What we verified

At startup the program compares up to 4 099 control indices with the CPU and checks that both kernel modes give identical candidate lists and counts. Control trials are excluded from the search statistics. In normal mode `gpu.verified` is zero. With `-gpu-check`, the program compares all six tilts, boundary coordinates or construction failure, preselection code, membership in the candidate list and counts across all indices. The same exact CPU classifier computes the final candidate outcomes. A mismatch stops the run and saves diagnostics to `.mismatch.json`.

Full comparison found no discrepancies in the four experiments in the table. Accounting for overlapping ranges, we checked **104 000 003 distinct profile–index pairs** at the indicated seeds. In every timed run all six final counts and the complete ordered models matched the separate CPU build. An independent Python verifier rechecked all saved solutions using rational arithmetic. These checks cover the specific samples tested.

After the main benchmarks we added diagnostic output for startup comparison failures. The kernel and calculations were unchanged. In the final build we repeated the full comparison for 100 million and 4 000 003 attempts. To test recovery, we interrupted the process after it saved 2 097 152 attempts. Resuming at C:2097153 gave the same 872 models and all the same counts.

## Reproducing the verification

You need Windows x64, OpenCL, Go and Python 3.12. The environment flag enables tests on a real device, including a check of the very last index C:4294967296. For your own comparison, you can use two builds or the same executable in two modes.

~~~powershell
$env:SZILASSI_GPU_TEST = "1"
go test -count=1 ./...
go vet ./...
go build -o szilassi.exe ./cmd/szilassi
$dir = "experiments/generator/replay"
python -B -m experiments.generator.benchmark_gpu --cpu .\szilassi.exe --gpu .\szilassi.exe --profile standard --seed 0 --attempts 100000000 --workers 12 --repeats 7 --output "$dir/compare.json" --save-reports "$dir/compare"
python -B -m experiments.generator.verify_search "$dir/compare/gpu.json"
~~~

The [benchmark script](../../experiments/generator/benchmark_gpu.py) runs the full comparison separately before timing the pairs. The links in the table provide the raw data for each comparison. To repeat the other series, change the profile, seed and attempt count and specify separate output paths.
