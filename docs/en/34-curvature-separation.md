# 34. Excluding widely separated sections

**English** · [Русский](../34-curvature-separation.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Global estimate](31-curvature-global.md) · [Small separations](33-curvature-transfer.md) · [Certificate](../../experiments/evolution/separation.py)

Use the notation of Note 31. The dimensionless separation $s=v-u$ refers to the two planes through $AB$ cutting $CD$ at $W(u),W(v)$. The labelling reversal replaces $u,v$ by $1-v,1-u$, preserving $s$.

**Claim with internal checks.** At the thresholds of Note 31, for every strict realization,

$$
\begin{aligned}
.005\le s\le.025 &\implies\mathcal C\le(1+.55K_0)^{-1}<.99848,\\
.025\le s\le.1 &\implies\mathcal C\le(1+.60K_0)^{-1}<.99834,\\
.1\le s &\implies\mathcal C<c_0=.997954166954,\qquad K_0=2d_0e/\rho .
\end{aligned}\tag{1}
$$

With the original threshold of $1/100$ on every face area we can also apply Note 33. For $0<s\le.005$ it gives $\mathcal C<C_*<.99796$. Thus for the original class

$$
\boxed{99.7954166954\,\%< C_*\le\sup\mathcal C\le(1+.55K_0)^{-1}<99.848\,\%}
$$

where $C_*$ is the [limit from Note 17](17-curvature-peak.md). A strict realization matching or beating this value must satisfy $.005<s<.1$. The proof uses a subdivision of six scalar parameters and awaits external review.

It suffices to rule out the conjunction $\mathcal C\ge c_0,\ R=K/K_0\le\theta H$ for $\theta=.55,.60,.74$ in the respective ranges. Indeed $c_0<(1+.60K_0)^{-1}$ and $c_0>(1+.74K_0)^{-1}$. As in § 28.3, $t<3/8,\ r>0,\ K<.0516$. In particular $R\le.74H\le.74\cdot8\pi<18.75=50\cdot3/8$. We reuse the necessary inequalities in §§ 1–5 of Note 31 replacing $.47$ by $\theta$, $12$ by $19$ and using $t\le.375$ in the starting box. Write $a=|C'|/\rho$.

## 1. Two spherical triangles

The following continuous estimate sharpens the use of (9) of Note 31. Write $Z=X+tW$ and put

$$
\Psi(U,V)=U-\frac{(U-V)_+^2}{U},\qquad \Psi(0,V)=0.
$$

Then

$$
\boxed{\displaystyle
\frac{\Omega_2+K_Q}{K_0}\ge\Psi\left(\frac{625tb}{Z^2},\frac{25\lambda\sqrt{t/(ad)}}{Z}\right).} \tag{2}
$$

To see this use [§ 28.6](28-curvature-candidates.md). Temporarily put $h=H_1,\ j=b_*,\ A=\sin\varphi/K_0$. The arguments of $\Psi$ in (2) are $Aj^2/2,Ahj/2$. In the first branch $h\ge j$ we get the lower bound $2A\tau/(1+\tau)\ge Aj^2/2$. In the other branch we have

$$
\frac{\Omega_2+K_Q}{K_0}\ge
 A\left(1-\frac{1-hj}{\sqrt{1-h^2}}\right)
 \ge A(hj-h^2/2).
$$

Indeed $1-hj\le1-h^2$ and $\sqrt{1-h^2}(1-\sqrt{1-h^2})\le h^2/2$. This gives exactly (2). The function $\Psi$ is homogeneous of degree one and nondecreasing in both arguments by differentiation. To eliminate $Z$ use $Z\le1+t$. For a lower bound on $X$ multiply (2) first by $Z$, then bound the first argument with $Z\le1+t$ and use $Z\le X+t$ on the left. The functions $t/(1+t)^2$ and $\sqrt{t}/(1+t)$ both increase on the range considered.

