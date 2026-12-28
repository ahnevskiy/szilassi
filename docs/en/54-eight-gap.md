# 54. The two energy infima are strictly separated

**English** · [Русский](../54-eight-gap.md) · [All notes](../../README.md)

28 December 2026 · [Step 09.6](../research-map.html#9.6) · [Reproduce](../../experiments/curvature9/README.en.md) · Internal checks, awaiting external review

For the two gluing classes in [Note 48](48-eight-hull.md), without size floors and with $E=\sum_v K_v^2$, we obtain

$$
\boxed{\quad \inf_R\frac{E}{4\pi^2}=\frac{38}{7},\qquad
\frac{87}{16}<\inf_M\frac{E}{4\pi^2}\le\frac{61}{11}.\quad}
$$

The first infimum is [Röst–Vígh](52-eight-rv.md). The [half-turn construction](53-eight-mizhaev.md) gives the upper bound for Mizhaev V2. Here we prove the strict lower bound for Mizhaev V2. The difference exceeds $1/112$ in normalized units and $\pi^2/28$ in radians squared. The exact Mizhaev infimum and its attainment remain open.

## Coordinates near the linear bound

Use the signs and vector $g$ of [Note 51](51-eight-identity.md). Let $a$ contain the 56 unsigned spherical areas in units of $2\pi$. For any ordered triple put $t_{ijk}=C_{ijk}a_{ijk}$, including the permutation sign in $C$. Let $U$ select the 24 incident triples in vertex order and $W$ the four auxiliary triples. The identity gives

$$
x=Ua-g/24,\qquad s=Wa=(a_{027},a_{056},a_{136},a_{147})^T\ge0,\qquad
\frac{E}{4\pi^2}-\frac{65}{12}=\|x\|^2+\frac54\|s\|_1 .
$$

Write the 70 quadruple equations of Note 51 as $Aa=b$. The row for an increasing quadruple has entries $\sigma_j=(-1)^j C_{t_j}$ at the triples $t_j$ omitting position $j$, counted from zero. Its right side is $2\sigma_0$ when all signs agree, zero otherwise. Exact elimination gives $\dim\ker A=21$. The equations $Aa_*=b$, $Ua_*=g/24$ have a unique solution $a_*$. Its entries are multiples of $1/24$ and $Wa_*=0$. No geometric realization of this vector is assumed.

Let the columns of $Z,Z_1$ be bases of $\ker A$ and $\ker A\cap\ker W$, of dimensions 21 and 17. Put

$$
D=UZ_1,\qquad R=WZ,\qquad B=Z_1(D^TD)^{-1}D^T,\qquad
H=(Z-BUZ)R^T(RR^T)^{-1}.
$$

The [exact computation](../../experiments/curvature9/energy/gap.py) checks $(BU+HW)Z=Z$. Applying it to $a-a_*\in\ker A$ gives

$$
a=a_*+Bx+Hs .
$$

## A necessary nonlinear condition

Put $D_{ij}=\cos(\angle(n_i,n_j)/2)>0$ for the unit normals and $S(t)=\sin(\pi t)$. Then

$$
\det(n_i,n_j,n_k)=4 D_{ij}D_{ik}D_{jk} S(t_{ijk}).
$$

Indeed rotate the first normal to the north pole. Let $2u,2v$ be the other two polar angles and $\theta$ their oriented longitude difference. The spherical half-excess formula gives $\pi t_{ijk}=\arg(\cos u\cos v+\sin u\sin v\,e^{i\theta})$. By the spherical cosine law the modulus is $D_{jk}$. Multiplying its imaginary part by $4\cos u\cos v$ yields the determinant.

Use $(a,b,c,d)=(3,5,6,7)$ as **indices** in the next formula. For $i$ in the ordered list $(0,1,2,4)$ form the row

$$
P_i=\big(S(t_{iab})S(t_{icd}),\ S(t_{iac})S(t_{idb}),\ S(t_{iad})S(t_{ibc})\big).
$$

It is orthogonal to the strictly positive vector $(D_{ab}D_{cd},D_{ac}D_{bd},D_{ad}D_{bc})$. Substituting determinants and cancelling common factors gives $[ab][cd]+[ac][db]+[ad][bc]=0$, the Plücker identity for the four projections onto $n_i^\perp$. In the middle term the order $d,b$ matters.

Take $\lambda=(1,1/10,13/100,-9/50)$ in the indicated order. At least one coordinate of $\sum_i\lambda_iP_i$ is nonpositive. Repeat after relabelling all indices by each of the powers 0 through 3 of the permutation with images $(7,6,4,5,3,2,0,1)$. Choose one nonpositive column in each case. Thus for **at least one of the $3^4=81$ choices**, the mean $F$ of the four selected entries satisfies $F\le0$.

## Excluding all choices near the centre

Set $\delta=1/48$. We prove that whenever $\|x\|^2+(5/4)\|s\|_1\le\delta$ and $s\ge0$, every choice gives $F>0$. Each mean has 16 terms $\mu\sin(\pi t)\sin(\pi u)$ with $\mu=\lambda_i/4$. For each term, construct $L_i,J_i$ from the two signed rows of $B,H$, including the chosen permutation in the index. Then

$$
(t,u)^T=(t_*,u_*)^T+L_i x+J_i s .
$$

At the origin write the constant and linear terms as $F_0+f\cdot x+h\cdot s$. The linear part is bounded below by $-u_0\|x\|-v_0\|s\|_1$ for $u_0\ge\|f\|$ and $v_0\ge\max(0,\max_j(-h_j))$. The Hessian of the product of sines has eigenvalues $\pi^2\cos(\pi(t+u))$ and $-\pi^2\cos(\pi(t-u))$. Its norm is at most $\pi^2$. Define

$$
M=\sum_i|\mu|L_i^TL_i,\qquad G=\sum_i|\mu|J_i^TJ_i,\qquad
\ell^2\ge\lambda_{\max}(M),\qquad h_0^2\ge\max_jG_{jj}.
$$

Stack the vectors weighted by $\sqrt{|\mu|}$ and apply the triangle inequality, bounding each column of the stacked $J_i$ separately. The absolute Taylor remainder is at most

$$
\frac{\pi^2}{2}\sum_i|\mu|\|L_ix+J_is\|^2
\le\frac{\pi^2}{2}(\ell\|x\|+h_0\|s\|_1)^2 .
$$

For $u,v\ge0$ maximize over $r=\|x\|$, using $\|s\|_1\le4(\delta-r^2)/5$. This yields

$$
V(u,v)=\max_{0\le r\le\sqrt{\delta}}\left(ur+\frac45v(\delta-r^2)\right)
=\begin{cases}
5u^2/(16v)+4v\delta/5 & v>0,\ (5u)^2\le(8v)^2\delta,\\
u\sqrt{\delta} & \text{otherwise}.
\end{cases}
$$
$$
F\ \ge\ F_0-V(u_0,v_0)-\frac{\pi^2}{2}V(\ell,h_0)^2 .
$$

## Rational certificates and the infimum

The [table](../../experiments/curvature9/energy/gap.json) records lower bounds $F_-$ on $F_0$ and upper bounds $u_0,v_0,\ell,h_0$ for all choices. These five columns are independent of $\delta$. The original calculation at $\delta=1/50$ gave $F>0.004893$ with the smallest certified bound at 2222, using zero-based columns. The final calculation **recomputes** both losses for $\delta=1/48$.

1. The generator uses rational bounds $\pi_-,\pi_+$ and polynomials through degree 23 at $\pi_-t_*$ with error at most $\pi_+^{24}/24!+(\pi_+-\pi_-)$. It certifies the rounding errors within $10^{-9}$ per factor, propagating errors through the products and the gradient, including the factor $\pi$. Since $M$ is positive semidefinite, $\ell\ge(\operatorname{tr}M^{16})^{1/32}$ suffices.
2. [Two](../../experiments/curvature9/combinatorics/audit_gap.py) [independent checks](../../experiments/curvature9/stretch/audit_gap.py) reconstruct the bounds. The latter uses coordinates $z_{ij}=C_{0ij}\Delta a_{0ij}$ for $0<i<j$, with $z_{0j}=0$. The quadruple equations give $C_{ijk}\Delta a_{ijk}=z_{jk}-z_{ik}+z_{ij}$. Solving the constrained least-squares system for $\|UZz-x\|^2$ with $WZz=s$ recovers the linear map. It also checks the product-to-sum formula with Machin bounds for $\pi$ and Taylor polynomials through degree 35, and proves $\ell^2I-M$ positive definite by Sylvester's criterion.
3. The [final check](../../experiments/curvature9/stretch/gap_48.py) uses the rational value of $V^2$ in either case. For each of the 81 rows it verifies

$$
R=F_--\frac{\pi_+^2}{2}V(\ell,h_0)^2-\frac{72}{100000}>0,\qquad
R^2>V(u_0,v_0)^2 .
$$

Hence $F>0.00072$ in the entire region. The smallest certified bound is approximately $0.00072088933119$ for 0121.

If the normalized infimum were at most $65/12+1/48$, take a minimizing sequence. Pass to a subsequence with the same choice giving $F\le0$ and with the 56 areas converging in $[0,1]^{56}$. The limit satisfies all the linear equations, nonnegativity and the closed energy constraint. By continuity its selected mean is nonpositive, contradicting the certified bound. This proves strict separation for the **infima**, even when the limit is degenerate.
