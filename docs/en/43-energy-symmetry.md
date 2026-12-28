# 43. Symmetries and continuous descent in normal space

**English** · [Русский](../43-energy-symmetry.md) · [All notes](../../README.md)

28 December 2026 · [Step 07.2](../research-map.html#7.2) · [Interactive model](../../experiments/energy7/view.html) · [Replay](../../experiments/energy7/verify_all.py)

Related notes · [05](05-four-vertices.md) · [15](15-curvature-domain.md) · [41](41-energy-infimum.md) · [42](42-energy-limits.md) · [45](45-energy-paths.md) · [46](46-energy-experiment.md)

Internal checks only. External mathematical review is pending. All paths below are relative to [experiments/energy7](../../experiments/energy7/).

**A half-turn is the only possible nontrivial spatial symmetry. The negative gradient flow on seven spheres cannot approach the infimum.**

A surface isometry here is an ambient rigid motion preserving the embedded surface. Even for a similarity the scale must be one, since the diameter is finite and positive. The planar open patches identify the faces, and creases identify the edges. The vertices affinely span space, so their permutation uniquely determines the motion.

## Group and criterion

In the canonical labelling of Notes 05 and 15 the positive vertex counts on faces 0–6 are $2,3,4,1,3,4,1$ respectively. Face 0 is fixed setwise. Its neighbours occur in the order 1,2,3,4,5,6 up to cyclic shift and reversal. Colouring by the neighbours' positive vertex counts gives $a,b,c,a,b,c$ with three distinct colours. Only the identity and a shift by three positions preserve the colours. Every other face occurs as a neighbour, leaving just one nontrivial possibility

$$
 \tau=(14)(25)(36),\qquad (AB)(CD)(PQ)(RS)(TU)(EG)(XY).
$$

This also applies to gluing automorphisms preserving just the defect signs. Substitution verifies preservation of face cycles. Independent enumeration in sym/symmetry.py yields 42 gluing automorphisms. Exactly two preserve the extreme set, two the positive set and two the reflex angle pattern. Repetitions in the list of $K$ alone do not turn arbitrary vertex permutations into symmetries.

On the nondegenerate tetrahedron $\tau$ acts by an even permutation, so the motion preserves orientation. Its square fixes the tetrahedron. The midpoints of $AB,CD$ are distinct fixed points. The only possibility is a half-turn about their joining line. The spatial symmetry group is trivial or cyclic of order two. In particular there are no reflections, even if mirror images are identified in the similarity space.

The necessary and sufficient conditions in the physical parameters of Note 15 are

$$
 |AC|=|BD|,\quad |AD|=|BC|,\quad
 k=1,\quad \gamma=\delta,\quad u+v=1,\quad i=m,\quad j=l .
$$

By equality of all six distances the first two equations give the unique isometry exchanging $A,B$ and $C,D$. In barycentric coordinates this is $(a,b,c,d)\mapsto(b,a,d,c)$. Substitution in the seven plane equations gives precisely the remaining equations. In particular $F_0$ is perpendicular to the axis. Up to similarity the general domain has dimension 14 (five parameters for the tetrahedron and nine in Note 15). The symmetric domain has dimension seven (three and four respectively).

## An independent plane translation

Translate $F_1$ alone by a sufficiently small distance parallel to itself. Strictness persists by openness in Note 15. The edge directions and reflex flags are unchanged, preserving all 42 interior angles, all 14 signed defects and the energy.

Four points $C,D,R,S$ stay fixed because their triples omit 1. They are affinely independent. Indeed $R$ in plane $ACD$ has positive coordinate $a$, and $S$ in plane $BCD$ has positive coordinate $b$. A similarity between two members of the family permits only the identity permutation or $\tau$. In the first case these four points force the identity. In the second case it must exchange $C,D$ and $R,S$ and therefore coincide with the initial half-turn if the original shape was symmetric. The half-turn sends the fixed $F_4$ only to the initial $F_1$.

Thus every symmetric model lies in a continuous family of pairwise nonsimilar strict models. All except the original have trivial spatial group, with equality of defects in seven pairs and symmetry of directions preserved. From any asymmetric model the same translation gives a local family of pairwise nonsimilar asymmetric shapes. Otherwise a sequence of similarities with permutation $\tau$ for shifts tending to zero would give an initial symmetry by continuity or by the four fixed points. Hence no extremum in the open strict class can be isolated up to similarity. Active metric constraints may prevent such translations.

## Normal directions and averaging

Choose consistent unit normals as in Note 15 with the sign reversed for $F_4$, following Note 45. For each vertex and each nonincident face, the sign of the plane equation evaluated at that vertex is constant on the open canonical domain. Indeed the parameter domain is connected, we may first identify tetrahedra affinely and there are no extra incidences. This sign table is invariant under $\tau$, as can be checked on the symmetric reference model.

It suffices that an orthogonal map act by $\tau$ on the unoriented normal lines. Negate the map if necessary for determinant +1. If $U n_i=\varepsilon_i n_{\tau i}$, then $\varepsilon_i\varepsilon_j\varepsilon_k=1$ for each vertex triple. Indeed the determinants of consistently oriented normals for a triple and its ordered image have the same sign. Both are nonzero and the sign of their ratio is constant by Note 15. On the reference model the ratio is +1. The six triples on face 0 give $\varepsilon_1=\varepsilon_3=\varepsilon_5$ and $\varepsilon_2=\varepsilon_4=\varepsilon_6$. Then 135 and 246 force both signs to be +1, hence $\varepsilon_0=1$ too. Thus $U^2$ fixes every normal and is the identity. The map $U$ is a half-turn with axis direction $n_0$.

For fixed normals $n_i$ write the planes as $n_i\cdot X=d_i$. Each vertex triple intersects at a point linear in the seven offsets $d_i$. The strict vertex–plane signs therefore define an open convex cone in $d$. With the reference sign table the whole cone consists of strict models provided one is realized for these normals. Along a segment to the known model no vertex meets an extra plane and the vertex determinants stay fixed. The tetrahedron stays nondegenerate because plane 3 distinguishes $C,D$, $A\notin F_5$ while $C,D\in F_5$, and $B\notin F_2$ while $A,C,D\in F_2$. Every four planes contain a vertex triple, ruling out fourfold intersections. The continuation argument in Note 15, §2 now excludes a first self-intersection or new contact. In particular oriented edge directions persist.

For a half-turn of the normals, $d'_i=d_{\tau i}$ describes the same model after the motion $U$ and relabelling. The invariant sign table puts it in the same cone. The average $(d+d')/2$ thus gives a strict spatially symmetric model with the same edge directions and defects. This extends the lower bound in Note 45 to models with symmetry of directions alone. Averaging even preserves a lower bound on the shortest edge divided by diameter. Edge lengths are linear in $d$ in this cone, and diameter is convex as a maximum of norms of linear functions. This argument makes no claim for volume or areas.

