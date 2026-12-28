# 33. An explicit strip near boundaries C and D

**English** · [Русский](../33-curvature-transfer.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Sections](19-curvature-slices.md) · [Angle bound](28-curvature-candidates.md) · [Boundary D](29-curvature-boundary.md) · [Verification](../../experiments/evolution/check_transfer.py)

Consider strict Szilassi realizations of diameter one with thresholds $e=1/50$ for edges and $1/100$ for face areas and volume. Write $s$ for the difference between the parameters of the two planes through edge $AB$ in note 19. This quantity is dimensionless, and $s$ is invariant under the reversal of labels.

**Claim with an internal computer check.** For $0<s\le 0.005$ we have $\mathcal C<C_*$, where $C_*$ is the [limiting value of note 17](17-curvature-peak.md). More precisely,

$$
\boxed{\quad 0<s\le 0.001,\quad \mathcal C\ge c_0=0.997954166954
\quad\Longrightarrow\quad
\frac{\mathcal C}{1-\mathcal C}\le
\frac{C_*}{1-C_*}\exp(-s/2).\quad} \tag{1}
$$

On the rest of the strip $0.001\le s\le0.005$ we get $\mathcal C<c_0$. All shapes and all sets of active constraints are allowed in the strip. Consequently, a strict counterexample to global optimality of $C_*$ would require $s>0.005$. A limit of a maximizing sequence cannot have $0<s<0.005$. Notes 15 and 29 treat $s=0$. The argument awaits external review.

**Strategy.** Associate parameters of note 29 with a strict model. The change relaxes the metric thresholds slightly but also removes a whole term in the angular defect. Bound both changes linearly in $s$. Finally optimize over a larger set whose coordinates need not correspond to a polyhedron.

## 1. Coordinates in the section plane

Use the labelling with $k\le1$ of note 19. To reserve $u,v$ for the distances of note 29, denote the original values of $q_{\rm old}=d_V/(c_V+d_V)$ on planes 1 and 4 by $U_0,V_0$. In barycentric coordinates $a_V,b_V,c_V,d_V$ the other three planes we need have equations

$$
F_0:a_V+k b_V=\gamma c_V+\delta d_V,\qquad
F_3:d_V=\ell a_V+m b_V,\qquad F_6:c_V=i a_V+j b_V.
$$

Until we pass to the relaxation assume $0<s\le .005$ and $\mathcal C\ge c_0$. Let $H$ be the sum of the defects at the hull vertices, $K=K_P+K_Q$ and $\Delta$ six times the volume of the hull. By [§ 28.3](28-curvature-candidates.md) and (7) of note 19,

$$
\begin{gathered}
s=V_0-U_0,\quad z=1-V_0,\quad f(j_0)=\gamma(1-j_0)+\delta j_0,\qquad
r_*=\frac{\gamma-\delta}{1+f(V_0)}>0,\\
t=\frac{k+f(V_0)}{1+f(V_0)}<3/8,\quad
\kappa=\frac{c_0}{1-c_0},\quad K\le H/\kappa<.0516,\quad
\Delta t\le K\sqrt3/4<.0224 .
\end{gathered}
$$

Set $O=zC+V_0D$, $\mathbf x=B-O$, $\mathbf w=A-O$, $\mathbf d=C-D$. Keep the tetrahedron $A'=B,B'=A,C'=O,D'=C$ and project along $\mathbf d$ onto $ABO$. Write

$$
a=|\mathbf x|,\ b=|\mathbf w|,\ c=V_0|\mathbf d|,\quad
\varphi=\angle(\mathbf x,\mathbf w),\quad y=\cos\varphi,\qquad
A_j=\frac{f(j)}{1+f(j)},\quad B_j=\frac{f(j)}{k+f(j)} .
$$

The subscripts in $A_j,B_j$ are values of $q_{\rm old}$. Let $r_0=q_{\rm old}(R),\ \sigma_0=q_{\rm old}(S)$, both between $U_0,V_0$. Define

$$
\begin{aligned}
&\alpha=\frac{V_0}{V_0+\ell},\quad \beta=\frac{V_0}{V_0+m},\quad
\widehat\alpha=\frac{z}{z+i},\quad\widehat\beta=\frac{z}{z+j},\\
&u=a\beta,\quad v=b\alpha,\quad g=b\widehat\alpha,\quad K_0=a\widehat\beta,\\
&p=a B_{V_0},\quad r=a B_{\sigma_0},\quad q=b A_{U_0},\qquad \rho=\frac{a}{bt}.
\end{aligned}
$$

