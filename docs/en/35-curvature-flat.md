# 35. The sharp volume coefficient at edge threshold 1/50

**English** · [Русский](../35-curvature-flat.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.4](../research-map.html#8.4) · [The two regimes](32-curvature-transition.md) · [Interval certificate](../../experiments/evolution/check_fixed_orders.py) · [Tests](../../experiments/evolution/test_fixed_orders.py)

For strict Szilassi polyhedra of diameter one write $e,a_*,w$ for lower bounds on the shortest edge, the smallest face area and volume. Let $G(e,a_*,w)=1-\sup\mathcal C$, where $\mathcal C$ is the share of positive angular defect carried by the four extreme vertices.

**Result.** With $e=1/50$ the following limit holds uniformly for $0\le a_*\le0.013$, including our original area threshold 0.01 and no area threshold.

$$
\boxed{\displaystyle
\lim_{w\downarrow0}\frac{G(1/50,a_*,w)}{w^2}
=40.01343772640198\ldots .} \tag{1}
$$

The exact value is $18$ divided by the unique maximum of the strictly concave function in (9) below. This sharpens the interval (2) of [Note 32](32-curvature-transition.md). The limit concerns vanishing volume. It does not evaluate the supremum for the original positive volume threshold $w=0.01$. The proof uses the classification in Notes 05 and 13, geometric limits from Note 32 and a new interval check. It awaits external review.

## 1. Geometry forced by the volume limit

We first prove the lower bound without imposing any area condition. Consider strict models with $1-\mathcal C=O(w^2)$ and pass to converging subsequences. Such sequences exist by Note 14. With fixed $e=0.02$ we have $e/w^2\to\infty$ and $e\max(a_*,w)/w^2\to\infty$. Thus only § 3 of Note 32 is possible. Its conclusions apply with $a_*=0$ because the exclusion in § 4 uses just the lower bound $\Sigma_v\ge\Delta\ge6w$ in this case.

Use the same labelling with $k\le1$. Work in the limiting plane with $D=0$, take $CD$ as horizontal axis, and reflect if necessary. Write the limiting coordinates as

$$
C=(c,0),\qquad A=(a,-f),\qquad B=(b,g),\qquad
W(v)=(d,0),\qquad W(u)=(z,0).
$$

Here $0<c\le1$, $0<d<z\le c$, $d\ge e$ by $E\to W(v)$, and $f,g>0$ since $C',D'$ in Note 32 have the same direction. Put

$$
q=f+g,\qquad p=g/q,\quad
M=ag+bf-qd,\quad N=ag+bf-qz,\quad
y=q(z-d)/M .
$$

Here $q$ is a height sum, while $q(R),q(S)$ below are section parameters. In this note $N$ is the length of the normal called $N$ in Note 32. Indeed that normal points down, so $M=\Sigma_v>N=\Sigma_u>0$, $0<y<1$, and $q\le1$ by $|AB|\le1$.

Let $H$ now denote the limiting sum of the four extreme defects. Before taking the arithmetic-geometric mean in § 3.2 of Note 32, we have $K_P\sim\Delta^2/(2Nc^2fg)$ and $6V/\Delta\to v-u=(z-d)/c$. In particular

$$
\liminf\frac{1-\mathcal C}{w^2}\ge\frac{18}{P},
\qquad P=HNfg(z-d)^2=H M^3p(1-p)y^2(1-y). \tag{2}
$$

The goal is to maximize this product. We will give an upper envelope for it and approach the maximizer by strict models.

## 2. Initial localization

It suffices to study $P\ge18/40.1$, since the final coefficient is smaller than 40.1. From § 3.3 of Note 32 we have

$$
M\le R=(1-e)\sqrt3/2,\qquad
H M^3\le B(M)=M^3\left(6\pi+4\arctan\frac1{2M}\right).
$$

This function increases with $M$. The bounds $p(1-p)\le1/4$ and $y^2(1-y)\le4/27$ give

$$
M>0.832,\qquad 0.38<p<0.62,\qquad 0.57<y<0.76.
$$

Indeed $B(0.832)/27<18/40.1$. Using $B(R)$ in (2), either remaining factor at the indicated endpoints would also make the product too small, even with the other factor at its maximum.

Write $A_D=ag+bf$. As in Note 32, $M\le(1-e)A_D$. By the diameter bounds on $AD,BD$ and concavity of the square root,

$$
\frac{0.832}{1-e}<A_D\le g\sqrt{1-f^2}+f\sqrt{1-g^2}
\le q\sqrt{1-p(1-p)q^2}.
$$

The last expression increases with $q$ up to 1, so $q>0.95$. Using $d=(A_D-M)/q$ with $A_D\le\sqrt3/2$, and $z=d+My/q$, yields

$$
0.02\le d<0.04,\quad 0.49<z<0.72,\quad
0.36<f,g<0.62,\quad 0.70<a,b<0.94. \tag{3}
$$

For the last pair, each horizontal coordinate differs from its maximum under its own unit length constraint by at most $(\sqrt{1-0.38\cdot0.62}-0.832/(1-e))/0.36$. The check of these numerical inequalities is in function `coarse_bounds`.

## 3. The edge $GX$ and the angles at $C,D$

Put $L=|B-W(u)|=\sqrt{(b-z)^2+g^2}$ and

$$
W=(1-z)(L/e-1).
$$

In this section $m,j$ are the coefficients of $b'$ in the equations $d'=l a'+m b'$ and $c'=i a'+j b'$ of planes 3 and 6. Here primes denote barycentric coordinates. In strict models $G$ has weight $\eta=u/(u+m)$ at $B$ and the remaining weight at $W(u)$. The point $X$ on the same section has weight at $B$ between 0 and $\eta$, by the segment of plane 3. Its weight at $A$ tends to zero by § 3.1 of Note 32. Consequently $e\le|GX|\le\eta L$ in the limit. In particular $m$ stays bounded, and $j$ does too since $j v<m(1-v)$ and $v$ stays positive. In limiting notation we obtain

$$
cm\le(c-z)(L/e-1)\le W,\qquad
cj\le \frac{d(c-z)}{c-d}(L/e-1)\le\frac{dW}{1-d}. \tag{4}
$$

The last step uses monotonicity of $(c-z)/(c-d)$ in $c$.

At $C$, the ray to $G$ is proportional to $B-C+m(D-C)$. At $D$ the ray to $S$ is proportional to $B-D+j(C-D)$. Thus their respective angles to $CD$ and $DC$ are at least

$$
\gamma=\arctan\frac{g}{1-b+W},\qquad
\delta=\arctan\frac{g}{b+dW/(1-d)} .
$$

Indeed the horizontal components in the indicated directions are $c-b+cm$ and $b+cj$, bounded above by the displayed denominators. These upper bounds are positive by (3). The angle bound remains valid if the first actual component is negative.

At $A,B$ use the angle of triangle $ABW(v)$ as in § 3.3 of Note 32. The sum of the three angles at a vertex is at least twice the angle between any two rays. Thus

$$
\begin{aligned}
\theta&=\arctan\frac{f}{a-d}+\arctan\frac{g}{b-d},\\
H&\le H_+=6\pi+2(\theta-\gamma-\delta),\\
P&\le \Phi(a,b,f,g,z,d)=Nfg(z-d)^2 H_+ .
\end{aligned} \tag{5}
$$

The relaxation in (4) simultaneously favors $c=1$, the shortest allowed $GX$, and the largest allowed $j$. Section 6 shows these bounds are compatible in the limit.

## 4. Diameter and the horizontal coordinates

At fixed $f,g,z$ in (3) the function $\Phi$ increases in $a,b$ and decreases in $d$, as long as $N>0$. We give crude derivative bounds to verify all three signs. On this part of the box,

$$
0<N<0.56,\qquad H_+>4\pi>12,\quad 4.76\le W\le25,\qquad
\partial_b W=\frac{(1-z)(b-z)}{e L}>-1.42.
$$

Here $L\ge g$ and $L<1$ by (3). Hence $\partial_a H_+>-3$, $\partial_b H_+>-4$. Indeed each contribution from $\theta$ is bounded below by $-2\cdot0.62/0.66^2$. For the derivative in $b$, the term from $\gamma$ is at least $-2\cdot0.62\cdot2.42/4.76^2$, and the one from $\delta$ is positive. Since $\partial_a N=g$, $\partial_b N=f$, these bounds prove the first two signs.

Using $2x/(x^2+y^2)\le1/y$ for positive $x,y$ gives

$$
\partial_d H_+\le \frac{2}{0.66}+
\frac{W}{0.96^2(0.70+0.02W)}<26
< \frac{2H_+}{z-d}.
$$

This proves the third sign. We may thus replace $d$ by $e$. At fixed $p,q,z$ take the componentwise largest allowed $a,b$ under $AD,BD,AB\le1$. Increasing both along a segment to these values preserves $N>0$. Other constraints may be relaxed for an upper bound.

Put

$$
a_0=\sqrt{1-f^2},\qquad b_0=\sqrt{1-g^2},\qquad
h=\sqrt{1-q^2},\qquad q_*(p)=\frac{\sqrt3}{2\sqrt{1-p(1-p)}}.
$$

The three distance constraints give $a\le a_0,\ b\le b_0,\ |a-b|\le h$. Consequently the largest pair is

$$
(a,b)=
\begin{cases}
(a_0,b_0),& q\le q_*(p),\\
(a_0,a_0+h),& q>q_*(p),\ p\le1/2,\\
(b_0+h,b_0),& q>q_*(p),\ p\ge1/2 .
\end{cases} \tag{6}
$$

In fact $|a_0-b_0|=|1-2p|q^2/(a_0+b_0)$ is nondecreasing in $q$ while $h$ decreases. Equality occurs at $q_*(p)$ by substitution. At this value $ADB$ is equilateral of side one.

## 5. A unique maximum in two variables

### 5.1. Choice of the height sum

On the first line of (6), set $f=(1-p)q,\ g=pq$ and define

$$
\Phi_0(p,q,z)=\Phi(a_0,b_0,f,g,z,e).
$$

The [interval calculation](../../experiments/evolution/check_fixed_orders.py) gives

$$
\partial_q\Phi_0>0
\qquad (p,q,z)\in
[0.38,0.62]\times[0.95,1]\times[0.49,0.72]. \tag{7}
$$

For the second and third lines use $h$ as coordinate so that $q=\sqrt{1-h^2}$. Let $\Phi_1(p,h,z)$ and $\Phi_2(p,h,z)$ be the two expressions obtained by substituting the corresponding pairs from (6) into (5) with $d=e$. Since $h\le\sqrt{1-q_*(p)^2}<0.14$ there, the next two checks give the required signs.

$$
\begin{aligned}
\partial_h\Phi_1&>0\qquad (p,h,z)\in [0.38,0.5]\times[0,0.14]\times[0.49,0.72],\\
\partial_h\Phi_2&>0\qquad (p,h,z)\in [0.5,0.62]\times[0,0.14]\times[0.49,0.72].
\end{aligned} \tag{8}
$$

Each check is on an entire rectangular domain, including points beyond where a particular line of (6) is used. Increasing $h$ decreases $q$. Thus for every fixed $p,z$ the best value in (6) occurs at $q=q_*(p)$.

### 5.2. Strict concavity

The remaining function and rectangle are

$$
\boxed{\displaystyle
F(p,z)=\Phi_0(p,q_*(p),z),\qquad
(p,z)\in[0.38,0.62]\times[0.49,0.72].} \tag{9}
$$

On this rectangle the Hessian is negative definite. The fourth interval check proves both diagonal entries negative and the determinant positive. In particular $F$ is strictly concave.

Consider the square with half-side $10^{-22}$ and center

$$
(p_c,z_c)=(0.4885968513977088443150628,\ 0.5819557158614254644318168).
$$

At the center each component of the gradient has magnitude below $10^{-22}$. Across this square the diagonal entries of the Hessian are below $-3$ and the off-diagonal entries have magnitude below $0.2$. On each side the outward derivative is therefore strictly negative by integrating the Hessian along the segment from the center. A maximum on the square must be interior. By strict concavity it is the unique maximizer on (9). Write it as $(p_*,z_*)$. Direct interval evaluation on the small square gives

$$
40.01343772640198<\frac{18}{F(p_*,z_*)}<40.01343772640199 . \tag{10}
$$

This proves the required lower bound via (2), including sequences that only approach the supremum. Indeed for any sequence of volume thresholds we may take strict admissible models whose gaps exceed the infimum by $o(w^2)$.

## 6. Approaching the maximum by strict models

We must still verify that the relaxation admits a sharp construction, including all seven area constraints. Start at $(p,z)=(p_*,z_*)$, take $q=q_*(p)$, $f=(1-p)q,\ g=pq$, $a=a_0,\ b=b_0$, and choose $c=1$, $d=e$. Thus $AD=BD=AB=CD=1$. The remaining two hull distances are strictly below one.

Use the initial plane parameters from § 5.2 of Note 32, before suppressing the weight at $A$. At the desired boundary of that parameter domain set

$$
\begin{gathered}
u=1-z,\qquad v=1-d,\qquad k=1,\quad \gamma_0=\delta_0=3/4,\quad l=1,\\
m=u(L/e-1),\qquad i=z/u,\qquad j=md/v,\qquad
r=q(R)=3/4,\quad \sigma=q(S)=1-3j/4 .
\end{gathered} \tag{11}
$$

Here $\gamma_0,\delta_0$ are the plane coefficients, distinct from the angles in § 3. We have $u<r,\sigma<v$. The two endpoint constraints in § 15.2 are equalities, $q_0=u$ and $q_1=v$.

**Limiting polygons.** Put $B=(b,g)$ and $\mathcal T(\xi,\eta)=((1-\xi)C+\eta B)/(1+\eta)$ in the plane. The function $\mathcal T$ takes a section parameter and a ratio of weights. The limiting weights after (11) of Note 32 give

$$
\begin{aligned}
&P=X=(z,0),\qquad E=(d,0),\qquad R=(1-r,0),\\
&Q=\mathcal T(v,r),\quad S=\mathcal T(\sigma,r),\quad G=\mathcal T(u,u/m),\\
&T=\mathcal T\left(u,\frac{ir-z}{i-j}\right),\qquad
U=\mathcal T\left(v,\frac{v-r}{m-1}\right),\qquad Y=\mathcal T(v,v/m).
\end{aligned} \tag{12}
$$

Indeed before suppression normalize $c'+d'=1$. Then $a'+b'=r$ on face 0, $d'=a'+mb'$ on face 3 and $c'=ia'+jb'$ on face 6. Solving these pairs gives (12). At $X$ the weight at $B$ vanishes because $q_0=u$, and at $Y$ the weight at $A$ vanishes because $q_1=v$. All displayed denominators stay positive. The coincidence of $P,X$ is allowed in this limit.

Here $|GX|=e$ by the choice of $m$, and $|ED|=e$. The check on the whole small square of § 5.2 verifies the lengths of the other 19 edges are above $0.05$. The seven absolute signed areas of the limiting cycles are all above $0.013$. For each face use the absolute determinant sum divided by two, which is the limit of its area under the strict perturbations below.

**Equality of the angular bounds.** Both inequalities (4) are equalities. At $C$ the rays to $D,R$ coincide and at $D$ the rays to $C,E$ coincide. For $A,B$ the line $CD$ intersects $AB$ at horizontal coordinate $(ag+bf)/q>z$ by $N>0$. Thus $W(u)$ lies inside triangle $ABW(v)$. The limiting rays $AP,BG$ point toward $W(u)$ and lie within the respective angles of this triangle. All four angle estimates in (5) are therefore equalities. The signs in § 5.2 of Note 32 hold because $f,g,N>0$. Thus the right side of (12) in that note, evaluated at this limit, equals $18/F(p_*,z_*)$.

**Strict approximation.** For a small $\epsilon>0$ set $d=e+\epsilon$, $v=1-d$ and $m=u(L/(e+\epsilon)-1)$, keeping $z$ fixed. First keep $i=z/u$ and $j=md/v$. Then both short lengths equal $e+\epsilon$. All other metric bounds still have slack by continuity. Now increase $i$ and decrease $j$ sufficiently little to obtain $q_0<u$ and $q_1>v$, preserving that slack and keeping both short lengths above $e$. The middle parameters remain strictly inside the interval. These are admissible initial parameters of Note 15. All projected vertices vary continuously here, as is also seen by solving the plane pairs with $im-j>0$.

For each fixed perturbed choice, raise $A$ by a positive height and apply the projectivity of § 5.2 of Note 32. The models are strict and their normalized lengths and areas retain the required margins at all sufficiently small heights. By that section we can choose normalized volume exactly $w$, and the limiting coefficient is given by (12) there. Sending the changes of $i,j$ and then $\epsilon$ to zero gives the upper bound in (1). The upper bound works at $a_*=0.013$, while the lower bound used $a_*=0$. Monotonicity in the area threshold gives uniformity throughout the stated interval.

## 7. Reproduction

Run at the project root using the Python standard library with assertions enabled.

~~~sh
python -B -m experiments.evolution.check_fixed_orders
python -B -m unittest experiments.evolution.test_fixed_orders
~~~

The certificate uses the outward-rounded decimal intervals and first derivatives in [the interval module](../../experiments/evolution/peak_intervals.py), nesting the derivatives for the Hessian. Starting with each full rectangle, it bisects the widest coordinate whenever the test on the current box is inconclusive. The two closed children include the common face. Any unresolved box at the depth limit causes failure.

| Condition | Terminal boxes | Maximum depth |
|---|---:|---:|
| (7) | 16 | 5 |
| First line of (8) | 3 | 2 |
| Second line of (8) | 4 | 3 |
| Hessian of (9) | 354 | 11 |

**A separate finite example.** The function `strict_witness` uses rational perturbations and positive height $10^{-12}$. The exact surface verifier checks the embedding and all metric constraints on lengths and areas. Writing $\nu$ for this model’s volume divided by the cube of its diameter, the angular projection gives

$$
40.0134377<\frac{1-\mathcal C}{\nu^2}<40.0134378 .
$$

This last interval concerns one strict model. The sharp leading coefficient in (1) follows from the limiting construction and the global exclusions above.
