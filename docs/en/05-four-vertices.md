# 05. Can positive curvature be concentrated at four vertices?

**English** · [Русский](../05-four-vertices.md) · [All notes](../../README.md)

27 December 2026 · [Contents](../../README.md) · On the map [04. Convex hull](../research-map.html#4) and [08. Four vertices](../research-map.html#8) · [Enumeration code](../../cmd/szilassi/curvature_test.go)

**Exact concentration at four vertices is impossible, but we can come arbitrarily close.** For the strict Szilassi polyhedron, our finite enumeration gives exactly six positive and eight negative angular defects. Of the six positive vertices, precisely four are extreme points. Thus the convex hull is always a tetrahedron in this class.

By a strict Szilassi polyhedron we mean an embedded polyhedral torus made of seven simple planar hexagons in distinct planes. Each pair of faces intersects in exactly one shared edge. Edges have positive length, and consecutive sides of each face are noncollinear. [Gluing A](01-szilassi.md) describes all such gluings up to relabeling. We impose no symmetry or fixed tilts or coordinates. The conclusion does not extend directly to polyhedra where a pair of faces may share several edges.

## An experiment you can repeat with a slider

In [branch 08 of the map](../research-map.html#8), move the “Stretch” slider below the list of questions. The colored bar shows how the share of positive curvature at the four extreme vertices changes.

For the set $H$ of extreme vertices, define the share

$$
C=\frac{\sum_{v\in H} K_v}{\sum_{v:K_v>0}K_v},
\qquad K_v=2\pi-\sum_{f\ni v}\alpha_{fv}.
$$

The denominator is the sum of the **positive** defects. The sum of all defects on a torus is zero. The positive sum itself can vary with the shape.

Take [our model](02-find-szilassi.md) with $(a,b,c)=(2,-1,-3)$ and stretch it along $(1,1,0)$ by a factor of $t$. At $t=1$ we have the original model.

$$
T_t(x,y,z)=(x+s,y+s,z),\qquad s=(t-1)(x+y)/2.
$$

Two directions perpendicular to the stretch axis remain unchanged. For every finite $t\ge1$ the transformation is invertible. It preserves planarity, all intersections, simplicity of the faces, signs of turns and the set of extreme vertices.

| Stretch factor $t$ | Share $C$ at four vertices | Defect at 012, rad |
|---:|---:|---:|
| 1 | 84.5146 % | 1.417637 |
| 2 | 81.2902 % | 1.846755 |
| 10 | 88.3282 % | 1.363730 |
| 100 | 98.5802 % | 0.177099 |
| 1 000 | 99.8585 % | 0.017773 |

The share initially decreases. To understand its limiting behavior, it suffices to compare the values of $x+y$ at each positive vertex and its three neighbors.

| Vertex | $x+y$ | Neighbors | Their values of $x+y$ | Limit of $K_v$ |
|---|---:|---|---|---|
| 012 | 4 | 023, 016, 124 | 3, −1, 4.5 | 0 |
| 124 | 4.5 | 012, 145, 246 | 4, −4.5, −1.5 | $2\pi$ |
| 235 | 6 | 023, 135, 256 | 3, 1.5, −6 | $2\pi$ |

At the paired vertices 045, 145 and 256, all values reverse sign. A 180° rotation about the $z$ axis makes the defects within each pair equal.

At vertices 124 and 235, stretching makes the directions of the three outgoing edges converge to the same ray at each vertex. The three angles tend to zero. At 012, two edges tend to one ray and the third to the opposite ray. The angles tend to $0,\pi,\pi$. All these angles are convex. Thus $C\to1$, although $C<1$ for every finite $t$. After diameter normalization, the surface collapses to a line segment in the limit.

**Further results in [Note 13](13-curvature-gap.md).** We obtained the rate of convergence for this stretch. Imposing lower bounds on the normalized length of each edge and on the normalized volume gives a uniform gap below 100%. At the thresholds of experiment 10, [replacing the volume condition with a face area condition](14-curvature-thresholds.md) eliminates this gap. With all three constraints, [the bounds have been refined](24-curvature-bound.md). The [exact supremum](39-curvature-supremum.md) is unattained.

## Why face angles determine the signs of curvature

Three edges meet at each vertex. Their unit directions $u,v,w$ are linearly independent. Otherwise all three face planes, each determined by a pair of edges, would coincide. Denote the smaller angles between the directions by $a,b,c$.

The spherical distances satisfy the strict inequalities $a<b+c$ and $a+b+c<2\pi$. The first is the triangle inequality. The second follows by replacing the common endpoint of arcs $b,c$ by its antipode. Equality would require the directions to lie on one great circle.

- If all face angles are convex, their sum satisfies $a+b+c<2\pi$, so $K_v>0$.
- If one is reflex, the sum satisfies $(2\pi-a)+b+c>2\pi$, so $K_v<0$.
- Two reflex angles at one vertex are impossible. Both faces would contain the extension of their common edge beyond its endpoint. See also [Pirozhkov’s Lemma 2.6](https://arxiv.org/pdf/2612.22739#page=5).

Thus no defect vanishes. The sign of each defect is constant along any continuous admissible deformation. This already rules out a transition from six positive defects to four along a path starting at our model. To cover every other initial shape, we need one more step.

Let $R$ be the number of reflex angles across all faces. It equals the number of negative defects. An extreme point cannot have a reflex angle because such an angle contains two opposite rays. A full-dimensional hull has at least four extreme points. Hence $R\le14-4=10$. Exactly four positive vertices would require $R=10$.

## A finite check for all realizations

The idea of encoding the relative positions of planes by determinant signs appears in [Pirozhkov’s work](https://arxiv.org/abs/2612.22739) and in [Moki and Julio’s project on convex faces](https://github.com/Hashirama1337s/szilassi-12/tree/main/convex7). Their question concerns the number of convex faces. Our question concerns the number of positive vertices. Below we describe our own enumeration in Go, including a check for extreme points. It uses no external sign databases or SAT solvers.

### 1. Accounting for special positions

Write the planes as $F_f(x)=n_f\cdot x-d_f=0$. For a vertex triple $v=ijk$, the determinant $D_v=\det(n_i,n_j,n_k)$ is nonzero. Every quadruple of planes in gluing A contains at least one such triple. [TestDeformation](../../cmd/szilassi/geometry_test.go) verifies this property.

We may independently translate each plane parallel to itself by an arbitrarily small amount. The condition that a fourth plane pass through a vertex defines a proper hyperplane in the space of offsets, since the coefficient of its offset is $\pm D_v\ne0$. We can avoid finitely many such conditions simultaneously.

Sufficiently small translations preserve all angles and signs of turns. Edges retain positive length, and nonadjacent sides of each simple boundary remain separated by a positive distance. Every original extreme point stays extreme because some linear function has a strict maximum there over the finite set of vertices. These properties suffice for the enumeration. We do not even need global embeddedness to persist after translation.

### 2. Which signs we enumerate

For four distinct indices, $[ijkl]$ denotes the determinant of the rows $(n_f,-d_f)$ in the specified order. We enumerate the signs of the 35 determinants with increasing indices. Permuting the rows changes the sign according to the parity of the permutation.

We fix seven signs to be positive. These correspond to the five quadruples on indices 0–4 and the two additional quadruples 0125 and 0126. To see why this normalization is possible, consider the signs $b_i$ of the five quadruples omitting index $i$. Multiply row $i$ by $b_i$. All five signs now equal $\prod_i b_i$. If this common sign is negative, reflect the entire space. Then choose the signs of rows 5 and 6. All these operations preserve the shape up to reflection.

For a fixed pair $p,q$ and four other indices $a<b<c<d$, we use the Grassmann–Plücker identity

$$
[pqab][pqcd]-[pqac][pqbd]+[pqad][pqbc]=0.
$$

This follows from the identity for two-dimensional minors after taking the quotient by the span of the two common rows. With the minus sign included, the three terms cannot all have the same sign. Sorting the rows multiplies all three products by the same sign. There are $\binom72\binom54=105$ checks in total. They leave 27 240 assignments.

We allow arbitrary signs of $D_v$ for the 14 vertices. Substituting the coordinates of a triple intersection gives

$$
[ijkf]=D_v F_f(v).
$$

This determines the side of each plane on which each vertex lies. Reversing all signs of $D_v$ simultaneously reverses all sides and preserves every comparison. We fix one sign and enumerate the remaining 13. Unrealizable combinations may pass the filters. To rule out a possibility, we need only ensure that every actual model is represented.

### 3. Checking faces and counting turns

In each face, consider the nine pairs of nonadjacent sides. Two segments intersect if the endpoints of each lie on opposite sides of the line through the other. The sign relative to the plane of the neighboring face containing a segment determines the side of its line within the face. Checking all 63 pairs leaves 2 758 sign assignments.

For consecutive vertices $A,B,C,D$ of one face, the turns at $B$ and $C$ have the same sign if and only if $A,D$ lie on the same side of line $BC$. We recover all six turns up to a simultaneous reversal of signs. A simple hexagon has at least three convex angles because the vertices of its planar convex hull are convex. Hence the number of reflex angles is the size of the smaller group. When the groups have equal size, that size alone suffices.

| Sorted counts of reflex angles on the seven faces | $R$ | Sign assignments |
|---|---:|---:|
| 0, 1, 1, 1, 1, 2, 2 | 8 | 21 |
| 1, 1, 1, 2, 2, 2, 3 | 12 | 1 764 |
| 1, 1, 2, 2, 2, 2, 2 | 12 | 945 |
| 2, 2, 2, 2, 2, 2, 3 | 15 | 28 |

The bound $R\le10$ leaves the first row. In all 21 assignments, the eight reflex angles occur at eight distinct vertices. **Thus there are always six positive defects.** The count of 21 refers to sign assignments. It does not count geometric shapes.

An additional [check of notch positions](base-shapes.md) distinguishes all 21 assignments of roles to faces. The two faces with two notches adjoin opposite edges of the unique convex face.

### 4. Why the hull is a tetrahedron

Let $u_1,u_2,u_3$ be the three neighbors of vertex $v$. The vectors $u_i-v$ form a basis. For a different vertex $w$, write

$$
w-v=\sum_{i=1}^3 c_i(u_i-v).
$$

The plane through $v$ and the two neighbors other than $u_i$ determines the sign of $c_i$. If $w$ lies in this plane, then $c_i=0$. If $w$ and $u_i$ lie on opposite sides of it, then $c_i<0$. When all $c_i\le0$, we obtain the convex combination

$$
v=\frac{w+\sum_i(-c_i)u_i}{1+\sum_i(-c_i)}.
$$

Such a vertex $v$ cannot be extreme. In our model, vertex 012 has the witness $w=235$ and vertex 045 has the witness $w=256$. In particular, 012 lies inside triangle 124–023–235 on the hull boundary.

Checking all 21 assignments leaves exactly four of the six candidates. Since there must be at least four extreme points, all four are indeed extreme in every realization. For special positions, recall that all original extreme points remain extreme under the small translations of Step 1. **This establishes a tetrahedral hull in the strict seven-face case.** The question for an arbitrary number of faces remains a separate problem.

### 5. Why we exclude saddle vertices first

The criterion of Step 4 is sufficient, but its converse fails without additional assumptions. Let us check this on the [model](02-find-szilassi.md) with $(a,b,c)=(2,-1,-3)$. Denote the point labeled $ijk$ by $p_{ijk}$. The point $v=p_{023}=(0,3,0)$ is nonextreme because

$$
v=\frac{4p_{124}+p_{235}+p_{256}}{6}.
$$

Yet no vertex $w$ as in Step 4 works for it. The vectors from $v$ to its neighbors 012, 034 and 235 are $(1,0,0)$, $(-1,-1,0)$ and $(6,-3,-6)$. If all $c_i\le 0$, then $y_w=3-c_2-3c_3\ge 3$. Of the remaining 13 points, only 012 and 124 meet this condition. Their coefficients in the indicated basis are $(1,0,0)$ and $(3,0,-1/2)$. In both cases $c_1>0$.

In the [defect table](04-curvature.md), vertex 023 has negative curvature. The enumeration excludes it before the check in Step 4. For a [generalization to other gluings](../research-map.html#4.2), a narrower question is of interest. For a **nonextreme trivalent vertex with positive defect** and linearly independent edge directions, does such a $w$ always exist if every pair of faces shares an edge?

## How to verify the result

Branch 08 continues with [the gap below 100%](13-curvature-gap.md), [parameters for all strict shapes](15-curvature-domain.md) and [the search for the supremum](../research-map.html#8.5).

Run the following in PowerShell from the project root

~~~powershell
go test -count=1 -v -run 'TestFaceCycles|TestDeformation|TestCurvature' ./cmd/szilassi
~~~

[TestCurvatureSigns](../../cmd/szilassi/curvature_test.go) prints the enumeration results. The test fails if even one surviving assignment gives a different answer. In the same file, TestCurvatureReference checks the signs by directly substituting the coordinates of our model. A separate [enumeration of gluings](01-szilassi.md) verifies the classification. The result relies on the mathematical reduction and the execution of the code. The proof has yet to undergo independent external review.

In the [second implementation, written in Python](../../experiments/strict7/README.en.md), enumeration starts with all 35 triples of face labels. The program uses no Go tables or results. For each of the 21 surviving sign assignments, the [certificates](../../experiments/strict7/certificates.json) record two witnesses of nonextremality. A [separate program](../../experiments/strict7/audit.py) checks all 42 witnesses without repeating the enumeration.