In coordinates on the unit rays of $\mathbf x,\mathbf w$ the trace of plane 3 joins $(u,0),(0,v)$ and that of plane 6 joins $(K_0,0),(0,g)$. Section 19.4 and the ordering in § 15.2 give $0<u<K_0<p<r<a$, $0<g<v<b$. The points $(p,0),(r,0),(0,q)$ are the projections of $Q,S,P$, respectively.

## 2. Two short edges

Introduce the parameters in formulas (3)–(5) of note 29. Here $\lambda<1$ because $\delta>0$.

$$
\begin{aligned}
&r_*s=\frac{q-p/\rho}{b-q},\qquad
\lambda=\frac{(\gamma-\delta)z}{f(V_0)},\qquad
W=(\rho q-p)\frac{b-v}{b-q},\\
&1+\sigma=\frac{V_0 i-z\ell}{s\ell}>\frac{1}{U_0},\quad
\lambda=\frac{g W(1+\sigma)}{p(v-g)},\qquad
\frac1{K_0}=\frac1r+\frac{1/p-1/r}{\lambda}.
\end{aligned} \tag{2}
$$

These are direct substitutions using $j=k(1-\sigma_0)/f(\sigma_0)$ and $i>\ell(1-U_0)/U_0$. Both $U,Y$ lie on the trace of plane 3. The second coordinate of $U$ is larger by § 19.4. The trace of plane 0 has equation $X+\rho Y_1=p$ in the same coordinates. The fractions of the segment from $(u,0)$ up to $U,Y$ are $(p-u)/(\rho v-u)$ and $\chi/(1+\chi)$ respectively. Thus

$$
\begin{gathered}
L=\sqrt{u^2+v^2-2uvy},\qquad
\chi=\frac{g(1-u/K_0)}{v-g},\\
F=\frac{p-u}{\rho v-u}-\frac{\chi}{1+\chi}-\frac{e}{L}
=\frac{|UY|-e}{L}\ge0 .
\end{gathered} \tag{3}
$$

The length in (3) is exact. For $ST$ first take just the projected length $D_0$. Define

$$
d_0=a B_{U_0}=a-\frac{(a-p)a(b-q)}{q(b\rho-p)+(a-p)(b-q)},\qquad
m_0=\frac{\lambda/g-\rho/p}{1-\lambda}.
$$

The projection of $T$ has coordinates $(X,Y_1)$ satisfying $X/d_0+Y_1/q=1,\ X=r(1+m_0Y_1)$. The first equality follows from $F_0$ at $q_{\rm old}=U_0$. For the second write the point as $O+X\mathbf x/a+Y_1\mathbf w/b+Z\mathbf d$. On the line $F_0\cap F_6$,

$$
r_* Z=Y_1/b+t(X-p)/a,\qquad
Z=(z+j)X/a+(z+i)Y_1/b-z .
$$

Eliminate $Z$ and use the fact that the projected line passes through the projection of $S$. For $m_0\ge0$ this gives

$$
D_0=(d_0-r)\frac{\sqrt{1+2yrm_0+r^2m_0^2}}{d_0/q+rm_0},\qquad
|D_0-|ST||\le Z_T-Z_S\le\min\{s,(1-r/a)/r_*\}. \tag{4}
$$

Indeed $X\ge r$, $Y_1\ge0$, $X/a+Y_1/b\le1$ and $0\le Z_T,Z_S\le s$. Subtract the first equations for $Z_T,Z_S$. For $m_0<0$ the first cover uses only $r\le a$.

## 3. Bounds before the first cover

Let $h_D$ be the height of $D'$ above the section plane. Six times the volume of the tetrahedron with vertices $O,D',(u,0),(0,v)$ equals

$$
J=uv\sin\varphi\,h_D=V_0\alpha\beta\Delta .
$$

In (4) of note 19 the lower intercepts of plane 3 do not exceed $\alpha,\beta$, so

$$
.06\le J+\Delta\big[s(1-\alpha\beta)+z\widehat\alpha\widehat\beta\big],
\qquad \widehat\alpha\widehat\beta\le t. \tag{5}
$$

