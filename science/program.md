# From a query program to a weighted triangle

Write U = diag(z₁,z₂,z₃) with each z on the unit circle. At most N uses occur before the request and before data arrive. Pad early termination with dummy calls on a basis state, discarding their outputs. A common phase of U is irrelevant. The successful map must be a scalar times the requested unitary channel for every z. Failure can do anything. Optimize the largest failure probability over the three pair choices and all z.

Purify known operations, keeping measurement records. Each call increments a single exponent, hence the final pure program can be written

    P(z) = Σ_{x in T_N} z^x v_x,     T_N = {x in ℕ₀³ : Σ x_i = N}.

The coefficient vectors need not be orthogonal. Normalization and integration over the phase torus give Σ p_x=1 where p_x=‖v_x‖².

Fix a request for i and j. Dilate its entire successful operation to a contraction K into data and environment. On either basis label a in {i,j} it must satisfy

    K(|a⟩ ⊗ P(z)) = z_a |a⟩ ⊗ w(z).

The same w appears for both labels. Otherwise a successful superposition could lose coherence. Equivalently the successful Choi matrix has rank at most one. This includes zero success by setting w=0. Expand w using the first equality divided by z_i, then compare coefficients using the second. A frequency r can occur only if both r+e_i and r+e_j are in T_N, so r belongs to T_{N−1}. Contractivity gives

    mean success = Σ_r ‖w_r‖² ≤ Σ_r min(p_{r+e_i},p_{r+e_j}).

For any probability law p, prepare Σ √p_x |x⟩. Reversibly expand each x into a sorted length-N word with those counts, apply one unknown gate per letter and undo the expansion. The resulting memory has phases z^x. At retrieval, controlled on a, subtract e_a and reject a negative coordinate. On valid labels attenuate to the smaller of the two amplitudes by a controlled flag rotation with amplitude √(min p / p_x), defined as zero at absent labels. These shifts are injective per data label. The successful environment is common and the displayed bound is attained at every phase.

A uniform random permutation of the three level names before storage, undone in the request labeling, makes all three success probabilities equal to their average. This requires one of six classical labels. Consequently worst-case optimization is exactly average optimization over p and directions. The protocol counts calls and stored dimension. It makes no claim of optimal elementary gate count.

---

[Overview](../README.md) · [An exact finite optimization](proof.md) · [References](../references/RELATED_WORK.md)
