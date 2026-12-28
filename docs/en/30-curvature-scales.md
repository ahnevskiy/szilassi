# 30. Existence of a leading coefficient as thresholds tend to zero

**English** · [Русский](../30-curvature-scales.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.4](../research-map.html#8.4) · [Polynomial representation](21-curvature-decision.md) · [Orders](26-curvature-orders.md) · [Joint limit](32-curvature-transition.md)

Consider strict Szilassi polyhedra of diameter one. Write $e,a,w$ for lower bounds on the shortest edge, the smallest face area and volume. Let $\mathcal C$ be the share of positive angular defect carried by the four extreme vertices. Put

$$
G=1-\sup\mathcal C,\qquad \tau=\min\{w^2,e\max(a,w)\}.
$$

**In particular, the limit of $G(0.02,0.01,w)/w^2$ exists as $w\downarrow0$.** It is finite and positive. [Note 32](32-curvature-transition.md) bounds it by explicit geometric arguments. Here we prove existence independently of the shape of the optimizer. [Note 35](35-curvature-flat.md) subsequently determines this coefficient. The proof uses the internally checked classification from Notes 05, 13 and 15 and the polynomial representation of Note 21. It awaits external review.

## 1. Statement

Let $p$ be any nonempty list of thresholds that tend to zero through **positive** values. The remaining thresholds are held exactly fixed. We assume $\tau\to0$, eventual feasibility and the uniform comparison

$$
0<c_1\le G/\tau\le c_2<\infty. \tag{1}
$$

The constants must work for all sufficiently small $p$, independently of the ratios of its components. These hypotheses hold in each of the following settings.

| Variable thresholds $p$ | Fixed thresholds | Reason |
|---|---|---|
| $e,a,w$ | None | Note 26, § 1 |
| $e,w$ | $a=0$ or $0.01$ | Note 14, § 4 |
| $w$ | $e=0.02$, $a=0$ or $0.01$ | Note 14, §§ 1–2 |
| $e$ | $w=0.01$, $a=0$ or $0.01$ | Note 14, §§ 1 and 3 |

Under (1), a finite list $\mathcal D$ of nonzero integer vectors suffices to determine the leading coefficient. Use the bounded ratios

$$
R_d(p)=\frac{p^d}{1+p^d},\qquad p^d=\prod_i p_i^{d_i},\qquad
R(p)=(R_d(p))_{d\in\mathcal D}.
$$

Negative exponents are allowed. If $R(p)$ has a limit $r$ as $p\to0$ along a sequence, then

$$
G(p)/\tau(p)\longrightarrow \Gamma(r). \tag{2}
$$

The function $\Gamma$ is continuous on the compact set of possible $r$. Every such $r$ occurs on a path $p_i=c_i t^{b_i}$ with $c_i,b_i>0$ and $t\downarrow0$. The exponents for this representative can be chosen rational.

For power laws with arbitrary positive real exponents and fixed multipliers, the coefficient is constant on the relative interior of each cone cut out by the finitely many rational hyperplanes $d\cdot b=0$. On a full-dimensional cone it is also independent of the multipliers. The same limits hold if any of the **variable** thresholds are multiplied by $1+o(1)$. For one variable there is just one possible $r$.

This is an existence theorem and a finite reduction. We need not compute the whole list $\mathcal D$ to prove existence. For simultaneous removal of all three thresholds, Note 32 gives a more explicit formula.

## 2. A bounded projection of admissible strict models

Write $H$ for the sum of the four extreme defects and $K$ for the two other positive defects together. By [Note 21](21-curvature-decision.md),

$$
4\pi\le H<8\pi,\qquad 0<K<4\pi,\qquad
x=\tan(H/32),\qquad y=\tan(K/32)
$$

have the following property. The pair $(x,y)$ for a feasible strict model, with the thresholds as additional variables, can be described using polynomial equations and inequalities with auxiliary variables. Indeed, the half-angle construction there is unchanged. For diameter $L$, impose the lower bounds $e^2L^2$, $4a^2L^4$ and $36w^2L^6$ on squared lengths, squared doubled area vectors and squared sixfold volume. The function $\tau$ is also semialgebraic.

Use the coordinates

$$
x\in[\sqrt2-1,1],\qquad q=\frac{y}{\tau+y}\in(0,1).
$$

Let $S(p)$ be the set of attainable $(x,q)$. We always use the strict shape constraints, including in projections involving a neighborhood. If $p$ changes to $\tilde p$ with every ratio $\tilde p_i/p_i$ in $[1/b,b]$, $b>1$, the scale factor $k=\tau(\tilde p)/\tau(p)$ lies in $[1/b^2,b^2]$. This follows by taking products and then minima and maxima, with fixed components unchanged. For the same model the new coordinates are $x$ and

$$
\tilde q=\frac q{k+(1-k)q},\qquad |\tilde q-q|\le b^2-1. \tag{3}
$$

This bound is uniform even near $q=1$. If $\tilde p_i\le p_i$ for all $i$, the model remains feasible.

For a proposed point $z=(x,q)$ and radius $\delta>0$, ask whether $S(p)$ meets the open ball of radius $\delta$ centered at $z$. By quantifier elimination as in Note 21 this condition is a Boolean combination of signs of finitely many polynomials in $p,z,\delta$. In each such polynomial group the powers of $p$ as

$$
\sum_\nu P_\nu(z,\delta)\,p^\nu .
$$

Take $\mathcal D$ to contain all nonzero differences of two exponent vectors in the same polynomial. We may include the coordinate vectors as well. This choice is independent of the center and radius.

## 3. Matching ratios and possible cancellations

Suppose $p^{(n)}\to0$ and $R(p^{(n)})\to r$. To find a power law with the same limiting ratios, take $L_n=(-\log p_i^{(n)})_i$. Let $E$ be the span of those $d$ for which $0<r_d<1$. Then $d\cdot L_n$ has a finite limit for these $d$, so the orthogonal projection of $L_n$ onto $E$ converges to a vector $u$. This follows by using a basis chosen from these $d$ and its invertible Gram matrix.

The component of $L_n$ in $E^\perp$ has all coordinates positive for large $n$. Its scalar products with $d$ are eventually positive for $r_d=0$ and negative for $r_d=1$. Thus there is a vector $b$ in $E^\perp$ with these strict inequalities and all coordinates positive. Rational vectors are dense in this subspace because its defining equations have integer coefficients. Take $c_i=\exp(-u_i)$ and set

$$
P_i(t)=c_i t^{b_i}.
$$

These powers give the specified limiting ratios.

For each fixed $z,\delta$, the ball condition along $P(t)$ is eventually constant. Each polynomial becomes a finite sum of real powers of $t$. Group equal powers and use the sign of the first nonzero coefficient, or zero if none remains. Consequently, every accumulation point of $S(P(t))$ as $t\to0$ can be approached for **all** sufficiently small $t$, to any prescribed tolerance.

A cancellation of the first coefficient on $P(t)$ could fail on $p^{(n)}$. We compare both paths after multiplying their components by the same positive factors $\gamma_i$ near 1. For the fixed ball, drop terms with $P_\nu(z,\delta)=0$. Among the remaining terms of each nonzero polynomial take those with smallest $b\cdot\nu$. Divide by one corresponding unperturbed monomial. On both paths the resulting sum has the same limit, a nonzero polynomial in $\gamma$ in the sense that it is not identically zero. Indeed the surviving terms have distinct powers $\gamma^\nu$, each with a nonzero coefficient, since their ratios to the chosen monomial have positive finite limits. The other terms tend to zero. Polynomials with all coefficients zero present no condition.

A finite union of zero sets of nonzero polynomials has empty interior. We can therefore choose all $\gamma_i$ slightly greater than 1, or all slightly smaller than 1, to make the ball condition eventually identical on $\gamma P(t)$ and $\gamma p^{(n)}$. The choice may depend on the ball. We use componentwise multiplication throughout.

## 4. Transfer of the entire limiting set

Let $S_r$ denote the compact set of accumulation points along $P(t)$. It is nonempty by feasibility and boundedness. We claim that along **any** sequence with the given ratios, all subsequential limits of attainable points belong to $S_r$, and each point of $S_r$ can be approached along the entire sequence.

Fix a point $z$ and $\delta>0$. Choose $0<\epsilon<1$ so small that changing all thresholds between $P((1-\epsilon)t)$ and $P((1+\epsilon)t)$ changes $q$ by less than $\delta/4$ for the same model, by (3). The same bound holds for changes by factors between $(1-\epsilon)^{b_i}$ and $(1+\epsilon)^{b_i}$ on any sequence. Apply § 3 to the ball of radius $\delta/2$.

* If attainable points approach $z$ on a subsequence, take $(1-\epsilon)^{b_i}<\gamma_i<1$. The models meet the ball at $\gamma p^{(n)}$ on that subsequence. Hence the ball condition holds at $\gamma P(t)$ for all sufficiently small $t$. The thresholds $P((1-\epsilon)t)$ are smaller still. Their models approach within $\delta$ of $z$. As $\delta$ is arbitrary, $z\in S_r$.
* If $z\in S_r$, take $1<\gamma_i<(1+\epsilon)^{b_i}$. For all sufficiently small $t$ there are points within $\delta/4$ of $z$ at $P((1+\epsilon)t)$. This gives the ball condition at $\gamma P(t)$, hence at $\gamma p^{(n)}$ for all large $n$. Reducing thresholds to $p^{(n)}$ gives points within $\delta$ of $z$.

In particular $S_r$ is independent of the representing power law. Using only weak inequalities in a degenerate model would not justify these transfers.

## 5. The coefficient, uniformity and computation

At each attainable point the exact scaled gap of the corresponding model is

$$
\frac{1-\mathcal C}{\tau}=
\frac{\arctan(\tau q/(1-q))}
{\tau[\arctan x+\arctan(\tau q/(1-q))]}.
$$

For $q$ bounded away from 1 this converges uniformly to $q/((1-q)\arctan x)$. If $q\to1$ the scaled gap diverges, since $y<1$, $\arctan y\ge y/2$ and both arctangents are bounded. Hence

$$
\boxed{\displaystyle \Gamma(r)=
\min_{(x,q)\in S_r}\frac{q}{(1-q)\arctan x},} \tag{4}
$$

where the value at $q=1$ is $+\infty$. Indeed, (1) allows a sequence of strict models within $o(\tau)$ of the infimum of the gap. Compactness and § 4 give the lower bound on every subsequential limit of $G/\tau$. Conversely each point of $S_r$ with $q<1$ is approached along the full sequence. This gives the upper bound. In particular (4) has a finite minimizer, without any requirement of attainment at positive thresholds.

The possible $r$ form the compact fiber over $p=0$ of the closure of the graph of $R$ restricted to a bounded positive box. The coefficient is continuous there. Indeed for any $r_n\to r$ choose $p^{(n)}$ of norm less than $1/n$ with $R(p^{(n)})$ and $G(p^{(n)})/\tau(p^{(n)})$ within $1/n$ of $r_n$ and $\Gamma(r_n)$, respectively. Such choices exist by (2) along representing powers. Applying (2) to this diagonal sequence proves continuity.

For any $p\to0$ choose a nearest point $r(p)$ in that compact fiber to $R(p)$. Then

$$
G(p)/\tau(p)=\Gamma(r(p))+o(1)
$$

uniformly over all such choices and all ratios. Otherwise pass to a subsequence with convergent $R(p)$. Its limit belongs to the fiber, so the nearest points have that same limit, contradicting (2) and continuity. For power laws the limiting ratios are determined by the signs of $d\cdot b$ and, for ties, by $c^d$. This proves the assertions on cones, including stability under relative errors tending to zero.

**Finite procedure.** For algebraic fixed thresholds and algebraic $r$, the set $S_r$ is effectively semialgebraic. It is the fiber at $(0,r)$ of the closure of the set of $(p,R(p),x,q)$ with $(x,q)\in S(p)$, by § 4. Closure can be imposed by asking for points in every open ball. For a known cone and algebraic multipliers the corresponding $r$ is algebraic.

Choose a rational $q_0<1$ with a point of $S_r$ at $q\le q_0$ by testing successive rationals tending to 1. Then $M=3q_0/(1-q_0)$ bounds (4) from above, because $\arctan x\ge\pi/8>1/3$. We can restrict the minimization to $q/(1-q)\le M$ since $\arctan x<1$. On this compact subset replace $\arctan x$ by the partial sum through degree $2N+1$ of its alternating series. For $N\ge1$ both denominators in the reciprocal comparison are at least $x-x^3/3>1/3$. The error in the objective is at most $9M/(2N+3)$. Polynomial inequalities and rational bisection on the new minimum now enclose (4) to any prescribed positive accuracy.

The elimination itself may be too costly in practice. The projection calculations in [the check for Note 32](../../experiments/evolution/check_flat_orders.py) compare the exact finite gap recovered from $x,q$ with independent angular enclosures on strict examples. They do not perform quantifier elimination on the full problem.