At fixed normals three parameters $7-3-1$ remain modulo translations and positive scaling. For symmetric directions the space of $d$ splits into even and odd parts of dimensions 4 and 3. Translations contribute dimensions 1 and 2 respectively. Spatial symmetry amounts to eliminating the odd part by translation. Indeed placing the origin on the axis makes paired offsets equal, and conversely such offsets give a half-turn through the origin. In this three-dimensional shape space the symmetric slice has dimension $4-1-1=2$. Further rotations or reflections fixing each line of three independent normals form a finite set and leave the count unchanged.

## Exact check near the reference model

For $F_1:-3X-Z=-3+t$ with all other planes fixed the full interval preserving the strict sign table is $-1<t<3$. The script sym/symmetry.py computes this in rational arithmetic. For every nonincident vertex–face pair the substitution is affine in $t$. The nearest roots on either side of zero are $-1,3$. The argument with $C,D,R,S$ applies on the whole interval.

A short exact calculation in sym/rank.py verifies a stronger **local** result. Near the reference directions, symmetry of the defects under $\tau$ implies symmetry of the directions. Spatial symmetry need not follow.

Map the seven spheres of directions to the 14 oriented triangle areas, ordering each triple by increasing face index. Locally these are the defects with fixed row signs. For three unit vectors $a,b,c$ use

