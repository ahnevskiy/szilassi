# 31. An upper bound of 99.87% for the whole class

**English** · [Русский](../31-curvature-global.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Integer certificate](../../experiments/evolution/global_bound.py)

For diameter one, every edge of length at least $e=1/50$ and volume at least $1/100$ we obtain

$$
\boxed{99.7954166954\,\%< C_*\le\sup\mathcal C
\le \frac{1}{1+0.47\cdot 2d_0 e/\rho}<99.87\,\%},
\qquad d_0=3/50,\quad \rho=\sqrt3/2 .
$$

This holds both with and without the minimum face area of $1/100$. The lower end follows from [Note 17](17-curvature-peak.md). The upper end improves [Note 24](24-curvature-bound.md) and uses no area threshold. In particular we do not assume any contact or any active constraint. This internal proof uses finite checks, including the classification in Notes 05 and 13, and awaits external review.

## 1. Six variables

Use the labelling with $k\le1$ and the notation of [Note 19](19-curvature-slices.md). Set $K=K_P+K_Q$, let $H$ be the sum of the four extreme angular defects and write $R=K/K_0$, $K_0=2d_0e/\rho$. It suffices to exclude

$$
R\le0.47H\le0.47\cdot8\pi<12. \tag{1}
$$

In this case $\mathcal C>0.997954$ and $K<0.053$. We use §§ 1–3 and 6 of [Note 28](28-curvature-candidates.md), which do not use the area threshold. Throughout this note $r$ means $r_*$ of Note 24, and $b,d$ are normalized areas. Use

$$
\begin{gathered}
x=B-W(v),\quad w=A-W(v),\quad X=|x|,\quad W=|w|,\quad L=|x-tw|,\\
B'=w\times x,\quad C'=(A-C)\times(D-C),\quad D'=(B-C)\times(C-D),\\
\lambda=\Delta/d_0,\quad t=\frac{k+f(v)}{1+f(v)},\quad
b=|B'|/\rho,\quad d=|D'|/\rho,\quad s=v-u,\quad n=\frac1{1+r},\quad
r=\frac{\gamma-\delta}{1+f(v)}>0 .
\end{gathered}
$$

The six variables $(\lambda,t,b,d,s,n)$ lie in the following closed box

$$
[1,15]\times[0,.24]\times[.06,1]^2\times[0,1]^2.
$$

Indeed $\Delta\le\rho\min(b,d)$ by the scalar triple products. By § 19.5, $t\ge1/2$ implies $R\ge25$ and otherwise $R\ge50\lambda t$. Thus $t<.24$. We use $sr\le49$ from § 24.5. All divisions below are on the strict class, whose parameters are in the open ranges of § 15.2. Test boxes may touch a coordinate zero.

## 2. Intercepts, volume and two short edges

Write $V_0=1-v$, $U_0=1-u$, $a_0=f(v)/(1+f(v))\le(1-e)t$, $Z=\widehat\alpha_v$. From $rV_0\le a_0$, § 28.3 and $E=W(v)+Z w$,

$$
V_0\le A_0=\min(1-s,sr,\sqrt{st},(1-e)t/r),\quad
Z W\ge z_0=(e-A_0)_+,\quad e(1-n)\le(1-e)t . \tag{2}
$$

Here $Z<a_0$ and $e\le ED\le ZW+V_0$. With $\alpha=\alpha_v,\ \beta=\beta_v$, put $m_0=1/\lambda$. We get

$$
\begin{aligned}
&(1-m_0)(1+sr)\ge(1-s)(1-t),\qquad e\le s(1+r),\\
&\alpha\beta\ge z=
\begin{cases}
(m_0-s)/(1-2s+s m_0),&m_0>s+(1-s)t,\\
0,&\text{otherwise},
\end{cases}\\
&\alpha\ge a_*=\max\left(z,\frac{s(1-A_0)z_0}{(1-s)A_0+s z_0}\right).
\end{aligned} \tag{3}
$$

