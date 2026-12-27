# At least one edge per pair

**Open** · [Branch 6.2](../../research-map.html#6.2) · [Русский](../../publications/question-6-2.md) · [Index](README.md)

## Research question

Generalize the edge table. For each pair of faces store disjoint segments on their common line and check separately that their union equals the intersection of the faces.

Test both eight-face models in branch 05. Use the 12-face genus-eight OFF file from Orchid Palms as a negative control. Six of its 66 pairs share no edge, including faces 1 and 3 with one-based numbering.

Review the scope of published classifications. Load independent coordinate sets, verify adjacency and geometry, then look for gluings outside the classes already covered.

## Computational results

In a pilot of 100,000 sets of seven planes we found 47 tori with one gluing. They are pairwise affinely inequivalent. A separate billion-trial run yielded 376,674 verified genus-one models.

At a checkpoint of 582,400,000 eight-plane trials, all 28 finds had genus three. Sixteen matched Mizhaev V2 and twelve matched Röst–Vígh. The absence of other types in this sample cannot establish completeness.

See [torus classification](../09-torus.md), [blind search](../blind.md) and [results](../../blind-results.md).
