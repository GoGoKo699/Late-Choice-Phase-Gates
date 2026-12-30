# Which two phases should survive?

Take N qutrits in an arbitrary state independent of the unknown phases.
Apply U = diag(z₀,z₁,z₂) once to each in parallel. Immediately trace out
any t positions. No compression intervenes and no protected quantum
memory survives. The receiver learns the positions, then receives a
request for distinct levels i,b and a batch of k arbitrary data qubits.
There are no further calls. Known operations and fresh workspace are
allowed. The erased set and request can be any fixed choices independent
of private preparation randomness.

For every phase triple, pattern and request the successful map must be a
scalar probability times the channel of diag(zᵢ,z_b) raised to the k-fold
tensor power. This includes inputs entangled with a reference. Let P★ be
the supremum of the minimum of that probability over these choices.

## The sharp limit

For t/N → 1/4 and k/√N → κ > 0, with Φ the standard normal distribution
function,

    lim P★ = max { 2Φ(−κ/√2),  (2/3) Φ(−κ/√3) }.

The switch occurs once, at κ⋆ ≈ 3.364275077626512. Below it, spread
probability over a band around equal occupations. Above it, choose a
uniform hidden pair, store a binary phase program on that pair and reject
a mismatch. The latter pays a factor of three for a broader useful
charge distribution. Either design works at equality. For either limit one can use
a single fixed pure probe at each sufficiently large size. The claim is asymptotic in probability
and exact on every successful trial. It gives no finite-size crossover.

The [lossless triangle](program.md) supplies the three possible directions.
The [binary sampling argument](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/ef0052a5acd69f8e5df60afda345038725f7cf6c/science/gaussian-window.md)
supplies a way to bound one direction after loss. The crucial constraint
is that all three bounds must use the **same law of total occupations**.

## Bound one line at a time

Expand the input in the word basis. Let m count the three letters in
a random word drawn with the squared amplitudes. For a mixed preparation
use its mixture of pure components in this calculation. Fix a pattern and
expand the partial trace in the erased-word basis. Each erased word u
of counts q leaves an unnormalized pure program with amplitudes carrying
phases z^m. Using the full word's phase includes an irrelevant factor z^q.

We use u only to prove an upper bound. Each component, including any
preparation label, contributes a positive Choi matrix to the successful
channel. The sum is supported on the ray of the target unitary, so each
component is supported there too. For continuous mixtures take the
intersection of full-measure sets on a countable dense set of phases
and extend by continuity. There are finitely many requests and patterns
at fixed N.

Put d=e_b−e_i, where e_h is the h-th coordinate vector. Divide the
target by its common phase zᵢ^k. On a basis word of weight ℓ the desired
phase is now z^(ℓd). As in the [one-qubit Fourier argument](program.md),
each successful Kraus operator must induce the same scalar polynomial
on every data weight after removing this phase. The scalar is a finite
polynomial by the weight-zero equation. Its coefficient at m is obtained
from the program coefficient at m+ℓd for every ℓ. Summing coefficient
norms squared over the successful operators and using contractivity
bounds them by the smallest program mass among those k+1 positions.

Let w(m) be the unnormalized mass of type m in this component, zero
off its support. Parseval thus bounds its phase-averaged contribution by

    Σ_m min { w(m+ℓd) : 0 ≤ ℓ ≤ k }.

Each line has fixed spectator count, or equivalently fixed M=mᵢ+m_b.
On each line omit any k consecutive values h through h+k−1 of m_b.
Starts below h can be charged to their first mass. Starts at or above h
can be charged to their last mass. These charges are distinct and miss
the omitted interval. Thus success is bounded by the mass outside it.
This argument never requires a physical measurement of M.

## Sample within the requested pair

Write T=qᵢ+q_b. On this line take a window containing all integers
strictly within k/2 of the estimate C=M q_b/T, with C=0 when T=0.
At most k integers qualify. Average over a uniform erased set. For
any given full word of counts m, T counts the members of the pair in
a size-t sample without replacement from N. Given T, q_b counts the
level-b letters in a size-T sample from a population of M with m_b such letters.
No symmetry of the input amplitudes is needed.

