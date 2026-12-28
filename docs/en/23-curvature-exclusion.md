# 23. Excluding angle profiles D+R and C+S

**English** · [Русский](../23-curvature-exclusion.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Angle table](18-curvature-angles.md) · [Integer verification](../../experiments/evolution/exclude_dr.py)

In the notation of the angle table, at unit diameter, with shortest edge at least $e=1/50$ and volume at least $1/100$, we have

$$
\boxed{\mathcal C<0.997954\quad\text{for profiles D+R and C+S, including D+RT and C+SU}.}
$$

The limit constructed on the [curve with fourteen active constraints](20-curvature-curve.md) exceeds this level. Even a single [verified strict example](17-curvature-peak.md) with $\mathcal C>0.997954$ suffices for comparison. Thus none of these profiles can be the limit of a maximizing sequence. We assume no other active constraints from the curve calculation. The area lower bound is also unnecessary.

## 1. Coordinates of the limit

By symmetry it suffices to treat D+R. Use the labels $P=012$, $R=023$, $U=034$, $Q=045$, $S=056$, $T=016$, $G=135$, $X=136$, $E=246$. The letters $A,B,C,D$ denote the extreme vertices. Only $D$ lies outside the plane $ABC$. On segment $CA$ the points occur in the order $C,P,R,U,A$, and on $BC$ in the order $B,Q,S,C$. These orders follow from Sections 2–3 of the angle table. For the estimate, weak ordering and the edge threshold suffice. In particular,

$$
AP\ge PR+RU\ge 2e,\qquad BS=BQ+QS\ge 2e.
$$

In what follows $a=CA$, $b=CB$, $u=CE$, $v=CS$, and $h_D$ is the height of $D$ above $ABC$. Put $r=u/a$, $s=v/b$, $\varphi=\angle ACB$, $y=\cos\varphi$. The volume of the tetrahedron $CDES$ gives

$$
h_Duv\sin\varphi=6V\ge 3/50,\qquad h=\frac{3/50}{uv\sin\varphi}\le h_D . \tag{1}
$$

Thus $huv\sin\varphi=3/50$ holds identically even if the volume constraint has positive slack. All height estimates below require only the lower bound $h$.

To avoid ambiguity in notation we use the coordinates of the full curve at this limit. Write $(a_V,b_V,c_V,d_V)$ for the physical barycentric coordinates of a vertex. Before taking the limit the additional coordinate is $w_V=\delta d_V$ from the equation $a_V+kb_V=\gamma c_V+\delta d_V$. For the nonextreme vertices we retain the equations of the prescribed planes

$$
F_0:\ w_V=a_V+kb_V,\quad F_1:\ w_V=\alpha c_V,\quad
F_4:\ w_V=\beta c_V,\quad F_3:\ w_V=a_V+n b_V,\quad
F_6:\ c_V=i a_V+j b_V.
$$

These $\alpha,\beta$ differ from the compact variables of the same names in Note 15. Marking the variables of that note with bars, for D+R we have $\bar\beta=1$, $\bar t=1$, $\bar u,\bar v\to0$, $\gamma\to0$, $\alpha=\lim\delta\bar u/(1-\bar u)=\bar\lambda\bar\alpha>0$, $\beta=\lim\delta\bar v/(1-\bar v)=\bar\lambda>0$, $k=\bar\lambda/\bar\mu>0$. The coefficient of $a_V$ in $F_3$ equals 1 by $R\in F_0\cap F_2\cap F_3$, since $a_R=CR/a\ge e$, $b_R=0$. The parameters $i,j$ are recovered from $E,S$, and $n$ from $G$. Multiplying the canonical inequality $\bar q_1>\bar v$ in the strict region by the scaling parameter and passing to the limit gives $n\ge\beta j$, where the multiplier is $\delta$. From $w_S/c_S\le\beta$ we see that $\beta j\ge k$.

Put $q=k/\alpha$, $m=n/\alpha$, $z=AP/a$ and $T_0=a(1-z)=CP$. Then $m\ge q$. Moreover, $m=c_G/b_G\le b/e-1$ by $CG\ge e$, and $j=(1-s)/s$. The point $P$ satisfies $a_P=\alpha c_P$, so $z=1/(1+\alpha)$. The segment starting at $P$ and passing through $T$ in $F_0\cap F_1$ points toward

