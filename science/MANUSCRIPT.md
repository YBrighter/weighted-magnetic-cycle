# Exact all-phase solutions for weighted magnetic cycles and critical asymptotics

**Public research release v1 · 2026-11-28.** Mathematical synthesis of S13, R13, A13 and V13, with literature evidence from W01. Priority remains unresolved. The evidence is scoped to the stated mathematical model and research sessions. See [provenance](PROVENANCE.md), [references](REFERENCES.md), [reproduction](../examples/README.md) and [licenses](../LICENSE.md).

## Abstract
For a finite weighted cycle with positive edge compliances, a U(1) twist and a fixed total vertex mass, we give the exact optimized lowest magnetic generalized eigenvalue at every principal phase and the full set of unit-modulus minimizers of the quadratic magnetic frustration energy. A scalar current equation with at most one large angle determines both quantities. At half flux the largest compliance b competes with the sum s of all other compliances: the optimal mass is positive for b<s, while for b≥s it is concentrated equally on the two ends of the largest-compliance edge in the closed mass simplex. The three regimes give linear, 4/3-power and quadratic one-sided energy gaps (b<s, b=s, b>s); the vanishing interior masses at criticality scale as the 2/3 power. A separate small-phase expansion for a *fixed* positive mass vector identifies the fourth-order coefficient with a periodic Sobolev quadrature error. Two proofs of the spectral certificate are supplied: the author's Floquet continuation and the independent reviewer's spherical relaxation. Earlier three-junction Josephson results and standard quadrature theory are explicitly credited.

## 1. Model and notation
Let n≥3, edges i=(i,i+1) modulo n, compliance r_i>0, conductance c_i=1/r_i, R=Σr_i, b=max r_i, s=R−b, M>0. Set u_{n+1}=e^{iθ}u_1 and define the Hermitian matrix K_θ by

$$u^*K_θu=E_θ(u)=\sum_{i=1}^n |u_{i+1}-u_i|^2/r_i.$$

The principal twist θ is in [−π,π], t=|θ|. Complex conjugation relates opposite twists. A gauge can move the twist to any edge; a common unit complex factor is irrelevant. All statements refer to this scalar finite cycle, not a general graph, a continuum model, a quantum energy spectrum or experiment. For m_i>0 and Σm_i=M let λ_θ(m) be the least eigenvalue of K_θu=λ diag(m)u. For t>0, K_θ>0, and the continuous closed-simplex extension to m_i≥0 is

$$L_θ(m)=1/\lambda_{\max}(K_θ^{-1/2}\operatorname{diag}(m)K_θ^{-1/2})=\max\{λ\ge0:K_θ-λ\operatorname{diag}(m)\succeq0\}.$$

The denominator is positive because diag(m) is nonzero and K is invertible. For positive masses this is the least generalized eigenvalue, not the full spectrum of a singular mass pencil. At t=0 set L_0(m)=0 for all m. This is jointly continuous at zero: a unit-modulus test with equal phase increments gives an upper bound of order t²/M independent of m, and the lower bound is zero. Write Λ(t)=max over the closed mass simplex L_θ(m), which by density is the supremum over strictly positive masses. Define the magnetic frustration energy I₂(t)=min_{|u_i|=1}E_θ(u), counting each undirected edge once. This is the weighted quadratic U(1) frustration index of [1] on a cycle, after gauge transformation.

## 2. The exact phase solution (F)
Set t_c=Σ_i asin(r_i/b) with principal asin on [0,1]. For 0<t≤π define angles α_i by the following mutually compatible rules:

* If t=π and b≥s, the maximum edge k is unique; α_k=π and all other α_i=0. Set J=0.
* Otherwise if t≤t_c, solve the strictly increasing equation Σ asin(J r_i)=t on [0,1/b]. Take α_i=asin(Jr_i).
* Otherwise k is the unique maximum; solve H_0(J)=π−asin(bJ)+Σ_{i≠k}asin(r_iJ)=t on its decreasing branch, 0<J<1/b. Set α_k=π−asin(bJ), α_i=asin(r_iJ) for i≠k. When t=t_c the two expressions meet at J=1/b.

