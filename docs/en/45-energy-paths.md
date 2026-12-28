# 45. Descent paths and limiting shapes with a half-turn

**English** · [Русский](../45-energy-paths.md) · [All notes](../../README.md)

28 December 2026 · [Step 07.5](../research-map.html#7.5) · [Interactive model](../../experiments/energy7/view.html) · [Replay](../../experiments/energy7/verify_all.py)

Related notes · [15](15-curvature-domain.md) · [41](41-energy-infimum.md) · [42](42-energy-limits.md) · [43](43-energy-symmetry.md) · [46](46-energy-experiment.md)

Internal checks only. External mathematical review is pending. All paths below are relative to [experiments/energy7](../../experiments/energy7/).

**A continuous path can have strictly decreasing energy and converging defects with no unique limiting distance matrix.**

Strict Szilassi realizations without metric thresholds.

A limiting shape means a limit of the distance matrices of the 14 vertices, divided by diameter. Relabellings preserving the gluing are allowed. Coincident vertices retain their labels. Forgetting the labels and keeping just the limiting convex hull gives the same triangle. Limiting defects refer to limits of defects of strict models. One cannot recompute the angles from the degenerate surface.

## 1. Two parameters and strict geometry

Choose $h>0,\ t>2h,\ s=1/t$ and fix $c=\tan(3\pi/7)$. Any other positive constant $c$ also gives an admissible construction. In the coordinates of Note 15 take

$$
u=hs,\quad v=1-u,\quad p=1-2u,\quad k=1,\quad
\gamma=\delta=1/(hs^2),\quad \ell=j=hs^2/2,\quad m=i=\ell+ps .
$$

Then $r_{15}=s_{15}=1/2$ and $q_0=h/[2(t-h)]<u<v<q_1=1-q_0$. Rename the barycentric coordinate $c$ as $c_b$. For $H=(X,Y)$ put $x=(t,0)$ and $y=(t^2,ct)$. Specify the tetrahedron by the invertible affine map

$$
2a=Z-y\cdot H,\quad 2b=Z+y\cdot H,\qquad
2c_b=1-Z-px\cdot H,\quad 2d=1-Z+px\cdot H .
$$

All strict inequalities of Note 15 hold. For finite $t>2h$ there are no extra contacts, collapses or self-intersections. Introduce

$$
L_0=(1+hs^2)^{-1},\qquad V=(1+s-hs^2)^{-1},\qquad
W=\frac{h}{h+1-3hs/2}.
$$

Direct substitution in the seven equations gives the coordinates of seven vertices. The rest follow by the half-turn $(X,Y,Z)\mapsto(-X,-Y,Z)$ in the pairs $(A,B),(C,D),(P,Q),(R,S),(T,U),(G,E),(X,Y)$. Points $X,Y$ and the letter $E$ in the table refer to the labelling in Note 15.

$$
\begin{array}{c|ccc}
 & X &Y & Z\\ \hline
A=124&0&-s/c&1\\
C=235&-s/p&1/(pc)&0\\
P=012&-s(1-L_0)&(1-L_0-sL_0)/c&L_0\\
R=023&0&-sL_0/c&L_0\\
T=016&-s(1-L_0)&sL_0/c&L_0\\
G=135&-s(1-W)&(1-W+sW)/c&W\\
X=136&-s(1-V)&0&V
\end{array}
$$

## 2. Where strictness is lost

Set $J=(0,0,1)$, $C_*=(0,1/c,0)$ and $D_*=(0,-1/c,0)$. For fixed $h$ as $s\downarrow0$, ten vertices tend to $J$. The points $C,D$ tend to $C_*,D_*$. With $\lambda=1/(1+h)$ the remaining limits are

$$
G_*=(1-\lambda)J+\lambda C_*,\qquad
E_*=(1-\lambda)J+\lambda D_* .
$$

The limit classification uses height $Z_G$ tending to $1-\lambda$. Here it is convenient to use distance from $J$ as a fraction of side length. In particular the limiting edge $CR$ contains $G_*$ in its interior, and $DS$ contains $E_*$. These new contacts occur only in the limit.

The table gives the following asymptotics before normalization. The symbol $\sim$ means the ratio tends to one. Write $D_0=\sqrt{1+c^{-2}}$.

| Edges | Length for small $s$ |
|---|---|
| $RU,ST$ | exactly $hs^3/(1+hs^2)$ |
| $PR,QS$ | $\sim hs^2/c$ |
| $AP,BQ$ | $\sim hD_0s^2$ |
| $XY$ | $\sim 2s^2$ |
| $AB,PT,QU$ | $\sim 2s/c$ |
| $TX,UY$ | $\sim D_0s$ |

The other nine edges have nonzero limits. The fastest to disappear are $RU,ST$ with quadruples 0234 and 0156. For the chosen $c$ the limiting diameter is $D_0$ since $|C_*D_*|/D_0=2\cos(3\pi/7)<1$. Normalization preserves collapse orders. Any fixed positive threshold for edge length, each face area or volume in diameter units excludes the tail of this path.

## 3. Energy along the path

Use the notation of the half-turn lower bound calculation, now with areas in radians and no division by $\pi$. Set

$$
z=\frac{cp}{1+s-hs^2},\quad \phi=\arctan(cs),\quad
\rho_1=\sqrt{1+s^2}+s,\quad
\rho_2=\frac{\sqrt{1+c^2s^2+s^4}-s^2}{\sqrt{1+c^2s^2}},\quad
\rho_3=\frac{\sqrt{1+z^2}+1}{z}.
$$

These are tangents of half the polar angles of normals $(x,-1),(y,1),(0,-z,-1)$ at the north pole $(0,0,1)$. Let $F(r,\theta)=2\arg(1+r\exp(\mathrm i\theta))$. Use lowercase letters for the corresponding defect magnitudes and auxiliary areas $b_0=\Omega_{035},\ j_0=\Omega_{024}$. The azimuths and spherical triangle subdivisions give

$$
\begin{aligned}
\tau&=|K_T|=\Omega_{013}=F(\rho_1\rho_3,\pi/2),\\
r&=F(\rho_2\rho_3,\pi/2+\phi),\qquad
b_0=F(\rho_2\rho_3,\pi/2-\phi),\\
p_0&=F(\rho_1\rho_2,\phi),\qquad
j_0=F(\rho_1\rho_2,\pi-\phi),\\
a_0&=2\pi-p_0-j_0,\quad c_0=r+b_0,\quad
g=\tau+b_0-j_0,\quad x_0=2\pi-2\tau .
\end{aligned}
$$

Only $j_0$ has a removable singularity to resolve. Its complex argument is $s(-1+\mathrm i c+O(s))$. On division by positive $s$ all functions have real analytic extensions to zero. At $H=2\arctan c$ we have

$$
(a_0,c_0,p_0,r,\tau,g,x_0)\longrightarrow
(H,\,2\pi-H,\,0,\,\pi-H/2,\,\pi-H/2,\,0,\,H).
$$

Counting pairs gives limiting sum of squares $4H^2+3(2\pi-H)^2$. Its minimum $E_*=48\pi^2/7$ occurs at $H=6\pi/7$. This determines $c$. The independent lower bound for the whole subclass appears below.

## 4. Strict decrease and identical energy graphs

Check the derivative sign at $s=0+$ for the optimal $c$. Write $d=\sin(3\pi/7)$. For $F$ at $r=\rho_3(0),\theta=\pi/2$ the partial derivatives with respect to $\log r$ and $\theta$ equal $d$ and $1+\cos(3\pi/7)$ respectively. Since $\rho_1'(0)=1,\ \rho_2'(0)=0,\ \phi'(0)=c$, we get

$$
p_0'=c,\qquad r'-\tau'=c,\qquad b_0'-\tau'=-c-2d .
$$

Each magnitude enters the energy twice. Differentiating the expressions in §3 at zero gives

$$
\begin{aligned}
\frac{7E'(0)}{4\pi}
 &=6a_0'+8c_0'+4r'+4\tau'+6x_0'\\
 &=6g'-6p_0'+12(r'-\tau')+2(b_0'-\tau')\\
 &=6g'+4(c-d)>0.
\end{aligned}
$$

Here $g(0)=0$ and $g(s)>0$ for $s>0$, so $g'(0)\ge0$. Thus for each fixed $h$ the energy strictly decreases for sufficiently large increasing $t$. For $1\le h\le3$ compactness gives a common starting point for this interval.

For all sufficiently small $\epsilon>0$ the equation $E(s,h)=E_*+\epsilon$ has a unique small solution $s=s(\epsilon,h)>0$ that depends analytically on the parameters and tends uniformly to zero. This follows by the implicit function theorem and the strictly positive derivative bound on the compact range of $h$. Choosing $h=1$ and $h=3$ gives two paths with identical energy graphs. Choosing $h=2+\sin(\log\epsilon)$ gives one continuous path with strictly decreasing energy as $\epsilon\downarrow0$ but no limiting shape. Its accumulation set is an entire segment. The full vector of defects converges.

## 5. Exact distance between limits

Compare all 91 normalized distances in the maximum norm, minimizing over allowed relabellings. For two limiting matrices with parameters $\lambda,\mu$ the distance equals

$$
d_\infty(\lambda,\mu)=|\lambda-\mu|.
$$

The identity gives the upper bound. Each moving point shifts by $|\lambda-\mu|$ after normalization. Their mutual distance changes by $2\cos(3\pi/7)<1$ times this amount. For the lower bound even all permutations of the 14 labels are allowed. At least one of the ten labels at $J$ maps to a label at $J$. Sorted distances from this label, including itself, are ten zeros, two copies of $\lambda$ and two ones. The maximum error under any bijection bounds the differences of corresponding order statistics. For $\lambda<\mu$ this also follows since twelve points within distance $\lambda$ cannot be matched to just ten zeros.

For $h=1,3$ the distance is exactly $1/4$. The whole closed interval $[0,1]$ occurs by adding diagonal sequences with $h\to0$ and $h\to\infty$ for sufficiently large $t$. The limiting normals classification excludes other limits of minimizing sequences with a half-turn of the directions.

This disproves uniqueness of shape for arbitrary energy descent paths and for minimizing sequences in this subclass. It makes no claim about the limit of a prescribed gradient flow or tilt rule.

## 6. Reproduction

The computations in paths.py use the rational value $c=4{,}381286267534823$ within $10^{-14}$ of the exact one. Verify this by evaluating $y^3-21y^2+35y-7$ at the interval endpoints with $y=c^2$. By the sevenfold-angle formula the squared tangents of $\pi/7,2\pi/7,3\pi/7$ are the three roots. Take the largest. All 12 examples check incidences, strict geometry, genus, defect signs and intervals for the sum of squares from the original angles. A separate program sym/check.py uses other parameters and high-precision arithmetic. The examples illustrate the conclusions, which follow in the limit from the formulas above.

## Independent bound in the half-turn class

In the strict Szilassi class with a spatial half-turn $E>48\pi^2/7$, with infimum equal to the right-hand side. The same holds for a half-turn of the consistently oriented normals alone with face permutation $(14)(25)(36)$. There are no metric thresholds. Write $\Omega_{ijk}$ for the area of the smaller spherical triangle of consistently oriented unit normals. By spherical excess for a trihedral angle accounting for a reflex corner, $\Omega_{ijk}=|K_{ijk}|$ for the 14 triples of the gluing. Reversing all normals preserves every area.

### 1. Parameters and spherical subdivisions

First assume spatial symmetry. By Note 15 and the permutation $(AB)(CD)$ we have $k=1,\ \gamma=\delta,\ v=1-u,\ i=m,\ j=l$. Align the half-turn axis with $Z$ and place the midpoints of $CD,AB$ at $Z=0,1$ respectively. For $H=(X,Y)$ the barycentric coordinates are

$$
2a=Z-y\cdot H,\quad 2b=Z+y\cdot H,\quad
2c=1-Z-px\cdot H,\quad 2d=1-Z+px\cdot H,\qquad p=1-2u>0 .
$$

Here $x,y$ are independent since the tetrahedron is nondegenerate. Up to positive multiples the consistently oriented normals are

$$
N_0=(0,0,1),\quad N_1=(x,-1),\quad N_2=(y,1),\quad
N_3=(z,-1),\quad z=\alpha x-\beta y,\quad
\alpha=\frac{p}{1+l+m},\quad \beta=\frac{m-l}{1+l+m}.
$$

Obtain $N_4,N_5,N_6$ by applying the half-turn to $N_1,N_2,N_3$. In Note 15 reverse the sign for face 4 relative to $d-v(c+d)$. From $l/(l+m)<u<1/2$ we have $m>l$, so $\alpha,\beta>0,\ \alpha+\beta<1$. One can also find these signs by consistent traversal of the model in Note 04 and extend by continuity over the domain of Note 15.

Use lowercase for **defect magnitudes in units of $\pi$**. We no longer need barycentric coordinates. Display one vertex from each pair.

$$
(a,c,p,r,t,g,x)=(\Omega_{124},\Omega_{235},\Omega_{012},
\Omega_{023},\Omega_{016},\Omega_{135},\Omega_{136})/\pi .
$$

Further set $(j,b,L,h)=(\Omega_{024},\Omega_{035},\Omega_{013},\Omega_{123})/\pi$. Here $b,L$ do not denote vertices. Arcs 14 and 36 pass through the south pole and 25 through the north pole. Triangles with the same pair of vertices and different poles have areas summing to the area of a lune, twice the azimuth difference. Cutting at the poles gives

$$
a=2-p-j,\quad c=r+b,\quad x=2-L-t .
$$

From $N_3=\alpha N_1-\beta N_2-(1-\alpha-\beta)N_0$ it follows that $N_1$ lies inside cone 023. Hence $r=L+p+h$. Since $2N_0=N_2+N_5$, ray 1 also lies inside cone 235. Subdividing 235 gives 123, 135, 125. The quadruple 1245 encloses the origin. Its four triangles have pairwise equal areas under the half-turn, so $\Omega_{125}/\pi=2-a$. In particular with $s=g+h>0,\ d=p+h>0$ we obtain

$$
 a+c=2+s,\qquad r-L=d,\qquad r+t+x=2+d .
$$

### 2. Energy constraints

Suppose $Q=E/(2\pi^2)=a^2+c^2+p^2+r^2+t^2+g^2+x^2\le24/7$. Cauchy–Schwarz bounds the scalar product with $(6,8,0,4,4,0,6)/7$ above by $24/7$. Thus

$$
24\ge 6a+8c+4r+4t+6x=24+6s+6d+2(b-t),
\qquad t-b\ge 3(s+d)>3d .
$$

Separating the means of two groups gives

$$
2s+\tfrac43d+2(a-1-s/2)^2+
\sum_{y\in\{r,t,x\}}(y-(2+d)/3)^2\le 2/21 .
$$

The sum has three terms counted with multiplicity. Hence $d\le 1/14$ and

$$
a+p\le1+s/2+d+\sqrt{1/21-s-2d/3}\le1+1/\sqrt{21}.
$$

The last expression before the bound is maximized at $s=d=0$, as its derivatives show. For each $y=r,t,x$,

$$
|y-(2+d)/3|\le\sqrt{4/63-8d/9},
$$

since the other two deviations sum to the negative of the first one. After substitution the upper bounds for $y$ and $r+t=2+d-x$ decrease with $d$, so

$$
2/3-2/\sqrt{63}\le y\le 2/3+2/\sqrt{63}<23/25,\qquad
r+t\le4/3+2/\sqrt{63}<8/5,\quad L=r-d>1/3 .
$$

### 3. One azimuth difference gives a contradiction

Let $\phi$ be the smaller angle between horizontal projections 1 and 2, and $\psi$ between 1 and 3. A strictly positive combination of projection 1 and the opposite of 2 gives 3, so the angle between 2 and 3 is $\phi+\psi<\pi$. For directions with azimuthal angle $\theta$ and product of tangents of half the polar angles $\rho$, the triangle area with the north pole is $U=2\arg(1+\rho e^{\mathrm i\theta})$. For a pair with azimuthal angle $\pi-\theta$ and the same $\rho$ denote the area by $V$. Then $\cot(U/2)-\cot(V/2)=2\cot\theta$. This follows directly from $\cot(U/2)=\cot\theta+1/(\rho\sin\theta)$. Introduce

$$
f(U,V)=\operatorname{arccot}\bigl((\cot(U/2)-\cot(V/2))/2\bigr)
\in(0,\pi).
$$

The three azimuth pairs give

$$
\phi=f(\pi p,\pi j)=f(\pi r,\pi b)-f(\pi L,\pi t).
$$

**Upper bound.** Set $P=\pi p<9/40$. Since $j=2-a-p$, we have $\cot(\pi j/2)\le\tan(\pi/(2\sqrt{21}))<3/8$. Here it suffices to use $\pi/(2\sqrt{21})<7/20$ and $\tan z\le z/(1-z^2/2)$ on this interval. For $\phi>P$ we obtain

$$
1/P-1/\phi\le\cot P-\cot\phi
=(\cot(\pi j/2)-\tan(P/2))/2<3/16-P/4 .
$$

The first inequality follows by integrating $1/\sin^2 z\ge1/z^2$. Since $P(3/16-P/4)<1/31$ we have $\phi<(31/30)P$. For $\phi\le P$ the bound is immediate.

**Lower bound.** On the segment from $(\pi L,\pi t)$ to $(\pi r,\pi b)$ parametrized linearly on $[0,1]$ write $u=\cot(U/2),\ v=\cot(V/2),\ w=u+v$. By §2 and $t-b>3d$ we have $0<u<\sqrt3,\ v>\tan(\pi/25)>1/8$. Convexity of cotangent on $(0,\pi/2)$ and $U+V\le\pi(r+t)$ give $w>2\cot(2\pi/5)=2\tan(\pi/10)>3/5$. Differentiating yields

$$
\frac{d f}{d\lambda}
=\frac{\pi d(1+u^2)+\pi(t-b)(1+v^2)}{4+(u-v)^2}
>\pi d\left(1+\frac{2vw}{4+(u-v)^2}\right)
>\frac{31}{30}\pi d .
$$

For $3/5<w\le4$ use $w/(4+w^2)>2/15$ and $2v>1/4$. For $w>4$ we have $v>w/2$. Integration gives $\phi>(31/30)\pi d\ge (31/30)P$, a contradiction.

Thus $E>48\pi^2/7$ for every strict symmetric polyhedron.

### 4. A sequence approaching the infimum

Let $T\to\infty,\ c_*=\tan(3\pi/7)$. In the formulas of §1 set $x=(T,0), y=(T^2,c_*T)$, $W=(T+2)(2T+1)$, $k=1,\ \gamma=\delta=W,\ l=j=1/(2W),\ m=i=(4T+7)/(2W)$ and $u=(T+1)/W,\ v=1-u$. In Note 15 we have $q_0=1/[4(T+2)]<u<r=s=1/2<v<q_1=1-q_0$. All $T>0$ give strict models. For the normals in §1 this gives $\alpha=T/(T+2)$, $\beta=1/(T+2)$ and $z=(0,-c_*T/(T+2))$. Directions 1 and 2 tend to the same equatorial point, 3 has limiting polar angle $4\pi/7$, and projections 1 and 3 differ in azimuth by $\pi/2$. From §3 in units of $\pi$ we get $L,t,r,b\to4/7,\ p\to0$. For pair 2,4 the azimuth difference is $\pi-\arctan(c_*/T)$, and the half-angle tangent product is $1+1/T+O(T^{-2})$. Thus $\pi j\to2\arg(-1+\mathrm i c_*)=8\pi/7$. Section 1 gives

$$
(a,c,p,r,t,g,x)\longrightarrow (6,8,0,4,4,0,6)/7,
\qquad E\longrightarrow 48\pi^2/7 .
$$

Together with the lower bound this gives the exact infimum, unattained in the strict class with this symmetry. The example also bounds the unrestricted infimum from above.

## All minimizing sequences with a half-turn of the directions

This applies to strict Szilassi realizations with a spatial half-turn or a half-turn of the normals alone acting by $(14)(25)(36)$. We impose no edge, area or volume conditions. Use the notation above and the reduction from normal symmetry to spatial symmetry in Note 43.

### 1. Unique limiting defect vector

In the lower bound proof the estimates $P<9/40,\ \cot(\pi j/2)<3/8,\ L>1/3,\ t<23/25,\ r+t<8/5,\ r<1$ follow with strict margins from $Q\le24/7$. Thus they also hold under $Q\le24/7+\epsilon$ for some $\epsilon>0$. Otherwise take a converging subsequence of area coordinates in the compact cube $[0,2]^ {11}$. All weak linear constraints and quadratic bounds of §§1–2 above hold in the limit with $p,g,h\ge0$, implying the stated strict inequalities. For the cotangent use the limiting bound $a+p\le1+1/\sqrt{21}$ directly.

In this neighbourhood even $t-b\ge 3d$ is impossible by §3 of the independent bound. A weak inequality before the first derivative estimate suffices there since the others are strict. Thus the vectors $k=(a,c,p,r,t,g,x)$ and $k_*=(6,8,0,4,4,0,6)/7$ satisfy

$$
 Q-\frac{24}{7}
 =\|k-k_*\|^2+\frac{2}{7}\bigl(6s+6d+2(b-t)\bigr)
 > \|k-k_*\|^2+\frac{12}{7}s .
$$

Therefore every minimizing sequence has $k\to k_*$ and $s,d,h\to0$. Restore the signs by Note 05. We get $j\to8/7,\ b\to4/7,\ L\to4/7$.

### 2. Rigidity of limiting directions

Let $c_*=\tan(3\pi/7)$. In the normal formulas of §1 of the independent bound, rotate or reflect the transverse coordinates so that

$$
 x=(r_1,0),\qquad y=r_2(\cos\phi,\sin\phi),\qquad
 z=\alpha x-\beta y,\quad \alpha,\beta>0,\quad\alpha+\beta<1.
$$

Here $x,y,z$ again denote horizontal vectors. Let $\rho_i=\tan(\theta_i/2)$ where $\theta_i$ is the polar angle of normal $i$. The formulas for $f$ in §3 of the independent bound give $\phi\to0,\ \psi\to\pi/2$. For azimuthal angle $\psi$ and triangle areas $U,V$ with the north pole at angles $\psi,\pi-\psi$ we have

$$
 \rho_i\rho_j=\frac{2}{\sin\psi\,(\cot(U/2)+\cot(V/2))}.
$$

Thus $\rho_1\rho_3$ and $\rho_2\rho_3$ tend to $\tan(2\pi/7)$. For pair 2,4 using $\pi j$ at angle $\pi-\phi$ gives exactly

$$
 (\rho_1\rho_2)^{-1}
 =\cos\phi+\sin\phi\,\cot(\pi j/2)
 =1-\phi/c_*+o(\phi).
$$

Hence $\rho_1,\rho_2\to1,\ \rho_3\to\tan(2\pi/7)$, meaning $r_1,r_2\to\infty$ and $z\to(0,-c_*)$. In particular $\beta r_2\phi\to c_*,\ \alpha r_1\phi\to c_*$. Since $\log(\rho_1\rho_2)=\operatorname{arsinh}(1/r_1)-\operatorname{arsinh}(1/r_2)$, the mean value theorem gives

$$
 \frac1{r_1\phi}-\frac1{r_2\phi}\longrightarrow\frac1{c_*}.
$$

On the other hand $1/(r_1\phi)=\alpha/(\alpha r_1\phi)$ has upper limit at most $1/c_*$. Necessarily

$$
 r_1\phi\to c_*,\qquad r_2\phi\to\infty,\qquad
 \alpha\to1,\quad \beta\to0 .
$$

With spatial symmetry the expression in §1 of the independent bound is $\alpha=(1-2u)/(1+l+m)$. Thus $u,l,m\to0$. From $l/(l+m)<u$ we have $l/u<l+m\to0$, and $u<\gamma l<1-u$ gives $\gamma\to\infty$. Together with $k=1,\gamma=\delta,i=m,j=l$ this agrees with the limiting face collapse of Note 15.

### 3. All possible coordinate limits

We now allow the absence of spatial symmetry. By Note 43 choose a symmetric model with the same normals. Return to the original offsets. A common translation and a positive similarity factor give equations of the form

$$
\begin{array}{ll}
 F_1:1-Z+x\cdot H=0,& F_4:1-Z-x\cdot H=0,\\
 F_2:Z+y\cdot H=0,& F_5:Z-y\cdot H=0,\\
 F_3:c_3-Z+z\cdot H=0,& F_6:c_6-Z-z\cdot H=0,\\
 F_0:Z=\chi.&
\end{array}
$$

Indeed the sums of equations 1,4 and 2,5 give the levels of lines $AB,CD$ with $AB$ above $CD$ by the strict signs for 2 and 5. Normalize these levels to 1 and 0. Horizontal translation cancels the offset differences within these pairs since $x,y$ are independent.

At $A,B$ we have $Z=1,\ x\cdot H=0,\ y\cdot H=\mp1$. At $C,D$ we have $Z=0,\ y\cdot H=0,\ x\cdot H=-c_3/\alpha,\ c_6/\alpha$. Substituting $C,D$ in 1,4 and $A,B$ in 3,6 according to the sign table gives

$$
 \alpha<c_3,c_6<1-\beta .
$$

Thus $c_3,c_6\to1$ and in this normalization

$$
 A,B\to W=(0,0,1),\qquad C,D\to C_*=(0,1/c_*,0),\quad D_*=(0,-1/c_*,0)
$$

respectively. Explicitly $A=(0,-1/(r_2\sin\phi),1)$, $C=(-c_3/(\alpha r_1),c_3\cot\phi/(\alpha r_1),0)$ and similarly for $B,D$.

Set $\sigma=(c_3+c_6)/2,\ \eta=(c_3-c_6)/2$. At $X,Y$ equations 3 and 6 give $Z=\sigma\to1$. Signs for 0 imply $\sigma<\chi<1$. All points of face 0 as well as $X,Y$ lie in the tetrahedron and hence tend to $W$. In total at least ten labels tend to $W$.

At $X,Y$ we have $x\cdot H=\mp(1-\sigma)$ and $\beta\,y\cdot H=\eta\mp\alpha(1-\sigma)$. Both values of $y\cdot H$ lie strictly between $-\sigma,\sigma$ by the signs for 2,5. Hence

$$
 |\eta|<\beta\sigma-\alpha(1-\sigma)<\beta(1-\alpha-\beta).
$$

Finally direct substitution in triples 135 and 246 gives

$$
 Z_G=\frac{c_3-\alpha}{1+\beta-\alpha},\qquad
 Z_E=\frac{c_6-\alpha}{1+\beta-\alpha},\qquad
 |Z_G-Z_E|<2\beta\to0.
$$

At $G$ we have $x\cdot H=-(1-Z_G)$, $y\cdot H=Z_G$. At $E$ we have $x\cdot H=1-Z_E$, $y\cdot H=-Z_E$. Therefore on every subsequence with $Z_G\to\lambda\in[0,1]$,

$$
 G\to(1-\lambda)C_*+\lambda W,\qquad
 E\to(1-\lambda)D_*+\lambda W .
$$

With spatial symmetry this is the same level $Z_G=Z_E=u/(u+m)$ because $c_3=c_6=1/(1+l+m)$. The levels $0<\lambda<1$ occur in the family with $u=h/T$, $v=1-u,\ \ell=j=h/(2T^2),\ m=i=\ell+(1-2u)/T,\ \gamma=\delta=T^2/h,\ k=1$, $x=(T,0),\ y=(T^2,c_*T)$ and $h=\lambda/(1-\lambda)>0$. For $T>2h$ we have $\gamma\ell=1/2$, $\ell/(\ell+m)<u$ and $z=(0,-c_*(1-2u)/(1+\ell+m))$, giving the same limiting vector as §4 of the independent bound. The endpoints follow by choosing diagonal sequences with $h\to0$ and $h\to\infty$, taking $T$ sufficiently large for each $h$.

This exhausts, up to relabelling and similarity, the limiting configurations of minimizing sequences with this symmetry of directions. One sequence may have several accumulation points. Uniqueness of the limiting defect vector does not imply uniqueness of shape. Any fixed positive lower bound on each normalized edge length makes the infimum in this subclass strictly greater than $48\pi^2/7$ when nonempty. Otherwise a minimizing sequence would have $AB$ tending to zero at nonzero diameter. The same follows for a positive threshold on volume divided by diameter cubed by collapse of the tetrahedron, or on every face area divided by diameter squared by collapse of face 0.
