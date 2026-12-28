# 25. Which thresholds must be active at a local maximum of a strict shape?

**English** · [Русский](../25-curvature-slide.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Plane translation](04-curvature.md) · [Parameters](15-curvature-domain.md)

A maximum below is understood in the non-strict sense, while the model itself must be a strict embedding. This condition applies to the question of attainment. It does not automatically extend to the degenerate limit from [Note 17](17-curvature-peak.md).

Let the diameter be 1. Consider lower thresholds on the length of every edge, the area of every face and the volume. A constraint is active if equality holds at its threshold. We use the vertex labels from [Note 15](15-curvature-domain.md), in particular $G=135$, $X=136$, $Y=346$. Denote the area of face $j$ by $A_j$.

**Necessary condition.** At every local maximum of the fraction $\mathcal C$, at least one of the following alternatives holds.

1. At least one of the four constraints $GX,EY,XY,A_0$ is active.
2. At least one constraint is active **in each** of the two rows.

| Under outward translation | Edge lengths | Areas | Volume |
|---|---|---|---|
| Decrease | $PR,QS,PT,UQ,RC,SD,TX,UY$ | $A_3,A_6$ | |
| Increase | $AP,BQ,RU,ST$ | $A_1,A_2,A_4,A_5$ | $V$ |

The remaining six lengths $AB,CD,AE,ED,BG,CG$ may be at their thresholds in any combination. On their own, even together with the volume threshold, they cannot support a local maximum. This strengthens the [condition requiring one active threshold](15-curvature-domain.md).

## 1. Translating face 0

Take $F_0=a+kb-\gamma c-\delta d$. Translate only its plane according to $F_0=-\tau$ for small $\tau$ of either sign. We adopt the convention that increasing $\tau$ moves the plane outward. Indeed, face 2 lies in the supporting plane $b=0$, and along the interior of $PR$ its local inward side points toward $F_0>0$ by the convex angle at $P$ and the inequality $F_0(A)>0$. In a normal section of the edge, the interior of the solid must lie in the half-plane $b\ge0$. Thus it occupies the smaller sector on the side $F_0\ge0$. This determines the orientation of the whole of face 0.

Since the parameters lie in the open region of § 15.2, small translations preserve strictness. The other six planes remain unchanged, so the tetrahedral convex hull and the diameter are fixed. All edge directions and angles remain unchanged, and hence so does $\mathcal C$. By the first variation formula for volume,

$$
\frac{dV}{d\tau}=\frac{A_0}{\|\nabla F_0\|}>0 .
$$

Indeed, a small normal displacement produces a prism over the face. The corrections along edges are of second order because, for a fixed nondegenerate model, the displacements of the endpoints are proportional to that of the plane.

Each of the six edges from the boundary of face 0 to the remaining vertices has one fixed endpoint. Its length is proportional to $|F_0(Z)+\tau|$, where $Z$ is the fixed endpoint. At $A,B$ the sign is positive, and at $C,D,X,Y$ it is negative by § 15.2. This gives the signs for $AP,BQ,RC,SD,TX,UY$.

For an edge of face 0 itself, extend the two lines along which its endpoints slide. They intersect at the common point $Z$ of the three remaining planes. The sections of this angle are parallel, so the length is again proportional to $|F_0(Z)+\tau|$. The table gives the points $Z$ directly in barycentric coordinates with a common factor canceled. Put $f(q)=\gamma(1-q)+\delta q$.

| Edge | Triple | $(a:b:c:d)$ | Sign of $F_0(Z)$ |
|---|---|---|---|
| $PR$ | 123 | $(u/l:0:1-u:u)$ | $u/l-f(u)<0$ |
| $QS$ | 456 | $(0:(1-v)/j:1-v:v)$ | $k(1-v)/j-f(v)<0$ |
| $PT$ | 126 | $((1-u)/i:0:1-u:u)$ | $(1-u)/i-f(u)<0$ |
| $UQ$ | 345 | $(0:v/m:1-v:v)$ | $kv/m-f(v)<0$ |
| $RU$ | 234 | $(v/l:0:1-v:v)$ | $v/l-f(v)>0$ |
| $ST$ | 156 | $(0:(1-u)/j:1-u:u)$ | $k(1-u)/j-f(u)>0$ |

All signs follow from the strict inequalities in [§ 21.1](21-curvature-decision.md). For example, $i>l(1-u)/u$ and $l f(u)>u$ give the third row. The fourth follows from $m>jv/(1-v)$ and $j f(v)>k(1-v)$.

Every other face changes along a single side whose line translates parallel to itself. The sign of the area change is determined by the local inward side along this edge. If it lies in $F_0>0$, a strip of positive width is added. Otherwise such a strip is removed. The areas of the endpoint corrections are of second order. Faces 1, 2, 4 and 5 have a convex angle at $P$ or $Q$ and an adjacent edge toward $A$ or $B$. This gives the positive side. On faces 3 and 6 the angles at $R$ and $S$, respectively, are convex by the [table of turns](18-curvature-angles.md), and the adjacent edges lead to $C$ and $D$. This gives the negative side. This proves the signs in both rows of the table.

## 2. Why a second move is needed

Suppose the first alternative fails and one row has no active constraints. Choose the sign of the translation so that the quantities in the other row increase. Make an arbitrarily small nonzero translation. All the listed thresholds, including the four in the first alternative, then hold with positive slack. The six lengths listed in neither the table nor the first alternative have stayed fixed. The fraction is unchanged.

Now slightly increase $l$ in the equation $F_3:d=la+mb$, keeping all other planes fixed. Of the six vertices of this face, $C,G$ stay fixed because they have $a=0$. Only $R,U,X,Y$ move. In particular, all six edges that might lack positive slack stay fixed. The tetrahedral convex hull is preserved. The other constraints tolerate a sufficiently small change.

At $A,B,D,P,Q$ all edge directions are preserved. At $C$ we add to the ray $A-C+l(D-C)$ a positive multiple of the ray $D-C$, keeping the other two rays fixed. Consequently, the spherical triangle of linear functionals nonnegative on the three rays strictly expands. Using the values of a functional on the original independent rays as coordinates, assign value 1 to the ray toward $D$, value 1 to the unchanged third ray and a small negative value to the ray being changed. After the change all values are positive. An open portion of the sphere is therefore added. By the [spherical area formula](13-curvature-gap.md), $K_C$ increases strictly. Since $K_P+K_Q>0$, the fraction $\mathcal C$ also increases strictly.

Both steps can be arbitrarily small, contradicting local maximality. This proves the condition. If $A_0$ has nonzero derivative with respect to $\tau$, we may move this area from the first alternative to the row with the corresponding sign.

## 3. Checks and scope

The exact test [test_slide.py](../../experiments/evolution/test_slide.py) checks both rows, the fixed edges and the invariance of directions under translation on rational models. The size of the test has no bearing on the proof. The result restricts the active sets of a possible maximum among strict shapes. The condition alone leaves its existence or impossibility open.

Tilting planes gives [stronger necessary conditions](27-curvature-variation.md) for a local maximum.