$$
Z=C+\frac1{1+q}(B-C).
$$

Indeed, in the limiting base plane both points satisfy $a_V+k b_V=\alpha c_V$. The point $P$ has $b_P=0$ and is distinct from $T$. The rays from $P$ toward $A,R$ point in the same direction, while at $Q$ two rays are opposite. Therefore $K_Q=0$, $K_P=2\theta$, where $\theta=\angle CPZ$, and

$$
\cot\theta=\frac{(1+q)T_0-b y}{b\sin\varphi}.
\tag{2}
$$

Write $H=K_A+K_B+K_C+K_D$. As in Note 15, $H\le6\pi$. If $q\le j$, then $\sin\theta=b\sin\varphi/((1+q)|PZ|)\ge v\sin\varphi\ge 3/50$ by (1). In this case $K_P\ge0.12$ and we already have the conclusion. Henceforth $m\ge q>j$.

## 2. The length TX links the angle to the volume

The segment $ES$ contains $T,X$, since all these points satisfy $c_V=i a_V+j b_V$ in triangle $ABC$. For $T$ consider the form $a_V+k b_V-\alpha c_V$, and for $X$ the form $a_V+n b_V-\alpha c_V$. At $E$ both values are $-\alpha Y$, where $Y=1-u/T_0$. At $S$ we get $\alpha s(q-j)$ and $\alpha s(m-j)$. The values at the right endpoint are positive, so $Y\ge0$. If $Y=0$, then $T=X=E$, contradicting the length of $TX$. Thus $T_0>u$, in particular $a>u+2e$. We have

$$
\frac{ET}{ES}=\frac{Y}{Y+s(q-j)},\qquad
\frac{EX}{ES}=\frac{Y}{Y+s(m-j)}.
$$

Since $m\ge q$, point $T$ is farther from $E$ than $X$ is. Writing $L=ES=\sqrt{u^2+v^2-2uvy}$, from $TX\ge e$ and $m\le b/e-1$ we obtain

$$
\frac{Y}{Y+s(q-j)}
\ge \frac eL+\frac{Y}{Y+v/e-1}=\tau.
$$

The denominators are positive by $m>j$. Hence

$$
s(1+q)T_0\le u+(T_0-u)/\tau
=u+\left(\frac{e}{L(T_0-u)}+\frac1{T_0v/e-u}\right)^{-1}.
$$

The last expression increases with $T_0$. Replace $T_0$ by $T_1=a-2e$ and write

$$
\Omega=\left(\frac{e}{L(T_1-u)}+\frac1{T_1v/e-u}\right)^{-1}.
$$

If $\mathcal C\ge0.997954$, then $\theta<0.0194$ by $H\le6\pi$. In particular the cotangent is positive. Now (1) and (2) give

$$
0<\cot\theta\le (u+\Omega-vy)\frac{u h}{3/50}. \tag{3}
$$

## 3. Bounding the sum of angular defects at the extreme vertices

Let $\psi_A=\angle ACD$, $\psi_B=\angle BCD$, $\omega_E=\angle CDE$, $\omega_S=\angle CDS$, $\chi=\angle EDS$. The directions at $A,B,C,D$ give the exact equality

$$
H=6\pi+\varphi-\psi_A-\psi_B-\omega_E-\omega_S-\chi .
$$

We have $\psi_A+\psi_B\ge\varphi$ by the triangle inequality, and each of $\psi_A,\psi_B$ is at least $\arcsin h$, since $CD\le1$. Also $\omega_E+\omega_S+\chi\ge2\max(\omega_E,\omega_S)$. More precisely,

$$
DE^2\le1-u(a-u)\le1-2eu,\qquad
DS^2\le1-v(b-v)\le1-2ev.
$$

These bounds follow by quadratic interpolation of the distances along $CA,CB$, with both endpoint distances at most 1. The areas of triangles $CDE$ and $CDS$ give $\sin\omega_E=u\sin\psi_A/DE$ and $\sin\omega_S=v\sin\psi_B/DS$. Therefore, for $M=\max(u,v)$,

