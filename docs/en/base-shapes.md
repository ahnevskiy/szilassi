# Do the Szilassi polyhedra we found have identical bases?

**English** · [Русский](../base-shapes.md) · [All notes](../../README.md)

27 December 2026 · Branches 02 and 05 · [Compare boundaries in the atlas](../base-shapes.html)

**The base plane is always the same, $z=0$. The face shape varies.** Each of the six side planes rotates about its own side of the base. Among the 872 finds in the main experiment with 100 million attempts, all 872 bases are distinct even up to similarity. In one billion attempts all 8 264 bases are likewise distinct. The first experiment is a subset of the second.

## Scope of the base catalog

This snapshot covers the series in the table below. It excludes the [later fixed-base experiments](../generator-results.md). Those experiments tested one million sets of tilts on each contour, so including every success would change the frequencies in this comparison.

We count generator records with six initial points and six coefficients. One find is one successful attempt with a specific set of parameters. We exclude repeated measurements, duplicate prefixes, replays of a single index, and duplication of the same series in sequential and parallel runs. We retain different tilts on the same boundary. We count shapes separately after grouping similar boundaries.

| Source | Finds | Base shapes |
|---|---:|---:|
| standard, seeds 0 and 42 | 8 268 | 8 268 |
| high, seeds 0 and −31 | 46 | 46 |
| historical, seeds 20261227 and 42 | 3 | 3 |
| Comparison of seven grids, seeds 101–105 | 219 | 219 |
| Comparison of six tilt sets, seeds 201–210 | 909 | 212 |
| Original 2020 generator | 2 | 2 |
| Trial Go math/rand search on a 65 × 65 grid with 121 tilts | 4 | 4 |
| **All random bases** | **9 451** | **8 754** |
| Control series A and B including the pilot | 1 418 | 1 |
| Fixed-base control on a 4 × 4 grid | 1 | 1 |
| **Total** | **10 870** | **8 756** |

All 697 repeats in the random series come from the paired tilt experiment. For a given index, we kept the six points fixed and changed the resolution of the coefficient grid. In A and B the same hexagon was specified in advance. The sample excludes arbitrary sets of planes, deformations and polyhedra with other face counts. The shape of a single distinguished face cannot tell us how many different polyhedra there are up to face relabeling.

## Three roles for the base

We call a vertex with an interior angle greater than 180° a notch. Opposite vertices are three sides apart in the cycle. We assume no central symmetry. The hull in the table is the planar hull of the six points of a single face.

| Base | Extreme points | First 100 million | First billion | All distinct random shapes |
|---|---:|---:|---:|---:|
| Convex | 6 | 276 | 2 536 | 2 676 |
| One notch | 5 | 544 | 5 296 | 5 620 |
| Two opposite notches | 3 | 52 | 432 | 458 |
| **Total** | | **872** | **8 264** | **8 754** |

In the main experiment with seed 0, the first examples of these types have indices C:3493, C:87047 and C:355519. An extreme case is C:703671544. Its hexagon occupies only $90/1241$ of the area of its triangular hull, about 7.25%. The table reports frequencies among successes. They depend on the algorithm and the method of counting duplicates.

## What the seven faces have in common

For all 10 870 records we reconstructed the 14 vertices in rational coordinates from the plane equations. We verified the embeddings and examined 76 090 faces. Every model has **one convex face, four faces with one notch and two faces with two notches**. The two notches on a single face are always opposite. These faces adjoin opposite edges of the unique convex face. All 21 assignments of these roles occurred among the labeled models.

### Verification for strict gluing A

The distribution 1, 4, 2 already followed from the [sign enumeration in Note 05](05-four-vertices.md). We extended [TestCurvatureSigns](../../cmd/szilassi/curvature_test.go) to check the relative positions of notches and edges and the number of supporting sides. A strict model is an embedded torus made of seven simple planar hexagons in distinct planes with nonzero edge lengths and no straight angles. Every pair of faces intersects in exactly their shared edge.

