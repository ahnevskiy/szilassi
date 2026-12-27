# How long does one search take?

**Open** · [Branch 1.2](../../research-map.html#1.2) · [Русский](../../publications/question-1-2.md) · [Index](README.md)

## Research question

Run `go run ./cmd/szilassi`. With a bound of 3, 2 of 147 choices work. With a bound of 12, 283 of 7,500 work.

On a Ryzen 5 3600X, the first solution was trial 64 of 147, after 0.067 ms. The full search took 0.142 ms. These are medians of five Go runs.

Compare equivalent stages. The timings exclude choosing the gluing, base and symmetry, writing and compiling the program and exporting the model.

See [the original measurement conditions](../02-find-szilassi.md).
