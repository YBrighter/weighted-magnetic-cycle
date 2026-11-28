# Weighted magnetic cycles: exact all-phase solutions and critical asymptotics

**Release candidate v1 · not approved, licensed or published.** [中文入口](README.zh-CN.md) · [Full scientific manuscript](science/MANUSCRIPT.md) · [Machine entry](discovery.json) · [Reproduction](examples/README.md)

For a finite cycle (n≥3), positive edge compliances r, total mass M>0, and principal U(1) phase |θ|≤π, the global quadratic frustration energy and the best lowest generalized eigenvalue share a single scalar-current solution. The threshold is b=s, where b=max r and s=sum of the other compliances. At half flux, the optimal mass changes from a positive distribution to equal masses on the endpoints of the largest edge (closed simplex only).

| Half-flux regime | Optimized energy gap as δ=π−|θ|→0 | Endpoint mass |
|---|---|---|
| b<s | proportional to δ | all positive |
| b=s | proportional to δ^(4/3) | two endpoints; other masses vanish as δ^(2/3) |
| b>s | proportional to δ² | two endpoints |

Example r=(2,1,1), M=1: Λ(π)=2, Λ(π)−Λ(π−δ)~1.5δ^(4/3), and the mass at the third vertex ~0.5δ^(2/3). The manuscript gives the full branch equation, two PSD proofs, endpoint multiplicity, exact constants and a separate fixed-positive-mass fourth-order spectral/quadrature identity. The phase-by-phase optimized envelope is **not** a fixed-design band.

The mathematical original targets were accepted in separate internal review sessions for correctness and applicability within this finite scalar model. The new editorial records are not independently reviewed as exact new NI. Historical 2020 weighted frustration-index question, 1999 Josephson three-junction half-flux special case and established quadrature structure are credited; priority for the general formulas and coefficients is unresolved. No experimental claim. [Sources](science/REFERENCES.md) · [Contributions and exact predecessor pointers](science/PROVENANCE.md).

Start with `python tools/verify.py .` to check exact bytes, catalog, declared record roles and dependency closure; then install NumPy, SciPy and mpmath in an isolated environment and run `python examples/reproduce.py`. This is a local finite-scope checker, not a universal protocol validator. New candidate record closure is self-contained; private historical review evidence is deliberately not redistributed. Do not equate byte verification, scientific evaluation and local adoption.
