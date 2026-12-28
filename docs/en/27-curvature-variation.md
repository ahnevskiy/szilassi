# 27. At least two thresholds must be active at a local maximum among strict realizations

**English** · [Русский](../27-curvature-variation.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Plane translations](25-curvature-slide.md) · [Checks](../../experiments/evolution/test_variation.py)

Normalize the diameter to one. Impose a lower bound of $1/50$ on each of the 21 edge lengths. Each of the seven face areas $A_j$ and the volume $V$ must be at least $1/100$. Among these **29 inequalities**, call an inequality active when equality holds. The distances defining the diameter are counted separately.

**Necessary condition.** At every local maximum of $\mathcal C$ among feasible strict realizations, at least two of these 29 inequalities are active. If exactly two are active, only the following **13 of the 406 unordered pairs** remain candidates.

| First | Second |
|---|---|
| $V$ | One of $PR,QS,PT,UQ,RC,SD,TX,UY,A_0,A_3,A_6$ |
| $A_3$ | $ST$ |
| $A_6$ | $RU$ |

A maximum here can be non-strict. The condition also applies to a global maximizer if a strict realization attains the supremum. We have not proved that any listed pair occurs at a maximum. Cases with three or more active constraints remain, as do boundary limits such as the one in [Note 17](17-curvature-peak.md). This is an internal argument awaiting external review.

The **two-threshold minimum** also holds at any limit of a maximizing sequence with no degenerate face angles, including limits with contacts. Under profile S without U for $k\le1$, a single active constraint requires volume equality and diameters involving all of $A,B,C$ (§7). The diameter pairs must pass the test in §7.3, and the gradient must lie in the wedge of §8.1. The list of 13 pairs concerns strict realizations only.

**For the value of the supremum**, if such a limit with profile S exists, we can always choose one with at least two active constraints. This reduction by sliding $S$ in §8.1 need not preserve which individual constraints are active.

## 1. Two opposing groups on face 0

Use the labelling and open parameter region of [Note 15](15-curvature-domain.md). In barycentric coordinates of the hull tetrahedron $A,B,C,D$ set

$$
F_0=a+kb-\gamma c-\delta d,\quad
F_3=d-la-mb,\quad F_6=c-ia-jb,\qquad
f(q)=\gamma(1-q)+\delta q.
$$

Planes 1 and 4 correspond to $q=d/(c+d)=u,v$. Planes 2 and 5 are $b=0,a=0$. Each equation $F_j=0$ above has positive sign on the local interior side. For face 0 this follows from [Note 25](25-curvature-slide.md). At $C$ and $D$ it follows by inspecting the edge $CD$.

For an outward translation $F_0=-h$, the following groups have strictly negative and strictly positive derivatives, respectively, by Note 25.

| Group | Lengths | Areas and volume |
|---|---|---|
| $-$ | $PR,QS,PT,UQ,RC,SD,TX,UY$ | $A_3,A_6$ |
| $+$ | $AP,BQ,RU,ST$ | $A_1,A_2,A_4,A_5,V$ |

**If $A_0$ is inactive, each group must contain an active constraint.** This remains true even if $GX,EY,XY$ are active. Indeed, if one group has no active inequality, an arbitrarily small translation gives both groups slack while preserving every angle. The nine lengths outside these groups are unchanged under **any** small change to plane 0. To conclude, it suffices to show that a small tilt of this plane can always improve $\mathcal C$.

At the four extreme vertices the edge directions stay fixed. Only $K_P+K_Q$ needs to decrease. By [Note 13](13-curvature-gap.md), each defect is the area of a spherical triangle of functionals nonnegative on the three outgoing rays. The generators are the unit normals to the incident faces with signs chosen to be nonnegative on these rays. Indeed, the rays form a basis and the generators are positive multiples of the dual vectors. The two triangles share the moving normal $n$ to plane 0 because $F_0(A),F_0(B)>0$. Their two fixed pairs are the normals of faces 1, 2 and faces 4, 5. All four fixed directions are distinct because every two face planes intersect along an edge.

Here is a local proof that the sum of those two areas has no minimum as a function of $n$. Order each triple of normals $(p,q,n)$ to have positive determinant. Take a common oriented stereographic chart in which all five directions have finite nonzero coordinates. Write $a',b',z$ for the coordinates of a triple, using the inverse map

$$
w\longmapsto (2\Re w,2\Im w,1-|w|^2)/(1+|w|^2).
$$

For the area $\Omega$, [Note 16, §2](16-curvature-cones.md) gives $\sin(\Omega/2)=\Im Z/|Z|$, where

$$
Z=1+p\cdot q+q\cdot n+n\cdot p+\mathrm i\det(p,q,n).
$$