Define A_ib(m) as the probability that |m_b−C| ≥ k/2 under this sampling.
After summing over the erased words and preparation components, the
worst-case probability for a fixed pair is at most E[A_ib(m)].
In particular, for the occupation law of any one protocol,

    worst success ≤ E[(A_01(m)+A_02(m)+A_12(m))/3].

Maximizing separately for each request would discard the price of late
choice. Instead take a single sequence m/N → x on the closed simplex.
If xᵢ and x_b are positive, T/M → τ=1/4 in probability. For T>0 and M>1,
C is conditionally unbiased with

    Var(C | T) = mᵢ m_b (M−T) / [T(M−1)].

The [hypergeometric normal limit](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/ef0052a5acd69f8e5df60afda345038725f7cf6c/science/gaussian-window.md#the-normal-approximation-used-here)
with population M gives a centered normal limit for (C−m_b)/√N with
variance 3xᵢx_b/(xᵢ+x_b). This holds along every sequence with T/M → τ,
so averaging the bounded tail probability over T gives the same limit.

If either fraction vanishes and M grows, T ≥ M/8 with probability
tending to one by the hypergeometric variance bound Var(T) ≤ M.
On that event the displayed variance is O(min(mᵢ,m_b)) = o(N),
so Chebyshev gives a vanishing tail. For bounded M the error is at most
M even for T=0. Taking subsequences covers oscillation between these cases.

Consequently, with a=κ²/24,

    A_ib(m) → F_a(1/xᵢ + 1/x_b),     F_a(s) = erfc(√(as)),

where a missing letter gives zero. This is a continuous function on the
closed simplex with that convention. The error relative to evaluating
the limit function at m/N is uniformly o(1) by compactness. Otherwise
a violating sequence would have a convergent subsequence. The mean of
the three functions is the score S_a. The [optimization](crossover.md)
proves its maximum is precisely the stated answer.

## How the receiver reaches the bound

The [three-level filter and finite test](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/33eee5a9be13a48ff646ea92fe2158effec2da88/science/three-level-filter.md)
give the construction for every profile. Here is why conditioning in
the converse does not give the receiver extra power in the limit.

1. Use equal **type probabilities** in bands of width N^(2/3) around
   the distinct permutations of Nx, on their active letters. Within
   each type use equal amplitude magnitudes with fixed signs.
2. At a retained survivor type j, build one matrix A from the signed
   survivor vectors for **all** compatible erased words, normalizing
   each column. There are exponentially more rows than columns for
   any fixed positive-entropy profile. One choice of signs works for
   all masks and blocks with squared singular values at least 1−1/N.
3. Apply the scaled left inverse √(1−1/N) (A†A)⁻¹ A† coherently over j.
   It maps each column exactly to its own label on success. The label
   is produced from the survivors. Merely taking A† would leave overlaps.
4. Using its counts q, shift to m=j+q−ℓd and attenuate the k+1 amplitudes
   to their minimum. The same environment remains for every data weight.
   The success formula includes both filters. The sampled endpoint laws
   have the same T distribution. Their conditional overlap converges to
   the normal tail above. Each request averages over the three directions.

This uses exact known controls and can require exponential circuit size.
For the binary case there is also a simple way to remove private
randomness. Superpose the three signed binary programs with equal
amplitudes. Both active letters occur more than t times on every
supported word for large N. The surviving alphabet therefore identifies
the pair with certainty within each branch. Reading just this alphabet
selects each pair with probability 1/3 and retains its binary program.

## What optimality forces

For any asymptotically optimal protocol the measured occupation fractions
must concentrate near the maximizing profiles. Indeed on any closed set
a positive distance away, the continuous mean score is bounded strictly
below optimum. The uniform tail bound forces the probability of that set
to vanish. Above the switch, the three binary orientations must each
have limiting mass 1/3. Only the matching orientation contributes to
each individual pair bound, and every pair must attain the optimum.

At equality any subsequential limiting law has some mass c on the
balanced point and mass (1−c)/3 on each binary orientation, by the
same individual bounds. Mixing the two optimal designs realizes these
laws. This describes macroscopic occupations, without classifying all
quantum states. A single fixed type acquires only a global phase and
cannot by itself serve a nontrivial request.

[Overview](../README.md) · [Profile optimization](crossover.md) · [Learning route](../learning/README.md)
