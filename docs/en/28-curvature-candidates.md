# 28. Excluding two angle profiles and restricting the inclination

**English** · [Русский](../28-curvature-candidates.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Verification](../../experiments/evolution/check_candidates.py)

Work in the strict class at unit diameter, with edge lengths at least $1/50$ and face areas and volume at least $1/100$. We study limit points of sequences along which the fraction $\mathcal C$ of positive curvature at extreme vertices tends to its supremum.

**Profiles RT and SU in the [angle table](18-curvature-angles.md) are excluded.** Either profile has a limiting fraction below 0.997897. A [verified strict example](17-curvature-peak.md) already exceeds 0.997954. Of the [seven previous candidates](23-curvature-exclusion.md), at most five remain. There is also a common restriction on the coefficients of plane 0 for all competing strict shapes.

## 1. Three rays with prescribed distances

Choose the labelling with $k\le1$ from [note 19](19-curvature-slices.md). Keep its notation for $A,B,C,D,P,Q$, the coordinates $a,b,c,d$, the plane $a+kb=\gamma c+\delta d$, the parameters $0<u<v<1$ and the function $f(q)=\gamma(1-q)+\delta q$. Write $V$ for the volume of the solid and $\Delta$ for six times the volume of the hull tetrahedron. Define

$$
s=v-u,\qquad U_0=1-u,\qquad V_0=1-v,\qquad
h=\frac{k+f(u)}{1+f(u)},\qquad t=\frac{k+f(v)}{1+f(v)}.
$$

Let $K=K_P+K_Q$ and let $H$ be the sum of the angular defects at the four extreme vertices. We prove the sufficient exclusion condition

$$
\boxed{\quad \frac{6V}{\Delta}\le U_0(1-h)+t
\quad\Longrightarrow\quad K>0.053,\qquad \mathcal C<0.997897.\quad} \tag{1}
$$

The criterion also holds in the limit when all the quantities involved converge, even if its hypothesis holds only at the limit.

Put $W(q)=(1-q)C+qD$, $X_0=A-W(u)$, $Y_0=D-C$, $Z_0=B-W(u)$ and $p=(\gamma-\delta)/(1+f(u))$. In [note 16](16-curvature-cones.md) the rays at $P$ have directions $X_0,Y_0-pX_0,Z_0-hX_0$. Here $p$ may have either sign, as in § 19.5. For $t<1/2$ we have $k<1$ and $h<1$. Consider the vectors

$$
(1-h)X_0,\qquad U_0Y_0-hX_0,\qquad Z_0-hX_0.
$$

The cone of linear functionals nonnegative on this triple is contained in the original cone at $P$. Indeed, $h-U_0p=(k+\delta)/(1+f(u))>0$, so the old second vector is a positive combination of the new first and second vectors. The other directions are unchanged. The spherical area of the new cone is at most $K_P$.

The endpoints of the new vectors are the images of $A,D,B$ under a common translation by $-W(u)-hX_0$. Their pairwise distances are therefore at most one, and the absolute determinant of the triple is $d_0=\Delta U_0(1-h)$. By the three-ray lemma in [§ 15.6](15-curvature-domain.md), if $K_P\le1/15$, then

$$
K_P\ge \frac{4d_0^2}{(3/5)^3}=\frac{500}{27}d_0^2 . \tag{2}
$$

In particular, we can always take the minimum of the right-hand side and $1/15$ when passing to a limit.

## 2. Comparing with the volume threshold

Write $\rho=\sqrt3/2$, $w=\Delta t/(3/50)\ge t$. From equation (7) of note 19, for $t\ge1/2$ we have $K\ge\Delta/\rho>0.053$. Otherwise

$$
K\ge\frac{2\Delta t}{\rho}+(1-2t)K_P
\ge \frac{69}{500}w+(1-2t)K_P . \tag{3}
$$

For $w\ge1/2$ the first term suffices. Suppose $0\le w\le1/2$ and the hypothesis of (1) holds. Then $d_0\ge6V-\Delta t\ge(3/50)(1-w)$. Combining (2) with the case $K_P>1/15$ gives $K_P\ge(1-w)^2/15$. Hence

$$
K\ge L(w)=\frac{69}{500}w+\frac{(1-2w)(1-w)^2}{15}.
$$

On this interval $L''=(10-12w)/15>0$. The tangent at $w=0.223$ is $0.0530475512+0.0001084w$, which gives the required bound. Since $H\le8\pi<176/7$, we obtain $\mathcal C=H/(H+K)<0.997897$. This proves (1). The numerical bounds have strict slack even in the limit.

## 3. Necessary inclination

