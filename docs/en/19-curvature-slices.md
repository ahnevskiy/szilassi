# 19. Sections of the solid and a joint bound on two angular defects

**English** · [Русский](../19-curvature-slices.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Verification program](../../experiments/evolution/check_slices.py)

We use the strict class and finite verification of labellings from notes 05 and 13, together with sections 1–3 of [Two vertices of positive curvature and common normals](16-curvature-cones.md). There has been no external review.

## Result

Set $L=1$ after normalization. Let $\varepsilon$ denote the shortest edge length, $\nu$ the volume of the solid and $\Delta$ six times the volume of the hull tetrahedron. Let

$$
0<d_*\le\min\{6\nu,3/50\},\qquad
0<e\le\min\{\varepsilon,d_*/3\},\qquad
\rho=\sqrt3/2,\qquad
J=\frac{1}{3/8+4d_*^2/3}.
$$

Then for the two non-extreme vertices of positive curvature

$$
\boxed{K_P+K_Q\ge J\frac{2d_*e}{\rho}.} \tag{1}
$$

For thresholds $\varepsilon\ge1/50$ and $\nu\ge1/100$ we can take $d_*=3/50$ and $e=1/50$. We obtain

$$
J=\frac{5000}{1899},\quad
K_P+K_Q\ge\frac{8}{633\sqrt3},\quad
\mathcal C<\frac{633\sqrt3\,\pi}{1+633\sqrt3\,\pi}.
$$

In particular, $\sup\mathcal C<99{,}970976\,\%$ after outward rounding. When passing from a single model to the supremum the bound with the exact expression is non-strict. This result requires no area threshold. For the same thresholds [Note 24](24-curvature-bound.md) gives a stronger bound.

The key constraint comes from the length of edge $034$–$346$ after selecting one of the two labellings. It bounds from above the fraction of volume occupied by the solid in the part of the tetrahedron near vertex $235$. In the rest we use either a second section or a lower bound on the angular defect in terms of the angular separation between two sections.

## 1. Labelling and special positions

We use the following notation.

| Symbols | Vertices |
|---|---|
| $A,B,C,D$ | $124,145,235,256$ |
| $P,R,U,Q,S,T$ on face 0 | $012,023,034,045,056,016$ |
| $G,X,E,Y$ | $135,136,246,346$ |

Each of the four extreme vertices corresponds to the unit vector with the matching label in barycentric coordinates $(a,b,c,d)$. All coordinates are nonnegative. Off $AB$ write

$$
q=d/(c+d),\qquad W(q)=(1-q)C+qD.
$$

Strictness of the embedding precludes any other vertex on edge $AB$. Planes 2 and 5 are given by $b=0$ and $a=0$. Planes 1 and 4 pass through $AB$ and are given by $q=u$ and $q=v$ after multiplication by $c+d$. Plane 0 has equation

$$
a+kb=\gamma c+\delta d,\qquad k,\gamma,\delta>0,\qquad
f(q)=\gamma(1-q)+\delta q.
$$

By the labelling in section 2 of note 13,

$$
0<u<v<1,\qquad u<r=q(R)<v,\qquad u<\sigma=q(S)<v.
$$

To check the two inner inequalities it suffices to match all 98 signs against the reference. In the reference $u=1/4,\ v=3/4,\ r=\sigma=1/2$. We use the sides of planes 1 and 4 occupied by $R,S$.

[Section 1 of note 15](15-curvature-domain.md) proves that no extra incidence with a fourth plane is possible in a strict realization. The sections and volumes below refer to the original embedded solid.

The permutation $(1\ 4)(2\ 5)(3\ 6)$ interchanges the members of each pair $A,B$, $C,D$, $P,Q$, $R,S$, $T,U$, $G,E$ and $X,Y$. It sends $q$ to $1-q$ and $k$ to $1/k$. Choose the labelling with $k\le1$. We do not fix the relative order of $\gamma,\delta$. In particular, the edge $UY$ used below corresponds to the original edge $TX$ under the second labelling.

## 2. Sections near vertices $C,D$

Plane 3 passes through $C,R,G$ and plane 6 through $D,E,S$. Their equations have the form

$$
F_3:\ d=l a+m b,\qquad F_6:\ c=i a+j b,\qquad l,m,i,j>0.
$$

Indeed, $R$ lies in $b=0$ and $G$ in $a=0$. The coordinates $a_R,b_G$ are nonzero by noncollinearity of the rays to $R,G,D$ at $C$. Hence $l=d_R/a_R>0$ and $m=d_G/b_G>0$. Likewise, at $D$ we use the rays to $E,S,C$.

