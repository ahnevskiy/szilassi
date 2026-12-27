# 06. Evolution of the Szilassi shape

**English** · [Русский](../06-evolution.md) · [All notes](../../README.md)

27 December 2026 · [Contents](../../README.md) · On the map [07. Discrete differential geometry](../research-map.html#7) · [Open the lab](../../cmd/szilassi/view.html)

**In the first six experiments, the search approached the boundary of the admissible shapes.** With no edge length threshold, the three starting models gave energies from 92.52 to 92.96 rad². The shortest edge shrank to about one ten-millionth of the diameter. With a 2% threshold, all three trajectories approached it from above. The experiments did not establish a common limit.

## Viewing the experiment

1. Open [view.html](../../cmd/szilassi/view.html) from the project directory in a browser. The files lab.js, flow.js and viewer.js must be in the same directory. No separate server is needed. A command below packages the viewer as a single portable file.
2. On the “Evolution” tab, click “Start”. The graph shows the sum of squared angular defects $E$ in radians squared. A larger, more saturated vertex marker means a larger absolute defect. Orange markers indicate positive defects and blue markers negative ones. Dashed outlines mark vertices behind the surface.
3. Stop the search or wait for it to finish. The slider below the model takes you back to any accepted step. “Back to start” keeps the history available. Use “JSON” to save the planes, vertices, defects and complete sequence of equations.
4. For comparison, choose “Reset shape”, select “No threshold” and run again. Changing the threshold starts a new trajectory from the current shape. To use the same starting point, reset the shape first.
5. Click a vertex to see its coordinates and angular defect. Click a face to access two tilt controls and a parallel translation. Click “Set origin” to change the reference position. A manual edit starts a new trajectory. “Faces” mode shows the original colors of the seven faces.

For the control experiment at $a=2$, open the “Planes” tab, select plane 0 and move only the “Normal offset” slider. The energy remains at 124.835675 rad² as the lengths change. [Note 04](04-curvature.md) derives the exact limits of this translation. The same tab includes a “Reference path” slider for the reference model. It changes parameter $a$ for planes 1 and 4 simultaneously along the [previously verified path](02-find-szilassi.md).

## Six runs

We start from the symmetric family with $b=-1$, $c=-3$. The tilts of the seven planes then vary independently. Let $D$ denote the diameter of the vertex set and $\ell$ the length of the shortest edge. The table gives the last accepted states. There is no guarantee that these are minima.

| $a$ | Threshold for $\ell/D$ | Steps | Initial $E$ | Final $E$ | Final $\ell/D$ | Shortest edge | Smallest absolute normalized determinant |
|---:|---:|---:|---:|---:|---:|---|---|
| 1 | 0.02 | 142 | 127.658 | 101.478 | 0.020000014 | 135–235 | 3456 |
| 1.5 | 0.02 | 220 | 126.206 | 102.920 | 0.020000026 | 012–023 | 1236 |
| 2 | 0.02 | 111 | 124.836 | 99.337 | 0.020000020 | 012–023 | 1236 |
| 1 | 0 | 319 | 127.658 | 92.961 | 1.23 × 10⁻⁷ | 045–056 | 0123 |
| 1.5 | 0 | 207 | 126.206 | 92.907 | 7.27 × 10⁻⁸ | 012–023 | 0456 |
| 2 | 0 | 163 | 124.836 | 92.517 | 9.96 × 10⁻⁸ | 056–016 | 1236 |

The label in the last column lists planes. For example, 1236 denotes the determinant of the equations of planes 1, 2, 3 and 6. A small determinant and a short edge indicate different events. The intersection point of three planes may lie on a fourth plane outside its face. This does not imply a self-intersection.

At $a=2$ with a 2% threshold, the first 50 steps reduced the energy from 124.84 to 103.45. Another 61 steps brought it down to 99.34. Initially a 180° rotation about the $z$ axis exchanged vertices 012 and 045. At the end their defects were 1.005 and 0.798 rad respectively. This symmetry was lost. When improvements tie, the algorithm chooses the first direction, so the move selection rule may have broken the symmetry.

## What actually moves

This is discrete optimization inspired by Ricci flow. We move planes in space and recompute their triple intersections. [Note 04](04-curvature.md) explains how this differs from an intrinsic metric flow.

For an equation $n\cdot x=d$, normalize $n$ to unit length and scale the right-hand side by the same factor. Choose orthonormal axes $b_1,b_2$ in the plane. The center $c$ is the mean of the six face vertices. Two tilts $u,v$ and an offset $h$ specify the new plane

$$
n'=\frac{n+b_1\tan u+b_2\tan v}{\|n+b_1\tan u+b_2\tan v\|},
\qquad d'=n'\cdot c+h.
$$

1. For each face the [geometry module](../../cmd/szilassi/lab.js) tries two directions along each axis, giving 28 moves in total. The initial angular step is 0.02 rad. Automatic moves use $h=0$ since parallel translation preserves angles. In the [follow-up experiment](10-evolution.md), translation changed the margin to the boundary and allowed descent to resume in all six cases.
2. Compute the 14 determinants of triples of normals and the 35 determinants of quadruples of equations. Require the original signs and a margin greater than $10^{-9}$. The margin is the minimum over the absolute triple determinants and the absolute quadruple determinants divided by $D$. We also reject cases where large offsets cause loss of precision. Each determinant is affine along the segment joining the old and new equations of one plane. Matching nonzero signs at the endpoints preserve the signs throughout the segment. [Note 02](02-find-szilassi.md) gives the argument using the order of intersections.
3. In each face, compute signed turns from the edge directions, accounting for the orientation of the boundary. The interior angle equals $\pi$ minus the turn. At a reflex angle the turn is negative. These angles give $K_v=2\pi-\sum_f\alpha_{fv}$ and $E=\sum_v K_v^2$.
4. Among admissible moves with $\ell/D$ at or above the selected threshold, choose the largest improvement with tolerance $10^{-12}\max(1,E)$. The threshold is checked at accepted states. If there is no improvement, the [controller](../../cmd/szilassi/flow.js) halves the step. The search stops when the step falls below $10^{-6}$ rad or after 1 500 accepted moves. The first condition stopped all six runs.

The sign checks keep the search within one region of plane arrangements. The search does not cover all shapes. A decrease in step size indicates only that no further improvement was found among the moves tested.

## A lower bound for comparison

By the [result for the strict Szilassi polyhedron](05-four-vertices.md), there are four extreme points, two other positive vertices and eight negative ones. Let $H$ denote the sum of the defects at the extreme points and $T>0$ the sum of the other two positive defects.

**Why $H\ge4\pi$.** Choose a uniformly random direction on the unit sphere. At an extreme vertex, consider the three outgoing rays. For two rays forming an angle $\alpha$, the signs of their dot products with the chosen direction differ with probability $\alpha/\pi$. This follows from the uniform distribution of the angle of the direction’s projection onto the plane of the rays.

If the three signs do not all agree, exactly two pairs differ. Hence the probability that all three signs are negative is

$$
\frac12\left(1-\frac{\alpha+\beta+\gamma}{2\pi}\right)=\frac{K_v}{4\pi}.
$$

Here all three angles are convex because the vertex is extreme. For almost every direction there is a unique vertex maximizing the projection globally. It is extreme, and all three signs there are negative. Together, these events for the four extreme points cover the sphere up to a set of measure zero. The sum of their probabilities is at least one.

Since the sum of all defects on a torus is zero, the negative group contributes $-(H+T)$. Applying the Cauchy–Schwarz inequality separately to the three groups gives

$$
E\ge\frac{H^2}{4}+\frac{T^2}{2}+\frac{(H+T)^2}{8}
\ge 6\pi^2+\pi T+\frac58 T^2
>6\pi^2\approx59{,}218.
$$

This is a lower bound. We do not know how closely it can be approached in this geometry. Approaching it would simultaneously require four defects near $\pi$, two near zero and eight near $-\pi/2$.

## Reproducing the results

Run the following in PowerShell from the project root

~~~powershell
go run ./cmd/szilassi -html szilassi-curvature.html
go test ./...
node --test cmd/szilassi/lab.test.js
node cmd/szilassi/flow.js
~~~

The first command creates a portable HTML file without external dependencies. Viewing it does not require Node.js. The last two commands were tested with Node.js 24.14.0. The [tests](../../cmd/szilassi/lab.test.js) separately convert the actual binary coefficients to integers by multiplying all of them by $2^{128}$ and checking integrality. For each of the 1 162 accepted steps and the six starting states, they recompute the signs of all 49 determinants using BigInt. They also check vertex–face incidences, energy decrease, the edge length threshold, six positive and eight negative defects, and a zero sum within numerical tolerance. The angle calculations themselves remain numerical.

## [07.5. Conjecture of a common degenerate shape](../research-map.html#7.5)

**The conjecture remains open for a family of refined runs.** If we remove the edge length threshold and let the numerical tolerances tend to zero, do different starting realizations of the Szilassi polyhedron converge to the same degenerate shape up to similarity as we equalize curvature? Different edges nearly disappear in the three runs in the table. An admissible relabeling of the faces might map one such edge to another.

With the margin fixed at $\varepsilon=10^{-9}$, even a run without a length threshold cannot have an edge collapse in the limit. Indeed, let $v$ be the intersection of planes $i,j,k$. For the other endpoint $w$ of the edge, choose an incident plane $F_f$ outside this triple. For unit normals in exact arithmetic,

$$
\varepsilon D<|\det_4(i,j,k,f)|
=|\det(n_i,n_j,n_k)|\,\operatorname{dist}(v,F_f)
\le |v-w|.
$$

The equality follows by translating the origin to $v$ and expanding along the last column. In addition, each accepted step decreases the nonnegative energy by more than $10^{-12}$, so there can be only finitely many such steps even without the cap of 1,500 moves. To study degeneracy we must specify how to relax the margin, the required energy improvement, the angular step cutoff and the cap on moves.

To test the conjecture, we lower the stopping threshold while monitoring the sign margin and numerical precision. For each state, compute all 91 pairwise vertex distances and divide them by the diameter. To compare two such tables, choose the relabeling preserving gluing A that minimizes the largest discrepancy between corresponding distances. We identify mirror images.

A common limit requires each trajectory to converge individually and the discrepancies between trajectories to tend to zero. We will also check whether at least one edge disappears in the limit. Distinct limiting tables would refute this version of the conjecture. Similar energies and short edges in three finite runs provide only motivation for the check.

## Follow-up in [Note 10](10-evolution.md)

- Repeat the experiments with paired tilts preserving the initial 180° rotation. Compare with independent tilts at the same threshold.
- After the search stops, translate one plane while preserving the normals. Can we increase the margin and continue reducing the energy?
- Test the sensitivity of the results to rotating the tilt bases, permuting the moves and changing the initial step size. Compare normalized vertex distances, accounting for relabeling.
