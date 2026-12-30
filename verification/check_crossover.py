"""Certify the quarter-loss table and crossover bracket using rationals."""
from fractions import Fraction as Q
from math import isqrt


def series_bounds(u, *, factorial):
    """Bracket sum_j (-u)^j / (2j+1), with optional extra 1/j!."""
    # The omitted tail decreases in magnitude for u <= 4 with factorial,
    # or u < 1 without. The partial sums through j=40 and j=41 enclose it.
    if not (0 < u <= 4 if factorial else 0 < u < 1):
        raise ValueError("outside series bounds")
    term = total = Q(1)
    for j in range(1, 42):
        term *= -u * (2*j - 1) / (2*j + 1)
        if factorial:
            term /= j
        total += term
    return total, total - term


def atan_inverse(n):
    return tuple(v/n for v in series_bounds(Q(1, n*n), factorial=False))


# Machin's identity for pi.
u_lo, u_hi = atan_inverse(5)
v_lo, v_hi = atan_inverse(239)
PI_LO, PI_HI = 16*u_lo - 4*v_hi, 16*u_hi - 4*v_lo


ROOT_SCALE = 10**32


def sqrt_floor(x):
    scale = ROOT_SCALE
    return Q(isqrt((scale*scale*x.numerator) // x.denominator), scale)


def tail(u):
    """Bounds for erfc(sqrt(u)) by integrating the exponential series."""
    low, high = series_bounds(u, factorial=True)
    root_lo = sqrt_floor(u/PI_HI)
    root_hi = sqrt_floor(u/PI_LO) + Q(1, ROOT_SCALE)
    if low <= 0:
        raise ArithmeticError("series too short")
    return 1 - 2*root_hi*high, 1 - 2*root_lo*low


def rounded(interval):
    """Both endpoints must give the same value to 15 decimal places."""
    scale = 10**15
    lo, hi = interval
    n = int(scale*lo + Q(1, 2))
    if not 0 <= lo <= hi < 1 or not 2*n-1 < 2*scale*lo <= 2*scale*hi < 2*n+1:
        raise ArithmeticError("uncertain rounding")
    return f"0.{n:015d}"


def check(kappa, balanced_wins, expected=None):
    a = Q(kappa)**2 / 24
    balanced = tail(6*a)
    binary = tuple(v/3 for v in tail(4*a))
    better, worse = (balanced, binary) if balanced_wins else (binary, balanced)
    if a >= Q(1, 2) or better[0] <= worse[1]:
        raise ArithmeticError(f"failed crossover test at {kappa}")
    print(kappa, "balanced wins" if balanced_wins else "binary wins")
    if expected:
        unequal = tuple((x + 2*y)/3 for x, y in zip(tail(5*a), tail(15*a/2)))
        values = tuple(map(rounded, (balanced, binary, unequal)))
        if values != expected or unequal[1] >= worse[0]:
            raise ArithmeticError("failed profile comparison")
        print("  balanced, binary, unequal", *values)


if __name__ == "__main__":
    check("3.364275", True,
          ("0.017364307426829", "0.017364306648483", "0.015175317996350"))
    check("3.3642751", False,
          ("0.017364304096009", "0.017364304320343", "0.015175315148344"))
    check("3.36427507762651189", True)
    check("3.36427507762651190", False)
