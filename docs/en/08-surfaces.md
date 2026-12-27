# 08. How to verify a surface and how far its notches can open

**English** · [Русский](../08-surfaces.md) · [All notes](../../README.md)

27 December 2026 · [Contents](../../README.md) · On the map [05. Notches and folds](../research-map.html#5) and [06. New polyhedra](../research-map.html#6)

**Result.** A single program verified the tetrahedron, our Szilassi model and two eight-faced polyhedra of genus 3. The two eight-faced polyhedra have equal numbers of vertices, edges, faces and notches. However, the pairs of faces sharing two edges form different cycles. No relabeling can transform one gluing into the other.

We also found the exact bound on the opening of the narrowest notch **among nonsingular affine images of each of the three specific models**. For Mizhaev’s polyhedron, an optimal shape in this class exists. For the other two examples, we can approach the bound arbitrarily closely. Moving the planes independently may give different results.

| Model | $V/E/F$ | Genus | Notches | Inward folds | Saddle vertices | Minimum opening | Affine bound |
|---|---|---:|---:|---:|---:|---:|---:|
| [Tetrahedron](../../experiments/surfaces/models/tetrahedron.json) | 4/6/4 | 0 | 0 | 0 | 0 | — | — |
| [Szilassi](../../experiments/surfaces/models/szilassi.json) | 14/21/7 | 1 | 8 | 5 | 8 | 29.897161° | 90°, unattained |
| [Mizhaev V2](../../experiments/surfaces/models/mizhaev.json) | 24/36/8 | 3 | 20 | 14 | 20 | 9.399730° | ≈ 14.998293°, attained |
| [Röst–Vígh](../../experiments/surfaces/models/rost-vigh.json) | 24/36/8 | 3 | 20 | 16 | 20 | 19.286325° | ≈ 40.686537°, unattained |

Coordinates and boundary orders come from [gluing A at $(2,-1,-3)$](../../cmd/szilassi/flow.js), [Mizhaev’s Tables 1–2](https://arxiv.org/pdf/2609.17700v1#page=2) and [Tables 1–2 of Röst and Vígh](https://arxiv.org/pdf/2609.32998v1#page=2). The tetrahedron consists of the origin and the three unit coordinate vectors. We derived the affine bounds below in this calculation. We have not investigated their historical priority.

## Reproducing the results

Run the commands from the project root. We tested them with Python 3.12 and the standard library. The `-B` flag prevents bytecode caching.

~~~sh
python -B -m experiments.surfaces.verify
python -B -m experiments.surfaces.verify --mode strict experiments/surfaces/models/szilassi.json
python -B -m experiments.surfaces.verify --json experiments/surfaces/models/rost-vigh.json
python -B -m experiments.surfaces.verify --certificates
python -B -m experiments.surfaces.widen
python -B -m unittest -v experiments.surfaces.test_verify
~~~

The [verifier](../../experiments/surfaces/verify.py) accepts JSON with two required dictionaries. In `vertices` each vertex label maps to three integers or strings representing integers and fractions such as `-9/10`. In `faces` each face label maps to a list of vertex labels in boundary order, without repeating the first at the end. Labels are always strings, and leading zeros matter. The verifier orients the boundaries consistently.

| Mode | Allowed contacts |
|---|---|
| `surface` | Shared edges and vertices. Disjoint pairs are allowed. |
| `broad` (default) | Additionally, each pair must share at least one edge. |
| `strict` | Each pair shares exactly one edge and has no other contacts. |

All modes require a connected, closed, orientable surface with simple planar faces without holes, distinct face planes, distinct vertices, no collinear consecutive sides and vertex valence at least three. Distinct parallel planes are allowed.

The full `--json` output contains one object per model with all vertices, outward-oriented boundaries and results. The [reference tables](../../experiments/surfaces/certificates.json) store three fields that can be attached to the input model for a repeat check. The `--certificates` command outputs them again.

- `planes` stores the primitive integer coefficients $A,B,C,D$ of the plane $Ax+By+Cz=D$ with an outward normal.
- `incidence` lists all faces containing each vertex in the order of the input dictionary.
- `contacts` lists, for each pair of faces, the shared segments by their endpoints and, separately, any common vertices outside these segments. Two empty lists mean there is no intersection.

## What we verified exactly

**Faces.** Convert all coordinates to a common integer grid. Check the plane equation at every boundary point. Drop a coordinate whose corresponding normal component is nonzero. This gives a one-to-one projection of the plane. In that projection, test every pair of nonadjacent sides as closed segments, including contacts. Reject zero turns.

**Gluing.** Each undirected edge must belong to two faces. To check a vertex neighborhood, form a separate graph by connecting the two neighbors of the vertex on each incident face. This graph must be a single cycle. Two cycles would represent two neighborhoods joined at a point. Traversing the face adjacency graph checks both connectivity and whether shared edges can be given opposite traversal directions consistently. Once embeddedness is verified, the sign of the oriented volume determines which side is outside. We compute volume by summing signed determinants over fans of oriented triangles and dividing by 6. Recover the genus from $2-2g=V-E+F$.

**Embeddedness.** For two nonparallel planes it suffices to check their common line. On each face choose coordinates $(t,s)$, where $t$ is any coordinate varying along this line and $s$ is the left-hand side of the other plane’s equation minus its right-hand side. On the face plane these two linear parts are independent. The line in question is $s=0$.

1. For each side with endpoints $(a,u),(b,v)$ at which the condition $s>0$ has different truth values, record the intersection $t=(av-bu)/(v-u)$.
2. Sort the values with multiplicities and pair the first with the second, the third with the fourth and so on to form segments. This is the parity rule with one endpoint open in $s$. Away from the boundary itself, membership agrees with the limit as $s\to0^+$.
3. Add all vertices with $s=0$ as singleton intervals and all sides lying on the line. This also accounts for tangencies from the side $s<0$. Merge touching intervals.
4. Intersect the two resulting lists of closed intervals and compare with the union of the declared shared edges and vertices. Both endpoints and interior portions must match. All these operations use rational arithmetic.

The [tests](../../experiments/surfaces/test_verify.py) cover faces intersecting away from a shared vertex, coincident planes, a self-crossing boundary, an open surface, two components, a pinched vertex, a triangulation of the projective plane and incorrect certificates. A quadrilateral bipyramid tests the distinction between modes. It is embedded, but 16 pairs of faces share no edge.

## How the reference models differ

Every vertex in all four models is trivalent. In the order of the first table, the computed volumes are $1/6$, $1124/15$, $4455360$ and $351105133/18170460$. The last number agrees with [Theorem 1 of Röst and Vígh](https://arxiv.org/pdf/2609.32998v1#page=2). In both eight-faced models, 20 pairs of faces share one edge and 8 pairs share two. Every face is a nonagon. Keeping only the adjacencies with two shared edges gives the following cycles.

- Mizhaev has one cycle $F1,F4,F8,F6,F2,F3,F7,F5$.
- Röst–Vígh has two cycles $A1,B2,A3,B4$ and $A2,B1,A4,B3$.

Each cycle closes at its first face. The component lengths differ and are invariant under any relabeling of the gluing.

The exact signs of turns and scalar triple products from [Note 03](03-inward-corners.md) determine whether a face angle is reflex and which way an edge folds. At a trivalent vertex, the three rays to its neighbors are linearly independent, since otherwise two faces would lie in the same plane. The three smaller angles between the rays form the sides of a nondegenerate spherical triangle with perimeter less than $2\pi$. This follows from the strict triangle inequality for two rays and the antipode of the third. Replacing at least one angle by the arc completing it to $2\pi$ makes the sum greater than $2\pi$ by the strict triangle inequality for the original three rays. Thus in these models the presence of a notch determines the sign of the defect exactly.

**Numerical data.** The angles in degrees and defects in radians are rounded. The check of the total defect $2\pi(2-2g)$ uses a tolerance of $10^{-10}$ rad. If higher-valence vertices are present, the list of saddle vertices is computed numerically using the condition $K<-10^{-10}$ rad, and the `saddleSignsExact` field is `false`. Rounding does not affect the checks of embeddedness, orientation or genus.

## Widening the narrowest notch

At each reflex angle, consider the two vectors $u,v$ from the vertex to its neighbors on the face. The smaller angle between them is the notch opening. Any transformation $p\mapsto Lp+b$ with an invertible matrix $L$ preserves all intersections and the reflex or convex character of each angle. We want to maximize the minimum opening over all notches simultaneously. The translation $b$ has no effect on angles.

### Initial grid check

The [experiment](../../experiments/surfaces/widen.py) enumerates 3433 triples of integer diagonal scale factors from 1 through 16 with greatest common divisor 1. The columns limit the ratio of the largest factor to the smallest. For each bound we give the best factors and the minimum opening.

| Model | Up to 2 | Up to 4 | Up to 16 |
|---|---|---|---|
| Szilassi | $(9,5,10)$ · 48.716627° | $(7,4,16)$ · 65.604000° | $(1,1,16)$ · 83.464772° |
| Mizhaev | $(2,2,1)$ · 13.044883° | $(4,4,1)$ · 14.673053° | $(6,6,1)$ · 14.991627° |
| Röst–Vígh | $(2,1,1)$ · 34.221032° | $(4,1,2)$ · 38.973101° | $(8,1,4)$ · 40.399457° |

To compare angles we use the strictly decreasing function $\cos\theta\,|\cos\theta|$. It is rational for rational vectors. We break ties by choosing the smaller ratio of factors, then the lexicographically first triple. Every winning model undergoes a full surface check again.

### Why we can include nondiagonal transformations

Set $G=L^\mathsf{T}L$. This can be any symmetric positive definite matrix. For $0<\alpha\le90^\circ$, requiring an opening of at least $\alpha$ for the pair $u,v$ is equivalent to

$$
u^\mathsf{T}Gv\ \le\ \cos\alpha\,\sqrt{(u^\mathsf{T}Gu)(v^\mathsf{T}Gv)}.
$$

The right-hand side is concave in $G$ because the geometric mean of two positive quantities is concave and $\cos\alpha\ge0$. Thus the feasible matrices form a convex set. If an orthogonal matrix $R$ permutes the pairs of notch rays, feasibility of $G$ implies feasibility of $R^\mathsf{T}GR$. Averaging over a finite group of such symmetries preserves positive definiteness and all constraints. It suffices to check that the pairs of rays are permuted, since their lengths may be independently rescaled by positive factors. This is precisely what the program checks.

For an upper bound below $90^\circ$, it suffices to rule out all larger values up to and including $90^\circ$. If all notches could be opened beyond $90^\circ$, the constraints for $90^\circ$ would also hold.

### Szilassi at $(2,-1,-3)$

Let $A=|Le_x|^2$, $B=Le_x\cdot Le_y$ and $C=|Le_y|^2$. We may take the rays of notch 016 to be $(0,1,0)$ and $(2,11,-6)$, and those of 023 to be $(2,-1,-2)$ and $(1,0,0)$. At 034 and 056 respectively, the first two coordinates change sign. The sums of the dot products of the transformed rays for these two pairs of notches are $2(2B+11C)$ and $2(2A-B)$. If all four openings are at least $90^\circ$, both sums are nonpositive. This requires $2A\le B\le-11C/2$, which is impossible.

Stretch the $z$ axis by a factor of $t\ge1$. At each of the six acute notches exactly one of the two rays has a nonzero $z$ coordinate. The dot product is positive and constant while the product of the lengths tends to infinity. The other two notches are obtuse, and the product of their $z$ coordinates is negative. They remain obtuse. Hence the minimum approaches $90^\circ$ from below. After diameter normalization the model collapses to a segment in the limit.

### Mizhaev V2

The ray symmetry $(x,y,z)\mapsto(y,-x,-z)$ has order four. After averaging and scaling, $G=\operatorname{diag}(s,s,1)$ with $s>0$. Of the five orbits of notches, three have negative dot products for all $s>0$. For the other two orbits, represented by vertex 2 on $F1$ and vertex 9 on $F3$, the squared cosines are

$$
f(s)=\frac{(110s+315)^2}{(130s+441)(100s+225)},\qquad
h(s)=\frac{(40s+63)^2}{(170s+441)(10s+9)}.
$$

The cosines are positive. We minimize $\max(f,h)$. After cancellation of positive factors, the signs of the derivatives are given by $-121500s-1275750$ and $23400s-56700$ respectively. At $s=35$ we have $f>h$, whereas at $s=36$ we have $f<h$. There is a unique point of equality $s_*$ in this interval, approximately $35{,}71340142$. To its left $f(s)>f(s_*)$, and to its right $h(s)>h(s_*)$. This gives the global maximum in this affine class

$$
\arccos\sqrt{f(s_*)}\ \approx\ 14{,}99829336^\circ.
$$

The nonsingular matrix $L=\operatorname{diag}(\sqrt{s_*},\sqrt{s_*},1)$ attains it. The program brackets the root between rational numbers a distance $2^{-60}$ apart.

### Röst–Vígh

Rotations by $180^\circ$ about the coordinate axes permute the pairs of rays. The averaged metric has the form $G=\operatorname{diag}(X,Y,Z)$ with positive diagonal entries. For comparison, take the degenerate matrix $G_0=\operatorname{diag}(391/100,0,1)$. No notch ray lies on the $y$ axis, so each ray has nonzero limiting length. For all 20 pairs of rays the program verifies exactly that

$$
\max\bigl(\cos\theta\,|\cos\theta|\bigr)=23/40
$$

in the metric $G_0$. Equality holds in particular at vertex 20 on $B1$ with the pair $(0,1,1),(-10,19,23)$ and at vertex 13 on $A1$ with the pair $(10,11,-7),(30,11,23)$.

Let us prove that this minimum is impossible for $Y>0$. For one of these pairs, set $U=u^\mathsf{T}Gu$, $V=v^\mathsf{T}Gv$ and $D=u^\mathsf{T}Gv$. Subscript 0 denotes evaluation in $G_0$. If $\theta\ge\arccos\sqrt{23/40}$, equality in the limiting metric and the arithmetic–geometric mean inequality give

$$
D\le D_0\sqrt{\frac{U}{U_0}\frac{V}{V_0}}
 \le \frac{D_0}{2}\left(\frac{U}{U_0}+\frac{V}{V_0}\right).
$$

For the first pair $(D_0,U_0,V_0)=(23,1,920)$, and for the second $(1012,440,4048)$. Substitution into the last inequality gives

$$
100X\ge239Y+391Z,\qquad
2900X\le1331Y+11339Z.
$$

Multiplying the first inequality by 29 and combining it with the second gives $5600Y\le0$, a contradiction. On the other hand, with $G=\operatorname{diag}(391/100,\varepsilon,1)$ and $\varepsilon\to0^+$, all 20 angles tend continuously to their limiting values. Each such matrix with $\varepsilon>0$ is realized by an invertible diagonal transformation. The supremum is $\arccos\sqrt{23/40}\approx40{,}68653672^\circ$ and is not attained.

How much these bounds can be improved by preserving only the gluing and varying the planes outside the affine class remains open.