## 2. A common estimate for the first triangle and the whole cone

Let $N=-B_u$ as in § 24.3. Suppose

$$
4s|N|\,|C'|\cos^2(\angle(N,C')/2)
=|N+sC'|^2-(|N|-s|C'|)^2\le Q.
$$

In $P_1$ of (7) of Note 31 we may divide the term $\lambda^2s$ by $\min(1,b+s/\rho)$ using $|N|\le b\rho+s$. For the term $3(\lambda s)^2$ replace its denominator by

$$
\frac{Q+\sqrt{Q^2+4s^2\Delta^2}}2 . \tag{3}
$$

Indeed use the two bounds in § 24.4 with the first numerator multiplied by $Q$. Their crossing occurs at the half-angle cosine $Q/\sqrt{Q^2+4s^2\Delta^2}$. The resulting lower bound increases with $\lambda s$ by rationalizing (3). We always have $Q=\min(1,\rho^2(b+sd)^2)$ as an admissible choice because $N+sC'=-B'-sD'$.

We can bound $K_P$ using the same two rays $N,C'$ with the third ray $F=tC'+D'-rB'$ instead of $-B'$. The absolute determinant changes from $s\Delta^2$ to $(1+sr)\Delta^2$. Both inequalities for $P_1$ came from bounds linear in the normalized determinant with the angle of these two rays fixed. Consequently

$$
\frac{K_P}{K_0}\ge P_1\frac{b}{s}\left(\frac{|F|/\rho}{1+sr}\right)^{-1}. \tag{4}
$$

This also strengthens the second entry of (8) of Note 31 by using the right side of (4) in place of the bound there on $K_P/K_0$. The quotient inside parentheses is a norm of an affine function of $n$ divided by $n+s(1-n)$. Its maximum on a closed interval is bounded by the maximum of the endpoint bounds by convexity of the norm and positivity of the denominator.

## 3. Two signs of $B'\cdot D'$

Use the notation of Note 31. In this section $M$ is an upper bound on $|N+sC'|^2=|B'+sD'|^2$, so initially $M=\min(1,\rho^2(b+sd)^2)$. Put

$$
J_0=\min\left(\Delta,\frac{\Delta^2}{\rho^2bd}\right).
$$

We have $|B'||D'|-|B'\cdot D'|\le J_0$ since $|B'\times D'|=\Delta X\le\Delta$. Indeed the difference is at most the cross product norm, and multiplying it by the corresponding sum gives the squared norm.

**Nonpositive sign.** Expanding the square now gives

$$
\displaystyle |N+sC'|^2\le \rho^2(b-sd)^2+2sJ_0 .
$$

Use the smaller bound in (3). In a box, take the larger absolute value of the two endpoints of the interval for $b-sd$. When $d\ge 2t$ throughout the box, § 31.4 also gives $(\Omega_2+K_Q)/K_0\ge625tb$. The flag `held` means that the nonpositive sign has been excluded. For this test use the improved first triangle with the bound on $\Omega_2+K_Q$ or with (8) of Note 31. Also test the bound on the full $K_P$ in (4), both alone and with the contribution from $K_Q$. Here the triangle inequality gives $|nF|/\rho\le n(d+t)+(1-n)b$.

**Positive sign.** The following two conditions are necessary under the hypothesis being tested.

$$
\rho^2\big(b+(1-A_0)d\big)^2\le1+2J_0,\qquad
d^2\le (t+rb)^2+\left(\frac{\Delta}{\rho^2 b}\right)^2 .
$$

Indeed $v\ge1-A_0$ by (2) of Note 31 and $B'+vD'=(A-C)\times x$, of norm at most one. Expand its squared norm and use $2vJ_0\le 2J_0$. For the second condition the component of $D'$ perpendicular to $B'$ has length at most $\Delta/(\rho b)$. A violation would make the component along $B'$ greater than $\rho(t+rb)$. Hence $F\cdot B'>0$. By (5) of Note 16 applied to $\Omega_2$ as in § 24.3, any angle at most $\pi/2$ between $F$ and $B'$ gives

