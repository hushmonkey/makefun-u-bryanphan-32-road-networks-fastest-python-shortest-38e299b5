import os
import heapq


def solve_map(N, M, S, hubs, edges):
    head = [0] * (N + 1)
    for u, _, _ in edges:
        head[u + 1] += 1
    for i in range(N):
        head[i + 1] += head[i]

    to = [0] * M
    cost = [0] * M
    pos = head[:N]
    for u, v, w in edges:
        k = pos[u]
        to[k] = v
        cost[k] = w
        pos[u] = k + 1

    INF = 1 << 62
    dist = [INF] * N
    pq = []
    for h in hubs:
        dist[h] = 0
        heapq.heappush(pq, h)

    while pq:
        packed = heapq.heappop(pq)
        d = packed >> 13
        u = packed & 8191
        if d != dist[u]:
            continue
        base = head[u]
        end = head[u + 1]
        for k in range(base, end):
            v = to[k]
            nd = d + cost[k]
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd << 13) | v)

    count = 0
    total = 0
    for d in dist:
        if d != INF:
            count += 1
            total += d
    return count, total


def main():
    inp_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = [f for f in os.listdir(inp_dir) if f.endswith(".in")]
    names.sort()

    os.makedirs(out_dir, exist_ok=True)
    for name in names:
        map_id = name[:-3]
        with open(os.path.join(inp_dir, name), "rb") as f:
            data = f.read()
        nums = list(map(int, data.split()))
        idx = 0
        T = nums[idx]
        idx += 1
        lines = []
        for _ in range(T):
            N = nums[idx]
            M = nums[idx + 1]
            S = nums[idx + 2]
            idx += 3
            hubs = nums[idx:idx + S]
            idx += S
            edges = []
            for _ in range(M):
                edges.append((nums[idx], nums[idx + 1], nums[idx + 2]))
                idx += 3
            count, total = solve_map(N, M, S, hubs, edges)
            lines.append(f"{count} {total}")
        with open(os.path.join(out_dir, map_id + ".out"), "w") as f:
            f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