For t=0 all α_i=0. Let g_i=(1−cos α_i)/r_i, G=Σg_i and d_i=g_{i−1}+g_i. Then

```math
I_2(t)=2G,\qquad u_i=\exp\left(i\sum_{h\lt i}α_h\right)
```

is a representative optimizer for positive θ. Conjugate for negative θ. Modulo common phase and in the same gauge, the unit-modulus optimizer is unique at t=0 and 0<t<π; at π it is unique for b≥s and has exactly two conjugate classes for b<s. If all r_i=r, I₂=4n sin²(t/(2n))/r. At π and b≥s, I₂=4/b.

### Proof (V13 route: direct phase minimization)
Every field has edge principal arguments β_i∈[−π,π] with Σβ_i≡t modulo 2π. Their absolute sum is at least t. If larger, reducing all |β_i| by the common factor t/Σ|β_i| gives admissible nonnegative angles summing to t and strictly smaller energy: 1−cos x is strictly increasing for x∈[0,π]. If equal, the signs must agree (up to the two equivalent choices of argument at ±π, or the two orientations at half flux). Thus it suffices to minimize the continuous function Σ2(1−cos α_i)/r_i on the compact simplex α_i≥0, Σα_i=t. If some angle is zero and another belongs to (0,π), transfer a small amount from the latter to the former; the negative first variation excludes a minimum. A remaining boundary candidate is a single π jump, possible only at t=π.

All interior stationary points obey sin α_i/r_i=J>0. At most one angle is >π/2. If that angle lies on a nonmaximal compliance, swapping it with the smaller angle on a maximum edge strictly lowers cost, by the order of conductance and of 1−cos. If two edges tie for maximum and one has a large angle, stationarity requires their angles to sum to π, impossible with the other n−2 positive angles. The all-small branch rises strictly from zero to t_c. For a unique maximal edge the large-angle branch H_0 has derivative

$$H'_0(J)=\frac b{\sqrt{1-b^2J^2}}\left[\sum_{i\ne k}\frac{r_i}{b}\sqrt{\frac{1-b^2J^2}{1-r_i^2J^2}}-1\right].$$

Each summand in brackets before the −1 strictly decreases on (0,1/b): the derivative of the squared radical is −2J(b²−r_i²)/(1−r_i²J²)². The sum starts at s/b and ends at zero. Hence H_0 decreases from π to t_c if b≥s; if b<s it first increases above π and then decreases to t_c. For 0<t≤π there is at most one interior candidate in the applicable branch, and the branches coincide at their junction. With a tied maximum, t_c>π and only the all-small branch is possible. When b≥s, t_c<π by asin x<πx/2 for 0<x<1; at half flux no positive-current interior candidate exists. Among vertices the lowest cost is 4/b, attained on the unique largest edge. When b<s, a vertex on a largest edge cannot minimize: decrease its π angle by ε, adding r_i ε/s to the others, and the energy change is (1/s−1/b)ε²+O(ε⁴)<0. Compactness proves global minimality of the enumerated candidate; at π with b<s the two sign orientations are inequivalent since the n≥3 cumulative phases are strictly increasing in [0,π). The other cases have just one gauge class. This proves F without presupposing winding or a rank-one relaxation.

## 3. Mass optimum and positive-semidefinite certificate (B+)
For t>0 the optimum is unique and equals

$$\Lambda(t)=\frac{I_2(t)}M,\qquad m_i^*(t)=\frac{M d_i}{I_2(t)}.$$

Every m is optimal at zero. For 0<t<π or t=π,b<s all m_i^*>0. At π,b≥s the only closed-domain optimizer puts M/2 at the two endpoints of the maximal edge, with all other masses zero; on the open simplex this is a supremum, never attained. The two conjugate phase minimizers when b<s give the same mass. The certificate C_θ=K_θ−diag(d) has nullity one for 0<t<π, and at t=π has nullity two if b≤s, one if b>s. At zero K_0 has nullity one.