The plane for a given $q\in(0,1)$ cuts the hull in the triangle $ABW(q)$. Coordinates in that triangle are $(a,b)$ with $a,b\ge0$ and $a+b\le1$. Set

$$
\alpha_q=\frac q{q+l},\quad \beta_q=\frac q{q+m},\qquad
\widehat\alpha_q=\frac{1-q}{1-q+i},\quad
\widehat\beta_q=\frac{1-q}{1-q+j}.
$$

For $0<q<u$ the section of the solid, apart from possible points on $AB$, is contained in the triangle

$$
(1-a-b)q\ \ge\ l a+m b. \tag{2}
$$

To see this in detail, for $P,T,G,X$ the parameter equals $u$, and for $U,Q,E,Y$ it equals $v$. For $R,S$ it lies strictly between them. The only vertex with parameter below $q$ is $C$. The linear function $d-q(c+d)$ vanishes on $AB$. Away from $AB$ it changes sign on the edges $CR,CG,CD$ and no others. On a segment the sign change uniquely determines the intersection point.

In face 3 we obtain the segment between the intersections with $CR,CG$. In faces 2 and 5 we obtain the segments from these points to $W(q)$, as well as the points $A,B$, respectively. These are precisely the segments determined by the two transverse intersections of the line with the boundary of a simple face. At $A$ in face 2 and at $B$ in face 5, both neighboring vertices lie on the same side of the line and the angle is convex by extremality, leaving only an isolated contact. In faces 1 and 4 the common line with the cutting plane is the line $AB$. Its entire intersection with the hull is already the edge $AB$. The remaining faces give no section.

Thus the section of the surface consists of the boundary of the triangle with vertices $(0,0),(\alpha_q,0),(0,\beta_q)$ and the separate segment $AB$. Outside this triangle and segment all points of the plane belong to a single unbounded component of the complement. The interior of the bounded solid cannot meet this component because from any such point one can escape to infinity in the plane without crossing the surface. The triangle lies on the same side as $W(q)$ relative to the line $F_3$ and is given by (2). This inclusion suffices for the bound.

For $v<q<1$ the only vertex with parameter above $q$ is $D$. The three transverse intersections are on $DE,DS,DC$. In faces 6, 2 and 5 we obtain the three sides of the triangle with vertices $(0,0),(\widehat\alpha_q,0),(0,\widehat\beta_q)$. As above, the section of the solid away from $AB$ lies in this triangle, on the same side as $W(q)$ relative to $F_6$.

$$
(1-a-b)(1-q)\ \ge\ i a+j b. \tag{3}
$$

In the middle region $u\le q\le v$ we use the entire triangle $ABW(q)$.

## 3. Volume fraction

Relative to the volume of the tetrahedron the density in coordinates $(a,b,q)$ is $6(1-a-b)$ since $d=q(1-a-b)$. Its integral over the full triangle in $(a,b)$ equals one for every $q$. In the region $q<u$ from (2) we first integrate with respect to $q$. The upper bound on the volume fraction is

$$
6\iint_{a,b\ge0,\ a+b\le1}
[u-(u+l)a-(u+m)b]_+\,da\,db
=u\alpha_u\beta_u.
$$

Here $[x]_+=\max(x,0)$. The last equality follows by substituting $(a,b)=(\alpha_u x,\beta_u y)$ and integrating $1-x-y$ over the unit simplex. Similarly (3) gives $(1-v)\widehat\alpha_v\widehat\beta_v$. Writing $s=v-u$, we obtain

$$
\frac{6\nu}{\Delta}
\le s+u\alpha_u\beta_u+(1-v)\widehat\alpha_v\widehat\beta_v. \tag{4}
$$

## 4. What the short side of face 4 tells us

Set

$$
t=\frac{k+f(v)}{1+f(v)}\le1,\quad
a_0=\frac{f(v)}{1+f(v)},\quad
b_0=\frac{f(v)}{k+f(v)},\qquad a_0=t b_0\le t.
$$

In the plane $q=v$ the line of face 0 is given by $a+t b=a_0$. We will show that the segment of face 6 in triangle $ABW(v)$ lies entirely in $a+t b<a_0$.

At $S$ we have $j=k(1-\sigma)/f(\sigma)$. The function $(1-q)/f(q)$ is strictly decreasing, so

$$
j f(u)< k(1-u),\qquad j f(v)> k(1-v).
$$

