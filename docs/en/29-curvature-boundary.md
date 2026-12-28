# 29. The maximum over the entire D and C boundaries

**English** · [Русский](../29-curvature-boundary.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Limit coordinates](15-curvature-domain.md) · [Angle profiles](18-curvature-angles.md) · [The curve](20-curvature-curve.md)

**Claim, with an internal computer check.** Fix diameter 1, minimum edge length $e=1/50$, minimum face area $1/100$ and volume at least $1/100$. Suppose a limit of strict realizations has all vertices except $D$ in $ABC$ (event D), or the symmetric event C. Then

$$
\mathcal C\le C_*,\qquad
0.99795416695418331804972925<C_*<0.99795416695418331804972926 .
$$

Equality singles out the limit in [Note 17](17-curvature-peak.md) up to isometry and the allowed relabellings. We now **derive** the active constraints of [Note 20](20-curvature-curve.md) on these two boundaries. We impose none of its extra equalities at the start. In conjunction with [Note 15](15-curvature-domain.md) this resolves the optimization over limits with coinciding planes. [Note 39](39-curvature-supremum.md) gives the exact supremum at the original thresholds and proves nonattainment. The claim awaits external review.

## 1. Coordinates on D

By symmetry it suffices to treat D. We use $G=135,\ X=136,\ Y=346$ (respectively $F,M,L$ in Note 20). In this note $u,v$ are **distances**, as in [Note 23](23-curvature-exclusion.md). Set

$$
a=CA,\quad b=CB,\quad c=CD,\quad
u=CE,\quad v=CS,\quad p=CP,\quad r=CR,\quad q=CQ,\quad g=CG,
$$
$$
\varphi=\angle ACB,\quad y=\cos\varphi,\quad s=\sin\varphi,
\qquad L=ES=\sqrt{u^2+v^2-2uvy}.
$$

Let $\xi,\zeta$ be the scalar projections of $D-C$ onto the unit rays $CA,CB$, and $h_D$ its height above $ABC$. The volume is that of $CDES$. Thus

$$
h=\frac{0.06}{uvs}\le h_D,\qquad
h_D^2=c^2-\frac{(\xi+\zeta)^2}{2(1+y)}-\frac{(\xi-\zeta)^2}{2(1-y)}. \tag{1}
$$

Use the coordinates of §1 of Note 17. To avoid a collision, write the coefficient of $a_V$ in the equation of plane 3 as $p_3$. For the barycentric coordinates of each vertex other than $D$ the fourth coordinate before collapse is $w_V$, with

$$
F_0:w_V=a_V+kb_V-G_0c_V,\quad F_1:w_V=\alpha c_V,\quad
F_3:w_V=p_3a_V+nb_V,\quad F_4:w_V=\beta c_V,\quad F_6:c_V=i a_V+j b_V.
$$

Here $G_0$ is a coefficient. These equations persist in the limit. In the compact notation of §3 of Note 15, with bars on its variables, we have $\bar\beta=1$, $\bar\alpha<1$, $\bar\lambda,\bar\mu>0$, $\bar t>0$. Indeed the first three facts follow from that note, and $\bar t=0$ would make $P=R$. Taking $w_V=\delta d_V$ before the limit gives $G_0=\bar\lambda(1-\bar t)$, $\beta=\bar\lambda\bar t$, $\alpha=\beta\bar\alpha>0$, $k=\bar\lambda/\bar\mu$. The coefficients at $R,G,E,S$ follow from incidence. The ordering in Note 15 gives $p+e\le r\le a$, $v+e\le q\le b-e$, $g\ge e$, $a-u\ge e$. The inequalities on the endpoints of the line of faces 3 and 6 give $n\ge\beta j$ and $p_3\le\alpha i$ by passage to the limit. In particular $g<v$ since $n/\alpha=b/g-1$ and $j=b/v-1$.

Write

$$
f=G_0+\alpha=\frac p{a-p},\quad \lambda=\frac\alpha f\in(0,1],\quad
\rho=\frac{p}{b}(1+k/f),\quad
k=\frac{b\rho-p}{a-p},\quad G_0+\beta=\frac{kq}{b-q}.
$$

At $P$ the rays to $A,R$ coincide, while at $Q$ the rays to $B,S$ are opposite. The line through $P,T$ meets the line $CB$ at distance $p/\rho$ from $C$. Its direction from $P$ has positive $CB$ component because $T\ne P$. Thus $K_Q=0$, $K_P=2\theta$, $\cot\theta=(\rho-y)/s$, $0<\theta<\pi$.

Let $\psi_A,\psi_B$ be the angles of $CA,CB$ with $CD$ and write $\omega_E=\angle CDE,\ \omega_S=\angle CDS,\ \chi=\angle EDS$. As in Note 23 the sum $H$ of the four extreme defects satisfies

