# 02. Searching for the Szilassi polyhedron using seven planes

**English** · [Русский](../02-find-szilassi.md) · [All notes](../../README.md)

27 December 2026 · [Contents](../../README.md) · On the map [01. The Szilassi gluing](../research-map.html#1), [02. Random search](../research-map.html#2) and [03. Shape space](../research-map.html#3)

**Result.** Two of the 147 coefficient sets passed. Both realize the same [gluing A](01-szilassi.md) with different vertex coordinates. The search used no precomputed polyhedron coordinates.

## Reproducing the experiment

You need Go 1.22 or later. Run these commands in PowerShell from the repository root

~~~powershell
go run ./cmd/szilassi
go run ./cmd/szilassi -index 2 -html second.html
go test ./...
~~~

The first command prints the exact coordinates and creates `szilassi.html`. The second saves the other shape in `second.html`. Running a command again overwrites the selected file. Open the HTML file directly in a browser. On the “Planes” tab, select face 1 and turn on “Isolate” to see its vertex labels. The “All faces” button restores the complete model. The same window also offers [shape evolution](06-evolution.md).

You can also [construct a planar hexagon](#connection-to-the-2020-generator) with `go run . -v 6 -r 1000 -seed 42 -img map.png`. The same parameters and initial `-seed` value reproduce the same boundary.

## Reducing the problem to three parameters

Choose six points independently in space, and the fourth will usually already lie outside the plane of the first three. Each vertex must also belong to three faces at once. We therefore choose the planes first and compute the vertices from their equations.

1. In the plane $z=0$, take the rectangle $|x|\le 1$, $|y|\le 3$. Clip two opposite corners with the strip $|y-x|\le 3$. The resulting convex hexagon is face 0.
2. Pass a plane through each side. Adding the term $a z$ to the equation of a line in face 0 changes the tilt of the plane while preserving the line.
3. Impose symmetry under the rotation $(x,y,z)\mapsto(-x,-y,z)$. The six side planes form three pairs. The parameters $a,b,c$ specify their tilts.

| Pair | First plane | Second plane |
|---|---|---|
| 1 and 4 | $6x+az=6$ | $-6x+az=6$ |
| 2 and 5 | $2y+bz=6$ | $-2y+bz=6$ |
| 3 and 6 | $-2x+2y+cz=6$ | $2x-2y+cz=6$ |

The factors 6 and 2 determine the tilt step in the integer search. We chose the base shape and the step in preliminary experiments with several hexagon proportions. The count of 147 refers to the final grid.

Reflection across $z=0$ reverses the signs of all three parameters. It suffices to take $a>0$, since at $a=0$ faces 1 and 4 are parallel. With `-limit 3` we obtain $3\cdot 7\cdot 7=147$ sets. The [search code](../../cmd/szilassi/main.go) tests $a$ from 3 down to 1, and $b$ and $c$ from −3 to 3.

| Model | $a$ | $b$ | $c$ | Vertex 124 |
|---|---:|---:|---:|---|
| 1 | 2 | −1 | −3 | $(0,9/2,3)$ |
| 2 | 1 | −1 | −3 | $(0,6,6)$ |

For example, to find vertex 124, add equations 1 and 4. We obtain $z=6/a$, then $x=0$ and $y=3-bz/2$. The other end of edge 12, vertex 012, stays at $(1,3,0)$ for both tilts. Thus changing one coefficient moves some vertices while leaving others fixed.

## Search time

The first exploratory JavaScript script also varied the proportions of the base. Replaying the original traversal order gave the first success on set 3364. We did not time the original experiment. We then chose a different base for the demonstration model and ported the checks to Go using exact arithmetic.

For the final family with bound $L$, we test $L(2L+1)^2$ sets. The gluing has a fixed 14 vertices and 21 pairs of faces, so a full search takes $\Theta(L^3)$ operations. Time to first success depends on the traversal order.

| Bound | Index of first success | Time to first success | Full search | Full search time |
|---:|---:|---:|---:|---:|
| 3 | 64 | 0.067 ms | 2 of 147 | 0.142 ms |
| 12 | 226 | 0.425 ms | 283 of 7500 | 12.31 ms |

These are medians of five measurements on an AMD Ryzen 5 3600X, Windows, Go 1.24.13, with one Go execution thread. The [benchmark](../../cmd/szilassi/search_test.go) measures the search alone. A separate loop with the same checks simulates early stopping. The standard command traverses the entire grid. The timings exclude compilation, process startup and HTML output.

~~~powershell
go test ./cmd/szilassi -run '^$' -bench BenchmarkSearch -benchtime 300ms -count 5 -cpu 1
~~~

## Checking the geometry

In [geometry.go](../../cmd/szilassi/geometry.go), the triples of gluing A specify the vertices. For each pair of labels, we find the two triples containing that pair. These are the endpoints of the edge. We assemble the edges into hexagonal cycles. A test checks that adjacent faces traverse their shared edge in opposite directions.

**Exact coordinates.** We solve each triple of equations by Cramer’s rule. We store $(X,Y,Z,W)$ for the point $(X/W,Y/W,Z/W)$ with $W>0$. A zero determinant eliminates the candidate. We also reject a vertex lying on a fourth plane, even outside the corresponding face. This extra restriction simplifies contact checks. All geometric comparisons use `int64`. For `-limit` between 1 and 12, the absolute value of the determinant is at most $6\cdot 12^3$. We convert the coordinates to `float64` for rendering.

**Common line.** Two faces can intersect only on the line where their planes meet. We know the endpoints of their shared segment. We choose an axis along which the endpoints differ and sort all points on the line by that coordinate.

- If the endpoints of another edge lie on opposite sides of the second plane, we find the intersection point. A point on the shared edge indicates that the boundary crosses itself. Every edge serves as the shared edge in one of the 21 pair checks.
- Outside the shared segment, we scan the line from each end toward the segment. Far away we are outside both faces. Crossing a boundary toggles the inside/outside state. After entering one face, we must leave it before entering the other. Hitting both boundaries at once is also forbidden.
- This checks both the boundaries and the interiors of concave faces. An accepted model has $V-E+F=14-21+7=0$, so the surface has genus 1.

We also checked both models with an independent rational arithmetic calculation. It projected each face onto a coordinate plane and tested nonadjacent sides. On each common line, it checked membership in both faces at every intersection with their boundaries and at the midpoint of each interval. The same grid yielded the same two sets.

## Connection to the 2020 generator

In 2020 the generator tested sides for proper crossings in the $XY$ plane. It could miss contact between nonadjacent sides. Version `v0.1.0` already had an `IntersectsClosed` method for closed segments, but the generator still called `CheckIntersection`.

The [generator](../../internal/polygon/polygon.go) now tests all pairs of nonadjacent sides with [`IntersectsClosed`](../../internal/polygon/segment.go), which handles touching and overlapping segments. We rule out collinearity for adjacent sides. Both checks include the closing edge.

The [projection test for face 1](../../internal/polygon/segment_test.go) uses the same [points](../../internal/polygon/point.go) and segments. The equation $6x+2z=6$ determines $x$ uniquely from $z$, so we keep the coordinates $(y,z)$. Multiplication by 30 clears the denominators of the first model. We check that only adjacent sides intersect in the resulting hexagon.

## A continuous path between the two models

With $b=-1$ and $c=-3$, we can **vary $a$ continuously from 1 to 2**. In the [3D model](../../cmd/szilassi/view.html), the “Planes” tab for the initial shape includes a “Reference path” slider. It adjusts two planes and recomputes the vertices. Linear interpolation of vertex coordinates could violate planarity.

It suffices to check signs at the endpoints of the interval. The only column of the equations that depends on $a$ is the column for $z$, so every determinant formed from columns of the system is a linear function of $a$ or a constant. [TestDeformation](../../cmd/szilassi/geometry_test.go) checks two conditions.

1. For each of the 14 vertex triples, its determinant has the same nonzero sign at $a=1$ and $a=2$. Hence every vertex exists and moves continuously throughout the interval.
2. The same holds for all 35 determinants of quadruples of planes. Up to sign, each such determinant is obtained by substituting the unnormalized Cramer determinants of one vertex into the equation of the fourth plane. In gluing A, every quadruple contains at least one vertex triple, which the test also verifies. Hence no vertex lies on an unrelated plane.

Thus the endpoints of each edge remain on their respective sides of the other planes. Intersections between edges and the line under examination can neither appear nor disappear. They stay on finite segments and can change order only when four planes meet at one point. If two points are specified by the same triple of planes, they would already coincide in the initial model. The order of intersections and the outcomes of all 21 checks therefore persist. This argument applies to the specific path between these two models. [Note 15](15-curvature-domain.md) separately establishes path connectivity for strict realizations up to relabelling and reflection, without size constraints.

## Scope of the result

Symmetry, the fixed face 0 and the integer grid restrict the search space. With `-limit 12` we test 7500 sets and 283 pass. This counts parameter sets. Even the two default solutions belong to a single continuous family.