The second coordinates of $P,R$ are $q,b A_{r_0}$, and their third coordinates are in $[0,s]$. Consequently $e\le|PR|\le A_{U_0}-A_{V_0}+s$. Since $A_{U_0}-A_{V_0}=s r_* /(1+f(U_0))$, we have

$$
s r_*\ge e-s,\qquad z=\lambda pt/(a r_*)\le t s/(e-s)\le.125,\qquad
J\ge .06-s-.0224\,t s/(e-s)\ge.0522 .
$$

Here $\Delta\le1$. Also $U_0\ge.87$. The third coordinate $Z_P=s(1-q/b)$ exceeds $Z_R=(V_0-r_0)(1-A_{r_0})$ since $(V_0-j_0)/(1+f(j_0))$ decreases. Using $A_{r_0}=r_0/(r_0+\ell)$ gives $Z_R=(V_0+\ell)(\alpha-A_{r_0})$ and $\alpha-A_{r_0}\le s(1-\alpha)/U_0$. Hence

$$
e\le |PR|
\le q-v+s(1-q/b)+(b-V_0-\ell)(\alpha-A_{r_0}).
$$

In particular $q-v\ge e-2s/U_0>0$. Using $q\ge v$ and $b-V_0-\ell\le z$ gives the second bound in

$$
\begin{gathered}
g\ge e-z,\qquad q-v\ge e-s(1-v)(1+z/U_0),\\
|AP|=(b-q)|\mathbf w-s\mathbf d|/b,\qquad
|QS|=(r-p)|\mathbf x+(t/r_*)\mathbf d|/a .
\end{gathered} \tag{6}
$$

The first follows from the length $ED$, and the identities from the coordinates and (2).

Put

$$
\theta=\angle(\mathbf x,\mathbf x-t\mathbf w),\qquad
\cot\theta=\frac{\rho-y}{\sin\varphi},\qquad
w=\rho v,\qquad
\eta=\frac{t}{a r_*}=\frac{s(b-q)}{b(\rho q-p)} .
$$

Since $\Delta t=Ja^2/(u V_0 w)$, we have $u<p\le a\le .0224w/J<.43w$. Thus $z=\lambda p\eta\le .43s/.57<.755s$. Returning to (5) gives

$$
J\ge .06-s-.0224\cdot .755s>.0549,\qquad
a<.409w,\qquad z<.70s(1-v).
$$

The last step uses $(b-q)/b\le1-v$. Now $u,v>.0549$, $U_0\ge1-1.70s$ and $q-v\ge e-s\ge.015$ by (6). Likewise $b-q,r-p\ge e-s$ since $0\le Z_P,Z_S\le s$.

### Angles

Let $H_D$ be expression (2) of note 29 for the primed tetrahedron and lengths $u,v$. In its notation $\psi_A+\psi_B\ge\varphi$, $\psi_A+\omega_E<\pi$, $\psi_B+\omega_S<\pi$, so $9<3\pi<H_D\le6\pi$.

Two rays at $Q$ have directions $\mathbf x$ and $\mathbf x+(t/r_*)\mathbf d$, and the third has direction $t\mathbf w-\mathbf x$ by [§ 16.1](16-curvature-cones.md). The angle between the first two is at most $\arcsin\eta$ since $|\mathbf d|\le1$. Here $w>.0549/.409>.134$ and $\eta\le s/(.591w)<.064$. By the triangle inequality for angles,

$$
K_Q\ge2\theta-2\arcsin\eta,\qquad u\arcsin\eta\le1.003u\eta<.70s .
$$

Since $\sin\theta\ge v\sin\varphi/(w+v)$,

$$
.0549<J\le u\theta(w+1)
\le (.0258\cdot .409w+.70s)(w+1).
$$

Thus $w>1.6$ and $\theta\le.0258+1.003s/(.591w)<.0312$.

Compare $H$ with $H_D$. At $A,B$ the sums of angles are at least twice the angles of triangle $ABO$ at the same vertices, using edges $AB,AE$ and $BA,BQ$. At $C=D'$ the three rays point exactly towards $O,(u,0),(0,v)$ because $R,G$ lie on the corresponding lines of plane 3. At $D$ the directions are $\mathbf d,\mathbf w+(z+i)\mathbf d,\mathbf x+(z+j)\mathbf d$. The last two deviate from $\mathbf w,\mathbf x$ by at most $\arcsin(z/g),\arcsin(z/K_0)$ respectively. Each ray occurs in two angles. Hence