$$
H=6\pi+\varphi-\psi_A-\psi_B-\omega_E-\omega_S-\chi\le6\pi,
\qquad \mathcal C=\frac H{H+2\theta}. \tag{2}
$$

Only $\mathcal C\ge0.997954166954$ needs consideration. Then $\theta<0.0194$ and $H\cot\theta>975.4$ by $\theta\cot\theta\ge1-\theta^2/2$. Consequently $\rho v>2$ using $v s\ge0.06$ and $v y\ge-1$.

## 2. Two short edges

The inequality $n\ge\beta j$ becomes

$$
W=(\rho q-p)\frac{b-v}{b-q},\qquad
\lambda=\frac{g W(1+\sigma)}{p(v-g)},\quad \sigma\ge0. \tag{3}
$$

Both $T,X$ lie on $ES$. In the plane of the limit, the line of planes 1 and 3 cuts $CA$ at distance $K$ from $C$ and $CB$ at $G$. Substituting $p_3=1-G_0(a-r)/r$ yields

$$
\frac1K=\frac1r+\frac{1/p-1/r}{\lambda},\qquad u\le K\le p.
$$

The first inequality follows from $p_3\le\alpha i$. The line of planes 0 and 1 separates $X$ on the $E$ side from $S$, by the weak limit of the sign of face 0 at $X$. Equality $u=p$ would imply $X=T=E$. Interpolating on $ES$ now gives

$$
\frac{ET}L=\frac{p-u}{\rho v-u},\qquad
x=\frac{EX}{XS}=\frac{g(1-u/r)}{v-g}-\frac{u(1-p/r)}{W(1+\sigma)},
\qquad F=\frac{ET}L-\frac{x}{1+x}-\frac eL\ge0. \tag{4}
$$

Use unit vectors along $CA,CB$ as a basis. For $U$ its coordinates $(x_U,y_U)$ satisfy

$$
x_U/d+y_U/q=1,\quad x_U=r(1+m y_U),\quad
d=a-\frac{(a-p)a(b-q)}{q(b\rho-p)+(a-p)(b-q)},\quad
m=\frac{\lambda/g-\rho/p}{1-\lambda}.
$$

These follow by eliminating $w_V$ first between planes 0 and 4 and then between 0 and 3. In fact $r\le d$ before any test on $m$. At $R$ we have $a_R/c_R=G_0+\lim\delta q(R)/(1-q(R))\le G_0+\beta$ in the notation of Note 15, with $q(R)$ the plane parameter there. For $m\ge0$ we obtain

$$
e\le RU=(d-r)\frac{\sqrt{1+2yrm+r^2m^2}}{d/q+rm}
\le(d-r)\max(1,q/d). \tag{5}
$$

For $\lambda=1$ the second line equation gives $y_U=0$ if $\lambda/g>\rho/p$, and $RU=d-r$. In the possible equality case $\lambda/g=\rho/p$ as well, use the test below only with **strict** inequality. The bound implies $r\le a-e$ for $a\ge q$, and $r\le a(1-e/q)$ otherwise.

## 3. A three-dimensional outer estimate

We give details of the integer subdivision in [screen_d.py](../../experiments/evolution/screen_d.py). It covers $(u,v,h)$ for both signs of $y$, starting with $[.06,.98]\times[.06,.96]\times[.06,1]$. Each split bisects a longest side. All clipping and rejection tests are necessary conditions.

First obtain a lower bound on $\rho$ from (2). The coarse estimate uses §3 of Note 23 with $M=\max(u,v)$ and the weaker denominator $\sqrt{1-eM}$ because $a-u\ge e$. We have $a,b\le2\sqrt{1-h^2}$ from projecting $A,B,C$ into a disc of radius $\sqrt{1-h^2}$. The inequality $AB\le1$ supplies $a\le by+\sqrt{1-b^2(1-y^2)}$. To use a lower bound $b\ge b_->y$, keep $0\le a\le1$ fixed. The squared distance $a^2-2aby+b^2$ increases in $b$ on this range since $b-ay>0$. Hence $a^2-2ab_-y+b_-^2\le1$. Solving this inequality justifies substituting $b_-=v+2e$ when applicable.

In (4) lower $g,\sigma$ to their known lower bounds and replace $W$ by

$$
W_0=(\rho(v+e)-p)(1-v)/(1-v-e)\le W.
$$

Indeed $W$ increases with $q$ and decreases with $b$. Use the positive part of the resulting lower bound for $x$. To obtain an upper bound for $F$, first decrease $\rho$ to its lower bound, then increase $r$ to its upper bound, then increase $p$ up to the allowed cap, at most $r-e$. Each change increases the estimate or leaves it fixed.