$$
 D=\det(a,b,c),\quad S=1+a\cdot b+b\cdot c+c\cdot a,\qquad
 d\Omega=2(S\,dD-D\,dS)/(S^2+D^2).
$$

Take independent rotations of each normal about the coordinate axes as columns, i.e. increments $e_j\times n_i$. The 21 columns span the 14-dimensional tangent space. Common rotations give kernel dimension at least three. At the reference system the rank attains the maximum 11. The following ordered rows and columns form a certificate

~~~
012 023 124 045 235 256 145 056 034 016 135
0x  0y  1x  1y  2x  2y  3x  3y  4x  4y  5x
~~~

Normalize the vectors $(0,0,1),(-3,0,-1),(0,-2,1),(-2,2,-3),(3,0,-1),(0,2,1),(2,-2,-3)$ by their lengths. The minor is 56 modulo 151 under $\sqrt5\mapsto55,\ \sqrt{10}\mapsto37,\ \sqrt{17}\mapsto35$. This substitution is valid. The square classes $5,10,17$ are independent by parity of prime exponents. Their roots generate a multiquadratic extension of degree 8, so it suffices to respect the three square relations. The program checks that all denominators inverted are nonzero under this substitution. A nonzero image rules out a zero minor.

Quotienting by common rotations leaves 11 parameters. For example fix $n_0$ and the azimuth of $n_1$. The inverse function theorem shows that the 11 selected defects determine the directions locally up to rotation. If the paired defects agree, apply the relabelling $\tau$ and the original spatial half-turn. The resulting system is close to the same reference model with the same labelled defects. Local uniqueness gives a matching rotation whose composition with the original half-turn realizes $\tau$ on the normals. By the previous section this is a half-turn. Averaging gives the converse.

The minor is real analytic in the strict model parameters and does not vanish identically. On the connected domain of Note 15 with tetrahedron orientation fixed its nonzero set is open and dense. Reflection gives the same rank for the other orientation. Thus generically every local deformation keeping the 14 defects fixed reduces up to similarity to three parameters of parallel translations. This proves neither global injectivity nor maximum rank everywhere.

## Nonzero first variation under a half-turn

In the open strict Szilassi class **no realization with a half-turn of the normal directions acting by $(14)(25)(36)$ is a critical point of the energy**. Spatial symmetry of the initial model is optional. When present it can be preserved in a descent direction. The result concerns free variations with no active metric constraints.

### Local coordinates

Follow Note 45. Place one normal at the north pole and denote the horizontal components of the next three by $x,y,z$ in representatives $(x,-1),(y,1),(z,-1)$. Complete each pair by the half-turn. Positive horizontal lengths and two azimuth differences $\phi,\psi$ give five independent parameters modulo rotation. Here $\phi$ is between 1 and 2, $\psi$ between 1 and 3, and the angle between 2 and 3 is $\phi+\psi<\pi$. These are open conditions. Any small direction changes are admissible because fixing the offsets of the unit normal equations preserves the required signs by Note 15. For initial spatial symmetry place the origin on the axis and retain pairwise equal offsets. For symmetry of directions alone one may keep the original offsets without any equality requirement.

Measure spherical triangle areas in units of $\pi$. Introduce six quantities

$$
 (p,j,L,t,r,b)=
 (\Omega_{012},\Omega_{024},\Omega_{013},\Omega_{016},
   \Omega_{023},\Omega_{035})/\pi.
$$

Locally the only relation among them is

