# 42. A triangle and two free vertices

**English** · [Русский](../42-energy-limits.md) · [All notes](../../README.md)

28 December 2026 · [Step 07.5](../research-map.html#7.5) · [Interactive model](../../experiments/energy7/view.html) · [Replay](../../experiments/energy7/verify_all.py)

Related notes · [41](41-energy-infimum.md) · [43](43-energy-symmetry.md) · [45](45-energy-paths.md) · [46](46-energy-experiment.md)

Internal checks only. External mathematical review is pending. All paths below are relative to [experiments/energy7](../../experiments/energy7/).

**At unit diameter the limiting distance matrices form a closed two-dimensional family.**

Normalize the diameter to one. Retain the gluing and all 14 labels, including any that coincide in the limit. A minimizing sequence is any sequence of strict Szilassi realizations with $\mathcal E\to48\pi^2/7$. The energy need not decrease at each step.

**Result.** Up to rigid motions and admissible relabellings, ten vertices tend to one point $J$. The two other extreme vertices tend to $C_*,D_*$ with $|JC_*|=|JD_*|=1$ and angle at $J$ equal to $\pi/7$. The last two labels $G,E$ may occupy arbitrary positions on the segments $JC_*,JD_*$. Both fractions are independent. Up to side exchange, the limits are parametrized by the triangle $0\le\lambda\le\mu\le1$. Half-turn symmetry of the directions leaves the diagonal $\lambda=\mu$.

## 1. Limiting directions

From the lower bound in Note 41, in units of $2\pi$, we get

$$
 A,B,X,Y\to3/7,\quad C,D\to4/7,\quad R,S,T,U\to2/7,
 \qquad P,Q,E,G,\alpha,\beta,e,f\to0 .
$$

Retain $\theta_{ij}$, the azimuths $\phi_i$ and the radii $\rho_i$ of that note. Its §2 gives

$$
\theta_{13},\theta_{46}\to-2/7,\quad \theta_{16},\theta_{43}\to2/7,\quad
\theta_{24}\to4/7,\quad \theta_{15}\to-4/7,\quad
\theta_{14},\theta_{36}\to1\pmod2 .
$$

Also $\theta_{25}=t_{125}-P+\theta_{15}\to0$ modulo 2 since $t_{125}=C-\alpha-G$. With $\phi_1=0$ we have $\phi_4\to1$ and $\phi_6-\phi_3\to1$. Azimuths are in units of $\pi$. Put

$$
x=-\phi_3-a,\quad y=\phi_6-T,\quad z=2+\phi_3-\phi_4-U,\quad
t=\phi_4-\phi_6-b.
$$

The sums $x+y,z+t,x+z$ tend to $3/7$. On any convergent subsequence $x,t$ have equal limits, and so do $y,z$. The four identities in §4 of the lower bound calculation give, with $S(v)=\sin(\pi v)$,

$$
\frac{\rho_3}{\rho_6}=\frac{S(a)S(y)}{S(T)S(x)}
=\frac{S(U)S(t)}{S(b)S(z)} .
$$

Cross multiply before taking limits. The squared sines of the limits of $x$ and $y$ are equal. All four limits belong to $[0,3/7]$, so each equals $3/14$. Thus $\phi_3\to-1/2,\ \phi_6\to1/2$, $\rho_3/\rho_6\to1$ and $\rho_1\rho_3,\rho_4\rho_3\to\tan(2\pi/7)$.

Since $\theta_{14}\to1$ modulo 2, eventually $\rho_1\rho_4\ge1$. Hence $\rho_3$ is bounded above. By $\rho_2\rho_3\ge S(R)$, the product $\rho_1\rho_2$ stays away from zero. As $P\to0$, the identity $S(\phi_2-P)=S(P)/(\rho_1\rho_2)$ gives $\phi_2\to0$ or $1$ for $\phi_2\in(0,1)$. The latter is impossible since $\phi_2-\phi_3\in(0,1)$ by the sign of 023 and $\phi_3\to-1/2$. Thus $\rho_2\rho_3=S(R)/S(\phi_2-\phi_3-R)\to\tan(2\pi/7)$. Likewise $\phi_5-\phi_4\to0$ and $\rho_5\rho_6\to\tan(2\pi/7)$. Finally $\rho_2\rho_4=S(\theta_{24})/S(\phi_4-\phi_2-\theta_{24})\to1$. We obtain

$$
\rho_1,\rho_2,\rho_4,\rho_5\to1,\qquad \rho_3,\rho_6\to\tan(2\pi/7).
$$

Write $q=\cos(3\pi/7)$ and $d=\sin(3\pi/7)$. Align $n_0=(0,0,1)$ and choose the axes with the prescribed orientation. These limits uniquely determine the consistently oriented unit normals,

$$
 n_1^*=n_2^*=(1,0,0),\quad n_4^*=n_5^*=(-1,0,0),\quad
 n_3^*=(0,-d,-q),\quad n_6^*=(0,d,-q).
$$

## 2. Directions from nearly parallel pairs

Use spatial coordinates $(X_c,Y_c,Z_c)$. The following formula resolves the ambiguity when limiting normals are opposite. For $i=1,2$ and $j=4,5$ suppose $\theta_{ij}\to\eta$ modulo 2. Then

$$
 \frac{n_i\times n_j}{|n_i\times n_j|}
 \longrightarrow(0,-\cos(\pi\eta),\sin(\pi\eta)).
$$

Indeed, put $D=|1+\overline z_i z_j|\to0$ and $M=(1+\rho_i^2)(1+\rho_j^2)\to4$. We have $|n_i+n_j|=2D/\sqrt M$ and $|n_i\times n_j|/D\to1$. The vertical component of the cross product equals $4D\sin(\pi\theta_{ij})/M$. The sum of the vertical components of the normals is $2(1-\rho_i^2\rho_j^2)/M=2(2D\cos(\pi\theta_{ij})-D^2)/M$. Now use $n_i\times n_j=n_i\times(n_i+n_j)$.

Here and below take unit edge directions before any collapse. In the orientation with $t_{012}>0$, the signs $t_{142}>0$ and $n_2\cdot(B-A)>0$ show that $AB$ points along $n_1\times n_4$. Similarly $t_{253}>0$ and $n_3\cdot(D-C)>0$ fix the sign of $CD$. Edges $AE,BG$ have negative vertical components since $A,B$ lie above face 0 and $E,G$ below it by the signs in Note 15. This gives

$$
 AB:(0,1,0),\qquad CD:(0,-1,0),\qquad
 AE:(0,-q,-d),\qquad BG:(0,q,-d).
$$

## 3. Collapse of ten labels

Place vertex $X=136$ at the origin $J$. On any convergent subsequence all 14 limiting points lie in $X_c=0$. Indeed each belongs to one of faces 1,2,4,5, whose planes become parallel and meet pairwise at bounded points. Faces 3 and 6 pass through $J$ and cut the limiting plane in the lines

$$
 L_3:\ Y_c=-qZ_c/d,\qquad L_6:\ Y_c=qZ_c/d .
$$

In particular $Y=346$ also tends to $J$. Directions $AE,BG$ and incidences $E\in F_6,\ G\in F_3$ imply $A_*\in L_6,\ B_*\in L_3$. Their heights agree at $z_A$, and $Y_c(B_*)\ge Y_c(A_*)$ by the direction of $AB$. Hence $-qz_A/d\ge qz_A/d$, or $z_A\le0$. Before taking limits the height of face 0 lies between those of $X$ and $A$, so $z_A=0$ and face 0 has limiting height zero as well.

By the direction of $CD$ the points $C_*\in L_3,\ D_*\in L_6$ have equal height $z_C\le0$. Equality is impossible because the whole polyhedron lies inside the tetrahedron $ABCD$ and its diameter is 1. Thus the limiting convex hull is the triangle $JC_*D_*$. Only $J$ has height zero. Hence $A,B$, all six labels of face 0 and $X,Y$ tend to $J$. From $2q<1$ and the diameter we obtain

$$
 C_*=(0,q,-d),\qquad D_*=(0,-q,-d).
$$

The last two labels lie on $L_3,L_6$ within this triangle, i.e. $G_*=\lambda C_*,\ E_*=\mu D_*$ with $0\le\lambda,\mu\le1$. This holds for every convergent subsequence. In particular any positive lower bound on the length $AB$, the area of face 0 or the volume after diameter normalization separates the infimum from $48\pi^2/7$ whenever the restricted class is nonempty.

## 4. Independence of the two fractions

Choose any $h_1,h_2>0$, put $w=\min(h_1,h_2)$, take $s>0$ sufficiently small and set $c=\tan(3\pi/7)$. In the notation of Note 15 choose

$$
 u=h_1s,\quad v=1-h_2s,\quad k=1,\quad \gamma=\delta=\frac1{ws^2},\qquad
 \ell=j=ws^2/2,\quad m=i=\ell+s .
$$

For barycentric coordinates with last two components $c_b,d_b$ set

$$
 a+b=Z_c,\quad b-a=X_c/s^2+cY_c/s,\qquad
 d_b-c_b=X_c/s .
$$

Then $q_0=ws/[2(1+ws)]<u<1/2<v<q_1=1-q_0$ and $r_{15}=s_{15}=1/2$. Every model is strict. Before positive normalization its consistent normals are

$$
\begin{aligned}
N_0&=(0,0,1),\\
N_1&=(1,0,-s(1-2h_1s)),& N_4&=(-1,0,-s(1-2h_2s)),\\
N_2&=(1,cs,s^2),& N_5&=(-1,-cs,s^2),\\
N_3&=(0,-c,-1-s-ws^2),& N_6&=(0,c,-1-s-ws^2).
\end{aligned}
$$

In stereographic coordinates pairs 24 and 15 give $1+\bar z_i z_j=s(-1\pm \mathrm i c)+O(s^2)$ respectively. For 14 this is $-2s+O(s^2)$ and for 25 a positive real number. For 36 the value is negative. Direct limits suffice for the other pairs. The oriented area formulas give exactly the vector in §1, so energy tends to the global lower bound. Finally $Z_c(G)=u/(u+m)$ and $Z_c(E)=(1-v)/(1-v+i)$. In these coordinates $A,B$ have height 1 and $C,D$ height 0. Hence

$$
 \lambda=\frac{1}{1+h_1},\qquad \mu=\frac{1}{1+h_2}.
$$

Every interior pair occurs. The boundary values 0 and 1 follow by a diagonal choice of interior pairs with sufficiently small $s$ for each.

## 5. Metric and relabellings

The half-turn of the labelling exchanges $\lambda,\mu$. Sort each pair and put $\Delta=\max(|\lambda-\lambda'|,|\mu-\mu'|)$. The maximum error of the normalized pairwise distances after optimal relabelling satisfies

$$
 \Delta\le d_\infty\le 2\Delta .
$$

The lower bound holds even for arbitrary permutations of the labels. At least one of the ten labels at $J$ maps to a label at $J$. Sorted distances from this label, including itself, are ten zeros, the two ordered fractions and two ones. The maximum error of any bijection bounds the differences of corresponding order statistics. The identity after sorting and the triangle inequality give the upper bound. The closed triangle thus parametrizes the family bijectively and continuously in both directions. On the diagonal the exact distance equals $\Delta$, as in Note 45.

For a half-turn of the directions, equality of fractions follows from Note 45. For a spatial half-turn it follows directly by symmetry. Equal limiting fractions do not imply symmetry of the strict terms. These distance matrix limits are degenerate and do not predict the limit of any particular tilt algorithm.

## 6. Forgetting the labels

In the Hausdorff metric the surfaces always converge to the entire closed triangle $JC_*D_*$. Convergence of the convex hulls gives the outer inclusion with vanishing error. For the reverse inclusion consider the boundary cycles of faces 2 and 5. Their limiting polygonal chains are respectively

$$
 J,J,J,E_*,D_*,C_*,J \quad;\quad J,J,J,G_*,C_*,D_*,J .
$$

Each traverses the boundary of the triangle once. Eventually the orthogonal projection of each face onto the plane of the triangle is nonsingular because the normals tend to $\pm(1,0,0)$. At every interior point the winding number of each sufficiently close projected contour is preserved and equals $\pm1$. The point therefore lies in the projection of the face. Its preimage tends to the same point. Compactness and density of the interior give the reverse inclusion with vanishing error. By continuity of the vector area formula, faces 2 and 5 each have limiting area $qd=\sin(\pi/7)/2$, and the other five have zero limiting area. Thus

$$
\frac{\operatorname{area}}{\operatorname{diam}^2}\to\sin(\pi/7),\qquad
\frac{\operatorname{vol}}{\operatorname{diam}^3}\to0 .
$$

One limiting set is consistent with a two-dimensional family of labelled distance matrices. Summing face areas counts the limiting triangle twice.

## 7. Strictly decreasing paths and examples

For fixed $h_1,h_2>0$ the family in §4 has strictly decreasing energy as $s$ decreases sufficiently close to zero. To verify this, express the areas through $\theta_{ij}$ modulo 2. In the limit the surface triples stay away from the branch cut. For pairs 14,25,36 use constant lifts of the arguments. For 24 and 15 factor out $s>0$. The remaining arguments are regular. Thus the first-order energy coefficient depends on $h_1,h_2$ only via the second-order coefficients for 24 and 15. It is affine in $h_1,h_2$ and symmetric under their interchange. The parameter $w$ enters $N_3,N_6$ only at order $s^2$ and has no effect on this derivative.

It suffices to compute the derivative at $h_1=h_2=h$. In the formulas of Note 45, §§3–4, replace $z$ by $c/(1+s+ws^2)$ and $\rho_1$ by $\sqrt{1+s^2(1-2hs)^2}+s(1-2hs)$. Now $\tau'=d(1+q)$, $p_0'=c$, $r'-\tau'=c$ and $b_0'-\tau'=-c-2d$. For auxiliary area 024,

$$
1-\rho_1\rho_2 e^{-\mathrm i\phi}
=s(-1+\mathrm i c)+s^2\bigl((1+c^2)/2+2h+\mathrm i c\bigr)+O(s^3),
\qquad j_0'=-c(1+2q^2+4hq^2).
$$

Thus $g'=4(1+h)dq$. Returning to two parameters gives

$$
 \frac{\partial\mathcal E}{\partial s}(0+,h_1,h_2)
 =\frac{16\pi}{7}\left[6\left(1+\frac{h_1+h_2}{2}\right)dq+c-d\right]>0.
$$

Every interior point of the parameter triangle therefore arises along a strictly decreasing path. Any two such paths admit a common energy scale $\mathcal E_*+\epsilon$ on a final segment. This makes no claim about a particular algorithm.

The script asym.py rebuilds all 48 models for $h_1,h_2\in\{1/4,1,3,9\}$ and $1/s\in\{100,10^4,10^6\}$ from seven equations with the rational approximation of $c$ in paths.py. After strict geometry checks, it computes energy intervals directly from 42 angles. For $(h_1,h_2)=(1/4,9)$ and $s=10^{-6}$ these give $67{,}67736435868\le\mathcal E\le67{,}67736435869$. The two side fractions are approximately $0{,}799999$ and $0{,}099999$. Their limits are $0{,}8$ and $0{,}1$ respectively.

## Exact metric on the family of limits

The parameters above give the distances from $J$ to $G,E$ in diameter units. For two limiting matrices sort the parameters by side, $0\le\lambda\le\mu\le1,\quad 0\le\lambda'\le\mu'\le1$. The relabelling $\tau$ allows this exchange. Set

$$
 \theta=\pi/7,\quad C_0=\cos\theta,\quad
 F(\lambda,\mu)=\sqrt{\lambda^2+\mu^2-2C_0\lambda\mu},\qquad
 \Delta=\max(|\lambda-\lambda'|,|\mu-\mu'|).
$$

Then the minimum, over all gluing automorphisms, of the maximum error in normalized pairwise distances is

$$
 \boxed{d_\infty=\max\bigl\{\Delta,
     |F(\lambda,\mu)-F(\lambda',\mu')|\bigr\}} .
$$

Indeed $F$ is the distance $GE$. Under the identity every other distance has at most one moving endpoint, so it changes by at most $\Delta$. The distances from $J$ to the moving labels attain the error $\Delta$.

Conversely let $L=\{C,D\}$ and $M=\{C,D,G,E\}$. If $\sigma(L)\not\subseteq M$ or $L\not\subseteq\sigma(M)$, one of the extreme labels $C,D$ is matched to a label at $J$ in one direction or the other. At least six of the ten labels at $J$ are matched to labels at $J$. Pairing with any of them gives error 1. For the remaining case check all permutations of the seven faces with three finite tests

~~~
V = {124,145,235,256,012,045,023,056,034,016,135,246,136,346}
L = {235,256}
M = {235,256,135,246}
sigma(V) == V and sigma(L) <= M and L <= sigma(M)
~~~

Sort the entries of each image triple. Of 5,040 permutations, 42 pass the first test. Only the identity and $\tau=(14)(25)(36)$ pass all three, as verified in sym/symmetry.py. Both preserve the unordered pair $GE$, and matching two numbers in sorted order minimizes the maximum error. No distinctness of the four points $C,D,G,E$ is needed. The comparison allows gluing automorphisms. This proof gives no assertion about $F$ under arbitrary permutations of all 14 labels.

### Best universal constant

For ordered parameters,

$$
 \Delta\le d_\infty\le(1+\cos(\pi/7))\Delta.
$$

For $0\le\lambda\le C_0\mu$ we have $\|\nabla F\|_1=(1+C_0)(\mu-\lambda)/F\le1+C_0$. For $C_0\mu\le\lambda\le\mu$ we have $\|\nabla F\|_1=(1-C_0)(\lambda+\mu)/F\le2\sin(\theta/2)<1$. The second inequality follows from $2F^2=(1-C_0)(\lambda+\mu)^2+(1+C_0)(\mu-\lambda)^2$. Integrate along a segment and use continuity at the origin. The constant is sharp. For the pairs $(0,m)$ and $(h,m-h)$ with fixed $0<m\le1$ and $h\downarrow0$ the ratio $d_\infty/\Delta$ tends to $1+C_0$ by the right derivative of $F$. On the diagonal $F(\lambda,\lambda)=2\sin(\pi/14)\lambda$, hence $d_\infty=\Delta$.