* Decreasing $\rho$ increases $ET/L$ and decreases the lower bound on $x$.
* The derivative of that lower bound in $r$ is nonpositive by (3) and $\lambda\le1$. This remains true with the replacements just made.
* Its derivative in $p$ is at most $u/(r(\rho v-p))\le1/(\rho v-u)$, since $\rho v>2\ge u+p$. This last expression is the derivative of $ET/L$. The estimate survives taking the positive part and applying $x\mapsto x/(1+x)$.

Use $r\le a$ initially. Whenever $W_0>\rho(v-e)$, (3) gives $\lambda/g>\rho/p$, so (5) improves the bound. The test persists as $\rho$ increases. For $a<.98$ the bound $r\le a(1-e)$ suffices. For the upper estimate on $ET/L$ the code also uses

$$
\frac{ET}L\le\frac{(p-u)u}{(vy-u)u+0.06\cdot975.4/(Hh)}
$$

when the numerator increases with $u$ on the box. The quadratic in the denominator takes its minimum at an endpoint.

### Sharpening the angles

Once $.33\le u\le.46$, $v\ge.94$, $h\ge.82$, $a\ge.99$ and $y>.96$, use

$$
m_c(z)=\frac{c^2+z^2-1}{2z},\quad \xi\ge m_c(a),\quad \zeta\ge m_c(b),\quad
\epsilon=\xi+\zeta-m_c(a)-m_c(b)\ge0 .
$$

In (1) drop the last square and lower the sum of projections. The resulting upper bound for $h^2$ increases with $c^2$ and decreases with either base length. Indeed $m_c$ increases in $z$ and the derivative in $c^2$ of the bound is $1-(m_c(a)+m_c(b)+\epsilon)(1/a+1/b)/(2(1+y))>0$ for the lower values $0,.003$ of $\epsilon$ used here.

For the projected direction of $CD$ at angle $t$ to a base ray the angle in space is $\arccos(B\cos t)$, where $B\le\sqrt{1-h^2}$. This function is convex on $[-\pi/2,\pi/2]$ by two differentiations. The projections are positive. Therefore the sum of the two angles at $C$ is least at the bisector for fixed $B$, giving

$$
\psi_A+\psi_B\ge 2\arcsin\sqrt{1-(1-h^2)(1+y)/2}.
$$

For $d_S=\sqrt{1-2ev}$, we have $\cos\omega_S\le(1+d_S^2-v^2)/(2d_S)$. In the cosine law the expression increases with both $c$ and $DS$ in this range since both are at least $.82$ and $v\ge.94$. The displayed upper bound decreases with $v$.

Finally

$$
\chi+\omega_E-\omega_S\ \ge\ \frac{0.06^2}{2uv L\cdot0.684}. \tag{6}
$$

Indeed, let $\gamma$ denote the angle between the projections of $CE,CS$ perpendicular to $CD$. Then $\sin\gamma=h_D s/(c\sin\psi_A\sin\psi_B)$. The cosine law on the sphere gives

$$
\cos(\omega_E-\omega_S)-\cos\chi
=\sin\omega_E\sin\omega_S(1-\cos\gamma)
\ge\frac{0.06^2}{2uv c^2\sin\psi_A\sin\psi_B\,DE\,DS}.
$$

Since $DE,DS\ge.82$ and $L\le1$, $\chi$ is acute. Divide by $\sin\chi$ to lower-bound $\chi-|\omega_E-\omega_S|$. Here $DE\,DS\sin\chi\le DE\,L$, $DE^2\le1-u(a-u)<.9^2$, and $c^2\sin\psi_A\sin\psi_B\le.76$ by $c^2-m_c(z)^2\le1-z^2/4$ at both base lengths. This proves (6).

### Output

The program rounds outwards with integer arithmetic at scale $10^{24}$, using tangent lower bounds for arcsine and $\varphi\le2\tan(\varphi/2)$. The first two intermediate enclosures and the final one are

$$
\begin{array}{c|ccc}
 &u&v&h\\ \hline
1&(.33,.46)&(.94,.96]&(.82,.87)\\
2&(.36,.41)&(.957,.96]&(.861,.866)\\
3&(.373,.4)&(.959,.96]&(.8635,.8652)
\end{array}
$$

The same exclusions give

$$
a>.999,\ c>.998,\ \epsilon<.003,\ g<.02008,\ p>.9593,\ \sigma<.15,\ \rho<13.6. \tag{7}
$$

## 4. Why all thirteen remaining constraints are active