### Proof A (S13/A13 route: Floquet continuation and boundary form)
The unit-modulus field of §2 satisfies (K_θu)_i/u_i=(1−e^{iα_i})/r_i+(1−e^{−iα_{i−1}})/r_{i−1}=d_i, since the imaginary current cancels. In the open phase interval m*=Md/(2G) is positive and λ*=2G/M is an actual eigenvalue. As t→0, J~t/R and m_i*→M(r_{i−1}+r_i)/(2R)>0, while λ*→0. At θ=0 the connected ring has a simple zero generalized eigenvalue and a positive gap to the rest. For real λ and real positive m, the equation is a real two-term state recurrence in displacement and edge flux: p_i=p_{i−1}−λm_i u_i, u_{i+1}=u_i+r_i p_i. Its one-step matrices have determinant one. A twisted solution has monodromy multiplier e^{iθ}; because 0<t<π this is nonreal, its conjugate is distinct, so the complex eigenspace for e^{iθ} has dimension at most one. Since the pencil is Hermitian with positive mass, all generalized eigenvalues are simple. Along the continuous optimal mass path (including the branch seam), λ* starts at the lowest eigenvalue and cannot cross another; hence it remains the lowest. This proves C_θ PSD on the open interval. For b<s the t→π limit has positive masses, and continuity preserves PSD (no endpoint simplicity assumption).

For b≥s put the minus sign on edge k=(a,z), leaving the other edges as a positive path from a to z of total compliance s. At half flux d_a=d_z=2/b and other d_i=0. Directly,

$$v^*C_πv=\sum_{i\ne k}\frac{|\Delta_i v-r_i(v_z-v_a)/s|^2}{r_i}+\left(\frac1s-\frac1b\right)|v_z-v_a|^2.$$

Indeed the negative edge term after subtracting 2/b at each endpoint is −|v_z−v_a|²/b, and completing squares on the path gives the formula. This proves PSD exactly when b≥s; at b<s an affine interpolation with endpoint difference one makes this *boundary* certificate negative, not the theorem's true optimizer. The nullspace is constant for b>s and affine in cumulative path compliance for b=s. At b<s and π the real antiperiodic matrix kills u and its conjugate, which are independent because cumulative angles include at least three distinct points modulo π. Two initial values determine the recurrence, so nullity is exactly two. This retains the endpoint classification independently proposed in R13 and directly certified in A13.

### Proof B (V13 route: sphere geometry, no eigenvalue continuation)
Allow unit vectors v_i in a complex Hilbert space of finite dimension, with v_{n+1}=e^{it}v_1. With the real inner product Re⟨·,·⟩, the spherical distances γ_i=acos Re⟨v_{i+1},v_i⟩ satisfy Σγ_i≥acos cos t=t by the triangle inequality. Their energy is Σ2(1−cos γ_i)/r_i≥I₂(t) by the same shortening argument as §2. Thus permitting higher rank cannot lower the value. For any x∈C^n and sufficiently small real ε, use the two-component unit vectors

$$v_i(ε)=(\sqrt{1-ε^2|x_i|^2}\,u_i,\ εx_i),$$

extending both components by the same twist. Expanding energy about ε=0 gives I₂+ε² x*(K_θ−diag(d))x+O(ε⁴), because K_θu=diag(d)u. The sphere bound forces the quadratic coefficient to be nonnegative for every x. Hence C_θ PSD at every phase, including half flux, without invoking a general SDP exactness result. The nullity follows from the recurrence and path form of Proof A.

