"""Finite tests for the supplement. No floating-point arithmetic or dependencies."""
from collections import defaultdict
from itertools import combinations, product
from math import isqrt


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def rank_test(s, pairs):
    """Certify a lower bound by reducing the incidence columns modulo two."""
    assert all(2*s < p <= 3*s and prime(p) and 0 <= t < p for p, t in pairs)
    assert len(set(pairs)) == len(pairs)
    first16 = [p for p in range(2, 54) if prime(p)]
    assert len(first16) == 16
    slopes = [p*q for p, q in combinations(first16, 2)]
    assert len(set(slopes)) == 120 and max(slopes) < 2*s
    rows = sum(p for p, t in pairs)
    # A nonzero minor over F_2 is odd over Z, hence nonzero over R.
    # Stop once the bound checked in this example is certified.
    target = rows - s//4
    pivots = {}
    seen = 0
    for a in slopes:
        inverses = [pow(a, -1, p) for p, t in pairs]
        for b in range(1, s//2+1):
            v = offset = 0
            for (p, t), inv in zip(pairs, inverses):
                v |= 1 << (offset + ((t-b)*inv % p))
                offset += p
            seen += 1
            while v:
                i = v.bit_length()-1
                if i not in pivots:
                    pivots[i] = v
                    break
                v ^= pivots[i]
            if len(pivots) >= target:
                print('pairs', pairs, 'rows', rows, 'rank >=', len(pivots),
                      'columns examined', seen)
                return
    raise AssertionError((len(pivots), target))


def patterns(s):
    """Membership bit masks, including the two endpoints."""
    for x in range(1 << (s-1)):
        mask = 1 | (x << 1) | (1 << s)
        if mask | (mask >> 1) == (1 << (s+1))-1:
            yield mask


def blocks(s, pats):
    """Exhaust every compatible prescription of up to two interior omissions."""
    total = joint = 0
    for k in range(3):
        for omitted in combinations(range(1, s), k):
            pins = sum(1 << i for i in omitted)
            compatible = [m for m in pats if not m & pins]
            if not compatible:
                continue
            for residue in range(4):
                centers = [y for y in range(3, s-2) if y % 4 == residue
                           and all(abs(y-i) > 2 for i in omitted)]
                if not centers:
                    continue
                shifts = [y-1 for y in centers]
                inside = sum(7 << left for left in shifts)
                groups = defaultdict(set)
                for m in compatible:
                    groups[m & ~inside].add(tuple((m >> i) & 7 for i in shifts))
                for fillings in groups.values():
                    marginals = [set(values) for values in zip(*fillings)]
                    assert all({0b111, 0b101} <= values for values in marginals)
                    assert fillings == set(product(*marginals))
                    total += 1
                    joint += len(shifts) >= 2
    return total, joint


def omission_test(s, pats):
    """Check injectivity for all patterns avoiding the forced sites."""
    count = 0
    for start in range(2, s+1):
        end = start+s
        forced = sum(1 << (p-start) for p in range(end//2+1, end+1) if prime(p))
        outputs = set()
        for m in pats:
            if m & forced:
                continue
            b = forced
            while True:
                out = m | b
                assert out in pats and out not in outputs
                assert (out & forced, out & ~forced) == (b, m)
                outputs.add(out)
                if not b:
                    break
                b = (b-1) & forced
        count += len(outputs)
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    s = 1300
    p, q, r = [n for n in range(2*s+1, 3*s+1) if prime(n)][:3]
    for fields in [(p, q, r), (p, p, q), (p, p, p)]:
        rank_test(s, list(zip(fields, (53, 223, 461))))
    print('width exteriors multi_block_exteriors distinct_outputs_summed_over_starts')
    for s in range(6, 15):
        pats = set(patterns(s))
        print(s, *blocks(s, pats), omission_test(s, pats))
