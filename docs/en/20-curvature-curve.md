# 20. The maximum over the entire boundary curve with fourteen active constraints

**English** · [Русский](../20-curvature-curve.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Local model](17-curvature-peak.md) · [Interval verification](../../experiments/evolution/curve.py)

This is a preliminary computational verification for scheme A. We consider one specific subspace from the note on the local maximum. For this subspace it suffices to rule out all other roots, including those on disconnected components of the curve. We obtain a unique maximum

$$
0.99795416695418331804972925<\mathcal C_*<0.99795416695418331804972926 .
$$

In the exclusion argument we can relax the constraints on the remaining edges and areas. [Note 17](17-curvature-peak.md) separately certifies the maximizer and its approximation by strict models. The conclusion gives no upper bound for other sets of active constraints. In particular, the global supremum over all strict realizations remains unknown.

## 1. The curve under consideration

We use the same labeling and the closure of the same sign sector as in [Note 17](17-curvature-peak.md). Write $A=124$, $B=145$, $C=235$, $D=256$, $P=012$, $R=023$, $U=034$, $Q=045$, $S=056$, $T=016$, $F=135$, $M=136$, $E=246$, $L=346$. We denote homogeneous coordinates by $[a:b:c:w]$. The physical barycentric coordinates are proportional to $(a,b,c,tw)$. Planes 0–6 have equations

$$
w=a+kb-Gc,\quad w=\alpha c,\quad b=0,\quad
w=pa+nb,\quad w=\beta c,\quad a=0,\quad c=ia+jb.
$$

The boundary regime is defined by $t=0$ and $\eta=0$ in $n=\beta j(1+\eta)$. Every vertex except $D$ lies in $ABC$. At unit diameter the remaining twelve equalities are

$$
AC=AD=BC=BD=CD=1,\quad
PR=RU=QS=QB=TM=FC=e=1/50,\quad V=1/100.
$$

We consider the continuous extension of the six positive angular defects. We retain the positions of the points in the tetrahedron, their order on its edges and the signs of the equations from the canonical sector. In particular, $G\ge0$. On $AC$, the point $R$ is closer to $A$ than $P$ is. On $BC$, the point $S$ is farther from $B$ than $Q$ is. Indeed, before passing to the limit, the signs imply $w_R/c_R>\alpha$, $w_S/c_S<\beta$. By the equation of plane 0, this means $a_R/c_R>G+\alpha$ and $kb_S/c_S<G+\beta$. The order cannot reverse in the limit, and the prescribed length $e$ prevents either pair from coinciding. We make no assumption that $x,z,k$ are close to the local solution.

Put $x=AB$, $z=AP$, $f=G+\alpha=(1-z)/z$. From $BQ=e$, $BS=2e$, $BF=1-e$, $AR=z-e$ and the volume, as in [Note 17](17-curvature-peak.md), we obtain

$$
j=1/24,\quad n=49\alpha,\quad \beta=1176\alpha,\quad
G+\beta=49k,\quad p=1-G(z-e)/(1-z+e),
$$

$$
r=CE=\frac1{1+i}=\frac1{8x\sqrt{3-x^2}},\qquad s=CS=\frac1{1+j}=\frac{24}{25}.
$$

Here $0<r\le1$ and $0<x\le1$. For $f>0$ introduce

$$
q=k/f,\quad \lambda=\alpha/f=(49q-1)/1175,\quad
W=\frac{e}{z(1-z+e)},\qquad p=\lambda+(1-\lambda)W .
$$

Since $G,\alpha\ge0$, we have $0\le\lambda\le1$ and $q\le24$. We show below that any candidate for the maximum stays away from $z=1$ and $\lambda=0$.

### Why the parameters remain bounded

We may also consider limits of admissible strict shapes in this sector for which all fourteen slacks merely tend to zero. We show that this procedure loses no solutions through unbounded parameters. Here $a_V,b_V,c_V,d_V$ are the ordinary barycentric coordinates of vertex $V$. Their sum is 1 and $w_V=d_V/t$.

