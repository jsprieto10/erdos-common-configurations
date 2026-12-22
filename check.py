"""Exact finite checks for the overlap arguments, not an asymptotic proof."""


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def scale(t, a):
    return t * a[0], t * a[1]


def subsets(points):
    for mask in range(1, 1 << len(points)):
        yield {p for j, p in enumerate(points) if mask & (1 << j)}


def offsets(points, step, length):
    result = {}
    for t in range(length):
        for p in points:
            b = sub(p, scale(t, step))
            result.setdefault(b, set()).add(t)
    return result


def scenarios(points):
    # Take one representative of each sign pair of nonzero steps.
    for a in subsets(points):
        d = {sub(x, y) for x in a for y in a}
        dd = {add(x, y) for x in d for y in d}
        trip = {add(x, y) for x in a for y in dd}
        assert len(trip) * len(a) ** 4 <= len(d) ** 5
        for v in sorted(dd):
            if v <= (0, 0):
                continue
            length = 2
            while scale(length - 1, v) in dd:
                table = offsets(a, v, length)
                assert table.keys() <= trip
                assert sum(map(len, table.values())) == length * len(a)
                for b, ts in table.items():
                    assert ts == {t for t in range(length)
                                  if add(b, scale(t, v)) in a}
                yield length, table, len(a), len(d)
                length += 1


def pairs():
    grouped = {}
    for m, table, n, d in scenarios([(x, y) for x in range(3) for y in range(2)]):
        grouped.setdefault(m, []).append((table, n, d))
    count = 0
    for m, cases in grouped.items():
        for i, (a, n, d) in enumerate(cases):
            for b, k, e in cases[:i + 1]:
                sizes = [len(s & t) for s in a.values() for t in b.values()]
                assert sum(sizes) == m * n * k
                assert max(sizes) * len(a) * len(b) >= m * n * k
                assert max(sizes) * (d * e) ** 5 >= m * (n * k) ** 5
                count += 1
    print('progression scenarios:', sum(map(len, grouped.values())))
    print('unordered pairs with equal length (including repeats):', count)


def three_sets():
    # Check a nontrivial exact fibre bound, using nonparallel directions.
    m = 81
    steps = [(1, 2), (3, -1), (0, 1)]
    sets = [{add((i, 4), scale(t, v)) for t in range(m) if t % 5 != i}
            for i, v in enumerate(steps)]
    a, b, c = [offsets(s, v, m) for s, v in zip(sets, steps)]
    best = max((s & t & u for s in a.values() for t in b.values()
                for u in c.values()), key=len)
    numerator = m * len(sets[0]) * len(sets[1]) * len(sets[2])
    denominator = len(a) * len(b) * len(c)
    assert len(best) * denominator >= numerator > 2 * denominator
    print('three-direction maximum fibre:', len(best))


def triangular_overlap():
    # (x,y) represents x + y*exp(2*pi*i/3); this is an invertible real map.
    for radius in range(3, 16):
        axis = range(-2 * radius, 2 * radius + 1)
        disk = {(x, y) for x in axis for y in axis
                if x*x - x*y + y*y <= radius*radius}
        a = {(x, y) for x, y in disk if (2*x + y) % 5 != 0}
        b = {(x, y) for x, y in disk if (x + y) % 3 != 0}
        shifts = {}
        for x in a:
            for y in b:
                v = sub(y, x)
                shifts[v] = shifts.get(v, 0) + 1
        v = max(shifts, key=shifts.get)
        common = {x for x in a if add(x, v) in b}
        assert len(common) == shifts[v]
        assert len(common) * len(shifts) >= len(a) * len(b)
        assert len(shifts) <= (4 * radius + 1) ** 2
        p, q = sorted(common)[:2]
        u, w = sub(q, p)
        assert any(u * (y - p[1]) != w * (x - p[0]) for x, y in common)
    print('triangular-lattice pairs:', 13)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def shapes(grid, trace):
    # z = x + y*w, with w*w = trace*w - 1. Use ordered side ratios.
    ratios = set()
    for origin in grid:
        for p in grid:
            if origin == p:
                continue
            a, b = sub(p, origin)
            denom = a*a + trace*a*b + b*b
            for q in grid:
                if q in (origin, p):
                    continue
                c, d = sub(q, origin)
                num = a*c + trace*b*c + b*d
                coef = a*d - b*c
                g = gcd(gcd(num, coef), denom)
                ratios.add((num // g, coef // g, denom // g))
    return ratios


def different_fields():
    # Compare Q(i) to Q(exp(2*pi*i/3)) by exact arithmetic. In either
    # basis a nonzero second coefficient has nonzero imaginary part,
    # a rational multiple of 1 or sqrt(3)/2 respectively. Equality,
    # even allowing conjugation, forces both coefficients to vanish.
    for m in range(2, 8):
        grid = [(a, b) for a in range(m) for b in range(m)]
        left, right = [shapes(grid, t) for t in (0, -1)]
        real_left = {v for v in left if not v[1]}
        real_right = {v for v in right if not v[1]}
        row = [(x, 0) for x in range(m)]
        assert real_left == real_right == shapes(row, 0)
        assert left - real_left and right - real_right
        # Any common pattern must be collinear. Any line in the
        # coefficient grid has at most m points; each row attains m.
        assert len(row) == m
    print('square vs triangular grid side lengths:', 6)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled.')
    pairs()
    three_sets()
    triangular_overlap()
    different_fields()
