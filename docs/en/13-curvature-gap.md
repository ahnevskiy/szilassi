# 13. How much curvature must remain outside the four vertices?

**English** · [Русский](../13-curvature-gap.md) · [All notes](../../README.md)

28 December 2026 · [Branch 08](../research-map.html#8.3) · [Six vertices of positive curvature](05-four-vertices.md) · [Numerical baseline](10-evolution.md)

**Further developments.** This note records the first bound. [Which thresholds are necessary?](14-curvature-thresholds.md) · [A strict example and its limiting shape](17-curvature-peak.md) · [Refined upper bound](24-curvature-bound.md) · [All checks](reproduce.md#verifying-curvature-concentration)

**Provisional bound for a strict Szilassi polyhedron.** At fixed diameter, if all edge lengths and the volume of the solid are bounded away from zero, the fraction of positive curvature at the four extreme vertices is uniformly bounded away from 100%. This conclusion requires no lower bound on face areas. The argument below includes a finite computer check. We have checked it internally. It has yet to undergo external review.

Let $L$ denote the diameter, $\ell$ the shortest edge length, $V$ the volume of the solid and $A_{\min}$ the minimum face area. Set

$$
\varepsilon=\ell/L,\qquad \nu=V/L^3,\qquad
\mathcal C=\frac{\sum_{v\ {\rm extreme}}K_v}{\sum_{K_v>0} K_v},
\qquad K_v=2\pi-\sum_{f\ni v}\alpha_{fv}.
$$

For every strictly embedded torus made of seven simple planar hexagons in distinct planes, with nonzero edge lengths, noncollinear consecutive sides and exactly one common edge with no other contacts for each pair of faces, we obtain

$$
\boxed{\displaystyle
\mathcal C<\frac{8\pi}{8\pi+\kappa},\qquad
\kappa=\frac{16\sqrt3\,\nu^2\varepsilon}{1+\varepsilon}.}
$$

For the thresholds $(\ell/L,A_{\min}/L^2,V/L^3)\ge(0{,}02,0{,}01,0{,}01)$ of [experiment 10](10-evolution.md), this gives the following interval for the supremum

$$
99{,}527676128\,\% < \sup \mathcal C < 99{,}9997838\,\%.
$$

The lower bound comes from a verified example. The upper bound applies to the whole class. [Note 39](39-curvature-supremum.md) gives the exact supremum at the original thresholds and proves nonattainment. We draw no such conclusion for eight-face polyhedra here.

## 1. How fast stretching drives the fraction toward one

For the family in [note 05](05-four-vertices.md) without thresholds, we can refine the rate. The stretching axis is $n=(1,1,0)/\sqrt2$. To each edge direction $e$ with $e\cdot n\ne0$ assign $w=e/(e\cdot n)-n$. After stretching by a factor of $t$, the unit direction becomes

$$
\operatorname{sgn}(e\cdot n)\,\frac{n+w/t}{\|n+w/t\|}.
$$

When the signs agree, the chord length gives an angle of $\|w_i-w_j\|/t+O(t^{-2})$. When the signs differ, the same formula gives the supplement of the angle to $\pi$.

At 012 the edges to 023, 016 and 124 have vectors $(-1,0,0),(0,-5,0),(-1,3/2,3)$. The signs are $-,-,+$. The three distances between the corresponding $w$ vectors, in the order 12, 13, 23, are $2,6\sqrt3,2\sqrt{22}$. Thus

$$
K_{012}=K_{045}=\frac{6\sqrt3+2\sqrt{22}-2}{t}+O(t^{-2}).
$$

At each extreme vertex all three projections have the same sign, so the four extreme angular defects sum to $8\pi+O(t^{-1})$. Dividing gives

$$
1-\mathcal C(t)=\frac{6\sqrt3+2\sqrt{22}-2}{4\pi t}+O(t^{-2}).
$$

For $t=100,1000,100000$, the quantity $t(1-\mathcal C)$ is approximately $1{,}419756$, $1{,}415333$ and $1{,}414352$, respectively. The analytic limit is $1{,}414341253\ldots$. The volume grows as $t$ and the diameter as $t$, so the normalized volume decays as $t^{-2}$. We now consider arbitrary strict realizations.

## 2. Signs and labelling

Normalize $L=1$. First assume that no vertex lies on a fourth plane. In [scheme A](01-szilassi.md) we use the following labels.

| Role | Labels |
|---|---|
| Convex hull tetrahedron | $A=124,\ B=145,\ C=235,\ D=256$ |
| Other two positive angular defects | $P=012,\ Q=045$ |
| Neighbors of $P$ | $A,\ R=023,\ T=016$ |
| Neighbors of $Q$ | $B,\ S=056,\ U=034$ |
| One further vertex | $E=246$, adjacent to $D$ along edge 26 |

Here and below $F_i$ denotes an affine function defining the plane of face $i$. The [enumeration in note 05](05-four-vertices.md) leaves 21 tables recording the side of each plane. We need a stronger check than counting positive angles. The [canonical labelling test](../../cmd/szilassi/concentration_test.go) enumerates the 42 automorphisms of the set of triples. For each table exactly two relabellings reproduce **all 98 signs** of the $(2,-1,-3)$ reference up to reversing the sign of an entire column. The six zeros at the labels of the incident vertices identify a column. Thus we can use the same table in every case. This makes no claim about affine equivalence of the realizations.

The table below lists the comparisons we need after choosing orientations. A dash means that the sign is unused.

| Plane | $A$ | $B$ | $C$ | $D$ | $P$ | $Q$ | $R$ | $S$ |
|---|---|---|---|---|---|---|---|---|
| $F_0$ | + | + | − | − | 0 | 0 | 0 | 0 |
| $F_1$ | 0 | 0 | − | + | 0 | + | + | — |
| $F_4$ | 0 | 0 | − | + | − | 0 | — | − |
| $F_6$ | − | — | + | 0 | − | — | — | 0 |

Let $a,b,c,d$ be barycentric coordinates with respect to $A,B,C,D$. They sum to 1 and are nonnegative at every vertex. Planes 2 and 5 are given by $b=0$ and $a=0$. Planes 1 and 4 contain $AB$, so away from $AB$ they satisfy, respectively,

$$
q=d/(c+d)=u,\qquad q=v,\qquad 0<u<v<1.
$$

Indeed, we can write $F_1,F_4$ as $d-u(c+d),d-v(c+d)$, and $F_1(Q)>0$. The signs of $F_0$ give its equation in the form

$$
a+kb=\gamma c+\delta d,\qquad k,\gamma,\delta>0.
$$

Points of this face satisfy $c+d>0$. The permutation $(1\ 4)(2\ 5)(3\ 6)$ interchanges the members of each pair $A,B$, $C,D$, $P,Q$, $R,S$ and $T,U$. It preserves the sign pattern up to the orientations of the planes. It sends $u,v$ to $1-v,1-u$ and the coefficients $k,\gamma,\delta$ to $1/k,\delta/k,\gamma/k$. Choose the labelling with $\gamma\ge\delta$.

Write $M=\gamma-\delta$, $f(q)=\gamma-Mq$ and $W(q)=(1-q)C+qD$. For a given $q$ a point has the form $aA+bB+(1-a-b)W(q)$. On face 0 we have

$$
(1+f(q))a+(k+f(q))b=f(q).
$$

In particular, at $P,R$ we have $b=0$, and at $Q,S$ we have $a=0$. The table gives $r=q(R)>u$ and $s=q(S)<v$.

## 3. Bounding the angular defect using a cone of directions

Take the three unit vectors pointing from a vertex of positive curvature to its neighbors. All three angles are convex. On the unit sphere, the region of directions having nonnegative dot products with all three vectors has area $K$.

Indeed, for a uniformly distributed direction, the probability that a pair of dot products have opposite signs equals the angle between the vectors divided by $\pi$ (two spherical lunes). When the signs are mixed, exactly two pairs have opposite signs. By symmetry, the probability of three positive signs is $(1-\sum\alpha/(2\pi))/2$. Multiplying by $4\pi$ gives $K$.

Write $\Delta=|\det(B-A,C-A,D-A)|$, six times the volume of the hull tetrahedron. Let $x,y,z$ be a basis of vectors of length at most 1 with absolute determinant $\Delta$, and let $x^*,y^*,z^*$ be the dual basis, identified with vectors via the dot product. Suppose the lengths of the three pairwise cross products of the basis vectors are at most $\rho$. The dual basis formula then bounds the norms of the dual vectors by $\rho/\Delta$.

If the three vectors

$$
x^*+p y^*+h z^*,\qquad y^*,\qquad z^*,\qquad p,h\ge0
$$

have nonnegative dot products with every outgoing edge, then

$$
K\ge\frac{H}{1+p+h},\qquad H=\frac{\Delta^2}{2\rho^3}. \tag{1}
$$

Before normalization the absolute value of their determinant is $1/\Delta$. After normalization it is at least $\Delta^2/(\rho^3(1+p+h))$. Both the unit ball and the cone in question are convex. The tetrahedron formed by the origin and the three normalized vectors therefore lies in their intersection. Its volume equals the absolute determinant divided by 6, while the intersection has volume $K/3$.

## 4. A joint bound for the two vertices

In both bases below, the lengths of the cross products are twice the areas of triangles $ABW$, $ACD$ and $BCD$, with $W$ on the segment $CD$. Every side has length at most 1. For a base of length $b$ the altitude is at most $\sqrt{1-b^2/4}$, so twice the area is at most $\rho=\sqrt3/2$ (the maximum of $b\sqrt{1-b^2/4}$ on $[0,1]$).

At $Q$ take the basis $x=B-W(v),\ y=C-D,\ z=A-W(v)$. All three vectors have norm at most 1 because their endpoints lie in the hull. By linearity the absolute determinant is $\Delta$. The vectors to $B,S,U$ are positive multiples, respectively, of

$$
x,\qquad y+\frac{M}{k+f(v)}x,\qquad z-\mu x,\qquad
\mu=\frac{1+f(v)}{k+f(v)}.
$$

For the second ray the factor is $(1-b_S)(v-s)$ because $b_S-b_Q=(1-b_S)(v-s)M/(k+f(v))$. For the third the factor is $a_U>0$ since $U$ and $Q$ are distinct points on the same line $q=v$ in face 0. In (1) we may take $p=0,\ h=\mu$.

If $k\ge1$, then $\mu\le1$ and $K_Q\ge H/2$. Otherwise $k<1$. At $P$ we use the basis $x=A-W(u),\ y=D-C,\ z=B-W(u)$ with the same bounds. The rays to $A,R,T$ are positive multiples of

$$
x,\qquad y-px,\qquad z-hx,\qquad
p=\frac{M}{1+f(u)},\qquad h=\frac{k+f(u)}{1+f(u)}.
$$

This follows by subtracting coordinates on face 0. For $R$ the factor is $(1-a_R)(r-u)>0$, and for $T$ it is $b_T>0$. When $k<1$ we have $0\le p\le M$ and $0<h<1$. The three functionals in (1) are nonnegative on these rays, so $K_P\ge H/(2+M)$. If $M=0$, we again obtain $H/2$.

Now suppose $k<1$ and $M>0$. We use the length of edge $ED$. Plane 6 contains $D$ and has an equation of the form $c=i a+j b$. The signs at $A,C,P$ give $i>0$ and $i f(u)>1-u$. Indeed, in the reference realization $F_6=2x-2y-3z-6$ takes the values at $A,C,D,P$ given by $-24,24,0,-10$, respectively. After normalizing $F_6=c-i a-j b$ we have $F_6(P)=(c_P+d_P)(1-u-i f(u))<0$. At $E$ we have $b=0$, $q=v$ and $c+d>0$ (otherwise $E=A$). Hence

$$
x_E=\frac{a_E}{c_E+d_E}=\frac{1-v}{i}
\le\frac{1-v}{1-u} f(u)\le f(v).
$$

The last inequality follows from $f(q)=\gamma(1-q)+\delta q$ and $u<v$. We have $f(v)=\delta+M(1-v)\ge M(1-v)$. Since $E$ is a convex combination of $A,C,D$, we obtain

$$
\varepsilon\le |E-D|\le 1-d_E
=\frac{x_E+1-v}{1+x_E}
\le\frac{(1+1/M)f(v)}{1+f(v)}.
$$

Here the function $(x+1-v)/(1+x)$ is increasing for $x\ge0$. Thus $\mu\le(1+f(v))/f(v)\le (1+1/M)/\varepsilon$. Adding the bounds gives

$$
\frac{K_P+K_Q}{H}\ge
\frac{1}{2+M}+\frac{\varepsilon}{1+\varepsilon+1/M}
\ge \frac{\varepsilon}{1+\varepsilon}.
$$

With the common denominator $(2+M)(1+\varepsilon)(1+(1+\varepsilon)M)$, the difference in the last inequality has numerator $1-\varepsilon+(1+\varepsilon+\varepsilon^2)M\ge0$. For the two cases already treated it suffices that $1/2\ge\varepsilon/(1+\varepsilon)$. Thus in every case

$$
K_P+K_Q\ge \frac{4\Delta^2\varepsilon}{3\sqrt3(1+\varepsilon)}.
$$

## 5. Special positions and conclusion

If there are extra incidences with planes, apply the small parallel translations from [step 1 of note 05](05-four-vertices.md). These preserve nonzero lengths, simplicity of each face, signs of turns and all previously extreme vertices. Each perturbed configuration satisfies the necessary conditions of the enumeration. The signs and certificates of non-extremality leave exactly four extreme points. The perturbed surfaces need not be embedded. Up to this point the bound uses only edge directions, sides of planes and the tetrahedron spanned by the extreme vertices.

Among the finitely many labellings, choose one that is constant on a subsequence. Substitute the **actual** values of $\ell/L$ and $\Delta$ after each normalization into the bound. These quantities and the angular defects vary continuously as we pass to the limit. The intermediate configurations need not satisfy the prescribed thresholds.

The volume of the original embedded solid is at most the volume of its hull. Hence $\Delta\ge6\nu$ and $K_P+K_Q\ge\kappa$. The four remaining positive angular defects sum to less than $8\pi$. This gives a strict inequality for each model. For the supremum under fixed lower thresholds, we retain a non-strict inequality with the thresholds substituted into $\kappa$. The upper bound at the start of the note is rounded strictly upward. Every sequence with $\mathcal C\to1$ must satisfy $\nu^2\varepsilon\to0$.

## 6. Verified example and reproduction

Starting from the second initial configuration for the first set of thresholds in [experiment 10](10-evolution.md), we varied 21 free coefficients of the seven planes. For each normal we fixed the component of largest absolute value in its starting vector. The SLSQP search allowed a safety margin in the thresholds. Four runs used a radius of 0.017 in each variable and the next 22 used 0.026. From the last series we took the best set that passed the numerical feasibility check. We multiplied the normalized coefficients by $10^7$ and rounded them to integers. The numerical search supplies only a candidate. The [seven integer equations and verifier](../../experiments/evolution/concentration.py) suffice to reproduce the lower bound.

| Quantity | Approximate value | Lower threshold |
|---|---:|---:|
| $\ell/L$ | 0.02001524909 | 0.02 |
| $A_{\min}/L^2$ | 0.02710052957 | 0.01 |
| $V/L^3$ | 0.01001999517 | 0.01 |
| $\mathcal C$ | 99.527676129 % | — |

The pair 124–145 realizes the diameter, the shortest edge joins 016 and 056, and face 6 has the smallest area. The angular defects at 012 and 045 are approximately 0.054711 and 0.038467 radians.

We use rational arithmetic to check intersections of triples of planes, the gluing, simplicity of the faces, all pairwise contacts, signs of angular defects, containment in the tetrahedron and the three thresholds. For angles we divide the smaller of $\|u\times v\|,|u\cdot v|$ by the larger. We obtain two rational bounds on the square root using the integer square root. After reducing the arctangent argument to $[-1/2,1/2]$, we use consecutive partial sums of the alternating series and round outward. For $\pi$ we use Machin's formula. The verified fraction lies strictly between $0{,}99527676128$ and $0{,}99527676129$.

From the repository root, with no external Python packages

~~~sh
go test -count=1 -v -run 'TestFaceCycles|TestDeformation|TestCurvature' ./cmd/szilassi
python -B -m experiments.evolution.concentration
python -B -m unittest experiments.evolution.test_concentration
~~~
