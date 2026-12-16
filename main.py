"""Multi-source Dijkstra over batches of weighted directed road networks.

Reads T maps from /input/<id>.in (the only file there) and writes one
"reachable_count distance_sum" line per map to /output/<id>.out.  When no
input file is present it falls back to stdin/stdout, matching the brief's
sample check.

Speed notes: every integer is parsed in one C-level map(int, split) pass
and the edge triples are walked with zip over strided slices, avoiding
per-edge index arithmetic.  Adjacency lists hold packed ints
(target << 20 | weight, weight < 2**20); the heap holds packed ints
(distance << 13 | node, node < 8192) so heap comparisons are plain integer
compares, and stale heap entries are skipped by comparing against the
distance array.  Only very dense small maps (where parallel roads would
dominate the edge scans) first collapse parallel roads to their minimum
length; measured locally, collapsing larger dense maps costs more in dict
work than it saves in scanning.
"""

import os
import sys
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    out = []
    append_out = out.append
    i = 1
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        s = nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        adj = [[] for _ in range(n)]
        end = i + 3 * m
        if n <= 50 and m > 20 * n:
            # Very dense small map: keep only the shortest parallel road.
            best = {}
            get = best.get
            for u, v, w in zip(nums[i:end:3], nums[i + 1:end:3],
                               nums[i + 2:end:3]):
                if u != v:
                    key = (u << 13) | v
                    old = get(key)
                    if old is None or w < old:
                        best[key] = w
            for key, w in best.items():
                adj[key >> 13].append(((key & 8191) << 20) | w)
        else:
            for u, v, w in zip(nums[i:end:3], nums[i + 1:end:3],
                               nums[i + 2:end:3]):
                adj[u].append((v << 20) | w)
        i = end
        dist = [INF] * n
        heap = []
        push = heappush
        pop = heappop
        for h in hubs:
            dist[h] = 0
            push(heap, h)
        settled = 0
        total = 0
        while heap:
            entry = pop(heap)
            d = entry >> 13
            u = entry & 8191
            if d != dist[u]:
                continue
            settled += 1
            total += d
            if settled == n:
                break
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append_out("%d %d" % (settled, total))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = []
    try:
        names = [name for name in os.listdir(in_dir)
                 if name.endswith(".in")]
    except OSError:
        pass
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
