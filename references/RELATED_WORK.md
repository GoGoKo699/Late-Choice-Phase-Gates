# Sources and scope

## Storage and retrieval

- M. Sedlák and M. Ziman, [Probabilistic storage and retrieval of qubit phase gates](https://arxiv.org/abs/2008.09555). The known-pair endpoint is the qubit phase problem. Its one-dimensional frequency ladder also explains the neighbor minimum used here.
- M. Sedlák, A. Bisio and M. Ziman, [Optimal probabilistic storage and retrieval of unitary channels](https://arxiv.org/abs/1809.04552). Learning an arbitrary whole unitary has different symmetries and a different target.

The finite optimization here handles one memory that must serve three possible requests. It uses the classical symmetric-chain argument for products of chains, reproduced in the [finite proof](../science/proof.md). The comparison concerns exact one-shot heralding and does not extend to approximate multi-use programs.

## Exact batches after erasure

The one-shot benchmarks above assume intact storage. [Pavličko and Ziman](https://arxiv.org/abs/2211.07079) study noise in the queried channels. Here the calls are ideal and the loss acts before any decoding or compression. The success flag certifies the complete batch.

[Quantum Phase Gate Erasure](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/ef0052a5acd69f8e5df60afda345038725f7cf6c/science/gaussian-window.md) proves the binary normal overlap, local sampling estimate and simultaneous sign bound. Its [three-level extension](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/33eee5a9be13a48ff646ea92fe2158effec2da88/science/three-level-filter.md) constructs the survivor filter. The [common occupation converse](../science/quarter-loss.md) and [direct switch](../science/crossover.md) here optimize the late choice. Optimizing three binary tasks independently would allow the storage probe to depend on a future request.

## Educational sources

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The quarter-loss bridge uses §§2.1.3, 2.2.2 and 2.3.1.

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition. See the [bridge](../learning/README.md) for the sections and notation.

[Overview](../README.md) · [From a query program to a weighted triangle](../science/program.md)
