import os

# Walls and row separators become 1, open cells 0, in one C-speed translate.
WALL_TABLE = bytes(1 if i in (35, 10) else 0 for i in range(256))


def solve(block):
    width = block.find(b"\n")
    if width < 0:
        width = len(block)
    stride = width + 1
    wall_row = b"#" * width + b"\n"
    # A wall row above and below plus the newline at each row's end mean
    # every neighbour index is in bounds and no move wraps around an edge.
    grid = wall_row + block + b"\n" + wall_row
    start = grid.find(83)  # S
    exit_cell = grid.find(69)  # E
    if start < 0 or exit_cell < 0:
        # No start or no exit means no route exists; answer -1 (the same
        # as an unreachable exit) instead of indexing dist with -1.
        return -1

    # One signed distance list for both searches: 0 = open and unreached,
    # 1 = wall, d + 2 = reached from S in d moves, -(d + 2) = from E.
    dist = list(grid.translate(WALL_TABLE))
    dist[start] = 2
    dist[exit_cell] = -2

    # Bidirectional breadth-first search, one whole level at a time,
    # always expanding the smaller frontier.
    front_a = [start]
    front_b = [exit_cell]
    depth_a = 0
    depth_b = 0
    best = 0
    while front_a and front_b:
        if best and depth_a + depth_b >= best:
            return best
        if len(front_a) <= len(front_b):
            depth_a += 1
            mark = depth_a + 2
            nxt = []
            append = nxt.append
            for p in front_a:
                n = p - 1
                v = dist[n]
                if v == 0:
                    dist[n] = mark
                    append(n)
                elif v < 0:
                    cand = depth_a - v - 2
                    if not best or cand < best:
                        best = cand
                n = p + 1
                v = dist[n]
                if v == 0:
                    dist[n] = mark
                    append(n)
                elif v < 0:
                    cand = depth_a - v - 2
                    if not best or cand < best:
                        best = cand
                n = p - stride
                v = dist[n]
                if v == 0:
                    dist[n] = mark
                    append(n)
                elif v < 0:
                    cand = depth_a - v - 2
                    if not best or cand < best:
                        best = cand
                n = p + stride
                v = dist[n]
                if v == 0:
                    dist[n] = mark
                    append(n)
                elif v < 0:
                    cand = depth_a - v - 2
                    if not best or cand < best:
                        best = cand
            front_a = nxt
        else:
            depth_b += 1
            mark = -depth_b - 2
            nxt = []
            append = nxt.append
            for p in front_b:
                n = p - 1
                v = dist[n]
                if v == 0:
                    dist[n] = mark
                    append(n)
                elif v > 1:
                    cand = depth_b + v - 2
                    if not best or cand < best:
                        best = cand
                n = p + 1
                v = dist[n]
                if v == 0:
                    dist[n] = mark
                    append(n)
                elif v > 1:
                    cand = depth_b + v - 2
                    if not best or cand < best:
                        best = cand
                n = p - stride
                v = dist[n]
                if v == 0:
                    dist[n] = mark
                    append(n)
                elif v > 1:
                    cand = depth_b + v - 2
                    if not best or cand < best:
                        best = cand
                n = p + stride
                v = dist[n]
                if v == 0:
                    dist[n] = mark
                    append(n)
                elif v > 1:
                    cand = depth_b + v - 2
                    if not best or cand < best:
                        best = cand
            front_b = nxt
    return best if best else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(block)) for block in data.rstrip(b"\n").split(b"\n\n")]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
