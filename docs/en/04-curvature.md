# 04. Same curvature, different Szilassi shapes

**English** · [Русский](../04-curvature.md) · [All notes](../../README.md)

27 December 2026 · [Contents](../../README.md) · On the map [07. Discrete differential geometry](../research-map.html#7)

[Open the 3D model](../../cmd/szilassi/view.html) · [Results of six evolution runs](06-evolution.md)

**Observation.** Translating one of the seven planes allows us to vary edge length ratios continuously while preserving the angular defects at all 14 vertices. This gives a test case for any future curvature equalization algorithm. Whether the energy $E=\sum_v K_v^2$ attains a minimum among strict realizations remains open. [Note 06](06-evolution.md) derives a lower bound, and [Note 10](10-evolution.md) tests the sensitivity of the search to its parameters.

## What to equalize

At a vertex $v$, add the **interior angles of the planar faces**, including reflex angles greater than $\pi$. The angular defect in radians is

$$
K_v=2\pi-\sum_{f\ni v}\alpha_{fv}.
$$

For example, at $(a,b,c)=(2,-1,-3)$ the angles meeting at vertex 012 are $90^\circ$, $115{,}377^\circ$ and $73{,}398^\circ$. The defect is approximately $81{,}225^\circ$.

The sum of all interior angles of seven simple hexagons is $7\cdot4\pi$. Hence $\sum_v K_v=14\cdot2\pi-7\cdot4\pi=0$, as expected for a torus. The mean defect is zero. For our first experiment we give every vertex equal weight and use the following measure of nonuniformity

$$
E=\sum_{v=1}^{14}K_v^2.
$$

Dividing by 14 gives the variance and preserves the same set of minimizers. Weighting by the area of a neighborhood of each vertex would give a different problem.

The idea comes from discrete curvature flows. [Chow and Luo](https://arxiv.org/abs/math/0211256) study combinatorial Ricci flow for circle packings. In [work by Gu, Luo, Sun and Wu](https://arxiv.org/abs/1309.4175), Yamabe flow with changes of triangulation leads to a constant-curvature metric. Our problem also requires realizing the metric with seven planar faces in three-dimensional space without self-intersections. We call minimizing $E$ over the plane coefficients a constrained optimization problem. The convergence theorems for these flows do not automatically apply to it.

## Two control experiments

### Varying the tilt

Along the [verified path between two models](02-find-szilassi.md), vary $a$ with $b=-1$, $c=-3$ and $z=0$ on face 0. In the 3D model, use the “Reference path” slider on the “Planes” tab. At each position, recompute the vertices from triples of planes and traverse the faces in the order of [gluing A](01-szilassi.md).

| $a$ | $E$, rad² |
|---:|---:|
| 1 | 127.657559 |
| 1.5 | 126.205741 |
| 2 | 124.835675 |

The three measurements show a decrease in energy at the selected points. Monotonicity on the entire interval requires a separate check.

At $a=2$ a 180° rotation gives seven pairs of vertices with matching defects. The values were rounded after computing the energy.

| Vertices | $K_v$, rad |
|---|---:|
| 012 and 045 | +1.417637 |
| 023 and 056 | −3.323863 |
| 034 and 016 | −4.215440 |
| 124 and 145 | +3.447911 |
| 135 and 246 | −0.784897 |
| 136 and 346 | −0.830445 |
| 235 and 256 | +4.289096 |

Six defects are positive and eight are negative. All [four extreme vertices](03-inward-corners.md) have positive defect. Vertices 012 and 045 also have positive defect. They lie on the hull boundary, in the relative interiors of its faces, and are not extreme.

### Translating the base

Fix $(a,b,c)=(2,-1,-3)$. Leave the six side planes in place and replace $z=0$ by $z=h$. In [branch 07 of the map](../research-map.html#7), the “Base height” slider is below the list of questions. The equations give

$$
\begin{aligned}
012&=(1-h/3,\ 3+h/2,\ h),\\
023&=(-h,\ 3+h/2,\ h),\\
034&=(-1+h/3,\ 2+11h/6,\ h).
\end{aligned}
$$

A 180° rotation about the $z$ axis gives the other three base vertices. On the interval $-3/2<h<3/4$, two adjacent edges have lengths

$$
\ell_{012,023}=1+2h/3,\qquad
\ell_{023,034}=\sqrt{2}\,(1-4h/3).
$$

Edge 124–145 lies on the intersection of two fixed planes, and both endpoints are also determined solely by fixed planes. Its length is 9.

| $h$ | Length of 012–023 | Length of 124–145 | $E$, rad² |
|---:|---:|---:|---:|
| −1/4 | 5/6 | 9 | 124.835675 |
| 0 | 1 | 9 | 124.835675 |
| 1/4 | 7/6 | 9 | 124.835675 |

**Why the defects are preserved.** The cross product of the normals of two planes determines the direction of their edge. Parallel translation leaves the normals fixed. As long as the edge does not collapse, the direction of traversal along it stays the same. Throughout the admissible interval, all interior angles are preserved, including the distinction between convex and reflex angles.

**Why the shapes differ.** The ratio of the lengths of 012–023 and 124–145 increases continuously. Any fixed shape has only finitely many ratios of pairs of edge lengths, even allowing relabeling. Hence the family contains infinitely many pairwise nonsimilar shapes with the same defect vector.

### Limits of the admissible translation

When can a vertex meet a fourth plane? Each of the 20 triples of side planes has a unique intersection point. Substitution gives seven distinct heights

$$
-6,\quad -21/5,\quad -15/7,\quad -2,\quad -3/2,\quad 3/4,\quad 3.
$$

The closest values on either side of zero are $-3/2$ and $3/4$. Inside this interval, the determinants of normals are constant and the determinants of quadruples of planes retain their signs. The initial position $h=0$ has been verified. By the [argument about the order of intersections](02-find-szilassi.md), all 21 pairs of faces continue to intersect exactly along their shared edge.

- At $h=-3/2$, vertices 012 and 023 coincide, as do 045 and 056.
- At $h=3/4$, vertices 023 and 034 coincide, as do 056 and 016.

Both limits are degenerate. The slider displays them as boundary positions. The energy of 14 distinct vertices is undefined there and is not computed.

## Questions for the next series

| Question on the map | How we plan to investigate it |
|---|---|
| [07.1. Is there a Szilassi polyhedron with the most uniform curvature?](../research-map.html#7.1) | Seek a lower bound for $E$ for gluing A. Check whether it is attained in the interior of the admissible region. Distinguish the best example found from a proven minimum. |
| [07.2. Does it have any special symmetry?](../research-map.html#7.2) | Allow the tilts and offsets of paired planes to vary independently. Compare the symmetries of the normal directions and of the entire model. Check candidates using the distance matrix and face cycles. |
| [07.3. Do different initial models converge to one shape?](../research-map.html#7.3) | Fix the algorithm and stopping criterion. Compare $E$, the defect vectors and all pairwise vertex distances separately after scale normalization and relabeling. Specify whether mirror images count as the same shape. |
| [07.4. Where do degeneracies and self-intersections occur?](../research-map.html#7.4) | Check the geometry at each step. For the first failure, save parameters on both sides of the boundary, identify the elements involved and distinguish contact, crossing, zero length and degeneracy of the planes. |

A related question in [branch 08](../research-map.html#8) asks whether a Szilassi polyhedron can have positive defect only at the four vertices of its convex hull. [The enumeration and a limiting example](05-four-vertices.md) show that there are always six positive vertices, while the share of the four extreme vertices can approach 100% arbitrarily closely without size constraints. At fixed diameter, positive lower bounds on edge lengths and volume give a [uniform gap from 100%](13-curvature-gap.md). Maximizing this share and minimizing $E$ are different objectives.
