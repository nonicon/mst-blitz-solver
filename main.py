"""MST Blitz Solver: fastest exact minimum spanning tree solver.

Reads one undirected weighted graph from /input/<id>.in and writes the
total weight of its minimum spanning tree (or -1 when the graph is not
connected) to /output/<id>.out.

Algorithm: Kruskal's algorithm with an iterative union-find (path
halving + union by size) over the edges sorted by weight. All weights
are exact Python integers, so answers beyond 2**63 are exact.

Speed notes: the input is parsed with the C-level bytes.split +
map(int) pair. Each edge is packed into a single integer,
(w << 32) | (u << 16) | v, which sorts by weight first using the C
integer sort (vertices fit in 16 bits: n <= 50000 < 65536) and unpacks
with three cheap bit operations in the scan loop. Two cheap early
exits avoid the full parse entirely: a single vertex always answers 0,
and fewer than n - 1 edges can never connect n vertices.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    in_path = os.path.join(INPUT_DIR, in_name)
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name
    out_path = os.path.join(OUTPUT_DIR, case_id + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    # Header only: n and m are the first two whitespace-separated tokens.
    head = data.split(None, 2)
    n = int(head[0])
    m = int(head[1])

    if n == 1:
        answer = 0
    elif m < n - 1:
        # Too few edges to connect n vertices.
        answer = -1
    else:
        nums = map(int, data.split())
        next(nums)
        next(nums)
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(nums, nums, nums)]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for key in edges:
            v = key & 0xFFFF
            u = (key >> 16) & 0xFFFF
            w = key >> 32
            # Find root of u with path halving.
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            # Find root of v with path halving.
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(str(answer).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
