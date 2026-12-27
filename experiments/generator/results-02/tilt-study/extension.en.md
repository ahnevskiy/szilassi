# Supplementary check after the main series

**English** · [Русский](extension.md) · [All notes](../../../../README.md)

After the first comparison we chose 121 levels. This is the closest number of levels to 128 of the form 24m + 1. The step of 1/5 preserves all 25 original values, including zero. Check the same 20 million trial numbers. For an exactly uniform distribution subdivide each old quantile into 121 subintervals, choosing a subinterval through a separate stream with a seed 1,000,000 greater than the original. This preserves all previous indices for the five sets and makes division into 121 parts exact.

As a check, repeat the five original columns and require all counters and every successful sample to match tilts.json. Separately verify inclusion of the old coefficients and the scaling. Treat 121 as exploratory, keep it outside the original family of hypotheses and choose no winner based on the outcome.

> **Publication note.** The file `tilts.json` belongs to the original local run. In the [published file](extended.json), the first five entries under `runs` for each seed reproduce its `Counts` and `Hits` values. The sixth entry contains the additional 121-level experiment.
