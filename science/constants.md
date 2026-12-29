# The three failure scales

Let h/(3N) tend to x along any subsequence of box sizes. If x=0, L(h) ≤ h² and N times the objective diverges. Otherwise s/N tends to y=min(1,3x/2). Inclusion-exclusion over the three caps gives

    2L(h)/N² → y² − 3(y−x)₊²,

because y ≤ 2x and the unrestricted count at level s is binom(s+2,2). Rounding costs only O(N) points for each nonzero limiting x. Here u₊ is max(u,0). Thus the limiting scaled failure is

    4/(3x)                     for 0 < x ≤ 2/3,
    2x / (1−3(1−x)²)           for 2/3 ≤ x ≤ 1.

The first part is at least 2. Differentiating the second gives a derivative with sign 3x²−2, and the minimum value is 1+√(2/3) at x=√(2/3). Rounding 3Nx to an integer attains this limit. Compactness of minimizing subsequences proves the converse. Since s=N there, the support is a triangle truncated by three upper bounds.

## Comparing the two endpoints

For a fixed pair each nonempty parallel line of length m gives at most m−1 edges, and m ≤ N+1. The longest line with uniform weights attains success N/(N+1).

For retrieval of all three phases the common environment requires the minimum of the three neighboring masses at every r in T_{N−1}. Upper-bound this minimum by their average with weights (r_i+1)/(N+2). When summed over r, the coefficient of p_x is Σ x_i/(N+2)=N/(N+2). Uniform weights on the whole triangle attain the bound by the common shift protocol. Thus it is the right to discard one level after storage that changes the leading constant.

For N=1 a single qutrit program can serve a later pair with probability 1/3. A preassigned pair could succeed with probability 1/2. The asymptotic advantage over full-gate storage is not asserted to be strict at every N.

---

[An exact finite optimization](proof.md) · [Learning route](../learning/README.md) · [References](../references/RELATED_WORK.md)
