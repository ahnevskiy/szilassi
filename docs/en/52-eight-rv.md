# 52. The exact Röst–Vígh infimum and a family of limits

**English** · [Русский](../52-eight-rv.md) · [All notes](../../README.md)

28 December 2026 · [Step 09.6](../research-map.html#9.6) · [Reproduce](../../experiments/curvature9/README.en.md) · Internal checks, awaiting external review

In the Röst–Vígh class of [Note 48](48-eight-hull.md), with no size floors and $E=\sum_v K_v^2$ in radians squared,

$$
\inf E=\frac{152\pi^2}{7}\approx214.311409852226 .
$$

No admissible realization attains the infimum. The limiting defect profile of any minimizing sequence is unique up to relabelling. Even the limiting hulls can have a continuum of different shapes after normalization to diameter one.

## Lower bound

Write $k_v=|K_v|/(2\pi)$. For the reference labelling the vector $g$ takes the successive values 8, 1, 0, 4, 13, 4 in blocks of four. By [Note 51](51-eight-identity.md), with spherical areas in units of $2\pi$,

$$
\frac{E}{4\pi^2}=\frac{38}{7}+\|k-g/14\|^2+
\frac87(a_{034}+a_{037}+a_{156}+a_{256}).
$$

All four areas are strictly positive. Approaching the lower bound forces the squared norm to vanish in the limit. The defect signs are fixed by Note 48 after matching the labelling of each member by a gluing automorphism.

## Admissible planes

Set $\alpha=\pi/14$, $q=3/4$ and

$$
a=\frac{\cot\alpha+7\cot(3\alpha)}6,\qquad
c=\frac{7\cot(3\alpha)-\cot\alpha}8,\qquad
b>0,\quad 6/25\le h\le49/200.
$$

Read the following rows as $n\cdot X=d$ in the [reference order](../../experiments/surfaces/models/rost-vigh.json). Recover each vertex by intersecting its three planes.

| | $n_x$ | $n_y$ | $n_z$ | $d$ |
|---|---:|---:|---:|---:|
| 0 | a | −b | −1 | 1 |
| 1 | −a | b | −1 | 1 |
| 2 | a | b | 1 | 1 |
| 3 | −a | −b | 1 | 1 |
| 4 | c | −qb | 1 | −h |
| 5 | −c | qb | 1 | −h |
| 6 | c | qb | −1 | −h |
| 7 | −c | −qb | −1 | −h |

Changing coordinates to $(ax,by,z)$ reduces to $a=b=1$ and replaces $c$ by $u=c/a$. The [strip certificate](../../experiments/curvature9/rv_strip.py) bounds cotangents by enclosing the angles between $(1,0,0)$ and $(x,1,0)$.

$$
\begin{gathered}
4.38128626753<\cot\alpha<4.38128626754,\\
1.25396033766<\cot(3\alpha)<1.25396033767,\qquad 1/4<u<251/1000 .
\end{gathered}
$$

In the closed rectangle for $u,h$ each variable enters only its own column in the rows $(n,-d)$ augmented by the row at infinity. Every four-row minor is affine separately in each variable. At all four corners the exact rational check verifies embeddedness, outward orientations and the same 126 strict signs. Bilinear interpolation preserves every sign throughout. [Note 49](49-eight-signs.md) proves embeddedness, and orientation persists by continuity.

## Limit of the spherical triangles

Let $b\to\infty$ and $\varepsilon=1/b$. Assign to each normal the point $p_i=b(n_x/n_y,n_z/n_y)$ in the plane. With $r=c/q$ the points in order are

$$
(-a,1),\ (-a,-1),\ (a,1),\ (a,-1),\
(-r,-4/3),\ (-r,4/3),\ (r,-4/3),\ (r,4/3).
$$

The signs of the second normal components are $(-,+,+,-,-,+,+,-)$. For equal signs the spherical area tends to zero. For mixed signs call the lone index $i$. The limiting value of $k$ equals the planar angle between $p_j-p_i$ and $p_l-p_i$ divided by $\pi$.

Indeed, the solid angle for unit normals satisfies

$$
\frac{\Omega}{2}=\operatorname{atan2}\left(|\det(N_i,N_j,N_l)|,\,
1+N_i\cdot N_j+N_j\cdot N_l+N_l\cdot N_i\right).
$$

Substitute the normalized signed vectors $\pm(\varepsilon p_x,1,\varepsilon p_z)$. Write $v=p_j-p_i$, $w=p_l-p_i$. The two arguments in the mixed case become $\varepsilon^2|\det_2(v,w)|+O(\varepsilon^4)$ and $\varepsilon^2 v\cdot w+O(\varepsilon^4)$. Keeping the sign of the latter retains obtuse angles.

Changing two coordinate signs at a time gives six vertex orbits of size four. With $a-r=\cot\alpha/3$ and $a+r=7\cot(3\alpha)/3$ the directions from the lone point, measured from the positive horizontal axis, are as follows.

| Vertex | Triple | Lone index | Directions | Limit of k |
|---|---|---|---|---|
| 1 | 014 | 1 | $7\alpha,-\alpha$ | 8/14 |
| 5 | 025 | 0 | $0,\alpha$ | 1/14 |
| 9 | 034 | — | — | 0 |
| 13 | 056 | 0 | $\alpha,-3\alpha$ | 4/14 |
| 17 | 057 | 5 | $-13\alpha,0$ | 13/14 |
| 21 | 067 | 6 | $11\alpha,7\alpha$ | 4/14 |

Hence $E/(4\pi^2)\to4(8^2+1^2+0^2+4^2+13^2+4^2)/14^2=38/7$.

## Different limiting hulls

Vertex 1 is $(-L,-aL/b,-1)$ where $L=(1-h)/(qa-c)=4(1-h)\tan\alpha$. The other three extreme vertices follow by the rotations above. With fixed $h$ only the scale of the second coordinate changes. All vertices converge and the limiting hull is a rectangle with half-sides $L,1$. Since $0<L<1$ varies strictly with $h$, the aspect ratio distinguishes the limits even after diameter normalization and arbitrary relabelling. This does not classify every possible limit. The limiting planar set itself is not a genus-three embedding.

For a [finite rational check](../../experiments/curvature9/witness.py), $b=10^6$, $h=6/25$, $a=2.193168105195625$ and $c=0.549554512013013$ give $0<E/(4\pi^2)-38/7<10^{-10}$. The proof above uses the exact trigonometric parameters.
