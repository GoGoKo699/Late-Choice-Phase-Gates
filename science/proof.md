# An exact finite optimization

Join two count triples by an edge when a unit moves from one coordinate to another. For a nonempty vertex set A write e(A) for its internal undirected edges. Summing the three directional expressions from the [program](program.md) counts each edge once. At height u take A_u = {x : p_x ≥ u}. The objective is

    (1/3) ∫ e(A_u) du,      ∫ |A_u| du = 1,

with both integrals over positive u. Thus the best success is max_A e(A)/(3|A|). A uniform law on a maximizing A suffices.

## Counting occupied lines

Let h be the sum of the sizes of the three coordinate projections of A. Each line parallel to an edge direction fixes the third coordinate. A line with m occupied points contributes at most m−1 edges. Thus e(A) ≤ 3|A|−h, with equality for interval fibers in all three directions.

For each integer h between 3 and 3(N+1), let a,b,c be positive integers as equal as possible with sum h. Set

    s = min(N, floor((h−3)/2)),
    L(h) = number of (i,j,k) with i+j+k=s, 0 ≤ i < a, 0 ≤ j < b, 0 ≤ k < c.

**The exact minimum failure is min_h h/(3L(h)).**

To prove this, rank each coordinate among its attained values, starting from zero. In the product of the resulting three integer chains the image is an antichain, because distinct coordinatewise comparable triples could not originally have had the same sum. All ranks are at most N since each rank coordinate is at most its original integer.

A product of chains of total top rank h−3 splits into saturated chains whose end ranks add to h−3. For completeness, decompose the product of two chains by taking the bottom row and then the right column as one path. The remaining rectangle is translated up one rank with both side lengths reduced by one. Recurse. To multiply by a third chain repeat the rectangle rule on each chain times the new factor. Symmetry of the two endpoints is preserved. Each chain meeting the antichain passes through level s, since its starting rank is at most N and at most the middle rank. Hence level s bounds |A|.

Balancing chain lengths only increases level sizes. Indeed, for D_a = 1+z+⋯+z^(a−1) and b ≥ a+2,

    D_{a+1} D_{b−1} − D_a D_b = z^a + ⋯ + z^(b−2).

Multiplication by a third chain polynomial preserves the coefficient inequalities. Therefore |A| ≤ L(h), giving the lower bound on failure. Conversely translate the balanced level by adding N−s to one coordinate. It lies in the count triangle, has interval fibers and projection sum at most h. The corresponding failure is at most h/(3L(h)), proving equality after minimization. This gives a finite recipe with only linearly many candidate boxes.

---

[From a query program to a weighted triangle](program.md) · [The three failure scales](constants.md) · [References](../references/RELATED_WORK.md)
