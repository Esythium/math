"""Exact checks for Tight Degenerations and the Minimum Asymptotic Subrank of Three-Tensors.

Run with Python 3.11 or later. Only the standard library is needed.
The paper proves the hypergraph estimates independently of this script.
All decimals in the input below denote rational numbers.
"""

from fractions import Fraction as Q
from functools import cache
from math import lcm, prod


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def log_series(y):
    """Enclose ln(y) for 1 <= y <= 2 by 32 terms and a geometric tail."""
    require(1 <= y <= 2, "logarithm outside normalized interval")
    x = (y - 1) / (y + 1)
    term = x
    lower = Q(0)
    for k in range(32):
        lower += 2 * term / (2 * k + 1)
        term *= x * x
    return lower, lower + 2 * term / (65 * (1 - x * x))


LOG2 = log_series(Q(2))


@cache
def log_bounds(y):
    """Enclose ln(y) for rational y >= 1."""
    y = Q(y)
    require(y >= 1, "expected a rational argument >= 1")
    exponent = 0
    while y >= 2:
        exponent += 1
        y /= 2
    part = log_series(y)
    return tuple(part[i] + exponent * LOG2[i] for i in (0, 1))


def arm_bounds(D, t):
    """Enclose ln(2) L_D(t) using the D equal noncentral weights."""
    center = log_bounds(1 / (1 - t))
    leaves = log_bounds(D / t)
    return tuple((1 - t) * center[i] + t * leaves[i] for i in (0, 1))


def check_root(D, t_left, t_right, q_left, q_right):
    lo, hi, lower, upper = map(Q, (t_left, t_right, q_left, q_right))
    require(Q(D, 2 * D + 2) < lo < hi < Q(1, 2), "wrong crossing branch")
    left, right = arm_bounds(D, lo), arm_bounds(D, hi)
    require(arm_bounds(D, 2 * lo)[0] > left[1], "left sign")
    require(arm_bounds(D, 2 * hi)[1] < right[0], "right sign")
    require(log_bounds(lower)[1] < left[0], "lower value")
    require(log_bounds(upper)[0] > right[1], "upper value")
    print(f"D = {D}: {t_left} < t_D < {t_right}, "
          f"{q_left} < q_{D + 1} < {q_right}")


def less_entropy(p, q):
    """Compare H(p) < H(q) by integer powers at a common denominator."""
    require(sum(p) == sum(q) == 1, "bad distribution")
    require(min(p + q) > 0, "expected positive counts")
    n = lcm(*(x.denominator for x in p + q))

    def J(dist):
        counts = (int(n * x) for x in dist)
        return prod(k**k for k in counts)

    return J(p) > J(q)


def check_small(D, a, b, counts):
    def P(d):
        return [(1 + d) / 2] + [(1 - d) / (2 * D)] * D

    def V(d):
        return [d] + [(1 - d) / D] * D

    mu = [Q(k, 12) for k in counts]
    require(less_entropy(V(a), P(a)), "left center mass")
    require(less_entropy(P(b), V(b)), "right center mass")
    require(less_entropy(P(a), mu), "dispersed positions")
    require((1 - b)**2 > D**2 * b * (1 + b), "derivative sign")


def check_covers():
    """Check a weaker degree cap than Appendix A, for m > 2(r-1).

    A vertex of degree d accounts for d edges. The other m-d edges
    have distinct private vertices among at most r-1 + 2(r-d) vertices.
    Thus d <= 3r-m-1, without the one-vertex saving of the proof.
    Together with the cap r-1 this gives the bound d used below.
    For m > 2(r-1), a maximum degree of at least two is necessary,
    so m <= 3r-3. Each of the r counts starts at one. Add as many
    units as possible to the largest counts first, up to d. This
    minimizes entropy by majorization. The last inequality compares
    the resulting entropy to log_2(2 sqrt(r-1)) after clearing powers.
    """
    checked = 0
    for r in range(3, 61):
        for m in range(2 * r - 1, 3 * r - 2):
            d = min(r - 1, 3 * r - m - 1)
            if m > r * d:
                continue
            full, extra = divmod(m - r, d - 1)
            product = d**(full * d) * (extra + 1)**(extra + 1)
            require(m**(2 * m) > (4 * (r - 1))**m * product**2,
                    f"degree comparison failed at r={r}, m={m}")
            checked += 1
    require(checked == 1712, "case count")
    print(f"{checked} degree comparisons passed with the weaker cap.")


def main():
    check_root(2, "0.43595487745978", "0.43595487745980",
               "2.683446398538", "2.683446398539")
    check_root(3, "0.48054631826789", "0.48054631826791",
               "3.388285999080", "3.388285999081")
    check_small(2, Q(1, 8), Q(1, 7), (5, 5, 2))
    check_small(3, Q(1, 32), Q(1, 16), (5, 4, 2, 1))
    require(5**5 * 3**6 < 2**6 * 4**8, "full-degree comparison")
    require(61**4 > 64 * 60**3, "large-dimension endpoint")
    require(Q(25, 8)**5 > 2**8, "first endpoint of K")
    require(Q(138**2, 4 * 59)**69 > 80**69 > 40**80,
            "second endpoint of K")
    check_covers()
    print("All numerical checks passed.")


if __name__ == "__main__":
    main()