In the plane $q=u$ the line of face 0 cuts the triangle in a segment from $P$ to a point on $BW(u)$ with $b=f(u)/(k+f(u))$. At the right endpoint of the segment $c-i a-j b>0$ by the first of the two inequalities. Inside the segment lies $T$, where this function vanishes. Indeed, $T\ne P$, and coincidence with the right endpoint would contradict the positive sign there. Hence the sign at $P$ is negative, that is, $i f(u)>1-u$. The same monotonicity gives $i f(v)>1-v$.

Thus $\widehat\alpha_v<a_0$ and $\widehat\beta_v<b_0$. This gives the required inclusion for the entire segment of face 6. In particular,

$$
\widehat\alpha_v\widehat\beta_v\le t,\qquad
a_Y+t b_Y<a_0.
$$

Write $\alpha=\alpha_v$ and $\beta=\beta_v$. The points $U,Y$ lie on the segment

$$
\frac a\alpha+\frac b\beta=1
$$

in the plane $q=v$. From $l=r/f(r)$ and strict increase of $q/f(q)$ we have $l<v/f(v)$, so $\alpha>a_0$. At $U$ the function $a+t b$ equals $a_0$ and $a_U>0$ since $U\ne Q$. Hence $t\beta<a_0<\alpha$. This function increases with $a$ along the segment, and $a_Y<a_U$.

The whole segment has length at most one. The distance $UY$ equals the segment length multiplied by the difference in affine parameters, giving

$$
e\le |UY|
\le\frac{a_U-a_Y}{\alpha}
\le\frac{a_U}{\alpha}
=\frac{a_0-t\beta}{\alpha-t\beta}
\le\frac{t(1-\beta)}{\alpha-t\beta}.
$$

Multiplying by the positive denominator and using the maximum of a quadratic function gives

$$
\alpha_u\beta_u\le\alpha\beta
\le\frac te\bigl(\beta-(1-e)\beta^2\bigr)
\le\frac{t}{4e(1-e)}. \tag{5}
$$

This constraint rules out simultaneously filling the hull volume and having an excessively small $t$ when the middle region is narrow. Write

$$
\lambda=\Delta/d_*\ge1,\qquad W_*=\lambda t/e,\qquad c_*=4(1-e).
$$

Since $e\le1/50$, we have $t\le t/(4e(1-e))$. Substituting (5) into (4) gives

$$
\frac1\lambda\le s+(1-s)\frac{W_*}{c_*\lambda}.
\tag{6}
$$

## 5. Contribution between the two sections

We use the cones from [Two vertices of positive curvature and common normals](16-curvature-cones.md). To distinguish the labels $G,X,Y$ from the vector notation we write

$$
B_q=(A-W(q))\times(B-W(q)),\quad
N=-B_u,\quad B'=B_v,\quad
C'=(A-C)\times(D-C),\quad D'=(B-C)\times(C-D).
$$

In this notation $N+B'+s(C'+D')=0$. Set

$$
M=\gamma-\delta,\quad p=\frac M{1+f(u)},\quad h=\frac{k+f(u)}{1+f(u)},
\quad \mu=\frac1t,\quad
G_*=D'+pN+hC',\quad F_*=C'-\frac M{k+f(v)}B'+\mu D'.
$$

