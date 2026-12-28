# 37. A projection bound for the intermediate strip

**English** · [Русский](../37-curvature-projection.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Sections](19-curvature-slices.md) · [Angle bound](28-curvature-candidates.md) · [Transfer](33-curvature-transfer.md) · [Verification](../../experiments/evolution/check_near.py)

**Claim with an internal computer check.** Consider strict Szilassi realizations of diameter one with all edges of length at least $e=1/50$ and volume at least $1/100$. Use the labelling with $k\le1$ and the parameters of [Note 33](33-curvature-transfer.md). Write $\Lambda=\Delta/.06$, where $\Delta$ is six times the volume of the convex hull. In each of the two closed ranges below, $\mathcal C<c_0=0.997954166954$.

$$
\boxed{\begin{aligned}
r_* &\ge 20,\qquad .005\le s\le .025,\qquad 1\le\Lambda\le15,\\
r_* &\ge 20,\qquad .025\le s\le .100,\qquad 1\le\Lambda\le7 .
\end{aligned}} \tag{1}
$$

The result needs no area threshold and awaits external review. [Note 38](38-curvature-middle.md) treats the complementary range. The projection used near $s=0$ in Note 33 remains useful here if we keep the dependence on both $r_*$ and $\Lambda$. In particular, we can afford a small projected length along one edge and still exclude the model by the length of $UY$.

## 1. Three coordinates for the cover

Suppose $\mathcal C\ge c_0$. Retain the notation and identities of §§ 33.1–2. In particular $O=zC+V_0D$, $\mathbf x=B-O$, $\mathbf w=A-O$, $\mathbf d=C-D$, $a=|\mathbf x|$, $b=|\mathbf w|$, $y=\cos\varphi$ and $\varphi=\angle(\mathbf x,\mathbf w)$. Write $h_D$ for the height of $C$ above the plane $ABO$. The intercepts of plane 3 on the two rays from $O$ have lengths $u=a\beta$ and $v=b\alpha$. The parameter $\lambda$ of (2) in Note 33 is distinct from $\Lambda$.

The small upper bound on $s$ in Note 33 is unnecessary for the identities, the orders $0<u<K_0<p<r<a$, $0<g<v<b$, or the following inequalities. The first line follows from [§ 28.3](28-curvature-candidates.md) and (7) of Note 19, the second from (5) of Note 33.

$$
\begin{gathered}
\kappa=\frac{c_0}{1-c_0},\quad K=K_P+K_Q\le H/\kappa<.0516,\quad
\Delta t\le K\sqrt3/4<.0224,\quad t<.374/\Lambda,\\
J=uv\sin\varphi\,h_D=V_0\alpha\beta\Delta,\qquad
.06\le J+\Delta[s(1-\alpha\beta)+zt]\le(1-s)J+\Delta(s+zt).
\end{gathered}
$$

Here $H$ is the sum of defects at the four hull vertices. In a rectangle with $s\le S$ and $\Lambda_-\le\Lambda\le\Lambda_+$ take

$$
T=.374/\Lambda_-,\quad Z=T/20,\quad
j_0=.06\,\frac{1-\Lambda_+(S+ZT)}{1-S},\qquad
P_0=\frac{j_0}{.06\Lambda_+}.
$$

Since $\eta=t/(a r_*)$ and $z=\lambda p\eta\le t/r_*$, we have $z\le Z$. Thus $J\ge j_0$ since the displayed expression for $j_0$ decreases with $S$. Also $\alpha\beta\ge P_0$. When $m=1/\Lambda_+>S+(1-S)T$, increase $P_0$ to at least $(m-S)/(1-2S+Sm)$ by (3) of [Note 31](31-curvature-global.md).

For each sign of $y$ cover the cube

$$
(u,v,h)\in[j_0,1]^3,\qquad h=\frac{j_0}{uv\sin\varphi}\le h_D.
$$

This fixes $\sin\varphi$ and $y$. For $L^2=u^2+v^2-2uvy$ use the four corners in $u,v$ and the lowest $y$ for an upper bound, since the expression is convex in each distance. Also $L\le1$. Further necessary conditions are

$$
\begin{gathered}
a\ge u,\quad b\ge v,\quad a,b\le1,\qquad
ab\le uv/P_0,\qquad ab h_D\sin\varphi\ge .06\Lambda_-(1-z),\\
4h_D^2+\max(a,b)^2\le4,\qquad a\le by+\sqrt{1-b^2(1-y^2)}.
\end{gathered}
$$

The first line uses $ab h_D\sin\varphi=V_0\Delta$. In the second, $A,B,O$ lie in a disc of radius $\sqrt{1-h_D^2}$ centered at the orthogonal projection of $C$. The last bound is $AB\le1$ solved for $a$. If $b\ge b_->Y\ge y$, substitute $b_-,Y$ there. Indeed $a^2-2abY+b^2\le1$ and the left side increases with $b$ in this range since $0<a\le1$.

## 2. Metric estimates

By (2), (6) of Note 33 and the coordinates of $E$,