By § 28.3, $1-m_0\ge u(1-h)+V_0(1-t)\ge (1-s)(1-h)$, where $h=(t+sr)/(1+sr)$. Along $PR$ the parameter of $W(q)$ changes by at most $s$, and the derivative of $f(q)/(1+f(q))$ has magnitude at most $r$ on $[u,v]$. The product bound is (2) of Note 24 solved for $\alpha\beta$. The positive expression increases with $m_0$ and decreases with $s$. For the last line use $l/(l+i)<u$ from § 15.2 and $i=V_0(1-Z)/Z$ to get

$$
\alpha\ge \frac{v U_0 Z}{uV_0+sZ}.
$$

Apply also (1) of Note 24. In its case $\alpha<\beta$, when $z\ge2/3$, we can replace $4/27$ by $z^2(1-z)$ since $\beta\ge z$ and $\beta^2(1-\beta)$ is decreasing there.

**Length of $UY$.** On the line $a/\alpha+b_V/\beta=1$ of face 3 at section $v$ we use $b_V$ for a barycentric coordinate. The intersection with face 0 has parameter $a_U/\alpha=(a_0-t\beta)/(\alpha-t\beta)$. At $Y$ the equation of plane 6 reads $a_Y+L_0 b_Y=Z$, where

$$
L_0=(V_0+j)/(V_0+i)\le Z+k(1-Z)=t-(1-k)(a_0-Z)=L_1.
$$

This uses $j<ki$ from § 19.4. Thus $a_Y/\alpha\ge(Z-L_1\beta)/(\alpha-L_1\beta)$ with positive denominator. Subtraction, followed by dropping nonpositive terms, gives

$$
\frac{a_U-a_Y}{\alpha}
\le\frac{(a_0-Z)\,[\alpha(1-\beta)-k\beta(1-\alpha)]}{(\alpha-t\beta)(\alpha-L_1\beta)}
\le\frac{(a_0-Z)\alpha(1-\beta)}{(\alpha-t\beta)^2}. \tag{4}
$$

Let $W\le W_+$, $D_0=(1-e)t-z_0/W_+$. A negative $D_0$ excludes the case. Let $f_1,f_2$ bound $|\alpha w-\beta x|/\max(\alpha,\beta)$ above in the cases $\alpha\ge\beta$ and $\alpha<\beta$ respectively. Both may initially be one. If $a_*>t$, at least one of the following alternatives must hold

