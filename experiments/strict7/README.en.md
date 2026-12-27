# The strict Szilassi torus. Materials for verification

**English** · [Русский](README.md) · [All notes](../../README.md)

Phase 04 · 27 December 2026 · Internal computational verification

**Conclusion.** Every model in the class specified below has exactly six vertices with positive angular defect and eight with negative angular defect. Its convex hull has exactly four extreme vertices. The fraction of the total positive angular defect concentrated at these four vertices has supremum 1, but never attains 1.

The Python implementation follows the mathematical formulation in Notes 01 and 05 of the Szilassi project. The reference model uses the equations of the family in Note 02. The program reads no Go code, tables or results. It is a second implementation of the same mathematical idea. There has been no external review or formal verification. This report makes no claim of scientific priority.

## Reproduction

Use Python 3.12 and its standard library. Run the commands from the directory containing this note. No network access or package installation is required.

~~~powershell
python -B verify.py
python -B audit.py
python -B reference.py
python -B -m unittest -v
~~~

- [verify.py](verify.py) enumerates the schemes, searches over the signs and compares the entire recomputed result with [certificates.json](certificates.json). Only the explicit command `python -B verify.py --write` overwrites this file.
- [audit.py](audit.py) checks each saved case with ordinary integers, without bit tables or importing the enumerator. This short check cannot establish completeness of the list. That requires the first command.
- [reference.py](reference.py) recomputes the exact geometry of the reference model, including all pairwise intersections, and links it to one of the certificates.
- [test_strict7.py](test_strict7.py) checks the full recomputation, errors in the certificates, the reference model, bit order, permutation signs and the limitation of the method at saddle 023. The [run log](RUN.en.md) records the original result.

## 1. Assumptions and gluing

The surface is a torus embedded in three-dimensional Euclidean space, consisting of seven simple planar hexagons without holes in distinct planes. Every two closed faces intersect in exactly one common edge. Edges have positive length and adjacent sides are noncollinear. Reflex angles are allowed.

There are 21 edges and, by Euler's formula, 14 vertices. At least three edges meet at every vertex because two distinct intersecting planes meet in a line. The degrees sum to 42, so every vertex has degree three. A triple of faces determines each vertex. If the three edge directions were coplanar, every pair would determine the same face plane, which is impossible. Consequently, the directions form a basis, and the three planes have a unique common point. No triple occurs twice.

The enumerator starts with all 35 triples of seven labels. Each pair of labels must be covered by exactly two triples, the endpoints of the edge. At each step take the first pair whose coverage is incomplete and try every set of missing triples for it. We discard a choice only if it exceeds the required multiplicity. Every complete cover determines one of these branches. This yields 120 labeled covers. For each face of every cover, the six corresponding triples form a single cycle when joined by shared pairs. The cycles determine the boundary polygons and the gluing, since both endpoints of every edge are already known.

The orbit of scheme A under all $7!$ relabelings is exactly the set found by enumeration. Fixing the order of the neighbors of face 0 leaves the two representations in Note 01. The reference model below establishes that A is geometrically realizable.

## 2. Sign of the angular defect and extremality

Let $a,b,c$ be the smaller angles between the three unit edge directions. On the unit sphere the strict triangle inequalities give $a<b+c$ and the analogous bounds. Replacing the vertex common to sides $b,c$ by its antipode gives $a<(\pi-b)+(\pi-c)$. Strictness follows from linear independence of the directions.

A vertex cannot have two reflex angles. In that case both corresponding faces would contain the continuation of the common edge beyond its endpoint. If all three angles are convex, their sum satisfies $a+b+c<2\pi$. If one is reflex, the sum satisfies $(2\pi-a)+b+c>2\pi$. Thus, with $K=2\pi-\sum\alpha$, no defect vanishes. The number $R$ of reflex angles equals the number of negative defects.

A reflex angle locally contains two opposite rays and rules out extremality. The convex hull of the surface equals the convex hull of the vertices, since each polygon lies in the convex hull of its own vertices. The hull is three-dimensional by independence of the directions. It has at least four extreme vertices. We obtain $4\le H\le14-R$, whence $R\le10$.

## 3. Special positions and completeness of the reduction

Write $F_i(x)=n_i\cdot x-d_i$. For each vertex triple $v=ijk$ the number $D_v=\det(n_i,n_j,n_k)$ is nonzero. Let $[ijkf]$ denote the determinant of the four rows $(n,-d)$ in the specified order. Substitution of the point $v$ gives

$$[ijkf]=D_v F_f(v).$$

