"""Shortest Path Blitz solver: meet in the middle, or sweep per source.

When queries are spread thin over many sources (or repeat a small set of
pairs), each distinct pair is answered by a bidirectional Dijkstra that
grows a forward frontier from s and a backward frontier from t over the
reversed edges, stopping once the two frontier minima can no longer beat
the best meeting path found. When many queries share a few sources, one
forward sweep per source that halts after its last target settles is
cheaper, so the solver switches to that. Exact integer arithmetic
throughout; unreachable pairs answer -1.
"""
import os
from heapq import heappop, heappush

BIG = 1 << 62


def meet(fwd, rev, s, t):
    """Bidirectional Dijkstra distance from s to t (s != t)."""
    df = {s: 0}
    db = {t: 0}
    hf = [(0, s)]
    hb = [(0, t)]
    best = BIG
    while hf and hb:
        while hf and hf[0][0] != df.get(hf[0][1], BIG):
            heappop(hf)
        while hb and hb[0][0] != db.get(hb[0][1], BIG):
            heappop(hb)
        if not hf or not hb or hf[0][0] + hb[0][0] >= best:
            break
        if hf[0][0] <= hb[0][0]:
            d, u = heappop(hf)
            other = db.get(u)
            if other is not None and d + other < best:
                best = d + other
            for v, w in fwd[u]:
                nd = d + w
                if nd < df.get(v, BIG):
                    df[v] = nd
                    heappush(hf, (nd, v))
                    other = db.get(v)
                    if other is not None and nd + other < best:
                        best = nd + other
        else:
            d, u = heappop(hb)
            other = df.get(u)
            if other is not None and d + other < best:
                best = d + other
            for v, w in rev[u]:
                nd = d + w
                if nd < db.get(v, BIG):
                    db[v] = nd
                    heappush(hb, (nd, v))
                    other = df.get(v)
                    if other is not None and nd + other < best:
                        best = nd + other
    return best if best != BIG else -1


def sweep(fwd, n, source, wanted):
    """Distances from source to each node in wanted (a set)."""
    dist = [BIG] * n
    dist[source] = 0
    heap = [(0, source)]
    left = len(wanted)
    found = {}
    while heap and left:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        if u in wanted:
            found[u] = d
            left -= 1
            if not left:
                break
        for v, w in fwd[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    return found


def solve(data):
    a = list(map(int, data.split()))
    n, m, q = a[0], a[1], a[2]
    fwd = [[] for _ in range(n)]
    edge_at = 3
    for _ in range(m):
        fwd[a[edge_at]].append((a[edge_at + 1], a[edge_at + 2]))
        edge_at += 3
    queries = []
    pairs = {}
    sources = set()
    for i in range(q):
        s, t = a[edge_at], a[edge_at + 1]
        edge_at += 2
        queries.append((s, t))
        if s != t:
            pairs.setdefault((s, t), None)
            sources.add(s)
    answers = [0] * q
    if pairs and len(pairs) <= 8 * len(sources):
        rev = [[] for _ in range(n)]
        p = 3
        for _ in range(m):
            rev[a[p + 1]].append((a[p], a[p + 2]))
            p += 3
        for pair in pairs:
            pairs[pair] = meet(fwd, rev, pair[0], pair[1])
        for i, (s, t) in enumerate(queries):
            if s != t:
                answers[i] = pairs[(s, t)]
    elif pairs:
        per_source = {}
        for s, t in pairs:
            per_source.setdefault(s, set()).add(t)
        for s, wanted in per_source.items():
            got = sweep(fwd, n, s, wanted)
            for t in wanted:
                pairs[(s, t)] = got.get(t, -1)
        for i, (s, t) in enumerate(queries):
            if s != t:
                answers[i] = pairs[(s, t)]
    return answers


def main():
    src = os.environ.get("INPUT_DIR", "/input")
    dst = os.environ.get("OUTPUT_DIR", "/output")
    case = [f for f in os.listdir(src) if f.endswith(".in")][0]
    with open(os.path.join(src, case), "rb") as fh:
        result = solve(fh.read())
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, case[:-3] + ".out"), "wb") as fh:
        fh.write(("\n".join(map(str, result)) + "\n").encode())


if __name__ == "__main__":
    main()