### Finishing the mass optimization (both routes)
For any admissible m, the unit-modulus u provides a test denominator M and hence L_θ(m)≤I₂/M. With m*=Md/I₂ the PSD certificate realizes equality; Σd=2G=I₂. If another m realizes the bound, its PSD matrix has zero quadratic form on u, therefore kills u. Since all u_i are nonzero and I₂>0, K_θu=(I₂/M)diag(m)u forces m=m*. Continuity and density justify the positive-domain supremum. Conversely any unit-modulus vector has energy at least MΛ from the certificate, so the spectral optimum also proves the scalar minimum. This gives the author's spectral-first route to F; §2 and Proof B give the reviewer's phase-first route.

## 4. Critical asymptotics (T)
Fix r and M and put δ=π−t→0+. For b≥s define A=(b³−Σ_{i≠k}r_i³)/6>0. Positivity follows from b≥s and at least two positive summands. The high-angle branch gives

$$δ=\arcsin(bJ)-\sum_{i\ne k}\arcsin(r_iJ)=(b-s)J+A J^3+O(J^5).$$

The energy expansion by square roots (A13) is G=2/b−(b−s)J²/2−3A J⁴/4+O(J⁶). Alternatively (V13), in either smooth branch the current condition gives dI₂/dt=2J, and J is continuous across the seam. Thus I₂(π)−I₂(π−δ)=2∫_0^δ J(π−x)dx. Inverting the series and integrating yields

| Regime | J near π | Λ(π)−Λ(π−δ) |
|---|---|---|
| b<s | J→Jπ>0 | (2Jπ/M)δ+o(δ) |
| b=s | A^(−1/3)δ^(1/3)+O(δ) | (3/(2M)) A^(−1/3)δ^(4/3)+O(δ²) |
| b>s | δ/(b−s)+O(δ³) | δ²/[M(b−s)]+O(δ⁴) |

For a node i not incident to k, g_{i−1}+g_i=(r_{i−1}+r_i)J²/2+O(J⁴), while I₂=4/b+O(J²), so

$$m_i^*=\frac{Mb(r_{i-1}+r_i)}8 J^2+O(J^4).$$

In the critical case the leading coefficient multiplying δ^(2/3) is Mb(r_{i−1}+r_i)/(8 A^(2/3)), with O(δ^(4/3)) remainder. In the strict regime it is Mb(r_{i−1}+r_i)/(8(b−s)²) times δ², with O(δ⁴) remainder. Incident masses approach M/2. The periodic even envelope has a cusp in b<s; at criticality it has zero derivative at π but no finite quadratic Taylor coefficient. Constants are for fixed compliances, not uniform in proximity to the threshold.

**Not a fixed-design band.** Λ reoptimizes the mass at each phase. For comparison, fixing boundary masses M/2 at a,z and eliminating the intervening zero-mass path gives an effective 2×2 Hermitian stiffness with diagonal 1/b+1/s and off-diagonal magnitude |1/s+e^{it}/b|, so the extended least value is (2/M)(1/b+1/s−|1/s+e^{it}/b|). At b=s it equals 4(1−cos(t/2))/(Mb) and has a *linear* gap 2δ/(Mb)+O(δ³). This is the V13 auxiliary calculation, not a separately reviewed new claim. The quartic-to-tilted-minimum mechanism is general and familiar; these exponents alone are not evidence of novelty.

## 5. Fixed positive masses at small phase (C-scope)
This is a different problem: fix r_i>0 and m_i>0 (Σm_i=M) independently of θ. Let l_i=r_i/R, q_i=m_i/M, x_i=Σ_{h<i}l_h in [0,1). For small θ,

```math
\lambda_θ(m)=\frac{θ^2-D θ^4+O(θ^6)}{MR},\qquad D=\frac1{12}-\sum_{i\lt j}q_iq_j (x_j-x_i)(1-x_j+x_i).
```

Equivalently D=∫_0^1 F(x)²dx with periodic mean-zero real primitive F′=Σq_iδ_{x_i}−dx in distributions. D is the squared worst-case error for quadrature Σq_i f(x_i) on periodic H¹ modulo constants, with norm ||f′||₂. Its unique optimum over weights summing to one is q_i=(l_{i−1}+l_i)/2 (positive), D_min=Σ l_i³/12.

