# 01. Can the Szilassi torus be glued together differently?

**English** · [Русский](../01-szilassi.md) · [All notes](../../README.md)

27 December 2026 · [Contents](../../README.md) · On the map [01. The Szilassi gluing](../research-map.html#1) and [06. New polyhedra](../research-map.html#6)

Next we [construct a spatial model from seven planes](02-find-szilassi.md).

**Under the strict adjacency condition, the gluing is unique.** If every pair of faces shares exactly one edge and has no other points in common, the torus consists of seven hexagons. They admit different arrangements in space, but their gluing is determined up to relabeling the faces.

## Where 0, 1 and 6 come from

Consider a connected closed surface without self-intersections in three-dimensional space. Its faces are simple planar polygons without holes in distinct planes. Reflex angles are allowed.

Let $F$ denote the number of faces, $E$ the number of edges, $V$ the number of vertices and $g$ the genus of the surface (the number of handles).

1. Each pair of faces contributes one edge, so $E=F(F-1)/2$.
2. Three faces meet at each vertex. If four or more met there, two faces that were nonconsecutive in the cyclic order around the vertex would share a point outside their common edge. Hence $3V=2E$.
3. Substituting into Euler’s formula $V-E+F=2-2g$ gives

$$
g=\frac{(F-3)(F-4)}{12}.
$$

| Faces | Sides per face | Edges | Vertices | Genus |
|---:|---:|---:|---:|---:|
| 4 | 3 | 6 | 4 | 0 |
| 7 | 6 | 21 | 14 | 1 |
| 12 | 11 | 66 | 44 | 6 |
| 15 | 14 | 105 | 70 | 11 |

The table shows cases where the counts are integers. Existence also requires a spatial realization of the faces.

## Checking uniqueness for g = 1

The formula gives $F=7$. Label the faces with the digits 0 through 6. Vertex 012 is where faces 0, 1 and 2 meet. The order of digits within a triple is immaterial.

Two distinct vertices cannot have the same triple. Otherwise all three pairwise edges at the first vertex would run to the second along the same segment.

Number the neighbors of face 0 in cyclic order from 1 to 6. This fixes six vertices

~~~
012 023 034 045 056 016
~~~

Choose the remaining eight vertices from the 20 triples on digits 1–6. Each pair of digits must appear exactly twice, once at each end of the corresponding edge.

The search examined all $\binom{20}{8}=125970$ sets. The pair counts alone left only two possibilities

~~~
A   124 135 136 145 235 246 256 346
B   125 134 135 146 236 245 246 356
~~~

Both give a single cycle of length six around each face. The permutation $2\leftrightarrow6$, $3\leftrightarrow5$ maps A to B and preserves the first six triples as a set. It reverses the traversal of face 0. There are no other gluings. The existence of at least one spatial realization is known from [Szilassi’s paper, Sections 2 and 4](https://www.mi.sanu.ac.rs/vismath/visbook/szilassi/).

### Reproducing the count

The following self-contained example uses Python 3 and its standard library. The project’s generator is written in Go.

~~~python
from collections import Counter
from itertools import combinations

fixed = "012 023 034 045 056 016".split()
pool = ["".join(t) for t in combinations("123456", 3)]
for other in combinations(pool, 8):
    vertices = fixed + list(other)
    counts = Counter(p for t in vertices for p in combinations(t, 2))
    if len(counts) == 21 and set(counts.values()) == {2}:
        print(*other)
~~~

## What to check in space

For gluing A, choose seven planes. Each of the 14 triples specifies an intersection of three planes, which must be a single point. A pair of digits specifies an edge joining two such points. For example, edge 12 joins 012 and 124. The boundary order of face 0 is already known. It remains to check that the vertices are distinct, each boundary is simple and the faces have no extra intersections. This construction keeps the hexagons planar automatically.

[Table 3 in the paper by Grünbaum and Szilassi](https://faculty.washington.edu/moishe/branko/BG277%20Toroidal%20complexes.pdf#page=17) provides a test case for the code. It gives the vertex coordinates and the list of vertices of each face. Its labels must be matched to ours.

Stretching a realization along one axis preserves planes and introduces no new intersections. This gives infinitely many shapes. The enumeration alone does not settle whether a continuous deformation connects two realizations. [Note 15](15-curvature-domain.md) gives such a path for any two strict realizations up to relabelling and reflection, without size constraints.

## What is known about the next cases

- **Exactly one shared edge and no other intersections.** [Andrei Pirozhkov’s preprint of 14 December 2026](https://arxiv.org/abs/2612.22739) reports a computer-assisted proof that none of the 59 gluings with 12 faces and genus 6 can be realized. We [checked the 59 gluings and the construction of the first formula](12-scope.md). Reproducing all 59 refutations is outside the scope of our checks. The result does not automatically extend to 15 faces.
- **At least one shared edge.** Allowing several shared edges means that $E=F(F-1)/2$ need no longer hold. There are two distinct gluings with eight nine-sided faces and genus 3. Of the 28 pairs of faces, 20 share one edge each and 8 share two each. See [Mizhaev](https://arxiv.org/abs/2609.17700) and [Röst and Vígh](https://arxiv.org/abs/2609.32998).
