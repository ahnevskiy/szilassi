# 40. How much can we increase the minimum face area?

**English** · [Русский](../40-curvature-area.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Global result](39-curvature-supremum.md) · [Local coordinates](17-curvature-peak.md) · [Interval check](../../experiments/evolution/check_area.py)

Keep the strict class, diameter one, minimum edge length $1/50$ and volume at least $1/100$ of [Note 39](39-curvature-supremum.md). Write $S(a)$ for the supremum of $\mathcal C$ when every face must have area at least $a$. At $a=0$ we impose no additional area condition. Let $a_*$ be the area of face 0 of the limiting configuration in [Note 17](17-curvature-peak.md), with the labelling used there.

**Claim with internal computer checks.** For every nonempty feasible class,

$$
\boxed{\quad S(a)=C_*\ \ (0\le a\le a_*),\qquad S(a)<C_*\ \ (a>a_*).\quad}
$$

$$
0.05455839656311494805956670<a_*<0.05455839656311494805956671 .
$$

At the original area threshold 0.01 we can therefore increase the required area by a factor of more than five without changing the supremum. Immediately to the right of $a_*$ the loss is quadratic. In units of the fraction, as $\delta\downarrow0$,

$$
S(a_*+\delta)=C_*-\gamma\delta^2+O(\delta^3),\qquad
0.256893265974303535<\gamma<0.256893265974303536 .
$$

The supremum is unattained and the limiting shape is unique up to isometry and relabelling for $0\le a\le a_*$ and for all $a$ in some right neighbourhood of $a_*$. We do not give a numerical width of that neighbourhood.

## 1. Removing the area condition in the upper bound

We check the dependencies of Note 39. The inequalities in [Notes 37](37-curvature-projection.md) and [38](38-curvature-middle.md) explicitly use only edge lengths and volume at fixed diameter. For $s\ge.1$ the proof in [Note 34](34-curvature-separation.md) uses §§ 1–3 and 6 of [Note 28](28-curvature-candidates.md), as in [Note 31](31-curvature-global.md). Those estimates follow from the strict incidence orders, diameter, edges and volume. Bounds on cross products there use upper bounds on triangle areas from the diameter.

For $0<s\le.005$ the construction in [§§ 33.1–5](33-curvature-transfer.md) uses the same inputs. Its relaxed conditions (10) concern lengths and volume. Section 33.6 optimizes over that relaxation. At $s=0$ the argument invokes the bound on the **entire relaxed set** in [§ 29.4](29-curvature-boundary.md). Its thirteen constraints at fixed angle include five diameter bounds, six edge bounds, volume and the order condition $\sigma\ge0$. The final [curve check](20-curvature-curve.md) also allows the area constraints to be dropped. Thus the strict upper bound and the estimate on thirteen vertices in Note 39 hold even at $a=0$.

For uniqueness, take a sequence with $\mathcal C\to C_*$. In the notation of [§ 15.3](15-curvature-domain.md), the compact parameters exist under the edge and volume conditions. By § 39.3 we have $u,v\to1$, $u/v\to1$ and $(1-v)/(1-u)\le .007/1.007$. Thus we are on boundary C. After reversal of the labels, the boundary D equations of §§ 29.1–2 follow from those compact parameters, incidence and nonzero edge lengths. They require no lower bound on areas. The three angles between the edge directions at a positive vertex remain defined by continuity.

In the volume identity of § 15.6 a face plane in the limit need not be uniquely determined in advance. Choose a subsequence along which all seven unit normals converge. Each limiting plane through $D$ differs from $ABC$ because the hull remains nondegenerate. Its remaining vertices lie on the intersection line, so the oriented fan triangles still telescope. This proves the same volume identity. The equality argument in § 29.4 now identifies the same unique limit. In particular any maximizing sequence for $a=0$ approaches that orbit. The lower bound at $a=0$ already follows from the strict family of Note 17.

## 2. Area as a local coordinate

Use the coordinates $(x,g_1,\ldots,g_{14})$ of § 17.5, where $x=|AB|$ and the $g_i$ are the slacks. Denote the point of Note 17 by $(x_*,0)$. For the oriented cycle of each face compute

$$
A_j=\frac12\left|\sum_{(V,W)\in\partial F_j} V\times W\right|.
$$

This is ordinary area on strict models and its continuous extension on the boundary. All six values with $j\ne0$ are greater than $.056$ at the point, while $A_0=a_*<.055$. Put $B(x)=A_0(x,0)$ and $P(x)=\mathcal C(x,0)$. The interval calculation gives

$$
.46557<B'(x_*)<.46558,\qquad
P'(x_*)=0,\qquad -.111368<P''(x_*)<-.111367 .
$$

