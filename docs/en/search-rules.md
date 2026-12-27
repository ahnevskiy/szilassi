# Project rules for searches and optimizations

**English** · [Русский](../search-rules.md) · [All notes](../../README.md)

Adopted on 27 December 2026. These rules apply to sequential and parallel searches on CPUs and GPUs.

**Accept a speedup only if every candidate is preserved and repeated measurements demonstrate an improvement over the fixed baseline. Every attempt, including a rejection, must be reproducible by index.**

## Before the experiment

Record the source version, command, profile, grid, number and step of tilts, gluing, random number algorithm and version, seed, numbering scheme and range of attempts. For benchmarks, record the hardware, compiler version, worker count and the exact start and end of the timed section. If there are uncommitted changes, save the commit ID together with a snapshot of the code or a patch including all new files.

With a fixed generator version, the same profile, seed and attempt indices reproduce the sample. Count overlapping ranges only once. For a new sample, choose a seed that selects a different stream or take the next range of indices. In the `historical` profile, seeds congruent modulo $2^{31}-1$ select the same stream.

## What must match

1. Both versions process every specified index exactly once. Count failures, duplicates and mirror images. Stopping at the first find changes the protocol.
2. For each index compare the input and the first check outcome. In series C compare the six tilt indices and the ordered base vertices or failure to construct the base. In a blind search compare the ordered list of input plane equations. For successes also compare the complete models, including plane equations. Check all counts and the list of finds in index order. Equal numbers of successes alone are insufficient.
3. When skipping computations, explain why the result is preserved throughout the admissible domain, including boundary cases and arithmetic limits. Agreement on a control sample confirms only the cases tested.

If any result differs, save the first mismatching index and both versions of the result. Do not accept the speedup until the cause is resolved. Treat heuristics and changes to the distribution, grid or admissibility criterion as a separate experiment with its own protocol.

## How to measure and what to save

Test each change separately against the same baseline, then measure the final combination. Warm up both versions, alternate the order of runs and use identical inputs and conditions. Measure the equivalence checks separately. For CPU runs, use the seven repetitions in the audit as a guide. The speedup is the median baseline time divided by the median time of the new version. If the gain is indistinguishable from the variation between runs, say so in the report.

Save raw measurements, run order, experiment parameters, counts, models, number of mismatches and the decision on each change, including rejected ones. For publication, include the code version and enough data to reproduce the experiment. Git excludes the working directory `experiments/generator/replay/`, and repeating a run may overwrite its report. Save the code version separately from the search JSON.

## Quick check

From the repository root, you can check agreement with the direct calculation, the historical archive and results obtained with different worker counts.

~~~sh
go test -count=1 ./cmd/szilassi -run 'Test(SearchEquivalentToDirect|HistoricalSearchMatchesArchive|CounterProfiles|ProfileWorkersAndOutput)$'
go run ./cmd/szilassi -profile standard -seed 0 -trial C:3493
~~~

The first command checks the control samples. The second reproduces one find. Accepting an optimization also requires comparing the entire declared range and taking paired measurements of both versions.

The [CPU audit](cpu-audit.md) gives a worked example. See the [search guide](search-profiles.md) for commands and report formats.