$$
\Omega_2/K_0\ge 50\lambda(\sqrt2-1)>19 .
$$

This contradicts $R\le .74H<19$. For the upper bound on $r$ use the lower endpoint of $n$ and skip the second test if that endpoint is zero. Failure of either necessary condition sets `posbad`. If both signs have been excluded, discard the box. If just the positive sign has been excluded, retain the improved bounds for the nonpositive sign in all subsequent tests.

If only the positive sign remains, use the cancellation estimate

$$
\displaystyle |nF|/\rho\le nt+
\sqrt{(nd-(1-n)b)^2+2n(1-n)J_0/\rho^2}.
$$

Apply this both to $P_2,P_3$ of Note 31 and to (4). It suffices to take upper bounds at the two endpoints of $n$. For fixed other data the true norm is convex in $n$. Its ratio to the positive affine function $n+s(1-n)$ is at most the larger endpoint ratio, by linear interpolation of numerator and denominator. For the ratio one may replace $s$ by its lower endpoint.

### An upper bound on $|CD|$ for the positive sign

Take origin $W(v)$ and orthonormal coordinates with $x=(X,0,0)$ and $w=(w_1,\Sigma/X,0)$, where $\Sigma=\rho b$. Write $y=C-D=(y_1,y_2,y_3)$. Since $B'\cdot D'>0$ we have $y_2<0$. Moreover

$$
\displaystyle |y_3|=\Delta/\Sigma,\qquad y_2^2+y_3^2=(\rho d/X)^2,\qquad
\displaystyle |y_2|\ge j_0=\sqrt{\max(0,\rho^2d^2-(\Delta/\Sigma)^2)} .
$$

Let $v_-=1-A_0>0$, skipping this test if no positive lower bound is available. The inequality $|A-C|=|w-vy|\le1$ implies

$$
(w_1-vy_1)^2\le J_1=1-(\Sigma+v_-j_0)^2-(v_-\Delta/\Sigma)^2 .
$$

Use an upper bound on $\Delta/\Sigma$ in $j_0$ and a lower bound in the last square of $J_1$. A negative upper bound on $J_1$ excludes the box. Otherwise $|w_1|\le\sqrt{1-\Sigma^2}$ and $X\ge X_-=\max(\Sigma,D_1-A_0)$ with $D_1$ from § 31.3 give

$$
\displaystyle |CD|\le Y_+=\min\left(1,\sqrt{
\left(\frac{\sqrt{1-\Sigma^2}+\sqrt{J_1}}{v_-}\right)^2+
\left(\frac{\rho d}{X_-}\right)^2}\right) .
$$

Here and below $Z=\widehat\alpha_v$ as in § 31.2. Now $e\le ED\le ZW+A_0Y_+$, so in (2), (3) of Note 31 replace $z_0$ by $(e-A_0Y_+)_+$. Repeat the first and last inequalities of (5) there as alternatives, with $W_+=f_1=f_2=1$ and $t'=t$, whenever the improved $a_*$ exceeds $t$.

### A separate lower bound for $K_Q$

Let $n_0=-B'/|B'|$ and $\Sigma=\rho b$. As just shown, $F\cdot n_0>0$ for a competing model. Denote the tangents of the half angles of $F,D'$ with $n_0$ by $Z_F,B_1$ as in § 28.6. In particular $0<Z_F<1$. The last factor in the argument formula there gives

$$
\frac{K_Q}2=\arg(e^{\mathrm i\lambda_D}+Z_F B_1)
\ge\frac{\sin\lambda_D}{1+Z_F B_1}
=\frac{t\Sigma}{XL(1+Z_F B_1)},\qquad
\frac{K_Q}{K_0}\ge\frac{625tb}{1+Z_F B_1}.
$$

