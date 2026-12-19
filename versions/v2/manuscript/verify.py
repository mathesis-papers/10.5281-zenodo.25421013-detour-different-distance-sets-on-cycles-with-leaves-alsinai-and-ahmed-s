"""Exact checks for cycles bearing one or more leaves at every vertex."""
from itertools import combinations, product


def check(counts):
    n = len(counts)
    index = list(range(n))
    graph = [{(i-1) % n, (i+1) % n} for i in index]
    for i, count in enumerate(counts):
        for _ in range(count):
            graph[i].add(len(index))
            index.append(i)
            graph.append({i})

    vertices = range(len(graph))
    small, large = [], []
    for start in vertices:
        lo, hi = [len(graph)]*len(graph), [-1]*len(graph)
        stack = [(start, {start})]
        while stack:
            x, path = stack.pop()
            lo[x] = min(lo[x], len(path)-1)
            hi[x] = max(hi[x], len(path)-1)
            stack.extend((y, path | {y}) for y in graph[x] - path)
        small.append(lo)
        large.append(hi)

    def colour(x):
        return (index[x] + int(x >= n)) % 2

    def predicted(x, y, detour):
        if n % 2 == 0:
            return colour(x) != colour(y)
        return (x < n <= y) and (index[x] == index[y] or (detour and n == 3))

    pairs = list(combinations(vertices, 2))
    for x, y in pairs:
        t = abs(index[x] - index[y])
        h = int(x >= n) + int(y >= n)
        assert small[x][y] == small[y][x] == h + min(t, n-t)
        assert large[x][y] == large[y][x] == h + (max(t, n-t) if t else 0)
    totals = []
    for matrix in (small, large):
        good = set()
        for size in range(1, len(graph)):
            for s in combinations(vertices, size):
                if all(len({matrix[w][x] for x in s}) == size
                       for w in vertices if w not in s):
                    good.add(frozenset(s))
        maximal = {s for s in good if not any(s < t for t in good)}
        expected = {frozenset((x, y)) for x, y in pairs if predicted(x, y, matrix is large)}
        assert maximal == expected
        assert good == expected | {frozenset([v]) for v in vertices}
        if n % 2 == 0:
            a = sum(map(colour, vertices))
            assert len(maximal) == a*(len(graph)-a)
        else:
            assert len(maximal) == sum(counts)*(3 if n == 3 and matrix is large else 1)
        totals.append(len(maximal))
    return 2**len(graph)-2, *totals


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    print("leaves subsets_per_metric geodesic_pairs detour_pairs")
    for n in range(3, 10):
        for counts in product((1, 2), repeat=n):
            if n <= 6 or max(counts) == 1:
                print("".join(map(str, counts)), *check(counts))