$$
H\le H_D+2\arcsin(z/g)+2\arcsin(z/K_0) \le H_D+162z. \tag{7}
$$

The last step uses $g\ge.0165$, $K_0>u>.0549$ and $\arcsin x\le x/\sqrt{1-x^2}$. In all subsequent refinements of (7) we use the intermediate bound $H-H_D\le 2.05z(1/g+1/K_0)$. For now we get $2\kappa\theta\le H_D+1141\eta$ since $z\le p\eta$. Using $\theta\cot\theta\ge1-\theta^2/2$ and

$$
\frac{\cot\theta}{w}=\frac{1-vy/w}{v\sin\varphi}
\le (1+v/1.6)\frac{u h_D}{J},\qquad u h_D\le a\sqrt{1-a^2/4}\le\sqrt3/2 ,
$$

gives a bound increasing with $v$ on the interval in question,

$$
H_D\cot\theta\ge2\kappa(1-.0312^2/2)-
\frac{1141\cdot .867s}{.591\cdot .0549}(.985-v)(1+v/1.6).
$$

The height bound follows because $A',C'$ at distance $a$ both lie in the disc of radius $\sqrt{1-h_D^2}$ centered at the orthogonal projection of $D'$.

## 4. Successive covers

Use the [check of note 29](../../experiments/evolution/screen_d.py) with variable constants. For a lower bound $J\ge w_0$ define $h_{w_0}=w_0/(uv\sin\varphi)\le h_D$. For each cover start afresh from

$$
(u,v,h_{w_0})\in[w_0,1-e_0]\times[w_0,1-2e_0]\times[w_0,1].
$$

Here $e_0$ bounds $r-p,q-v,b-q$ from below, and also $D_0$ when $m_0\ge0$. Thus $a-u\ge e_0$ and $b-v\ge2e_0$. Separate lower bounds are used for $g$ and $H_D\cot\theta$. In (3) we always keep $e=.02$. The rejection rules in § 29.3 still apply. If a cell gives a lower bound at most 2 on $\rho v$, the test using derivatives in $r,p$ is skipped. To test $m_0\ge0$ we use the sufficient condition $W_0>\rho(v-e_0)$ from that note since $g\ge e_0$.

We also need a bound on one term of $K_P$ in [§ 24.3](24-curvature-bound.md). The determinant formula, the inscribed tetrahedron bound and $|B'_{V_0}|\ge\Delta\ge .06$ give

$$
\Omega_1\ge \frac{s\Delta^2}{2|B'_{U_0}||B'_{V_0}|(\sqrt3/2)}
\ge \frac{s h_D^2}{\sqrt3(1+s/.06)}. \tag{8}
$$

Here $B'_j=(A-W(j))\times(B-W(j))$, $W(j)=(1-j)C+jD$, so $|B'_{U_0}-B'_{V_0}|\le s$ and $\Delta/|B'_{V_0}|=h_D/V_0$. We will use (8) of note 28. There $T_0=1/\rho$ and $H_1\ge h_D/c\ge h_D$, so $\rho\ge1$ and $h_D\ge2\sqrt{\rho}/(1+\rho)$ imply $K\ge 2\theta+\Omega_1$.

### First cover

Take $w_0=.0549$ throughout. Restrict the initial domain as in the table, whose last three columns are lower bounds.

| $v$ | $h_{w_0}$ | $e_0$ | $g$ | $H_D\cot\theta$ |
|---|---|---|---|---|
| $\le.4$ | $\le.715$ | .015 | .0165 | 825 |
| $\le.4$ | $\ge.715$ | .015 | .0165 | 975.4 |
| $[.4,.6]$ | $[0,1]$ | .015 | .0179 | 861 |
| $[.6,.8]$ | $[0,1]$ | .015 | .0186 | 891 |
| $\ge.8$ | $[0,1]$ | .0178 | .0193 | 931 |

Two entries use improvements on § 3.

