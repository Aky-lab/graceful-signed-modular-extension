"""Finite checks for the signed extension paper. Python 3, standard library."""
from itertools import permutations, product


def radius(value, modulus):
    return min(value % modulus, -value % modulus)


def ranked_trees(m):
    """Enumerate increasing-rank edge endpoints with each difference once."""
    options = [range(1, m - d + 1) for d in range(1, m)]
    for starts in product(*options):
        edges = [(x, x + d) for d, x in enumerate(starts, 1)]
        neighbors = {x: [] for x in range(1, m + 1)}
        for x, y in edges:
            neighbors[x].append(y)
            neighbors[y].append(x)
        order = [1]
        parent = {1: None}
        for x in order:
            for y in neighbors[x]:
                if y not in parent:
                    parent[y] = x
                    order.append(y)
        if len(order) == m:
            yield edges, order, parent


def check_extensions():
    count = 0
    for m in range(1, 10):
        modulus = 2 * m + 1
        for edges, order, parent in ranked_trees(m):
            successor = {y - x: radius(x + y, modulus) for x, y in edges}
            assert all(d < target for d, target in successor.items())
            for root in order:
                switched = set()
                d = root
                while d != m:
                    switched.add(d)
                    d = successor[d]
                sign = {1: 1}
                for y in order[1:]:
                    x = parent[y]
                    sign[y] = -sign[x] if abs(x - y) in switched else sign[x]
                colors = [radius(sign[x] * x - sign[y] * y, modulus) for x, y in edges]
                assert sorted(colors + [root]) == list(range(1, m + 1))
                if m <= 5:
                    solutions = 0
                    for signs in product((-1, 1), repeat=m):
                        colors = [radius(signs[x-1]*x - signs[y-1]*y, modulus)
                                  for x, y in edges]
                        solutions += sorted(colors + [root]) == list(range(1, m+1))
                    assert solutions == 2
                count += 1
    return count


def check_prime_sets():
    count = 0
    for modulus in (3, 5, 7, 11, 13, 17, 19, 23):
        m = modulus // 2
        nonzero = set(range(1, modulus))
        for signs in product((-1, 1), repeat=m):
            ranks = {s*x % modulus for x, s in enumerate(signs, 1)}
            omitted = nonzero - {(x+y) % modulus for x in ranks for y in ranks}
            scales = {a for a in nonzero
                      if ranks == {a*i % modulus for i in range(1, m+1)}}
            assert omitted == scales
            if scales:
                a, = scales
                assert a * (m*(m+1)//2) % modulus == sum(ranks) % modulus
            count += 1
    return count


def check_marked_example():
    edges = [(0,1),(0,2),(1,3),(2,4),(2,5)]
    valid = [row for row in permutations(range(6))
             if {abs(row[x]-row[y]) for x,y in edges} == set(range(1,6))]
    assert len(valid) == 12 and {row[0] for row in valid} == {1,2,3,4}
    for row in valid:
        for signs in product((-1,1), repeat=5):  # global sign fixes first
            signed = [s*(v+1) for s,v in zip((1,)+signs,row)] + [0]
            target = edges + [(0,6)]
            if {radius(signed[x]-signed[y],13) for x,y in target} != set(range(1,7)):
                continue
            for c in range(13):
                for u in range(1,13):
                    folded = [radius(u*(x-c),13) for x in signed]
                    assert (len(set(folded)) < 7 or
                            {abs(folded[x]-folded[y]) for x,y in target} != set(range(1,7)))


if __name__ == "__main__":
    print(check_extensions(), "donor/parent pairs")
    print(check_prime_sets(), "prime signed sets")
    check_marked_example()
    print("All 12 graceful orders of the marked donor checked.")
