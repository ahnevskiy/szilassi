# 15. Strict Szilassi realizations and the boundary of the feasible parameter domain

**English** · [Русский](../15-curvature-domain.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.3](../research-map.html#8.3) · [Labelling](13-curvature-gap.md) · [Finite enumeration](05-four-vertices.md) · [Verification program](../../experiments/evolution/check_limits.py)

**Any two strict realizations can be joined by a continuous deformation** after suitable relabelling and, if necessary, reflection. Size constraints may change the connectivity of the space. With positive lower bounds on edge lengths and volume, every limit point of a sequence maximizing the curvature fraction attains at least one of the prescribed metric thresholds. We also examine four ways in which planes can coincide. Our thresholds exclude two of them from the global optimum. The argument relies on a finite enumeration checked internally. There has been no external review.

## 1. A strict realization has no extra incidences

At each vertex the three outgoing edges are linearly independent and the three corresponding planes have a unique point of intersection (note 05). Define the profile to be the vector of seven counts of reflex angles, ordered by face label. In the test `cmd/szilassi/curvature_test.go` the 21 side tables that survive the constraint on the number of reflex angles have 21 distinct profiles. Thus the profile determines the entire table up to sign reversals of individual columns.

Suppose a vertex also lies on a fourth plane. Under parallel translations of the planes, the value of the fourth plane's affine function at this vertex depends linearly on the changes in the constant terms, with a nonzero coefficient for the translation of the fourth plane. Choose a direction of translation outside the union of the finitely many hyperplanes of zero change for all extra incidences. Two sufficiently small opposite translations preserve simplicity of the faces, signs of turns and the profile. The necessary conditions of the enumeration do not require the perturbed surfaces to be embedded. In the column of the fourth plane the sign in question changes, while the sign in at least one other row stays fixed and nonzero (the original hull is three-dimensional). This contradicts uniqueness of the table for the given profile.

## 2. Open parameter domain

To the vertex notation of note 13 add the triples $G=135$, $X=136$ and $Y=346$. In the tetrahedron $A,B,C,D$ write the barycentric coordinates as $a,b,c,d$. Then

$$
F_2:b=0,\quad F_5:a=0,\quad F_0:a+kb=\gamma c+\delta d,
\quad F_1:q=u,\quad F_4:q=v,\qquad q=d/(c+d).
$$

Here $k,\gamma,\delta>0$ and $0<u<v<1$. The relative sizes of $\gamma,\delta$ do not matter. Expressions involving $q$ are understood after multiplication by $c+d$. The signs at $A,B,C,D$ imply

$$
F_3:d=l a+m b,\qquad F_6:c=i a+j b,\qquad l,m,i,j>0.
$$

Introduce the coordinates

$$
\bar q=\frac{\delta q}{\gamma(1-q)+\delta q},\qquad
\bar x=\frac a{\gamma c+\delta d},\qquad
\bar y=\frac {kb}{\gamma c+\delta d}.
$$

The function $q\mapsto\bar q$ is strictly increasing. A bar denotes the transformed value of a parameter. Set $r=q(R)$, $s=q(S)$, $q_0=l/(l+i)$ and $q_1=m/(m+j)$. On the line $F_3\cap F_6$, the endpoints of its intersection with the tetrahedron have parameters $q_0,q_1$ and lie at $b=0,a=0$, respectively. Indeed, $q$ there is the average of these two numbers with weights $(l+i)a,(m+j)b$. The points $X,Y$ on the line satisfy $q=u,v$ and $a,b>0$. The order of the endpoints follows, for example, from $F_3(E)>0$ when we write $F_3=d-l a-m b$ and from $F_6(G)>0$ when we write $F_6=c-i a-j b$.

In the new coordinates

$$
F_0:\bar x+\bar y=1,\quad
F_3:\bar q=\bar r\bar x+\bar M\bar y,\quad
F_6:1-\bar q=\bar I\bar x+(1-\bar s)\bar y,
$$
$$
\bar I=\bar r(1-\bar q_0)/\bar q_0,\qquad
\bar M=(1-\bar s)\bar q_1/(1-\bar q_1).
$$

**The full open domain**, allowing admissible relabellings, is

$$
0<\bar q_0<\bar u<\bar r,\bar s<\bar v<\bar q_1<1,\qquad k,\gamma,\delta>0.
$$

A comma separating two variables means that both lie between the same bounds. Equality $\bar r=\bar s$ is allowed. For every vertex off $AB$ the inverse formula is

$$
(a:b:c:d)=(\bar x:\bar y/k:(1-\bar q)/\gamma:\bar q/\delta).
$$

To finish proving necessity of the first inequalities, observe that $\bar r,\bar s$ lie strictly between $\bar u,\bar v$ by the signs at $R,S$.

### Sufficiency

For brevity we omit the bars in this paragraph. Take any nondegenerate tetrahedron and any admissible parameters. Planes $0,1,2,3,4,5,6$ have equations $x+y=1$, $q=u$, $y=0$, $q=rx+My$, $q=v$, $x=0$ and $1-q=Ix+(1-s)y$, respectively. We have $I>1-u$ and $M>v$. The coordinates $(x,y,q)$ of the vertices off $AB$ can be checked directly.

| Vertices | Coordinates |
|---|---|
| $C,D$ | $(0,0,0),(0,0,1)$ |
| $P,R,Q,S$ | $(1,0,u),(1,0,r),(0,1,v),(0,1,s)$ |
| $E,G$ | $((1-v)/I,0,v),(0,u/M,u)$ |
| $T$ | $q=u$, $x+y=1$, $x=(s-u)/(I-1+s)$ |
| $U$ | $q=v$, $x+y=1$, $y=(v-r)/(M-r)$ |
| $X,Y$ | points with $q=u,v$ on the segment from $(q_0/r,0,q_0)$ to $(0,(1-q_1)/(1-s),q_1)$ |

In every case the intersection point is unique and lies on no fourth plane. At $T,U$ both coordinates $x,y$ are strictly positive. At $T$ we have $rx+My>u$, and at $U$ we have $Ix+(1-s)y>1-v$. At $X,Y$ both coordinates are positive and $x+y<1$ by the values at the endpoints of the segment. At $E,G$ the required strict signs follow from $q_0<v$ and $q_1>u$. The remaining signs follow by substitution. The points $A,B$ belong to exactly their prescribed triples because all coefficients are positive. In particular, the vertices are distinct, the edges have nonzero length and the three outgoing rays at every vertex are linearly independent.

Every set of four faces in scheme A contains at least one vertex triple. Of the 35 sets, 14 contain exactly one triple and 21 contain two, by direct count. Thus no four planes can pass through one point. Join the parameters to the reference parameters within the domain defined by strict linear inequalities. We may first identify the tetrahedron itself with the reference tetrahedron by an invertible affine map.

* A simple boundary cycle cannot cease to be simple. At the first contact of nonadjacent sides, a vertex would lie on the line of a nonadjacent edge and hence on an extra plane. Adjacent sides cannot be collinear. The signs of the turns are preserved.
* For two faces, consider their common line. At each end of the shared edge, at least one angle is convex and the turns are preserved, so no new common continuation can appear. Locally along the path each endpoint has a uniform neighborhood free of nonadjacent sides.
* Away from the common edge, track where the line intersects the face boundaries. No vertex can lie there. Intersections with the remaining sides, if any, are transverse and move continuously. Simplicity preserves the order of two such points of the same face. A coincidence of points from different faces would require four planes through one point or, if the two sides share the same third plane, a self-intersection of the boundary of that third face. Hence the order is preserved and no new contacts arise.

Thus every choice of parameters gives a strict embedding. In particular, after relabelling and up to reflection, any two strict realizations can be joined by a path of strict realizations. We make no claim that such a path preserves metric thresholds.

## 3. Compact variables for limiting shapes

Return to the physical parameter $q$. Normalize the diameter to 1 and place $A$ at the origin. Assume $\ell\ge e>0$ and $V\ge w>0$. We may additionally impose a lower bound on the face areas. All 14 vertices lie in the closed unit ball. After passing to a subsequence their coordinates converge, and the limiting tetrahedron is nondegenerate because $\Delta\ge6w$. From $|AP|\le 1/(1+f(u))$, $i f(u)>1-u$ and $e\le |ED|\le(1-v)(1+1/i)$ we obtain $1-v\ge e^2(1-u)$. Symmetrically, $u\ge e^2v$.

Set

$$
\alpha=u/v,\quad\beta=(1-v)/(1-u),\quad
z=(q-u)/(v-u),\quad
\phi(z)=\alpha+(1-\alpha)z,\quad \psi(z)=1-(1-\beta)z.
$$

Here $\phi=q/v$, $\psi=(1-q)/(1-u)$, $v=(1-\beta)/(1-\alpha\beta)$ and $u=\alpha v$. Introduce

$$
\lambda=\gamma(1-u)+\delta v,\quad \mu=\lambda/k,\quad t=\delta v/\lambda,\quad
g=(1-t)\psi+t\phi,\quad x=\frac a{\lambda(c+d)},\quad y=\frac b{\mu(c+d)}.
$$

The symbol $\mu$ in this section denotes an axis scale, distinct from the ray coefficient in note 13. Write $p=z(R)$, $h=z(S)$ and $g_0=g(0)$, $g_1=g(1)$. Then

$$
F_0:x+y=g,\qquad F_3:\phi=Lx+My,\qquad F_6:\psi=Ix+Jy,
$$
$$
L=\phi(p)/g(p),\quad J=\psi(h)/g(h),\quad
I> L/\alpha,\quad M>J/\beta.
$$

The last two inequalities are equivalent to $q_0<u$ and $q_1>v$. The physical point with coordinates $(x,y,z)$ is

$$
\frac{\lambda x A+\mu y B+W(u+(v-u)z)}{1+\lambda x+\mu y}.
$$

This expression remains meaningful in the limit. The table also gives an algorithm for constructing the vertices.

| Point | $x$ | $y$ | $z$ |
|---|---:|---:|---:|
| $P$ | $g_0$ | 0 | 0 |
| $R$ | $g(p)$ | 0 | $p$ |
| $Q$ | 0 | $g_1$ | 1 |
| $S$ | 0 | $g(h)$ | $h$ |
| $E$ | $\beta/I$ | 0 | 1 |
| $G$ | 0 | $\alpha/M$ | 0 |
| $U$ | $(M g_1-1)/(M-L)$ | $(1-Lg_1)/(M-L)$ | 1 |
| $T$ | $(1-Jg_0)/(I-J)$ | $(Ig_0-1)/(I-J)$ | 0 |
| $X,Y$ | $(M\psi-J\phi)/(MI-LJ)$ | $(I\phi-L\psi)/(MI-LJ)$ | 0 and 1, respectively |

The following constraints are necessary in the limit.

1. $e^2\le\alpha,\beta\le1$, hence $e^2\le g,\phi,\psi\le1$ on $[0,1]$. The edges $AP,BQ$ give upper bounds $\lambda,\mu\le(1/e-1)/e^2$. The two scales cannot vanish simultaneously because of $PT$.
2. If $\alpha=\beta=1$, then $g$ is constant, $v-u\to0$ and $P=R$ in the limit, which is impossible. Thus $\alpha\beta<1$. The edges $PR,QS$ give $p>0,h<1$.
3. $I,M$ are bounded. Otherwise, as $I\to\infty$, at $X$ we obtain $x_X\le1/I\to0$, $y_X-\alpha/M=-Lx_X/M\to0$ and $X=G$, contradicting the length bound for edge $XG$. Similarly, as $M\to\infty$ we get $Y=E$. Also $I\ge L/\alpha$ and $M\ge J/\beta$, so $MI-LJ>0$.
4. The functions $\phi/g$ and $\psi/g$ are nondecreasing and nonincreasing, respectively, with strict monotonicity for $t<1$ and $t>0$, respectively. Hence $M\ge J/\beta\ge 1/g_1\ge L$ and $I\ge L/\alpha\ge1/g_0\ge J$. When $p=1$ we must have $M=L$, since otherwise $U=R$. This vanishing of the denominator is possible precisely when $p=1,t=0,M=J/\beta$. Then $U$ lies in the open segment $RQ$ by passage to the limit and the nonzero edge lengths. Symmetrically, $h=0$ requires $I=J$, which is equivalent to $h=0,t=1,I=L/\alpha$ and places $T$ inside $PS$. The table has no other indeterminacies.

### Boundary types

We now describe the necessary alternatives. Equalities may occur together, and satisfying the listed inequalities alone does not guarantee that the metric thresholds hold.

* When $\alpha=1$ we have $u=v=1$. The edges $PR,QS$ imply $\lambda,\mu>0,t<1$. All vertices except $C$ lie in $ABD$. Planes 0, 1, 4 and 6 coincide. Symmetrically, when $\beta=1$ we have $u=v=0$, all vertices except $D$ lie in $ABC$, and planes 0, 1, 3 and 4 coincide.
* When $\alpha,\beta<1$ and $\lambda=0$, planes 0, 3, 5 and 6 coincide. When $\mu=0$, planes 0, 2, 3 and 6 coincide. These facts follow from the homogeneous equations, for example $d=(vL/\lambda)a+(vM/\mu)b$ and $c=((1-u)I/\lambda)a+((1-u)J/\mu)b$.
* In the remaining cases $0<u<v<1$ and $\lambda,\mu>0$. The planes are pairwise distinct. In particular, when $t=0$, the condition $p>0$ implies $I>1=J$, so 0 and 6 are distinct. When $t=1$, planes 0 and 3 are distinct by the same reasoning. For all other pairs this follows immediately from their equations.
* In this last region, when $I=L/\alpha$, point $X$ lies in the interior of edge $CR$ by $y_X=0$ and $0<u<r$. When $M=J/\beta$, point $Y$ likewise lies in the interior of $DS$. When $t=0$ the points $D,Q,S,T$ are collinear, $Q$ lies inside $DS$ and $T$ inside $BG$. Indeed, $J=1$ and $I>1$, giving $x_T=0$ and $y_T=1>\alpha/M$. By symmetry, when $t=1$ the point $P$ lies inside $CR$ and $U$ inside $AE$. If none of these four conditions holds, the parameters belong to the strict open domain.

If each face has positive area, its limiting plane is uniquely determined. No angle of the convex face 0 can shrink to zero. The whole face lies in a sector of radius 1 with the given angle, so the angle is at least twice the face area. This argument allows straight angles.

### Which of the two angular defects can vanish?

If $0<u<v<1$ and $\lambda,\mu>0$, the rays at $P$ to $A,R,T$ are linearly independent. The first two lie in $b=0$, with $q(R)>q(P)$, while the coordinate of $T$ denoted by $b$ is positive because the only point on the line $q=u$ in face 0 with $b=0$ is $P$. A symmetric argument applies at $Q$. Thus both angular defects remain strictly positive, even at contacts. For the four types of coincident planes, the ray directions in the next section give precisely

$$
K_P=0\quad\Longleftrightarrow\quad \alpha=1\ \text{or}\ \mu=0,\qquad
K_Q=0\quad\Longleftrightarrow\quad \beta=1\ \text{or}\ \lambda=0.
$$

Indeed, in each of these four situations one angular defect is zero and the other is positive by the lower bound on their sum from note 13. Here and below the angle between collinear rays means the limit of the smaller angle between them.

## 4. The supremum requires an active metric threshold

**Claim.** Suppose the feasible set is nonempty, $e,w>0$, and at diameter 1 we impose lower thresholds on the shortest edge, volume and possibly minimum face area. Then every limit point of a maximizing sequence attains at least one of these thresholds. The claim does not identify a threshold common to all limit points. We do not assume convergence of the whole sequence.

At the boundary, volume means the limit of the volumes, computed as the absolute value of the signed sum of tetrahedral volumes using fixed orientations of the face cycles. This formula is continuous in the vertices. Similarly, for area we use the norm of the vector area. The positive angular defects at the six fixed vertices extend via the three smaller angles because no edge length vanishes. At the extreme vertices the three rays lie strictly in an open hemisphere by a strictly supporting functional of the tetrahedron, so their angular defects remain positive. The fraction $\mathcal C$ is continuous in this sense.

Suppose all thresholds hold with slack in the limit. Vary the parameters along the original sequence while keeping the tetrahedron fixed. It suffices to obtain an arbitrarily small change in the limiting vertices that strictly increases the limiting fraction. Then sufficiently late terms of the new sequence satisfy all thresholds and exceed the supremum of the original problem.

When $0<u<v<1$ and $\lambda,\mu>0$, the rays at $A,B,P,Q$ stay fixed as we vary $I,M$ with the other parameters fixed. They follow intersections of unchanged planes, and continuity preserves their directions. At $C$ the rays are proportional to

$$
D-C,\quad A-C+(vL/\lambda)(D-C),\quad B-C+(vM/\mu)(D-C).
$$

At $D$ we obtain symmetrically $C-D$, $A-D+((1-u)I/\lambda)(C-D)$ and $B-D+((1-u)J/\mu)(C-D)$. Increasing $M$ strictly increases $K_C$, and increasing $I$ strictly increases $K_D$. Indeed, adding a positive multiple of the first ray to one of the others enlarges the cone of nonnegative functionals. Linear independence of the rays makes the enlargement strict. In coordinates given by values on the original rays, one can assign 1 to the first ray and the unchanged ray, and a small negative value to the ray being changed. The new part of the cone contains an open patch of the sphere. Its area adds to the angular defect by the formula in note 13. If $M=L$, vary only $I$. If $I=J$, vary only $M$. Otherwise either will do. This keeps any indeterminate ratio for $U$ or $T$ unchanged. In all cases $K_P+K_Q>0$ by the bound in note 13, so increasing the numerator strictly increases the fraction.

When $\lambda=0$, decrease $\mu$ by a small relative amount. In the limit $P=W(u),R=W(r)$, so at $P$ the rays point along $A-W(u),D-C,B-W(u)$. From $0\le y_U\le g_1$ and the nonzero length of $UQ$ it follows that $U$ lies in $[W(v),Q)$. At $Q$ the rays to $B,U$ are opposite. Both angular defects stay fixed. The rays at $A,B$ also stay fixed. At $C$ two rays point along $D-C$, and the third has the form $B-C+(vM/\mu)(D-C)$. As $\mu$ decreases, its angle with the first ray strictly decreases, so the angular defect strictly increases. The same holds at $D$. The case $\mu=0$ is symmetric.

When $\alpha=1$, the points $P,R$ lie on $AD$, with $P$ between $A,R$. The points $Q,S$ lie on $BD$, with $S$ between $Q,B$. Thus $K_P=0$, and $K_Q$ depends only on the angle between $B-D$ and the direction from $Q$ to $Z=(\lambda g_1 A+D)/(1+\lambda g_1)$, since $U$ lies on the segment $QZ$ and differs from $Q$. Reduce the distances from $D$ to $Z$ and $Q$ by the same factor close to 1. We can do this by independent small decreases of $\lambda,\mu$ using the strictly increasing functions $s\mapsto s g_1/(1+s g_1)$. The direction $Z-Q$ is preserved. The rays at $A,B,D$ are preserved as well. At $C$ both outer coefficients $vL/\lambda,vM/\mu$ strictly increase, raising $K_C$. The parameters $x,y,z$ of all vertices stay the same, including when the value of $U$ splits on the degenerate stratum. For $\beta=1$ the proof is symmetric.

This exhausts the cases. Thus a maximum with slack in all thresholds is impossible, even at limiting contacts inadmissible in the strict class. The claim does not specify which threshold is attained or establish existence of a maximum among strict realizations.

## 5. Examples of attainable boundary configurations

All ten basic cases in the table below are attainable even with thresholds $\ell\ge0{,}02$, $A_{\min}\ge0{,}01$ and $V\ge0{,}01$ at diameter 1. For the check take the tetrahedron with vertices $(1,1,1)$, $(1,-1,-1)$, $(-1,1,-1)$ and $(-1,-1,1)$ and normalize by its diameter $\sqrt8$. Define $b_I=I-L/\alpha$ and $b_M=M-J/\beta$. The initial parameters are

$$
(\alpha,\beta,t,p,h,\lambda,\mu,b_I,b_M)=(1/2,1/2,1/2,1/2,1/2,2,2,2,2).
$$

In each row apply one of the two symmetric substitutions. Keep all unmentioned parameters fixed. Take $\tau>0$ sufficiently small and let it tend to zero. The last three columns give approximate limiting values.

| First path | Symmetric path | $\ell$ | $A_{\min}$ | $V$ |
|---|---|---:|---:|---:|
| $b_I=\tau$ | $b_M=\tau$ | 0.066667 | 0.071111 | 0.045443 |
| $\alpha=1-\tau$ | $\beta=1-\tau$ | 0.030303 | 0.035319 | 0.026249 |
| $\lambda=\tau$ | $\mu=\tau$ | 0.066667 | 0.076061 | 0.039284 |
| $t=\tau$ | $t=1-\tau$ | 0.080123 | 0.097147 | 0.039898 |
| $p=1-\tau,t=\tau^2,b_M=3\tau$ | $h=\tau,t=1-\tau^2,b_I=3\tau$ | 0.080123 | 0.106255 | 0.037943 |

In the last row, along the first path, $J=1$, $M=2+3\tau$, $L=2-3\tau+O(\tau^2)$ and $g_1=(1+\tau^2)/2$. Hence $y_U\to1/4=g_1(0)/2$, so $U$ occupies the midpoint of the segment **in the coordinates $x,y$**. In physical coordinates the axis scales in this example are equal, so this is again the midpoint. On the second path, symmetrically, $x_T\to1/4$. The denominators do not vanish in the other rows. We compare squares of normalized quantities with squared thresholds using rational arithmetic. By continuity the strict margin persists for all sufficiently small positive $\tau$. Section 2 ensures every such realization is embedded.

From the repository root, the command `python -B -m experiments.evolution.check_limits` checks the 35 sets of four faces, reconstructs all vertices of the reference and the example from note 13 from their parameters, invokes the independent embedding check for 30 rational examples and three points on each of the ten paths, and checks the metric thresholds in the limit. The reported increase in the fraction for a trial parameter change uses floating-point arithmetic and serves only as a diagnostic. Section 4 proves monotonicity.

## 6. Two types of coincident planes are excluded even with active thresholds

### Three-ray lemma

Let $r_1,r_2,r_3$ be three linearly independent vectors with a common origin, with distances between their endpoints at most 1. We require no bounds on the vector lengths themselves. Set

$$
d=|\det(r_1,r_2,r_3)|,\qquad
\theta_i=\angle(r_j,r_k),\qquad
K=2\pi-\sum_i\theta_i,\qquad
n_i=|r_j\times r_k|
$$

for $\{i,j,k\}=\{1,2,3\}$. Then for $K\le1/15$ we have

$$
K\ge\frac{4d^2}{\tan^3((\pi+K)/6)}.
$$

In particular, $d\ge 3/50$ implies $K>1/15$.

**Proof.** The dual vectors have norms $n_i/d$, and their absolute determinant is $1/d$. Normalize them to unit length. The convex hull of these vectors and the origin lies in the intersection of the unit ball with the cone of nonnegative functionals on $r_1,r_2,r_3$. Comparing volumes as in note 13 gives

$$
K\ge\frac{d^2}{2n_1n_2n_3}.
$$

Let $t_i=(\pi-\theta_i)/2$ and $T=\sum t_i=(\pi+K)/2$. From

$$
1\ge |r_j-r_k|^2\ge 2|r_j|\,|r_k|(1-\cos\theta_i)
$$

we obtain $2n_i\le\tan t_i$. Let $b=\max_i t_i$ and let $a,c$ be the other two numbers. We have $b\ge T/3$, so $a+c=T-b\le2T/3<\pi/2$. Then

$$
\tan a\tan c=\frac{\cos(a-c)-\cos(a+c)}{\cos(a-c)+\cos(a+c)}
\le\tan^2((T-b)/2).
$$

If $b>\pi/3$, the corresponding angle $\theta_i$ is less than $\pi/3$. Each of the two remaining angles exceeds $2\pi/3-1/15>\pi/2$ because the third angle is at most $\pi$. By the law of cosines all three lengths $|r_j|$ are then at most 1. Now $n_i$ is twice the area of a triangle with sides at most 1, so $2n_i\le\sqrt3=\tan(\pi/3)$. Thus with $b'=\min(b,\pi/3)$ we have in all cases

$$
8 n_1 n_2 n_3\le \tan b'\,\tan^2((T-b')/2).
$$

