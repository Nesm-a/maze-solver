import heapq
from collections import deque

def parse(text):
    grid = [list(line) for line in text.strip("\n").splitlines()]
    start = end = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S": start = (r, c)
            elif ch == "E": end = (r, c)
    return grid, start, end

def neighbors(grid, pos):
    r, c = pos
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#":
            yield (nr, nc)

def bfs(grid, start, end):
    prev, q = {start: None}, deque([start])
    while q:
        cur = q.popleft()
        if cur == end:
            break
        for n in neighbors(grid, cur):
            if n not in prev:
                prev[n] = cur; q.append(n)
    return _path(prev, end)

def astar(grid, start, end):
    h = lambda p: abs(p[0] - end[0]) + abs(p[1] - end[1])
    prev, cost = {start: None}, {start: 0}
    heap = [(h(start), start)]
    while heap:
        _, cur = heapq.heappop(heap)
        if cur == end:
            break
        for n in neighbors(grid, cur):
            nc = cost[cur] + 1
            if n not in cost or nc < cost[n]:
                cost[n] = nc; prev[n] = cur
                heapq.heappush(heap, (nc + h(n), n))
    return _path(prev, end)

def _path(prev, end):
    if end not in prev:
        return None
    out = []
    while end is not None:
        out.append(end); end = prev[end]
    return out[::-1]

def draw(grid, path):
    g = [row[:] for row in grid]
    for r, c in (path or [])[1:-1]:
        g[r][c] = "."
    return "\n".join("".join(row) for row in g)

if __name__ == "__main__":
    import sys
    g, s, e = parse(open(sys.argv[1]).read())
    p = astar(g, s, e)
    print(draw(g, p) if p else "no path")