* In row 2 use $\rho=y+\sin\varphi\cot\theta$ and $u h_D\le.867$ to get $\rho\ge-1+825\cdot .0549/(.4\cdot .867\cdot 6\pi)>5.9$. Hence $K\ge2\theta+\Omega_1\ge2\theta+.27s$ and $H\le H_D+162\cdot .70s$. It follows that $H_D/(2\theta)\ge\kappa$. Since $H_D\le6\pi$, we have $\theta\le3\pi/\kappa<.0194$, giving $H_D\cot\theta>975.4$.
* In the last row $1/(s r_*)\le(1-q)/(.591v)\le .185/(.591\cdot .8)<.44$. When $m_0\ge0$ this gives $D_0\ge e-.44s$ by (4). The same bound on the other three lengths follows from (6) since $b>.8$ and $\eta\le s/(.591\cdot1.6)$.

Each row excludes $y\le0$, then gives for $y>0$

$$
a>.88,\qquad .22<u<.65,\qquad .84<v\le.9644,\qquad .64<h_{w_0}<.91.
$$

### Second cover

This gives $y>.88$, $\rho>5$, $q>.855$, $s r_*>4.5$, $\eta<.045s$ and $z<.045s$. By (7), (8) we have $H\le H_D+6s$ and $K\ge K_Q+\Omega_1\ge2\theta-.092s+.21s$. Again $H_D/(2\theta)\ge\kappa$. In (4) use $r>u>.22$ and $(1-r/a)/r_*<.78s/4.5$. By (6) all four lengths now admit the bound $e-.18s$. In (5) we have $\alpha\beta>.1848$ and

$$
.06\le J\left(1+\frac{s(1-\alpha\beta)+zt}{V_0\alpha\beta}\right),
\qquad J\ge .06-.275s.
$$

Thus with $e_0=.0191$, $w_0=.058625$, $g\ge.019775$ and $H_D\cot\theta\ge975.4$ we obtain

$$
a>.96,\qquad .30<u<.50,\qquad .92<v\le.9618,\qquad .78<h_{w_0}<.88 .
$$

### Third cover

Now $y>.96$, $\rho>8$, $q>.9391$, $b>.9582$, $s r_*>13$ and $\eta<.0095s$. Hence $H\le H_D+1.05s$ and $K\ge2\theta+.323s$. Thus $2\kappa\theta\le H_D-(.323\kappa-1.05)s$, and since $H_D\le6\pi$,

$$
H_D\cot\theta\ge
975.4\left(1+\frac{(.323\kappa-1.05)s}{6\pi}\right)>975.4+8000s.
$$

For $q-v$ use the exact relations

$$
|PR|=(A_{U_0}-A_{r_0})|\mathbf w+\mathbf d/r_*|,\qquad
\alpha-A_{r_0}=\frac{A_{r_0}-A_{V_0}}{r_*(V_0+\ell)} .
$$

The first follows from $F_0$ at $b_V=0$ and the second from $A_{r_0}=r_0/(r_0+\ell)$. By (2),

$$
q-v\ge e-\frac{e}{b r_*}-\frac{s(b-q)}{V_0+\ell}>e-.065s .
$$

For the other three lengths use (4), (6), and for the volume use (5) with $\alpha\beta>.276$. Split $10^6s$ at $0,1000,2000,3500,5000$. On each closed interval $[s_-,s_+]$ in the original scale take

$$
e_0=e-.065s_+,\quad w_0=.06-.17s_+,\quad g\ge e-.0095s_+,\quad H_D\cot\theta\ge975.4+8000s_-.
$$

The resulting bounds are

$$
a>.99,\quad .33<u<.46,\quad .941<v\le1-2e_0,\quad .82<h_{w_0}<.87 .
$$

For the last three intervals the refined test of § 29.3 excludes the entire resulting box. Here $b>.941+2(.02-.065\cdot.005)>.9798$, so $1-b^2/4<.76$ and the coefficient $.684$ remains valid. This proves $\mathcal C<c_0$ for $.001\le s\le.005$.

## 5. Angular gain and metric losses

It remains to consider $0<s\le .001$. The third cover gives $y>.96,\rho>8$, $q>.95953$, $b>.97906$, $s r_*>20$, $\eta<.007s$ and $z<.007s$. Thus $H\le H_D+.8s$ by (7). Now apply (8) of note 28. There $T_0=1/\rho<1/8$ and $H_1\ge h_D/c>.82>2\sqrt8/9$. Consequently $\Omega_2+K_Q$ is bounded below by $2\theta$ itself. With (8) of the present note,