$$
 F(p,j)+F(L,t)=F(r,b),\qquad
 F(u,v)=\operatorname{arccot}
 \frac{\cot(\pi u/2)-\cot(\pi v/2)}2 .
$$

Indeed the values of $F$ are $\phi,\psi,\phi+\psi$. For each of the three pairs recover the corresponding product of radii $\rho_i=\tan(\angle(n_0,n_i)/2)>0$ by

$$
 \rho_i\rho_j =
 \frac{2}{\sin F(u,v)\,[\cot(\pi u/2)+\cot(\pi v/2)]}.
$$

The denominators are positive at the initial point and nearby. The products $\rho_1\rho_2,\rho_1\rho_3,\rho_2\rho_3$ recover the three positive radii smoothly and uniquely. The radii and two azimuths determine the normals. Thus the relation is locally sufficient as well as necessary.

### Descent direction

For $F$ the first partial derivative is strictly positive and the second strictly negative. Fix $p,L,t,b$ and increase $j$ at unit speed. The constraint gives

$$
 \frac{dr}{dj}=\frac{F_2(p,j)}{F_1(r,b)}<0 .
$$

In the notation of Note 45 the remaining magnitudes are $a=2-p-j,\ c=r+b,\ g=L+b-j,\ x=2-L-t$. Thus the defect magnitude strictly decreases at the eight vertices $A,B,C,D,R,S,G,E$ and stays constant at the other six. Every magnitude is strictly positive, so

$$
 \frac{1}{4\pi^2}\frac{dE}{dj}
 =-(a+g)+(c+r)\frac{dr}{dj}<0.
$$

This gives an explicit smooth variation in the space of realizable normals. Passing to similarities leaves its effect on energy unchanged. Thus any hypothetical interior critical point in the full class must already break the symmetry of directions.

### Critical points cannot approach the global lower bound

Symmetry is now **unnecessary**. Use the limiting directions of Note 42 and the infimum of Note 41. In this section capital vertex labels denote defect magnitudes in **radians**. The gradient in $n_i$ is the spherical gradient holding the other normals fixed. Openness makes this an admissible first variation at every strict model. The admissible neighbourhood may depend on the model.

Set

$$
 z_j=\frac{n_j-(n_i\cdot n_j)n_i}{1+n_i\cdot n_j}
 \quad (j\ne i).
$$

In oriented tangent coordinates this is stereographic projection with $n_i$ at the origin. For a triple $ijk$ the oriented area derivative when moving $n_i$ is, up to a common sign, the dot product of velocity with a quarter-turn of $z_j-z_k$. Indeed in $2\arg(1+\bar z_i z_j)+2\arg(1+\bar z_j z_k)+2\arg(1+\bar z_k z_i)$ at $z_i=0$ we have $dz_i=dn_i/2$. A fixed branch gives the same derivative.

Face 3 has vertex cycle $U,R,C,G,X,Y$ and consecutive intersecting faces $0,2,5,1,6,4$. With consistent traversal the oriented areas give signed $K$ up to one common sign irrelevant for the norm. Hence half the norm of the energy gradient in this normal is the norm of

$$
 (R-U)z_0-(R+C)z_2+(C+G)z_5+
 (X-G)z_1+(Y-X)z_6+(U-Y)z_4 .
$$

For any minimizing sequence in canonical coordinates $n_1,n_2\to e_1,\ n_4,n_5\to-e_1$ while $n_3$ tends to a unit vector orthogonal to $e_1$. No other normal becomes opposite to $n_3$, including $n_6$, since both have limiting third component $-\sin(\pi/14)\ne0$. Thus $z_1,z_2\to e_1$, $z_4,z_5\to-e_1$ while $z_0,z_6$ remain bounded. The coefficients in the indicated order tend to $(0,-12,8,6,0,-2)\pi/7$. The vector tends to $-12\pi e_1/7$. For face 6 relabel by $\tau$. Hence