At $P$ we have $d_P=t\alpha c_P\le t a_P$. Thus $P$ approaches the segment $AC$, and the lower bound $AP\ge e$ keeps $c_P$ away from zero in the limit. Hence $f=G+\alpha=a_P/c_P$ is bounded. In particular, the nonnegative parameters $G,\alpha\ge0$ are bounded. At $F$ we then have $d_F=t\alpha c_F\to0$, and $FC\to e$ gives $n/\alpha=c_F/b_F\to49$. Thus $n$ is bounded.

The inequality $w_S/c_S<\beta$ implies $j\ge k/(G+\beta)$. Hence

$$
0\le w_S/b_S=k-Gj\le\beta j,\qquad
0\le w_Q/b_Q=\beta k/(G+\beta)\le\beta j .
$$

The right-hand side is bounded because $\beta j=n/(1+\eta)$. In the limit both points lie on $BC$, and the order $B,Q,S$ together with $BQ,QS\to e$ gives $j\to1/24$. Consequently, $\beta=n/(j(1+\eta))$ and $k=(G+\beta)c_Q/b_Q$ are also bounded. At $R$ we get $0\le p=1-Gc_R/a_R\le1$. The plane equations now imply $d_V\to0$ for every vertex except $D$.

Finally, $i\to0$ would imply $E\to A$, violating the lower bound for $AE$. If $i\to\infty$, we obtain $E\to C$, and every vertex of face 6 except $D$ approaches the line $BC$. By the formula for a vertex outside the plane in [§ 6 of Note 15](15-curvature-domain.md), the volume equals that of the tetrahedron $CDES$, which is zero in this case. Both cases lead to a contradiction. We can therefore pass to a subsequence with finite limiting parameters. Nonzero volume ensures that the tetrahedron is nondegenerate.

## 2. Using angles to exclude distant parts of the curve

Let $d=\sqrt{1-x^2/4}$, $\theta=\arccos(x/2)$. As in the local model, $K_A=K_B=2\pi-2\theta$, $K_C=\pi/3+2\theta$, $K_Q=0$. Put

$$
H=K_A+K_B+K_C+K_D=13\pi/3-2\theta+K_D .
$$

At $P$ the rays toward $A,R$ point in the same direction. The equations of planes 0 and 1 give $T-P=b_T(B-A+(k-1)z(C-A))$ under the normalization $a_T+b_T+c_T=1$. Here $b_T>0$, since otherwise $T=P$, violating the lower bound on edge $PT$. Thus, taking the full angular range into account,

$$
K_P=2\operatorname{atan2}\left(xd,\frac{x^2}{2}+(k-1)z\right),
\qquad \mathcal C=\frac H{H+K_P}.
$$

It suffices to consider $\mathcal C\ge0.99795$, since a known example already exceeds this level. We have $\theta\ge\pi/3$, $K_D\le2\pi$, whence $H\le17\pi/3<18$ and $K_P<0.037$. Thus the second argument of atan2 is positive and $\tan(K_P/2)<0.019$. The last bound follows from $\sin v\le v$ and $\cos v\ge1-v^2/2$. Since $d>0.865$, we have

$$
m=kz>\frac{0.865}{0.019}x-x^2/2+z>45x .
$$

On the other hand, $G+\beta=49k$ and $\beta=1176\alpha$ give $k\le24(G+\alpha)=24f$ without division by $f$. Hence $m\le24(1-z)$, in particular $z<1$. From $r\le1$ we obtain $x>0.07$. Thus

$$
0.07<x<0.54,\qquad m>3.15,\qquad q>45x,\qquad \lambda>0.
$$

These bounds exclude the potentially singular values $k=0$, $f=0$, $\alpha=0$ and also unbounded growth of $k$, since $z\ge e$. They remain meaningful for limits of points on the curve.

