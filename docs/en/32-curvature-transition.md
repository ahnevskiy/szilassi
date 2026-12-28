# 32. The transition between the two curvature limits

**English** · [Русский](../32-curvature-transition.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.4](../research-map.html#8.4) · [Sections](19-curvature-slices.md) · [Short edges](26-curvature-orders.md) · [Existence](30-curvature-scales.md) · [Checks](../../experiments/evolution/check_flat_orders.py)

For strict Szilassi polyhedra of diameter one let $e,a,w$ be lower bounds on the shortest edge, the smallest face area and volume. Write $G=1-\sup\mathcal C$, where $\mathcal C$ is the share of positive angular defect carried by the four extreme vertices. The results use the finite classification from Notes 05 and 13. They await external review.

## 1. Results

**All three thresholds tending to zero.** Let $e,w>0$, $a\ge0$. With no restrictions on the ratios,

$$
\boxed{\displaystyle
G(e,a,w)=(1+o(1))\min\left\{F_0 w^2,\ ew S_{a/w}\right\},
\qquad F_0=\frac{324\sqrt3}{5\pi}=35.726112423\ldots .} \tag{1}
$$

Here $S_\lambda$ is the explicit planar minimum (14) of [Note 26](26-curvature-orders.md), further reduced there in §§ 6–6.1. In particular

$$
S_\lambda=8.925418375\ldots \quad(0\le\lambda\le5.111928049\ldots),
\qquad S_\lambda\sim\frac4{3\pi}\lambda\quad(\lambda\to\infty).
$$

For example, if $a=w$ the two leading terms cross at $e/w=F_0/S_1=4.002738126\ldots$. At that ratio two different families of strict models approach the same leading coefficient. No intermediate degeneration improves their minimum to leading order. This does not imply attainment for any positive triple of thresholds.

**Only the volume threshold tending to zero.** The two remaining thresholds now stay at their original values. We obtain

$$
\boxed{\displaystyle 37.89473<
\lim_{w\downarrow0}\frac{G(0.02,0.01,w)}{w^2}
<40.44129 .} \tag{2}
$$

Existence of this limit follows from [Note 30](30-curvature-scales.md). The earlier example in § 2 of Note 14 has coefficient about 965.57. The upper bound here comes from a different family. [Note 35](35-curvature-flat.md) subsequently determines the exact coefficient in (2). The original problem at $w=0.01$ remains a separate question.

## 2. Preliminary estimates

Put $m=\max(a,w)$, $\rho=\sqrt3/2$. The function $S_\lambda$ is continuous. For positive ratios, changing $\lambda$ by a factor $d\ge1$ changes the minimum by a factor between 1 and $d$, by (14) of Note 26. It is constant near zero. For the assertion at infinity, the area term in that formula gives $S_\lambda/\lambda\ge4/(3\pi)$ by $H_*\le6\pi$, $P_0\ge2$ and $b\le1$ in the notation of that formula. For any fixed planar choice the area term eventually dominates. Taking the choices in the last paragraph of § 5 of Note 26 gives the matching upper limit. In particular $w S_{a/w}\asymp m$.

We may pass to subsequences on which $a/w$ and $em/w^2$ have limits in $[0,\infty]$. If $em=o(w^2)$, (1) follows from Note 26, including the case $a/w\to\infty$. For the remaining lower bounds we use

$$
em\ge c w^2,\qquad e/w^2\to\infty \tag{3}
$$

for some fixed $c>0$. The second condition follows from the first when $m\to0$. Both hold for (2) as well.

Consider any sequence of strict models with $1-\mathcal C=O(w^2)$. It suffices to study these sequences by Note 14. Let $K=K_P+K_Q$ be the sum of the two nonextreme positive defects and $H$ the sum of the four extreme defects. Then $K=O(w^2)$ since $H\le8\pi$. Use the labelling with $k\le1$ in [Note 19](19-curvature-slices.md), set $D=0$, and recall

$$
\begin{gathered}
W(q)=(1-q)C,\quad f(q)=\gamma(1-q)+\delta q,\quad
s=v-u,\qquad t=\frac{k+f(v)}{1+f(v)},\qquad r=\frac{\gamma-\delta}{1+f(v)},\\
B_q=(A-W(q))\times(B-W(q)),\quad \Sigma_q=|B_q|,\quad
N=-B_u,\quad B'=B_v,\quad C'=(A-C)\times(D-C),\quad D'=(B-C)\times(C-D),\\
-B'=N+s(C'+D'),\qquad
\Delta=|\det(A,B,C)|\ge6w .
\end{gathered} \tag{4}
$$

Here $r$ denotes $r_*$ of Note 24, distinct from the parameter of vertex $R$. Formula (7) of Note 19 gives $t=O(w^2/\Delta)=O(w)$, since $t\ge1/2$ would give $K\ge\Delta/\rho$. Thus $k\le t$ and $f(v)=O(t)$. The point $E$ satisfies

$$
E=z A+(1-z)W(v),\qquad 0<z<t,\qquad e\le |ED|\le t+1-v. \tag{5}
$$

By § 3 of [Note 24](24-curvature-bound.md), the cone at $P$ contains the triangle of rays $-B',C',J$, with

$$
J=t C'+D'-rB',\qquad |\det(-B',C',J)|=\Delta^2 .
$$

When $r<0$ we may add a positive multiple of $-B'$ to $J$ to replace it by $t C'+D'$. The tetrahedron on three unit rays gives the area bound

$$
K_P\ge
\frac{\Delta^2}{2\Sigma_v |C'|\big((1+t)\rho+\max(r,0)\Sigma_v\big)}. \tag{6}
$$

We distinguish two cases after passing to subsequences. All bounded points and vectors used below may also be taken to converge.

## 3. Bounded $r\Sigma_v$ from above

### 3.1. Only one vertex keeps its first coordinate

From (6) we have $\Delta\asymp w$ and $\Sigma_v,|C'|$ bounded away from zero. In particular $r$ is bounded from above. First we show that $v$ stays away from zero. Otherwise $f(u)=f(v)+r(1+f(v))s\to0$, since $s\le v$. In barycentric coordinates every vertex of face 0 has first coordinate at most $\max(f(u),f(v))$. For points on face 6 it is at most $(1-u)/i<f(u)$ because their section parameters are at least $u$ and $i f(u)>1-u$ by § 4 of Note 19. Thus in this case every vertex except $A$ has first coordinate tending to zero.

Whenever this happens,

$$
6V=\Delta(s+o(1)). \tag{7}
$$

Indeed $A$ has neighbors $B,P,E$, with $P,E$ tending to $W(u), W(v)$ in barycentric coordinates. Triangulating each incident face from one neighbor of $A$ leaves only the three triangles at $A$ in the limiting determinant sum. The tetrahedron on $A,B,W(u),W(v)$ occupies fraction $s$ of the hull volume. Formula (7) contradicts $V\ge w$ if $s\to0$. Hence $v$ is bounded below, and $r\ge -O(t)$ since $\delta v\le f(v)$.

**Claim.** We have $r\to0$. If instead $r$ tends to a strictly positive limit, then $1-v\le t/r$, so $t\ge c' e$ by (5) for some $c'>0$. Thus $K_Q=o(t)$ by (3). We now obtain the opposite conclusion from the three rays at $Q$.

The original triangle $-B',C',J$ and its determinant show that $|J|$ stays bounded below. The angle between $B'$ and $J$ tends to $\pi$ by the first inequality of (5) in [Note 16](16-curvature-cones.md), since $K_P/\Delta\to0$. Thus along a subsequence $J=-\xi B'+o(1)$ for some $\xi>0$. Write $X=B-W(v)$, $Z=A-W(v)$, $Y=C-D$. At $Q$ the rays to $B,S,U$ are proportional to $X,\ X+(t/r)Y,\ -(X-tZ)$. The first two and the opposite of the third are close since $|X|\ge\Sigma_v$. Subtracting the small angle between the first two from the sum of the other two small angles gives

$$
\frac{|X|^2 K_Q}{t}
= |B'|+|B'-D'/r|-|D'/r|+o(1).
$$

Indeed $X\times(X-tZ)=tB'$ and $X\times Y=D'$, and each small angle equals its sine up to $o(t)$. Since $D'=(r-\xi)B'+o(1)$, the right side is

$$
|B'|\left(1+\xi/r-|1-\xi/r|\right)+o(1),
$$

bounded away from zero. This proves the claim.

Now $f(u)\to0$ and all first coordinates except that of $A$ tend to zero by the same bounds. Thus (7) holds and $s$ is bounded below.

### 3.2. The three limiting normals

The full cone at $P$ has rays

$$
N,\ C',\ U_* = D'+\frac{\gamma-\delta}{1+f(u)}N+\frac{k+f(u)}{1+f(u)}C' .
$$

Their determinant has magnitude $\Delta^2$. Since $r\to0$, $U_*=D'+o(1)$. The tetrahedron bound forces all three lengths to stay away from zero. At the limit all three vectors are normal to the same plane, since $\Delta\to0$, $|C'|$ stays positive and the four hull points become coplanar. They must point the same way. Indeed, for unit rays the formula in § 2 of Note 16 gives

$$
2\sin(K_P/2)=
\frac{2\Delta^2}{|N||C'||U_*|\sqrt{2(1+d_{12})(1+d_{23})(1+d_{31})}},
$$

where $d_{ij}$ are pairwise cosines. Any opposite pair would contradict $K_P=O(\Delta^2)$. Consequently

$$
K_P\sim\frac{\Delta^2}{2|N||C'||D'|},\qquad
\Sigma_v=|N|+s|C'|+s|D'|+o(1).
$$

The arithmetic-geometric mean inequality yields $s^2 |N||C'||D'|\le\Sigma_v^3/27+o(1)$. By (7), $V\ge w$ and $H\ge4\pi$ from the supporting directions in Note 06,

$$
\frac{1-\mathcal C}{w^2}\ge\frac{486}{H\Sigma_v^3}+o(1). \tag{8}
$$

### 3.3. The four extreme defects

Put $\theta=\angle AW(v)B$. At $A$ the sum of the three angles is at least twice the angle between the rays to $B,E$. At $B$ use the rays to $A,Q$. This follows from the triangle inequality for angles. The rays $AE,BQ$ point exactly to $W(v)$. Using the angle sum in triangle $ABW(v)$ and bounding each other defect by $2\pi$ gives

$$
H\le6\pi+2\theta.
$$

Write $e_*$ for the limit of $e$. In the limiting plane take $CD$ as the horizontal axis. At the limit $A,B$ are on opposite sides since $C',D'$ point the same way. With $h_A,h_B$ their unsigned heights, the identity (4) continued to $q=1$ gives, in the limit,

$$
\Sigma_v=\Sigma_1-(1-v)|CD|(h_A+h_B)
\le (1-e_*)\Sigma_1\le(1-e_*)\rho .
$$

Indeed $|ED|=(1-v)|CD|$ in the limit and $\Sigma_1=|A\times B|\le h_A+h_B$ since the absolute horizontal components of $A,B$ are at most one. Also $\Sigma_v\le\frac12\cot(\theta/2)$ by the cosine rule in $ABW(v)$ with $|AB|\le1$ and the arithmetic-geometric mean inequality applied to the two sides at $W(v)$.

Set $R_*=(1-e_*)\rho$ and $\theta_*=2\arctan(1/(2R_*))$. The maximum of $(6\pi+2\theta)\min\{R_*,\frac12\cot(\theta/2)\}^3$ occurs at $\theta_*$. Before that angle the expression increases, and after it the logarithmic derivative is $2/(6\pi+2\theta)-3/\sin\theta<0$. Substituting into (8) gives

$$
\liminf\frac{1-\mathcal C}{w^2}\ge
\frac{486}{(6\pi+2\theta_*)R_*^3}. \tag{9}
$$

For $e_*=0$ this equals $F_0$. For $e_*=0.02$ it is $37.894737906\ldots$.

## 4. The case $r\Sigma_v\to+\infty$

Here $1-v\le t/r=o(t)$. In the notation of § 3.1 put $\theta=\angle(X,X-tZ)$, $\omega=\angle(X,X+(t/r)Y)$. Since $|X|\ge\Sigma_v$, the angle $\omega$ is acute for large indices. Also $|X-tZ|\le1$ by convexity of the hull. Thus

$$
\sin\omega\le\frac{t}{r|X|},\qquad
\sin\theta=\frac{t\Sigma_v}{|X||X-tZ|},\qquad
\omega=o(\theta).
$$

The first bound follows by estimating the distance of $X$ to the line of $X+(t/r)Y$. Replacing the second ray at $Q$ by the first changes the defect by at most $2\omega$. Consequently $K_Q\sim2\theta$ and $t\Sigma_v=O(w^2)$.

We have $\Sigma_v\ge\max(2a,\Delta)$ by face 4 and the scalar triple product. By (5), $e\le t(1+o(1))$. Together with (3) this gives

$$
em\asymp w^2,\qquad t\asymp e,\qquad \Sigma_v\asymp m.
$$

In particular this case is impossible for (2). For (1), $m\to0$. Formula (8) in Note 19 gives $s=O(\Sigma_u\Sigma_v)$ since $K_P=O(w^2)$ and $\Delta\ge6w$. Using $\Sigma_u\le\Sigma_v+s$ yields $s=O(\Sigma_v^2)$. Also $t=O(w)$, so $1-u=o(m)$. The sine formula above and $\theta=O(w^2)$ imply that $|X||X-tZ|$ is bounded below. Formula (5) keeps $|A|$ bounded below as well. Hence, with $\Sigma=|A\times B|\sim\Sigma_v$,

$$
K_Q\sim2t\Sigma/|B|^2,\qquad
\Sigma\asymp m,\qquad |A|,|B|\ge c_0>0,\qquad 1-v=o(e).
$$

These are precisely the conclusions (3)–(4) of Note 26, with $1-u=o(m)$ as proved above. In particular we did not assume $e=o(w)$ to obtain them. The remaining arguments of §§ 2.2–2.4 there apply without change. They use $t\asymp e\to0$, the preceding estimates, $k\to0$, $r\to+\infty$ and $f(v)=O(t)$. Thus the volume and area conditions (5)–(6) there, the coupling of $ED,UY$ in (7) and the extreme defect bound give (9) of that note. Its § 5 yields

$$
\liminf\frac{1-\mathcal C}{ew S_{a/w}}\ge1. \tag{10}
$$

For $a/w\to\infty$ we use the second line of (2) there for the lower bound and $S_\lambda/\lambda\to4/(3\pi)$.

Together (9) and (10) prove both required lower bounds. To apply them to $G$, choose strict models arbitrarily close to the supremum, with an error $o(w^2)$ under (3). Every subsequence has a further subsequence of one of the two kinds just treated.

## 5. Upper bounds

### 5.1. Short edges up to and including the transition

For the second term of (1) we need the construction only when $em=O(w^2)$ and $m\to0$. Use §§ 3 and 5 of Note 26 in their stated order of limits. To check explicitly the extension to $em\asymp w^2$, fix the planar configuration and the auxiliary constants there with strict slack, and keep $\tau/e$ fixed in the notation of (10) of Note 26. Then

$$
\epsilon=(em)^2,\quad t\sim\tau,\quad r\sim1/\epsilon,\quad
\Sigma\asymp m,\quad 1-u=O(\epsilon),\quad 1-v=O(\epsilon\tau).
$$

The limiting edges other than $ED,UY$ have positive lengths, and the expansions (11) there depend only on $\tau\to0$ and $\epsilon\to0$. The area calculation (12) requires $\epsilon=o(m)$, and (5) there follows directly by continuity in barycentric coordinates. At $P$ the cost $O(\epsilon)$ is $o(em)$. At $Q$ the angle computation of § 4 above applies because $|B|$ has a positive limit and $r\Sigma_v\to\infty$. These facts give the same leading terms and allow the same limiting choices as in Note 26, with no restriction $e=o(w)$. This proves the upper bound by $ew S_{a/w}$ to relative error $o(1)$.

### 5.2. A family of flat limits

Start with any admissible plane parameters from § 2 of [Note 15](15-curvature-domain.md). Place $B,C,D$ in a horizontal plane, with $D=0$, and choose a point $A_0$ in that plane. Use $A=A_0+(0,0,h)$ with $h>0$ and apply the following change of barycentric weights to every point.

$$
(a',b',c',d')\ \longmapsto\
(h^3 a':b':c':d'). \tag{11}
$$

The colons denote homogeneous coordinates. For $h>0$ this projectivity has a positive denominator and an inverse throughout the tetrahedron. It preserves strict embedding. Equivalently multiply $k,\gamma,\delta$ by $h^3$ and divide the two coefficients of $a'$ in planes 3 and 6 by $h^3$.

At $h=0$ retain $A_0$ and drop the first weight at all other vertices. Choose the initial parameters so every limiting edge length and every limiting vector area are nonzero. Assume also that $N,C',D'$ in (4) are nonzero and point the same way in the limit. Write $L_0$ for the limiting diameter and $H_0$ for the limiting sum of the four extreme defects. Both are positive. Denote by $\nu$ the volume divided by the cube of the actual diameter.

In the limit only $A$ keeps its first coordinate, so (7) holds in the unscaled coordinates. The limiting points $U,Q$ lie on $BW(v)$ with $U$ strictly closer to $W(v)$ than $Q$. Indeed, before projection $a_U+t b_U=t b_Q$, $a_U>0$. Also $t b_Q=f(v)/(1+f(v))<1$, so $b_U/(1-a_U)<b_Q$. Thus the rays at $Q$ toward $U,B$ become opposite. At positive height their deviation from opposition is $O(h^3)$ since all three points differ from their flat positions by that order and the limiting lengths are positive. Hence $K_Q=O(h^3)$.

The full cone at $P$ in § 3.2 has all three unit rays tending to the same direction. Its spherical area tends to zero since it is contained in an arbitrarily small spherical cap. The sine formula there yields $K_P\sim\Delta^2/(2|N||C'||D'|)$. Here $\Delta=h |D'|$ because $B,C,D$ are horizontal. We obtain

$$
\lim_{h\downarrow0}\frac{1-\mathcal C}{\nu^2}
=\frac{18L_0^6}{H_0 s^2|N||C'||D'|}, \tag{12}
$$

using the limiting normals on the right. Moreover $\nu/h\to s|D'|/(6L_0^3)>0$. For every sufficiently small volume threshold $w$ we may take $\nu=w$ by continuity, with $h\to0$. All fixed positive length and area margins survive for sufficiently small $w$.

### 5.3. A witness for (2)

Use the following exact coordinates and initial plane parameters. In this display $m_3$ denotes the coefficient of $b'$ in plane 3.

$$
\begin{gathered}
A_0=(0.866,-0.5,0),\quad B=(0.866,0.5,0),\quad C=(0.77,0,0),\quad D=0,\\
u=0.25,\quad v=0.9738,\quad k=1,\quad \gamma=\delta=0.75,\qquad
l=1,\quad m_3=6.8,\quad i=3.01,\quad j=0.18 .
\end{gathered}
$$

Here $q(R)=0.75$, $q(S)=0.865$ satisfy the required strict order together with $q_0=l/(l+i)$ and $q_1=m_3/(m_3+j)$. The [rational check](../../experiments/evolution/check_flat_orders.py) gives $L_0=1$, shortest limiting edge $0.020174$ and minimum limiting area greater than $0.0175$. The signed vertical components of $N,C',D'$ are $-0.2885,-0.385,-0.385$. Enclosing the angles at the four extreme vertices gives a value of (12) strictly between $40.44128$ and $40.44129$. This proves the upper bound in (2).

### 5.4. Approaching equality in (9) as all thresholds vanish

Take $0<\zeta<1/4$ and start from

$$
\begin{gathered}
A_0=(\rho,-1/2,0),\qquad B=(\rho,1/2,0),\qquad C=(2\rho/3,0,0),\qquad D=0,\\
u=\zeta,\quad v=1-\zeta,\quad k=1,\quad \gamma=\delta=\zeta^2,\qquad
l=j=1/(2\zeta^2),\quad i=m_3=\zeta^{-4}.
\end{gathered}
$$

The strict domain holds with $q(R)=q(S)=1/2$, $q_0=\zeta^2/(2+\zeta^2)$ and $q_1=1-q_0$. As $\zeta\downarrow0$ the triangle $ABW(v)$ in the flat limit becomes equilateral of side one, and $W(u)$ tends to its centroid. We have $s\to1$, $L_0\to1$, and the three downward normals have lengths tending to $\rho/3$.

To check the extreme rays, use the limiting positions after (11). At $A$ the neighbors are $B,W(u),W(v)$, and at $B$ the two rays besides $BA$ point toward $W(u),W(v)$. The limiting angular span at each vertex tends to $\pi/3$. At $C$ the rays to $D,R$ already coincide. The projected point $G$ has weight $u/(u+m_3)=O(\zeta^5)$ at $B$ and otherwise lies toward $W(u)$, whose distance from $C$ is of order $\zeta$. Thus $CG$ also tends to the direction of $CD$. At $D$ the rays to $C,E$ coincide and $S$ tends to $W(1/2)$ because its weight at $B$ is $\zeta^2/(1+\zeta^2)$. Hence $H_0\to20\pi/3$.

For completeness we justify all length and area conditions even without computing their rates in $\zeta$. The flat coordinates in § 5.2 are rational functions of the initial plane parameters and the horizontal coordinates. This follows by solving three homogeneous linear equations for each barycentric point and then deleting its first weight, treating $A$ separately. On the strict parameter domain the denominators are nonzero. For every edge and every face, the numerator for its squared limiting length or squared vector area is a nonzero polynomial, as certified simultaneously by § 5.3. Their finitely many zero sets have empty interior. We may therefore perturb each fixed choice arbitrarily little within the open domain to keep **all** limiting lengths and areas positive. At the displayed choices the extreme rays are well defined for fixed $\zeta$, so the perturbations can be made small enough to preserve the limits just computed, as well as the common direction of the three vertical normals.

Fix the perturbed choice **before** sending $e,a,w$ to zero. Then the positive normalized limiting lengths and areas allow any sufficiently small $e,a$, regardless of their ratios to $w$. Finally let $\zeta\to0$. Formula (12) approaches $18\cdot27/((20\pi/3)\rho^3)=F_0$. This gives the first upper bound in (1). The subsequence argument of § 2 proves the joint statement for arbitrary ratios, including ratios that oscillate.

## 6. Reproduction

Run at the project root using the Python standard library.

~~~sh
python -B -m experiments.evolution.check_flat_orders
python -B -m unittest experiments.evolution.test_flat_orders
~~~

The script checks the seven plane equations, all 21 limiting lengths, seven vector areas, the volume coefficient and the limiting normals. It also checks actual strict surfaces at positive heights and evaluates the bounded projection of Note 30. For the family in § 5.4 the script uses $0.8660254037844386$ as a rational approximation to $\rho$. With $\zeta=0.001$ and $h=10^{-18}$, the strict example has

$$
35.79588 < (1-\mathcal C)/\nu^2 < 35.79589 .
$$

This example uses small edge and area thresholds. The example for the original length and area thresholds is § 5.3. The continuous results rely on the proofs above, independently of the finite samples.
