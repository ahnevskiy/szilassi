# 16. Two vertices of positive curvature and common normals

**English** · [Русский](../16-curvature-cones.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Labelling and signs](13-curvature-gap.md) · [Other thresholds](14-curvature-thresholds.md) · [Local maximum](17-curvature-peak.md)

**For the original thresholds we obtain an upper bound of 99.988975%.** To bound the areas of two spherical triangles we use a common ray and a pair of opposite directions. The proof relies on the geometry of sections 2–4 of note 13 and on a finite enumeration. It awaits external review.

## Result

Let the diameter be 1, the shortest edge length $\varepsilon$, the normalized volume of the solid $\nu$ and six times the volume of the hull tetrahedron $\Delta$. Write

$$
\rho=\frac{\sqrt3}{2},\qquad
e=\min\{\varepsilon,\Delta/3,1/50\}.
$$

Then for the two non-extreme vertices of positive curvature we have

$$
\boxed{K_P+K_Q\ge\frac{2\Delta e}{\rho}.} \tag{1}
$$

In particular, when $\varepsilon\ge 1/50$ and $\nu\ge 1/100$ we have $\Delta\ge6\nu\ge3/50$ and

$$
K_P+K_Q\ge\frac{3}{625\sqrt3},\qquad
\mathcal C<\frac{8\pi}{8\pi+3/(625\sqrt3)}
\approx 0{,}9998897463781172.
$$

For the supremum the inequality with the exact right-hand side is non-strict. Rounding outward gives $\sup\mathcal C<99{,}988975\,\%$. We use no lower threshold on face areas here. For other thresholds we can take the maximum of this gap bound and the earlier bounds. For the original thresholds [Note 19](19-curvature-slices.md) and [Note 24](24-curvature-bound.md) improve this bound.

## 1. Two opposite rays

Consider the cones of linear functionals that are nonnegative on the edges of the respective vertex stars. By section 3 of note 13 the area cut out by each cone on the unit sphere equals the angular defect.

Recall the notation. The point $W(q)=(1-q)C+qD$ lies in the plane $ABW(q)$, with faces 1 and 4 corresponding to $q=u,v$, where $0<u<v<1$. The barycentric equation of face 0 is $a+kb=\gamma c+\delta d$, where $k>0$ and $\gamma\ge\delta>0$. Write

$$
M=\gamma-\delta,\qquad f(q)=\gamma-Mq,\qquad s=v-u,
$$
$$
p=\frac{M}{1+f(u)},\quad h=\frac{k+f(u)}{1+f(u)},\quad
j=\frac{M}{k+f(v)},\quad \mu=\frac{1+f(v)}{k+f(v)}.
$$

Here $j$ denotes only the ray coefficient at $Q$. We use the two bases of note 13

$$
(X,Y,Z)=(A-W(u),\,D-C,\,B-W(u)),\qquad
(x,y,w)=(B-W(v),\,C-D,\,A-W(v)).
$$

They have equal signed determinants of absolute value $\Delta$. We can orient space so that both are positive. The rays to the neighbors of $P$ are positive multiples of $X,Y-pX,Z-hX$. At $Q$ they are positive multiples of $x,y+jx,w-\mu x$.

Introduce four vectors

$$
N=Z\times X,\qquad B'=w\times x,\qquad
C'=X\times Y=y\times w,\qquad D'=Y\times Z=x\times y.
$$

The equalities for $C',D'$ follow from $X=w-sy$, $Y=-y$ and $Z=x-sy$. Each norm is at most $\rho$ because it is twice the area of a triangle with side lengths at most one. Expanding the products gives

$$
N+B'+s(C'+D')=0. \tag{2}
$$

By the dual basis formula the cones at $P,Q$ are generated, respectively, by the triples