$$
H\le6\pi-\max(0,2\arcsin h-\varphi)-
2\arcsin\frac{Mh}{\sqrt{1-2eM}} . \tag{4}
$$

## 4. Verification on a compact three-dimensional domain

We work on the box $0.06\le u,v\le0.96$, $0.06\le h\le1$. The lower bounds follow from $huv\sin\varphi=3/50$ and the fact that all factors are at most one. The upper bounds for $u,v$ follow from $a\ge u+2e$, $b\ge v+2e$. We check the two signs of the cosine separately

$$
y=\pm\sqrt{1-\left(\frac{3/50}{uvh}\right)^2}.
$$

We use the following additional constraints.

1. In the projection onto $ABC$, the foot of the perpendicular from $D$ must lie at a distance of at least half the length of $CA$ from one of its endpoints, that is, at least $a/2$. Applying the same argument to $CB$ gives $h^2\le1-\max(a,b)^2/4$. This bounds $h$ from above using lower bounds on $u,v$, and then bounds $a$ from above using the lower bound on $h$.
2. Let $b_0$ equal the lower bound on $v$ in the box plus $2e$, and let $c$ be the upper bound on $y$. When $b_0>c$ we have $b\ge b_0>ac$, since $a\le1$ and $b_0>0$. Therefore $a^2+b_0^2-2ab_0c\le a^2+b^2-2aby=AB^2\le1$ and $a\le b_0c+\sqrt{1-b_0^2(1-c^2)}$.
3. To bound $L^2=u^2+v^2-2uvy$ from above, substitute the lower bound on $y$. The expression is convex in each of $u,v$ separately, so checking the four corners of the rectangle suffices. Also, $L\le1$.
4. In $\Omega$ substitute the upper bounds for $T_1,L,v$ and the lower bound for $u$. Both fractions inside the reciprocal decrease under these substitutions.
5. As a lower bound for $\arcsin x$ in (4), use the maximum of the three tangent lines $x$, $\pi/4+\sqrt2 x-1$ and $\pi/3+2x-\sqrt3$. For a positive lower bound $y_0$ we have $\varphi\le2\tan(\varphi/2)\le2\sqrt{(1-y_0)/(1+y_0)}$. In the remaining cases $\psi_A+\psi_B\ge\varphi$ suffices.

If $\mathcal C\ge0.997954$ and $\theta<0.0194$, we must have

$$
H\cot\theta\ge\frac{2\mathcal C}{1-\mathcal C}(1-\theta^2/2)>975 .
$$

However, the interval product of the upper bounds (3) and (4) on every terminal box is strictly less than 975. If the upper bound fails to exclude a box, the script bisects it along its longest coordinate and checks both halves. If it reaches the prescribed minimum size without excluding the box, the program terminates with an error. For nonpositive cosine the search visited 455 tree nodes, and for nonnegative cosine it visited 23,649 nodes. These counts include internal nodes.

From the repository root, run

~~~powershell
python -B -m experiments.evolution.exclude_dr
~~~

The code uses integer arithmetic. Interval endpoints are represented in units of $10^{-24}$ and rounded outward. The function isqrt rounds down, while sqrt_up and ceildiv round up. For $\pi$ the code uses two alternating series in Machin's formula. Rounded up to 12 decimal places, the upper bounds on the product are 974.495418213815 and 974.999972025397. A second implementation using Decimal intervals in the local notebook confirmed the result and the number of nodes visited. Both implementations check the same geometric inequalities.

Thus, after the exclusion of A and B in Note 15, only the pure angle profiles C and D remain for maximizing sequences with projection from C or D. This argument cannot exclude equalities that add no degenerate angles. Cases without projection also require separate analysis.

Taking the [previous exclusion](18-curvature-angles.md) into account leaves seven candidates out of 21 — the empty set, R, RT, S, SU, C and D. The respective numbers of degenerate angles are 0, 3, 6, 3, 6, 9 and 9. This gives an upper bound on the list. We have yet to establish which patterns are compatible with global maximality. There has been no external review.

Subsequently [Note 28](28-curvature-candidates.md) excludes RT and SU, leaving at most five profiles.
