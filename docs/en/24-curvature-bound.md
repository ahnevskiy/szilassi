# 24. A sharper bound at thresholds 1/50 and 1/100

**English** · [Русский](../24-curvature-bound.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Verification program](../../experiments/evolution/slices_bound.py)

Working proof. We retain the notation of [Sections of the solid and a joint bound on two angular defects](19-curvature-slices.md). We also use formulas (4) and (5) from [Two positive vertices and common normals](16-curvature-cones.md). There has been no external review.

## Result

Suppose the diameter is 1, every edge has length at least $e=1/50$, the volume of the solid is at least $1/100$, and $d_*=3/50$ and $\rho=\sqrt3/2$. Then

$$
\boxed{K_P+K_Q\ge 4\,\frac{2d_*e}{\rho}
=\frac{12}{625\sqrt3}}.
$$

The fraction of positive curvature at the four extreme vertices satisfies

$$
\mathcal C<
\frac{1250\pi}{1250\pi+\sqrt3}.
$$

Therefore $\sup\mathcal C<99{,}955914\,\%$ after outward rounding. When passing to the supremum, the bound in terms of the exact expression is non-strict. The proof imposes no lower bound on face areas.

Section 7 takes the angles at two extreme vertices into account. The resulting bound with this correction is **99.955060%**.

If we also require $A_{\min}\ge1/100$, the [limiting configuration in Note 17](17-curvature-peak.md) and this bound give

$$
99{,}7954166954\,\%<\mathcal C_*\le\sup\mathcal C<99{,}955060\,\%.
$$

The same inequalities hold if we drop the area threshold because this enlarges the feasible class and the upper bound does not use areas. [Uniqueness of the maximum on a specific curve](20-curvature-curve.md) establishes neither equality $\sup\mathcal C=\mathcal C_*$ over the entire class nor attainment of the supremum by a strict model.

First we refine the geometry of face 4 and of two cones. In the end only two scalar variables remain, for which rational bounds on 764 rectangles suffice. The script slices_bound.py reproduces the entire subdivision.

## 1. Auxiliary quantities

Choose a labeling with $k\le1$. Write

$$
s=v-u,\qquad t=\frac{k+f(v)}{1+f(v)},\qquad
\lambda=\Delta/d_*,\qquad T_*=\frac{t}{e},\qquad W_*=\lambda T_*.
$$

Here $T_*$ is a number, and we continue to denote vertex 016 by $T$. Put

$$
R_*=\frac{K_P+K_Q}{2d_*e/\rho}.
$$

When $t\ge1/2$, formula (7) of the note on sections gives $R_*\ge25$. When $t<1/2$ the same formula gives $R_*\ge W_*$. It suffices to consider the case $0<W_*<4$. We have $\Delta\ge6\nu\ge d_*$ and also $\Delta\le1$ by the determinant bound for vectors of length at most one, so $1\le\lambda\le50/3$. Henceforth $t\le4e<1/2$.

## 2. Lines in face 4 and the volume

In the plane $q=v$ the line of face 3 joins the following points in the convex hull
$\alpha A+(1-\alpha)W(v)$ and $\beta B+(1-\beta)W(v)$. The length of the segment is at most $\max(\alpha,\beta)$. For example, when $\alpha\ge\beta$ the vector between the points equals $\alpha$ times the vector from the convex combination $(\beta/\alpha)B+(1-\beta/\alpha)W(v)$ to $A$.

The vertex $Q$ on $BW(v)$ has parameter $b_0=f(v)/(k+f(v))$. The threshold gives $e\le|BQ|=(1-b_0)|B-W(v)|\le1-b_0$, whence $b_0\le1-e$. Apply these two refinements to the bound on $UY$ in Section 4 of the note on sections. All denominators are positive, in particular $t\beta<a_0=t b_0<\alpha$. We have

$$
e\le|UY|\le
\max(\alpha,\beta)\,\frac{t(1-e-\beta)}{\alpha-t\beta}.
$$