After imposing $R\le10$, 21 normalized sign assignments remain. Checking each gives the following results.

1. The vector of notch counts in face label order is different for all 21 assignments. The convex face can be labeled in seven ways. It has three pairs of opposite edges for the faces with two notches. The test checks both the arrangement and the number of distinct vectors.
2. If a face has two notches, the indices of its reflex vertices differ by three modulo six.
3. On a face with 0, 1 or 2 notches respectively, there are 6, 4 or 1 sides for which the other four vertices lie strictly on one side of the line through the edge. The signs for this test come from the column of the other face containing the edge.

For the first two claims it suffices that small generic translations of the planes preserve the signs of turns and simplicity of the boundaries. As shown in Note 05, every strict realization can be approximated this way by positions with all quadruple determinants nonzero.

### Why the planar hull has 6, 5 or 3 vertices

In general position, a convex hexagon has six extreme vertices. With one notch, neither side incident to the reflex vertex can be a supporting side. The test shows that the four remaining sides are strictly supporting. Their endpoints give five extreme vertices.

With two opposite notches, four convex angles remain, forming two adjacent pairs. If all four vertices were extreme, both pairs would form sides of the hull. Indeed, the line through two extreme vertices consecutive on a simple boundary is either supporting or cuts a chord through the hull. In the latter case the rest of the boundary would have to cross the chord to visit the extreme vertices on both sides. But the test finds only one supporting side. Thus there are exactly three extreme points.

A special position with two notches cannot have more extreme points because each extreme point persists under a small translation. With one notch, the four supporting sides remain supporting in the limit. Suppose a vertex of face $F$ other than the endpoints of such a side lies on its line $F\cap G$. The gluing does not make this vertex incident to $G$. Translate $G$ parallel to itself, keeping $F$ and this vertex fixed. Choose the direction so that the vertex moves to the opposite side of the line from a vertex adjacent to the edge that is known to lie off the line. An arbitrarily small further perturbation into general position preserves these two strict signs. We would lose one of the four required supporting sides. Hence all four are strictly supporting in the original configuration as well.

This is a computer-assisted argument for the specified strict gluing. There has been no independent external review. The argument does not imply the frequencies of the three roles.

## Reproducing the comparison

For each boundary we construct the matrix of all 15 squared pairwise distances. We allow six choices of starting vertex and two traversal directions. To compare up to similarity, divide the 15 integers by their greatest common divisor and take the lexicographically smallest result. Such a matrix determines the configuration up to translation, rotation, reflection and uniform scaling. Comparing without scaling gives the same number of classes. Lengths are computed from the original points. To check turns on the other faces we use a one-to-one affine projection from each face plane onto a coordinate plane.

Each [catalog](../../experiments/generator/base-catalog.json) entry contains an index, 12 coordinates in boundary order and 6 integer tilt indices. Indices start at one except for the tiny control example with index 0. We added one to the indices of earlier experiments with zero-based numbering. For an odd number of levels $L$ the step is $24/(L-1)$. With 128 levels we store odd numbers from −127 to 127 with multiplier $12/127$. The coefficients specify relative height. A common positive scaling of height does not affect the signs of turns or the hull type. Series A and B are read from the archived [main](../../experiments/generator/solutions.json) and [pilot](../../experiments/generator/pilot-solutions.json) files.

We repeated one billion standard attempts with seed 0, comparing every index on the CPU. All counts and complete models matched between the regular and verification GPU runs. The indices of all 8 264 solutions matched the prototype archive after the numbering adjustment.

From the repository root, run

~~~sh
python -B -m experiments.generator.base_shapes --verify
python -B -m unittest experiments.generator.test_base_shapes
go test -count=1 -v -run '^TestCurvatureSigns$' ./cmd/szilassi
~~~

The first command independently verifies all models and prints the [summary](../../experiments/generator/base-summary.json). The second repeats the comparison with the saved summary and tests boundary transformations. The third checks the finite sign enumeration. To update the data in the standalone atlas, run `python -B -m experiments.generator.build_base_gallery`.