## 3. A narrow strip for z and the required branch of the RU equation

Write $a_U+b_U+c_U=1$. Planes 0, 3 and 4 imply

$$
c_U=\frac{a_U/k+b_U}{49},\qquad
25\alpha b_U=(\beta/(49k)-p)a_U .
$$

Consequently, $a_U>0$, since otherwise all three coordinates would vanish. Since $k>1$, we obtain $c_U\le1/49$. Projecting $RU$ onto the perpendicular to $AB$ gives $d\,|z-e-c_U|\le e$, so $z\le e+1/49+e/0.865<0.064$.

Write $u=b_U/a_U$, $v=c_U/a_U$. Then

$$
u=\frac{(1-\lambda)(1-W-1/(49q))}{25\lambda f},
\qquad v=\frac{1/k+u}{49},\qquad
b_U=\frac{u}{1+u+v},\quad c_U=\frac{v}{1+u+v}.
$$

For $q>1$ we have $49q-1>48q$, whence $0\le b_U\le u\le1/(25\lambda f)<1/k$ and $0\le c_U<2/(49k)$. The reverse triangle inequality gives

$$
|z-2e|=|AR-RU|\le AU\le xb_U+c_U
<z\left(\frac1{45}+\frac2{49\cdot3.15}\right).
$$

First $z<0.064$ implies $z<0.043$, and substituting once more gives $0.038<z<0.042$. The same estimates now give $z-e-c_U>x^2 b_U/2$. Hence the squared length of $RU$ leaves only the positive branch

$$
z=Z(x,z)=e+c_U+x^2 b_U/2+\sqrt{e^2-x^2 b_U^2(1-x^2/4)} . \tag{1}
$$

On the right-hand side we will express $k$ and $\lambda$ in terms of $x,z$.

## 4. The TM equation and exclusion of the second root

Since $c=ia+jb$ on plane 6, the segment $ES$ contains $T,M$. Introduce the ratios $\chi_T=ET/ES$ and $\chi_M=EM/ES$. Put

$$
Y=1-\frac r{1-z},\qquad B_0=\frac{re}{(1-z)(1-z+e)},\qquad
\ell=ES=\sqrt{(s-r)^2+x^2rs}.
$$

For $T$ the linear form $a+kb-fc$ evaluated at the endpoints $E,S$ takes the values $-fY$ and $sf(q-j)$. For $M$ the form $pa+nb-\alpha c$ takes the values $-\alpha(1-r-rp/\alpha)$ and $47\alpha$. In particular, $Y\ge0$ and $0\le1-r-rp/\alpha<1$. Interpolation gives

$$
\chi_T=\frac{Y}{Y+s(q-j)}
=\frac{Y}{Y+(1128\lambda-1)/49},
\qquad
\chi_M=\frac{Y+B_0-B_0/\lambda}{47+Y+B_0-B_0/\lambda}.
$$

Hence $\chi_M<1/48$. Also, $\ell^2=s^2-r((2-x^2)s-r)<s^2$, since $x<0.54$ and $r\le1$. Therefore $EM<s/48=e$, and $TM=e$ forces $\chi_T>\chi_M$. This excludes equality $Y=0$.

We sharpen the lower bound on $x$. From $Y>0$ we get $r<1-z<0.962$ and $x>0.074$. If $x\le0.10$, then $r>0.721$, $Y<0.251$, $\ell<0.26$ and $q>3.33$. This gives $\chi_T<0.074$ and $TM\le\ell\chi_T<0.02$, a contradiction. Consequently, every candidate lies in the rectangle

$$
0.10\le x\le0.54,\qquad 0.038\le z\le0.042 . \tag{2}
$$

For fixed $x,z$ the function $\chi_T$ decreases strictly with $\lambda$, while $\chi_M$ increases strictly whenever the denominators are positive. Put