$$
 \|\nabla_{n_3} E\|\longrightarrow 24\pi/7,\qquad
 \|\nabla_{n_6} E\|\longrightarrow 24\pi/7 .
$$

Thus there is $\epsilon>0$ such that for **all** strict realizations with $E<48\pi^2/7+\epsilon$ both norms exceed, for instance, $12\pi/7$. Otherwise a sequence of violations would contradict these limits. This does not compute $\epsilon$. Existence of critical points elsewhere remains unresolved.

### Divergence of the full gradient and impossibility of reaching optimal energy

More strongly, the full gradient on the product of seven unit spheres **grows without bound** on every minimizing sequence. Put $\delta=\|n_1+n_5\|$. By Note 42, $\delta\to0$ and $\|n_1+n_4\|\to0$. Use stereographic $z_j$ for $i=1$. Only $z_4,z_5$ are unbounded. We have $\delta\|z_5\|=\sqrt{4-\delta^2}\to2$ and $\|z_4\|\to\infty$.

The angle between $z_4,z_5$ tends to $3\pi/7$. Indeed

$$
 \left|\arg(1+\overline z_4 z_5)\right|=|K_{145}|/2\to3\pi/7,
$$

and the product of magnitudes diverges, so adding one changes the argument modulo $2\pi$ by a quantity tending to zero. In half the gradient for face 1, up to a common rotation, the coefficients of $z_5,z_4$ are $-(G+B),B-A$ by the cycle $P,T,X,G,B,A$. The remaining terms are bounded. Project orthogonally onto the line perpendicular to $z_4$ to eliminate the second unbounded direction. Since $G+B\to6\pi/7$, we obtain

$$
 \liminf \delta\,\|\nabla_{n_1}E\|
 \ \ge\ \frac{24\pi}{7}\sin(3\pi/7)>0 .
$$

This bound requires no comparison of the two collapse rates. One can likewise relabel by $\tau$. Thus for any fixed $0<c<(24\pi/7)\sin(3\pi/7)$ throughout a sufficiently low sublevel set $E<E_*+\epsilon_c,\ E_*=48\pi^2/7$ we have $\delta\,\|\nabla E\|\ge c$. Otherwise a violating sequence contradicts the estimate. Here and below the normal orientations are consistent.

On the open set $\mathcal N\subset(S^2)^7$ of directions realizable by strict models in canonical labelling, consider continuous gradient descent in the ordinary product metric

$$
 \dot n_i=-\nabla_{n_i} E,\qquad
 \dot E=-\|\nabla E\|^2,\qquad \|\dot n\|=\|\nabla E\| .
$$

The spherical areas uniquely determine energy as a smooth function of the normals on the strict domain. The plane offsets play no role. If $E(t)\to E_*$ at a finite or infinite terminal time then $\delta(t)\to0$. Sufficiently late along the trajectory

$$
 |(\log\delta)'|
 \le\frac{\|\dot n_1\|+\|\dot n_5\|}{\delta}
 \le\frac{\sqrt2\,\|\nabla E\|}{\delta}
 \le\frac{\sqrt2}{c}\|\nabla E\|^2
 =-\frac{\sqrt2}{c}\dot E .
$$

The last expression is integrable since energy is monotone and bounded below. More precisely, for each $t\ge t_0$ on this segment,

$$
 \delta(t)\ge\delta(t_0)
 \exp[-\sqrt2\,(E(t_0)-E(t))/c]>0
$$

with a positive uniform lower bound after replacing $E(t)$ by $E_*$. This is a contradiction. No such gradient trajectory from the strict domain reaches the optimal limit, meaning $E\to E_*$. Coincidence of degenerate limiting coordinates alone does not determine the limiting angles and remains a separate possibility.

This extends to every absolutely continuous trajectory satisfying $-\dot E\ge\eta\,\|\nabla E\|\,\|\dot n\|$ almost everywhere for some constant $\eta>0$. Replace $c$ by $\eta c$ in the integral bound. A positive change of time thus leaves the obstruction in place.