On $[T/3,\pi/3]$ the logarithmic derivative of the right-hand side with respect to $b'$ is $2/\sin(2b')-2/\sin(T-b')\le0$. Indeed, $2b'\ge T-b'$ and $2b'+T-b'=T+b'\le\pi$. Hence $8n_1n_2n_3\le\tan^3(T/3)$, yielding the first bound.

For $K\le1/15$ we have $\tan((\pi+K)/6)\le\tan(\pi/6+1/90)<3/5$. The last inequality follows by the addition formula from $1/\sqrt3<29/50$ and $\tan(1/90)<1/80$, for which it suffices to use $\sin x\le x$ and $\cos x\ge1-x^2/2$. If $d\ge3/50$, we would get $K>4(3/50)^2/(3/5)^3=1/15$, a contradiction.

### Application to the boundary

Suppose all vertices except one vertex $Z$ lie in a plane, and $Z$ has three neighbors $Z_1,Z_2,Z_3$. Then the limiting volume equals the volume of the tetrahedron $ZZ_1Z_2Z_3$. Indeed, choose the origin in that plane. Every face missing $Z$ contributes zero to the signed sum of volumes. In each face through $Z$ the remaining vertices are collinear because they belong to both the base plane and the face plane. In a fan triangulation from $Z$ their contributions telescope to a single triangle through $Z$ and its two neighbors on that face. Consistent orientations give the three lateral triangles of the tetrahedron. The base contributes zero. Taking the absolute value removes dependence on the choice of orientation.

When $\lambda=0$ all vertices except $A$ lie in $BCD$, and the neighbors of $A$ are $B,P,E$ with $P=W(u), E=W(v)$. Hence

$$
6V=\Delta(v-u),\qquad 0<u<v<1.
$$

From point $P$ the rays to its neighbors $A,R,T$ point in the same directions as the rays to $A,D,B$, respectively. Indeed, $R=W(r)$ with $r>u$, and $T$ belongs to the segment $W(u)B$ and differs from $P$. Use precisely the vectors $A-P,D-P,B-P$ in the lemma. The distances between their endpoints are at most 1, and

$$
d=\Delta(1-u)\ge\Delta(v-u)=6V\ge 3/50.
$$

Hence $K_P>1/15$. When $\mu=0$ all vertices except $B$ lie in $ACD$. The neighbors of $B$ are $A,Q,G$, where $Q=W(v),G=W(u)$. Again $6V=\Delta(v-u)$. From $Q$ the rays to $B,S,U$ point in the directions of the rays to $B,C,A$ because $s<v$ and $U$ lies on $W(v)A$ away from $Q$. For these rays $d=\Delta v\ge6V\ge3/50$, so $K_Q>1/15$.

In both cases the limiting fraction satisfies

$$
\mathcal C\le\frac{8\pi}{8\pi+1/15}<0{,}997356.
$$

The last rounding is valid even if we bound $\pi$ from above by $22/7$. Consequently, by the [strict example with fraction above 0.997954](17-curvature-peak.md), neither of these two parts of the boundary contains a limit point of a maximizing sequence. For $\alpha=1$ or $\beta=1$ this argument does not give the same conclusion.

### A necessary condition on the remaining boundary with coincident planes

Let $\beta=1$, so all vertices except $D$ lie in $ABC$. Set

$$
a_E=\frac{\lambda}{I+\lambda},\qquad
b_S=\frac{\mu g(h)}{1+\mu g(h)},\qquad
b_0=\frac{\mu g_0}{1+\mu g_0},\qquad Z=C+b_0(B-C).
$$

Then $E=C+a_E(A-C)$, $S=C+b_S(B-C)$ and the formula for volume in terms of the neighbors of $D$ gives $6V=\Delta a_E b_S$. Here $\lambda,\mu>0$, $t>0$ and $g$ is increasing. The points $P,R$ lie on $CA$, with $R$ closer to $A$. The point $T$ lies in $(P,Z]$. The rays to $A,R$ at vertex $P$ coincide, so $K_P=2\theta$ with $\theta=\angle CPZ$. Since the diameter is 1,

$$
\sin\theta = \frac{b_0|(A-C)\times(B-C)|}{|A-C|\,|P-Z|}
\ge b_0\Delta=\frac{6Vb_0}{a_E b_S}\ge\frac{3b_0}{50a_E b_S}.
$$

Furthermore, at $A$ the rays to $P,E$ both point toward $C$, and at $B$ the rays to $G,Q$ both point toward $C$. At $C$ the rays to $R,G,D$ point toward $A,B,D$. Thus

$$
K_A+K_B=2\pi+2\angle ACB,\qquad
K_C\le 2\pi-2\angle ACB,
$$

where the last step follows from the triangle inequality for angles between directions. The four extreme angular defects sum to less than $6\pi$. If $b_0/(a_E b_S)\ge1/3$, we get $K_P\ge2\sin\theta\ge1/25$ and

$$
\mathcal C\le\frac{6\pi}{6\pi+1/25}<0{,}997884.
$$

A certified fraction above this bound suffices to require, for a limit point of a maximizing sequence on $\beta=1$, that $b_0/(a_E b_S)<1/3$. Since $a_E\le1$ and $b_0/b_S\ge g_0/g(h)\ge g_0$, this implies $g_0=1-t+t\alpha<1/3$, that is, $\alpha<1/3$ and $t>2/3$. If $h=0$, then $b_0=b_S$, which also excludes this special position with indeterminate $T$. On $\alpha=1$ the symmetric conclusion holds after interchanging the members of the pairs $A,B$ and $C,D$.