$$
K\ge 2\theta+.38s,\qquad
\log(H/K)\le \log\!\left(\frac{H_D}{2\theta}\right)-9.5s. \tag{9}
$$

Indeed $2\theta<.0388$ and $H_D>9$, and $x/(1+x)\le\log(1+x)\le x$ for $x\ge0$.

We use the following thresholds in the remaining steps

$$
\begin{gathered}
e_s=.02-.045s,\qquad g_s=.02-.007s,\qquad w_s=.06-.16s,\\
D_0,\ r-p,\ q-v,\ b-q\ \ge e_s,\qquad
g\ge g_s,\qquad J\ge w_s,\qquad F\ge0 . \tag{10}
\end{gathered}
$$

For volume it suffices to use (5) with $\alpha\beta>.3102$. The bound for $g$ follows from (6). For $D_0$ use (4) since $r>u>.33$ and $m_0>0$ by (2) and $W/\rho>(.95953-1/8)(1+.01953/.04047)>v-g$. For $r-p,b-q$ substitute the exact lengths $QS,AP$ from (6).

For $q-v$ reuse the estimate before the third cover. The loss is at most $s(.02/(.97906\cdot20)+.04047/(1-.007s))<.045s$.

Equation (3) retains the full threshold $e$. This proof does not require transporting the face area bounds.

## 6. Optimization with relaxed constraints

Now $s\in[0,.001]$ is an independent variable. Consider the function

$$
\mathcal L=\log\!\left(\frac{H_D}{2\theta}\right)-9s .
$$

Replace the coordinates in §§ 1–2 with the following independent data in the notation of [§ 29.4](29-curvature-boundary.md).

* Take $a,b,c,\xi,\zeta,y$ defining a tetrahedron $A'B'C'D'$ with all six distances at most one. The coordinates $\xi,\zeta$ are the projections of $D'-C'$ onto the unit rays towards $A',B'$. Keep $a\ge.99,\ y\ge.96$.
* Take $u,v,p,r,q,g,\rho,\sigma$ with $.33\le u\le.46$, $v\ge.94$, $h_{.05984}\ge.82$, $u\le p$, $r\le a$, $\rho\ge3$, $\sigma\ge0$. As before $J=uv\sin\varphi\,h_D$.
* Retain (10). Compute $W,\lambda,K_0$ in (2) from these data. Require $gW(1+\sigma)\le p(v-g)$, $d_0\ge r$ and $\chi\ge0$. Use (4) for $D_0$, multiplying numerator and denominator by $1-\lambda$ and substituting $(1-\lambda)m_0=\lambda/g-\rho/p$.

This set is compact. In fact the bounds on $J$ keep $\sin\varphi$ and the height away from zero. We have $v\le 1-2e_s$ and $q\le 1-e_s$. Since $W\ge\rho q-p>1$, the inequality on $g W$ bounds $\sigma,\rho$ from above and $v-g$ away from zero. Also,

$$
W\ge \frac{(\rho(v+e_s)-1)(1-v)}{1-v-e_s}>\rho(v-e_s).
$$

For the strict inequality after clearing the denominator it suffices to substitute $\rho=3,v=.94,e_s=.019955$. The difference is $(2\rho e_s-1)(1-v)+\rho e_s(v-e_s)$. It increases with $\rho$, and at $\rho=3$ increases with $v,e_s$. This keeps $\lambda/g-\rho/p$ away from zero and justifies the definition of $D_0$ even at $\lambda=1$.

Every original model satisfying the hypotheses of (1) gives a point of this set. In particular $h_{.05984}\ge h_{.05983}>.82$. We impose no realizability requirement in the reverse direction. It suffices to prove $\mathcal L\le\log(C_* /(1-C_*))$ on the whole set.

### Locating a maximum

Suppose a maximum of $\mathcal L$ is at least $\log\kappa$. Otherwise the desired bound already holds. Since $H_D\le6\pi$, we have $\theta\le3\pi/\kappa<.0194$ and

$$
H_D\cot\theta\ge 2\kappa(1+9s)(1-.0194^2/2)>975.4+8700s .
$$