If $\mathcal C\ge0.997954$, inequality (3) and $K\le(176/7)(1-\mathcal C)/\mathcal C$ give $t\le w<3/8$. The case $t\ge1/2$ has already been excluded. By the volume estimate (4) of note 19

$$
\frac{6V}{\Delta}\le s+u\alpha_u\beta_u+V_0\widehat\alpha_v\widehat\beta_v
\le s+u h+V_0 t .
$$

Here $l=q(R)/f(q(R))\ge u/f(u)$ gives $\alpha_u=u/(u+l)\le f(u)/(1+f(u))\le h$. For the second product we used § 19.4. Comparing with (1) gives $1-h<v(1-t)$. Put $r_*=(\gamma-\delta)/(1+f(v))$. Then $1-h=(1-t)/(1+s r_*)$, so

$$
\boxed{\quad \gamma>\delta,\qquad s r_*>\frac{1-v}{v},\qquad (1-v)^2<s v t.\quad} \tag{4}
$$

The last inequality uses $(1-v)r_*\le t$. In particular, $v>1/(1+\sqrt{t})$. At a nonprojected limit in § 15.3 the parameters are finite with $0<u<v<1$ and $k>0$. In R and RT we have $\gamma=0$, hence $h\le t$. Thus $1-h\ge v(1-t)$, so the volume bound above directly gives the hypothesis of (1) and $\mathcal C<0.997897$ for the chosen labelling $k\le1$. Reflecting the labelling exchanges R and S, as well as RT and SU. To exclude both of the latter profiles independently of the labelling, we now consider SU.

## 4. Volume on the SU boundary

Suppose there is no projection and both S and U occur in the table in § 18.1. Then $\delta=0$, $q(R)=v$, $Y=Q$ and vertex $U$ lies between $R,Q$. In particular $f(q)=\gamma(1-q)$ with $\gamma>0$. In the plane $ABW(q)$ let

$$
a_q=\frac{\gamma(1-q)}{1+\gamma(1-q)},\qquad
b_q=\frac{\gamma(1-q)}{k+\gamma(1-q)}
$$

be the fractions from $W(q)$ towards $A,B$ at the intercepts of face 0. In this calculation only, abbreviate $a=a_v$, $b=b_v$. Thus $t=a+k(1-a)$. Write $c$ for the coordinate of $E$ towards $A$, $z$ for that of $X$ towards $A$ and $\beta$ for that of $G$ towards $B$. These are physical barycentric coordinates. In the coordinate pair on $A,B$ we have

$$
\begin{array}{c|ccccc}
q=u & P=(a_u,0)& T=(0,b_u)&G=(0,\beta)&X=(z,*)\\
q=v & R=(a,0)& Q=Y=(0,b)& E=(c,0).
\end{array}
$$

Indeed, under S the points $D,Q,S,T$ are collinear and $T$ lies on $BW(u)$. Plane 3 contains $C,R,Q$, so its coefficients $l,m$ are $v/(\gamma V_0)$ and $kv/(\gamma V_0)$. Its trace in the plane $q=u$ joins the points with coordinates $(u/(u+l),0)$ and $(0,\beta)$, where

$$
\beta=\frac{u}{u+m}=\frac{u\gamma V_0}{u\gamma V_0+kv}\le b_u .
$$

Hence $0\le z\le u/(u+l)\le a$, and $0\le c\le a$ by § 19.4. Since $k\le1$, the length of the trace segment is at most $\beta$ by the argument of § 24.2. It contains the edge $XG$. This yields an important constraint which, for $x=\gamma U_0$, becomes

$$
\beta\ge\frac1{50},\qquad V_0\ge \frac{U_0 k}{U_0 k+49u x}. \tag{5}
$$

Compute signed volume with origin at $D$ and basis $A-D,B-D,C-D$. Faces 0, 2, 5 and 6 contribute zero since their planes contain $D$. On the other three faces sum the determinants of the fan triangles in the indicated order. We combine two successive collinear segments in face 3 and remove a backtrack in face 4.

$$
\begin{array}{c|c|l}
1 & PTXGBA & U_0(a_u b_u-1+z(\beta-b_u))\\
3 & QRCGX & -ab+z[b\,U_0(1-\beta)-\beta V_0(1-b)]\\
4 & QEAB & V_0(1-cb)
\end{array}
$$

Using $U_0(b_u-b)=s b_u(1-b)$, the negative of the sum is

$$
\frac{6V}{\Delta}=s-U_0 a_u b_u +V_0 c b +ab+z s(1-b)(b_u-\beta). \tag{6}
$$

