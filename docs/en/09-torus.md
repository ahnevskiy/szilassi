# 09. Can there be another torus with pairwise adjacent faces?

**English** · [Русский](../09-torus.md) · [All notes](../../README.md)

27 December 2026 · [Combinatorics](../../experiments/topology/small.py) · [Sign check](../../experiments/topology/charts.py) · [An alternative check](../../experiments/topology/audit.py) · [Six gluings and counts](../../experiments/topology/six.json)

**Provisional conclusion supported by a computer check.** Even if two faces may share several edges, under the conditions below a torus must have seven faces and the Szilassi gluing. Different spatial shapes with this gluing exist. The two enumerations within the project agree. There has been no external review, and we have not exhaustively investigated priority.

**Earlier results.** A [public manuscript by fransys-code dated 18 December 2026](https://github.com/fransys-code/math-theorems/blob/362f982de6496f44843bc49373436a7dac4b12d8/six-faces/PROOF.md) states a stronger result about a closed surface contained in the union of at most six planes. Corollary C addresses pairwise adjacency directly. [The authors describe the verification status and earlier history](https://github.com/fransys-code/math-theorems/tree/main/six-faces). There is also an [analysis of the trivalent case](https://github.com/kaoalllex/polyhedrons/blob/main/proofs/five-and-six-faces.md). Here we check a narrower claim about the torus by our own finite enumeration, independently of the validity of these works. We make no priority claim for ruling out six faces.

## Admissibility conditions

Consider a connected closed polyhedral surface of genus one embedded in $\mathbb R^3$. The faces are simple planar polygonal disks in pairwise distinct planes. Edges have positive length, and consecutive sides are noncollinear. Every pair of faces shares at least one edge. Several such edges and additional shared vertices are allowed. All intersections consist of entire shared edges and shared vertices. In particular, an unrelated vertex cannot lie in the interior of an edge.

These conditions matter. We exclude faces split into pieces, contact at a vertex in the interior of a side, treating a union of disconnected regions as one face, handles within a face and self-intersections.

## From four to seven

From $V-E+F=0$, $3V\le 2E$ and pairwise adjacency we obtain

$$\binom F2\le E\le 3F,\qquad F\le7.$$

If $F=7$, equality on both sides forces trivalence and one edge per pair. An additional common vertex is impossible. At a trivalent vertex any two incident faces share an outgoing edge. Hence the [uniqueness of the gluing](01-szilassi.md) applies.

Suppose a pair of faces shares $m$ edges. The line of intersection of their planes contains $2m$ distinct endpoints. Shared edges cannot be consecutive, as the boundary would then have collinear consecutive sides. At each endpoint there is a third plane meeting the line at that point alone. Take the neighbor across the next side of one of the faces. One plane cannot supply two endpoints. Thus $2m\le F-2$.

For $F\le5$ there are no repeated adjacencies. For $F\le4$ there are fewer than three vertices. For $F=5$ we obtain $E=10$, $V=5$ and five quadrilaterals. Any two of them share at least three vertices. These would have to be collinear, which is impossible for three vertices of a quadrilateral under our conditions.

## Six faces. Enumerating gluings

Each pair contributes one or two edges. Let $d$ denote the number of pairs sharing two edges. Then

$$
0\le d\le3,\qquad E=15+d,\qquad V=9+d,\qquad
\sum_v(\deg v-3)=3-d.
$$

At each vertex record the cyclic order of the incident faces without repetition. In any triple of consecutive faces the normals are linearly independent. In the plane of the middle face, two consecutive sides meet at a nonzero angle. Thus the three planes meet at a unique point.

Any triple of labels in a cycle of length 3 or 4 is consecutive up to permutation. The excess valence bound allows at most one vertex of valence greater than 4. It follows that **no two distinct vertices contain the same triple of labels**. At one of them the triple would necessarily determine a unique point.

For $d=0$, the possibilities with valence 6 or with valences 5 and 4 would require 28 and 21 triples respectively, but only 20 are available. For $d=1$, a vertex of valence 5 would leave nine trivalent vertices, each of which would have to use the sixth face. That face has at most six sides. For $d\ge2$, the excess is insufficient even for a single vertex of valence 5. This leaves $3-d$ vertices of valence four and $6+2d$ trivalent vertices.

In the first implementation we fix the pairs sharing two edges up to a permutation of labels, enumerate cycles at the higher-valence vertices and complete them with triples. Each pair must occur consecutively in the cycles exactly two or four times. We pair these endpoints in every possible way. We check that each face has a single cycle and that the boundary orientations are consistent. We discard duplicates under relabeling of the six faces. The second implementation starts with the complements of the four-valent vertices and orients the faces directly.

| $d$ | Vertices | Gluing types | Pairs of gluing type and Gale order | Sign assignments | After endpoint checks | After excluding side crossings | After checking order along the line |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 9 | 1 | 1 | 256 | 51 | 10 | 0 |
| 1 | 10 | 1 | 3 | 1 536 | 250 | 14 | 0 |
| 2 | 11 | 2 | 27 | 27 648 | 3 629 | 68 | 0 |
| 3 | 12 | 2 | 147 | 301 056 | 33 058 | 316 | 0 |

## Why a finite sign enumeration suffices

Form the matrix $P$ of size $6\times4$ from the rows $(A,B,C,-D)$ of the six planes. Every triple at a vertex has rank 3. If all the planes shared a projective point, all vertices would coincide with it. Hence $P$ has rank 4.

Take a basis of the space of linear dependencies among the rows of the plane matrix as the rows of a matrix $G$ of size $2\times6$. For the plane matrix $P$, this means $GP=0$. This is the Gale transform. No column $g_i$ can vanish. Otherwise the remaining five rows of $P$ would have two independent dependencies and rank at most 3. Outside face $i$ there are at least $(9+d)-(5+d)=4$ vertices, each determined by a triple of these five rows. At rank 3 they would all coincide.

The lines through the nonzero $g_i$ give a cyclic order on the projective line. Coincident directions are allowed. By changing the basis, choose an affine coordinate with no pole at these points. We can then normalize the columns to $(1,t_i)$. Scaling a column is compensated by inversely scaling the corresponding row of $P$ and leaves the geometry unchanged. We may choose the starting point and direction of traversal arbitrarily. Only the order and equalities among the $t_i$ matter.

By the complementary minors identity, the sign of the determinant of four rows of $P$ with indices $a,b,c,f$ agrees, up to one common sign, with the sign of

$$\operatorname{sgn}(a,b,c,f,i,j)\,(t_j-t_i),$$

where $i<j$ are the two remaining indices and the first factor is the sign of the permutation. One way to obtain the identity is to reduce four independent rows to the identity matrix by multiplication on the right. Then for $P=(I_4;B)$ we can take $G=(-B,I_2)$, and expansion along the identity rows yields the formula.

This gives three reductions of the search.

1. At a four-valent vertex, the complementary pair of Gale columns is parallel.
2. The complement of each vertex triple has rank 2 in $G$ because the triple can be extended to a basis in $P$.
3. If two vertices together use exactly four faces, these four rows are independent. Otherwise their triples would give the same point. Thus the two remaining columns have distinct directions.

We exclude no other equalities in advance. In 58 368 assignments there are additional zero evaluations of planes at nonincident vertices. In particular, we need no perturbation to eliminate special positions.

For a vertex $v$, take three incident indices $a,b,c$. The cofactor vector of these three rows gives the point $v$ in homogeneous coordinates. Substituting it into plane $f$ gives the minor above. Passing to an affine point requires one common factor for all six evaluations at that vertex. We enumerate both possible signs of the factor for each vertex. A simultaneous reversal does not affect side comparisons, leaving $2^{V-1}$ possibilities. These may include geometrically impossible cases. Every actual model is represented.

## Eliminating candidates

For an edge $ij$ on the intersection of two planes, consider every other vertex $t$ on the same line, even if it is not incident to these faces.

1. At $i$ take a third plane meeting the line only at $i$, and do the same at $j$. If $t,j$ are strictly on the same side of the first plane and $t,i$ strictly on the same side of the second, then $t$ lies in the interior of $ij$. Such a candidate is inadmissible.
2. Two nonadjacent edges in the plane of a face intersect in their interiors if the endpoints of each are strictly separated by the line through the other. We test this using the signs of the corresponding side planes.
3. For any triple of distinct vertices on a common line, exactly one lies between the other two. At each point take an incident plane intersecting the line at that point. Such a plane exists by the rank of the triple of normals. Only at the middle point are the signs of the other two opposite.

The last test matters for formal sign assignments that admit no affine chart at all. The check leaves zero possibilities. The [independent code](../../experiments/topology/audit.py) also provides a shorter route. Take a transverse plane directly at $t$ and require matching signs at $i,j$. For the four values of $d$ this leaves 8, 16, 160 and 1 088 assignments. The side intersection check eliminates all of them.

Thus, under the stated assumptions, eliminating six faces together with the smaller cases reduces the torus to seven faces. The proof depends on the completeness of these enumerations. It does not classify embeddings with the same gluing up to continuous deformation.

## Reproduction and questions for reviewers

From the repository root, run the following with Python 3.12 and the standard library

~~~sh
python -B -m experiments.topology.charts
python -B -m experiments.topology.audit
~~~

The first command compares the result with all saved gluings and counts. The second recomputes gluings and signs from the two-dimensional space of linear dependencies. Both finish in a few seconds on the machine used.

Particularly important points to check are the deduction of nonrepeating triples from the geometry, completeness of the enumeration of coincident Gale directions, preservation of classes when discarding relabelings, and inclusion of nonincident vertices in the segment checks. A separate question is whether such a result has already been published for precisely this class.
