"""Finite audit of the critical claw layer and the appendix circle profiles."""
from collections import Counter
from itertools import combinations, product
from math import comb


def independent_sets(sizes, rank):
    vertices = [(i, j) for i, size in enumerate(sizes) for j in range(size + 1)]
    for member in combinations(vertices, rank):
        if all(not (i == k and j == 0) for (i, j), (k, _) in combinations(member, 2)):
            yield member


def critical_examples():
    cases = 0
    triangles = 0
    for m, max_size in ((3, 5), (5, 3)):
        q = (m - 1) // 2
        rank = q + 2
        top = comb(2 * q, q)
        singleton = comb(2 * q, q + 1)
        for sizes in product(range(2, max_size + 1), repeat=m):
            members = list(independent_sets(sizes, rank))
            weights = Counter(tuple(v for v in member if v[1]) for member in members)
            proxy = {trace: top if len(trace) == 1 else weight for trace, weight in weights.items() if trace}
            expected_top = {((i, j),) for i, size in enumerate(sizes) for j in range(1, size + 1)}
            expected_top |= {((i, a), (i, b)) for i, size in enumerate(sizes)
                             for a, b in combinations(range(1, size + 1), 2)}
            assert {trace for trace, weight in proxy.items() if weight > singleton} == expected_top
            assert all(proxy[trace] == top for trace in expected_top)

            stars = [sum((i, 1) in member for member in members) for i in range(m)]
            for i, j in product(range(m), repeat=2):
                if sizes[j] >= sizes[i]:
                    assert stars[j] - stars[i] >= (sizes[j] - sizes[i]) * (top - singleton)

            for i, size in enumerate(sizes):
                if size != 3:
                    continue
                envelope = [member for member in members if sum(v[0] == i and v[1] > 0 for v in member) >= 2]
                rest = sizes[:i] + sizes[i + 1:]
                n_q = sum(1 for _ in independent_sets(rest, q))
                n_next = sum(1 for _ in independent_sets(rest, q + 1))
                assert (q + 1) * n_next >= 3 * q * n_q
                assert stars[i] - len(envelope) == n_next - n_q > 0
                triangles += 1
                if sizes == (3, 2, 2):
                    print(f"Smallest mixed triangle: star={stars[i]}, envelope={len(envelope)}, "
                          f"I_q={n_q}, I_q+1={n_next}, W={top}, w1={singleton}")
            cases += 1
    print(f"PASS: {cases} critical claw instances, {triangles} triangle envelopes")


def circle_profiles():
    profiles = 0
    arcs = 0
    for m in range(1, 33):
        for s in range(1, m + 1):
            for p in range(s // 2 + 1):
                if s % 2:
                    step, start_step = s - 2 * p, 1
                elif p:
                    step, start_step = s - 2 * p + 1, 2
                else:
                    step, start_step = s + 1, 2
                if not p and not s % 2 and m == s:
                    pairs = [(i, i + m) for i in range(m)]
                else:
                    pairs = [(i, (i + step) % (2 * m)) for i in range(0, 2 * m, 2)]
                assert len({vertex for pair in pairs for vertex in pair}) == 2 * m
                for a in range(0, 2 * m, start_step):
                    arc = {(a + offset) % (2 * m) for offset in range(s)}
                    assert sum(x in arc and y in arc for x, y in pairs) == p
                    arcs += 1
                profiles += 1
    print(f"PASS: {profiles} circle profiles and {arcs} admissible arcs for m <= 32")


if __name__ == "__main__":
    critical_examples()
    circle_profiles()