This follows by adding the first three columns to the last with coefficients equal to the coordinates of $v$. The program checks that each of the 35 quadruples contains at least one vertex triple. Thus for fixed normals each equality $[ijkf]=0$ defines a proper hyperplane in the space of seven offsets. The coefficient of $d_f$ equals $-D_v$. We may translate the faces parallel to themselves by arbitrarily small amounts while avoiding all these hyperplanes. The determinants of the normals for triples that do not represent vertices may vanish.

The vertex coordinates depend continuously on the offsets. Edges with distinct endpoints retain their direction along the corresponding line, their traversal order and positive length. The faces remain simple because nonadjacent sides have positive distances between them and adjacent sides are noncollinear. Both the angles and the convexity of each turn are preserved.

**Preservation of the embedding.** For a fixed pair of faces, new common points can lie only on the line of their common edge. If extra intersections occur for arbitrarily small translations, choose a convergent subsequence of such points. Uniform boundedness makes this possible. Within such a small family the closed simple polygons vary continuously with their boundaries. In particular, a point outside the limiting polygon remains outside in some neighborhood, since the winding number of the boundary is preserved there. The limit lies on the original edge. It cannot be interior to the edge because points on the line outside the new segments can approach the segment only at its endpoints. At each endpoint at least one face has a strictly convex angle. In a sufficiently small common neighborhood its sector excludes the continuation beyond the endpoint. Choose the radius smaller than the distances to all remaining sides and the lengths of the incident edges. This gives a contradiction for each of the 21 pairs.

Even a weaker reduction suffices for the upper bound. After translation we need simple faces, the original turns and preservation of the original extreme vertices. Each original extreme vertex was the strict maximizer of some linear functional on a finite set. Its positive gap persists under small deformations. We do not exclude new extreme vertices in advance. An upper bound of 4 for the perturbed model implies the same upper bound for the original one. By the lower bound of 4, the extreme labels coincide.

## 4. Exhaustive enumeration

**Normalization.** For $i=0,\ldots,4$ let $b_i$ be the sign of the minor obtained from the first five rows in increasing order by omitting row $i$. Multiplying rows $i$ by $b_i$ gives all these minors the sign $\prod b_i$. If it is negative, reflect space. Choose the signs of rows 5 and 6 to make $[0125]$ and $[0126]$ positive. Finally, multiplying all seven rows by $-1$ preserves all four-row minors and reverses the signs of all three-row determinants of normals. Thus we can arrange $D_{012}>0$. All operations preserve the geometry up to reflection.

**First table.** There remain 28 free signs of minors. For a pair $p,q$ and the remaining indices $a<b<c<d$ we use the necessary Grassmann–Plücker identity

$$[pqab][pqcd]-[pqac][pqbd]+[pqad][pqbc]=0.$$

It suffices to choose a complement to the span of the first two rows and expand the usual identity for the two-dimensional determinants of the projections of the other four rows. The three nonzero terms cannot all have the same sign. Sorting each quadruple introduces the same common factor into all three products. This is checked separately for the 105 relations.

The program processes all $2^{28}$ assignments in blocks of $2^{17}$. A positive sign is encoded by zero. XOR gives the sign of a product. If $x,y,z$ are the three sign bits with the minus sign included, an assignment passes when $(x\ne y)$ or $(x\ne z)$. This leaves 27,240 rows.

**Second table.** For each row we check all $2^{13}$ choices of signs for the remaining $D_v$. The formula in Step 3 determines on which side of a plane a vertex lies, taking label order into account. On each face, for two nonadjacent sides, no endpoint of one can lie on the line of the other because this would give a zero four-row minor. The segments intersect if and only if the endpoints of each lie on opposite sides of the line of the other. We apply all 63 tests to the bit sets. The filter leaves 2,758 pairs of sign tables.

**Turns.** For consecutive $A,B,C,D$ the turns at $B,C$ have the same sign precisely when $A,D$ lie on the same side of the line $BC$. The test recovers two groups of turns. A simple hexagon has at least three convex angles because the extreme vertices of its planar convex hull are convex. In a 3+3 split both groups have equal size, so the choice of group is immaterial for counting $R$.

| Reflex angles by face | $R$ | Number of table pairs |
| --- | ---: | ---: |
| 0 1 1 1 1 2 2 | 8 | 21 |
| 1 1 1 2 2 2 3 | 12 | 1 764 |
| 1 1 2 2 2 2 2 | 12 | 945 |
| 2 2 2 2 2 2 3 | 15 | 28 |

The inequality $R\le10$ leaves the first row. All 21 cases are unambiguous, and the eight reflex angles occur at distinct vertices. Thus every strict realization has six vertices with positive angular defect and eight saddle vertices. The filters are necessary for every realization. We make no claim that every formal pattern is realizable. The count of 21 refers to sign patterns, and gives no count of geometric shapes.

## 5. Certificates of nonextremality

