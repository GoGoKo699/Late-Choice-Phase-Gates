# Why the optimum switches directly

The [quarter-loss bound](quarter-loss.md) assigns a score to each triple of
occupation fractions x, y, z ≥ 0 with x+y+z=1. Write a=κ²/24 for κ>0 and
use 1/0=∞ and F_a(∞)=0. The score is

    F_a(s) = erfc(√(as)),
    3S_a(x,y,z) = F_a(1/x+1/y) + F_a(1/x+1/z) + F_a(1/y+1/z).

**The maximum is the larger of F_a(6) and F_a(4)/3.** Up to permutation,
the only maximizing profiles are (1/3,1/3,1/3) below the crossing and
(1/2,1/2,0) above it. At the crossing both maximize. This statement
concerns limiting occupation profiles. Randomizing the binary pair
uniformly gives its average score for every request.

## Equalize the two largest fractions

First take 0 < a ≤ 1/2 and order x ≥ y ≥ z. For z=0 only the first
pair can score, and 1/x+1/y is smallest at x=y=1/2. For z>0 hold z
fixed and increase x at the expense of y. Set

    s_uv = 1/u + 1/v,       w_uv = exp(−a s_uv)/√s_uv.

The derivative of 3S_a in this direction, divided by √(a/π), is

    w_xy (1/x² − 1/y²) + w_xz/x² − w_yz/y².

If x ≥ √2 y then w_xz ≤ w_xy, so the derivative is strictly negative.
If y < x < √2 y then y > 1/(2+√2). The function f(u)=F_a(1/u+1/z)
is increasing and strictly concave on [y,x], since

    u² f″(u)/f′(u) = a + uz/(2(u+z)) − 2u ≤ 1/2 − 7u/4 < 0.

Thus the last two terms together have the sign of f′(x)−f′(y) < 0 and the first is
negative as well. In either case bringing x and y together strictly
improves the score.

## The remaining curve has an interior minimum

Parameterize x=y=r/(2r+1) and z=1/(2r+1) for r ≥ 1. The two distinct
pair arguments are p=4+2/r and q=3+2r+1/r. Differentiating
G(r)=F_a(p)+2F_a(q) gives the sign of

    exp(−ap)/√p − (2r²−1) exp(−aq)/√q.

Taking the log of the ratio of the two positive terms gives the same sign,
since q/p=(r+1)/2. This log is

    L(r) = a(2r−1−1/r) + (1/2) ln((r+1)/2) − ln(2r²−1).

We have L(1)=0, L′(1)=3a+1/4−4 < 0 and L(r)→∞. Moreover,

    L″(r) = −2a/r³ − 1/(2(r+1)²) + 4(2r²+1)/(2r²−1)²
          > (3/2−2a)/r² > 0.

Hence L has just one more zero. G strictly decreases and then strictly
increases. Its maximum on the closed arc occurs only at r=1 or r=∞,
giving respectively 3F_a(6) and F_a(4).

## Why the binary pair stays optimal

For b>a>0, F_b(s)/F_a(s) decreases strictly in s. Indeed,

    F_a(s) = √(a/π) ∫[s,∞) exp(−au) du/√u.

The ratio is the weighted mean of the strictly decreasing function
√(b/a) exp(−(b−a)u) over that tail. Raising the lower limit removes
its largest values. In particular F_a(6)/F_a(4) decreases strictly
with a. The signs below locate its unique crossing of 1/3 at
a⋆=κ⋆²/24 < 1/2.

Every pair argument s is at least 4, since 1/x+1/y ≥ 4/(x+y).
For b>a⋆ the ratio bound gives

    3S_b ≤ [F_b(4)/F_{a⋆}(4)] 3S_{a⋆} ≤ F_b(4).

Equality requires every finite argument to equal 4, forcing the binary
profile. This covers arbitrarily large batches on the square-root scale.

## A numerical check close to the crossing

The table compares scores. For (2/5,2/5,1/5) the pair arguments
are 5, 15/2 and 15/2, so even the upper bound lies below both benchmarks.

| κ | Balanced | Uniform binary pair | Random permutation of (2/5,2/5,1/5) |
|---|---:|---:|---:|
| 3.364275 | 0.017364307426829 | 0.017364306648483 | 0.015175317996350 |
| 3.3642751 | 0.017364304096009 | 0.017364304320343 | 0.015175315148344 |

At 3.364275 the balanced advantage is only about 7.78 × 10⁻¹⁰.
The [rational interval check](../verification/check_crossover.py)
certifies the rounded entries and opposite signs at the ends of

    3.36427507762651189 < κ⋆ < 3.36427507762651190.

The derivative argument covers the entire simplex, including profiles
arbitrarily close to either endpoint.