$$
h=e/\ell,\quad D_0=1128/49,\quad c_0=1/49,\quad
V_0=(1+h)(Y+B_0)+47h .
$$

Multiplying $h-\chi_T+\chi_M$ by the positive denominators $Y+D_0\lambda-c_0$ and $(47+Y+B_0)\lambda-B_0$ gives the quadratic polynomial $A_2\lambda^2+A_1\lambda+A_0$, where

$$
A_2=D_0 V_0,\quad
A_1=(Y-c_0)V_0-(1+h)B_0D_0-Y(47+Y+B_0),\quad
A_0=B_0((1+h)c_0-hY).
$$

At an admissible root its derivative is strictly positive because both factors are positive and the derivative of $h-\chi_T+\chi_M$ is positive. Since $A_2>0$, the only possible root is the larger one

$$
\lambda=\frac{-A_1+\sqrt{A_1^2-4A_2A_0}}{2A_2} . \tag{3}
$$

The values of $q=(1175\lambda+1)/49$ and $k=q(1-z)/z$ are now uniquely determined. The point $L=346$ is also uniquely determined. On $ES$ the form $pa+nb-\beta c$ vanishes at $S$ and is strictly negative at $E$ because $pr\le\alpha(1-r)<\beta(1-r)$. Thus $L=S$. The preceding formulas already determine the remaining points, and $x$ determines the tetrahedron itself up to isometry. It remains to check (1) on the rectangle (2).

## 5. Interval verification over the whole rectangle

The script curve.py uses the same interval operations and automatic differentiation as the local verification. On each of the 22 closed strips in $x$ of width $0.02$, over the full range of $z$, we verified positivity of the radicands, validity of all divisions and the enclosures

$$
0.04005<Z<0.04055,\qquad 0<Z_z<0.024 .
$$

Consequently, for every $x$ in (2), the map $z\mapsto Z(x,z)$ is a contraction of the closed interval $[0.038,0.042]$ into itself. It has exactly one fixed point $z(x)$ in this interval. Moreover, $1-Z_z>0$, so the implicit function theorem gives smooth dependence on $x$. We have obtained a single extended curve containing all possible competing points. Some portions of it may violate other constraints of the original problem, which is permissible for an upper bound.

We compute the curvature fraction on the extended curve using the same formula $\mathcal C=1/(1+K_P/H)$. To make the calculation explicit, let

$$
p_0=x^2rs,\qquad w_0=1-(r+s)/2+rs.
$$

Then the dot product is $\overrightarrow{DE}\cdot\overrightarrow{DS}=w_0-p_0/2$ and the squared norm of the cross product of these vectors is $3(s-r)^2/4+p_0(w_0-p_0/4)$. The other two angles at $D$ are $\arctan(\sqrt3\,r/(2-r))$ and $\arctan(\sqrt3\,s/(2-s))$. The code checks that the denominators in the angle formulas are positive.

Let $F(x,z)$ denote the expression for the fraction after substitution of (3). For derivatives along the curve we use

$$
z'=\frac{Z_x}{1-Z_z},\qquad
z''=\frac{Z_{xx}+2Z_{xz}z'+Z_{zz}(z')^2}{1-Z_z},
$$

$$
\mathcal C'=F_x+F_z z',\qquad
\mathcal C''=F_{xx}+2F_{xz}z'+F_{zz}(z')^2+F_z z'' .
$$

For each interval $X$ in $x$, we first enclose the image $z(X)$ in the initial interval $J$, then narrow it twice by intersection with the image, $J\cap Z(X,J)$. The fixed point remains enclosed after any number of such intersections. We evaluate derivative bounds over whole rectangles $X\times J$. If the required sign is undetermined, we bisect $X$ and check both halves.

| Interval in $x$ | Subintervals checked | Result rounded outward |
|---|---:|---|
| $[0.10,0.18]$ | 15 | $\mathcal C'>0.0001109$ |
| $[0.18,0.20]$ | 4 | $\mathcal C''<-0.02980$ |
| $[0.20,0.54]$ | 21 | $\mathcal C'<-0.00001028$ |