$$
\begin{array}{ll}
\alpha\ge\beta:&e(1-t')^2\le D_0 f_1(1-z),\quad
 t'=t z/a_*\ \text{if } a_*\ge2t,\quad t'=t\ \text{otherwise},\\
\alpha<\beta:&27e(a_*-t)^2 z\le4D_0 f_2 a_*^2,\quad
4e(a_*-t)^2\le D_0 f_2 a_* .
\end{array} \tag{5}
$$

Multiplying (4) by the segment length gives an upper bound on $UY$ that must be at least the edge threshold. In the first case use $\beta/\alpha\le1$ or the fact that $(1-\beta)/(1-t\beta/a_*)^2$ decreases on $[z,1]$ for $a_*\ge2t$. In the second case multiply the bound on $e$ by $\alpha\beta$ and use $\beta^2(1-\beta)\le4/27$, or use $\beta(1-\beta)\le1/4$ directly. Both bounds improve as the lower bound on $\alpha$ increases.

## 3. Upper bound on the four extreme defects

Write $\varphi=\angle(x,w)$. The triangle $BCD$ gives $|BD|\ge D_1=\sqrt{2-2\sqrt{1-\rho^2 d^2}}$. In fact, for the fixed base $BD$ the altitude is at most $\sqrt{1-|BD|^2/4}$. Set

$$
J=2\arcsin\frac{\rho d z}{\sqrt{1-z(1-z)D_1^2}}
+2\arcsin\frac{\rho d}{1+t/r}.
$$

Then

$$
H\le6\pi+2\varphi-J\le8\pi-4\arctan(2b\rho)-J . \tag{6}
$$

For the first term of $J$ take the ray $CG$. It points to $\gamma_1 B+(1-\gamma_1)D$ with $\gamma_1=1/(1+m)\ge\beta\ge z$, where $m$ is the coefficient in plane 3. The distance from $C$ to that point is at most $\sqrt{1-\gamma_1(1-\gamma_1)|BD|^2}$. The sine of the angle with $CD$ is at least the first argument of arcsine by the cross product and $|CD|\le1$. The argument increases with $z$. For the second term take $DS$ in direction $B-D+j(C-D)$, with $j\le k/(\gamma-\delta)\le t/r$. Each of the two angle sums is at least twice the indicated angle. At $A,B$ use the triangle $ABW(v)$ as in § 24.7.

## 4. Lower bound on the other two defects

Divide the areas $\Omega_1,\Omega_2,\Omega_3$ from § 24.3 by $K_0$. Rescale the last normal there to $F=t C'+D'-rB'$. Lower bounds for the three ratios are

$$
P_1=\frac1b\max\left(\lambda^2 s,
\frac{3(\lambda s)^2}{1+d_0^2(\lambda s)^2}\right),\quad
P_2=\frac{\lambda^2}{b(d+t+r b)},\quad
P_3=\frac{s(1-t)P_2}{\min(1,b+s/\rho)}. \tag{7}
$$

Indeed use the inscribed tetrahedra, (4) of Note 24 retaining the factor $b$, and $|B_u|\le|B'|+s|AB|\,|CD|$. In $P_2$ one may replace $d+t+rb$ by any upper bound on $|F|/\rho$. For any $c\ge\max(d,2t)$ we have

$$
R\ge\frac{50\lambda t}{c L}+
\max\left\{P_1+P_3+(1-2t/c)P_2,
(1-2t/c)\cdot24\min\left(1,\frac{\lambda s(1-t)}{1+sr}\right)^2\right\}. \tag{8}
$$

Use (5) of [Note 16](16-curvature-cones.md) for $\Omega_2,K_Q$ as in § 24.3, retaining $L$ in both denominators and $c$ in the second. Its trigonometric comparison gives $K_Q/K_0\ge50\lambda t/(cL)-(2t/c)\Omega_2/K_0$. For the last term bound $K_P$ by (2) of Note 28 with $1-h=(1-t)/(1+sr)$ and $U_0\ge s$. We used $1/(15K_0)>24$.

Independently, by § 28.6,

$$
R\ge P_1+P_3+
\min\left\{625tb,\ \frac{25\lambda\sqrt{t/d}}{1+t}\right\},
\qquad
R\ge P_1+P_3+
\frac{\min\{625tb,25\lambda\sqrt{t/d}\}}{X+t}. \tag{9}
$$

In the first branch there put $T_0=tW/X$ and $\tau=\min(T_0,1/T_0)$. The sine of the comparison angle is $t|B'|/(XL)$ for $T_0\le1$ and $|B'|/(WL)$ otherwise. Either is at least $t|B'|$ and also at least $t|B'|/(X+t)$. In the second branch use the last inequality before § 28.7 with $|C'|\le\rho$ and $|D'|=d\rho$. Use also $X+tW\le X+t\le1+t$.

### The sign of a scalar product

If $B'\cdot D'\le0$ and $d\ge 2t$, the **first** branch alone suffices. For the angles $\alpha_C,\alpha_D$ of $C',D'$ with $-B'$ we have $\alpha_D\le\pi/2$. In the notation of § 28.6,

$$
\frac{A_1}{B_1}\ge\frac{\sin\alpha_C}{2\sin\alpha_D}
=\frac{W|D'|}{2X|C'|}\ge T_0\ge\tau.
$$

Thus every term in the comparison of arguments at $\tau$ is nonnegative. For $B'\cdot D'>0$ instead use

$$
\begin{aligned}
\rho^2(b+sd)^2&\le1+2s\min\left(\Delta,\frac{\Delta^2}{bd\rho^2}\right),\\
n|F|/\rho&\le nt+
\sqrt{(nd-(1-n)b)^2+2n(1-n)\Delta/\rho^2}.
\end{aligned} \tag{10}
$$

Indeed $|B'+sD'|\le1$ by § 24.4. The difference $|B'||D'|-B'\cdot D'$ is bounded by the minimum in (10), using $|B'\times D'|=\Delta X\le\Delta$ and the difference of two squares. Expand the two squared norms. The actual norm $|ntC'+nD'-(1-n)B'|$ is convex in $n$ with the other quantities fixed, so upper bounds at both endpoints suffice.

## 5. Refining the triangle and checking coverage

First take $L\le1$. In any surviving box we can bound $X$ below by $\max(\rho d,D_1-A_0)$ and further by (1), (8) and the second inequality of (9) using $L\le X+t$. In (8) we use only the first entry of the maximum here. For example, with $H_+$ an upper bound in (6),

$$
X+t\ge
\frac{\min\{625tb,25\lambda\sqrt{t/d}\}}{0.47H_+-P_1-P_3}.
$$

Let $X_-$ be such a lower bound and $M$ an upper bound on $\rho b/X_-$. The perpendicular component of $w$ relative to $x$ has length at most $M$. Suppose that tests (5) rule out $W\le W_+$, where $W_+^2>(1-X_-)^2+M^2$. The projection onto the unit vector along $x$ must now be positive, since $|w-x|\le1$. It is at least $p=\sqrt{W_+^2-M^2}$. Consequently

$$
\begin{aligned}
f_1&=\min\left(1,\sqrt{\max(1-zX_-,1-p)^2+M^2}\right),\\
f_2&=\min\left(1,\sqrt{\max(1-zp,1-X_-)^2+M^2}\right),\\
2\varphi&\le\min(2M/p,\pi M/W_+),\qquad
L^2\le1+t^2-2tX_-p .
\end{aligned} \tag{11}
$$

For the first two bounds take the two components of the normalized segment in (5), using $\min(\alpha,\beta)/\max(\alpha,\beta)\ge z$. For the last line use the tangent and sine of the acute angle. Update (5) for $W_+=1$, and (6) and (8) with (11). The code may then try a larger cutoff for $W$ with the improved segment bounds. These bounds are used only after excluding all smaller lengths.

### Verification

~~~sh
python -B -m experiments.evolution.global_bound
~~~

The program performs integer arithmetic at scale $10^8$. Products retain the extra powers of the scale until division. Integer division rounds down, the helper cd rounds up and square roots use integer floors, adding one for an upper bound. The bounds on $\pi$ are checked against the rational series of [Note 23](23-curvature-exclusion.md). For arcsine we take the maximum of the tangent lines at $0,\sqrt2/2,\sqrt3/2$. Arctangent uses the arcsine of the corresponding sine.

Each lower bound uses the lower endpoints of its increasing arguments and the upper endpoints of its decreasing ones. In (7) the fraction defining $P_2$ increases with $n$, and in (8) the quantity $sn/(n+s(1-n))$ increases with both $s,n$. The code takes $c$ to be the larger of the upper endpoints of $d,2t$ throughout a box. When bounding $X$ from below, we add one unit of the last place to the rounded-down difference in the denominator before dividing. No bound needs an equality test on a floating-point number.

Every split includes the common face in both children. Any unresolved box at the depth limit causes failure. The run checked 698,401 terminal boxes with maximum depth 44. Their six-dimensional measures sum exactly to that of the initial box. This excludes (1). Passing to the supremum gives the non-strict bound in the introduction. Equality with $C_*$ and nonattainment follow from the later arguments in [Notes 39](39-curvature-supremum.md) and [40](40-curvature-area.md).

With all three original thresholds, [Note 34](34-curvature-separation.md) sharpens the upper bound to 99.848%.
