# 14. When can four vertices carry almost all the positive curvature?

**English** · [Русский](../14-curvature-thresholds.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.4](../research-map.html#8.4) · [Previous bound](13-curvature-gap.md) · [Flat limit check](../../experiments/evolution/flat.py) · [Short edge check](../../experiments/evolution/short_edges.py)

**At our thresholds the decisive pair of constraints is shortest edge length and volume.** Face area cannot replace either condition. We give two explicit families of strict Szilassi polyhedra and derive a new asymptotic order for the gap from one. The argument relies on the finite enumeration in notes 05 and 13. It has been checked internally and awaits external review.

Here and below $\mathcal C$ denotes the fraction of **positive** curvature carried by the four extreme vertices. We retain the notation of [note 13](13-curvature-gap.md). Every strict model has six positive angular defects. Hence $\mathcal C<1$ even when the supremum is 1.

| Minimum length / diameter | Minimum area / diameter² | Volume / diameter³ | Supremum of $\mathcal C$ |
|---:|---:|---:|---|
| 0.02 | 0.01 or unrestricted | 0.01 | Strictly less than 1 |
| 0.02 | 0.01 | unrestricted | 1, unattained |
| unrestricted | 0.01 | 0.01 | 1, unattained |

The last two rows cover the remaining subsets of the constraints because dropping a condition enlarges the feasible set. These conclusions concern the specified threshold values.

## 1. A stronger bound for the whole class

Set $L=1$, $\varepsilon=\ell/L$, $\eta=A_{\min}/L^2$, $\nu=V/L^3$ and $\rho=\sqrt{3}/2$. The symbol $\Delta$ denotes six times the volume of the hull tetrahedron, so $\Delta\ge6\nu$. For the two non-extreme vertices of positive curvature $P=012$ and $Q=045$ we obtain

$$
\boxed{K_P+K_Q\ge
\min\left\{\frac{\Delta^2}{2\rho^2(2\rho+1)},\,
2\varepsilon\max\left(2\eta,\frac{\Delta}{\rho}\right)\right\}.}
\tag{1}
$$

Writing $B_*$ for the right-hand side gives $\mathcal C<8\pi/(8\pi+B_*)$. Both functions in the minimum are monotone in the quantities for which we prescribe lower bounds. For $\Delta\ge0{,}06$ and $\varepsilon\ge0{,}02$, even without an area constraint we get $B_*\ge0{,}000878460969\ldots$ and

$$
\sup\mathcal C < 99{,}996505\,\%.
$$

For the original thresholds [Note 24](24-curvature-bound.md) gives a stronger bound. [Note 39](39-curvature-supremum.md) gives the exact supremum at the original thresholds and proves nonattainment. We derive (1) below.

### 1.1. Two triangles

Use the labelling and the two bases from [sections 2–4 of note 13](13-curvature-gap.md). In barycentric coordinates with respect to $A,B,C,D$, plane 0 has equation $a+kb=\gamma c+\delta d$. Of the paired labellings, choose the one with $\gamma\ge\delta$. Write $M=\gamma-\delta$, $f(q)=\gamma-Mq$ and $W(q)=(1-q)C+qD$. Faces 1 and 4 correspond to $q=u$ and $q=v$, where $0<u<v<1$.

Denote twice the area of triangle $ABW(q)$ by $B_q$. All its sides have length at most 1, so $B_q\le\rho$. The section of the tetrahedron by the plane of face 4 is triangle $ABW(v)$, giving $B_v\ge2\eta$. Finally,

$$
B_u\le B_v+(v-u)\,\|(B-A)\times(D-C)\|\le B_v+v-u.
$$

When $k\ge1$, the bound $K_Q\ge\Delta^2/(4\rho^3)$ from note 13 suffices. For the rest of the argument assume $k<1$. Introduce the quantity

$$
s=\frac{M B_v}{1+f(v)}.
$$

### 1.2. Bound at $P$

In the basis $x=A-W(u),\,y=D-C,\,w=B-W(u)$, the rays to the neighbors are positive multiples of $x,y-px,w-hx$, where $p=M/(1+f(u))$ and $h=(k+f(u))/(1+f(u))<1$. The norms of the dual vectors $x^*,y^*,w^*$ are bounded by $\rho/\Delta,B_u/\Delta,\rho/\Delta$, respectively. As in note 13, we inscribe a tetrahedron in the intersection of the unit ball with the cone of nonnegative functionals. Its vertices are the origin and the unit vectors along the three rays $x^*+p y^*+h w^*, y^*, w^*$. Keeping a separate bound for $y^*$ gives

$$
K_P\ge\frac{\Delta^2}{2 B_u\rho(2\rho+p B_u)}.
$$

With $r=M(v-u)/(1+f(v))\ge0$, the previous area comparison gives $pB_u\le(s+r)/(1+r)\le\max(1,s)$. Thus

$$
K_P\ge\frac{\Delta^2}{2\rho^2(2\rho+\max(1,s))}.
\tag{2}
$$

For $s\le1$ this completes the proof of (1).

### 1.3. Bound at $Q$ when $s>1$

Now let $x=B-W(v)$, $y=C-D$ and $w=A-W(v)$. The three rays are proportional to $x,y+d_0 x,w-\mu x$, where

$$
d_0=\frac{M}{k+f(v)},\qquad \mu=\frac{1+f(v)}{k+f(v)}>1,\qquad d_0 B_v=\mu s.
$$

Let $\beta$ be the angle from $x$ to $y+d_0 x$ and $\theta$ the angle from $x$ to $\mu x-w$, taking the smaller angle in each case. The definition of angular defect and the spherical triangle inequality give $K_Q\ge2(\theta-\beta)$. Indeed, the angles with the third ray are $\pi-\theta$ and $\pi-\angle(y+d_0x,\mu x-w)$.

We have $d_0\|x\|\ge\mu s>1$, so $\beta$ is acute. The distance from $d_0x$ to the line spanned by $y+d_0x$ is at most $\|y\|\le1$. Also, $\|\mu x-w\|\le\mu$ because $W(v)+w/\mu$ lies in the tetrahedron. Hence

$$
\sin\beta\le\frac{1}{d_0\|x\|}\le \frac{\sin\theta}{s},
\qquad
\sin\theta\ge\frac{B_v}{\mu\|x\|}.
$$

Convexity of the arcsine on $[0,1]$ gives $\beta\le\arcsin(\sin\theta)/s\le\theta/s$. The altitude $B_v/\|x\|$ is at least $2\eta$ and at least the distance from $w$ to the plane spanned by $x,y$, namely $\Delta/\|x\times y\|\ge\Delta/\rho$.

The bound on the length of $ED$ in note 13 implies $1/\mu\ge\varepsilon/(1+1/M)$. Since $M\ge s/\rho$,

$$
K_Q\ge 2\varepsilon\max(2\eta,\Delta/\rho)\frac{s-1}{s+\rho}.
\tag{3}
$$

Bound (2) gives the first term in the minimum in (1) multiplied by $(2\rho+1)/(2\rho+s)$. The weight in (3) is at least $(s-1)/(2\rho+s)$. The weights sum to at least 1. This proves (1). The same limiting argument as in note 13 extends the result to possible extra incidences. The area of a simple face varies continuously in this process.

## 2. Removing the volume threshold

Start with the strict Szilassi polyhedron at $(2,-1,-3)$. Denote the four extreme vertices by $A=124$, $B=145$, $C=235$ and $D=256$. In the original tetrahedron, write the barycentric coordinates of a vertex $(x,y,z)$ in that order as

$$
a=\frac{z+6}{18}+\frac y9,\quad b=\frac{z+6}{18}-\frac y9,\quad
c=\frac{3-z}{18}+\frac x{12},\quad d=\frac{3-z}{18}-\frac x{12}.
$$

For $0<t\le 1/10$ set

$$
A'=(3/4,1,0),\quad B'_t=(1,-1,-t),\quad C'=(0,0,0),\quad D'=(1,0,0).
$$

Replace each original point by

$$
X_t=\frac{aA'+t^3 b B'_t+cC'+dD'}{a+t^3 b+c+d}.
$$

The diagonal transformation of the weights has an invertible matrix, and the denominator is positive throughout the original tetrahedron. The four points forming the new tetrahedron are affinely independent. The resulting projective transformation has an inverse on the entire tetrahedron, maps segments to segments and preserves all intersections, planes, simplicity of faces and local convexity of their angles. The model therefore remains strict for every allowed $t$. In the formula for $B$, cancel the factor $t^3$ before taking the limit. The flat limit itself lies outside the class.

### 2.1. Explicit thresholds throughout the interval

The largest distance between vertices of the tetrahedron is $L(t)=|A'B'_t|=\sqrt{65/16+t^2}<21/10$. Substituting the limiting coordinates gives $\ell(0)=1/12$. The absolute signed areas of the projections of the seven boundary cycles onto the $xy$ plane, in order from 0 to 6, are

$$
\frac{109}{576},\quad\frac58,\quad\frac{119}{360},\quad\frac{805}{4992},
\quad\frac18,\quad\frac14,\quad\frac{903}{8320}.
$$

These areas follow from the shoelace formula. Even if a limiting cycle overlaps itself, its signed area remains a valid limit. For $t>0$ the absolute projected area is at most the area of the simple planar face.

At all vertices except $B$ we verify $b\le 2/3$. Their projections move from their limiting positions toward the projection of $B'_t$ with weight $t^3 b/(1-b+t^3 b)\le 2t^3$. Each therefore moves by at most $2L(0)t^3 < 5t^3$. The projection of $B'_t$ stays fixed. By the triangle inequality,

$$
\ell(t)\ge 1/12-10t^3.
$$

Each two-dimensional position vector has length less than $3/2$ because the projections lie in the convex hull of the four specified projections. Varying both arguments of each determinant in the shoelace formula changes it by at most $2\cdot(3/2)\cdot 5t^3$. Accounting for the six terms and the factor $1/2$ gives $A_{\min}(t)\ge 903/8320-45t^3$. Thus throughout the interval

$$
\frac{\ell}L\ge \frac{11}{315}>0{,}02,\qquad
\frac{A_{\min}}{L^2}\ge\frac{881}{61152}>0{,}01.
$$

### 2.2. Two vertices and the rate of decay

At vertices of positive curvature all angles are convex. The angular defect equals $2\pi$ minus the sum of the three smaller angles between the edges. These angles vary continuously even when the limiting rays coincide or point in opposite directions. More precisely, the change in angle is bounded by the sum of the spherical displacements of the two directions. When lengths are bounded away from zero, moving the endpoints by $O(t^k)$ gives the same order of change in the angle.

At vertex $P=012$ in the flat limit,

$$
P=(7/12,2/3),\quad T=016=(3/8,1/4),\quad
T-P=-\tfrac54(A'-P).
$$

Two rays are opposite, so the three smaller angles sum to $2\pi$. Vertex $P$ and its three neighbors move by $O(t^3)$, giving $K_P=O(t^3)$.

At vertex $Q=045$ the limiting coordinates are $Q=(3/4,0)$, $S=056=(1/2,0)$ and $U=034=(3/4,5/8)$. The two rays to $S,U$ point left and up, and the third ray to $B'_0$ lies strictly inside the opposite quadrant. In the limit

$$
5(B'_0-Q)+5(S-Q)+8(U-Q)=0.
$$

We account for the motion of $B'_t$ exactly and replace the other three points by their limits, introducing an error of $O(t^3)$ in the angles. The third ray has direction $(1,-4,-4t)$. We obtain

$$
K_Q(t)=\frac{3\pi}{2}
-\arccos\!\left(\frac{-1}{\sqrt{17+16t^2}}\right)
-\arccos\!\left(\frac{-4}{\sqrt{17+16t^2}}\right)
+O(t^3)=2t^2+O(t^3).
$$

Indeed, the derivative of $\arccos(-j/\sqrt{17+16u})$ with respect to $u$ at $u=0$ is $-8j/(17\sqrt{17-j^2})$. The two derivatives for $j=1,4$ sum to $-2$.

Write $H(t)$ for the sum of the angular defects at the four extreme vertices. At each of these vertices the limiting rays lie in an open half-plane, and the three smaller angles sum to twice the angular span of the rays. In the order $A,B,C,D$ these spans are

$$
\arctan(1/2)+\arctan(1/8),\quad
\arctan(3/4)-\arctan(1/8),\quad\pi/4,\quad\arctan(4/5).
$$

By the tangent addition formula their sum is $\pi-\arctan(11/17)$. Hence

$$
H(t)=H_0+O(t),\qquad H_0=6\pi+2\arctan(11/17)>0,\qquad
1-\mathcal C=\frac{K_P+K_Q}{H+K_P+K_Q}=\frac{2t^2}{H_0}+O(t^3).
$$

### 2.3. Comparison with volume

All $z$ coordinates except that of $B'_t$ are $O(t^4)$. In the signed sum of determinants for the volume, the coefficient of $t$ is obtained by replacing each projection by its limit and assigning height $-1$ at $B$ and 0 at all other vertices. The three cycles containing $B$ contribute the volume of a tetrahedron with apex $B$ and base formed by the neighbors $124,135,045$. In the flat limit these neighbors have coordinates $(3/4,1)$, $(1/4,0)$ and $(3/4,0)$. The base area is $1/4$. In particular,

$$
V(t)=t/12+O(t^4),\qquad
\nu(t)=\frac{V(t)}{L(t)^3}=\frac{t}{12L(0)^3}+O(t^3).
$$

Consequently,

$$
\lim_{t\downarrow0}\frac{1-\mathcal C(t)}{\nu(t)^2}
=\frac{288(65/16)^3}{6\pi+2\arctan(11/17)}
\approx 965{,}56708.
$$

This is the coefficient for this particular family. The uniform lower bound of order $\nu^2$ at a fixed length threshold, together with this construction, determines the exact order of the gap as the volume threshold tends to zero. For the original edge and area thresholds [Note 35](35-curvature-flat.md) later determines the optimal coefficient. To pass from the parameter to an arbitrary sufficiently small threshold $\nu_*>0$, it suffices that $\nu(t)$ be continuous with $\nu(0)=0$ and positive for $t>0$. In particular, we may take $t$ between $6L(0)^3\nu_*$ and $24L(0)^3\nu_*$.

As a check on the scale of the earlier experiments, take $t=1/10$. The volume divided by the cube of the diameter exceeds $0{,}001$, and $0{,}99874251433<\mathcal C<0{,}99874251434$. This improves the lower bound for the third, weaker set of thresholds in experiment 10.

## 3. Removing the length threshold

Here the hull tetrahedron is **fixed and regular**. Take

$$
A=(1,1,0),\quad B=(1,0,1),\quad C=(0,1,1),\quad D=(0,0,0),\qquad L=\sqrt2.
$$

For $0<t\le1/10$ define the following planes in its barycentric coordinates

$$
\begin{aligned}
F_0 &\colon a+tb=c/t+td,& F_1 &\colon c=td,& F_2 &\colon b=0,\\
F_3 &\colon d=a+b,& F_4 &\colon c=t^2d,& F_5 &\colon a=0,\\
F_6 &\colon c=2ta+3t^2b/4.
\end{aligned}
$$

### 3.1. Why the surface is embedded

In addition to the notation of note 13, take $G=135$, $X=136$ and $Y=346$. To obtain ordinary barycentric coordinates, divide each row by the sum of its entries.

| Point | $a$ | $b$ | $c$ | $d$ |
|---|---:|---:|---:|---:|
| $P$ | $1+t$ | 0 | $t$ | 1 |
| $R$ | 1 | 0 | $t-t^2$ | 1 |
| $U$ | $t$ | $1-2t$ | $t^2(1-t)$ | $1-t$ |
| $Q$ | 0 | 2 | $t^2$ | 1 |
| $S$ | 0 | 4 | $3t^2$ | 1 |
| $T$ | $t(1-3t)$ | $4+8t$ | $5t^2$ | $5t$ |
| $G$ | 0 | 1 | $t$ | 1 |
| $X$ | $4-3t$ | 4 | $t(8-3t)$ | $8-3t$ |
| $E$ | $t$ | 0 | $2t^2$ | 2 |
| $Y$ | $t$ | $8-4t$ | $t^2(8-3t)$ | $8-3t$ |

We may use the parametrization in [note 15](15-curvature-domain.md). In terms of the physical parameter $q=d/(c+d)$, we have $q_0=1/(1+2t)$, $u=1/(1+t)$, $r=1/(1+t-t^2)$, $s=1/(1+3t^2)$, $v=1/(1+t^2)$ and $q_1=1/(1+3t^2/4)$. The strict inequalities $0<q_0<u<r,s<v<q_1<1$ hold.

There is also an independent check of the path. After multiplying equation 0 by $t$ and equation 6 by 4, substitution of the rows of the table gives polynomials of degree at most 5. The program reconstructs them from six values using exact finite differences. For each polynomial that is not identically zero, it factors out the largest possible power of $t$ and checks $|a_0|>\sum_{j>0}|a_j|10^{-j}$. None of the 14 points lies on an extra plane. Every set of four planes contains a triple defining a vertex. Each such vertex has two distinct neighbors on the intersections of two different pairs from the triple. Each neighbor lies off the third plane. This rules out dependence among the three rows. The argument in section 2 of note 15 preserves simplicity of the boundary cycles and the order of the face sections on common lines. At $t=1/10$ all pairwise contacts have been checked with rational arithmetic.

### 3.2. What remains in the limit

At $t=0$ set $P=R=A/2$, $U=Y=G=B/2$, $Q=2B/3$, $S=4B/5$, $T=B$, $E=D$ and $X=(A+B)/4$. Three edges shrink to zero. Four times the squared face areas and the volume in the original coordinates are

$$
4A_i^2=(3/16,\ 75/64,\ 3/4,\ 11/16,\ 3,\ 3/4,\ 3/64),
\qquad V=1/12.
$$

These are limiting values computed from vector areas and the absolute signed volume. The same cycles as on the original surface give them. Hence

$$
A_{\min}/L^2\to\sqrt3/32>0{,}01,\qquad
V/L^3\to\sqrt2/48>0{,}01.
$$

Both thresholds hold for all sufficiently small $t>0$. The normalized lengths of $PR,UY,ED$ are $t/4,\,7t/16,\,t/2$, respectively, up to errors of $O(t^2)$. The remaining edges have positive limiting lengths.

### 3.3. Two nearly straight angles

At $P$ the rays to $A$ and $R$ become opposite. At $Q$ the same happens to the rays to $B$ and $U$. In the first case we must account for the direction of the vanishing edge. The table gives

$$
2(A-P)=A-tC+O(t^2),\qquad
4(R-P)/t=-A+t(3/2,1/2,-1)+O(t^2).
$$

Let $u_1,u_2,u_3$ be the unit directions from $P$ to $A,R,T$. Then $u_2(0)=-u_1(0)$, and $u_3(0)=(1,-1,2)/\sqrt6$ is orthogonal to $u_1(0)$. The derivative of $u_1+u_2$ at zero is $(1,-1,-2)/\sqrt2$. Its norm is $\sqrt3$ and its dot product with $u_3(0)$ is $-1/\sqrt3$. The chord length gives $\pi-\sqrt3\,t+O(t^2)$ for the angle of the first pair. The derivative of the arccosine at zero gives $\pi+t/\sqrt3+O(t^2)$ for the sum of the two remaining angles. The contribution from the derivative of $u_3$ cancels.

From $Q$ the two rays to $B,S$ have direction $B/\sqrt2+O(t^2)$. For the third we have $6(U-Q)=-B+t(0,3,-3)+O(t^2)$. After normalization the derivative has length $3\sqrt3/2$. Thus

$$
K_P=2t/\sqrt3+O(t^2),\quad K_Q=3\sqrt3\,t+O(t^2).
$$

The limiting angular defects at $A,B,C,D$ are $4\pi/3,4\pi/3,5\pi/3-\arccos(5/6),\pi$. At $D$ the direction of the vanishing edge to $E$ tends to $A/\sqrt2$. Consequently,

$$
1-\mathcal C=\frac{11t}{\sqrt3\,(16\pi/3-\arccos(5/6))}+O(t^2).
$$

## 4. Relaxing the two thresholds jointly

Let $G(e,a_*,w)$ be one minus the supremum of $\mathcal C$ subject to $\varepsilon\ge e$, $\eta\ge a_*$ and $\nu\ge w$. The lower thresholds $e,w$ are variable and positive here. A comparison of asymptotic orders means two bounds with **the same constants for all sufficiently small pairs** $(e,w)$, with no restriction on the ratio $e/w$.

### 4.1. Retaining the area threshold

$$
\boxed{G(e,0{,}01,w)\asymp\min\{w^2,e\}.}
$$

The lower bound follows from (1) with $\Delta\ge6w$ and $\eta\ge0{,}01$. Indeed, $1-\mathcal C\ge B_* /(8\pi+B_*)$. For the upper bound in section 2 take the parameter $t$ of order $w$ with a sufficiently large constant factor. Then $\nu\ge w$, length and area have a fixed margin, and the gap has order $w^2$. In section 3 take $t=5e$. Then $\varepsilon\ge e$, area and volume have a fixed margin, and the gap has order $e$. We may choose the better of the two families.

### 4.2. Without an area threshold

$$
\boxed{G(e,0,w)\asymp\min\{w^2,ew\}.}
$$

The lower bound again follows from (1). Section 2 gives the upper bound of order $w^2$. To obtain $ew$, modify the family of section 3. For small $t,h>0$ set $b_0=t^2h^2$ and

$$
A=(1,0,0),\quad B=(3/4,h,0),\quad C=(0,0,1),\quad D=0.
$$

For $0<h\le 1/10$ we have $L=\sqrt2$. Use the equations

$$
F_0\colon a+tb=c/b_0+td,\quad F_1\colon c=b_0d,\quad F_4\colon c=b_0td,
$$
$$
F_2\colon b=0,\quad F_5\colon a=0,\quad
F_3\colon d=2a+b,\quad F_6\colon c=4b_0 a+3tb_0b/4.
$$

To check the strict inequalities of [note 15](15-curvature-domain.md), list the values of $c/d$ in the order $q_0,u,r,s,v,q_1$. After division by $b_0$ these are $2,1,(1-2t)/2,3t,t,3t/4$. In particular both middle values lie between $t$ and 1 for $0<t<1/4$. The equations define a strict realization for every such $t$ and $h>0$.

In barycentric coordinates all vertices extend to $(t,h)=(0,0)$. In particular $E=(t/4:0:tb_0:1)$, while $U,Y$ take the form

$$
(a:1-2a:tb_0:1),\qquad a_U=\frac{t}{1-2t},\qquad a_Y=\frac{t}{16-6t}.
$$

Apart from $C$ all limiting points lie on the horizontal axis. In the order $A,B,D,P,R,U,Q,S,T,G,X,E,Y$ their abscissas are

$$
1,\ 3/4,\ 0,\ 1/2,\ 1/3,\ 3/8,\ 1/2,\ 3/5,\ 3/4,\ 3/8,\ 5/14,\ 0,\ 3/8.
$$

Of the 21 edges only $ED$ and $UY$ vanish. We obtain $|ED|/t\to1/4$. For $UY$, the derivative with respect to $a$ of the physical point at $a=t=h=0$ is $(2A-3B)/4$ and has length $1/16$. Hence $|UY|/t\to15/256$, so $\varepsilon/t\to15/(256\sqrt2)$.

Before applying the linear map with basis $A,B,C$ and origin $D$, only vertex $C$ has nonzero limiting coordinate $c$. Its neighbors $D,R,G$ have limiting coordinates $0,A/3,B/2$ in the sense of affine combinations. The signed sum of volumes in the limit gives $1/6$ of the volume of the hull tetrahedron. The absolute determinant of the map is $h$, so $\nu/h\to1/(72\sqrt2)$.

At $P$ the rays to $A,R$ differ from opposite directions along $AD$ by $O(b_0)$ since $P=(1+t:0:b_0:1)$ and $R=(1:0:b_0(1-2t):2)$, and the lengths of these edges are bounded away from zero. Thus $K_P=O(b_0)$. At $Q$ use the rays $x$ and $w'-\mu x$ of section 1 with $x=B-W(v)$ and $w'=A-W(v)$. We have $\mu^{-1}=O(t)$ and $\|x\times w'\|=O(h+tb_0)$. The length of $x$ is bounded away from zero. The angle between $x$ and $\mu x-w'$ tends to zero and its sine is $O(th)$. By the triangle inequality, in the presence of a nearly opposite pair the angular defect is at most twice the difference between $\pi$ and the angle of that pair. Thus $K_Q=O(th)$.

The four extreme angular defects sum to at least $4\pi$ by the [projection maximum argument](06-evolution.md). Hence $1-\mathcal C=O(th)$. For example, take $t=30e$ and $h=110w$. The limiting length and volume ratios ensure both thresholds hold for all sufficiently small $e,w$. This completes the proof of the comparison.

## 5. How to repeat the checks

From the repository root, with no external Python packages

~~~sh
python -B -m experiments.evolution.flat
python -B -m experiments.evolution.short_edges
python -B -m unittest experiments.evolution.test_flat experiments.evolution.test_short_edges
~~~

The programs use exact arithmetic for geometry and thresholds, and intervals for the fraction of curvature. Decimal values and asymptotic checks on finite samples serve as illustrations. The proof of the asymptotic orders for continuous families is given above. [Note 39](39-curvature-supremum.md) gives the exact supremum at the original thresholds and proves nonattainment. See [Note 32](32-curvature-transition.md) for the leading terms as all thresholds vanish and [Note 35](35-curvature-flat.md) for the sharp coefficient as the volume threshold vanishes with the other two fixed.
