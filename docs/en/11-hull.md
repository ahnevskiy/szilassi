# 11. Distinguishing four extreme points from six positive vertices

**English** · [Русский](../11-hull.md) · [All notes](../../README.md)

27 December 2026 · [Verification program](../../experiments/hull/check.py) · [Certificates](../../experiments/hull/results.json) · [Additional models](../../experiments/controls/README.en.md)

**The main conjecture remains open.** We check the number of extreme points (04.1) and the existence of an octant witness (04.2) separately. For tori under the [conditions of Note 09](09-torus.md), both conclusions follow from the analysis of gluings and the [strict Szilassi case](05-four-vertices.md). For arbitrary genus, finite experiments tell us only about the examples studied.

## Assumptions and exact certificates

In all our classes the surface is embedded, closed and connected. Its faces are simple planar polygons in distinct planes with no degenerate sides or collinear consecutive sides. Only entire common edges and common vertices are allowed as intersections. In the strict class, each pair of faces shares one edge and has no other contacts. In the broad class at least one shared edge is required.

For a trivalent surface with $V$ vertices and $R$ reflex face angles, the number of extreme points satisfies $4\le H\le V-R$. Two reflex angles cannot occur at a single vertex. Both sectors in the respective face planes would contain the backward extension of their shared edge, creating an extra intersection. A reflex angle rules out extremality because a sector wider than a half-circle admits no strictly supporting line at its vertex. If valences above three are allowed, subtract from $V$ the number of **distinct vertices** with reflex angles.

At a trivalent vertex with independent edge directions, the presence of a reflex angle determines the sign of the defect. The three smaller angles between the unit directions form the sides of a nondegenerate spherical triangle whose perimeter is less than $2\pi$. This follows from the strict triangle inequality for two directions and the antipode of the third. Replacing one angle $\alpha$ by $2\pi-\alpha$ makes the sum greater than $2\pi$ by the strict triangle inequality for the original directions. The bound on the number of extreme points is independent of angle rounding.

The program imposes no condition $H=4$. We collect outward normals for all supporting planes through triples of points. The sum of the normals at a vertex defines a linear functional to test. We keep it only if its maximum at that point is unique among **all** vertices. For each remaining point we record nonnegative rational weights summing to 1 and verify the coordinates. Four terms suffice by Carathéodory’s theorem in $\mathbb R^3$. Five strict maxima at five distinct points of an admissible model would give a counterexample to 04.1. A separate test reproduces five maxima on a triangular bipyramid, where pairwise adjacency is not required.

## Two different statements about the octant

Place vertex $v$ at the origin and use the vectors to its neighbors $u_1,u_2,u_3$ as a basis. Let $S$ be the coordinates of the vertices other than these four, and let $Q$ be the closed negative octant.

$$v\text{ is nonextreme}\quad\Longleftrightarrow\quad\operatorname{conv}(S)\cap Q\ne\varnothing.$$

Indeed, in a convex representation of zero, move the terms with the basis vectors to the right and divide by the total weight of the remaining points. This weight is positive because no convex combination of the basis vectors alone gives zero. Conversely, starting from a point $y\in\operatorname{conv}(S)\cap Q$, add the neighbors with weights $-y_i$ and divide all weights by $1-\sum_i y_i$. This yields a convex representation of zero.

Conjecture 04.2 concerns a **nonextreme trivalent vertex with positive defect** and linearly independent edge directions on a surface in the broad class. It requires $S\cap Q\ne\varnothing$. We check each candidate by solving a system of three equations exactly. In the reference model at $a=2$ the pairs 012 → 235 and 045 → 256 work. Vertex 023 has no witness, but its defect is negative.

**Why nonextremality alone is insufficient.** In a preliminary calculation for 04.2, take $S=\{p,q\}$ with $p=(1,-3,-1)$ and $q=(-3,1,-1)$. Each point has a positive coordinate, although their midpoint $(-1,-1,-1)$ lies in $Q$. For the unit coordinate vectors $e_i$ we obtain

$$0=\tfrac18 p+\tfrac18 q+\tfrac14(e_1+e_2+e_3).$$

Thus for a finite set of points, $\operatorname{conv}(S)\cap Q\ne\varnothing$ does not imply $S\cap Q\ne\varnothing$. The example provides no surface with the required faces and positive defect at the origin. The general conjecture 04.2 remains open.

**Consequence for the strict Szilassi polyhedron, including special positions.** In general position the enumeration in [Note 05](05-four-vertices.md) yields witnesses for precisely the two nonextreme positive vertices. For a special position, take sufficiently small perturbations into general position with the same gluing. The four original strict maxima persist. Since every perturbed model has exactly four extreme points, no other label can become extreme. The signs of the angular defects persist. For a fixed nonextreme positive vertex, finiteness of the label set gives a subsequence with the same witness throughout. The limiting basis is nonsingular and the three inequalities are non-strict. Thus the same witness works in the limit.

**Localization.** Let $M$ be the smallest face of the convex hull containing $v$. Let the affine function $h$ be nonnegative on the hull and vanish precisely on $M$. If $v$ is in the interior of the solid, take $h=0$. For $w-v=\sum_i c_i(u_i-v)$ with $c_i\le0$ we have

$$0\le h(w)=\sum_i c_i h(u_i)\le0.$$

Hence $w\in M$, and all coefficients of neighbors outside $M$ are zero. For $v$ in the relative interior of a hull edge, the criterion is exact. A witness exists if and only if at least one incident surface edge runs along that hull edge. The formula gives one direction. For the converse, the opposite endpoint of the hull edge works. When $v$ lies in the relative interior of a two-dimensional face or inside the solid, looking only along edge extensions can miss witnesses.

## Extent of the computational check

| Dataset | Checked | $H$ | $V-R$ | Nonextreme positive vertices per model | Of these, without witnesses |
|---|---:|---:|---:|---:|---:|
| Tetrahedron | 1 | 4 | 4 | 0 | 0 |
| Szilassi reference model | 1 | 4 | 6 | 2 | 0 |
| Series A | 1 142 | 4 | 6 | 2 | 0 |
| Series B | 266 | 4 | 6 | 2 | 0 |
| Series C | 1 | 4 | 6 | 2 | 0 |
| Eight-faced polyhedra of genus 3 | 2 | 4 | 4 | 0 | 0 |

The 1 409 outcomes of the main experiment include duplicates. We checked 447 distinct lists of planes. Coordinates were reconstructed from the full equations and checked by [rational sections](08-surfaces.md). The choice of plane triples used no prior knowledge of the convex hull.

An [additional check](../../experiments/controls/README.en.md) used existing public models with more faces. In 11 qualifying models we found a total of 48 nonextreme positive vertices, all with witnesses. In particular, the 11-faced models show why we must look for candidates off the edge extensions as well. Control examples with missing adjacencies do not refute 04.2. Even a proof of 04.2 alone would not give $H\le4$ without a lower bound on the number of vertices excluded.

From the project root, run

~~~sh
python -B -m experiments.hull.check
python -B -m unittest experiments.hull.test_check
~~~