$$
(N,C',G),\qquad (B',D',F),
$$
$$
G=D'+pN+hC',\qquad F=C'-jB'+\mu D'.
$$

Indeed, $D',N,C'$ represent the dual basis to $X,Y,Z$ up to a common factor of $\Delta$, and $C',B',D'$ do the same for $x,y,w$. Formula (2) and $f(u)=f(v)+Ms$ give

$$
F=\frac{1+f(u)}{k+f(v)}G. \tag{3}
$$

Thus the two cones share a ray, and the following inclusions hold.

* When $k<1$ we have $h<1$ and
  $-B'=(1-sp)N+s(1-h)C'+sG$. The coefficient is $1-sp=(1+f(v))/(1+f(u))>0$. Hence the cone at $P$ contains the cone $(-B',C',F)$.
* When $k\ge1$ we have $\mu\le1$ and
  $-N=(1+sj)B'+s(1-\mu)D'+sF$. Thus the cone at $Q$ contains the cone $(-N,D',G)$.

We use these inclusions for the lower bound. In the second case a zero coefficient is allowed when $k=1$.

## 2. A spherical inequality

For three linearly independent unit vectors $U,V,T$, denote the area cut out by their positive cone on the unit sphere by $\Omega$. Let $\theta$ be the angle between $U,V$, and set $n=\cos(\theta/2)$. Then

$$
\Omega\ge \frac{|\det(U,V,T)|}{n(1+n)}. \tag{4}
$$

Indeed, if $a=V\cdot T,\ b=T\cdot U,\ c=U\cdot V$ and $D=|\det(U,V,T)|$, then

$$
2\sin(\Omega/2)=\frac{2D}{\sqrt{2(1+a)(1+b)(1+c)}}.
$$

To check the formula, let $\alpha,\beta,\gamma$ be the three interior angles of the spherical triangle. The spherical excess is $\Omega=\alpha+\beta+\gamma-\pi$. Projecting two rays onto the tangent plane gives
$\cos\alpha=(a-bc)/\sqrt{(1-b^2)(1-c^2)}$ and
$\sin\alpha=D/\sqrt{(1-b^2)(1-c^2)}$, with cyclic formulas for the other angles. Substitution into $1+\cos(\alpha+\beta+\gamma)$ using $D^2=1+2abc-a^2-b^2-c^2$ gives $D^2/((1+a)(1+b)(1+c))$, which yields the formula. Now $1+c=2n^2$ and

$$
(1+a)(1+b)\le(1+(a+b)/2)^2\le(1+|U+V|/2)^2=(1+n)^2.
$$

It remains to apply $\Omega\ge2\sin(\Omega/2)$.

## 3. Sum of the two areas

First suppose $k<1$. Set

$$
t=1/\mu<1,\quad \theta=\angle(F,B'),\quad
m=\sin(\theta/2),\quad n=\cos(\theta/2).
$$

Writing $L_*=|w-\mu x|$, we have
$|B'\times F|=\Delta L_*$ and $L_*\le\mu$ because
$W(v)+(A-W(v))/\mu$ lies in the tetrahedron and its distance to $B$ is at most one.

The absolute determinants of the triples $(-B',C',F)$ and $(B',D',F)$ are $\mu\Delta^2$ and $\Delta^2$. Dividing each column by its norm gives, respectively,

$$
\frac{\mu\Delta\sin\theta}{L_*|C'|},\qquad
\frac{\Delta\sin\theta}{L_*|D'|}.
$$

For the first triangle the angle between $-B'$ and $F$ is $\pi-\theta$. By (4), using $\sin\theta=2mn$, we have

$$
K_P\ge \frac{2\Delta}{\rho}\frac{n}{1+m},\qquad
K_Q\ge \frac{2\Delta}{\rho}\,t\frac{m}{1+n}. \tag{5}
$$

If $k\ge1$, set $t=1/h\le1$ and $\theta=\angle(G,N)$. Apply the same calculation to the triples $(-N,D',G)$ and $(N,C',G)$ with absolute determinants $h\Delta^2,\Delta^2$. Here $|N\times G|=\Delta |Z-hX|$ and $|Z-hX|\le h$. We obtain (5) with the indices $P,Q$ interchanged.

Let $K_1$ denote the angular defect in the first line of the calculation, namely $K_P$ when $k<1$ and $K_Q$ when $k\ge1$. Since $m^2+n^2=1$, we have

$$
\frac{m}{1+n}\ge1-\frac{2n}{1+m}.
$$

For example, the ratio $(1-m/(1+n))/(n/(1+m))$ equals $2(1+m)/(1+m+n)\le2$. When $t\ge1/2$, the right-hand sides in (5) sum to at least $\Delta/\rho$, and when $t\le1/2$,

$$
\frac{K_P+K_Q}{2\Delta/\rho}\ \ge\
t+(1-2t)\frac{K_1}{2\Delta/\rho}. \tag{6}
$$

For (6) use the second bound in (5) and bound $n/(1+m)$ from above in the resulting subtracted term using the first bound. In particular, for $t\ge e$ formula (1) is already proved.

## 4. Three areas cannot all be large

Write

$$
U=|B'|/\rho,\qquad V=|C'|/\rho,\qquad W=|D'|/\rho.
$$

In this section and the next, $V$ denotes only an area ratio, and $W$ without an argument denotes a number. All three numbers lie in $(0,1]$. We will show that

$$
\Delta\le 1/10\quad\Longrightarrow\quad
\min(U,V,W)\le 93/100. \tag{7}
$$

Suppose $|C'|,|D'|>4/5$, since otherwise the conclusion follows from $(4/5)/\rho<93/100$. Then $|CD|>4/5$, and the distances of $A,B$ from the line $CD$ also exceed $4/5$. Their projections onto the axis $CD$, with origin at $C$ and positive direction toward $D$, have coordinates between $|CD|-3/5$ and $3/5$ because the distance to each endpoint is at most one. The absolute difference of the projections is less than $2/5$.

The components of the vectors $A-C$ and $B-C$ perpendicular to the axis have lengths in $(4/5,1]$. The sine of the angle between them is $\Delta |CD|/(|C'||D'|)<(1/10)/(4/5)^2$. The cosine is positive, since otherwise $|AB|^2>2(4/5)^2>1$. Hence the cosine exceeds $98/100$. By the law of cosines for the perpendicular components,

$$
|AB|^2<(2/5)^2+(1/5)^2+2(1-98/100)=24/100.
$$

Consequently, $|B'|\le |AB|<1/2$, proving (7).

## 5. Completing the proof for small $t$

It remains to consider $0<t<e\le1/50$. All terminating decimals below are exact.

**Case $k\ge1$.** Here $\mu=(1+f(v))/(k+f(v))\le(1+f(u))/(k+f(u))=t$ since $f(v)\le f(u)$. The cone at $Q$ contains the three vectors $B',D',C'+\mu D'=F+jB'$. By (4) with $n(1+n)\le2$, or by the inscribed tetrahedron argument,

$$
K_Q\ge\frac{\Delta^2}{2|B'||D'|(|C'|+\mu|D'|)}
=\frac{\Delta^2}{2\rho^3 UW(V+\mu W)}.
$$

If $\Delta\le0.1$, (7) gives $UW(V+\mu W)\le0.93+0.02<1$. If $\Delta>0.1$, then $UW(V+\mu W)\le1.02<\Delta/(3e)$. In both cases $UW(V+\mu W)\le\Delta/(3e)$, and (1) follows from $4\rho^2=3$.

**Case $k<1$.** Set

$$
r=\frac{M}{1+f(v)}\ge0,\quad
t=\frac{k+f(v)}{1+f(v)},\quad
P_*=UV(W+tV+rU).
$$

Here $F=C'+\mu D'-\mu rB'$, so $|F|\le\mu\rho(W+tV+rU)$. By the inclusion from section 1 and the determinant of the first triangle,

$$
K_P\ge \frac{\mu\Delta^2}{2|B'||C'||F|}
\ge\frac{\Delta^2}{2\rho^3 P_*}.
$$

Substitute this into (6) with $K_1=K_P$. We obtain

$$
\frac{K_P+K_Q}{2\Delta/\rho}
\ge t+(1-2t)\frac{\Delta}{3P_*}.
$$

To prove (1) it now suffices to check

$$
(1-t/e)P_*\le(1-2t)\frac{\Delta}{3e}. \tag{8}
$$

The required relation between $t,r$ comes from edge $ED$. By section 4 of note 13 the point $E=246$ has the form $(x_E A+W(v))/(1+x_E)$, where $0\le x_E\le f(v)$. Consequently,

$$
E-D=\lambda(A-D)+\xi(C-D),\qquad
\lambda=\frac{x_E}{1+x_E}\le t,\qquad
\xi=\frac{1-v}{1+x_E}\le1-v,\qquad
r\xi\le r(1-v)\le t.
$$

For $r>0$, from $e\le|ED|\le t(1+1/r)$ we obtain $t/e\ge r/(1+r)$. Hence $(1-t/e)(1+r)\le1$, including when $r=0$.

If $\Delta>0.1$, the left-hand side of (8) is at most
$(1.02+r)/(1+r)\le1.02$, while the right-hand side exceeds $0.96\cdot 0.1/0.06=1.6$.
When $\Delta\le0.1$, the right-hand side of (8) is at least $0.96$ since $e\le\Delta/3$. If $U\le0.93$ or $V\le0.93$, the left-hand side is at most $0.93\cdot1.02<0.96$.

It remains to consider $U,V>0.93$, which implies $W\le0.93$ by (7). Moreover,
$|(A-D)\times(C-D)|=|C'|>0.8$. Thus by Lagrange's identity,
$(A-D)\cdot(C-D)<0.6$. For $r>0$ we now have

$$
e^2\le |ED|^2\le t^2\left(1+\frac{1.2}{r}+\frac1{r^2}\right).
$$

Set $z=r/(1+r)$ and $S=\sqrt{r^2+1.2r+1}$. We have $t/e\ge r/S$ also when $r=0$. Since $S\le1+r$, we find

$$
(1-t/e)(1+r)
\le (1-r/S)(1+r)
=1-\frac{0.8r^2}{S(1+r+S)}
\le 1-0.4 z^2.
$$

Using $W+t<0.95$ we obtain

$$
(1-t/e)P_*
\le(1-0.4z^2)(0.95+0.05z)
\le0.95+0.05z-0.38z^2
\le0.95+\frac{0.05^2}{4\cdot0.38}<0.96 .
$$

This proves (8) and hence (1) in every case.

## 6. Returning to the original problem

When using the small translations from section 5 of note 13, apply (1) with the actual values of $\Delta,\varepsilon$ for the translated configurations, choosing a constant labelling on a subsequence. All quantities in (1) vary continuously in the limit. The comparison $\Delta\ge6\nu$ is needed only for the original embedded solid. The sum of the angular defects at the four extreme vertices is strictly less than $8\pi$, giving the upper bound on the fraction stated at the start.

In particular, for sufficiently small thresholds the gap has a lower bound of order $\min\{\nu\varepsilon,\nu^2\}$. The [bound and examples from Note 14](14-curvature-thresholds.md) give the exact joint order for area threshold 0.01 and for the case without an area threshold.
