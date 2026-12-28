# 49. Recognition from 126 determinant signs

**English** · [Русский](../49-eight-signs.md) · [All notes](../../README.md)

28 December 2026 · [Step 09.1](../research-map.html#9.1) · [Reproduce](../../experiments/curvature9/README.en.md) · Internal checks, awaiting external review

Use the two labelled gluings, rows and notation of [Note 48](48-eight-hull.md). Assume all 126 minors are nonzero. After a gluing automorphism, independent choices of signs for whole plane equations and possibly a spatial reflection, suppose that their signs agree with those of a verified reference realization. Then the prescribed triple intersections and filled face cycles give an embedded realization of that gluing. The converse follows from Note 48. No path to the reference realization is needed.

## Orders and intersections

Direct the line of planes $i,j$ along $u=n_i\times n_j$. Its intersection with plane $k$ is $X_k=x_0+t_k u$. All six points exist and are distinct. By column addition and $F_l(X_k)=(t_k-t_l)n_l\cdot u$ we have

$$
\operatorname{sign} F_l(X_k)=B(i,j,k,l)D(i,j,k),\qquad
\operatorname{sign}(t_k-t_l)=B(i,j,k,l)D(i,j,k)D(i,j,l).
$$

This fixes all orders on the 28 lines, including intersections unused as vertices. Two sides in a face lie either on the same line, when their overlap is determined by the order of endpoints, or on distinct lines meeting at a specified triple. Membership of that triple in both segments is again determined by the orders. Simplicity therefore transfers. Fill each simple polygon by its closed bounded region.

For faces $f,g$ only their common line can contribute to the intersection. The boundary of each face on this line is a union of closed intervals and individual points known from the orders. For the other points use parity of positive-ray crossings. In face $f$ take transverse coordinate $s=F_g(x)$ and extend the longitudinal parameter $t$ affinely. Count a side if precisely one endpoint has $s>0$ and its intersection lies to the right of the query. A side on the line contributes zero. The test only uses the signs and orders.

Indeed, shift the query and its ray slightly to $s=\varepsilon>0$. The point stays on the same side of the polygon boundary. For small enough shifts the ray misses all vertices and overlaps no edge. Its intersections approach the counted points, none coinciding with the original query. Parity stabilizes even at tangencies or with multiple collinear sides. This decides membership between consecutive marked points and at the points themselves. Intersect the two sections. Every pair of faces thus has exactly the contacts of the reference. Gluing along the prescribed edges gives a continuous injection of a compact surface, hence an embedding.

## Consistent normal directions

Orient all face cycles coherently. For a face $f$ with consecutive edges on the lines with $g,h$, respectively, the directed edges are positive multiples of $\varepsilon_1(n_f\times n_g)$ and $\varepsilon_2(n_f\times n_h)$. Endpoint orders give both signs. The cross product of these directions is a positive multiple of

$$
\varepsilon_1\varepsilon_2\det(n_f,n_g,n_h)n_f .
$$

Together with the turn sign this determines whether the chosen row normal agrees with the oriented face normal. The passage to coherent normals is therefore fixed up to simultaneous reversal, which preserves all spherical areas used in [Note 51](51-eight-identity.md).

For fixed normals first check the 56 triple signs. The other 70 conditions are strict homogeneous linear inequalities in the offsets $d_i$ since only one column varies. If feasible, a common positive scaling makes all signed minors at least 1. The feasible offsets for a fixed sign table form an open convex cone. The directed edge rays, turn types, angular defects and energy are constant there. This does not imply convexity in the normals.

[The checker](../../experiments/curvature9/combinatorics/arrangement.py) recovers the three labelled tables and the [Röst–Vígh parameter strip](52-eight-rv.md), obtaining 20 single and eight double contacts each time. In the alternate convention $(n,d)$ the last column changes sign. Negating the auxiliary row reverses exactly the 56 triple signs, equivalent to negating all eight finite rows. Normalization removes this ambiguity.
