# 41. The sharp lower bound for the energy of the Szilassi torus

**English** · [Русский](../41-energy-infimum.md) · [All notes](../../README.md)

28 December 2026 · [Step 07.1](../research-map.html#7.1) · [Interactive model](../../experiments/energy7/view.html) · [Replay](../../experiments/energy7/verify_all.py)

Related notes · [05](05-four-vertices.md) · [13](13-curvature-gap.md) · [15](15-curvature-domain.md) · [42](42-energy-limits.md) · [45](45-energy-paths.md) · [46](46-energy-experiment.md)

Internal checks only. External mathematical review is pending. All paths below are relative to [experiments/energy7](../../experiments/energy7/).

Let $K_v$ be $2\pi$ minus the sum of face angles at vertex $v$, in radians. We minimize $\mathcal E=\sum_v K_v^2$ over strict realizations of the seven-face Szilassi gluing.

**Every strict realization satisfies ℰ > 48π²/7. This bound is sharp and unattained. All minimizing sequences have the same limiting angular defect profile.**

The proof uses a computer-assisted inequality. Notes 42 and 45 construct sequences approaching the infimum. We impose no metric thresholds. We use the finite classification in Note 05 and the parametrization in Note 15.

## Orientation and the tetrahedron of normals

Adopt the strict labelling of Notes 13 and 15. Use barycentric coordinates a,b,c,d, with d=1−a−b−c. Take unit normals nᵢ in the gradient directions of the following forms, ordered from 0 to 6.

$$
a+kb-\gamma c-\delta d,\quad d-u(c+d),\quad b,\quad
d-\ell a-mb,\quad v(c+d)-d,\quad a,\quad c-ia-jb .
$$

These directions are consistent with the face cycles up to simultaneous reversal. Check this on the reference model (bounds/basic.py), then extend by connectedness of the strict domain in Note 15, §2. Let Nᵢ denote the unnormalized gradients. Choose the overall sign of oriented areas to make triangle 012 positive.

Let tᵢⱼₖ be the oriented area of the smaller spherical triangle nᵢnⱼnₖ in units of 2π. For the 14 surface triples, |tᵢⱼₖ|=|Kᵢⱼₖ|/(2π). Indeed, each edge direction is a signed cross product of normals up to scale. Three convex corners give a polar spherical triangle. With one reflex corner, reverse the ray opposite it. The resulting positive defect equals the absolute original defect. Up to simultaneous reversal, the three rays now point along cyclic cross products of normals. The script bounds/basic.py also checks this for all 14 triples. The polar identity follows by spherical excess, as the polar angles are supplementary to the pairwise angles of the rays. Auxiliary triples have areas but do not represent defects.

Write A,B,C,D,P,Q,R,S,U,T,G,E,X,Y for the nonnegative values |t| at 124,145,235,256,012,045,023,056,034,016,135,246,136,346 respectively. E denotes vertex 246. Energy is ℰ.

We have N₁+N₄=−(v−u)(N₂+N₅), and any three of these four normals are independent. The spherical faces of tetrahedron 1245 tile the sphere. Moreover,

$$
N_1=N_3+(u+\ell)N_5+(u+m)N_2,\qquad
N_4=N_6+(1-v+i)N_5+(1-v+j)N_2 .
$$

Thus n₁ lies inside spherical triangle 235, and n₄ inside 256. Set α=|t₁₂₃| and β=|t₄₅₆|. Two subdivisions give

$$
A+B+C+D=2+\alpha+\beta+G+E,\qquad
R+S+U+T+X+Y=2+\alpha+\beta+P+Q.
$$

The second equality uses the defect sum of the torus. Applying Cauchy–Schwarz to groups of four and six vertices yields ℰ/(2π)²>1+2/3=5/3.

The following signs follow from the plane equations and have been checked on the reference model.

$$
\begin{gathered}
t_{012}=P,\ t_{045}=Q,\quad t_{023}=-R,\ t_{056}=-S,\quad
t_{034}=-U,\ t_{016}=T,\ t_{136}=X,\ t_{346}=Y,\\
t_{124}=-A,\ t_{145}=-B,\ t_{235}=-C,\ t_{256}=-D,\
t_{135}=-G,\ t_{246}=-E,\quad t_{123}=-\alpha,\ t_{456}=-\beta,\\
t_{125}=C-\alpha-G,\qquad t_{245}=D-\beta-E,\qquad
t_{024}>0,\quad t_{015}<0 .
\end{gathered}
$$

The last two signs follow from N₀=(1+f(q))N₅+(k+f(q))N₂+(γ−δ)N(q), where f(q)=γ(1−q)+δq, N(u)=N₁, N(v)=−N₄. The subdivisions give the signs for 123 and 456.

## 1. Subdivisions and normals

Keep the orientation, nonnegative quantities A,B,C,D,P,Q,R,S,U,T,G,E,X,Y **in units of 2π**, auxiliary areas α,β and sign table above. All t are oriented areas in the same units. We also have t126=−e and t345=−f with e,f>0. Indeed, the unnormalized normals satisfy

$$
N_6=N_4-(1-v+i)N_5-(1-v+j)N_2,\qquad
N_3=N_1-(u+\ell_0)N_5-(u+m_0)N_2.
$$

Here ℓ₀,m₀ are the parameters of Note 15. Determinants 124 and 145 are negative, 125 and 245 positive. Hence both additional signs are negative.

Suppose ℰ/(4π²)≤12/7. Write H₀=α+β+E+G, d₀=α+β+P+Q. By the subdivisions above,

$$
A+B+C+D=2+H_0,\qquad R+S+T+U+X+Y=2+d_0 .
$$

It follows that

$$
W=\frac{\mathcal E}{4\pi^2}-\frac53
=H_0+\frac23d_0+\sum_{A,B,C,D}(v-1/2)^2
+\sum_{R,S,T,U,X,Y}(v-1/3)^2+P^2+Q^2+E^2+G^2\le\frac1{21}.
$$

Here and below sums over lists include multiplicities. In particular H₀≤1/21 and d₀≤1/14. For each v in the group of six, centring at the mean gives

$$
|v-1/3-d_0/6|\le\sqrt{\tfrac56(1/21-2d_0/3)},
$$

hence 0.13<v<0.534 (the upper bound decreases with d₀). For the group of four we similarly have

$$
|v-1/2-H_0/4|\le\sqrt{\tfrac34(1/21-H_0)}.
$$

In particular 0.3<A−E and 0.3<B−G, since 1/2−3H₀/4−√(3(1/21−H₀)/4) increases from a value >0.31.

Put a=R−P−α>0 and b=S−Q−β>0. The six numbers a,T,U,b,X,Y sum to 2. Let V be the sum of their squared deviations from 1/3. Exactly,

$$
W=V+\sum_{A,B,C,D}(v-1/2)^2+H_0
+2a(P+\alpha)+2b(Q+\beta)+(P+\alpha)^2+(Q+\beta)^2
+P^2+Q^2+E^2+G^2.
\tag{1}
$$

Thus V<1/21. By Cauchy–Schwarz the sum of any j of these six differs from j/3 by at most √(j(6−j)V/6). In particular any pair sums to less than 1.

## 2. Congruences and the energy budget

Take stereographic coordinates centred at the north pole n₀, with zᵢ=tan(∠(n₀,nᵢ)/2) exp(iπφᵢ), z₀=0. Orient the azimuths consistently with the sign of t. Recall that

$$
\theta_{ij}=t_{0ij}=\operatorname{Arg}(1+\bar z_i z_j)/\pi,\qquad
t_{ijk}\equiv\theta_{ij}+\theta_{jk}-\theta_{ik}\pmod 2 .
$$

Every pair of normals is independent, so Dᵢⱼ=|1+z̄ᵢzⱼ| is strictly positive. Congruences remain valid for coplanar auxiliary triples with a chosen value ±1, provided that subsequent equalities involving these values are read modulo the period.

Applying the identities to 123,456,126,345,246,135 in turn gives

$$
\begin{gathered}
\theta_{13}=-a,\quad\theta_{46}=-b,\quad
\theta_{26}=T-P-e,\quad\theta_{35}=-U+Q+f,\\ \theta_{24}=b+T-P-e-E,\qquad
\theta_{15}=-a-U+Q+f+G .
\end{gathered}
$$

All right-hand sides lie in (−1,1). For θ₂₆,θ₃₅ use T>P, U>Q and e,f<1. For the last two use a+U,b+T<1, both sums greater than 0.4, and P+E,Q+G<0.12. From t124 and t145 we get

$$
\theta_{14}\equiv A+P+\theta_{24}=A-E+b+T-e
\equiv\theta_{15}-Q-B=-B+G-a-U+f\pmod 2 .
$$

The first expression lies in (0,2), the second in (−2,0), since θ₂₄>0, θ₁₅<0 and A,B<0.7. Their difference is therefore 2, and

$$
A+B=X+Y+e+f+E+G,\qquad C+D=2-X-Y-e-f+\alpha+\beta .
$$

Write r=1/21−V, m=1−X−Y, v=e+f−m. Since 0<X+Y+e+f=A+B−E−G<2 we have −1<v<1. To apply (1) and Cauchy–Schwarz, observe that

$$
H_0+\tfrac12(v+E+G)^2+\tfrac12(-v+\alpha+\beta)^2\ge v^2,
$$

Thus

$$
r\ge(e+f-m)^2+2a(P+\alpha)+2b(Q+\beta).
\tag{2}
$$

Hence R≤min(0.534,a+r/(2a)), e+f≤m+√r≤2/3. The latter follows from m≤1/3+√(4V/3) and Cauchy–Schwarz.

## 3. A sine estimate for e

Write S(t)=sin(πt), C(t)=cos(πt), Dᵢⱼ=|1+z̄ᵢzⱼ| as before, and ρᵢ=|zᵢ|. The first exact identity is

$$
S(e) S(a)D_{26}+S(\alpha) S(T)D_{23}=S(P)S(X)D_{36}.
\tag{3}
$$

Switch to stereographic coordinates centred at n₁, denoted by primes. For any four planar vectors, the determinants [ij] of z′ᵢ,z′ⱼ satisfy [20][36]+[23][60]+[26][03]=0. Here [ij]=D′ᵢⱼ S(t₁ᵢⱼ). The signed arguments in bracket order are P,X,−α,T,−e,a. Each of the three products D′ᵢⱼ D′ₖₗ differs from Dᵢⱼ Dₖₗ by the same positive factor, since

$$
D_{ij}=\sqrt{1+\rho_i^2}\sqrt{1+\rho_j^2}\cos(\angle(n_i,n_j)/2).
$$

In the original coordinates D₂₀=D₆₀=D₀₃=1, giving (3).

Set χ=a+T+X. From t136=X we obtain θ₃₆≡χ. Since θ₁₃=−a, θ₁₆=T, θ₃₄=−U, θ₄₆=−b, we may take φ₁=0 and

$$
\phi_3\in(-1,0),\quad\phi_6\in(0,1),\quad
0<\phi_4-\phi_6<1,\quad 0<2+\phi_3-\phi_4<1.
$$

Indeed, the four positive differences around the circle sum to a positive multiple of 2 strictly below 4. Write

$$
s=\phi_6-\phi_3,\quad \ell=s-a-T,\quad \ell'=2-s-b-U,\quad
k=\rho_3/\rho_6 .
$$

The argument of 1+ρ₃ρ₆ exp(iπs) puts s between 1 and χ. If χ=1 then s=1. Thus ℓ lies between X and 1−a−T, ℓ′ between Y and 1−U−b. Both belong to (0,1), and ℓ+ℓ′=X+Y<1. Also 0<s−R<1 since s>0.73, R<0.534 and χ−R=T+X−P−α<1.

We use two estimates for (3).

$$
kD_{26}\ge S(R)+kS(s-R),\qquad
kD_{36}\le kC(\chi)+\rho_3^2 .
\tag{4}
$$

For the first take B₀=θ₂₆, u₀=φ₂−φ₃−R, v₀=φ₆−φ₂−B₀, L₂=ρ₂ρ₃. The imaginary and real parts of the complex formulas for θ₂₃,θ₂₆ give

$$
S(R)=L_2S(u_0),\quad kS(B_0)=L_2S(v_0),\quad
kD_{26}=kC(B_0)+L_2C(v_0).
$$

Multiply the last equality by S(u₀+v₀) and expand to get S(R)+kS(B₀+u₀+v₀)=S(R)+kS(s−R). The sign of θ₂₆ is immaterial. The second inequality in (4) follows directly from D₃₆=C(χ)+ρ₃ρ₆ C(s−χ).

## 4. Eliminating the radii

Set L=ρ₁ρ₃, M=ρ₄ρ₃ and F=ρ₁ρ₄, so ρ₃²=LM/F. Introduce

$$
x=-\phi_3-a,\quad y=\phi_6-T,\quad
z=2+\phi_3-\phi_4-U,\quad t=\phi_4-\phi_6-b .
$$

From x+y=ℓ, z+t=ℓ′ and the imaginary parts of the argument formulas,

$$
L S(x)=S(a),\quad L S(y)=k S(T),\qquad
M S(z)=S(U),\quad M S(t)=k S(b).
$$

Thus L C(x)=(S(a)C(ℓ)+k S(T))/S(ℓ), and similarly for M C(z). With w=1−a−U and g=φ₄−1 we obtain x+z=w−g and exactly

$$
LM S(w-g)=
\frac{S(a)S(U)S(X+Y)}{S(\ell)S(\ell')}
+k\left(\frac{S(a)S(b)}{S(\ell')}+\frac{S(U)S(T)}{S(\ell)}\right).
\tag{5}
$$

Put 1+h=A−E+b+T−e. Since θ₁₄≡1+h,

$$
D_{14}\exp(\mathrm i\pi h)=F\exp(\mathrm i\pi g)-1 .
$$

Multiply by exp(−iπw) and take imaginary parts to obtain

$$
F S(w-g)=S(w)+D_{14}S(w-h),\qquad w-h=B-G-f .
\tag{6}
$$

If B−G−f>0 then it is below 1. From (6) we get F S(w−g)≥S(w)=S(a+U)>0. Divide (5) by this lower bound, then use the upper bound for LM/F in (4) and (3). A ratio of two affine expressions in k with positive denominator coefficients is at most the larger of the two coefficient ratios. Consequently,

$$
S(e)\le S(P)\,\mathcal C,\qquad
\mathcal C=\max(\mathcal C_0,\mathcal C_1),
\tag{7}
$$

$$
\mathcal C_0=
\frac{S(X) S(U) S(X+Y)}
{S(\ell) S(\ell') S(a+U) S(R)},
$$

$$
\mathcal C_1=
\frac{S(X)}{S(a)}
\frac{S(a)S(b)/S(\ell')+S(U)S(T)/S(\ell)-C(\chi-1)S(a+U)}
{S(a+U)S(s-R)}.
$$

## 5. Computer-assisted lemma and conclusion

Both programs certify the following for six numbers a,T,U,b,X,Y summing to 2, with V<1/21, s between χ and 1, and a≤R≤min(0.534,a+r/(2a)).

$$
\mathcal C \frac{r}{2a}<\frac29,\qquad
\mathcal C (m-\sqrt{m^2-r})<\frac{8a}{9}.
\tag{8}
$$

It suffices to check endpoint values of s and R. At fixed R the first ratio is log-convex in s because −log sin is convex on (0,π). A positive upper bound for the second follows by comparing its convex numerator with its positive concave denominator times the bound. At fixed s the dependence on R is through positive concave sines in the denominators. Convenient coordinates are

$$
X=(1-m)/2+\xi,\quad Y=(1-m)/2-\xi,\quad
a,T=(1+m)/4+h_1\pm d,\quad U,b=(1+m)/4-h_1\pm q .
$$

Then V=3(m−1/3)²/4+2ξ²+4h₁²+2d²+2q², and m²−r=7(m−1/7)²/4+2ξ²+4h₁²+2d²+2q²≥0. The stated denominators are positive throughout the intervals for s,R.

If B−G−f>0, then (7), (8) and P≤r/(2a) give S(e)≤πP𝒞<2π/9<√2/2. Since 0<e≤2/3 we obtain e<1/4. The permutation (1 4)(2 5)(3 6) likewise gives f<1/4 when A−E−e>0. If B−G−f≤0 then A−E−e=X+Y−(B−G−f)>0, hence f<1/4, contradicting f≥B−G>0.3. Symmetry excludes A−E−e≤0. Both estimates therefore apply.

On [0,1/4] we have S(e)≥2√2 e. Thus e/P≤π𝒞/(2√2)<9𝒞/8. Put μ=m−√(m²−r)>0. By (8) we get μe<aP and by symmetry μf<bQ. Finally (2) gives

$$
r>(e+f-m)^2+2\mu(e+f)
=(e+f-m+\mu)^2+2m\mu-\mu^2\ge r ,
$$

a contradiction. Combined with the sequence of strict symmetric realizations this establishes the exact infimum 48π²/7 over the full strict class.

### Two finite checks of (8)

Both programs under experiments/energy7 use only integers. Each covers the full continuous domain. The initial box contains the ellipsoid V<1/21. Each box is either excluded by necessary conditions, certified for both strict inequalities, or split into closed halves sharing a boundary. An unresolved leaf triggers failure.

- **global/certify.go** uses the coordinates in §5 with interval endpoints on a grid of spacing 1/(21·32768). Taylor sums of degrees 15 and 17 enclose the sine with outward rounding. The default subdivision checks 56,118 leaves, including 1,157 outside the domain and 54,961 certified leaves.
- **bounds/certify.py** uses X,Y=(1−m)/2±ξ, a,U=(1+m)/4+h₁±d, T,b=(1+m)/4−h₁±q. The formulas for V and m²−r are unchanged. Now χ−1=ξ+d+q, a+U=(1+m)/2+2h₁, a+T=(1+m)/2+d+q, U+b=(1+m)/2−d−q. The endpoint spacing is 1/(21·2048). Reduce the sine to S(t), 0≤t≤1/2, and set x=157t/50. Since 157/50<π<22/7,

$$
  x-x^3/6+x^5/120-x^7/5040\le \sin x\le S(t)
  \le \sin x+t/350\le x-x^3/6+x^5/120+t/350.
$$

Round each bound outwards in units of 10⁻⁷. Compare ratios by cross-multiplication of large integers with no intermediate rounding of sine products. The check excludes 1,586 leaves, certifies 59,207, and uses 60,792 splits at a maximum depth of 25.

Each leaf uses an upper bound r₊ from the lower bound on V, a lower bound Δ₋ on √(m²−r) from the sum of squares, and

$$
\mu \le \min(m_+-\Delta_-,r_+/(m_-+\Delta_-)).
$$

Indeed μ=r/(m+√(m²−r)). At s=χ and s=1 the pair ℓ,ℓ′ is X,Y and 1−a−T,1−U−b respectively. Use R−a≤r₊/(2a₋) over the whole R interval. The first implementation also uses μ≤1/7, immediate from m²−r≥7(m−1/7)²/4, and S(R) with R≤0.552. The second uses R≤0.54. Both upper bounds are valid by §1.

## 6. A unique defect profile for every minimizing sequence

Suppose ℰₙ→48π²/7 with labelling as in Note 15. Every subsequence has a further subsequence on which all the nonnegative normalized areas of §§1–2 converge, as does s, which lies in (0,2). The stereographic radii need not converge.

The margins in §§1–4 allow all the algebraic identities and estimate (7) to be applied eventually, subject to the corresponding strict sign. Already W<0.048 implies H₀<0.048, d₀<0.072, T,U>0.13, R,S<0.534 and A−E,B−G>0.3. Cauchy–Schwarz bounds the sums of one, two and three core entries in (0.13,0.54), (0.41,0.92), (0.73,1.27) respectively. The congruences thus resolve as before, s−R∈(0,1), and the denominators in 𝒞 stay bounded away from zero. For instance s−R>0.73−0.534 and s−R≤max(1−R,T+X)<0.92. We do not assume V<1/21 along the tail. Only (7), derived before the computational lemma, is used here.

Use the same letters for the limits. Equations (1) and (2) hold with W=1/21 and r≥0. When r>0 the lemma (8) applies to the limit. If r=0, then P=Q=0 and μ=0 as m>0. The denominators of 𝒞 remain nonzero.

If B−G−f>0, then (7) holds eventually and passes to the limit by continuity. There is no division by limiting radii or P. For r>0 we obtain e<1/4 as in §5. For r=0 we have S(e)=0 and e≤2/3, hence e=0. In both cases symmetry gives f<1/4 if A−E−e>0. As in §5 a nonpositive limit of B−G−f or A−E−e forces the other to be strictly positive, a contradiction. Both are therefore strictly positive in the limit.

If r=0, then e=f=0 and (2) force m=0, impossible. Thus r>0. If e+f>0 at least one of μe≤aP and μf≤bQ is strict by (7), (8), and §5 again gives a contradiction. Thus e=f=0. Equation (2) implies m²≤r, and the sum of squares gives m²≥r. Equality fixes m=1/7, ξ=h₁=d=q=0. By (2) we have P=Q=α=β=0. In the estimate

$$
H_0+\tfrac12(v+E+G)^2+\tfrac12(-v+\alpha+\beta)^2\ge v^2
$$

equality with |v|<1 requires E=G=0. Equality in the pair averages requires A=B and C=D. In units of 2π this gives

$$
(A,B,C,D,P,Q,R,S,U,T,G,E,X,Y)
\longrightarrow
(3,3,4,4,0,0,2,2,2,2,0,0,3,3)/7 .
$$

Each subsequence has a further subsequence with the same limit, so the entire sequence converges. To recover signed defects, retain the first six signs and negate the last eight entries.

## 7. Convergence rate near the lower bound

Let k be the vector of fourteen absolute defects in units of 2π of §6, k_* its limit, and ε=ℰ/(4π²)−12/7. There is ε₀>0 such that every strict realization with ε<ε₀ satisfies

$$
\varepsilon \ \ge\ \|k-k_*\|_2^2+\frac37(P+Q)+\frac67(H_0+\alpha+\beta).
\tag{9}
$$

Consider an arbitrary minimizing sequence. By §6 both B−G−f and A−E−e are eventually positive, so (7) and its symmetric counterpart apply to e and f. Since χ→1, we have s→1 and ℓ,ℓ′→3/7. Write u=S(2/7), v=S(3/7), q=C(3/7). From the explicit formulas of §4,

$$
\mathcal C_0\to\frac{S(1/7)}{v^2}=\frac{2q}{v},
\qquad
\mathcal C_1\to\frac{2u^2-v^2}{vu^2}=\frac{2q}{v}.
$$

The last equality follows from v=S(4/7)=2u C(2/7) and v²=2u²(1−q). The common limit 2q/v=2 tan(π/14) is strictly below 1/2. For instance x=π/14<9/40 gives tan x≤x/(1−x²/2)<1/4.

At strict points e,P>0. From (7), e,P→0 and sin(πt)/(πt)→1 as t→0 we get limsup e/P≤2 tan(π/14) and similarly limsup f/Q≤2 tan(π/14). Thus e≤P/2 and f≤Q/2 for small enough ε. Failure in every neighbourhood would give a minimizing sequence violating one of these inequalities on an infinite subsequence.

By (1) and the group identities of §§1–2 the scalar product is

$$
7\langle k,k_*\rangle
=3(A+B)+4(C+D)+2(R+S+T+U)+3(X+Y)
=12+3H_0+2(P+Q)+3(\alpha+\beta)-e-f .
$$

Since ‖k_*‖²=12/7, we obtain the exact expansion

$$
\varepsilon=\|k-k_*\|_2^2+
\frac27\left(3H_0+2(P+Q)+3(\alpha+\beta)-e-f\right).
$$

Substituting the upper bounds on e,f yields (9). In particular the profile differs from its limit by O(√ε), while P,Q,E,G,α,β,e,f are O(ε). This proves existence of a positive ε₀ without computing a numerical value.

## Appendix. The computer-assisted inequality

A cover by small boxes certifies two strict inequalities throughout the continuous domain. Each box uses lower bounds on denominators and upper bounds on numerators. No point is excluded by sampling.

### Variables and exclusions in global/certify.go

Put $N=21\cdot32768=688128$. The five coordinate intervals in §5 use units of $1/N$. The program variables $m,x,h,d,e$ follow the order $m,\xi,h_1,d,q$ in §5. The local e is unrelated to the area 126.

From $V<1/21$ we have $1/3-\sqrt{4/63}<m<1/3+\sqrt{4/63}$, $|\xi|,|d|,|q|\le\sqrt{1/42}$ and $|h_1|\le\sqrt{1/84}$. Both starting boxes contain these intervals including rounding margins. The distances from the centres to the intervals give a lower bound on $4N^2V$. If the upper bound $r_4$ on $4N^2r$ is nonpositive, $V<1/21$ is impossible.

By $V<1/21$ and Cauchy–Schwarz, the sum of any $j$ entries differs from $j/3$ by at most $\sqrt{j(6-j)/126}$. Thus

* each entry lies in $[0{,}134,0{,}533]$,
* every pair sums to a value in $[0{,}414,0{,}919]$,
* $|\chi-1|<0{,}268$,
* at $s=1$ both $\ell,\ell'$ lie in $[0{,}081,0{,}586]$.

Bounds are rounded outwards. An empty intersection discards the branch. For $s=\chi$ use $\ell=X$, $\ell'=Y$ and $s-R=T+X-(R-a)$. For $s=1$ use $\ell=(1-m)/2-2h_1$, $\ell'=(1-m)/2+2h_1$ and $s-R=1-R$. For $R$ take the interval from the lower bound on $a$ to the upper bound on $a+r/(2a)$ with the safe cutoff $R\le0{,}552$. The two endpoint values of $s$ suffice by convexity in §5.

The identity for $m^2-r$ and integer square root give a lower bound $\delta$ on $N\sqrt{m^2-r}$. Define $m_-,m_+,a_-$ as integer bounds in units scaled by $N$. Then

$$
 N\mu\le\min\left(\frac{N}{7},m_+-\delta,
 \left\lceil\frac{r_4}{4(m_-+\delta)}\right\rceil\right),\qquad
 N\frac{r}{2a}\le\left\lceil\frac{r_4}{8a_-}\right\rceil .
$$

The first bound follows from $\sqrt{m^2-r}\ge\sqrt7\,|m-1/7|/2$, the third by rationalization. Cross-multiply to compare with (8). If the numerator of the second ratio is nonpositive its upper bound already suffices.

### Angles and integer arithmetic

Measure sines in units of $1/S$ with $S=10^8$. The first quadrant and $\sin(\pi-x)=\sin x$ suffice. The bounds on $\pi$ are $3{,}14159265<\pi<3{,}14159266$, obtained for example from $\pi/4=\arctan(1/2)+\arctan(1/3)$ and alternating series. On $[0,\pi/2]$ Taylor sums of degrees 15 and 17 enclose sine. Use interval Horner evaluation. The innermost step takes the hull of $1$ and $1-x^2/(16\cdot17)$. At each step $u\mapsto1-x^2u/(2k(2k+1))$ the lower and upper endpoints exchange roles. All factors are nonnegative. Round products and quotients to integers in the required direction.

The bounds fit in signed 64-bit integers. Both lower bounds for the sines of $\ell,\ell'$ exceed $S/4$ by the verified table starting at index $\lfloor0{,}081N\rfloor$. The sum of the two quotients for $\mathcal C_1$ is therefore below $8S+2$. The largest product here is below $8{,}1\cdot10^{16}$. The Horner coefficients are below $2{,}5S$ before multiplication by a factor at most $S$. Comparisons use at most $9(8S+2)N$. The initial grid, squared coordinates and square-root calculation fit in int64 too.

### Reproduction

| Implementation | Certified | Outside domain | Splits | Depth |
|---|---:|---:|---:|---:|
| Go | 54,961 | 1,157 | 56,117 | 25 |
| Go, alternative subdivision | 48,736 | 1,544 | 50,279 | 25 |
| Python, alternative grouping | 59,207 | 1,586 | 60,792 | 25 |
| Independent grid of 21,000,000 | 53,640 | 1,202 | 54,841 | 24 |

In bounds/certify.py the pairs $(a,T),(U,b)$ become $(a,U),(T,b)$. It uses $N=43008$ and a separate sine estimate based on $3{,}14$ with a remainder. All products use arbitrary-precision integers. The additional check flow/review_cert.py verifies all 344,065 entries of the Go table by 24-decimal-place intervals. These checks cover the same mathematical reduction and await external review.

To reproduce the check from experiments/energy7 use Go and Python with assertions enabled.

~~~text
go run global/certify.go
go run global/certify.go -alt
python bounds/certify.py
python flow/review_cert.py
~~~

An uncertified box is split into two boxes sharing their boundary. Failure to split raises an error. For all four checks the number of leaves equals the number of splits plus one.
