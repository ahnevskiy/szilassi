# Where does the eight-plane OpenCL kernel spend its time?

**Open** · [Branch 6.3](../../research-map.html#6.3) · [Русский](../../publications/question-6-3.md) · [Index](README.md)

## Research question

Measure cell construction, orientation enumeration, face-cycle checks, workgroup synchronization and CPU transfers. Even 99.9% GPU activity tells us little about individual thread efficiency.

After the background run, profile blind-planes-v1 separately with seed 2026122718, trials 631,660,001–632,060,000, bound 64, any genus and blocks of 50,000. Add positive controls of both types. Check for counters on occupancy, divergence, register usage and barrier stalls.

For each optimization save the baseline, compare all inputs, outcomes and embeddings byte for byte and repeat paired measurements without the profiler. Follow the [project rules](../search-rules.md). Treat a change in sampling as a separate experiment.