### Proof (S13 result, R13 determinant and V13 quadrature checks)
Put P=∏c_i. The twisted incidence matrix has determinant up to sign e^{iθ}−1; hence det K_θ=2P(1−cos θ). Expand det(K_θ−λ diag(m)) in diagonal perturbations. One-vertex deletion leaves a path whose determinant is PR (equivalently a rooted forest obtained by removing any one edge). Two-vertex deletion splits into the two arcs; its determinant is P R_ij(R−R_ij), where R_ij=R(x_j−x_i). This follows by Cauchy–Binet on the incidence matrix: a spanning forest rooted at both deleted vertices removes one edge from each arc; the surviving incidence determinant has modulus one and the product of retained conductances is P times the two removed compliances. All such minors are independent of the twist since the paths admit a gauge. Therefore

$$P^{-1}\det(K_θ-λ\operatorname{diag}(m))=2(1-\cos θ)-MRλ+Sλ^2+O(λ^3),$$

where S=Σ_{i<j}m_i m_j R_ij(R−R_ij). The zero branch is simple at θ=0 by connectivity. The implicit function theorem and evenness yield λ=θ²/(MR)+O(θ⁴), then coefficient matching gives D=1/12−S/(MR)². For the primitive, the periodic zero-mean Green kernel of −d²/dx² is B(x)=(x²−x+1/6)/2 on [0,1], periodically extended. Its nonzero Fourier coefficients are 1/(2πk)², by integration by parts. Parseval gives ∫F²=Σ_{i,j}q_iq_j B(x_i−x_j), the displayed D. Integration by parts gives error −∫F f′; Cauchy–Schwarz is sharp because f′ may be chosen proportional to F (which has zero mean). On each interval length l_i the slope of F is −1; if h_i is its midpoint value, ∫F²=Σ(l_i h_i²+l_i³/12). All h_i vanish exactly at the indicated trapezoid weights (the jumps between adjacent centered segments are their half-length sum). This proves optimality and uniqueness. The long-wave limit of the B+ masses is exactly these weights. The quadrature principle is standard; the priority of its precise spectral-coefficient identification is not established.

## 6. Exact examples and evidence scope
For M=1 and r=(1,1,1), I₂(π)=3, m=(1/3,1/3,1/3), with two conjugate phase classes. For r=(2,1,1) at π, I₂=2, m=(1/2,1/2,0) in edge order (edge 1 connects nodes 1 and 2); A=1, so Λ gap ~ (3/2)δ^(4/3), m_3~δ^(2/3)/2. For r=(3,1,1), I₂=4/3, same boundary mass, Λ gap ~δ². At r=(2,1,1), l=(1/2,1/4,1/4) and optimal small-phase q=(3/8,3/8,1/4), D_min=5/384. The exact endpoint, PSD, competitor and high-precision asymptotic checks in [examples](../examples/README.md) support these conclusions, not global correctness by sampling. See the analytic proofs above for the quantifiers. Numerical root solving in ill-conditioned cases can fail; the mathematical branch rule, not the floating-point implementation, defines the exact answer.

## 7. Evidence and priority boundary
The earlier author and separate review sessions established the mathematical arguments for the original exact four targets within the stated scope. New public-facing records are newly identified editorial derivatives, not the reviewed originals. See [provenance](PROVENANCE.md) for precise original target identities and access restrictions, and [references](REFERENCES.md) for verified historical context. In particular, [1] asked for the general weighted cycle formula in a 2020 remark; we do not assert that the question remained open in 2026. [2] gives the exactly matching symmetric three-junction half-flux special case in a classical potential; it is not a claim about quantum levels. Standard quadrature and signed-Laplacian/Floquet mechanisms are inherited mathematics. A bounded investigation has not settled priority for arbitrary weights, the mass optimum, the exact critical constants or the spectral identification. No experimental or institutional-review claim is made.
