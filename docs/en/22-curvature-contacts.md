# 22. Extra contacts between limiting faces of a Szilassi polyhedron

**English** · [Русский](../22-curvature-contacts.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.3](../research-map.html#8.3) · [Parameters](15-curvature-domain.md) · [Degeneration of 42 angles](18-curvature-angles.md) · [Verification](../../experiments/evolution/check_contacts.py)

At unit diameter we impose $\ell\ge 0{,}02$, $A_{\min}\ge 0{,}01$, $V\ge 0{,}01$. We include limits of strict realizations. We retain the original labels even when several vertices occupy a single point.

Every pair of faces has a prescribed common edge. We define an **extra contact** as the intersection of the limiting closed faces after removal of this entire edge, including its endpoints. For each pair we record the largest dimension of the remaining set. It may be empty, consist only of isolated points, contain a segment or contain a region of positive area. We check each boundary polygon separately for self-contact. For adjacent sides of the polygon only their common vertex is prescribed.

**The 52 combinations of flags from Note 18 suffice to tabulate face contacts and self-contacts.** Including vertex coincidences gives 76 patterns, as shown in Section 7. Additional comparisons are required to decide which particular vertices coincide. Below we give two limits with the same flags, one with $U=X$ and the other with $U\ne X$.

## 1. Defining a limiting face

Take the polygonal boundary formed by the six surviving edges, together with all points of its plane off the boundary for which a generic ray from the point crosses the boundary an odd number of times. Equivalently, one can use a nonzero winding number.

Since area has a positive lower bound, the area vector determines the limiting plane. Orthogonally project the original faces onto this plane. For sufficiently close configurations the projection is one-to-one on the plane of each face. At a point off the limiting polygonal boundary the winding number is constant under small movements of the vertices. For a simple polygon its absolute value is one inside and zero outside. The same holds in a neighborhood of the point in question. Every point of the limiting boundary itself is a limit of points on the edges. These two facts show that the rule gives precisely the limit of the closed faces, including protruding segments where sides overlap.

## 2. Flags and notation

We use the notation of Note 18 for combinations of flags. An initial A, B, C or D denotes projection from the corresponding extreme vertex. Other possible flags are R for $t=1$, S for $t=0$, T for $I=J$ and U for $M=L$. Lowercase i and m denote $b_I=I-L/\alpha=0$ and $b_M=M-J/\beta=0$, respectively. A `-` in place of uppercase letters means that none of those events occurs. For example, Dm means $\beta=1$, $b_M=0$ with $0<t<1$ and $b_I>0$.

In the table below each two-digit entry denotes a pair of faces. We record the **maximum** dimension in the corresponding column. If an intersection contains both a region and an isolated point, the pair appears only in the area column. In the last two columns each digit denotes a separate boundary polygon. A dash in a cell means that there are no such cases.

| Flags | Points | Segments | Area | Self-contact | Self-overlap |
|---|---|---|---|---|---|
| - | - | - | - | - | - |
| -m | 35,45 | - | - | 6 | - |
| -i | 12,26 | - | - | 3 | - |
| -im | 12,26,35,45 | - | - | 3,6 | - |
| S | 46 | 05,06,56 | - | 1 | 5 |
| SUm | 35 | 03,04,05,06,34,56 | - | 1,2,6 | 4,5 |
| Si | 12,26,46 | 05,06,56 | - | 1,3 | 5 |
| SUim | 12,26,35 | 03,04,05,06,34,56 | - | 1,2,3,6 | 4,5 |
| R | 13 | 02,03,23 | - | 4 | 2 |
| Rm | 13,35,45 | 02,03,23 | - | 4,6 | 2 |
| RTi | 26 | 01,02,03,06,16,23 | - | 3,4,5 | 1,2 |
| RTim | 26,35,45 | 01,02,03,06,16,23 | - | 3,4,5,6 | 1,2 |
| A | - | 13,15,36,45,46 | 03,05,06,35,56 | - | 1,2,4 |
| Am | - | 13,15,36,45 | 03,05,06,35,56 | 6 | 1,2,4 |
| Ai | 26 | 15,36,45,46 | 03,05,06,35,56 | 3 | 1,2,4 |
| Aim | 26 | 15,36,45 | 03,05,06,35,56 | 3,6 | 1,2,4 |
| AS | - | 13,15,36,45,46 | 03,05,06,35,56 | - | 1,2,4,5 |
| ASUm | - | 04,13,15,34,36,45 | 03,05,06,35,56 | 6 | 1,2,4,5 |
| ASi | 26 | 15,36,45,46 | 03,05,06,35,56 | 3 | 1,2,4,5 |
| ASUim | 26 | 04,15,34,36,45 | 03,05,06,35,56 | 3,6 | 1,2,4,5 |
| AR | - | 02,13,15,23,36,45,46 | 03,05,06,35,56 | - | 1,2,4 |
| ARm | - | 02,13,15,23,36,45 | 03,05,06,35,56 | 6 | 1,2,4 |
| ARTi | 26 | 01,02,15,16,23,36,45,46 | 03,05,06,35,56 | 3,5 | 1,2,4 |
| ARTim | 26 | 01,02,15,16,23,36,45 | 03,05,06,35,56 | 3,5,6 | 1,2,4 |
| B | - | 12,13,24,36,46 | 02,03,06,23,26 | - | 1,4,5 |
| Bm | 35 | 12,13,24,36 | 02,03,06,23,26 | 6 | 1,4,5 |
| Bi | - | 12,24,36,46 | 02,03,06,23,26 | 3 | 1,4,5 |
| Bim | 35 | 12,24,36 | 02,03,06,23,26 | 3,6 | 1,4,5 |
| BS | - | 05,12,13,24,36,46,56 | 02,03,06,23,26 | - | 1,4,5 |
| BSUm | 35 | 04,05,12,13,24,34,36,56 | 02,03,06,23,26 | 2,6 | 1,4,5 |
| BSi | - | 05,12,24,36,46,56 | 02,03,06,23,26 | 3 | 1,4,5 |
| BSUim | 35 | 04,05,12,24,34,36,56 | 02,03,06,23,26 | 2,3,6 | 1,4,5 |
| BR | - | 12,13,24,36,46 | 02,03,06,23,26 | - | 1,2,4,5 |
| BRm | 35 | 12,13,24,36 | 02,03,06,23,26 | 6 | 1,2,4,5 |
| BRTi | - | 01,12,16,24,36,46 | 02,03,06,23,26 | 3 | 1,2,4,5 |
| BRTim | 35 | 01,12,16,24,36 | 02,03,06,23,26 | 3,6 | 1,2,4,5 |
| C | - | 34,36 | 01,04,06,14,16,46 | - | 2,3,5 |
| Cm | 45 | 34 | 01,04,06,14,16,46 | 6 | 2,3,5 |
| Ci | 12,26 | 34,36 | 01,04,06,14,16,46 | - | 2,3,5 |
| Cim | 12,26,45 | 34 | 01,04,06,14,16,46 | 6 | 2,3,5 |
| CS | - | 05,34,36,56 | 01,04,06,14,16,46 | 1 | 2,3,5 |
| CSUm | - | 03,05,34,56 | 01,04,06,14,16,46 | 1,6 | 2,3,4,5 |
| CSi | 12,26 | 05,34,36,56 | 01,04,06,14,16,46 | 1 | 2,3,5 |
| CSUim | 12,26 | 03,05,34,56 | 01,04,06,14,16,46 | 1,6 | 2,3,4,5 |
| D | - | 16,36 | 01,03,04,13,14,34 | - | 2,5,6 |
| Dm | 35,45 | 16,36 | 01,03,04,13,14,34 | - | 2,5,6 |
| Di | 12 | 16 | 01,03,04,13,14,34 | 3 | 2,5,6 |
| Dim | 12,35,45 | 16 | 01,03,04,13,14,34 | 3 | 2,5,6 |
| DR | - | 02,16,23,36 | 01,03,04,13,14,34 | 4 | 2,5,6 |
| DRm | 35,45 | 02,16,23,36 | 01,03,04,13,14,34 | 4 | 2,5,6 |
| DRTi | - | 02,06,16,23 | 01,03,04,13,14,34 | 3,4 | 1,2,5,6 |
| DRTim | 35,45 | 02,06,16,23 | 01,03,04,13,14,34 | 3,4 | 1,2,5,6 |

For example, with i alone, $X$ touches the interior of $CR$. The pairs 12 and 26 acquire isolated points outside the common edges, and the boundary of face 3 touches itself. All face angles remain nondegenerate. With Dm, planes 0, 1, 3 and 4 coincide, and all six pairs of these faces overlap in positive area. The point $Y$ coincides with $S$. There are no other coincidences for Dm. In particular, $T=Y$ would collapse edge $TS$. A single physical point $S=Y$ gives contacts for both pairs 35 and 45.

The face-pair columns distinguish 48 out of 52 rows. The matching rows are A and AS, Ai and ASi, B and BR, Bm and BRm. Adding self-contacts makes all 52 rows distinct. The comparison uses a fixed labeling.

## 3. Why finitely many checks suffice

### 3.1. Auxiliary planes

First work in the homogeneous coordinates $(x:y:\psi:\phi)$ of Note 18. The seven planes are pairwise distinct. An extra incidence occurs when a vertex belongs to a plane absent from its label. The full list is the union of the applicable rows of the following table. The entry $X2$ means $X\in F_2$.

| Condition | Extra incidences in the auxiliary tetrahedron |
|---|---|
| i | $X2$ |
| m | $Y5$ |
| R | $C0,P3,U2$ |
| S | $D0,Q6,T5$ |
| T | $P6,S1,X0$ |
| U | $Q3,R4,Y0$ |

We verify that no other equalities occur. Write $g_0=g(0)$ and $g_1=g(1)$. Recall the inequalities

$$
M\ge J/\beta\ge1/g_1\ge L,\qquad
I\ge L/\alpha\ge1/g_0\ge J.
$$

Strict monotonicity of $\phi/g$ for $t<1$ implies that $L g_0=\alpha$ holds precisely when $t=1$, since $p>0$. Symmetrically, $Jg_1=\beta$ holds precisely when $t=0$, since $h<1$. In particular, $I g_0=1$ is equivalent to T and $M g_1=1$ is equivalent to U. This checks $P,Q$. At $R$ we have $I g(p)\ge\phi(p)/\alpha>\psi(p)$, so an extra plane is possible only when $p=1$, that is, U. The argument for $S$ is symmetric.

At $X$ we obtain $y_X=0$ precisely under i. On its line $Lx+My=\alpha$ we have $x+y\le\alpha/L\le g_0$. Equality with $g_0$ requires $t=1$ and $y=0$, since then $M>L$. This is exactly T. Reflection gives the row for $Y$. At $T$ we have $y_T>0$ and $Lx_T+My_T>\alpha$, while $x_T=0$ holds precisely under S. Under flag T the point $T$ is free in the interior of $PS$, so $x_T>0$ and flag S is absent. For $U$ we obtain symmetric statements. For $E$ we have $x_E=\beta/I$, $Lx_E\le\alpha\beta<1$, $x_E\le\beta g_0\le g_1$. Equality with $g_1$ would require both $I g_0=1$ and $t=0$, which is impossible. Symmetry applies to $G$. The values at $A,B,C,D$ can be read from the columns of the matrix in Note 18.

In this tetrahedron the only possible coincidences between distinct vertices are $P=X$ under T and $Q=Y$ under U. Indeed, for two points to coincide, each must lie on all planes in both labels. Checking the table leaves these two pairs. The equalities themselves follow from the coordinates. In particular, adjacent vertices are distinct.

### 3.2. Ordering the intersections along the common line of two faces

For a fixed set of flags we may continuously vary the auxiliary parameters within their intervals. The points $U$ under U and $T$ under T stay on open segments with arbitrary division ratios between 0 and 1. We temporarily drop the size constraints for this comparison. Interpolating the free parameters $\alpha,\beta,t,p,h,b_I,b_M$ and the division ratio while preserving the prescribed equalities gives a suitable path. All formulas in Section 3 of Note 15 are continuous once this ratio is specified. The preceding table remains valid along the entire path. Hence evaluating a face equation at a vertex gives a constant sign whenever the evaluation is not identically zero.

It follows that whether the determinant of any four planes vanishes also stays fixed. Their labels contain a vertex triple by Note 15. If its rank is 2, the determinant already vanishes. At rank 3 it vanishes precisely when there is an extra incidence with the fourth plane. Note 18 determines the ranks of the vertex triples.

On the common line of two planes $F_i,F_j$ consider all intersections of the line with the two boundary polygons. An edge can have no intersection, meet the line at an endpoint, cross it transversely at an interior point or lie on it entirely. The endpoint signs determine which case occurs. For a whole segment we take both endpoints. The resulting finite list of points moves continuously. Orient the line from the first endpoint of the prescribed common edge to the second.

* Coincidences of two vertices were listed above.
* An interior transverse crossing on a side supported by a third plane $F_k$ coincides with a marked vertex on the line precisely when the vertex belongs to $F_k$. Indeed, the three planes here have a unique common point.
* Two transverse crossings with the same third plane coincide automatically. For different third planes $F_k,F_l$ they coincide if and only if the determinant of rows $i,j,k,l$ vanishes, since both triples are independent and both points are finite.

Thus the order, including coincidences, is constant. On each open interval between marked points we know whether a polygon side covers it. Otherwise we use the winding number to test membership in the face. It remains constant as an intermediate point moves continuously off the boundary. The same rule applies at marked points, always including the boundary itself. This determines the entire section of each face by the line up to a monotone change of coordinate, including the distinction between an isolated point and a segment.

We can use the same list to check a boundary polygon for self-contacts. For each side, take its line $F_i\cap F_j$ and determine where the other sides of polygon $i$ meet the side in question. Hence in the absence of projection the maximum dimensions of all contacts remain constant as long as the flags stay fixed.

## 4. The effect of projection

If one of the factors $\lambda,\mu,1-u,v$ vanishes, retain the corresponding vertex $Z$ separately and project the other points from $Z$ onto the opposite face of the convex hull, as in Note 18. A subsequent nonsingular diagonal transformation on the base preserves contact types. Consider the four faces away from $Z$ and the three faces through $Z$.

Each of the first four faces projects one-to-one together with its boundary because its plane in the auxiliary tetrahedron does not contain $Z$. In particular, its self-contacts are preserved. Each face through $Z$ contains in the limit the triangle formed by $Z$ and its two neighbors on the boundary, and the projections of the remaining sides cover a segment on a line in the base. The ordering in the projection table of Note 18 gives a one-dimensional self-overlap of sides. For different faces through $Z$ the supporting lines in the base are distinct because the tetrahedron of neighbors has positive volume. Two such faces have only the prescribed common edge.

Crucially, in the base each face through $Z$ covers the **entire** trace of its plane in the base triangle.

* For A, on faces 1, 2 and 4 the traces are $BW(u)$, $CD$ and $BW(v)$, respectively. The chains include the endpoints of these segments. In particular, $P=W(u)$ and $E=W(v)$.
* For C, on faces 2 and 5 the traces are $AD$ and $BD$. For face 3 we obtain in the plane $ABD$ the segment $RG$ with equation $Lx+My=1$, where $x,y\ge0$.
* Cases B and D follow by the permutation $(1\ 4)(2\ 5)(3\ 6)$.

Therefore, for a face $i$ through $Z$ and a face $j$ away from $Z$, the full intersection equals the projection of the section of the **second** face by the plane $F_i$. To obtain the extra contact, subtract the projection of the prescribed common edge. Indeed, a projection line lies in $F_i$ if any one of its points other than $Z$ lies in $F_i$. Section 3 determines the dimension of the contact outside the prescribed edge.

### 4.1. Four coplanar faces in case A

In the base $BCD$ away from $B$ we work in the coordinates $(z,y)$ of Section 3 of Note 15. Lines remain lines. The point $B$ is at infinity in this chart. Here $z(C)<0$, $z(D)>1$.

Faces 0, 3 and 5 share a region of positive area. Indeed, their boundaries on $y=0$ contain $PR$, $CR$ and $CD$, respectively. Along an interior portion of $PR$ all three faces occupy the same side $y>0$. We may choose $z>0$ sufficiently close to zero. On face 3 the segment on $y=0$ extends to $R$ without doubling back, since $p>0$, and on face 5 there is no second contact with this axis inside $PR$. Similarly, faces 5 and 6 share a region along the interior of $ED$ for $1<z<z(D)$. For faces 0 and 6 with $h>0$ take sufficiently small $z>0$. The section in face 0 runs from $y=0$ to side $TS$ and in face 6 from side $XY$ to $TS$. Here $y_X<y_T$ by the ordering on face 1 from Note 18, so the intersection has positive length over an entire interval of $z$ values. When $h=0$, side $TS$ lies on $z=0$, with $y_X<y_T<y_S$, so $XT$ does not cover the open segment $TS$. Both faces occupy the side $z>0$ along the open portion of $TS$.

Pair 36 has no common area. A shared region would have to lie in $0\le z\le1$ because every vertex of face 3 has $z\le1$ and every vertex of face 6 has $z\ge0$. Within this range the section of face 3 is bounded on one side by $XY$ and on the other by the polygonal chain $CRU$. The latter lies no higher than $XY$ in the $y$ coordinate. It suffices to check the endpoints of each linear piece, using $y_R=0$ and $y_U<y_Y$. Similarly, the boundary $TSD$ of face 6 lies no lower than $XY$. At the endpoints we use $y_T>y_X$, and at $S$ we have $y_S=\psi(h)/J\ge y_{XY}(h)$ by $Ix+Jy=\psi$ and $x\ge0$ on $XY$. However, at $z=0$ the segments $XG$ and $XT$ start at the same point and run in the same direction. Thus there is a segment of positive length outside $XY$.

### 4.2. Four coplanar faces in case C

In the base $ABD$ we use coordinates $(x,y)$. Along the axis $x=0$ the points occur in the order $D,G,Q,S,B$, allowing $G=Q$. Indeed, $y_G=1/M\le g_1=y_Q<g(h)=y_S$, since $\alpha=1$, $\beta<1$ and $t<1$. For all four faces 0, 1, 4 and 6 the open segment $QS$ belongs to the boundary. These are parts of the sides $QS$, $GB$, $QB$ and $SD$, respectively. No other side meets this open segment. Indeed, $X$ satisfies $x_X>0$, a possible point $Y$ on the axis coincides with $G$, and if $T$ is on the axis then $y_T=1>y_S$. Along this segment all four faces occupy the same side $x>0$. Hence even their fourfold intersection contains a region of positive area.

Cases B and D follow from A and C by the same permutation of faces.

## 5. Why vertex coincidences require extra comparisons

We give the complete list up to symmetry. The conditional equalities below are checked in addition to the stated consequences of the letter flags. We also include transitive consequences.

* Without projection the only possibilities are $P=X$ under T and $Q=Y$ under U.
* In case A we have $P=X$ under i, $E=U$ under R, and $E=R$ and $Q=Y$ under U. In addition, $G=T$ precisely when $y_T=\alpha/M$.
* In case C we have $X=R$ under i, $Y=G$ under m and $G=Q$ under U. In addition, $U=X$ precisely when $I x_U+J y_U=1$.

To check case A, group the vertices by $z$. At $z=0$ we have $y_P=0\le y_X<\min(y_T,y_G)$, and when $h=0$ we also have $S$ with $y_S=g_0>\max(y_T,y_G)$. At $z=1$ we have $y_E=0\le y_U<y_Y\le y_Q$, and when $p=1$ we also have $R$ with $y_R=0$. The equalities follow from the coordinate table in Note 15 and $MI>LJ$. For instance, $y_Y\le\beta/J\le g_1$, with equality to $g_1$ requiring U. For $0<z<1$, the points $R,S$ cannot coincide since they have different $y$ coordinates. In case C the axis $y=0$ contains $D,E,R,P,A$ in strict order, while on $x=0$ the order from Section 4.2 applies. The point $T$ satisfies $x+y=1$ and lies off the segment $RG$ because $L,M>1$. Along $RG$ the points $R,X,Y,G$ occur in this order, with possible equalities at the ends. The point $U$ is interior to $RG$ and distinct from $Y$ by the length threshold. Only the equality $U=X$ remains to be checked.

As an example take a regular tetrahedron and the base parameters from Section 5 of Note 15, with $\alpha=1$. For $b_I=2$ all vertices are distinct. If we change only $b_I$ to $8/35$, then $U=X$. The squared normalized sizes in the second case are $1/1089$, $7396/6615675$, $2401/3484800$. Another example arises in case A with $p=1/12$, $b_I=1/45$, $b_M=1/3$. Then $G=T$ and the squared sizes are $1/1296$, $2788371507/750510342400$, $1/648$. In both cases the thresholds hold with positive slack. Replacing the zero diagonal factor by a small positive one as in Note 18 gives strict approximations.

## 6. An exact procedure for a given limit

The program takes rational vertex coordinates with the labels of scheme A. It assumes the admissibility of the limit has been checked separately. For each pair of faces the function `Limit.contact_cells(i,j)` returns points and relative interiors of segments or trapezoids. The coordinates in the output are the vertices of the closures of these pieces. A trapezoid may have one base of length zero, making it a triangle. The union of the pieces is exactly the contact outside the prescribed edge. The test for membership in the prescribed edge includes its endpoints.

For distinct planes the common line contains the prescribed edge. Parameterize it so that the edge corresponds to $[0,1]$. Subdivide the line at all its intersections with the boundary polygons, including the endpoints of collinear segments and the numbers 0 and 1. On each open interval membership in both faces and in the excluded edge is constant. Test each subdivision point separately. The exterior unbounded intervals can be ignored because the faces are bounded.

In the coplanar case drop one coordinate, choosing a one-to-one projection onto a coordinate plane. Draw vertical lines through all endpoints and all intersections of sides of the two boundary polygons. In the open strip between consecutive verticals the graphs of the sides are linear and their order is fixed. Membership is constant between graphs and on each graph, so we test it at the midpoint of the corresponding interval. On each separating vertical line repeat the one-dimensional check. Since the prescribed edge belongs to both boundary polygons, its endpoints and all points where the ordering changes have already been included.

To reproduce the results, run `python -B -m experiments.evolution.check_contacts`. The command goes through all 52 representatives from Note 18. The three groups in the first results column are separated by slashes and correspond to maximum dimensions 0, 1 and 2, respectively. The second results column describes self-contacts, and the last gives coincident vertices for the representative in question. Section 5 establishes the need for the final two extra comparisons.

## 7. Counting distinct contact patterns

Fix the canonical labels. If we record only the maximum dimension of contact outside the prescribed edge for each pair of faces, the table in Section 2 yields 48 distinct patterns. Add the maximum dimension of self-contact for each boundary polygon. Now all 52 rows of the table are distinguishable. Finally, also record the list of all pairs of coincident vertices. **This gives exactly 76 distinct patterns.** This count applies to the three observations just listed. It excludes the number of components of the intersection and their locations within the faces.

For the upper bound we use Section 5. Without projection the row already determines all coincidences. In case A the sole additional question is whether $G,T$ coincide. This cannot happen under S, since $y_T=1$ and $y_G=\alpha/M\le\alpha\beta<1$. Thus eight possible rows remain. In case C the only remaining question is whether $U,X$ coincide. Under i this is impossible, since $X=R$ and edge $RU$ has nonzero length. Four rows remain. Including the symmetric cases B and D, there are at most $2(8+4)=24$ additional possibilities.

None of the 52 base examples from Note 18 has an additional equality. To realize the other possibilities, change the parameters in the indicated rows to the values below. The fraction $s_0$ denotes $x_T/g_0$ under T and $y_U/g_1$ under U, as in Section 4 of Note 18. It is unnecessary in the other cases.

| Row | $p$ | $b_I$ | $b_M$ | $s_0$ |
|---|---:|---:|---:|---:|
| A | $1/10$ | $2/285$ | $1/4$ | — |
| Am | $1/10$ | $1/30$ | 0 | — |
| Ai | $2/19$ | 0 | $1/4$ | — |
| Aim | $1/8$ | 0 | 0 | — |
| AR | $1/2$ | $1/3$ | 2 | — |
| ARm | $1/2$ | 1 | 0 | — |
| ARTi | $1/2$ | 0 | 2 | $5/6$ |
| ARTim | $1/2$ | 0 | 0 | $3/4$ |
| C | $1/2$ | $8/35$ | 2 | — |
| Cm | $1/2$ | $3/7$ | 0 | — |
| CS | $1/2$ | 1 | 2 | — |
| CSUm | 1 | 1 | 0 | $1/2$ |

The first eight rows realize $G=T$ and the last four realize $U=X$. The permutation $(1\ 4)(2\ 5)(3\ 6)$ takes them to the remaining twelve examples with $E=U$ and $T=Y$, respectively. Its action on the parameters is given by

$$
(\alpha,\beta,t,p,h,\lambda,\mu,b_I,b_M)
\mapsto (\beta,\alpha,1-t,1-h,1-p,\mu,\lambda,b_M,b_I).
$$

To approximate the limits by strict shapes, use the paths of Note 18 with the modified positive constants from the table. In case T multiply the function $b_I(\tau)$ defined there by $(1-s_0)/s_0$. In case U modify $b_M(\tau)$ in the same way. The ratio of the linear terms in the formula for the division point then gives $1/(1+(1-s_0)/s_0)=s_0$. The minimum squared normalized sizes over the 24 new limits are

$$
\min \ell^2=1/1089,\qquad
\min A_{\min}^2=32761/32670000,\qquad
\min V^2=1/1800.
$$

Thus all three thresholds hold with positive slack in the limit. By continuity, each path consists of admissible strict shapes sufficiently close to the limit.

Run the [extra coincidence check](../../experiments/evolution/check_coincidences.py) with `python -B -m experiments.evolution.check_coincidences`. The script checks that the 48, 52 and 76 patterns are distinguishable, verifies the vertex equalities and positive slacks on the rational limiting models, and tests two strict approximations for each of the 24 additional models.

The exclusions in [Note 15](15-curvature-domain.md) and [Note 23](23-curvature-exclusion.md) leave at most 24 of the 76 patterns for maximizing sequences. These comprise 12 rows without projection, 8 rows for the pure corner cases C and D and another 4 variants with an extra coincidence in those rows. It remains to determine which of them can actually support an optimum.
