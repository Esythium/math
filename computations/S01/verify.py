"""Finite checks for S01. Python 3.11+, standard library, assertions enabled.

These use small real matrix packets and exact integers. No arithmetic
cohomology, location of zeros or interpolation theorem is being computed.
"""
from itertools import combinations, permutations, product
from math import comb, gcd, prod
from random import Random


def mul(a, b):
    u, v, w, z = a
    r, s, t, h = b
    return (u*r+v*t, u*s+v*h, w*r+z*t, w*s+z*h)


def transpose(a):
    return a[0], a[2], a[1], a[3]


def trace(a):
    return a[0] + a[3]


def put(edges, i, j, blocks):
    edges[i, j] = blocks
    edges[j, i] = tuple(map(transpose, blocks))


def euler(widths, edges, half_m):
    """Expand over permutations, weighting each directed nonsingleton
    orbit by -m/2 times its trace. A transposition has one orientation.
    """
    value = 0
    for perm in permutations(range(len(widths))):
        seen = set()
        term = 1
        for i, j in enumerate(perm):
            if i in seen:
                continue
            if i == j:
                term *= widths[i]
                continue
            blocks = [(1, 0, 0, 1)] * len(half_m)
            u = i
            while u not in seen:
                seen.add(u)
                v = perm[u]
                if (u, v) not in edges:
                    term = 0
                    break
                blocks = [mul(a, b) for a, b in zip(edges[u, v], blocks)]
                u = v
            term *= -sum(h*trace(a) for h, a in zip(half_m, blocks))
            if not term:
                break
        value += term
    return value


def check_boxes():
    rng = Random(71933)
    half_m = (1, 2)

    def mat():
        return tuple(rng.randint(-2, 2) for _ in range(4))

    def packet():
        return tuple(mat() for _ in half_m)

    seen = flips = 0
    for b in range(3, 6):
        for k in range(3, b+1):
            path = [(i, i+1) for i in range(k-1)]
            for sign in (-1, 1):
                for _ in range(4):
                    twigs = [(i, rng.randrange(i)) for i in range(k, b)]
                    chord = (0, k-1)
                    selected = path + twigs + [chord]
                    # The background includes every chord of the complete graph.
                    base = {}
                    for i, j in combinations(range(b), 2):
                        put(base, i, j, packet())
                    w = [rng.randint(-4, 4) for _ in range(b)]
                    masses = {e: (rng.randint(1, 5), rng.randint(1, 5))
                              for e in selected}
                    step = {e: packet() for e in selected}
                    pin = 7
                    total = [0, 0]
                    for bits in product((0, 1), repeat=b):
                        for use_pin in (0, 1):
                            edges, widths = base.copy(), w[:]
                            for bit, e in zip(bits, selected):
                                if use_pin and e == chord:
                                    widths[k-1] += bit * pin
                                    continue
                                t = bit if e != chord or sign == 1 else bit-1
                                if not t:
                                    continue
                                i, j = e
                                a, c = masses[e]
                                widths[i] += t * a
                                widths[j] += t * c
                                put(edges, i, j, tuple(
                                    tuple(x+t*y for x, y in zip(A, B))
                                    for A, B in zip(base[e], step[e])))
                            total[use_pin] += (-1)**(b-sum(bits))*euler(
                                widths, edges, half_m)
                    mu, nu = (prod(masses[e][i] for e in path) for i in (0, 1))
                    branch = prod(masses[e][0] for e in twigs)
                    cross = rev = 0
                    for h, weight in enumerate(half_m):
                        # Direct Frobenius inner product, compared to the
                        # directed traces in the full permutation enumeration.
                        forward = reverse = (1, 0, 0, 1)
                        for edge in path:
                            forward = mul(step[edge][h], forward)
                            reverse = mul(reverse, step[edge][h])
                        c = step[chord][h]
                        cross += 2*weight*sum(x*y for x, y in zip(forward, c))
                        rev += 2*weight*sum(x*y for x, y in zip(reverse, c))
                    flips += cross != rev
                    a, c = masses[chord]
                    assert total == [branch*(mu*c+nu*a-cross), branch*mu*pin]
                    seen += 1
    assert flips > 0
    print(f"{seen} boxes, two differences each, {flips} distinguish product order")


def check_k4():
    # Two separate channels, each supported on a different four-cycle.
    # Negating one edge in each channel swaps the two trace values.
    cycles = [{(0, 1), (1, 2), (2, 3), (0, 3)},
              {(0, 1), (1, 3), (2, 3), (0, 2)}]
    examples = []
    for sign in (1, -1):
        edges = {}
        for e in combinations(range(4), 2):
            blocks = []
            for j, cycle in enumerate(cycles):
                v = (sign*(-1)**j if e == (0, 1) else 1) if e in cycle else 0
                blocks.append((v, 0, 0, 0))
            put(edges, *e, tuple(blocks))
        examples.append(edges)
    for w in product((5, 6), repeat=4):
        assert len({euler(w, g, (1, 1)) for g in examples}) == 1
    w = (5,)*4
    for cycle in cycles:
        masked = [{e: a for e, a in g.items() if tuple(sorted(e)) in cycle}
                  for g in examples]
        assert abs(euler(w, masked[0], (1, 1))-euler(w, masked[1], (1, 1))) == 4
    print("K4: 16 equal vertex values, two separating restrictions")


def rank(rows):
    """Exact rational rank via integer row operations."""
    pivots = {}
    for v in rows:
        for i, a in enumerate(v):
            if not a:
                continue
            if i not in pivots:
                pivots[i] = v
                break
            u = pivots[i]
            # Update the same list used by enumerate.
            v[:] = [u[i]*x - a*y for x, y in zip(v, u)]
            g = gcd(*v)
            if g > 1:
                v[:] = [x//g for x in v]
    return len(pivots)


def simplex(d, bound):
    if not d:
        yield ()
        return
    for i in range(bound+1):
        for t in simplex(d-1, bound-i):
            yield (i,)+t


def check_designs():
    count = 0
    for n in range(2, 7):
        subsets = [s for d in range(n) for s in combinations(range(n), d)]
        for r in range(1, n+1):
            rows = []
            for u in simplex(r+1, n-1):
                x = [sum(v*i**j for j, v in enumerate(u)) for i in range(1, n+1)]
                rows.append([prod(x[i] for i in s) for s in subsets])
            low = sum(len(s) < n-r for s in subsets)
            low_rank = rank(row[:low] for row in rows)
            full = rank(iter(rows))
            assert full == comb(n+1, r+1) + sum(comb(n, i) for i in range(1, r))
            assert full-low_rank == len(subsets)-low
            count += 1
    print(f"{count} integer designs: exact ranks and recovery of every target layer")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_boxes()
    check_k4()
    check_designs()
