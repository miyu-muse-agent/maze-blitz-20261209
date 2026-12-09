"""Fast exact shortest-path maze solver (candidate: plain layer BFS).

Reads the single .in file in /input (or $MAKEFUN_INPUT_DIR) and writes
one answer line per maze to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR).
Stdlib only. No stdin/stdout use in grading mode.
"""
import os

_WALL = 254
_FREE = 255
# '#' -> 254 (wall), anything else -> 255 (open)
_TR = bytes(_WALL if _i == 35 else _FREE for _i in range(256))


def _solve(lines, p, R, C):
    W = C + 2
    g = bytearray(b"\xfe" * ((R + 2) * W))
    s = -1
    e = -1
    for r in range(R):
        row = lines[p]
        p += 1
        base = (r + 1) * W + 1
        if 35 in row:  # row has a '#': translate walls to 254, rest to 255
            g[base:base + C] = row.translate(_TR)
        else:  # no walls: every cell is open, skip the translate
            g[base:base + C] = b"\xff" * C
        j = row.find(b"S")
        if j >= 0:
            s = base + j
        j = row.find(b"E")
        if j >= 0:
            e = base + j
    # S and E next to each other: the answer is 1 step, no search needed.
    if s - e in (1, -1, W, -W):
        return 1, p
    dist = list(g)  # 254 wall, 255 unvisited, 256+d visited at distance d
    FREE = _FREE
    dist[s] = 256
    frontier = [s]
    d = 0
    while frontier:
        nxt = []
        ap = nxt.append
        nd = 257 + d
        for u in frontier:
            nb = u - 1
            if dist[nb] == FREE:
                dist[nb] = nd
                ap(nb)
            nb = u + 1
            if dist[nb] == FREE:
                dist[nb] = nd
                ap(nb)
            nb = u - W
            if dist[nb] == FREE:
                dist[nb] = nd
                ap(nb)
            nb = u + W
            if dist[nb] == FREE:
                dist[nb] = nd
                ap(nb)
        if dist[e] != FREE:
            return dist[e] - 256, p
        frontier = nxt
        d += 1
    return -1, p


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    p = 1
    out = []
    for _ in range(t):
        r, c = lines[p].split()
        p += 1
        ans, p = _solve(lines, p, int(r), int(c))
        out.append(str(ans))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
