import os

try:
    from _heapq import heappush, heappop
except ImportError:
    from heapq import heappush, heappop


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return []
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    INF = 1 << 60
    push = heappush
    pop = heappop
    rng = range
    for _ in rng(t):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hub_start = pos
        hubs_end = pos + s
        pos = hubs_end
        adj = [[] for _ in rng(n)]
        maxw = 0
        for _ in rng(m):
            u = nums[pos]
            v = nums[pos + 1]
            w = nums[pos + 2]
            pos += 3
            lst = adj[u]
            lst.append(v)
            lst.append(w)
            if w > maxw:
                maxw = w
        dist = [INF] * n
        maxd = (n - 1) * maxw if n > 1 else 0
        settled = 0
        total = 0
        if n >= 800 and maxd <= 60000:
            buckets = [None] * (maxd + 1)
            pending = 0
            for k in rng(hub_start, hubs_end):
                h = nums[k]
                if dist[h] != 0:
                    dist[h] = 0
                    b = buckets[0]
                    if b is None:
                        buckets[0] = [h]
                    else:
                        b.append(h)
                    pending += 1
            d = 0
            while pending and settled < n and d <= maxd:
                b = buckets[d]
                if b is not None:
                    while b:
                        u = b.pop()
                        pending -= 1
                        if dist[u] != d:
                            continue
                        settled += 1
                        total += d
                        if settled == n:
                            break
                        lst = adj[u]
                        for j in rng(0, len(lst), 2):
                            v = lst[j]
                            nd = d + lst[j + 1]
                            if nd < dist[v]:
                                dist[v] = nd
                                nb = buckets[nd]
                                if nb is None:
                                    buckets[nd] = [v]
                                else:
                                    nb.append(v)
                                pending += 1
                d += 1
        else:
            heap = []
            for k in rng(hub_start, hubs_end):
                h = nums[k]
                if dist[h] != 0:
                    dist[h] = 0
                    push(heap, h)
            while heap:
                key = pop(heap)
                d = key >> 13
                u = key & 8191
                if d != dist[u]:
                    continue
                settled += 1
                total += d
                if settled == n:
                    break
                lst = adj[u]
                for j in rng(0, len(lst), 2):
                    v = lst[j]
                    nd = d + lst[j + 1]
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        out_lines.append(f"{settled} {total}")
    return out_lines


def main():
    names = sorted(x for x in os.listdir("/input") if x.endswith(".in"))
    if names:
        name = names[0]
        stem = name[:-3]
    else:
        name = sorted(os.listdir("/input"))[0]
        stem = name
    with open("/input/" + name, "rb") as f:
        data = f.read()
    lines = solve(data)
    out_path = "/output/" + stem + ".out"
    with open(out_path, "wb") as f:
        if lines:
            f.write(("\n".join(lines) + "\n").encode())


main()