If $\alpha<\beta$, multiplying by the denominator gives $e\alpha\le t\beta(1-\beta)$, hence $\alpha\beta\le4T_*/27$. When $\alpha\ge\beta$ and $\alpha<2e$, the estimate $\alpha\beta\le4e^2$ suffices. If $\alpha\ge\beta$ and $\alpha\ge2e$, then

$$
\beta(\alpha-e)\le\alpha(1-e-1/T_*).
$$

The parenthesized factor on the right is positive. The function $x^2/(x-e)$ is nondecreasing on $[2e,1]$. Consequently,

$$
\alpha\beta\le Z(T_*),\qquad
Z(q)=\max\left\{4e^2,\frac{1-e-1/q}{1-e},\frac{4q}{27}\right\}. \tag{1}
$$

We refine the use of $\alpha_u,\beta_u$ in the part of the volume where $q<u$. Substituting the formulas for these points gives

$$
\alpha_u\beta_u=
\frac{\alpha\beta}{(1+s(1-\alpha)/u)(1+s(1-\beta)/u)}
\le \frac{u\alpha\beta}{u+s(1-\alpha\beta)}.
$$

Indeed, $2-\alpha-\beta\ge1-\alpha\beta$. The right-hand side is nondecreasing in $u$ and $\alpha\beta$. Since $u\le1-s$, for any upper bound $\alpha\beta\le z<1$ we obtain
$\alpha_u\beta_u\le (1-s)z/(1-sz)$. For the second section $\widehat\alpha_v\widehat\beta_v\le t$. Formula (4) of the note on sections gives

$$
\frac1\lambda\le
\max\left\{s+\frac{(1-s)^2 z}{1-sz},\quad s+(1-s)t\right\}. \tag{2}
$$

This is where the volume of the entire solid enters the argument.

## 3. Subdivision of the spherical triangle

For clarity, recall the system of normals

$$
B_q=(A-W(q))\times(B-W(q)),\quad
N=-B_u,\quad B'=B_v,\quad C'=(A-C)\times(D-C),\quad D'=(B-C)\times(C-D).
$$

Write $M=\gamma-\delta$, $r_*=M/(1+f(v))$, $\mu=1/t$,

$$
F_*=C'+\mu D'-\mu r_* B'.
$$

By Section 5 of the note on sections, $-B'$ is inside the cone $(N,C',F_*)$ at $P$. In the present case $k<1$ and the inclusion is strict, since $t<1/2$. The spherical triangle of this cone splits into three triangles with disjoint interiors. The table gives their generating rays and the absolute values of their determinants before dividing each column by its length.

| Area | Rays | Absolute determinant |
|---|---|---|
| $\Omega_1$ | $N,C',-B'$ | $s\Delta^2$ |
| $\Omega_2$ | $-B',C',F_*$ | $\mu\Delta^2$ |
| $\Omega_3$ | $N,-B',F_*$ | $s(\mu-1)\Delta^2$ |

The last row follows from $N=-B'-s(C'+D')$ and $|\det(B',C',D')|=\Delta^2$. Thus $K_P=\Omega_1+\Omega_2+\Omega_3$.

Crucially, the first bound in (5) of the note on normals was derived specifically for $\Omega_2$. For $\theta=\angle(F_*,B')$, $m=\sin(\theta/2)$, $n=\cos(\theta/2)$ it gives

$$
\frac{\Omega_2}{2\Delta/\rho}\ge\frac{n}{1+m},\qquad
\frac{K_Q}{2\Delta/\rho}\ge t\frac{m}{1+n}\ge
t\left(1-\frac{2n}{1+m}\right).
$$

Therefore

$$
K_P+K_Q\ge(2\Delta/\rho)t+
\Omega_1+(1-2t)\Omega_2+\Omega_3. \tag{3}
$$

The factor $1-2t$ applies to only one part of the area.

## 4. Two bounds for the first part

Put $p=|N|$, $q=|C'|$, $n_1=\cos(\angle(N,C')/2)$. Bound (4) of the note on normals gives