We used the sine of the argument, the triangle inequality and $X,L\le1$. The lengths of the components of $F,D'$ perpendicular to $n_0$ are $\Delta L/\Sigma,\Delta X/\Sigma$ respectively. For any sign of $B'\cdot D'$, if $\xi=rb-d-t>0$, then $F\cdot n_0\ge\rho\xi$ and

$$
Z_F B_1
=\frac{\Delta L/\Sigma}{|F|+F\cdot n_0}
\frac{|D'|-D'\cdot n_0}{\Delta X/\Sigma}
\le \frac{d(1+t/\Sigma)}{\xi}.
$$

For $B'\cdot D'\le0$ we also have $B_1\le1$. Put $\eta=\Delta/(\rho^2 b)$ and $p_0=\sqrt{(d^2-\eta^2)_+}$. We have $D'\cdot n_0\ge\rho p_0$. When $p_0+rb-t>0$, this yields

$$
Z_F\le\frac{\eta}{2(p_0+rb-t)},\qquad B_1\le\frac{\eta}{d+p_0}.
$$

Add the available bound on $K_Q/K_0$ to (4) or to a sum of the three triangle bounds. Each expression counts $K_Q$ only once.

## 4. Subdivision by $a=|C'|/\rho$

First test $N\cdot C'\le0$. In the notation of § 24.4 put $n_1=\cos(\angle(N,C')/2)\le1/\sqrt2$. From $2|N||C'|n_1\sqrt{1-n_1^2}\le\Delta$ and the area bound there,

$$
\frac{\Omega_1}{K_0}\ge
\frac{\lambda s}{be}\frac{\sqrt{1-n_1^2}}{1+n_1}
\ge \frac{3(\sqrt2-1)\lambda^2s}{b\Delta}
> \frac{6\lambda^2s}{5b\Delta}.
$$

On a box use the upper bound on $\Delta$ in this last denominator. If the result together with the bounds on $\Omega_3$ and $\Omega_2+K_Q$ rules out the nonpositive sign, we may assume $N\cdot C'>0$. Only then do we apply the following subdivision.

Cover $a$ by the seven closed intervals $[a_-,a_+]$ cut at $0,.25,.40,.55,.65,.75,.85,1$. Use $a_+$ in the denominator of $V$ in (2). Set $q_-=\rho a_-$. At vertex $C$ the ray towards vertex $R$ has direction $A-C+\ell(D-C)$, where $\ell$ is the coefficient of plane 3. Its angle with $CD$ has sine at least $|C'|/(1+\ell)\ge q_-\alpha\ge q_-a_*$ since $\alpha=v/(v+\ell)$. In the upper bound on $H$ take the larger of the first term of $J$ in § 31.3 and $2\arcsin(q_-a_*)$ as the deduction at $C$.

For $q_->0$ the projection of $N$ onto the direction of $C'$ is positive and at most $m_+=\sqrt M-s q_{-}$. A negative upper bound on $m_+$ excludes the interval. The perpendicular component has length at most $\Delta/q_-$ by $|N\times C'|\le\Delta$. Thus

$$
\displaystyle |N|\le p_+=\sqrt{m_+^2+(\Delta/q_-)^2},\qquad
\big||N|-s|C'|\big|\ge\delta_+=(s q_{-}-p_+)_+ .
$$

