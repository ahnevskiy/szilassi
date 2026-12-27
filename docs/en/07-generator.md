# 07. A Szilassi polyhedron with a random base

**English** · [Русский](../07-generator.md) · [All notes](../../README.md)

27 December 2026 · [Pre-run protocol](../../experiments/generator/protocol.en.md) · [All solutions](../../experiments/generator/solutions.json) · [Atlas](../../experiments/generator/atlas.json) · [Path certificate](../../experiments/generator/bridge.json)

**On attempt 65 952 the generator found a Szilassi polyhedron with a new random hexagonal base.** This was the only success in 100 000 attempts in series C. The [gluing A](01-szilassi.md) and the rule for constructing seven planes were fixed in advance. In this experiment the generator searched for coordinates.

An additional calculation found a continuous path from the [reference model](02-find-szilassi.md) with $a=1$ to this random model. It required matching face labels and expressing the models in a common coordinate system. Below we justify the path over the entire interval.

[Rotate the 3D model and follow the path](../generator-path.html). Both endpoint shapes are shown in the same affine coordinate system.

In a follow-up study, we [compared the bases of 10 870 cataloged finds](base-shapes.md). The [hexagon atlas](../base-shapes.html) lets you select two finds and superimpose their boundaries.

## What we compared

In every series, plane 0 has equation $z=0$. The successive base vertices are 012, 023, 034, 045, 056 and 016. Pass a side plane through each edge. Compute the vertices from the 14 triples of the gluing using Cramer’s rule. Then check all faces and intersections.

| Series | Base | Tilts |
| --- | --- | --- |
| A | Known hexagon | Three random numbers, then the same three again |
| B | Same hexagon | Six independent numbers |
| C | A fresh attempt to construct a boundary on a 17 × 17 grid | The same six numbers as in B at the same attempt index |

For a directed edge from the previous vertex to the current one, set $a=\Delta y$, $b=-\Delta x$ and $M=\max(|a|,|b|)$. For any point $(x_0,y_0)$ on the edge, use the equation

$$6ax+6by+kMz=6(ax_0+by_0).$$

Choose $k$ uniformly among the integers from −12 through 12 inclusive. Normalizing by the larger absolute value of the two horizontal coefficients makes the tilt grid independent of edge length. It depends on the orientation of the axes. This sampling rule does not distribute angles uniformly.

Each experiment restarts the random number stream shared by the series. From the attempt index we first obtain a boundary seed and six tilts. The [2026 implementation of the chain construction algorithm](../../internal/polygon/polygon.go) uses a separate stream, makes up to 64 proposals per vertex and tries to close the chain once. We orient the boundary counterclockwise, keeping the initial vertex. We count failures even when the algorithm never reaches plane construction. A [separate control using the 2020 code](generator-results/legacy-2020.md) consumes random numbers in a different order.

## Results

The [pilot](../../experiments/generator/pilot-summary.json) with seed 42 yielded 9, 1 and 0 successes in 1 000 attempts per series. [Its solutions](../../experiments/generator/pilot-solutions.json) are excluded from the main sample. The following [main experiment](../../experiments/generator/summary.json) used seed 20261227 and 100 000 attempts per series.

| First outcome of an attempt | A | B | C |
| --- | ---: | ---: | ---: |
| Boundary construction failed | 0 | 0 | 50 936 |
| Degenerate triple of planes | 14 206 | 16 763 | 1 465 |
| Fourth plane through a vertex | 9 458 | 9 679 | 7 984 |
| Self-intersecting face boundary | 75 194 | 73 292 | 39 585 |
| Extra face contact | 0 | 0 | 29 |
| **Embedded model** | **1 142** | **266** | **1** |

| Series | Success rate over all attempts | 95% Wilson interval | First successful attempt | Time to first success, ms | Total, ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 1.142 % | 1.078–1.210 % | 88 | below timer resolution | 116.6 |
| B | 0.266 % | 0.236–0.300 % | 678 | 1.0 | 110.6 |
| C | 0.001 % | 0.00018–0.00566 % | 65 952 | 693.7 | 1 044.3 |

Series C produced 49 064 boundaries. The conditional success rate was 1 / 49 064, about 0.00204%, with an interval of 0.00036–0.01155%. In A and B the conditional rates equal the overall rates. Timings for one run on Windows amd64 with Go 1.24.13 include generation and geometric checks. They exclude JSON output and atlas construction. For the first success in A the timer returned 0 ns.

