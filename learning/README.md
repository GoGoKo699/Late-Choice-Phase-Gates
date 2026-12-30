# Learning route · A phase gate with a late choice of levels

## From the source to the problem

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

Sections 2.2.7, 4.3 and 8.2.2–8.2.3 connect relative phases, controlled operations and environment records. Write the success flag explicitly. Tracing out the environment must preserve the off-diagonal input matrix unit. Hence the residual label after the controlled subtraction must be identical on both branches. The extra step is to enforce that equality before knowing which pair will be asked for.

## From erasure to the success flag

For the quarter-loss problem use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018), [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf). Start in §2.1.3 and expand the partial trace over the erased sites. Label each term by the missing word. In §2.2.2 represent each term by its positive Choi matrix. The sum on success has rank at most one, so a nonzero component can only implement the requested gate up to a scalar.

Now revisit measurements in §2.3.1. A receiver sees only the positions. For each survivor count it can build a contraction with one output label per possible missing word. Check that the successful operator has squared norm at most one before adding the failure outcome. Compare the extracted label with the unobservable index of the partial trace. The [sampling bound](../science/quarter-loss.md) and [optimization over the triangle](../science/crossover.md) use this distinction to connect the physical model to a three-variable inequality.

## Thirty milestones

The memory model and coherent success condition precede the combinatorial optimization. The first 15 build the background. The remaining 15 develop the argument. Read each step after the one above it. The links give the derivations and any additional dependencies.

### Background and preliminaries

**M01 · Which phase is unobservable?** Remove one common phase from a diagonal gate. [From a query program to a weighted triangle](../science/program.md)

**M02 · What is the delayed task?** Separate query time from request and data arrival. [From a query program to a weighted triangle](../science/program.md)

**M03 · What counts as one call?** Distinguish a full forward use from a controlled bypass. [From a query program to a weighted triangle](../science/program.md)

**M04 · What does exact retrieval demand?** Include entangled data in the success criterion. [From a query program to a weighted triangle](../science/program.md)

**M05 · How are adaptive choices represented?** Keep their outcomes in purification registers. [From a query program to a weighted triangle](../science/program.md)

**M06 · Which frequency does a word carry?** Count occurrences of each of the three levels. [From a query program to a weighted triangle](../science/program.md)

**M07 · Why a triangle?** Impose the total call count on the exponent vector. [From a query program to a weighted triangle](../science/program.md)

**M08 · How is the coefficient mass normalized?** Average the program norm over phases. [From a query program to a weighted triangle](../science/program.md)

**M09 · How do amplitudes survive a flag?** Represent success by a contraction into an environment. [From a query program to a weighted triangle](../science/program.md)

**M10 · What unifies the two branches?** Use coherence of success to require a common residual vector. [From a query program to a weighted triangle](../science/program.md)

**M11 · Why subtract a basis vector?** Align the two shifted Fourier expansions. [From a query program to a weighted triangle](../science/program.md)

**M12 · Which weight limits success?** Apply contractivity to the smaller coefficient. [From a query program to a weighted triangle](../science/program.md)

**M13 · How is the memory made?** Apply parallel calls to a coherent sorted word. [From a query program to a weighted triangle](../science/program.md)

**M14 · How does the flag erase branch information?** Equalize amplitudes after a controlled shift. [From a query program to a weighted triangle](../science/program.md)

**M15 · How is worst-case performance obtained?** Randomize the labeling without changing the stored dimension. [From a query program to a weighted triangle](../science/program.md)

### Narrative and innovation

**M16 · How are directions combined?** Count internal undirected edges exactly once. [An exact finite optimization](../science/proof.md)

**M17 · Why can weights be uniform?** Integrate the nested level sets of the masses. [An exact finite optimization](../science/proof.md)

**M18 · What costs one edge?** Find the unavoidable deficit per occupied line. [An exact finite optimization](../science/proof.md)

**M19 · Why compress projections?** Transform irregular coordinates into an antichain of small ranks. [An exact finite optimization](../science/proof.md)

**M20 · How do symmetric chains arise?** Peel a rectangle and iterate over the third factor. [An exact finite optimization](../science/proof.md)

**M21 · Which level bounds the antichain?** Locate the last common level permitted by the rank cap. [An exact finite optimization](../science/proof.md)

**M22 · Why balance side lengths?** Compare adjacent products of chain polynomials. [An exact finite optimization](../science/proof.md)

**M23 · How is the bound attained?** Translate a balanced level and verify its fibers. [An exact finite optimization](../science/proof.md)

**M24 · What survives scaling?** Express the normalized box sum and level in one variable. [The three failure scales](../science/constants.md)

**M25 · How do caps change area?** Count the three truncated corners by inclusion-exclusion. [The three failure scales](../science/constants.md)

**M26 · Where is the minimum?** Compare the small boxes with the stationary point on larger ones. [The three failure scales](../science/constants.md)

**M27 · Why does integrality disappear?** Round the optimizer and bound minimizing subsequences. [The three failure scales](../science/constants.md)

**M28 · Which ladder serves a known pair?** Optimize a single line of frequencies. [The three failure scales](../science/constants.md)

**M29 · What is lost with three outputs?** Bound each shared amplitude by a weighted mean. [The three failure scales](../science/constants.md)

**M30 · What does delayed choice cost?** Compare the three exact tasks at common query budget. [The three failure scales](../science/constants.md)

Return to M09–M12 for the [quarter-loss experiment](../science/quarter-loss.md). Fix the spectator count and turn a unit shift into a window of k+1 weights. Use the conditional variance to explain why the requested pair has effective size proportional to the harmonic mean of its fractions. Then [balance the two largest fractions](../science/crossover.md) and show why the only interior stationary point on the resulting open arc is a minimum. Explain how the optimal occupation law changes even though both success curves are smooth.

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)
