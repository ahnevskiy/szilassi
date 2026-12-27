# 03. Narrow notches and four outer tips

**English** · [Русский](../03-inward-corners.md) · [All notes](../../README.md)

27 December 2026 · [Contents](../../README.md) · On the map [04. Convex hull](../research-map.html#4) and [05. Notches and folds](../research-map.html#5)

[Our Szilassi model](02-find-szilassi.md) at $a=2$ and the two eight-faced polyhedra all have sharp notches. Checking the coordinates of all three models revealed another similarity. Their convex hulls are tetrahedra.

The comparison uses data from [Mizhaev’s Tables 1–2](https://arxiv.org/pdf/2609.17700#page=2) and [Tables 1–2 of Röst and Vígh](https://arxiv.org/pdf/2609.32998#page=2). Both arXiv versions are dated September 2026. In [Table 3 of the second paper](https://arxiv.org/pdf/2609.32998#page=6), the authors also compare reflex face angles and pairs of faces sharing two edges.

| Feature | Szilassi | Mizhaev V2 | Röst–Vígh |
|---|---:|---:|---:|
| Genus | 1 | 3 | 3 |
| Saddle vertices | 8 of 14 | 20 of 24 | 20 of 24 |
| Edges with an interior dihedral angle greater than 180° | 5 | 14 | 16 |
| Narrowest notch | 29.9° | 9.4° | 19.3° |
| One example of such a notch | face 1, vertex 016 | F1, vertex 2 | B1, vertex 20 |
| Convex hull vertices | 124, 145, 235, 256 | 5, 8, 20, 24 | 1, 2, 3, 4 |

## How to check

**Notch.** For each planar face, take the vertices in boundary order. For a triple $A,B,C$, a turn opposite to the boundary orientation identifies a reflex angle at $B$. The angle between $A-B$ and $C-B$ then measures the opening of the notch. The interior face angle is $360°$ minus that opening. In the Szilassi model, the triple 012, 016, 136 gives $330{,}1°$ inside and $29{,}9°$ outside.

**Fold.** Orient the face boundaries consistently so that the normals point outward. Let $e$ follow the boundary of the first face and let $n_1,n_2$ be the outward normals of the two adjacent faces. If $e\cdot(n_1\times n_2)<0$, the edge folds inward. We count each edge once. The two eight-faced polyhedra have the same number of notches but different numbers of inward folds.

**Saddle.** Add up the interior angles of all faces incident to a vertex. If the sum exceeds $360°$, the vertex is a saddle. In these three models, each saddle has exactly one reflex face angle. Both eight-faced polyhedra have four faces with three notches and four with two, for a total of $4\cdot3+4\cdot2=20$.

**Hull.** Take the four points listed above and express each vertex of the model in barycentric coordinates with respect to their tetrahedron. All four weights are nonnegative and sum to one. In the eight-faced polyhedra, all 20 remaining vertices lie strictly inside. In our Szilassi model, six other vertices lie on the hull boundary and four strictly inside. For this model it suffices to check two inequalities

$$
|x|\le\frac23(3-z),\qquad |y|\le\frac12(6+z).
$$

## Implications for the search

A nondegenerate trivalent vertex can have at most one reflex face angle. Otherwise two adjacent faces would both contain the extension of their shared edge beyond its endpoint. See the [local argument in Pirozhkov’s Lemma 2.6](https://arxiv.org/pdf/2612.22739#page=5). When two faces share two disjoint edges, the same argument applies in a small neighborhood of the vertex.

A convex hull vertex cannot have a reflex face angle. The hull of a full-dimensional model has at least four vertices. Thus a model with $V$ trivalent vertices has at most $V-4$ reflex angles across all faces. Both eight-faced polyhedra attain this bound. Our Szilassi model falls short by two.

A future generator could choose four outer points and search for the rest inside or on the boundary of their tetrahedron. This restriction is conjectural. Three examples do not prove that every polyhedron with pairwise adjacent faces must have a tetrahedral hull.

**Further results for seven faces.** [Enumerating plane signs](05-four-vertices.md) gives exactly eight saddle vertices for every strict Szilassi polyhedron. Convex combinations rule out two of the six positive vertices as extreme vertices. This establishes that the hull is tetrahedral in this special case.

## Earlier observations of a tetrahedral hull

**Working conjecture.** If every pair of faces of a closed polyhedron without self-intersections and with simple planar faces shares an edge, its convex hull has exactly four extreme points. Equivalently, one can choose four vertices of the polyhedron whose tetrahedron contains all the others. We distinguish a strict version with one common edge from a broader version allowing a pair of faces to share several edges.

| Date | What the source establishes |
|---|---|
| 1977 | In [Section 2 of Lajos Szilassi’s paper](https://acta.bibl.u-szeged.hu/38895/1/tanarkepzo_1977_2.pdf#page=133), the construction starts with a tetrahedron. From [Table 3, p. 136](https://acta.bibl.u-szeged.hu/38895/1/tanarkepzo_1977_2.pdf#page=138) we verified that the final model also has a tetrahedral hull. Two of its vertices differ from the original ones. |
| 26 September 2026 | [Röst and Vígh, Theorem 1, item 6](https://arxiv.org/pdf/2609.32998#page=2) explicitly prove that vertices 1–4 span the hull of their eight-faced polyhedron. Some pairs of faces share two edges. |
| 1 November 2026 | [kaoalllex, note I-261101-20](https://github.com/kaoalllex/polyhedrons/blob/fef290d382298e132e78258941c94ca6f572dcbf/research/12-faced-polyhedron/ideas/I-261101-20-few-convex-vertices-spike-ansatz.md) compares the two eight-faced polyhedra and proposes searching for a 12-faced polyhedron with a tetrahedral or nearly tetrahedral hull. |
| 23 December 2026 | [kaoalllex, note I-261223-05](https://github.com/kaoalllex/polyhedrons/blob/92e37b346eceea2cb39296a40efa228518524ebf/research/12-faced-polyhedron/ideas/I-261223-05-infinity-next-to-the-hull.md) observes a tetrahedral hull in all examples known to the author with 8, 10, 11, 12, 16 and 24 faces. The author explicitly notes that a search with this restriction covers only this class. |

**Checking the 1977 model.** The original vertices $C,D$ have $y=\pm6$, whereas the two extreme vertices $N^*,M^*$ of the completed polyhedron have $y=\pm12{,}6$. In the notation of the paper, all 14 points satisfy the inequalities

$$
|x|\le (z+12)/2,\qquad |y|\le 21(12-z)/40.
$$

These inequalities define the tetrahedron $ABN^*M^*$. All four corners appear in the table, so this is precisely the convex hull. We inferred this from the coordinates. In [Section 4 of the paper](https://acta.bibl.u-szeged.hu/38895/1/tanarkepzo_1977_2.pdf#page=140) the author raises questions about polarity and higher-genus surfaces. On [p. 57 of his 1977 dissertation](https://doktori.bibl.u-szeged.hu/id/eprint/7779/1/1977_szilassi_lajos.pdf#page=57) he discusses multiple adjacency and proposes finding other polyhedra with pairwise adjacent faces or proving that none exist.

**Priority.** The observation about known examples was published before we formulated our conjecture. In the sources we checked, we found no explicit claim that a tetrahedral hull is necessary for the entire class. Historical priority for the general conjecture remains unresolved. In particular, we verified the bibliographic entry for [Bokowski and Schewe, “On Szilassi’s torus” (2002), pp. 231–240](https://journal-scs.symmetry.hu/content-pages/volume-13-numbers-3-4-pages-225-448-2002/) but could not check the full text.
