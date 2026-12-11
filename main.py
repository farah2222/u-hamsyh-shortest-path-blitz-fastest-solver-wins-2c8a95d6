"""V4: CSR adjacency (C-built prefix via accumulate, step-range loops);
dist reset via touched list (single compare per edge); tmark cleared on settle."""
import os, sys
from heapq import heappop, heappush
from itertools import accumulate

INF = 1 << 62

def _dijkstra_heap(s, start, to_arr, w_arr, dist, tmark, token, remaining, touched):
    heap = [(0, s)]
    dist[s] = 0
    touched.append(s)
    push = heappush
    pop = heappop
    while heap:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if tmark[u] == token:
            tmark[u] = 0
            remaining -= 1
            if remaining == 0:
                return
        for ei in range(start[u], start[u + 1]):
            v = to_arr[ei]
            nd = d + w_arr[ei]
            if nd < dist[v]:
                if dist[v] == INF:
                    touched.append(v)
                dist[v] = nd
                push(heap, (nd, v))

def _dijkstra_dial(s, start, to_arr, w_arr, dist, tmark, token, remaining, touched, n):
    top = 2 * n
    buckets = [[] for _ in range(top + 1)]
    buckets[0].append(s)
    dist[s] = 0
    touched.append(s)
    cur = 0
    while cur <= top:
        b = buckets[cur]
        if not b:
            cur += 1
            continue
        u = b.pop()
        if dist[u] != cur:
            continue
        if tmark[u] == token:
            tmark[u] = 0
            remaining -= 1
            if remaining == 0:
                return
        for ei in range(start[u], start[u + 1]):
            v = to_arr[ei]
            nd = cur + w_arr[ei]
            if nd < dist[v]:
                if dist[v] == INF:
                    touched.append(v)
                dist[v] = nd
                if nd > top:
                    buckets.extend([] for _ in range(nd - top))
                    top = nd
                buckets[nd].append(v)

def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]
    p = 3
    deg = [0] * n
    max_w = 0
    for base in range(p, p + 3 * m, 3):
        deg[nums[base]] += 1
        w = nums[base + 2]
        if w > max_w:
            max_w = w
    start = [0, *accumulate(deg)]
    to_arr = [0] * m
    w_arr = [0] * m
    pos = start[:]
    for base in range(p, p + 3 * m, 3):
        u = nums[base]
        j = pos[u]
        pos[u] = j + 1
        to_arr[j] = nums[base + 1]
        w_arr[j] = nums[base + 2]
    p += 3 * m
    ans = [-1] * q
    by_src = {}
    for i in range(q):
        s = nums[p]; t = nums[p + 1]; p += 2
        if s == t:
            ans[i] = 0
        else:
            lst = by_src.get(s)
            if lst is None:
                by_src[s] = [(i, t)]
            else:
                lst.append((i, t))
    if m == 0 or not by_src:
        return ("\n".join(map(str, ans)) + "\n").encode()
    use_dial = max_w <= 2 and (2 * n + 1) * len(by_src) <= 2000000
    dist = [INF] * n
    tmark = [0] * n
    touched = []
    token = 0
    for s, items in by_src.items():
        token += 1
        tgt = {}
        for i, t in items:
            if t in tgt:
                tgt[t].append(i)
            else:
                tgt[t] = [i]
        for t in tgt:
            tmark[t] = token
        if use_dial:
            _dijkstra_dial(s, start, to_arr, w_arr, dist, tmark, token, len(tgt), touched, n)
        else:
            _dijkstra_heap(s, start, to_arr, w_arr, dist, tmark, token, len(tgt), touched)
        for t, idxs in tgt.items():
            d = dist[t] if dist[t] != INF else -1
            for i in idxs:
                ans[i] = d
        for v in touched:
            dist[v] = INF
        del touched[:]
    return ("\n".join(map(str, ans)) + "\n").encode()

def main():
    # The grader passes the mounts as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
    # when it runs unisolated (grade-local --driver process); in the docker
    # sandbox they are the real /input and /output. SP_* is a local alias.
    in_dir = (os.environ.get("MAKEFUN_INPUT_DIR")
              or os.environ.get("SP_INPUT_DIR", "/input"))
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("SP_OUTPUT_DIR", "/output"))
    try:
        names = sorted(os.listdir(in_dir))
    except OSError:
        names = []
    in_file = None
    for name in names:
        if name.endswith(".in"):
            in_file = name
            break
    if in_file is None and names:
        in_file = names[0]
    if in_file is not None:
        with open(os.path.join(in_dir, in_file), "rb") as f:
            data = f.read()
        out = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        base = in_file[:-3] if in_file.endswith(".in") else in_file
        with open(os.path.join(out_dir, base + ".out"), "wb") as f:
            f.write(out)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))

if __name__ == "__main__":
    main()