To check the sign, set $a'=a_{1-y}$ and $b'=b_{1-y}$ as functions of $y$. The derivative of $y a'b'$ is $a'b'(3-a'-b')\le1$, since this expression is nondecreasing in both arguments on the unit square. Hence $U_0a_ub_u-V_0ab\le s$. The right-hand side of (6) is positive. All volume identities follow by continuity from the oriented cycles of strict models.

## 5. Verifying the criterion for SU

Section 2 already covers $t\ge1/2$. Suppose $k\le t<1/2$. The last term in (6) is at most $a(1-b)$, so

$$
\frac{6V}{\Delta}\le s-U_0 a_u b_u+a(1+V_0).
$$

Substitute $a_u=x/(1+x)$, $b_u=x/(k+x)$, $1-h=(1-k)/(1+x)$ and $t=a+k(1-a)$. For the hypothesis of (1) it is sufficient to show

$$
k(U_0+xV_0)(1+b_u)\le (1+x)(V_0+k). \tag{7}
$$

The coefficient of $V_0$ on the left is smaller than on the right, since $k(1+b_u)<1$. For $x\ge1$, it suffices to check (7) at $V_0=0$ and use $U_0(1+b_u)\le2$. For $0<x<1$, substitute the lower bound in (5). Writing $d_1=U_0 k+49u x$, multiply the right-hand side minus the left-hand side by $(k+x)d_1/k$. This gives

$$
\begin{aligned}
&(1+x)(k+x)(U_0+d_1)-U_0(d_1+xk)(k+2x)\\
&=xJ(x)+k[U_0(1+2ux-x^2)+49u x(u+x)]+U_0u k^2,\\
&J(x)=U_0(1+x)+49u x(2u-1+x).
\end{aligned}
$$

It remains to check $J(x)>0$. This is immediate for $u\ge1/2$. Otherwise use $U_0+49u x^2\ge14x\sqrt{uU_0}$. It suffices to have $U_0+14\sqrt{uU_0}-49u(1-2u)>0$. With $r=\sqrt{u/U_0}<1$, multiplication by $(1+r^2)^2$ turns the left-hand side into

$$
49r^4+14r^3-48r^2+14r+1
=\frac{1+y(18-36y^2+30y^3)}{(1+y)^4},\qquad y=\frac{r}{1-r}.
$$

The cubic in parentheses has minimum $258/25$ at $y=4/5$ on the nonnegative half-line. This proves (7), so (1) excludes SU. Together with § 3 this also excludes RT for either original labelling.

## 6. A planar angle bound at arbitrary inclination

Use the decomposition $K_P=\Omega_1+\Omega_2+\Omega_3$ in [§ 24.3](24-curvature-bound.md). We still assume $k<1$. In this section the local symbols $x,w$ denote vectors and $T_0$ a number. Set

$$
\begin{gathered}
x=B-W(v),\qquad w=A-W(v),\qquad y=C-D,\qquad \varphi=\angle(x,w),\\
B'=w\times x,\quad C'=y\times w,\quad D'=x\times y,\quad
n=-B'/|B'|,\quad F=D'+tC'-r_* B',\\
T_0=t|w|/|x|,\qquad b_*=\frac{2\sqrt{T_0}}{1+T_0},\quad
\tau=\min(T_0,1/T_0),\qquad \lambda(z)=\arg(1-z e^{-\mathrm i\varphi})\quad(z>0).
\end{gathered}
$$

The vector $F$ equals $t F_*$ of note 24. Thus $\Omega_2$ is the area of the spherical triangle with directions $n,C',F$ and $K_Q$ that of the triangle with directions $-n,D',F$. Take

$$
H_1=\frac{\Delta}{\sin\varphi\sqrt{|x||w||C'||D'|}},\qquad
d=\sqrt{1-H_1^2},\qquad
z_0=
\begin{cases}
\tau,&H_1\ge b_*,\\
(d-1+H_1 b_*)/(d+1-H_1 b_*),&H_1<b_*.
\end{cases}
$$

Then $0<H_1\le1$ and for every $r_*$

$$
\boxed{K\ge\Omega_1+\Omega_3+2\lambda(z_0).} \tag{8}
$$

For $T_0\le1$ and $H_1\ge b_*$ we obtain $\lambda(z_0)=\angle(x,x-tw)$. This is the limiting value of half of $K_Q$ as $r_*\to+\infty$ with fixed $x,w,y,t$. Thus in this region one may use the limiting angle with coefficient one already at finite $r_*$. In the prescription for $z_0$, any smaller positive number may replace $H_1$, including $|y\cdot n|/|y|$.

**Proof.** For a spherical triangle with sides $\alpha,\beta$ enclosing angle $\omega$, all three in $(0,\pi)$, half of its area equals

