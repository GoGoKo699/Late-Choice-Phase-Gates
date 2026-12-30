# A phase gate with a late choice of levels

Use an unknown diagonal qutrit gate N times. The request for two of its phases and the data qubit arrive after storage. First consider storage without loss. On success the device must implement the requested gate exactly, including on entangled inputs.

| What has to be stored? | Optimal worst-case failure |
|---|---|
| One pair known in advance | 1/(N+1) |
| Any one pair chosen later | (1 + √(2/3) + o(1))/N |
| The whole diagonal qutrit gate | 2/(N+2) |

The intermediate constant comes from cutting the corners off the triangle of all occupation counts. A uniform superposition on the optimal subset, a random relabeling of the three levels and a coherent shift at retrieval suffice. The number of stored quantum labels is at most (N+1)(N+2)/2. The lossless finite formula applies even to adaptive storage with unrestricted quantum memory. It counts forward calls, with arbitrary known controls and no inverse or controlled bypass of the unknown device.

## When a quarter of the probes disappear

Suppose that all N calls occur in parallel and any quarter of their outputs are lost immediately. Only their positions are flagged. The pair and a batch of about κ√N data qubits arrive later. No quantum memory is protected.

**The best limiting probability of exact success switches directly at κ ≈ 3.3642750776.** With Φ the standard normal distribution function, the two choices are

| Storage strategy | Limiting success | When optimal |
|---|---|---|
| All three levels equally | 2Φ(−κ/√2) | Below the crossing |
| One uniformly chosen pair, split equally | (2/3)Φ(−κ/√3) | Above the crossing |

Both work at equality. These fractions describe bands of counts. A single count triple carries only a global phase. Choosing a pair gains width along that direction but costs a factor of three when serving a later request.

The [quarter-loss converse](science/quarter-loss.md) keeps one occupation law for all requests. The [optimization and numerical certificate](science/crossover.md) rule out an intermediate profile. [Quantum Phase Gate Erasure](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure) supplies the [matching receiver](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/33eee5a9be13a48ff646ea92fe2158effec2da88/science/three-level-filter.md). A fixed signed probe and a coherent filter on the survivors suffice, with potentially exponential control cost.

## Read the lossless argument

1. [From a query program to a weighted triangle](science/program.md)
2. [An exact finite optimization](science/proof.md)
3. [The three failure scales](science/constants.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run the two checks from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
python3 -B verification/check_crossover.py
~~~

Enumeration of every nonempty subset for N=1 through 4 matches the balanced-level formula using rational arithmetic. The [second program](verification/check_crossover.py) uses rational bounds to locate the crossover and compare three profiles. The limiting claims use the separate proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