$$
\Omega_1\ge\frac{s\Delta^2}{p q |B'|\,n_1(1+n_1)}.
$$

Here we can sharpen the crude bound on the denominator because

$$
4s p q n_1^2\le |N+sC'|^2
=|(B-W(v))\times(A-W(u))|^2\le1,
$$
$$
2p q n_1\sqrt{1-n_1^2}=|N\times C'|=\Delta|A-W(u)|\le\Delta .
$$

The first inequality follows from $p^2+s^2q^2\ge2spq$. Combining these two bounds yields

$$
2s p q n_1(1+n_1)
\le\min\left\{\frac{1+n_1}{2n_1},\,
\frac{s\Delta(1+n_1)}{\sqrt{1-n_1^2}}\right\}
\le\frac{1+\sqrt{1+4s^2\Delta^2}}2
\le1+s^2\Delta^2.
$$

Indeed, the first expression in the minimum decreases and the second increases. They agree at $n_1=1/\sqrt{1+4s^2\Delta^2}$.

Since $|B'|\le\rho$ and $d_*/e=3$, we obtain the bound

$$
\frac{\Omega_1}{2d_*e/\rho}\ge
\frac{3(\lambda s)^2}{1+d_*^2(\lambda s)^2}. \tag{4}
$$

When $\Delta\le1/5$ we also have bound (10) of the note on sections in terms of three areas of the convex hull. Using it in (8) of the same note for the triangle itself gives

$$
\frac{\Omega_1}{2d_*e/\rho}\ge
\frac{\lambda^2 s}{1-(1-Q_*)s},\qquad
Q_*=
\begin{cases}
(1+4\Delta^2)/3,&\Delta\le1/5,\\
1,&\Delta>1/5.
\end{cases} \tag{5}
$$

We may take the larger of the two lower bounds.

## 5. The remaining parts

Since $|F_*|\le\mu\rho(1+t+|r_*|)$, the determinants in the table and the inscribed tetrahedra give

$$
\frac{(1-2t)\Omega_2+\Omega_3}{2d_*e/\rho}
\ge
\frac{\lambda^2(1-2t+s(1-t))}{1+t+|r_*|}. \tag{6}
$$

Here $d_*/(4\rho^2e)=1$. The symbol $r_*$ in this note is unrelated to $q(R)$ in the note on sections.

If $r_*<0$, then $s|r_*|=(f(v)-f(u))/(1+f(v))\le t$. When $r_*\ge0$, edge $AP$ supplies the bound. Indeed,

$$
e\le|AP|=\frac{|A-W(u)|}{1+f(u)}\le\frac1{1+f(u)},\qquad
s r_*=\frac{f(u)-f(v)}{1+f(v)}\le1/e-1 .
$$

Consequently, $|r_*|\le (1/e-1)/s$ in both cases. When $r_*>0$, using $\widehat\alpha_v\le t$ from Section 4 of the note on sections and $r_*(1-v)\le t$ also gives

$$
e\le|ED|\le\widehat\alpha_v+(1-v)\le t(1+1/r_*).
$$

In particular, when $T_*<1$ we may also use

$$
|r_*|\le\max\{t/s,\ T_* /(1-T_*)\}. \tag{7}
$$

## 6. Rational verification for two scalar parameters

It remains to check that $W_*$ plus the larger of bounds (4) and (5) plus bound (6) is at least 4. The program slices_bound.py uses only Python integers and rational fractions. Starting with the entire rectangle $[1,17]\times[0,4]$, it repeatedly bisects one of the sides until the check succeeds. The rule for choosing the side affects only the number of steps. A depth limit in the code causes verification to fail if any rectangle remains uncovered.

We detail every substitution made by the program. Suppose the current rectangle is given by $a\le\lambda\le b$, $c\le W_*\le d$. Put

$$
T_+=d/a,\qquad t_+=e T_+,\qquad z=Z(T_+).
$$

All three numbers are upper bounds because $Z$ is nondecreasing. Although the initial domain includes $W_*=0$, the upper endpoint $d$ of every rectangle checked is positive. An actual model has $W_*>0$.

If $z\ge1$ or $bz\ge1$, the program subdivides the rectangle further. Otherwise in (2) we can replace the left-hand side by $1/b$ and replace $t$ on the right by $t_+$. The first expression in the maximum equals $(s+z-2sz)/(1-sz)$ and is nondecreasing in $s$. The second is also nondecreasing. Solving the two inequalities separately gives

$$
s\ge s_-=\min\left\{
\frac{1-bz}{b-2bz+z},\quad
\frac{1/b-t_+}{1-t_+}
\right\}.
$$

The program uses this formula only when the denominators are positive and $0<s_-\le1$. Otherwise further subdivision is required.

Next, in (4), we substitute $a s_-$ for $\lambda s$, since the function $3x^2/(1+d_*^2 x^2)$ increases for $x>0$. In (5) we take $\lambda=a$, $s=s_-$ and bound $Q_*$ from above using $\Delta=b d_*$. The right-hand side of (5) increases with $s,\lambda$ for fixed $Q_*$ and is nonincreasing in $Q_*$. If $c$ plus the larger of the two bounds is already at least 4, the rectangle is verified.

Otherwise we substitute $\lambda=a$, $s=s_-$ and $t=t_+$ in (6). For $|r_*|$ we use the upper bound $(1/e-1)/s_-$, and when $T_+<1$ we also use (7) with the same substitutions and $T_*=T_+$. The numerator in (6) increases with $\lambda,s$ and decreases with $t$. All denominators are positive. If the sum of the lower bounds reaches 4, verification of the rectangle is complete. Otherwise we bisect it and consider both halves.

Run from the repository root without external packages

~~~sh
python -B -m experiments.evolution.slices_bound
~~~

The procedure gave 764 terminal rectangles with maximum depth 25. In 305 cases the first part sufficed, and in the remaining 459 cases all three parts were used. The total area of the rectangles is 64. Bisecting each parent region into two halves with a common boundary ensures complete coverage. The sum of areas serves as an additional check.

This proves $R_*\ge4$ for the specified thresholds. To pass to the curvature fraction we use the upper bound $8\pi$ on the sum of the four extreme angular defects. The result does not imply that the constant 4 is optimal.

## 7. A correction using angles at two extreme vertices

We can improve the crude bound $H<8\pi$ on the sum of the four extreme angular defects using the same tetrahedron. Consider triangle $ABW(u)$ and denote its angles at $A,B$ by $\xi,\zeta$. At $A$ the rays toward $B,P$ form an angle $\xi$, and at $B$ the rays toward $A,G$ form an angle $\zeta$. This follows from $P\in AW(u)$ and $G\in BW(u)$. In each triple of directions the sum of the angles is at least twice any one of them. Consequently,

$$
H\le8\pi-2(\xi+\zeta).
$$

Let $B_u$ denote the vector from Section 3. The scalar triple product gives $|B_u|\,|D-C|\ge |B_u\cdot(D-C)|=\Delta$. By the formula for the altitude of a triangle,

$$
\frac1\Delta\ge \frac{|AB|^2}{|B_u|}
=\cot\xi+\cot\zeta
=\frac{\sin(\xi+\zeta)}{\sin\xi\sin\zeta}
\ge 2\cot\frac{\xi+\zeta}{2}.
$$

The last inequality uses $\sin\xi\sin\zeta\le\sin^2((\xi+\zeta)/2)$. Since $\Delta\ge3/50$, we obtain

$$
H\le H_0=8\pi-4\arctan(3/25),\qquad
\boxed{\displaystyle \sup\mathcal C\le
\frac{H_0}{H_0+12/(625\sqrt3)}
<99{,}955060\,\%.}
$$

For outward rounding it suffices to use the lower bound $\arctan x\ge x-x^3/3$ at $x=3/25$. This is checked together with the preceding bounds in [test_peak.py](../../experiments/evolution/test_peak.py). A better bound over the full class remains possible.

[Note 31](31-curvature-global.md) improves the upper bound to 99.87% at the same length and volume thresholds.