Split $10^6s$ at $0,10,25,50,100,200,400,1000$ using closed intervals. On each $[s_-,s_+]$ in the original scale take $e_0=e_{s_+}$, $w_0=w_{s_+}$ and the lower bounds $g_{s_+}$ and $975.4+8700s_-$. Throughout, $.82\le h_{w_0}\le h_D\le\sqrt{1-a^2/4}<.87$. Run the last ten covers of note 29. In all three rectangular boxes replace the upper bound $.96$ on $v$ by $1-2e_0$. All other endpoints stay the same.

The refined test of § 29.3 now has $b\ge.94+2e_0>.9798$. This still gives $1-b^2/4<.76$, so the coefficient $.684$ is unchanged. Lower bounds round down and upper bounds round up on the grid $10^{-24}$. In particular each interval uses its own $h_{w_0}$ when bounding the sine.

We obtain $a>.999$, $c>.998$, $p>.9593$, $g<.02008$, $\sigma<.15$, $\rho<13.6$ and excess of the projection sum $\epsilon<.003$ in the notation of note 29. Also,

$$
.373<u<.4,\qquad .959<v\le.96009,\qquad
.8635<h_{w_0}<.8652.
$$

### Why $s=0$

At fixed $y$ use the thirteen local coordinates in § 29.4. Replacing the logarithm of volume by $\log J$ adds a constant. Apply the [interval check](../../experiments/evolution/boundary_d.py) to this enlarged box, with $e_m=.019955$.

$$
\begin{gathered}
b\ge .99891,\quad p\le .96009,\quad
.978955\le q\le.980045,\quad
e_m\le r-p\le .020745,\quad
e_m\le q-v,b-q\le.021045,\\
e_m\le g\le .02008,\quad
|\xi-\zeta|\le .003+.51(1-.99891),\qquad
\sin\varphi=\frac{w_0}{uv h_{w_0}},\qquad .05984\le w_0\le.06 .
\end{gathered}
$$

Here $b\ge v+2e_m$, and $a>q$ and (4) give $r\le a-e_m$. The projection difference uses the derivative of $m_c$ in § 29.3. The check gives $\rho>12.6$, two nonzero pivots in the change of coordinates, $0<\lambda<1,\ \chi>0,\ d_0>r$ and strictly negative signs for all thirteen derivatives. Every auxiliary constraint has slack. In particular $h_{.05984}\ge .8635\cdot .05984/.06>.82$ and $A'B'<1$, since $y>.98$ and $a,b$ are close to one.

If $s>0$, decrease $s$ at unit speed, keeping the **slacks** in all thirteen constraints fixed. The inverse function theorem supplies this local variation within the relaxation. The coordinates $D_0,r-p,q-v,b-q$ increase at rate $.045$, the coordinate $g$ at rate $.007$ and $\log J$ at rate $.16/w_s$. All other coordinates stay fixed. The total loss in $\log(H_D/(2\theta))$ per unit time is less than

$$
.045(2.424+2.317+3.263+2.767)+.007\cdot20.535+
\frac{.16}{.05984}\cdot1.622<5 .
$$

Thus $\mathcal L$ strictly increases due to the term $-9s$, contradicting maximality. At $s=0$ all thresholds in (10) agree with the original ones, and the refined box lies in the relaxation of § 29.4. In particular $.861<h_{.06}<.8652\cdot .06/.0599984<.866$ by the interval $0\le 10^6s\le10$. The bound proved there for that relaxation, before passing to actual limits, gives $\mathcal L\le\log(C_* /(1-C_*))$. Substitution into (9) proves (1).

## 7. Verification

From the root with Python 3.12 assertions enabled, run

~~~sh
python -B -m experiments.evolution.check_transfer
python -B -m unittest -v experiments.evolution.test_boundary_d
~~~

The [first program](../../experiments/evolution/check_transfer.py) checks the rounded constants with rational arithmetic, visits 311,305 nodes across 103 covers and bounds the derivatives on the enlarged box. It also compares the transfer formulas with the vertex coordinates of note 15 on 300 rational inputs. These examples test the formulas without imposing the metric thresholds on the models. The second command repeats checks at the original thresholds of note 29.

[Note 39](39-curvature-supremum.md) gives the exact supremum at the original thresholds and proves nonattainment.