$$
\arg\big(1+\tan(\alpha/2)\tan(\beta/2)e^{\mathrm i\omega}\big).
$$

Indeed, substitution into the sine formula in [§ 16.2](16-curvature-cones.md) gives equal sines. For the denominator use $|1+a+b+c+\mathrm iD|^2=2(1+a)(1+b)(1+c)$ in the notation of that note. Both functions are real analytic on the connected cube $(0,\pi)^3$. Near $\alpha=\beta=\omega=\pi/2$ both lie in $(0,\pi/2)$ and agree. Hence equality holds everywhere.

For $C',D',F$ denote the tangents of their half angles with $n$ by $A_1,B_1,Z$, respectively. Under projection onto $n^\perp$ the term containing $r_*$ disappears. The projections of $D',C'$ make an angle $\pi-\varphi$ and have lengths $|x||y\cdot n|, |w||y\cdot n|$. The projection of $F$ divides this angle into $\lambda_D=\lambda(T_0)$ on the $D'$ side and $\lambda_C=\lambda(1/T_0)$ on the $C'$ side. Thus $(\Omega_2+K_Q)/2$ is the argument of the product

$$
(1+Z A_1 e^{\mathrm i\lambda_C})(e^{\mathrm i\lambda_D}+Z B_1).
$$

The arguments of the factors are between zero and the respective angles, so their sum is less than $\pi$. Set $R=A_1/B_1$. By half-angle formulas and Cauchy’s inequality

$$
\sqrt R+1/\sqrt R\ \le\ \sqrt{(A_1+1/A_1)(B_1+1/B_1)}=2/H_1 .
$$

Here $\Delta=|y\cdot n||x||w|\sin\varphi$. This proves $|y\cdot n|/|y|\le H_1\le1$ using $|C'|\le|y||w|,\ |D'|\le|y||x|$. In particular $R\ge R_0=(1-d)/(1+d)$.

For $0<z\le\tau$ compare the argument of the product with $\lambda(z)$. Multiply the product by $1-z e^{\mathrm i\varphi}$ and its imaginary part by $L/\sin\varphi$, where $L=|1-T_0 e^{-\mathrm i\varphi}|$. This gives

$$
(T_0-z)+Z L(A_1-z B_1)+ Z^2 A_1 B_1(1-T_0 z).
$$

If $R_0\ge z$, all terms are nonnegative. This covers $z=\tau$ when $H_1\ge b_*$. Otherwise, using $L\le1+T_0$ and the arithmetic-geometric mean inequality it suffices to check

$$
(z-R_0)(1+T_0)\le2\sqrt{R_0(T_0-z)(1-T_0 z)} .
$$

For $H_1<b_*$ and $z=z_0$ we have $r=(1-z)/(1+z)=(1-H_1 b_*)/d$. Then $\sqrt{1-b_*^2}\le r<d$ since $r^2-(1-b_*^2)=(b_*-H_1)^2/d^2$. Thus $0<z\le\tau$. The inequality reduces to $d-r\le H_1\sqrt{r^2-(1-b_*^2)}$, with equality. This proves (8).

The second branch also yields a simpler estimate. Using $z_0/(1+z_0)=(1-r)/2\ge H_1 b_*/(2(1+d))$ and $\sin\lambda(z_0)\ge z_0\sin\varphi/(1+z_0)$ gives

$$
H_1<b_*\quad\Longrightarrow\quad
K\ge\Omega_1+\Omega_3+
\frac{2\Delta\sqrt{t}}{(1+d)\sqrt{|C'||D'|}(|x|+t|w|)}
\ \ge\ \Omega_1+\Omega_3+\frac{\Delta\sqrt{t}}{\rho(1+t)} .
$$

## 7. Remaining cases and verification

In the original labels the empty set, R, S, C and D remain. In the count of [§ 22.7](22-curvature-contacts.md) the four rows RTi, RTim, SUm and SUim drop out. At most 20 of the 76 labelled patterns remain. This total includes 16 rows and 4 variants with extra vertex coincidences in projections C and D. The case without angle degeneration still allows both strict realizations and boundary contacts. This does not decide existence of a strict maximum or global optimality of the example in note 17.

From the project root with Python assertions enabled, run

~~~sh
python -B -m experiments.evolution.check_candidates
~~~

The program checks the scalar estimates, two polynomial identities and the remaining case count. It also checks the translation and determinant on 500 rational triples and compares formula (6) with a direct sum over faces on 500 SU limits. A further 1,000 configurations test both branches of (8) numerically using the sums of interior angles of the triangles. These samples check the calculations. The general conclusion relies on the inequalities above. This is an internal check awaiting external review.