This check covers the entire continuum. The function increases on the left and decreases on the right. In the middle, its derivative decreases strictly and changes sign exactly once. Thus the maximum is unique even on the extended curve.

We refine the root one last time independently of the multidimensional interval Newton method in [local_peak.py](../../experiments/evolution/local_peak.py). Consider the two endpoints of the interval

$$
0.1878877251340106892031278111623<x_*<
0.1878877251340106892031278111625
$$

After 28 contractions, the signs of $\mathcal C'$ at these endpoints are positive and negative, respectively. Substituting the entire interval between them gives the enclosure for $\mathcal C_*$ stated at the beginning. The locally certified stationary root from [Note 17](17-curvature-peak.md) lies in the middle interval and satisfies the same equations. Uniqueness of the stationary point identifies it with the maximizer just established. In particular, it belongs to the closure of the strict realizations. Every other admissible point of this curve has a strictly smaller fraction.

The known limiting configuration on this curve has a fraction above $0.99795$, so points with a smaller fraction cannot maximize it. If a sequence on the curve approaches the level $\mathcal C_*$, its tail lies entirely in the verified compact rectangle. Uniqueness of the maximum and continuity of the extended function exclude any additional limiting maximizer elsewhere.

## 6. Precise meaning of active constraints for sequences

Choose a single canonical labeling and normalize each diameter to one. If the labeling is available only on a subsequence, all conclusions below apply to that subsequence. For each term we use its own barycentric coordinates relative to the four extreme vertices. We say that fourteen constraints are active in the limit when the following conditions hold simultaneously

$$
\begin{gathered}
AC,AD,BC,BD,CD\longrightarrow1,\qquad
PR,RU,QS,QB,TM,FC\longrightarrow1/50,\\
V\longrightarrow1/100,\qquad
t=1/\delta\longrightarrow0,\qquad
\eta=n/(\beta j)-1\longrightarrow0 .
\end{gathered}
$$

All fourteen corresponding slacks are nonnegative, so it suffices for their maximum or sum to tend to zero. Here $t,\beta,n,j$ are the coordinates used in this note. Equalities of distances and volume alone cannot replace the last two conditions. Strict models satisfy $t,\eta>0$. We require neither a particular rate of convergence nor a prescribed ratio $t/\eta$.

By the compactness established above, each subsequence along which the fraction converges has a further subsequence whose limiting configuration lies on the curve under consideration. Consequently, $\limsup\mathcal C\le\mathcal C_*$. If $\mathcal C$ tends to $\mathcal C_*$, all limiting configurations coincide with the one found here up to isometry. Conversely, after normalizing the diameter, the sequence supplied by the inverse function theorem in the local verification satisfies precisely these limiting conditions. Indeed, before normalization its diameter is $1-\sigma$, the six selected lengths are $1/50+\sigma$, its volume is $1/100+\sigma$ and $t=\eta=\sigma$. Normalization divides lengths by $1-\sigma$ and volume by $(1-\sigma)^3$, leaving the barycentric parameters unchanged.

## 7. Reproduction

From the repository root, run

~~~powershell
python -B -m experiments.evolution.curve
python -B -m unittest experiments.evolution.test_peak
~~~

Python assertions must be enabled. The script uniquely specifies the entire subdivision, the rectangles and the inequalities. The proof requires no search output files, grid of starting points or random seeds. The exact initial bounds are given as decimals or fractions. Each arithmetic operation rounds the interval enclosure outward. The code uses the arithmetic in [peak_intervals.py](../../experiments/evolution/peak_intervals.py) with 72 significant digits. The test compares two interval enclosures of the maximum.

This verification remains an internal computer-assisted argument. It does not establish that these fourteen constraints must be active in the general problem.