$$
\begin{gathered}
\rho=\frac{a}{bt},\quad
\eta=\frac1{b\rho r_*},\quad
r_*=\frac{q-p/\rho}{s(b-q)},\quad
g\ge e-z,\quad b-q\ge \frac{eb}{b+s},\quad r-p\ge\frac{e}{1+\eta}.
\end{gathered}
$$

In particular $z\le(a-e/(1+\eta))\eta$. The estimates involving $PR$ before the third cover in § 33.4 give

$$
\begin{aligned}
\lvert PR\rvert&=(A_{U_0}-A_{r_0})|\mathbf w+\mathbf d/r_*|,\\
b(\alpha-A_{r_0})&=\frac{v(A_{r_0}-A_{V_0})}{r_* V_0}
\le\frac{s v(1-q/b)}{V_0}
\le\frac{s v}{(1-z)(1+s r_*)}.
\end{aligned}
$$

Indeed $A_{r_0}-A_{V_0}\le A_{U_0}-A_{V_0}=s r_*(1-q/b)$, while $q\ge b s r_* /(1+s r_*)$. Since $e\le|PR|\le(A_{U_0}-A_{r_0})(b+1/r_*)$, we have $b(A_{U_0}-A_{r_0})\ge e b r_* /(1+b r_*)$. Subtract the upper bound for $b(\alpha-A_{r_0})$ to obtain

$$
q-v\ \ge\
\max\left\{
\frac{e b r_*}{1+b r_*}-\frac{s v}{(1-z)(1+s r_*)},
\frac{b s r_*}{1+s r_*}-v
\right\}. \tag{2}
$$

Use $S$ in the subtracted fraction of the first term, since $s/(1+s r_*)$ increases. Denote any resulting lower bound by $D$. Even if $D<0$, we may update $b\ge v+D+eb/(b+s)$ and, for positive numerator, $r_*\ge(v+D-a/\rho)/(S(b-v-D))$.

## 3. Angular estimates

Set $M=\max(u,v)$. In addition to $H\le8\pi$, use the first estimate below if $z<\min(g,u)$ and the second whenever $y>0$.

$$
\begin{aligned}
H&\le6\pi-2\arcsin(Mh_D)
-\max(0,2\arcsin h_D-\varphi)+2\arcsin(z/g)+2\arcsin(z/u),\\
H&\le6\pi-2\arcsin(Mh_D)+2\varphi-2\arcsin\!\left(\frac{u h_D}{u+z}\right).
\end{aligned} \tag{3}
$$

At $A,B$ the total face angle is at least $2\pi-2\varphi$ by § 33.3. At $C$ it is at least twice the angle between the ray to $O$ and the ray to the more distant intercept measured from $O$. The sine of that angle is at least $Mh_D$ by the area of the triangle and the diameter bound.

For the first line replace the three rays at $D$ by $\mathbf d,\mathbf w,\mathbf x$ as in (7) of Note 33. The sum of angles between these directions is at least $\varphi+\max(\varphi,2\arcsin h_D)$ by the triangle inequality for angles and the inclination of $\mathbf d$ to the plane. The two angular errors cost at most the last two terms on the first line, since $K_0>u$. If $y\le0$, the code can omit the nonpositive term involving the maximum.

For the second line keep only the pair of actual rays $\mathbf d,K_0\mathbf x/a+z\mathbf d$. The sine of their angle is at least $K_0 h_D/(K_0+z)\ge u h_D/(u+z)$ by the cross product. The angle sum at $D$ is at least twice this angle. This argument also applies when $z$ is large compared with $g$.

In (8) of Note 33 use $|C'|=|\mathbf w\times\mathbf d|\le b$ in the determinant bound of [§ 24.3](24-curvature-bound.md), and $|B'_{V_0}|\ge\Delta$. Then

$$
\Omega_1\ge\frac{s h_D^2}{2\min(b,\sqrt3/2)(1+s/\Delta)}.
$$

Write $\theta=\angle(\mathbf x,\mathbf x-t\mathbf w)$. For $\eta<1$, the ray estimate of § 33.3 gives $K_Q\ge2\theta-2\arcsin\eta$. Since $K_P\ge\Omega_1$, we obtain

$$
\theta\le \frac{H/\kappa-\Omega_1}{2}+\arcsin\eta.
$$

Omit the last term if $\rho\ge1$ and $h_D\ge2\sqrt\rho/(1+\rho)$ by (8) of Note 28, as in § 33.4. The right side of the height test decreases for $\rho\ge1$. If the computed upper bound $\Theta$ is nonpositive the box is impossible. For $0<\Theta<1$ we can increase our lower bound for $\rho$ using

$$
\rho=y+\sin\varphi\cot\theta\ge y+\sin\varphi\,\frac{1-\Theta^2/2}{\Theta}.
$$

## 4. The decisive length test

In this section let $u_-,u_+,v_-,v_+$ be box endpoints, $A$ an upper bound on $a$, $R$ a lower bound on $\rho$, $g_-=e-z_+$ and $w=R v_-$. The exact identity for $UY$ in (3) of Note 33 requires

