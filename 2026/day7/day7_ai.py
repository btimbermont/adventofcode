"""Day 7 part 2: solve all locations as a linear system, then find the giant X."""
import sys
from collections import Counter, defaultdict
from fractions import Fraction


def parse(lines):
    """Turn each instruction into one linear equation per axis.

    An equation is (coeffs, const_x, const_y), meaning sum(coef * var) == const.
    """
    eqs = []
    names = set()
    for line in lines:
        w = line.split()
        if not w:
            continue
        names.add(w[0])
        if w[2] == 'at':                      # A is at x,y      ->  A = (x, y)
            x, y = map(int, w[3].split(','))
            eqs.append(({w[0]: 1}, x, y))
        elif w[-2] == 'from':                 # B is dx,dy from A ->  B - A = (dx, dy)
            dx, dy = map(int, w[2].split(','))
            names.add(w[-1])
            eqs.append(({w[0]: 1, w[-1]: -1}, dx, dy))
        elif w[2] == 'between':               # Z is between X and Y -> 2Z - X - Y = 0
            a, b = w[3], w[5]
            names.update((a, b))
            coeffs = defaultdict(int)
            coeffs[w[0]] += 2
            coeffs[a] -= 1
            coeffs[b] -= 1
            eqs.append((dict(coeffs), 0, 0))
        else:
            raise ValueError(f'Cannot parse: {line}')
    return eqs, names


def solve(equations):
    """Sparse Gauss-Jordan elimination with exact fractions.

    Returns {var: value} for every variable that the equations pin down
    uniquely. Variables that still depend on free unknowns are left out.
    """
    rows = {}                    # pivot -> (coeffs over free vars, const): pivot = const - sum(c*v)
    occurs = defaultdict(set)    # free var -> pivots whose row mentions it

    for coeffs, const in equations:
        coeffs = {v: Fraction(c) for v, c in coeffs.items() if c}
        const = Fraction(const)
        # substitute everything we already have a pivot row for
        for v in [v for v in coeffs if v in rows]:
            c = coeffs.pop(v)
            rc, rconst = rows[v]
            const -= c * rconst
            for u, cu in rc.items():
                coeffs[u] = coeffs.get(u, 0) - c * cu
                if coeffs[u] == 0:
                    del coeffs[u]
        if not coeffs:
            continue             # redundant (or inconsistent) equation
        # new pivot: the variable referenced by the fewest rows keeps things sparse
        p = min(coeffs, key=lambda v: len(occurs[v]))
        cp = coeffs.pop(p)
        prow = {u: c / cp for u, c in coeffs.items()}
        pconst = const / cp
        # eliminate p from all existing rows
        for q in occurs.pop(p, ()):
            qc, qconst = rows[q]
            c = qc.pop(p)
            qconst -= c * pconst
            for u, cu in prow.items():
                new = qc.get(u, 0) - c * cu
                if new == 0:
                    qc.pop(u, None)
                    occurs[u].discard(q)
                else:
                    qc[u] = new
                    occurs[u].add(q)
            rows[q] = (qc, qconst)
        rows[p] = (prow, pconst)
        for u in prow:
            occurs[u].add(p)

    return {v: const for v, (rc, const) in rows.items() if not rc}


def locate_all(lines):
    eqs, names = parse(lines)
    xs = solve((c, x) for c, x, _ in eqs)
    ys = solve((c, y) for c, _, y in eqs)
    known = {}
    for n in names:
        if n in xs and n in ys:
            x, y = xs[n], ys[n]
            known[n] = (int(x) if x.denominator == 1 else x,
                        int(y) if y.denominator == 1 else y)
    return known, names


def find_x(points, top=3):
    """An X is two diagonal lines: one with constant x-y, one with constant x+y."""
    diag = Counter(x - y for x, y in points)       # "\" direction
    anti = Counter(x + y for x, y in points)       # "/" direction
    print('Most populated "\\" diagonals (x-y, count):', diag.most_common(top))
    print('Most populated "/" diagonals (x+y, count):', anti.most_common(top))
    d, _ = diag.most_common(1)[0]
    a, _ = anti.most_common(1)[0]
    # x - y = d and x + y = a  ->  centre of the X
    return Fraction(a + d, 2), Fraction(a - d, 2)


if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    with open(path) as f:
        lines = [l.strip() for l in f if l.strip()]

    known, names = locate_all(lines)
    print('part 1:', known.get('SHOVEL'))
    print(f'located {len(known)} of {len(names)} locations')
    if 'X' in names:
        print('there is a location literally named X:', known.get('X'))

    cx, cy = find_x(list(known.values()))
    print('centre of the giant X:', cx, cy)

    if '--plot' in sys.argv:
        import matplotlib.pyplot as plt
        pts = list(known.values())
        plt.figure(figsize=(10, 10))
        plt.scatter([float(p[0]) for p in pts], [float(p[1]) for p in pts], s=2)
        plt.gca().invert_yaxis()
        plt.gca().set_aspect('equal')
        plt.savefig('day7.png', dpi=150)
        print('wrote day7.png')