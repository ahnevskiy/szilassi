# 38. Closing the intermediate range with three short edges

**English** · [Русский](../38-curvature-middle.md) · [All notes](../../README.md)

28 December 2026 · [Step 08.5](../research-map.html#8.5) · [Projection](37-curvature-projection.md) · [Verification](../../experiments/evolution/check_middle.py) · [Global result](39-curvature-supremum.md)

Use the strict class of [Note 34](34-curvature-separation.md), with diameter one, minimum edge length $e=1/50$ and volume at least $1/100$. We do not use a minimum area in this note. In the labelling with $k\le1$, with $\lambda=\Delta/.06$, $n=1/(1+r)$ and $r=r_*$ as in [Note 31](31-curvature-global.md), we obtain the following bound on the union of two ranges

$$
\left.
\begin{array}{ll}
.005\le s\le.1, & r\le20\\
 .025\le s\le.1, & 7\le\lambda\le15
\end{array}
\right\}
\quad\Longrightarrow\quad
\mathcal C<c_0=.997954166954 .
$$

Suppose $\mathcal C\ge c_0$. As in Note 34 this implies $r>0$, $t<3/8$ and $R=(K_P+K_Q)/K_0\le\theta H$ for $\theta=.74$, $K_0=2\cdot .06e/\rho$, $\rho=\sqrt3/2$. Apply the tests of Note 34 at this value of $\theta$ first. The additional tests below use the same six coordinates $(\lambda,t,b,d,s,n)$. In vertex names $R$ continues to denote the endpoint of $PR$.

## 1. Coupling the edges $AP$, $PR$ and $UY$

Use the notation of Notes 31 and 34. On a box let $S,T,W_+$ bound $s,t,W$ from above, and let $n_-,m_-$ bound $n,1/\lambda$ from below. We may try a smaller $W_+$ on the part of the box where $W\le W_+$. Write $z,a_*,z_0$ for the lower bounds on $\alpha\beta,\alpha,ZW$ in § 31.2.

**Volume.** Apply the following tests when $m_->S+(1-S)T$. Then $S<1$ and

$$
\mu=\frac{m_- -S}{1-S}>T,\qquad
\alpha_u\beta_u\ge\mu,\qquad
\alpha\ge a_-=\max\{a_*,\mu/(1-e)\}.
$$

Indeed §§ 19.3–4 give $m_-\le s+(1-s)\max(\alpha_u\beta_u,t)$. Replacing $s$ by $S$ increases the right side. Also $\alpha_u\le\alpha$ and $\beta_u\le\beta<a_0/t\le1-e$ by § 24.2.

**The two edges at $P$.** Write $\mathcal A(q)=f(q)/(1+f(q))$, $q_R=q(R)\in(u,v)$, $c=1-\mathcal A(u)$ and $c_R=1-\mathcal A(q_R)$. At $R$ the equations of planes 0 and 3 give $1-c_R=q_R/(q_R+\ell)\ge\alpha_u$. Since $f$ decreases, $c\le c_R$. With $y=C-D$ we have

$$
P-R=(c_R-c)w+\big[cs-c_R(v-q_R)\big]y,\qquad
0\le cs-c_R(v-q_R)\le cs .
$$

Indeed $(v-q)/(1+f(q))=(1-a_0)(v-q)/(1+r(v-q))$ increases with $v-q$. Thus $e\le|PR|\le(c_R-c)W+cs$. Also $e\le|AP|=c\,|A-W(u)|\le c(W+s)$ and $c=(1-a_0)/(1+sr)$. Put

$$
W'=\max(W_+,S),\qquad
c_{\min}=\max\left\{\frac{e}{W'+S},
\frac{[1-(1-e)T]\,n_-}{n_-+S(1-n_-)}\right\}.
$$

Then $c\ge c_{\min}$ and $e\le c_RW'-(W'-S)c_{\min}$. Consequently

