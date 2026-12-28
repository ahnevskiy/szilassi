# 48. A tetrahedral hull and exactly four positive defects

**English** · [Русский](../48-eight-hull.md) · [All notes](../../README.md)

28 December 2026 · [Step 09.2](../research-map.html#9.2) · [Reproduce](../../experiments/curvature9/README.en.md) · Internal checks, awaiting external review

## The two classes

Fix the vertex labels and face cycles of [Mizhaev V2](../../experiments/surfaces/models/mizhaev.json) or [Röst–Vígh](../../experiments/surfaces/models/rost-vigh.json). Consider every embedded realization by simple planar nonagons in distinct planes, with nonzero edges and no consecutive collinear sides. In each gluing there are 24 trivalent vertices, 36 edges, eight faces and genus three. Of the 28 pairs of faces, 20 share one edge each and eight share two disjoint edges each. Multiple edges of a face pair are collinear.

**Claim with a finite certificate.** Exactly four vertices have positive angular defect. They span the convex hull. Every other vertex has negative defect and lies strictly inside this tetrahedron. The entire surface meets its boundary along exactly two opposite edges.

| Gluing and labelling | Positive vertices | Contact edges |
|---|---|---|
| Mizhaev V2 | 5, 8, 20, 24 | 5–8, 20–24 |
| Röst–Vígh I | 1, 2, 3, 4 | 1–2, 3–4 |
| Röst–Vígh II | 13, 14, 15, 16 | 13–16, 14–15 |

Faces are numbered from 0 to 7 in JSON order. The two Röst–Vígh rows are related by the face permutation with images $(4,7,6,5,2,1,0,3)$. Vertex triples determine the vertex map. The checker verifies each cycle up to its starting point and reversal. The [43 hits](47-eight-sample.md) are not an assumption of the proof.

## 1. Local geometry

The three outgoing rays are independent. Otherwise all three face planes coincide since any two rays span a plane. Their three normals are also independent. Two reflex angles at a vertex would both contain a short continuation of the common edge beyond the vertex, violating embeddedness.

Write $a,b,c$ for the smaller angles between rays. Strict triangle inequalities on the unit sphere give $a<b+c$ and, replacing the opposite spherical vertex by its antipode, $a<(\pi-b)+(\pi-c)$. Independence excludes equality. With three convex corners $K=2\pi-a-b-c>0$. With one reflex angle $2\pi-a$ we have $K=a-b-c<0$.

## 2. A necessary sign system

Let $F_i(x)=n_i\cdot x-d_i$. Use the eight rows $(n_i,-d_i)$ and the row $(0,0,0,1)$ at index 8. First assume all four-row minors are nonzero. Use 318 signs.

* $B(i,j,k,l)$ is the alternating sign of the determinant, with 126 variables for increasing quadruples. Write $D(i,j,k)=B(i,j,k,8)$.
* $S(v,f)=\operatorname{sign} F_f(v)$ for the 120 nonincident vertex–face pairs. Choose each row sign to make the first such vertex positive. Choose the orientation of space so that $D$ for the increasing triple at vertex 1 is positive.
* $T(v,f)$ is positive for a convex corner and negative for a reflex one, on the 72 incident pairs.

Apply the following constraints in the [formula generator](../../experiments/curvature9/combinatorics/formula.py).

1. At a vertex given by triple $i,j,k$, adding the first three columns with coefficients from the vertex to the last column gives $S(v,f)=B(i,j,k,f)D(i,j,k)$. There are 120 equations.
2. At least one turn in each of the 72 pairs at vertices is positive by §1.
3. For successive vertices $a,u,v,b$ on face $f$ with second face $g$ along $uv$, require $T(u,f)T(v,f)=S(a,g)S(b,g)$. The turns agree exactly when the two outer vertices are on the same side of the directed line. There are 72 equations.
4. If another vertex on that line has triple $f,g,h$, require $S(u,h)=S(v,h)$. Otherwise that vertex lies inside the edge. This gives 64 checks including multiplicities.
5. For two nonadjacent sides of one face, forbid their lines simultaneously strictly separating the endpoints of the other segment. This excludes a crossing. Impose this only when all four side signs exist, covering 136 pairs.
6. Fix two rows $i,j$ and four others $a<b<c<d$. The three signed products below cannot all agree. The corresponding determinant products sum to zero by the two-dimensional minor identity in the quotient by the first two rows. This gives 1,260 conditions.

$$
B(ijab)B(ijcd),\quad -B(ijac)B(ijbd),\quad B(ijad)B(ijbc).
$$

## 3. Exhaustion

Encode each forbidden sign assignment by one disjunction false precisely there. The conjunctive normal form for either class has

$$
9+120\cdot4+72+72\cdot8+64\cdot2+136\cdot4+1260\cdot16=21969.
$$

From rational controls compute the sign tables above, using the oriented area vector dotted with the cross product of consecutive directed edges to classify turns. Check every clause and forbid each complete 318-sign assignment by one extra clause. The remaining system is inconsistent. The [Mizhaev](../../experiments/curvature9/combinatorics/mizhaev.rup) and [Röst–Vígh](../../experiments/curvature9/combinatorics/rost-vigh.rup) certificates give 1,512 and 1,757 reverse unit propagation steps respectively. For each new clause assume every literal in it false. If all but one literal of an earlier clause are false, force the last one. A contradiction proves the new clause redundant. The final empty clause proves inconsistency.

The [first checker](../../experiments/curvature9/combinatorics/verify_rup.py) requires no SAT solver. A [second implementation](../../experiments/curvature9/stretch/audit_cnf.py) enumerates all permutations, finds 4 and 8 automorphisms, reconstructs the clauses including multiplicities and checks both proofs independently. [Removing one block at a time](../../experiments/curvature9/stretch/negative.py) makes each of the three damaged proofs fail. Omitting condition 6 would allow a spurious Mizhaev pattern with eight positive defects.

## 4. Removing general position

Small perturbations of the eight planes preserve the designated triple intersections, simple faces and turn signs. Each vertex triple is independent, adjacent edges remain noncollinear, and disjoint sides of each face have positive separation. The necessary conditions use only these properties and the retained restriction on reflex angles. Global embeddedness of the perturbation is unnecessary. The nonzero sets of the 126 nontrivial determinant polynomials have dense intersection. Hence the same turns occur in the sign enumeration. Each of the three turn patterns fixes a unique normalized table.

A vertex cannot lie in a fourth plane. Translating that plane in opposite directions changes the relative side signs of this vertex and a vertex off that plane, while fixing both vertices. Either strict choice persists under a further generic perturbation, contradicting uniqueness. Thus row normalizations are locally fixed. If a normal triple were dependent, two normals would still be independent since their planes meet along an edge. Tilting the third across their span permits both determinant signs. Finally a zero finite four-row minor could be given either sign by translating the fourth plane, since its cofactor is now nonzero. Both cases contradict the same uniqueness.

## 5. Contact with the hull

An extreme vertex cannot have a reflex sector, which contains a small segment with the vertex at its midpoint. Only four candidates remain by the tables, and a three-dimensional hull needs all four. An arbitrary supporting plane through a reflex sector must contain its whole plane because a sector wider than a half-plane cannot fit into one. But each face contains a vertex with a reflex angle in a different face, so no face plane can support the surface. Thus all other vertices are strictly interior.

On a supporting plane every point of a face is a convex combination of vertices of that face on the same support. [Checking the cycles](../../experiments/curvature9/combinatorics/contact.py) shows that the only pairs of extreme vertices on a common face are exactly the two edges listed above. This proves the claimed contact. [Note 49](49-eight-signs.md) gives a converse that recognizes embeddings from the determinant signs.