For a vertex $v$ with positive angular defect and its three neighbors $u_i$, write

$$w-v=\sum_{i=1}^{3} c_i (u_i-v), \qquad w\ne v.$$

If $f_i$ is the plane through $v$ and the other two neighbors, then $c_i=F_{f_i}(w)/F_{f_i}(u_i)$. The denominator is nonzero. We recover the signs from the data in Step 3, obtaining zero when $w$ is incident to $f_i$. If all $c_i\le0$, then

$$v=\frac{w+\sum_i(-c_i)u_i}{1+\sum_i(-c_i)}.$$

This is a convex combination of other vertices. In each of the 21 cases two vertices with positive defect are excluded. At most four extreme vertices remain, hence exactly four. The convex hull is a tetrahedron.

In the JSON file, `bracket_order` and `normal_order` specify the order of the signs in `brackets` and `normals`. The field `reflex_by_face` lists the reflex angles, `positive` the vertices with positive defect, `nonextreme` the pairs $v,w$ together with the neighbor order and coefficient signs, and `extreme_candidates` the remaining labels. For example, in the first pattern the witness 124 works for 016 with neighbor order 012, 056, 136 and signs $(-,0,-)$. The numerical coefficients depend on the coordinates. Their signs suffice for the proof.

For an original model in special position, take a sequence of translations. Since the set of labels is finite, a subsequence can be chosen with the same two witnesses. The bases remain nonsingular, the conditions $c_i\le0$ are closed and the vertices of the original model are distinct. The witnesses pass to the limit. This conclusion cannot automatically be extended to other schemes. Saddle 023 of the reference model shows that an arbitrary nonextreme vertex may lack such a witness. Question 04.2 remains open beyond the strict seven-face case.

## 6. Supremum of the fraction of positive curvature

For the reference model, plane 0 is $z=0$. The planes in pairs 1 and 4, 2 and 5, and 3 and 6 are given, respectively, by

$$\pm6x+2z=6,\qquad \pm2y-z=6,\qquad \pm(-2x+2y)-3z=6.$$

The program solves the systems for all 14 vertices over the rationals. It projects the boundary polygons onto coordinate planes while preserving relative positions. Planar determinants check simplicity and turns. For each pair of faces, the common line is parameterized by the endpoints of their common edge at parameters 0 and 1. All subdivision points come from intersecting the line with the sides of both polygons, including the endpoints of collinear segments. Membership is checked at the subdivision points themselves and at the midpoint of each interval. Beyond the outermost points both bounded sections are empty. In all 21 cases the common section is exactly $[0,1]$. Barycentric coordinates confirm that the convex hull has vertex labels 124, 145, 235 and 256.

Stretch the reference model by a factor $t\ge1$ along the unit vector $e=(1,1,0)/\sqrt2$ using $T_t x=x+(t-1)(e\cdot x)e$. For finite $t$ this is an invertible linear transformation that preserves the embedding, the signs of the turns and the extreme labels. The two positive angular defects at nonextreme vertices remain strictly positive. Thus the fraction $C=\sum_{v\in H}K_v/\sum_{K_v>0}K_v$ is strictly less than one.

At each of the six vertices with positive angular defect all three outgoing vectors have nonzero projection onto $e$. The normalized image of each vector then tends to $e$ or $-e$ according to the sign of its projection. At 124, 145, 235 and 256 the three signs agree within each triple and all three angles tend to zero. At 012 and 045 the signs are mixed and the angles tend to $0,\pi,\pi$ in some order. All these angles are convex, so the smaller angles between the vectors give the required limit. The program checks the signs exactly without trigonometry. Both numerator and denominator tend to $8\pi$, so $C\to1$. Monotonicity is unnecessary.

The transformations $T_t/t$ converge uniformly on the original compact surface to the orthogonal projection onto the axis. The projection is connected and has positive diameter, so it is a segment. After normalization by the actual diameter the limiting segment has length 1. The limit itself is not an admissible torus.

## Questions for an external reader

1. Is any case lost when passing from the surface to pair covers and then to a single representative A?
2. Do the arguments establish stability of the turns and strict maxima under translations, including when triples outside the vertex list are degenerate?
3. Are the signs of the minors correct, as well as the elimination of seven signs plus one sign of $D$? Independently check the 105 relations, the 63 side tests and the 3+3 case.
4. Can all 42 witnesses be reproduced by direct sign calculations? Which checks are independent of the enumeration, and which depend on its completeness?
5. Is checking the sections sufficient for the reference model, and is the limit of the curvature fraction correct? Assess separately which parts might generalize to other classes.

Current status — internal recomputation passed. Questions about other face counts, multiple common edges, minimum energy and nondegenerate optimizers require separate arguments.