$$
\alpha_u\le A_+=1-\frac{e+(W'-S)c_{\min}}{W'},\qquad
\mu\le (1-e)A_+,\qquad
\beta\ge B_-=\max\{z,\mu/A_+\}.
$$

Test the middle inequality before dividing by $A_+$. These implications use $\beta\ge\beta_u$ and $\beta\ge\alpha\beta$.

**The edge $UY$.** Take $f_1,f_2$ as in § 31.2 and put $\delta_Y=a_0-Z$, $D_+=(1-e)T-z_0/W_+$. We have $0<\delta_Y\le D_+$. Retain the second denominator in (4) of Note 31 and use $k\le t\le T$. Independently, bound the affine parameter difference by $a_U/\alpha$ as in § 24.2. With $M=|\alpha w-\beta x|$ the two bounds give

$$
\begin{aligned}
L_1&=t-(1-k)\delta_Y\le T-(1-T)\delta_Y,\\
e&\le |UY|\le
\frac{M}{\alpha-t\beta}\min\left\{
\frac{\delta_Y\alpha(1-\beta)}{\alpha-L_1\beta},
\,T(1-e-\beta)\right\}.
\end{aligned}
$$

If $\alpha\ge\beta$, then $M\le f_1\alpha$ and $\alpha-L_1\beta\ge\alpha(1-T)(1+\delta_Y)$ since $L_1\ge0$. Both inequalities below are necessary, using monotonicity of $\delta_Y/(1+\delta_Y)$.

$$
e(1-T)^2(1+D_+)\le D_+f_1(1-B_-),\qquad
e(1-T)\le Tf_1(1-e-B_-).
$$

If $\alpha<\beta$, then $M\le f_2\beta$, $\beta\ge\sqrt z$ and $\alpha-L_1\beta\ge\alpha-T+(1-T)\delta_Y$. For $h\in\{1,1-e\}$ let $b_h=\max(h/2,\sqrt z,B_-)$. The quadratic $\beta(h-\beta)$ is at most $b_h(h-b_h)$. Both inequalities below are necessary whenever $a_->T$.

$$
\begin{aligned}
e(a_- -T)\big[a_- -T+(1-T)D_+\big]&\le D_+ f_2 a_-\, b_1(1-b_1),\\
e(a_- -T)&\le Tf_2 b_{1-e}(1-e-b_{1-e}).
\end{aligned}
$$

In the first bound, $\alpha/(\alpha-T)$ decreases with $\alpha$ and $\delta_Y/[\alpha-T+(1-T)\delta_Y]$ decreases with $\alpha$ and increases with $\delta_Y$. These monotonicities justify the endpoint substitutions even though $D_+$ and $a_-$ occur on both sides. A box is discarded by these alternatives only after both orders of $\alpha,\beta$ have been excluded.

We also retain the direct test combining $AP$ with $ED$. Since $a_0\ge Z\ge z_0/W_+$, upper bounds $W_+,S,n_+$ and a lower bound $s_-$ give

$$
 e\,[n_++s_-(1-n_+)]W_+\le (W_++S)n_+(W_+-z_0).
$$

## 2. Carrying the length bounds into the angular estimate

Use the notation of § 31.1. From $B'=w\times x$, $D'=x\times(C-D)$ and $|B'\times D'|=\Delta X$ we have

$$
 \max(\rho b,\rho d,D_1-A_0)\le X\le X_+=\min(1,\rho^2 b_+d_+/\Delta_-).
$$

Here $D_1-A_0$ comes from $|BD|\le X+1-v$. The subscripts $-,+$ indicate bounds on the box. Set $c_1=\max(d_+,2T)$. Take $P_2,P_3$ from (7) of Note 31 and $P_1=\lambda^2 s/[b\min(1,b+s/\rho)]$ from Note 34. Write $P_0$ for the larger of their sum and the lower bound (4) of Note 34, using the same $P_1$. For the latter, bound the quotient $|F|/[\rho(1+sr)]$ by the maximum over $j=n_-,n_+$ of

$$
\frac{(d_++T)j+b_+(1-j)}{j+s_-(1-j)} .
$$

The numerator bounds $|jF|/\rho$ when $n=j$. This ratio of affine functions has positive denominator throughout. By (8) of Note 31 and the refinement following (4) of Note 34,

$$
\begin{aligned}
 P_{\rm base}&=\max\{P_1+P_3+(1-2T/c_1)P_2,\ (1-2T/c_1)P_0\},\\
 \theta H_+&\ge P_{\rm base}+\frac{50\lambda t}{c_1 L},\\
 L&=|(1-t)x+t(x-w)|\le (1-T)X+T.
\end{aligned}
$$

The last line uses $|x-w|\le1$ and $X\le1$. A positive upper bound $G$ on $\theta H_+-P_{\rm base}$ gives $L\ge\ell_-=50\lambda_-t_-/(c_1G)$ and $X\ge(\ell_--T)/(1-T)$. Reject the box if no positive slack is possible or either length exceeds its upper bound.

Start with $L_+=1$, $f_1=f_2=1$ and (6) of Note 31 for $H_+$. Whenever § 1 rules out $W\le W_+$, use (11) of Note 31 if its strict projection test passes. In its last inequality use $X_+^2$ in place of one, since $L^2=X^2+t^2W^2-2t\,x\cdot w$. Keep the best bounds so far and repeat with the next $W_+$ on the grid of Note 34, ending at one. Failure to rule out a partial range of $W$ leads to subdivision.

## 3. Integer verification

Use the starting box of Note 34 with the restrictions in the claim. Endpoints are multiples of $1/N$, $N=10^8$. In particular $n\ge1/21$ is covered starting at $\lfloor N/21\rfloor/N$. Lower bounds are rounded down and upper bounds up. The code adds one unit to the floored slack before division. On the first test of § 1, use the lower bound on $1/\lambda$ and skip these refinements when the rounded $\mu$ is zero or $a_-\le T$.

~~~sh
python -B -m unittest -v experiments.evolution.test_middle
python -B -m experiments.evolution.check_middle
~~~

Each split uses two closed children sharing the cutting hyperplane. Each leaf must have a positive exclusion code. The verifier also checks the sum of their six-dimensional volumes. Columns below are $1000s$ endpoints, leaf count and maximum depth.

~~~text
 5   25    82471   39
25   45   183327   39
45   65   189438   39
65   80   141126   39
80  100   141149   39
~~~

The 737,511 leaves exclude the stated ranges. Together with [Note 37](37-curvature-projection.md) this gives $\mathcal C<c_0$ on the entire closed interval $.005\le s\le.1$. The argument uses computer assistance and awaits external review.