### Exit time and length

For any $M>0$ there is $\epsilon_M>0$ such that throughout $E<E_*+\epsilon_M$ we have $\|\nabla E\|>M$. This follows from gradient divergence on every minimizing sequence. Start the pure flow at $E(0)<E_*+\epsilon_M$ and let $T$ be the maximal forward time in the open set $\mathcal N$. Monotonicity keeps the whole trajectory in this sublevel set. With $E_T=\lim_{t\uparrow T}E(t)$ we have

$$
 T\le\frac{E(0)-E_T}{M^2}<\frac{E(0)-E_*}{M^2},\qquad
 \operatorname{length}(n|_{[0,T)})\le
 \frac{E(0)-E_T}{M}<\frac{E(0)-E_*}{M}.
$$

The first bound follows from $-\dot E>M^2$ and the second from $\|\dot n\|\le-\dot E/M$. Strictness on the right uses $E_T>E_*$ proved above. In particular as initial energy approaches the infimum both time and length are $o(E(0)-E_*)$ uniformly in the initial data.

Finite length in the complete space $(S^2)^7$ gives a limit of the normals as $t\uparrow T<\infty$. If it belonged to the open set $\mathcal N$, smoothness of the vector field would allow continuation, contradicting maximality. Thus the trajectory reaches the boundary of realizable directions in finite time with energy strictly above the infimum. Offset conditions or metric thresholds can end a practical run earlier.

### Relation to the implemented algorithm

The flow result concerns the stated differential equation. In ../../cmd/szilassi/lab.js the step function tries 28 individual tilts about two axes in both directions for each plane. When tilting, move recomputes the offset from the mean position of the face vertices. It applies geometric tolerances, a length threshold and a numerical improvement threshold. In ../../cmd/szilassi/flow.js failure to improve halves the step. These finite moves and stopping rules do not integrate the stated system. The continuous flow conclusions need separate justification for this procedure.

### Why signs alone are insufficient

Stationarity is linear in the 14 values $K$ if one fixes the normals and ignores that they also determine the true angles. The relaxation has an exact example. The script sym/signcheck.py specifies seven rational unit normals and rational offsets. It solves the 14 triple intersections, checks 98 incidences and signs, recovers the barycentric parameters of Note 15 and verifies its strict inequalities. For every face $i$ and ordered consecutive corners $v,w$ sharing a second face $j$ it assembles

$$
 \sum_{(v,w)\in\partial F_i} (k_v-k_w)
 \frac{n_j-(n_i\cdot n_j)n_i}{1+n_i\cdot n_j}=0,
 \qquad \sum_v k_v=0 .
$$

Add $k_C=1,\ k_R=-1$ and solve over the rationals. Normalizing by the largest magnitude gives approximately

~~~
 A        B        C        D        P        Q        R
 0.11459  0.08854  0.00379  0.05766  1        0.21194 -0.00379
 S        U        T        G        E        X        Y
-0.00926 -0.09851 -0.14964 -0.24529 -0.16531 -0.25415 -0.55057
~~~

The equations and signs are checked before rounding. Thus zero sum, the correct six positive and eight negative signs, and the bound $|k_v|<2\pi$ are compatible with linear stationarity at admissible normals. The numbers $k_v$ are formal weights. For example even the sum of the four extreme magnitudes after normalization is below one, whereas for genuine defects it exceeds $4\pi$. This restricts sign-based proofs and supplies no actual stationary model.

#### Additional sum constraints

The second example in sym/signcheck2.py satisfies several stronger restrictions as well. Numbers are in units of $\pi$. As before all signs, incidences, the domain of Note 15 and linear equations are checked over the rationals. The two extra equations selecting a formal solution now read $k_A=142523/100000,\ k_B=134557/100000$.

~~~
 A        B        C        D        P        Q        R
 1.42523  1.34557  0.81983  0.43920  0.01015  0.00984 -0.01009
 S        U        T        G        E        X        Y
