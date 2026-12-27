# 21. How to check a rational bound without trigonometry

**English** · [Русский](../21-curvature-decision.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [All strict shapes](15-curvature-domain.md) · [Problem export](../../experiments/evolution/decision.py)

**For any rational threshold $0<a/b<1$, the question of whether a strict model with $\mathcal C>a/b$ exists reduces to the feasibility of a finite system of polynomial equations and inequalities over the reals.** The number of additional operations for the comparison grows as $O(\log b)$. This bounds the length of the representation. Solving the system may take a very long time.

In particular, we can in principle enclose the supremum in an interval of any prescribed rational width, even if no strict model attains it. We also give a reduction to finitely many candidates in a two-dimensional projection. The projection itself has yet to be computed. This is an internal result in the setting of Notes 13–15.

## 1. Polynomial constraints on the shape

After choosing the labeling from [Note 15](15-curvature-domain.md), we may apply similarities and a reflection. Fix $A=(0,0,0)$, $B=(1,0,0)$, $C=(c_x,c_y,0)$, $D=(d_x,d_y,d_z)$ with $c_y,d_z>0$. Here $AB$ is the unit of length. We account for the diameter $L$ separately.

We use the nine plane parameters $k,\gamma,\delta,u,v,l,m,i,j$ from § 15.2. All are positive and $0<u<v<1$. Write $f(q)=\gamma(1-q)+\delta q$. The remaining strict constraints are

$$
u<l f(u),\qquad l f(v)<v,\qquad
k(1-v)<j f(v),\qquad j f(u)<k(1-u),
$$
$$
l(1-u)<iu,\qquad jv<m(1-v).
$$

Indeed, $l=r/f(r)$ and $j=k(1-s)/f(s)$. The first function increases strictly with $r$ and the second decreases strictly with $s$. Thus the first four constraints are equivalent to $u<r,s<v$, and the last two are equivalent to $q_0<u$, $q_1>v$. For each of the ten remaining vertices it suffices to impose nonnegative barycentric coordinates summing to 1 and the equations of its three planes. Section 15.2 establishes uniqueness of the intersection and strict embedding. Replacing all six inequalities by weak ones could introduce spurious limiting solutions.

Let $d=L^2$ be the maximum of the squares of the six distances in the tetrahedron. Six inequalities with at least one equality suffice. For every edge $XY$ require $2500|X-Y|^2\ge d$. For every face with cycle $P_i$ require

$$
2500\left\|\sum_i P_i\times P_{i+1}\right\|^2\ge d^2.
$$

The doubled vector area formula also works for a simple nonconvex polygon. Let $S$ be the sum of determinants over all fan triangles of the seven consistently oriented faces. Since $|S|=6V$, the volume condition is $2500 S^2\ge 9d^3$. This accounts for exactly the three thresholds normalized by diameter.

## 2. A polynomial representation of the fraction

Write $H=K_A+K_B+K_C+K_D$, $T=K_P+K_Q$ and $\mathcal C=H/(H+T)$. In this note the symbol $T$ denotes the sum of two defects. Elsewhere the same symbol labels a vertex. In the strict class, [Notes 05](05-four-vertices.md) and [06](06-evolution.md) imply that all six angular defects are positive, the angles between adjacent sides at these vertices are convex, $4\pi\le H<8\pi$ and $0<T<4\pi$.

Represent an angle by its cosine and sine. Multiplication of these pairs as complex numbers adds the angles. For two rays $r,s$ at a vertex with positive angular defect, take their positive lengths and put $b_0=|r||s|$. The pair for half the angle $\theta$ between the rays is

$$
\left(\sqrt{\frac{b_0+r\cdot s}{2b_0}},\
\sqrt{\frac{b_0-r\cdot s}{2b_0}}\right).
$$

Introduce the positive root $x=\sqrt{p/q}$ for $p,q>0$ by imposing $x>0$, $qx^2=p$. Each pair represents a nonzero rotation in a strict shape. Multiply the three pairs. Reversing the sign of the cosine gives the angle $K/2=\pi-\sum\theta_i/2\in(0,\pi)$. Then halve the angle three times, choosing both square roots positive at each step. This gives the pair for $K/16$. Summing within each group yields the angles $H/16<\pi/2$ and $T/16<\pi/4$.

Now $\mathcal C>a/b$ is equivalent to $(b-a)H>aT$. Choose $m$ with $2^m>b$. For each of the two angles $z$ construct the pair for $pz/2^m$, where $p=b-a$ or $p=a$. Read exactly $m$ bits of $p$ **from least to most significant**. Start with $y=0$. For each bit $\epsilon$ replace $y$ by $(y+\epsilon z)/2$. After $j$ steps we have $y=z(p\bmod 2^j)/2^j$. We may skip the operations preceding the first nonzero bit. Thereafter $0<y+\epsilon z<\pi$, which uniquely determines the half-angle branch. The final condition

$$
\cos\frac{aT}{16\cdot 2^m}-
\cos\frac{(b-a)H}{16\cdot 2^m}>0
$$

is equivalent to the desired one because cosine decreases strictly on $[0,\pi]$. It is expressed by polynomials. Equality and weak inequalities can be checked in the same way.

Quantifier elimination over real closed fields makes this question decidable. The strict comparison is convenient for binary search. A negative answer means that the supremum is at most the threshold. A positive answer means that it is strictly greater. The statement $\sup\mathcal C=a/b$ alone does not imply the existence of a shape attaining equality. For quantifier elimination algorithms see [S. Basu, Algorithms in Real Algebraic Geometry, § 2](https://www.math.purdue.edu/~sbasu/raag_survey2011_final-sep4-2014.pdf) and the [MIT lecture on cylindrical decomposition](https://ocw.mit.edu/courses/6-972-algebraic-techniques-and-semidefinite-optimization-spring-2006/resources/lecture_18/).

## 3. Reduction to the lower boundary in the plane

Consider the image $S_0$ of the admissible strict shapes in the coordinates

$$
x=\tan(H/32),\qquad y=\tan(T/32).
$$

By the identity $\tan(z/2)=\sin z/(1+\cos z)$, both coordinates can be obtained from the pairs constructed above by polynomial relations with positive denominators. Thus the Tarski–Seidenberg theorem implies that $S_0$ is semialgebraic. Its closure $S$ is compact and also semialgebraic. It lies in the rectangle $\sqrt2-1\le x\le1$, $0\le y\le\sqrt2-1$. To compute the closure one may require a point of $S_0$ in every open ball of radius $\varepsilon>0$ around the given point.

On the projection of $S$ onto the $x$-axis define $g(x)=\min\{y:(x,y)\in S\}$. The minimum exists by compactness of every nonempty fiber. Its graph is semialgebraic by quantifier elimination. The quantity we seek is

$$
\sup\mathcal C=\frac1{1+\min_x \arctan(g(x))/\arctan x}.
$$

The minimum indeed exists because the original ratio on $S$ is continuous and increases strictly with $y$. Attainment in the strict class is equivalent to at least one minimizing pair $(x,g(x))$ belonging to $S_0$.

A one-dimensional semialgebraic decomposition splits the graph of $g$ into finitely many points and smooth arcs. It suffices to reduce the description of the graph to finitely many polynomial sign conditions. At every point of the graph some nonzero polynomial must vanish, since otherwise the graph would contain an open disk. After factorization we separate out vertical lines and the zeros of the leading coefficients, discriminants and pairwise resultants of distinct irreducible factors, whether nonlinear in $y$ or linear in $y$. On the remaining intervals the simple roots form smooth branches, and the ordering of the roots and all signs along the branches remain constant. The decomposition can be made compatible with membership in $S_0$.

On a smooth arc put

$$
F=\frac{(1+x^2)g'}{1+g^2},\qquad J=F\arctan x-\arctan g .
$$

Then the derivative of the ratio has the same sign as $J$, and $J'=F'\arctan x$. Implicit differentiation shows that $F'$ is semialgebraic. Subdivide the arcs further until $F'$ has constant sign. If the sign is nonzero, $J$ is strictly monotone and there is at most one stationary candidate on the arc. If $F'=0$ on an arc, the ratio is monotone or constant. Any interior point represents a constant arc. Arc endpoints are accounted for by the fibers of the closed set, including at jumps of the lower boundary.

Thus an exact projection would leave a finite list of candidates, with at most one equation for a monotone function on each nonconstant piece. We have computed neither possible ties between different candidates nor the actual number of arcs for our class.

## 4. Practical verification

From the repository root, run

~~~powershell
python -B -m unittest experiments.evolution.test_decision
python -B -m experiments.evolution.decision 488/489 | Set-Content -Encoding ascii question.smt2
~~~

The test checks the entire geometric part on exact rational data from [Note 17](17-curvature-peak.md). On the same model the angle calculation distinguishes the thresholds $0{,}99795416695418234$ and $0{,}99795416695418237$. On another example the signs were also checked against interval bounds for the arctangent.

For the threshold $488/489$ we obtained 270 real variables including auxiliary ones, and 470 constraints. Z3 5.5.0 read the file. The default QF_NRA solver exhausted its 768 MiB memory limit in 29.406 s. The combination of simplify, tseitin-cnf and nlsat reached the time limit in 45.109 s. Both answers were unknown. They give no indication of which side of $488/489$ the supremum lies on. Reproducing the mathematical tests requires no solver.