$$
F=\frac{p-u}{\rho v-u}-\frac{\chi}{1+\chi}-\frac eL\ge0,\qquad
\chi=\frac{g(1-u/r)}{v-g}-\frac{u(1-p/r)}{W(1+\sigma)}\ge0,\qquad
W=(\rho q-p)\frac{b-v}{b-q}. \tag{4}
$$

Here $\sigma\ge0$ and $\lambda=gW(1+\sigma)/(p(v-g))<1$. Begin with $r_+=A$. In the refined test require $w>2$, $D\ge0$ from (2) and $0<g_-<v_+$. If $g_-\ge v_+$ the box is impossible. By monotonicity in $q,b$ as in [§ 29.3](29-curvature-boundary.md),

$$
W\ge W_0(p)=\big(R(v_-+D)-p\big)\frac{1-v_-}{1-v_--D}\ge w-p.
$$

Indeed after setting $b=1$ and $q=v+D$, both factors increase weakly with $v$. If $W_0(A)>R(v_+-g_-)$, then $W>\rho(v-g)$ because the bound divided by $R$ increases with $R$. Hence $\lambda/g>\rho/p$, and $m_0>0$ in (4) of Note 33. For the projected length $D_0$ of $ST$ we get

$$
e-\frac{1-u_-/A}{r_*}\le D_0\le(d_0-r)\max(1,q/d_0)\le1-r/a.
$$

The upper bound uses $r\le d_0\le a\le1$ and $q\le1$. Thus we may take $r_+=A(1-\max(0,e-(1-u_-/A)/r_*))$ using a lower bound for $r_*$.

With either cap set $p_+=r_+-e/(1+\eta_+)$ using an upper bound $\eta_+$. Necessarily $p_+>u_-$. For $w>u_-$ the simple test is

$$
(p_+-u_-)L_+\ge e(w-u_-).
$$

For $p_+<w$ this follows by decreasing $u$ in the first fraction of (4), and for $p_+\ge w$ it follows from $L_+\ge L\ge e$.

In the refined test put $G=g_-/(v_+-g_-)$ and use

$$
X(r,p,u)=G(1-u/r)-\frac{u(1-p/r)}{W_0(p)},\qquad
X_+=\max(0,X(r_+,p_+,u_+)).
$$

A necessary condition is

$$
\frac{p_+-u_-}{w-u_-}-\frac{X_+}{1+X_+}\ge\frac e{L_+}. \tag{5}
$$

To verify the order of substitutions, first replace $\rho v$ by $w$ in (4) and $\chi$ by the positive part of $X(r,p,u)$. This increases the upper estimate for $F$. For the original $p$ we have $G\le p/W_0(p)$ by $\lambda<1$, hence $\partial X/\partial r=u(G-p/W_0(p))/r^2\le0$. Increase $r$ to $r_+$. Now increase $p$ to $p_+$, since

$$
\frac{\partial X}{\partial p}\le\frac{u}{r_+ W_0(p)}
\le\frac{u}{r_+(w-p)}\le\frac1{w-u}.
$$

The last step uses $u\le p\le r_+\le1$ and monotonicity of $x(w-x)$ on $[0,1]$ for $w>2$. Taking the positive part and then $x/(1+x)$ cannot increase a positive slope. Finally use $u_-$ in the first fraction and $u_+$ in $X$, both decreasing in $u$. This proves (5).

## 5. Reproduction

For the first strip split $1000s$ at $5,10,25$ and $10\Lambda$ at $10,15,20,25,30,40,\ldots,150$. For the second strip use $25,35,50,65,80,100$ and $10,15,20,25,30,40,50,60,70$, respectively. All intervals are closed.

The [program](../../experiments/evolution/check_near.py) rounds outwards on a grid of $10^{-10}$. It uses integer square roots and a rational enclosure of $\pi$ from [exclude_dr.py](../../experiments/evolution/exclude_dr.py). For $0\le x\le1$ use the tangent bounds

$$
\max(x,\pi/4+\sqrt2\,x-1,\pi/3+2x-\sqrt3)\le\arcsin x
\le\min(\pi/2,x/\sqrt{1-x^2}),
\qquad
\varphi\le2\sqrt{(1-y)/(1+y)} .
$$

At $x=1$ use just $\pi/2$ for the upper bound. Each box gets up to five rounds of necessary conditions. If no contradiction follows, bisect a longest side. Failure to resolve a box stops the check with an error. For each rectangle the program checks that the volumes of the rejected boxes add up to twice the volume of the original cube, counting both signs of $y$.

Run from the root with assertions enabled.

~~~sh
python -B -m experiments.evolution.check_near
python -B -m unittest -v experiments.evolution.test_near
~~~

The first strip has 32 rectangles and 150,074 rejected leaves at maximum depth 22. The second has 40 rectangles and 219,096 rejected leaves at maximum depth 24. No boxes remain in either strip, proving (1).
