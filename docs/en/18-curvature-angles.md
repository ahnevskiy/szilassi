# 18. Which of the 42 face angles can degenerate?

**English** · [Русский](../18-curvature-angles.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.3](../research-map.html#8.3) · [Coordinates and notation](15-curvature-domain.md) · [Verification program](../../experiments/evolution/check_angles.py)

We consider limits of strict Szilassi realizations at diameter 1 with thresholds $\ell\ge 0{,}02$, $A_{\min}\ge 0{,}01$ and $V\ge 0{,}01$. An angle means the limit of the interior angle of the original simple boundary cycle. If two sides overlap in the limit, we obtain $0$ at a convex angle and $2\pi$ at a reflex angle. Opposite rays give $\pi$. These definitions remain meaningful even when the limiting faces overlap.

**Result.** Ten of the 42 angles never degenerate. The possible numbers of simultaneously degenerate angles are exactly 0, 3, 6, 9, 11, 12, 13 and 14. In the canonical labelling there are exactly 21 distinct patterns of degenerate angles with each limiting value specified. These include the empty pattern, which occurs even with unintended contacts. The number 21 here is unrelated to the count of side tables in note 05.

## 1. How to read the table

We use the variables of section 3 of note 15. Each letter in square brackets in the table denotes one of the following events in the limit.

| Letter | Condition | What happens |
|---|---|---|
| A | $\lambda=0$ | All vertices except $A$ lie in $BCD$ |
| B | $\mu=0$ | All vertices except $B$ lie in $ACD$ |
| C | $\alpha=1$ | All vertices except $C$ lie in $ABD$ |
| D | $\beta=1$ | All vertices except $D$ lie in $ABC$ |
| R | $t=1$ | Point $P$ lands on edge $CR$ |
| S | $t=0$ | Point $Q$ lands on edge $DS$ |
| T | $I=J$ | $h=0$, $t=1$, $I=L/\alpha$ |
| U | $M=L$ | $p=1$, $t=0$, $M=J/\beta$ |

Choose at most one letter from A, B, C, D. To this choice, possibly empty, add one of five options — nothing, R, RT, S or SU. With C, exclude R and RT. With D, exclude S and SU. **Every remaining combination is realizable.** Two other equalities, $I=L/\alpha$ and $M=J/\beta$, do not by themselves cause angles to degenerate.

When several letters appear in square brackets, any one suffices. For example, $2\pi$ [A,D,R] means that event A, D or R suffices. Outside the listed cases the two rays forming the angle remain noncollinear. A dash means the angle never degenerates, and a dot means that the face has no such vertex.

| Vertex | Face 0 | Face 1 | Face 2 | Face 3 | Face 4 | Face 5 | Face 6 |
|---|---|---|---|---|---|---|---|
| A 124 | · | — | $0$ [C,D] | · | — | · | · |
| B 145 | · | — | · | · | — | $0$ [C,D] | · |
| C 235 | · | · | $0$ [A] | — | · | $0$ [B] | · |
| D 256 | · | · | $0$ [A] | · | · | $0$ [B] | — |
| P 012 | — | $\pi$ [B] | $\pi$ [C], $0$ [D] | · | · | · | · |
| Q 045 | — | · | · | · | $\pi$ [A] | $0$ [C], $\pi$ [D] | · |
| R 023 | $\pi$ [R] | · | $2\pi$ [A,D,R] | $\pi$ [R] | · | · | · |
| S 056 | $\pi$ [S] | · | · | · | · | $2\pi$ [B,C,S] | $\pi$ [S] |
| T 016 | $\pi$ [T] | $2\pi$ [A,B,T] | · | · | · | · | $\pi$ [D,T] |
| U 034 | $\pi$ [U] | · | · | $\pi$ [C,U] | $2\pi$ [A,B,U] | · | · |
| E 246 | · | · | $\pi$ [C] | · | $\pi$ [B] | · | — |
| G 135 | · | $\pi$ [A] | · | — | · | $\pi$ [D] | · |
| X 136 | · | $0$ [A,B] | · | $2\pi$ [C] | · | · | $0$ [D] |
| Y 346 | · | · | · | $0$ [C] | $0$ [A,B] | · | $2\pi$ [D] |

For example, event D without R produces nine degenerate angles. At vertex $P$ the angle of face 2 tends to zero, and at vertex $Q$ the angle of face 5 tends to $\pi$. The reflex angles at $R$ on face 2 and $Y$ on face 6 tend to $2\pi$. If D occurs together with $M=J/\beta$, then $Y$ coincides with $S$, but this contact produces no additional degenerate angles.

| Number of degenerate angles | 0 | 3 | 6 | 9 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Number of distinct patterns | 1 | 2 | 2 | 4 | 4 | 2 | 4 | 2 |

## 2. Separating coincident planes from angle degeneracies

Consider a convergent subsequence in the compact variables of note 15. For each point other than the four extreme vertices, first take auxiliary homogeneous coordinates $(x:y:\psi:\phi)$, leaving the four extreme vertices themselves as the four coordinate points. Before division by their sum, the physical barycentric coordinates are

$$
(\lambda x:\mu y:(1-u)\psi:v\phi).
$$

The auxiliary and physical vertices are incident to the same prescribed faces. Extra incidences may arise in the limit. Since $\phi,\psi\ge e^2>0$ on $[0,1]$, diagonal multiplication cannot give a zero row at any non-extreme point. At each extreme vertex we first cancel the single factor as in note 14. By the constraints on $\alpha,\beta,\lambda,\mu$ in note 15 at most one factor can vanish at a time. Vanishing of $1-u$ is equivalent to $\alpha=1$, and vanishing of $v$ is equivalent to $\beta=1$.

Denote the four coordinates of an auxiliary point by $x,y,c',d'$ in the stated order. The equations of the seven planes in these coordinates remain pairwise distinct even in the limit. Their rows in order from 0 to 6 form the matrix

$$
\begin{pmatrix}
1&1&t-1&-t\\
0&0&-\alpha&1\\
0&1&0&0\\
-L&-M&0&1\\
0&0&1&-\beta\\
1&0&0&0\\
-I&-J&1&0
\end{pmatrix}.
$$

Here $\alpha\beta<1$, $I\ge L/\alpha$, $M\ge J/\beta$ and $L,J>0$. Proportionality of rows 0 and 3 would require $t=1$ and $M=L=1$, whereas $M=L$ implies $t=0$. Similarly 0 and 6 are distinct. All other pairs are plainly distinct. Neighboring vertices in this auxiliary tetrahedron are distinct because the length threshold separates their physical images. Even if the exceptional extreme point is retained separately, it cannot coincide with an auxiliary non-extreme point since the latter has positive $c',d'$.

At a vertex incident to three planes there are two cases. At rank 3 their unique common intersection is the vertex. Then no two of the three rays are collinear, since their common line would lie in all three planes. At rank 2 the planes have a common line. All three edges then lie on it. For each case the table gives the absolute value of one minor of three rows and three columns, indicating which column was deleted.

| Vertices | Deleted column | Absolute value of minor |
|---|---|---|
| A, B | $x$, $y$ respectively | $1-\alpha\beta$ |
| C, P | $c'$ | $1$ |
| D, Q | $d'$ | $1$ |
| E, G | $x$, $y$ respectively | $\beta$, $\alpha$ respectively |
| R | $d'$ | $L(1-t)$ |
| S | $c'$ | $Jt$ |
| T | $c'$ | $I-J$ |
| U | $d'$ | $M-L$ |
| X, Y | $c'$, $d'$ respectively | $MI-LJ$ |

In the last expressions $MI-LJ\ge LJ(1/(\alpha\beta)-1)>0$. Vanishing minors in the four remaining cases do imply rank 2, as the following explicit positions of the points also show.

* Under R we have $t=1$, $L=1$ and $M>1$. Planes 0, 2 and 3 intersect along $y=0$, $x=d'$. Along this line the points occur in the order $C,P,R,U$. Indeed, the coordinates $c',d'$ of $P,R,U$ correspond to $z=0,p,1$, the ratio $d'/c'$ increases strictly, and at $C$ it is zero. Here $0<p<1$. At vertex $R$ the angles of faces 0 and 3 are straight, and on face 2 the rays point in the same direction.
* Under S the symmetric order is $D,Q,S,T$. At vertex $S$ the angles of faces 0 and 6 are straight, and on face 5 the rays point in the same direction.
* Under T we have $I=J$, $t=1$ and $h=0$. Planes 0, 1 and 6 intersect along $x+y=d'=\alpha c'$. The auxiliary point $X$ coincides with $P$ and $T$ lies strictly between $P$ and $S$. Thus faces 0 and 6 give $\pi$, and on face 1 the rays point in the same direction.
* Under U we have $M=L$, $t=0$ and $p=1$. Planes 0, 3 and 4 intersect along $x+y=c'=\beta d'$. The auxiliary point $Y$ coincides with $Q$ and $U$ lies strictly between $R$ and $Q$. Faces 0 and 3 give $\pi$, and on face 4 the rays point in the same direction.

Eight angles remain reflex along the entire path, namely $R2,E2,S5,G5,X3,Y6,T1,U4$, where the final digit denotes the face. The turns in the reference realization and the connectedness of the open domain determine them. Hence in the four cases above, rays pointing in the same direction give the limit $2\pi$.

## 3. What central projection adds

If all diagonal factors are positive, the transformation preserves collinearity and order on segments. When one factor vanishes, denote the corresponding extreme vertex by $Z$. For all other points the transformation is equivalent to central projection from $Z$ onto the opposite face of the tetrahedron followed by a nondegenerate diagonal transformation on that face.

Consider three consecutive vertices of a boundary cycle excluding $Z$. If they were already collinear, they remain collinear in the same order, possibly with coincidences of the endpoints. The length threshold prevents adjacent vertices from coinciding. If the three formed a triangle, its image is a segment if and only if its plane contains $Z$. Indeed, deleting the column for the coordinate of $Z$ gives exactly the minor of the three-point matrix proportional to the value of the plane equation at $Z$.

In the auxiliary configuration $Z$ lies on exactly its three prescribed faces. This follows from the matrix above. An extra incidence of $C$ with plane 0 would require $t=1$, which is impossible under $\alpha=1$. For $D$, similarly, $t=0$ is forbidden under $\beta=1$. If the triple includes $Z$ as a neighbor of the middle vertex, one ray points out of the base plane and the other lies in the base. At vertex $Z$ itself the three rays are linearly independent because the tetrahedron formed by $Z$ and its neighbors has volume $V>0$ by section 6 of note 15.

Consequently, on each of the three faces through $Z$ exactly three angles degenerate, those whose consecutive triple excludes $Z$. To distinguish $\pi$ from rays pointing in the same direction, it suffices to project the reference realization once. Indeed, in any strict realization two adjacent projections in the chain of five points cannot coincide. Otherwise the line of that edge would contain $Z$, so the second face along the edge would have an extra incidence with $Z$. Connectedness of the strict parameter domain preserves the direction of each step relative to the line joining the projections of the two neighbors of $Z$. The line itself is well-defined by independence of the outgoing edges at $Z$. In the limit the lower length bound preserves the order of consecutive points, and positivity of the volume keeps the projections of the two neighbors of $Z$ distinct.

In the table below remove vertex $Z$ from the cycle. Assign coordinates 0 and 1 to the first and last points on the line of projections. For the reference realization, the three intermediate coordinates are obtained by deleting the corresponding barycentric column and dividing by the sum of the remaining coordinates. Symmetry groups rows with identical numerical values.

| Vertex $Z$ and face | Chain | Symmetric pair | Chain | Intermediate coordinates |
|---|---|---|---|---|
| A1 | BGXTP | B4 | AEYUQ | $4/5,15/16,3/8$ |
| A2 | PRCDE | B5 | QSDCG | $1/2,-1/2,3/2$ |
| A4 | EYUQB | B1 | GXTPA | $11/26,1/4,2/3$ |
| C2 | DEAPR | D5 | CGBQS | $5/16,5/4,10/9$ |
| C3 | RUYXG | D6 | STXYE | $8/33,88/93,8/63$ |
| C5 | GBQSD | D2 | EAPRC | $-1,-5/11,-3/5$ |

For example, in the first row, under projection from $A$ the chain BGXTP moves forward to $X$, back to $T$ and then forward again. We obtain $G1\to\pi$, $X1\to0$ and $T1\to2\pi$. Combining this table with the results of section 2 gives all 42 entries of section 1.

## 4. Why the cases are exhaustive and all attainable

Account separately for the presence or absence of the equalities $b_I=I-L/\alpha=0$ and $b_M=M-J/\beta=0$. If $t=0$ and $b_M=0$, then $J=1$ and $Mg_1=1$. When $M>L$, the formula for $U$ would give $x_U=0$, hence $U=Q$, contradicting the edge length bound. Therefore $M=L$ and event U occurs. Conversely, event U requires $t=0$ and $b_M=0$. Symmetrically, T is equivalent to the pair $t=1$, $b_I=0$. By sections 2 and 3 no other equalities add degenerate angles.

Thus there are 5 projection options including no projection, three options for $t$ and four for the pair of equalities $b_I=0,b_M=0$. Two pairs of choices from the first two groups are forbidden. This gives $(5\cdot3-2)\cdot4=52$ combinations, including one with no equalities. Merging identical angle patterns leaves 21 cases.

We give a single construction realizing all combinations. Take the regular tetrahedron and base parameters of section 5 of note 15. Keep unspecified parameters fixed. Let $\tau\downarrow0$.

1. Under event A or B set $\lambda=\tau$ or $\mu=\tau$, respectively. Under C or D set $\alpha=1-\tau$ or $\beta=1-\tau$, respectively. Denote the limits of $\alpha,\beta$ by $\alpha_0,\beta_0$.
2. Under R set $t=1-\tau^2$, and under S set $t=\tau^2$. If neither event occurs, retain $t=1/2$.
3. For each required equality $b_I=0$ or $b_M=0$, set the corresponding parameter to $\tau$, except in the two cases below.
4. Under U take $p=1-\tau$ and $b_M=\tau(1-\alpha_0\beta_0)/\beta_0^2$. Under T take $h=\tau$ and $b_I=\tau(1-\alpha_0\beta_0)/\alpha_0^2$.

To check step 4 under U, expand $1/g_1-L$. The derivative of $\phi/g$ with respect to $z$ at 1 for $t=0$ is $(1-\alpha_0\beta_0)/\beta_0^2$. Since $J/\beta-1/g_1=O(\tau^2)$, both $1/g_1-L$ and $M-1/g_1$ have the same nonzero linear term in $\tau$. Hence

$$
\frac{y_U}{g_1}=\frac{1/g_1-L}{M-L}\longrightarrow\frac12.
$$

Under T, symmetrically, $x_T/g_0\to1/2$. This division of the segment refers to the auxiliary coordinates. The physical length ratio may differ.

On every path, for small $\tau>0$ the parameters lie in the strict domain of note 15. For the 52 limits a rational check gives the following minima of squared normalized length, area and volume over all these examples

$$
\min\ell^2=1/1089,\qquad \min A_{\min}^2=6889/8167500,\qquad \min V^2=1/1800.
$$

All three thresholds have strictly positive slack. Thus by continuity each path satisfies the metric constraints for every sufficiently small positive $\tau$. This conclusion requires no finite grid.

From the repository root run `python -B -m experiments.evolution.check_angles`. The program checks the minors and projections, the 52 limiting configurations, all 42 angles in each, and two strict rational approximations along every path. The exhaustive classification rests on the proof above and the finite enumeration used in note 15.

## 5. Consequence for the search for a maximum

Here we consider only patterns of degenerate angles. A [separate table](22-curvature-contacts.md) accounts for face contacts and coincident vertices.

From a sequence along which the fraction $\mathcal C$ tends to its supremum, choose a convergent subsequence. [Section 6 of note 15](15-curvature-domain.md) excludes A and B under our thresholds. It also excludes D together with T and, symmetrically, C together with U. At this stage, nine of the 21 patterns remain — the empty pattern, R, RT, S, SU, C, CS, D and DR. The number of degenerate angles must belong to $\{0,3,6,9,11\}$. This is a necessary condition. It does not show that each of the nine patterns is attainable in a maximizing sequence. The [verified local limiting shape](17-curvature-peak.md) realizes pattern D.

[Note 23](23-curvature-exclusion.md) further excludes CS and DR. At most seven patterns remain for a limit point of a maximizing sequence — the empty pattern, R, RT, S, SU, C and D. Accordingly, the number of degenerate angles belongs to $\{0,3,6,9\}$.