We maximize in a **relaxation**. This avoids assuming that an arbitrary variation of a degenerate model is a limit of strict models. Take the closed second box, $a\ge.998$, $c\ge.99$, $p\ge.95$, $3\le\rho\le15$, $g\le.025$, $\sigma\le.3$, $y\ge.96$. Use the variables $a,b,c,\xi,\zeta,y,u,v,p,r,q,g,\rho,\sigma$. Keep the five diameter bounds on $CA,CB,CD,AD,BD$, volume, and the six edge bounds on $PR,RU,QS,BQ,TX,CG$ using (3)–(5). Keep $\sigma\ge0$. Require $r\le a$, $u\le p$, $q\le b$, $m\ge0$ in its undivided form $\lambda/g\ge\rho/p$, $0\le\lambda\le1$, $d\ge r$ and $x\ge0$. Use (5) with numerator and denominator multiplied by $1-\lambda$, using $(1-\lambda)m=\lambda/g-\rho/p$ even at $\lambda=1$. The lower bound on $\rho$ follows from (2), $v s\ge0.06$ and $y>.96$ in the second box. We also impose $0\le y\le1$ and (1), with $h$ defined by that equation. All denominators are bounded away from zero. In particular $\lambda/g>\rho/p$ follows from $W_0>\rho(v-e)$ in this region. The tetrahedron exists by (1), and $AB<1$ follows from the lengths and $y$. This is a compact set.

All D competitors above the cutoff belong to this set by the preceding exclusions. Conversely the estimates from the second box onward use only these relaxed conditions. Any maximizer above the cutoff thus obeys the third box and (7). All artificial constraints are slack there. The code also checks $0<\lambda<1$, $x>0$, $d>r$ and $\rho>12.6$. For the last bound use (2) and the upper enclosure of $H$. For the projection difference use $|\xi-\zeta|<.00351$, since $|a-b|<.001$ and $m_c'(z)<.51$. The true squared height lies in $[.745,.751]$.

At fixed $y$ use the following local coordinates, subtracting the threshold constants so that each coordinate increases into the feasible region.

$$
F,\ RU,\ CG,\ \sigma,\ PR,\ \log V,\ 1-AD^2,\ 1-BD^2,\ 1-a,\ 1-b,\ 1-c,\ QS,\ BQ .
$$

We check the derivatives of $\log(H/\theta)$, which orders the models in the same way as $\mathcal C$. The [interval calculation](../../experiments/evolution/boundary_d.py) uses the chain rule on the **whole final box**. First take $r=p+PR$, $q=b-BQ$, $v=q-QS$. With $u$ still independent, eliminate $p$ by $RU$ and then $\rho$ by $F$. The two pivots are strictly negative. To differentiate (5) stably the code uses $J=1/m$ and writes

$$
RU=(d-r)\frac{\sqrt{1-2rJ(1-y)/(r+J)^2}}{1+(d/q-1)J/(r+J)} .
$$

Next $u=6V/(v s h_D)$. Substitute the projections from the two squared distances. At fixed $y$,

$$
\frac12\,d(h_D^2)=c\,dc-S_\xi\,d\xi-S_\zeta\,d\zeta,\qquad
S_{\xi,\zeta}=\frac{\xi+\zeta}{2(1+y)}\ \pm\ \frac{\xi-\zeta}{2(1-y)} .
$$

These substitutions have nonzero pivots. The thirteen derivative intervals are all strictly negative. If any one of these thirteen constraints had slack, decreasing its coordinate slightly while keeping the other twelve and $y$ fixed would improve the objective in the relaxation. This contradicts maximality.

Thus all thirteen equalities hold. In particular $\sigma=0$ gives $n=\beta j$. Together with the collapse onto $ABC$, this is exactly the system of Note 20. The reduced coordinates there follow from the same incidences. In particular the signs of (4) and (5) select the same segments, and $G_0\ge0$. To apply the interval check directly, take the variables of Note 20 to be $x_{20}=\sqrt{2-2y}\in(.17,.21)$, $z_{20}=1-p\in[.04,.0407)$, $k_{20}=(\rho-p)/(1-p)$. These obey its two equations and lie in its rectangle. The positive branch in (1) there follows from $r<d$ and the narrow bounds on $z_{20}$ as in its §3. The quadratic root in (3) there is the increasing crossing by $ET>EX$ and $0<\lambda<1$. Thus the upper bound applies to the relaxed maximizer without assuming anything about the omitted inequalities. The limiting construction of Note 17 attains equality in the closure of strict models. Reversing the labelling gives the assertion for C.

## 5. Reproduction

Run from the root with Python 3.12 and assertions enabled.

~~~sh
python -B -m experiments.evolution.screen_d
python -B -m experiments.evolution.boundary_d
python -B -m experiments.evolution.curve
~~~

The first program visits 43,351 nodes over 13 covers. The second encloses the 13 derivatives with outward rounding. The third checks the one-dimensional optimization. None of the three requires an optimizer or a GPU.