On this grid with a fixed base, paired tilts succeeded about 4.3 times as often as independent tilts. The single success in C gives a wide interval. These numbers cannot establish a universal rate for finding tori. The samples are paired by attempt index. Each column has its own interval. We did not test the statistical significance of differences between series. The [earlier symmetric search](02-find-szilassi.md) used a different grid, a fixed traversal order and excluded the mirror half of the search space.

### Reproducing C:65952

The boundary is $(11,15),(1,1),(4,0),(16,5),(15,10),(6,1)$. The tilts are $k=(5,-5,-6,11,2,-3)$. The planar generator’s seed 9148598432698464972 is stored as a string to avoid rounding in JavaScript. The rows below specify $Ax+By+Cz=D$.

~~~text
  0    0    1     0
 84  -30   70   474
-84   60  -70   -24
 -6  -18  -18   -24
 30  -72  132   120
 30    6   10   510
-54   54  -27  -270
~~~

For this record we also checked all 21 intersections using rational arithmetic independently of the Go code. On the common line of two faces we took all intersections with their boundaries and the endpoints of collinear segments. At each subdivision point and between consecutive points we checked membership in both polygons. In every case the common part was exactly the required segment. In the original labeling of C, the extreme vertices are 045, 145, 246 and 256.

## Exact arithmetic and search restrictions

The search excludes a vertex lying on an unrelated plane. The original experiment imposed this as a separate selection criterion. [Note 15, Section 1](15-curvature-domain.md) later showed that no fourth plane can contain a vertex in a strict realization of gluing A. This argument relies on computer-assisted sign enumeration and has yet to undergo external review. In the remaining class, for two nonadjacent sides, neither endpoint of one can lie on the line through the other. We check 63 such pairs across the seven faces. Then, for each pair of faces, we check separately on their common line that the filled regions overlap exactly along the prescribed edge.

For $0\le x,y\le16$, the absolute values of the coefficients $(A,B,C,D)$ are bounded by $96,96,192,1536$ respectively. For $D$ we use the difference of two products of nonnegative endpoint coordinates, multiplied by 6. The [range check](../../cmd/szilassi/experiment.go) runs before the calculations. For homogeneous coordinates, Cramer’s rule gives

$$|W|\le 10\,616\,832,\qquad |X|,|Y|\le169\,869\,312,\qquad |Z|\le84\,934\,656.$$

The cross products used to compare fractions are less than $2^{51}$ in absolute value. The absolute value of $AX+BY+CZ-DW$ is at most 65 229 815 808. Multiplying two such values may overflow `int64`, so we compare signs separately. For squared distances, divisions in Sturm’s algorithm and affine alignment we use `math/big`.

## Atlas of matches and paths

We build the [atlas](../../experiments/generator/atlas.json) from the main dataset. For each realization we take the 91 squared distances between vertices, divide by the largest and compare complete tables of exact fractions under the 42 automorphisms of gluing A. A match means similarity allowing reflection. The number of permutations yielding the same canonical table equals the order of the geometric symmetry group, including the identity. The `hand` field records the orientation of the ordered basis at canonical label 012. It distinguishes mirror copies within a single class. For different classes the sign alone says nothing about their relative orientation.

| Series | Models found | Distinct arrays of planes | Similarity classes allowing reflections | Symmetry group order |
| --- | ---: | ---: | ---: | ---: |
| A | 1 142 | 180 | 90 | 2 |
| B | 266 | 266 | 266 | 1 |
| C | 1 | 1 | 1 | 1 |
| Combined | 1 409 | 447 | 357 | |

In A both mirror versions occur for each of the 90 classes. All shapes realized in B and C are asymmetric. Every model has the same gluing by construction.

To certify a linear path between two sets of equations, we check the [14 determinants of normals and 35 determinants of rows](../../cmd/szilassi/deformation.go) $(A,B,C,-D)$. Nonvanishing of the first group keeps vertices finite. Nonvanishing of the second keeps every nonincident vertex strictly on the same side of each face plane. Thus the incidences of edges with the planes under examination remain unchanged. The order of their intersections along the common line cannot change without four planes meeting. Edge endpoints cannot merge for the same reason. [Note 02](02-find-szilassi.md) gives the detailed argument about sections.