-0.03196 -0.43433 -0.81300 -0.00958 -0.01009 -1.67516 -1.06562
~~~

Write $A,B,\ldots$ for the magnitudes of these formal weights. All the following hold simultaneously

$$
 \sum k_v=0,\quad 0<|k_v|<2,\quad
 \sum k_v^2>48/7,\quad
 C>G,\quad D>E,
$$

$$
 0<A+B+C+D-G-E-4<\min(C-G,D-E),\qquad
 0<A+B-G-E-X-Y<1 .
$$

They remain consistent with the stationarity equations using real stereographic coefficients. Yet exact arithmetic gives $1+n_1\cdot n_2+n_2\cdot n_4+n_4\cdot n_1>0$. The true area of 124 is therefore less than $\pi$ while formally $k_A>1$. Again only the relaxed problem has been solved. The question of critical points in the full class remains open.

### Global Laplacian bound and absence of local maxima

The following argument is independent of minimizing sequences. On the product of seven unit spheres take $\Delta=\operatorname{div}\nabla$. At every strict model

$$
 \Delta_i E=2\sum_{j\sim k}\|z_j-z_k\|^2
 \ge\frac{16}{3},\qquad \Delta E\ge\frac{112}{3}.
$$

Here $z_j$ are stereographic projections with $n_i$ at the origin. Sum over the six corners of face $i$. When varying a single normal $n_i$, every incident triple has harmonic oriented area. In any local stereographic chart its area up to an additive constant and common sign is

$$
 2\arg\frac{1+\bar z_k z_i}{1+\bar z_j z_i}.
$$

Use a smooth local branch of the logarithm. Conformality of the chart identifies harmonicity in the plane and on the sphere. The signs converting areas to signed defects are locally constant. Thus $\Delta_i E=2\sum_{v\ni i}\|\nabla_i K_v\|^2$, giving the first equality by the derivative formula above.

For the lower bound choose positive $a_j$ for $j\in\{1,2,4,5\}$ satisfying $\sum a_j n_j=0$, available by Note 41, §1. Elsewhere set $a_j=0$. For $j\ne i$ put $w_j=a_j(1+n_i\cdot n_j)$. Their sum is positive, $\sum_{j\ne i}w_j z_j=0$ and

$$
 \sum_{j\ne i}w_j(\|z_j\|^2-1)
 =-2\sum_{j\ne i}a_j\, n_i\cdot n_j=2a_i\ge0.
$$

Thus for any centre $y$ the weighted mean of $\|z_j-y\|^2$ is at least $1+\|y\|^2$, so the smallest disk covering all six points has radius $R$ at least one.

Every closed polygonal chain through these points has length at least $4R$. Indeed the centre of the minimum disk belongs to the convex hull of its contact points, since otherwise a small shift towards all of them would decrease the radius. In the plane two or three contact points suffice to contain the centre in their convex hull. Two diametrically opposite points require two paths each of length at least $2R$. For three points the inscribed triangle has perimeter bounded above by the chain length by the triangle inequality. Its angles are at most $\pi/2$, so $2R(\sin A+\sin B+\sin C)\ge4R$ by $\sin A\ge 2A/\pi$. Cauchy–Schwarz bounds the sum of the six squared lengths below by $16R^2/6\ge8/3$, as required.

Thus even varying one normal rules out local maxima. At each critical point every one of the seven two-dimensional coordinate subspaces has a direction of positive second derivative. The full Hessian is nonzero there. The implicit function theorem for one gradient component thus locally covers the critical set by smooth hypersurfaces. In particular its Riemannian volume is zero. Saddles and local minima remain possible.

For the exact flow $\dot n=-\nabla E$ the divergence of its field is at most $-112/3$. By Liouville's formula the Riemannian volume Jacobian in direction space after time $t$ is at most $\exp(-112t/3)$ wherever the flow stays strict for that time. Volume contraction alone does not imply convergence of different trajectories to one point.
