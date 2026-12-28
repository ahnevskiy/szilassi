# 39. The supremum for four vertices and its unique limiting shape

**English** · [Русский](../39-curvature-supremum.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Earlier report](36-branch-08.md) · [Run the checks](reproduce.md#verifying-curvature-concentration)

**Result of the internal computer-assisted proof.** The four hull vertices can approach a limiting share of approximately **99.79541669541833%** of the positive angular defect under the thresholds below. The exact supremum is the value $C_*$ defined by the boundary equations of [Note 17](17-curvature-peak.md). No strict model attains it. Every maximizing sequence converges to the same labelled configuration up to isometry and relabelling. The proof awaits external review.

## 1. Statement

Take an embedded torus made of seven simple planar hexagons in distinct planes. Each pair of faces intersects in exactly one full common edge. The edges have positive lengths and adjacent sides are noncollinear. Normalize the diameter to one and require

$$
\min_i |e_i|\ge 1/50,\qquad
\min_j {\rm area}(F_j)\ge1/100,\qquad
{\rm vol}\ge1/100 .
$$

By the [classification](05-four-vertices.md) exactly six angular defects are positive. Denote by $H$ the sum of those at the four vertices of the convex hull, and by $K_P,K_Q$ the other two. The result is

$$
\boxed{\quad\mathcal C=\frac H{H+K_P+K_Q}<C_*,\qquad \sup\mathcal C=C_*.\quad}
$$

$$
0.99795416695418331804972925<C_*<0.99795416695418331804972926 .
$$

The decimal interval encloses the value. The exact specification uses the equations, the isolating box and the objective in Note 17. External review should cover both the analytic reductions and the finite certificates. This theorem concerns the stated seven-face class only.

## 2. Why no strict model reaches the limit

[Note 17](17-curvature-peak.md) constructs feasible strict models with $\mathcal C\to C_*$. This proves the lower bound. To prove the reverse inequality use the labelling with $k\le1$ in [Note 19](19-curvature-slices.md). Two face planes through the hull edge $AB$ meet the opposite segment $CD$ at $(1-u)C+uD$ and $(1-v)C+vD$. Write

$$
s=v-u,\qquad c_0=0.997954166954<C_*.
$$

Strictness implies $0<u<v<1$ by [§ 15.2](15-curvature-domain.md). It suffices to treat $\mathcal C\ge c_0$. With $\Delta$ equal to six times the volume of the hull, put $\Lambda=\Delta/.06$. By [§ 31.1](31-curvature-global.md) and [§ 28.3](28-curvature-candidates.md), $1\le\Lambda\le(\sqrt3/2)/.06<15$ and the parameter $r_*$ is positive. Here $r_*$ is $r$ in Notes 31, 34 and 38. The symbol $\Lambda$ is $\lambda$ in Note 38. Note 37 reserves lowercase $\lambda$ for a different ratio.

* For $.1\le s\le1$, [Note 34](34-curvature-separation.md) gives $\mathcal C<c_0$.
* For $.025\le s\le.1$, [Note 37](37-curvature-projection.md) excludes $r_*\ge20$ with $\Lambda\le7$. [Note 38](38-curvature-middle.md) excludes $r_*\le20$ for all $\Lambda$ and $\Lambda\ge7$ for all $r_*$.
* For $.005\le s\le.025$, Notes 37 and 38 exclude $r_*\ge20$ and $r_*\le20$, respectively, for the full range of $\Lambda$.
* For $.001\le s\le.005$, [Note 33](33-curvature-transfer.md) gives $\mathcal C<c_0$.

All shared endpoints are included. For the only remaining possibility $0<s<.001$, (1) of Note 33 gives

$$
\frac{\mathcal C}{1-\mathcal C}
\le\frac{C_*}{1-C_*}\exp(-s/2)<\frac{C_*}{1-C_*}.
$$

Since $x/(1-x)$ is strictly increasing on $(0,1)$, every strict model satisfies $\mathcal C<C_*$. This proof covers every set of active constraints. No assumption on which contacts occur at a limit is needed.

## 3. Where the vertices have to go

There is a quantitative consequence for **every** feasible model with $\mathcal C\ge c_0$. Taking logarithms and using $\log(1+x)\le x$ gives

$$
0<s\le 2\log\frac{C_*(1-\mathcal C)}{\mathcal C(1-C_*)}
\le\frac{2(C_*-\mathcal C)}{\mathcal C(1-C_*)}<1.796\cdot10^{-10}.
$$

By § 33.5 we have $1-v<.007s$. Every vertex $X$ other than $A,B,C,D$ has barycentric coordinates $(a_X,b_X,c_X,d_X)$ with $q(X)=d_X/(c_X+d_X)\ge u$ by the vertex table and the increasing change of parameter in § 15.2. Therefore $c_X\le1-u<1.007s$. The same bound on $c_X$ holds at $A,B,D$ because it vanishes there. The altitude from $C$ is at most one. Thus **thirteen vertices** satisfy

$$
\max_{X\ne C}{\rm dist}(X,{\rm aff}(A,B,D))
<1.007s<1.81\cdot10^{-10}.
$$

The remaining vertex stays a positive distance from that plane since $\Delta\ge.06$. In particular the enclosed volume does not have to vanish. The decimal bounds above are checked with rational arithmetic in [test_middle.py](../../experiments/evolution/test_middle.py).

Now take any sequence with $\mathcal C\to C_*$. Eventually $\mathcal C\ge c_0$, so $s\to0$. Translate $A$ to the origin and use the same labelling convention at each step. Every subsequence has a convergent subsequence of vertex tuples by the diameter bound. The hull stays nondegenerate. In each limit all vertices except $C$ belong to the plane $ABD$. The minimum edge length keeps all edge directions defined, so the positive defect sum and the share have their continuous limiting values as in [§§ 15.3–4](15-curvature-domain.md).

Equality in [Note 29](29-curvature-boundary.md) identifies every such limit with the configuration of Note 17 up to isometry and allowed relabellings. If the distance of the tuples to this orbit did not tend to zero, a subsequence at a fixed positive distance would have a limit in the orbit, a contradiction. This proves convergence modulo these symmetries. Four face planes coincide and two nonadjacent vertices merge in the limiting configuration.

## 4. Verification and scope

The last two covers use **369,170** and **737,511** terminal boxes. They bound continuous sets of parameters using outward rounding. Each unresolved box causes a failure. The following commands run both covers, test the joins and then repeat all finite checks for branch 08, including the classification and the lower bound.

~~~sh
python -B -m experiments.evolution.check_near
python -B -m experiments.evolution.check_middle
python -B -m unittest -v experiments.evolution.test_near experiments.evolution.test_middle
python -B -m experiments.evolution.check_branch
~~~

The optional [repartition check](../../experiments/evolution/check_repartition.py) gave 461,625 leaves for Note 37 at grid spacing $10^{-11}$ and 702,312 leaves for Note 38 at $10^{-8}$. Both repeats resolved all boxes. These runs test sensitivity to the partition and reuse the analytic estimates. Independent mathematical review remains important, especially for the projection of $ST$, the two bounds on $UY$, and the reduction near $s=0$.

The original thresholds matter. Without metric thresholds the supremum is one by [Note 05](05-four-vertices.md). The question for arbitrary thresholds and the tetrahedral hull conjecture for other classes of polyhedra are separate problems.

**Extension.** [Note 40](40-curvature-area.md) determines the exact range of minimum face areas giving the same supremum and proves a sharp rate of convergence to the limit.