The zero derivative is exact by the defining equations of § 17.4. The verifier differentiates the two curve equations with respect to $x$ and solves for $z',k'$. Independently it differentiates all fourteen slack equations in the full coordinates of § 17.1, setting $x'=1$. The two enclosures for each of the seven area derivatives overlap. For the second derivative of the score use the determinant identity of § 17.4. A separate [test](../../experiments/evolution/test_area.py) computes the area of the cycle $PRUQST$ in barycentric coordinates by the shoelace formula and uses the cross product of the two gradients for the tangent.

By the inverse function theorem $A=A_0$ can replace $x$. Use the area **before** any rescaling. This avoids differentiating the maximum of the five tied distances. Write $\Phi(A,g)$ for the smooth extension of the score in this chart. At the central point the full differential is $-\sum_i\lambda_i\,dg_i$ with every $\lambda_i>0$ by § 17.5. Hence the partial derivatives with respect to the slacks at fixed $A$ are all strictly negative in a small rectangular neighbourhood. Shrink it so that face 0 remains the unique smallest face and the strictness argument of § 17.6 applies.

## 3. The global transition

At $g=0$ the score is $\Phi(A,0)=P(B^{-1}(A))$. Its first derivative vanishes at $a_*$, and its second derivative there is $P''(x_*)/B'(x_*)^2<0$. It is strictly decreasing immediately to the right. Consequently for $A\ge a\ge a_*$ and $g_i\ge0$ within the rectangle,

$$
\Phi(A,g)\le\Phi(A,0)\le\Phi(a,0).
$$

Equality requires $g=0$ and $A=a$. A strict model cannot have all slacks zero because then $t=0$. Conversely, fix $A=a$ and set every $g_i=\sigma>0$ sufficiently small. As in § 17.6 the resulting model is strict, its diameter is less than one and all remaining thresholds hold. Scaling it to diameter one only increases the edge lengths, areas and volume, and leaves the score unchanged. Sending $\sigma$ to zero proves the lower bound even at $a=a_*$. Monotonicity in the required area gives $S(a)=C_*$ throughout $[0,a_*]$.

To pass to the global problem, take a smaller closed rectangle around the central point within this neighbourhood. By § 1 and the recovery of the coordinates in § 17.7, the strict models of diameter one outside all its symmetry copies have score bounded away from $C_*$. Otherwise a sequence outside would converge modulo symmetries to the centre and eventually lie inside. Since $\Phi(a,0)\to C_*$, for $a$ sufficiently close from the right the local bound is global. Compactness of the rectangle and the equality condition force every maximizing sequence to approach $(a,0)$ in these coordinates up to symmetries.

For any fixed $a>a_*$, even far from the transition, a sequence reaching $C_*$ in the limit would converge to the configuration in § 1. Continuity of the minimum of the seven vector areas would imply $a_*\ge a$, a contradiction.

Finally, Taylor expansion of $\Phi(a,0)$ from the right gives

$$
\gamma=-\frac{P''(x_*)}{2B'(x_*)^2}.
$$

Thus $S$ is continuously differentiable near the transition but has no second derivative at $a_*$. The interval check below encloses the coefficient using the full precision of the derivatives. The proof awaits external review.

~~~sh
python -B -m experiments.evolution.check_area
python -B -m unittest -v experiments.evolution.test_area
~~~

## 4. A sharp rate for convergence of the whole shape

Let $d$ be the smallest maximum vertex displacement from the limit of Note 17 after alignment by isometries and allowed relabellings. With $0\le a\le a_*$, as the score tends to the supremum,

$$
d=O\!\left(\sqrt{C_*-\mathcal C}\right).
$$

Indeed, by § 1 we eventually work in the chart of Note 17. There the negative partial derivatives in the slack directions at fixed $x$ stay bounded away from zero. On $g=0$ the second derivative in $x$ is strictly negative near $x_*$. Integration along coordinate segments gives, for some $c>0$,

$$
C_*-\mathcal C\ \ge\ c\left((x-x_*)^2+\sum_i g_i\right).
$$

Smooth reconstruction of the vertices bounds $d$ by a constant times $|x-x_*|+\sum_i g_i$. This proves the estimate. The exponent cannot be increased. Take $x=x_*+\tau$, all $g_i=\tau^3$ and $\tau\downarrow0$. The smallest area increases to first order since $B'(x_*)>0$. These strict models remain feasible after rescaling, with score loss of order $\tau^2$. The new length of $AB$ is $(x_*+\tau)/(1-\tau^3)$. It differs by at least $\tau$ from every possible limiting length of the matched pair for small enough $\tau$, since there are finitely many pairs. Thus $d\ge\tau/2$.
