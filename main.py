#!/usr/bin/env python3
"""32 Road Networks: nearest-hub distances via multi-source Dijkstra."""
import heapq
import os


def distance_stats(dist):
    reachable = [d for d in dist if d is not None]
    return str(len(reachable)) + ' ' + str(sum(reachable))


def solve(lines, pos):
    n, m, s = map(int, lines[pos].split())
    pos += 1
    hubs = list(map(int, lines[pos].split()))
    pos += 1
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = map(int, lines[pos].split())
        pos += 1
        adj[u].append((v, w))
    dist = [None] * n
    heap = []
    for h in hubs:
        if dist[h] is None:
            dist[h] = 0
            heapq.heappush(heap, (0, h))
    while heap:
        d, u = heapq.heappop(heap)
        if dist[u] != d:
            continue
        for v, w in adj[u]:
            nd = d + w
            if dist[v] is None or nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return distance_stats(dist), pos


def main():
    in_dir, out_dir = '/input', '/output'
    files = [f for f in os.listdir(in_dir) if not f.startswith('.')]
    if not files:
        return
    lines = open(os.path.join(in_dir, files[0]), encoding='utf-8').read().splitlines()
    t = int(lines[0])
    pos = 1
    answers = []
    for _ in range(t):
        line, pos = solve(lines, pos)
        answers.append(line)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, files[0].replace('.in', '.out')), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
