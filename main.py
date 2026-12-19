import os
from _heapq import heappush, heappop

INF = 1 << 62
WMASK = 1048575  # 2**20 - 1; road lengths are at most 1_000_000


def run(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    push = heappush
    pop = heappop
    mask = WMASK
    pos = 1
    lines = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        maxw = 0
        seg = nums[pos:pos + 3 * m]
        pos += 3 * m
        it = iter(seg)
        for u, v, w in zip(it, it, it):
            if u != v:
                adj[u].append((v << 20) | w)
                if w > maxw:
                    maxw = w
        dist = [INF] * n
        cnt = 0
        total = 0
        if maxw == 0:
            stack = []
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    stack.append(h)
            while stack:
                u = stack.pop()
                cnt += 1
                for e in adj[u]:
                    v = e >> 20
                    if dist[v]:
                        dist[v] = 0
                        stack.append(v)
        elif n <= 350 and m > 8 * n:
            # Selection array `best` mirrors dist but settled nodes are
            # parked at INF there; relaxations compare against dist, whose
            # settled entries keep their final value, so a settled node can
            # never be improved (nd >= current d >= its final distance).
            best = [INF] * n
            for h in hubs:
                dist[h] = 0
                best[h] = 0
            while True:
                d = min(best)
                if d == INF:
                    break
                u = best.index(d)
                best[u] = INF
                cnt += 1
                total += d
                if cnt == n:
                    break
                for e in adj[u]:
                    nd = d + (e & mask)
                    v = e >> 20
                    if nd < dist[v]:
                        dist[v] = nd
                        best[v] = nd
        elif maxw <= 128 and (n - 1) * maxw <= 131072:
            mod = maxw + 1
            buckets = [[] for _ in range(mod)]
            active = 0
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    buckets[0].append(h)
                    active += 1
            cur = 0
            bi = 0
            while active and cnt < n:
                b = buckets[bi]
                while b:
                    u = b.pop()
                    active -= 1
                    if dist[u] != cur:
                        continue
                    cnt += 1
                    total += cur
                    if cnt == n:
                        break
                    for e in adj[u]:
                        w = e & mask
                        nd = cur + w
                        v = e >> 20
                        if nd < dist[v]:
                            dist[v] = nd
                            idx = bi + w
                            if idx >= mod:
                                idx -= mod
                            buckets[idx].append(v)
                            active += 1
                cur += 1
                bi += 1
                if bi == mod:
                    bi = 0
        else:
            heap = []
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    push(heap, h)
            while heap:
                key = pop(heap)
                d = key >> 13
                u = key & 8191
                if d != dist[u]:
                    continue
                cnt += 1
                total += d
                if cnt == n:
                    break
                au = adj[u]
                for e in au:
                    nd = d + (e & mask)
                    v = e >> 20
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        lines.append("%d %d" % (cnt, total))
    return "\n".join(lines) + "\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "wb") as f:
        f.write(run(data).encode())


main()