Indeed $|Z|^2=2(1+p\cdot q)(1+q\cdot n)(1+n\cdot p)$. Both $\Omega/2$ and $\arg Z$ are in $(0,\pi)$. Locally $\Omega/2$ equals $\arg Z$ or $\pi-\arg Z$ with a fixed choice. Both functions are real analytic by independence of the rays, and the product of the two differences vanishes identically, so one difference vanishes identically on a connected small disk. Substitution in $Z$ gives

$$
Z=\frac{4(1+\overline{a'}b')(1+\overline{b'}z)(1+\bar z a')}
{(1+|a'|^2)(1+|b'|^2)(1+|z|^2)}.
$$

Up to a constant, the argument is that of $(1+\overline{b'}z)/(1+\overline{a'}z)$. Thus half the sum of the defects is locally a constant plus the argument of a product of two such fractions or their inverses. This rational function is nonconstant because its four zeros and poles together are distinct. Its argument has no local minimum. For example, take a local complex logarithm. The imaginary part of the first nonconstant Taylor term takes both signs on every small circle, and along those two fixed radial directions it dominates all higher terms for small enough radii. Arbitrary nearby normals are available by strictness. This proves the assertion.

This proof also gives a finite choice of tilt directions. The rational function has numerator and denominator of degree at most two. Subtracting its value at the center gives a zero of order at most two, which is also the order of the first nonconstant term of the logarithm. On five equally spaced directions the imaginary parts of this term sum to zero and cannot all vanish. Thus on every sufficiently small circle at least one of the five tilts decreases the sum of the defects.

## 2. Four tilts

Increasing **any one** of $l,m,i,j$ strictly improves $\mathcal C$. For example, at $C$ the rays are in the directions

$$
A-C+l(D-C),\quad B-C+m(D-C),\quad D-C.
$$

Increasing $l$ or $m$ strictly expands the cone of nonnegative functionals, adding an open patch on the sphere as in Note 25. At the other five positive vertices all edge directions are fixed. In particular $G$ moves, if at all, along the fixed line $BG$. The change $i,j$ at $D$ follows by the permutation $(1\ 4)(2\ 5)(3\ 6)$, which exchanges $A,B$ and $C,D$, $P,Q$, $R,S$, $T,U$, $G,E$ and $X,Y$. The tetrahedron remains fixed.

**Each row of this table must contain an active constraint.** We list possible blockers of an increase. We make no sign claim for the quantities listed.

| Parameter | Lengths | Areas and volume |
|---|---|---|
| $l$ | $RC,RU,UY,GX,EY,XY$ | $A_2,A_3,A_4,V$ |
| $m$ | $CG,RU,UY,GX,EY,XY$ | $A_3,A_4,A_5,V$ |
| $i$ | $ED,ST,TX,GX,EY,XY$ | $A_1,A_2,A_6,V$ |
| $j$ | $SD,ST,TX,GX,EY,XY$ | $A_1,A_5,A_6,V$ |

For $l$ only $R,U,X,Y$ move, and for $m$ only $G,U,X,Y$ move. Apart from the listed lengths, the only changing lengths are $PR,UQ,TX$ in the first case and $BG,UQ,TX$ in the second. Each increases along a fixed line because the fixed endpoint has $F_3<0$ and the moving one moves into $F_3>0$ in the old coordinates. The displacement of plane 3 toward $F_3>0$ is proportional to $a$ or $b$ to first order.

On faces 0, 1 and 6 the common sides with face 3 are $RU,GX,XY$. The local inner side of each of these three polygons at that edge is $F_3<0$. Use the convex corners $R,G,X$ respectively and the adjacent points $P,B,T$ on that side, as in the [turn table](18-curvature-angles.md). Each polygon gains a strip with positive first variation of area since the moving coefficient is positive in the relative interior of the side. Face 5 stays fixed for $l$, and face 2 for $m$. This proves the first two rows, and the permutation gives the others.

## 3. Translations of planes 3 and 6

Write the three translations as

$$
F_0=-h,\qquad F_3=x,\qquad F_6=y.
$$

All directions and defects are unchanged. Points $A,B$ stay fixed, and $C,D$ move to $(1-x)C+xD$ and $(1-y)D+yC$. For small $x,y\ge0$ the diameter cannot increase. Scaling back to unit diameter therefore preserves all lower bounds reached in these moves. If every threshold has slack, an improving tilt from §2 is available.

For $h=0$ each inward translation increases $A_0$ by the strip argument in §2 and its symmetric counterpart. Increasing $x$ alone increases $GX$. Indeed in the plane $q=u$ write

$$
L=u+l,\quad M=u+m,\quad I=1-u+i,\quad J=1-u+j .
$$

Here $MI-LJ>0$ because $l(1-u)<iu$ and $j u<m(1-u)$. The equations for $X$ are $La+Mb=u-x$ and $Ia+Jb=1-u-y$. The derivative of its coordinate $a_X$ with respect to $x$ is $J/(MI-LJ)>0$. The length $GX$ is proportional to $a_X$ since $a_G=0$ and the direction is fixed. Similarly $y$ increases $EY$.

The length $XY$ is multiplied by

$$
1+\frac{(i-j)x+(m-l)y}{mi-jl}.
$$

Indeed, the signed length is affine in $x,y$ because the endpoints are intersections of translated planes with fixed normals. It vanishes when the line of planes 3 and 6 passes through a point of the line $AB$, where $c=d=0$ and $a+b=1$. Substituting $x=-la-mb$, $y=-ia-jb$ gives exactly the zero line of the displayed factor. Here $mi>jl$ by the strict domain conditions, so at least one of $i-j,m-l$ is positive. One inward translation thus increases $XY$.

Consequently, if the only active inequalities are $A_0$ and one of $GX,EY,XY$, a translation makes both slack. None of these pairs can support a local maximum.

## 4. Incompatible areas

Use signed pyramids over the faces, with apex $D$. In the sum $3V$ each face contributes its area times the signed distance from $D$ to its plane, positive on the local inward side. This identity follows by summing oriented triangle determinants, also for concave faces. At $D$ the distances for faces 2, 5 and 6 vanish. Those for 0 and 4 are negative, and those for 1 and 3 positive. Near the common edge $AB$ the inward side of face 4 is $q<v$ and that of face 1 is $q>u$ by the convex corners at $A$. All distances are at most one in absolute value. Thus

$$
A_1+A_3>3V\ge 0.03,\qquad A_4+A_6>3V\ge 0.03,
$$

where the second inequality uses apex $C$. Each of these area pairs cannot be simultaneously active.

## 5. Increasing $TX$ while keeping $RU$ and increasing $A_4$

Continue with the notation of §3. In the plane $q=u$ let $\alpha=1+f(u)$ and $\beta=k+f(u)$. Then $F_0=\alpha a+\beta b-f(u)$. Write

$$
(L,M)=p(\alpha,\beta)+r(I,J).
$$

We have $p=(MI-LJ)/(I\beta-J\alpha)>0$. Indeed $i f(u)>1-u$ and $j f(u)<k(1-u)$ give $I/\alpha> (1-u)/f(u)>J/\beta$. The point $T$ satisfies $F_0=-h,F_6=y$. Thus $F_3(T)$ changes by $ph+ry$. Since $F_3(T)<0$ initially and $F_3(X)=x$ after translation, the increase in $TX$ is a fixed positive multiple of $x-ph-ry$.

If $r<0$, increase $y$ alone. The length $RU$ is unchanged. The area $A_4$ increases along side $EY$ since the interior lies in $F_6<0$ by the convex corner $E$ and its neighbor $A$.

If $r\ge0$, take $x>0$, $y=0$ and $h=x(1+f(v))/(v+l)$. Then

$$
p\le \frac{u+l}{1+f(u)}<\frac{v+l}{1+f(v)}.
$$

The second inequality follows by differentiating $(q+l)/(1+f(q))$ and using $l\delta<1$ from $l f(v)<v$. Hence $TX$ increases. Both $R,U$ translate by $x(W(v)-A)/(v+l)$ with $W(v)=(1-v)C+vD$. Substitution gives the prescribed changes in $F_0,F_3$ while preserving $b$ and $d-v(c+d)$. Thus $RU$ is unchanged.

To check $A_4$, work in coordinates $a,b$ in the plane $q=v$, where the physical area has a constant positive conversion factor. The side $UQ$ moves toward smaller $a$ by $h/(1+f(v))=x/(v+l)$ at each fixed $b$, adding area. The side $UY$ moves by the same amount, removing area. The interior sides are $F_0>0$ and $F_3>0$ by the corners $Q,Y$ and adjacent points $B,E$. The first variation of coordinate area is therefore

$$
\frac{x}{v+l}\big[(b_Q-b_U)-(b_Y-b_U)\big]>0.
$$

Indeed $b_U<b_Y<b_Q$. On the line $F_3=0$ at $q=v$, setting $b=0$ gives $a=v/(v+l)>f(v)/(1+f(v))$ by $l f(v)<v$. Thus $F_0$ is positive there, zero at $U$ and negative at $Y$. By linearity $b_U<b_Y$. Also $F_0(Y)<0$ and $a_Y>0$ give $b_Y<b_Q$.

Hence the pair $TX,A_4$ can be made slack. For the pair $TX,RU$, follow the translation by an increase of $i$ as in §2, which leaves $RU$ fixed. The same reasoning excludes $UY,A_1$ and $UY,ST$ by symmetry.

## 6. Rotating a plane about AB

For $k\le1$, increasing $u$ alone strictly increases $\mathcal C$. The rays $AP,BG$ turn towards $AE,BQ$ respectively, since $W(u)$ moves towards $W(v)$. Hence the two cones of nonnegative functionals at $A,B$ strictly expand. Directions at $C,D,Q$ are unchanged. At $P$, the plane 1 functional is $d-u(c+d)$, positive on the ray $PR$ and zero on $PA,PT$. Increasing $u$ slightly makes it positive on $PA$ and nonnegative on $PT$ because

$$
(c+d)_T-(c+d)_P=\frac{(k-1)b_T}{1+f(u)}\le0 .
$$

The other two generators are unchanged. Thus the new cone at $P$ lies strictly inside the old one in the sense of proper inclusion, and the difference contains an open patch. In particular $K_P$ decreases.

This gives one more row that must contain an active constraint. At $k=1$ both rows apply.

| Change | Lengths | Areas and volume |
|---|---|---|
| Increase $u$ for $k\le1$ | $AP,PR,PT,TX,ST,GX,BG,XY$ | $A_0,A_1,A_2,A_5,A_6,V$ |
| Decrease $v$ for $k\ge1$ | $BQ,QS,UQ,UY,RU,EY,AE,XY$ | $A_0,A_2,A_4,A_5,A_6,V$ |

Indeed only $P,T,G,X$ move in the first row. The length $CG$ increases along a fixed line because $b_G=u/(u+m)$ increases. Face 3 gains area along $GX$ since its interior lies on the side $q<u$ by the convex corner $G$ next to $C$. Face 4 stays fixed. The second row follows by symmetry.

## 7. Limits with distinct planes

Consider a convergent subsequence of a maximizing sequence in the compact parameters of [Note 15, §3](15-curvature-domain.md). Suppose the planes remain distinct. The parameters are finite with $0<u<v<1$ and $k>0$. Use the [angle profiles](18-curvature-angles.md), and write

$$
D_i=iu-l(1-u),\qquad D_m=m(1-v)-jv.
$$

These are nonnegative in the limit. Equality corresponds to $X\in CR$ and $Y\in DS$, respectively. We apply the variations to the original strict models. We choose a fixed small increment so that the gain in the limiting fraction is positive. All constraints with slack in the limit then hold sufficiently far along the sequence. For active constraints we must additionally check that the change preserves feasibility.

**Empty angle profile.** Both $\gamma,\delta$ are positive, and $u<q(R),q(S)<v$. Indeed equality at either outer endpoint would force an edge of zero length or event T or U of the angle table. The conditions $D_i,D_m\ge0$ do not involve plane 0. Thus the translations and tilts in §1 are available with a uniform small radius. All signs in the two groups remain strict. In particular $F_0(X),F_0(Y)<0$ even at contacts, since $X,Y$ then lie inside $CR,DS$ respectively. The strict inequalities for the six edges of face 0 follow from the same table in Note 25 using the strict bounds on $q(R),q(S)$. The nine lengths outside the groups are preserved exactly on each model. The ray triples at $P,Q$ remain independent by Note 15. The argument in §1 therefore still requires both groups to have active constraints if $A_0$ is inactive.

The rows for $m$ and $i$ in §2 also remain necessary. Increasing either coefficient relaxes its contact condition and preserves the other. The unchanged and increasing quantities stay feasible on the original sequence by §2. The increase of the extreme defect remains strict in the limit since the tetrahedron has positive volume. In particular $A_0$ cannot be the only active constraint. This proves that **at least two thresholds are active even with contacts in the empty profile**.

**Profile S without U, in the labelling $k\le1$.** This includes the possible contact $D_i=0$. If only one of the 29 inequalities is active, it must be **volume**, and **each of $A,B,C$ must be a diameter endpoint**. In particular at least two of the six hull distances equal one.

Indeed $\delta=0$, $j=k/\gamma$, $u<q(R)<v$ and $u\le q(S)<v$. We have $D_m>0$. Otherwise $Q$ would lie on plane 3 and coincide with $U$, since the two traces of planes 0 and 3 at $q=v$ are distinct by $q(R)<v$. The variations increasing $m$ or $i$ remain available, preserving the parameter $q(S)$ on each strict model. The $u$ variation in §6 is also available provided $q(S)>u$. Here this last inequality is strict. Indeed $S$ lies on $BW(q(S))$ and $T$ on $BW(u)$ with $a_T=0$ and $c_T=j b_T$. The same equations at $S$ would give $S=T$ if $q(S)=u$. The signs in §6 hold on the sequence by taking the labelling $k\le1$ there. Alternatively, if only the limiting $k$ equals one, the strict gain in the limit suffices since the length and area tests do not depend on $k\le1$. Intersecting these three rows leaves just $V,GX,XY$.

### 7.1. Two improving rotations

Set $s=v-u$, $W(q)=(1-q)C+qD$ and use the inward affine functionals

$$
n_1=d-u(c+d),\qquad n_4=v(c+d)-d.
$$

Consider either of the following changes with $0<\epsilon<s$ sufficiently small, using the original barycentric coordinates.

$$
n_4\longmapsto n_4+\epsilon a,\qquad
n_1\longmapsto n_1+\epsilon b .
$$

In the first case the spherical triangle at $Q$ strictly shrinks. Its generators are the gradients of $F_0,n_4,a$, so the new second generator lies strictly between the former second and third rays. At $P,C,D$ the corresponding cones stay fixed. For the second change use $P$ and the gradients of $F_0,n_1,b$ instead. Both triples stay independent at the S limit by Note 15. Thus the loss in $K_P+K_Q$ persists there.

For the other two vertices use $AP,AE$ directed towards $W(u),W(v)$ and likewise $BG,BQ$. The sum $K_A+K_B$ equals the spherical area of the set of unit directions $\omega$ satisfying

$$
\min(\omega\cdot A,\omega\cdot B)\le
\min(\omega\cdot W(u),\omega\cdot W(v)).
$$

Indeed the two cones select the respective minimum on the left, sharing at most a great circle of ties. For the first change, $B,C,D,W(u),W(v)$ stay fixed and $A$ moves to $W(u)+s(A-W(u))/(s-\epsilon)$. If $A$ realized the minimum for a direction in the set, its scalar product can only decrease. Otherwise $B$ suffices. For the second change $B$ extends from $W(v)$ in the same manner. Hence $K_A+K_B$ cannot decrease. Either change strictly improves $\mathcal C$. Adding a constant to the changed functional leaves all angles unchanged for small admissible changes.

**Uniform validity near S.** These rotations, as well as shifts of plane 4, work with a fixed sufficiently small step on the original sequence. In fact the only dependent vertex triple at the limit is 056, by §2 of Note 18. It is untouched, and $S$ itself stays fixed. All determinants of four planes nonzero at the limit keep their signs. By the extra incidence table of [§ 22.3](22-curvature-contacts.md), the only quadruples with zero determinant contain 056 or are 1236 in case $D_i=0$. For those containing 056 the sign on strict models stays unchanged since the fourth plane has a nonzero value at $S$ in the limit. For 1236, adding $\epsilon b$ to $n_1$ adds a multiple of row 2. Hence that determinant is preserved exactly. This argument also applies with the entire interval of intermediate steps. The other vertex triples remain independent with finite intersections. The no-contact argument of §2 of Note 15 therefore preserves strict embedding along each short path.

### 7.2. Applying these changes

* If only $GX$ is active, use $n_4+\epsilon(a-1)$. The angle gain is the first one above. Both $G,X$ stay fixed, and the only hull vertex to move is $B$, which travels a fraction $\epsilon/s$ of the way to $W(u)$. The diameter cannot increase.
* If only $XY$ is active, translate to $n_4+\epsilon$. The points $A,B$ extend from $W(u)$ by the same factor $1+\epsilon/s$. The diameter grows by at most this factor because the inverse dilation brings $C,D$ into $CD$. The point $X$ stays fixed, and $Y$ moves along $XY$. Its distance to $X$ increases by the factor $1+\epsilon/[s(1-a_X-b_X)]$, since $n_4(X)=s(1-a_X-b_X)$. This factor is strictly larger even at the limit, because $0<a_X+b_X<1$ by the trace of plane 3. Thus there is slack after normalization. A further small increase of $i$ improves the fraction. Indeed the contact at $X$ can only open, since the translation did not affect planes 1, 2, 3, 6.
* If only $V$ is active, the first rotation in §7.1 increases volume and leaves the diameter fixed whenever $A$ is not a diameter endpoint. The second does the same if $B$ is not an endpoint. The first variation of volume is the integral of $a/\|\nabla n_4\|$ over face 4 or of $b/\|\nabla n_1\|$ over face 1. Both are positive on strict models, by nonnegativity in the hull and positivity in the relative interior. This sign holds throughout the small motion.

Finally, when only $V$ is active and $C$ is not a diameter endpoint, translate plane 3 as in §3. In the new hull $C'=(1-x)C+xD$ the plane parameters become

$$
u'=\frac{u-x}{1-x},\quad v'=\frac{v-x}{1-x},\quad
(l',m',i',j')=\frac{(l+x,m+x,i,j)}{1-x}.
$$

In particular $(1-x)^2 D_i'=D_i-x(i+1-u)$, so $x<0$ is available even at $D_i=0$. The point $S$ stays fixed, and the strict inequalities at $R$ persist. A small fixed $x<0$ preserves the diameter and increases volume by the prism argument in Note 25. An increase of $i$ then improves the fraction. This completes the proof for S.

### 7.3. A test on the diameter pairs when only volume is active

The following additional restriction applies to the remaining single-threshold case of §7.2. At the limit define

$$
p_3=\frac{A_3}{3V\|\nabla F_3\|},\qquad
p_6=\frac{1}{3V}\left(\frac{A_6}{\|\nabla F_6\|}-\frac{\gamma A_0}{\|\nabla F_0\|}\right).
$$

For each diameter pair $J$ among $A,B,C,D$ set $s_J=(C-Z)\cdot(C-D)$ if $J=CZ$, and zero otherwise. Similarly set $t_J=(D-Z)\cdot(D-C)$ if $J=DZ$, and zero otherwise. We obtain

$$
\boxed{\quad p_3 x+p_6 y\ \ge\ \min_J(s_Jx+t_Jy).\quad}
$$

When $D_i>0$ this holds for all real $x,y$. When $D_i=0$ it holds for $uy\ge(1-u)x$.

To prove this, use parallel translations $F_3=\tau x$, $F_6=\tau y$, $F_0=-\tau\gamma y$ with small $\tau>0$. On each original strict model use its own $\gamma$. The vertex $S$ moves **exactly** to $(1-\tau y)S+\tau y C$. This follows by substitution in the three equations for 056. Thus the vanishing determinant of the three normals in the limit causes no discontinuity. The three normals are unchanged, and the fourth plane in any quadruple containing 056 stays off $S$ as in §7.1.

At $X$ the equations of §3 give

$$
b_X(\tau)=\frac{D_i+\tau[(u+l)y-(1-u+i)x]}{(u+m)(1-u+i)-(u+l)(1-u+j)}.
$$

At $D_i=0$ we have $(1-u+i)/(u+l)=(1-u)/u$. With strict inequality in the condition on $x,y$, the numerator therefore stays positive along all strict approximations of sufficiently large index. This preserves the sign for 1236. The other nonzero determinants are covered by §7.1. We can first use such directions and pass to equality by continuity.

Angles are unchanged. The derivative of the volume divided by its original value, in the limit, is $-3(p_3x+p_6y)$ by the three signed prism volumes. Equivalently differentiate first on strict models and then take the limit. The functions are cubic polynomials in $\tau$ with converging coefficients, since all vertices move affinely with bounded velocities. The vertices $C,D$ have velocities $x(D-C),y(C-D)$, while $A,B$ stay fixed. Thus the right derivative of the limiting diameter is $-\min_J(s_Jx+t_Jy)$. If the boxed inequality failed, a small fixed step would give a strict gain in normalized volume in the limit and then along the sequence. With this slack one could increase $i$, improving the fraction as in §7.2.

In particular $0<p_3\le1$ and $p_6\ge0$, by taking $(-1,0)$ and $(0,1)$ and using $0\le s_J,t_J\le1$. If $D_i>0$ and $p_6>0$, then **$D$ must also be a diameter endpoint**, by taking $(0,-1)$. If only $AB,CD$ are diameters, the test at $(-1,1)$ gives $p_6\ge p_3$, with equality when $D_i>0$. These conditions do not rule out profile S in general.

## 8. A prescribed direction for twelve of the thirteen pairs

Let $G_0$ be the spherical gradient of $K_P+K_Q$ with respect to the unit normal $n$ from §1, the other planes being fixed. Identify its tangent plane with the vector plane parallel to face 0. For every pair in the opening table **except the pair $V,A_0$**, a strict realization at a local maximum must satisfy

$$
G_0=\lambda(Z_+-Z_-),\qquad \lambda>0.
$$

Take the point $Z_+$ for the active constraint of group $+$ and $Z_-$ for that of group $-$. Here is how to find the points.

| Constraint | Point on plane 0 |
|---|---|
| $V$ | Area centroid of face 0 |
| $RC,SD,TX,UY$ | $R,S,T,U$ respectively |
| $A_3,A_6$ | Midpoints of $RU,ST$ respectively |
| $PR,QS,PT,UQ,RU,ST$ | A point on the supporting line of the edge, defined below |

For example, with $V,RC$ active the gradient must point from $R$ towards the centroid. A zero gradient also rules out all twelve pairs.

Change $F_0$ to $F_0+\varepsilon L$ for an affine function $L$. For each listed constraint $B$ its first variation is

$$
\dot B(L)=\dot B(1)\,L(Z_B).
$$

Here $\dot B(1)$ has the nonzero sign of its group by Note 25. For the volume this is the integral of the affine normal speed over the face. For either area the integral is over one edge, with a fixed conversion factor from the displacement of the plane to that of the edge. For lengths with just one moving endpoint, its velocity on its fixed line is proportional to the value of $L$ there. For an edge $JK$ of face 0 write the derivative of its length as $sL(J)+tL(K)$ by the same endpoint rule. Then $Z_B=(sJ+tK)/(s+t)$, possibly outside the edge. The denominator is nonzero by the translation test.

The two points differ. The centroid lies in the interior of the convex face, and for the two pairs without volume the midpoint of one edge lies off the supporting line of the opposite edge. Thus, for any tangential vector $w$ with $w\cdot(Z_+-Z_-)>0$, we may choose $L$ with gradient $w$ and constant term giving $L(Z_+)>0>L(Z_-)$. Both constraints gain slack. The first variation of $K_P+K_Q$ is $G_0\cdot w/\|\nabla F_0\|$. It must be nonnegative throughout this open half-plane, giving the asserted direction with a nonnegative multiplier.

If the gradient vanished, the leading term in §1 would have order two. Its negative directions meet every open half-plane, since opposite directions have the same quadratic term and the negative set is open and nonempty. The stereographic chart has invertible differential, so this also holds for the directions $w$. Choosing such a direction would improve the fraction while gaining slack. This proves strict positivity.

For the remaining pair $V,A_0$ it is necessary that $\dot A_0(1)<0$. Otherwise take $x>0$ in §3 and $h=Mx$ with a fixed sufficiently large $M$. The volume has positive first variation by §1, and so does $A_0$ by §3. After normalization a tilt from §2 improves the fraction. With $\dot A_0(1)<0$, the linear functional $\dot A_0(L)/\dot A_0(1)$ is evaluation at a unique point on plane 0. Indeed it depends only on the restriction of $L$ to the plane, takes value one on the constant one, and its values on two affine coordinates specify the point. The same gradient test applies unless this point coincides with the area centroid.

### 8.1. The gradient when only volume is active in profile S

There is a further restriction on the remaining case in §7.3. Write $e=1/50$ and let $Z_V$ again denote the area centroid of face 0. Then

$$
\boxed{\quad G_0=\lambda(T-Q)+\mu(Z_V-S),\qquad
\mu>0,\quad \frac{\lambda}{\mu}\ge
\frac{|QS|-e}{|QT|}>0 .\quad}
$$

The points occur in the order $D,Q,S,T$ on a line by $q(T)=u<q(S)<q(Q)=v$ and $c=jb$ on this line. The gradient is defined at the limit since both ray triples at $P,Q$ remain independent. The limiting face 0 is convex with positive area, so $a(Z_V)>0$ while on $QT$ we have $a=0$. Thus the two indicated vectors form a basis of the tangent plane.

**Freedom to slide $S$.** Take any point $S'$ on $QT$ with both $|QS'|,|S'T|>e$. Choose its parameter $\sigma=q(S')\in(u,v)$. On the original strict models replace $j$ by $k(1-\sigma)/f(\sigma)$, leaving all other coefficients fixed. This is possible for all sufficiently large indices since $D_m>0$ and the new $j$ has the same limit $k/\gamma$. In the limit only $S$ moves. Every other vertex is an independent triple. The lengths outside $QS,ST$ and all seven area vectors and volume have the same limits. Indeed the three neighbors of $S$ are $Q,T,D$, and inserting $S'$ anywhere on their line into each incident cycle leaves the oriented sums unchanged. We need the metric constraints only **after** the next change.

Choose a tangent vector $w$ with

$$
w\cdot(T-Q)>0,\qquad w\cdot(Z_V-S')>0.
$$

On each model add $\epsilon L$ to $F_0$, with $\nabla L=w$ and the constant chosen so $L$ vanishes at the repositioned vertex $S$. This fixes that vertex exactly, and in the limit $L(D)<0$, so the change opens $\delta>0$. It is admissible for a fixed sufficiently small $\epsilon>0$. The parameter of $S$ stays at $\sigma$, the strict bounds at $R$ persist, and the two contact inequalities in §7 are unaffected. By §8 the limiting volume has strictly positive first variation because $L(Z_V)>0$. Differentiation passes to the limit since $S$ is fixed during the tilt and all other triples remain independent. The hull and diameter are fixed. Every other metric threshold has slack at $S'$. Hence $G_0\cdot w\ge0$, or this tilt improves the limiting fraction.

Write $S'=S+\xi(T-Q)$. Nonnegativity throughout the open wedge means $G_0$ is a nonnegative combination of its two defining vectors. In the basis of the claim this gives $\mu\ge0$ and $\lambda+\mu\xi\ge0$. Taking $S'$ towards distance $e$ from $Q$ gives the stated lower bound once $\mu>0$.

**Strict sign.** Change $F_0$ to $F_0+\epsilon a$, keeping $S$ fixed. Volume has strictly positive first variation since $a(Z_V)>0$. If $\mu=0$, the first variation of $K_P+K_Q$ vanishes, as $a(T)=a(Q)$. Simultaneously increase $i$ by a small fixed positive multiple of $\epsilon$. This preserves the first-order gain in volume, opens any contact at $X$, and does not change $K_P+K_Q$ further. At $D$ it strictly increases the defect to first order. Indeed the unit ray towards $E$ moves with nonzero speed on its great circle towards the ray to $C$. Its angle to $C$ decreases at this speed. The change in its angle to the third ray has strictly smaller absolute rate, since the three rays are independent. This follows by projecting that third unit vector onto the tangent plane and differentiating the angle. The other three extreme defects are unchanged. Thus the fraction strictly improves, a contradiction. This proves $\mu>0$.

**Choosing a limit with two active constraints.** If the original maximizing limit has only $V$ active, every interior choice $S'$ above gives the same limiting fraction. To realize it by feasible strict models, first reposition $S$ as above. Then apply $F_0+\epsilon a$ with $\epsilon>0$ arbitrarily small. For fixed $S'$ this gives strict volume slack in the limit, preserves $S'$ and keeps all other inequalities satisfied for sufficiently small $\epsilon$ and sufficiently large sequence index. Send $\epsilon$ to zero while taking such indices. Finally approach either endpoint of the allowed interval for $S'$, choosing a diagonal sequence of the strict approximations. Since $|QT|>2e$, the two resulting limits have exactly the active pairs $V,QS$ and $V,ST$, respectively. Both still have profile S. This permits a search with at least two active constraints without excluding the original individual limit.

## 9. Enumeration and checks

The test intersects the conditions in §§1–2 and removes just the pairs ruled out in §§3–5. It leaves no empty set or singleton and gives the table at the start. In particular, even if $A_0$ is the only active threshold, every row of §2 is missed.

One more test concerns the diameter. With only $V$ and one of $PR,UQ,RC$ active, **$D$ must be a diameter endpoint**. Otherwise plane 6 can move slightly outward, increasing $V$ and preserving that length and the diameter. An inward movement of plane 0 then increases the length while keeping volume slack. A tilt from §2 improves the objective. For $V$ and one of $QS,PT,SD$ the same conclusion holds for $C$.

With only $V,RC$ active and $\gamma\ge\delta$, **$C$ must also be a diameter endpoint**. Otherwise take $x<0$ as in §3. The volume increases and $RC$ does not decrease since it is proportional to $-F_0((1-x)C+xD)=\gamma+x(\delta-\gamma)$ along the fixed direction of this edge. Continue as above. The symmetric statement applies to $V,SD$ when $\delta\ge\gamma$.

The rotations in §7.1 also apply in the strict class. If the only active constraints are $V$ and one item from the corresponding row, the indicated point must be a diameter endpoint.

| Diameter endpoint | Second active constraint |
|---|---|
| $A$ | $PR,QS,PT,RC,SD,TX,A_0,A_3$ |
| $B$ | $PR,QS,UQ,RC,SD,UY,A_0,A_6$ |

Indeed, the first rotation moves only $A,E,U,Y$. It preserves the listed lengths and increases $A_0,A_3$ along $UQ,UY$, since the inner sides have $n_4>0$ at the adjoining points $S,X$, respectively. The second row follows by symmetry.

Run from the root with the Python standard library.

~~~sh
python -B -m unittest -v experiments.evolution.test_variation
~~~

The [test](../../experiments/evolution/test_variation.py) also checks the formulas on six rational examples, including all three signs of $r$ in §5. It uses rational arithmetic for translations and the first variations in §8, and the angle enclosures of [Note 13](13-curvature-gap.md) for the tilts. Additional cases test both rotations at $k=1$ and the translations and rotations near profiles S and Si.

For the slide in §8.1 the test also uses four strict examples with $AB=AC=1$, $V=1/100$ exactly and slack in the other 28 constraints. For each of three choices of $q(S)$ it checks an opening tilt of plane 0. For the two inputs with $\delta=10^{-12}$, separate slides bring $QS$ or $ST$ into $(0.02,0.020002)$ after the volume adjustment. The final models pass the exact embedding, length, area and volume tests. These examples check the variations. The exclusions rely on the proofs above.
