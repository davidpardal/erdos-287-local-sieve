"""Finite sanity checks for the local sieve. Python >= 3.9, standard library."""
from collections import defaultdict, deque
from itertools import product
from math import prod


def primes(s):
    return [p for p in range(2*s+1, 3*s+1)
            if all(p % j for j in range(2, int(p**.5)+1))]


def patterns(s, prefix=(0,)):
    if prefix[-1] == s:
        yield prefix
    for gap in (1, 2):
        if prefix[-1]+gap <= s:
            yield from patterns(s, prefix+(prefix[-1]+gap,))


def direct(S, p, x):
    # Evaluate F and F' by the product rule, including poles.
    f, g = 1, 0
    for y in S:
        f, g = f*(x+y) % p, (g*(x+y)+f) % p
    return (f-g) % p == 0


def census(s):
    ps = primes(s)
    inv = {p: [0]+[pow(i, -1, p) for i in range(1, p)] for p in ps}
    total = passed = 0
    for S in patterns(s):
        total += 1
        good = True
        for p in ps:
            roots = {t for t in range(p) if t not in S
                     and sum(inv[p][(y-t) % p] for y in S) % p == 1}
            if s <= 10:
                assert roots == {t for t in range(p) if direct(S, p, -t)}
            good &= bool(roots)
        passed += good
    print(s, len(ps), total, passed)


def witness(s, poles):
    # The two unwanted blocks form a bipartite graph. A cycle with
    # alternating signs cancels both. Keep one that survives in block 0.
    graph = defaultdict(list)
    def label(col, i):
        a, b = col
        p, t = poles[i]
        return (i, (t-b)*pow(a, -1, p) % p)
    for col in product(range(1, 41), range(1, s//2+1)):
        start, end = (label(col, i) for i in (1, 2))
        queue = deque([start])
        paths = {start: []}
        while queue and end not in paths:
            u = queue.popleft()
            for v, edge in graph[u]:
                if v not in paths:
                    paths[v] = paths[u]+[edge]
                    queue.append(v)
        if end not in paths:
            graph[start].append((end, col))
            graph[end].append((start, col))
            continue
        cycle = paths[end]+[col]
        coeff = {e: (-1)**j for j, e in enumerate(cycle)}
        rows = defaultdict(int)
        for e, c in coeff.items():
            for i in range(3):
                rows[label(e, i)] += c
        assert all(i == 0 or not c for (i, u), c in rows.items())
        p0 = poles[0][0]
        if not any(c % p0 for c in rows.values()):
            continue
        mod = prod(set(p for p, t in poles))
        tested = 0
        for x in range(1, s//(3*max(a for a, b in cycle))+1):
            if any((a*x+b-t) % p == 0 for a, b in cycle for p, t in poles):
                continue
            left = sum(a*c*(mod//p)*pow(a*x+b-t, -1, p)
                       for (a, b), c in coeff.items() for p, t in poles)
            right = sum(c*(mod//p0)*pow(x-u, -1, p0)
                        for (i, u), c in rows.items() if i == 0 and c)
            assert (left-right) % mod == 0
            tested += 1
        assert tested
        print('poles', poles, 'alternating cycle', cycle, 'inputs', tested)
        return
    raise AssertionError('No witness')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    print('width primes patterns pass')
    for s in range(2, 19):
        census(s)
    p, q, r = primes(600)[:3]
    for fields in [(p, q, r), (p, p, q), (p, p, p)]:
        witness(600, list(zip(fields, (53, 223, 461))))