The vectors $F_*,G_*$ are positive multiples of each other. At $P$ the spherical triangle is defined by the rays $(N,C',G_*)$, and at $Q$ by the rays $(B',D',F_*)$. Although $M$ may be negative, for $k\le1$ we still have

$$
-B'=(1-sp)N+s(1-h)C'+sG_*,
\qquad
1-sp=\frac{1+f(v)}{1+f(u)}>0,\qquad h\le1 .
$$

Consequently, $-B'$ lies in the first cone. In the derivation of formulas (5) and (6) in the note on normals, only this inclusion and $\mu\ge1$ matter. In particular,

$$
\begin{aligned}
t\ge1/2 &: \qquad K_P+K_Q\ge\Delta/\rho,\\
t\le1/2 &: \qquad K_P+K_Q\ge(2\Delta/\rho)t+(1-2t)K_P .
\end{aligned} \tag{7}
$$

For a lower bound on $K_P$ we use the triangle $(N,C',-B')$ contained in its spherical triangle. The absolute determinant is $s\Delta^2$ by the identity for $N+B'$ and the dual basis formula. By the inscribed tetrahedron argument,

$$
K_P\ge \frac{s\Delta^2}{2|B_u||B_v||C'|}. \tag{8}
$$

It remains to bound the product of three areas.

## 6. Three faces of the tetrahedron

Consider any three outward normal vectors to faces of the tetrahedron $ABCD$, each of length twice the face area. All their norms are at most $\rho$. If $\Delta\le1/5$, the product of the three norms is at most

$$
\rho(1/4+\Delta^2). \tag{9}
$$

Indeed, for any pair $\mathbf n_1,\mathbf n_2$ we have

$$
|\mathbf n_1+\mathbf n_2|\le1,\qquad
|\mathbf n_1\times\mathbf n_2|\le\Delta.
$$

For a common edge $AB$ the normals with consistent outward signs have the form $\pm(B-A)\times(C-A)$ and $\mp(B-A)\times(D-A)$. The norm of their sum is $|(B-A)\times(C-D)|$ and the norm of their cross product is $\Delta|B-A|$.

Suppose one pair has nonnegative dot product and let $P_0$ be the product of its lengths. For $P_0\le\Delta$ we already have $P_0\le1/4+\Delta^2$. Otherwise,

$$
1\ge|\mathbf n_1+\mathbf n_2|^2
\ge 2P_0+2\sqrt{P_0^2-\Delta^2},
$$

which gives $P_0\le1/4+\Delta^2$ after squaring. If all three angles are obtuse, one of them is at most $120^\circ$, since otherwise the squared norm of the sum of the three unit directions would be negative. For this pair $P_0\le2\Delta/\sqrt3\le1/4$ when $\Delta\le1/5$. Multiplying the bound for the pair by $\rho$ gives (9).

The vectors $B_0,B_1,C'$ correspond to three different faces of the hull. We apply (9) to their norms. Since $B_q$ is affine in $q$ we have

$$
\frac{|B_u||B_v||C'|}{\rho^3}
\le 1-(1-Q_*)s,\qquad Q_*=\frac{1+4\Delta^2}{3},\qquad \Delta\le1/5. \tag{10}
$$

Indeed, on multiplying the upper bounds
$|B_u|\le(1-u)|B_0|+u|B_1|$ and $|B_v|\le(1-v)|B_0|+v|B_1|$, the coefficient corresponding to distinct endpoints is $(1-u)v+u(1-v)=s+2u(1-v)\ge s$. For distinct endpoints the normalized product is at most $Q_*$, and for identical endpoints at most one. When $\Delta>1/5$ we retain the general bound of one.

## 7. Final inequality

Let $R_*=(K_P+K_Q)/(2d_*e/\rho)$. If $t\ge1/2$, then $R_*\ge\lambda/(2e)\ge25>J$ by (7). Henceforth assume $t<1/2$. Write $P_*=|B_u||B_v||C'|/\rho^3$. From (7), (8) and $d_*\ge3e$ we have

$$
R_*\ \ge\ W_*+(1-2t)\frac{d_*}{3e}\frac{\lambda^2 s}{P_*}
\ \ge\ W_*+(1-2t)\frac{\lambda^2 s}{P_*}.
$$

If $W_*\ge J$, then (1) already follows. Thus from now on

$$
0<W_*<J\le8/3<c_*,\qquad
s\ge\frac{1-W_*/c_*}{\lambda-W_*/c_*}
$$

by (6). We will show that

$$
\frac{\lambda^2s}{P_*}\ge J(1-W_*/c_*). \tag{11}
$$

When $\Delta>1/5$ we have $\lambda>10/3$ and $P_*\le1$, so the left-hand side of (11) is at least $\lambda(1-W_*/c_*)$, as required. When $\Delta\le1/5$, apply (10) and the monotonic increase of $s/(1-(1-Q_*)s)$ in $s$. We obtain

$$
\frac{\lambda^2s}{P_*}
\ge
\frac{\lambda^2(1-W_*/c_*)}{\lambda-1+Q_*-Q_*W_*/c_*}
\ge
\frac{1-W_*/c_*}{(\lambda-2/3)/\lambda^2+4d_*^2/3}.
$$

Since $(\lambda-2/3)/\lambda^2\le3/8$ by $(\lambda-4/3)^2\ge0$, this proves (11).

Finally, $t=eW_*/\lambda\le eW_*$ and

$$
R_*\ge W_*+(1-2eW_*)J(1-W_*/c_*)
\ge J+W_*\left(1-J(2e+1/c_*)\right)\ge J .
$$

The last step uses $(8/3)(1/25+25/98)<1$. This proves (1). The bound on $\mathcal C$ follows from the upper bound $8\pi$ on the sum of the angular defects at the four extreme vertices.

## 8. Accompanying check

From the project root run `python -B -m experiments.evolution.check_slices`. The script checks rational models with both signs of $\gamma-\delta$ and both labellings. It verifies the formulas for sections, volume fractions, lengths and products of areas exactly. Decimal values of the angular defects serve as diagnostics. The continuous proof is independent of the completeness of the sample.