By the half-angle identity $4s|N||C'|n_1^2=|N+sC'|^2-(|N|-s|C'|)^2$, we can use $M-\delta_+^2$ as the upper bound on $4s|N||C'|n_1^2$ when applying (3). Also $\Omega_3/K_0\ge P_2s(1-t)\rho/p_+$ by the determinants in § 24.3. We keep the stronger of this and the previous bound. The subdivision discards a box only when all seven intervals are excluded, using no division by $q_-$ in the interval starting at zero.

We can always use $p_+=\sqrt M$ in the positive case since $|N+sC'|\ge |N|$. For either upper bound on $|N|$, the determinant estimates also give

$$
\frac{\Omega_1}{K_0}\ge\frac{\lambda^2 s\rho}{b p_+ a_+},\qquad
\frac{\Omega_2}{K_0}\ge\frac{P_2}{a_+}.
$$

Indeed each area is at least half the absolute determinant of the three unit rays by the inscribed tetrahedron. All denominators here use upper bounds on lengths.

## 5. A volume test

If the lower bound $z$ on $\alpha\beta$ in Note 31 exceeds both $4e^2$ and $1-e/(t(1-e))$, § 24.2 excludes $\alpha\ge\beta$ and gives $\alpha\le t\beta(1-\beta)/e$. For $s<1$ and $st<4e$ its exact formula for the first section, with $u\le1-s$, now gives

$$
\alpha_u\beta_u\le
\frac{(1-s)^2\alpha\beta}{(1-s\alpha)(1-s\beta)}
\le\frac{(1-s)^2t}{e-st/4}
\max_{0\le y\le1}\frac{y^2(1-y)}{1-sy}.
$$

The sign of the derivative in the interior is that of $2-(3+s)y+2sy^2$, so the maximum occurs at

$$
y=\frac4{3+s+\sqrt{(3+s)^2-16s}} .
$$

Use $1/\lambda\le s+(1-s)\max(\alpha_u\beta_u,t)$ from § 19.4. For an interval in $s$ use the lower endpoint in factors $1-s$ on the right, and the upper endpoint both in the denominators and when maximizing over $y$. At that endpoint enclose $y$ before evaluating the numerator and denominator separately. This is the test labelled 23.

## 6. Three length refinements

First, if $W\le W_+$ and $Z=\widehat\alpha_v$ as in § 31.2, then $a_0\ge Z\ge z_0/W_+$. The edge $AP$ therefore satisfies

$$
e\le|AP|=\frac{(1-a_0)|A-W(u)|}{1+sr}
\le\frac{(1-z_0/W_+)(W_++s)}{1+sr}.
$$

Second, the separate lower bounds for $K_Q/K_0$ in § 3 used $XL\le1$. In fact $XL\le X$. Thus if $q$ is any of those lower bounds, then $X(\theta H-P_1-P_3)\ge q$. Use this extra lower bound on $X$ in § 31.5.

Third, on each interval of § 4 resolve $C-D$ into the directions $w,x$ and their common unit normal. The absolute values of its first two coefficients are at most $d/b,a_+/b$, by taking scalar products of the cross products with the normal. Its height is $\Delta/\Sigma$. Thus

$$
\lvert CD\rvert^2\le ((d+a_+)/b)^2+(\Delta/\Sigma)^2 .
$$

As in § 3, use $ZW\ge e-A_0|CD|$ to improve the bound on $Z$ and then (3) and (5) of Note 31. We also reuse (4) and the separate bound on $K_Q$ with the reduced upper bound on $H$ in § 4.

## 7. Verification

~~~sh
python -B -m experiments.evolution.separation
python -B -m unittest -v experiments.evolution.test_global_bound
~~~

The first program uses the integer arithmetic of Note 31. It splits $s$ at the following thousandths

$$
5,15,25,100,150,200,300,450,600,700,800,875,920,960,1000.
$$

It verifies adjacency, the measure of every cover and the rational comparisons needed for (1). When a denominator cannot be bounded away from zero, the corresponding optional refinement is skipped. Any unresolved box causes failure. In order of increasing threshold the run checked 773,635, 128,137 and 1,583,217 terminal boxes. The maximum depth was 82.

The second command checks the rounding of the constants, the tangent estimates, the split bookkeeping and the volume formula on a rational grid. These are regression tests. The proof of coverage uses the first command.

[Note 39](39-curvature-supremum.md) gives the exact supremum at the original thresholds and proves nonattainment.