When only column $C$ changes, all determinants are affine in the parameter. We need matching nonzero signs at the start and end. Interpolating all coefficients gives degrees at most 3 and 4 respectively. We check the endpoints and the difference in the number of sign variations of the Sturm sequence at 0 and 1. The file stores coefficients in ascending degree order.

We added three control models outside the sample to the 1 409 records. These are `ref:1` and `ref:2` from the earlier family and the image of the second under $x'=2x+y+1,\ y'=x+2y-1,\ z'=z$. Within each group sharing a base and the same signs, connecting every member to one representative suffices. For different bases with matching signs we check the representatives. This gave 1 408 edges certified by affine signs and one by Sturm’s theorem. The graph has three components. In particular, C:65952 is isolated because it has different signs in the original labeling.

### An additional path from the reference model to the random base

This calculation took place after the main experiment and is stored [separately](../../experiments/generator/bridge.json). It leaves the statistics and construction rules of the preceding graph unchanged.

1. In model C, assign the old faces in the order $(3,2,5,1,6,4,0)$ to new labels 0 through 6. This is an automorphism of the gluing. Multiply the row with new label 4 by −1. The geometry is unchanged.
2. In each of the two models, `ref:1` and the relabeled C, take points $W_0,W_1,W_2,W_3$ with labels 124, 145, 235 and 256. Change coordinates using $x=W_0+\sum_{j=1}^3 y_j(W_j-W_0)$. The two basis determinants are $-1728$ and $-25785217815/1318538$. Their matching signs matter when returning to the original coordinates without a reflection.
3. For an equation $F(x)=0$ the new row is $(F(W_1)-F(W_0),F(W_2)-F(W_0),F(W_3)-F(W_0),-F(W_0))$ in the convention with right-hand side $D$. Divide it by the positive number $\max_i|F(W_i)|$. Interpolate the resulting rows of the two models with parameter $0\le t\le1$.
4. For each determinant of order $d$, expansion by multilinearity in the rows gives a polynomial $\sum_{k=0}^d b_k t^k(1-t)^{d-k}$. The coefficient $b_k$ is the sum of determinants with exactly $k$ rows taken from the right endpoint. A [check using exact fractions](../../cmd/szilassi/bridge.go) shows that in each of the 49 polynomials all coefficients are nonzero and have the same sign. Hence none of these polynomials vanishes on the interval.
5. Map the entire path back from the common coordinate system using the affine map of the first basis. The start now coincides with the reference model. The endpoint differs from the random model by an affine transformation with positive determinant. Such a transformation can be continuously connected to the identity through invertible transformations. In the polar decomposition, we can interpolate the positive definite part linearly to the identity and decrease the rotation angle to zero. The translation can also be removed continuously. This gives a path to model C itself with the specified face correspondence.

Thus the missing edge in the original graph was a consequence of the choice of labels and coordinates. This experiment alone leaves the connectivity of the entire realization space open. [Note 15](15-curvature-domain.md) later gives paths between strict models up to relabelling and reflection, without size thresholds.

## Reproducing the calculation

Run the following from the project root. The first command checks both samples, all solutions, the atlas and the certificate. The second repeats one attempt. The remaining commands create results in the specified directory. Timings may differ on a new run.

~~~powershell
go test -count=1 ./cmd/szilassi ./internal/polygon
go run ./cmd/szilassi -experiment main -trial C:65952
go run ./cmd/szilassi -experiment pilot -dir experiments/generator/replay
go run ./cmd/szilassi -experiment main -dir experiments/generator/replay
go run ./cmd/szilassi -experiment atlas -dir experiments/generator/replay
go run ./cmd/szilassi -experiment bridge -dir experiments/generator/replay
~~~

In `-trial` mode, numbering starts at one within each series. For an attempt without a boundary, zero-filled arrays in the response indicate the absence of geometry. The [tests](../../cmd/szilassi/experiment_test.go) repeat all 303 000 attempts and compare aggregate counts, Wilson intervals, first successful indices and complete solution lists. The archive does not list the individual outcomes of rejected attempts. The path coefficients are also checked by direct substitution at sufficiently many points for the corresponding degree.
