# Minimum Vertex Cover: Fast Exact Graph Kernel
# Reads a batch of undirected graphs from the single file in /input
# (or stdin locally) and writes the exact minimum vertex cover size
# of each graph, one integer per line, to /output/<id>.out (or stdout).
#
# Method: bitmask adjacency, kernelization reductions (isolated and
# degree-1 vertices), a greedy maximal-matching lower bound, and
# branch-and-bound on a maximum-degree vertex: either it is in the
# cover, or all of its neighbours are.
import os
import sys

sys.setrecursionlimit(10000)


def cover_size(n, adj):
    """Exact minimum vertex cover size; adj[v] is a neighbour bitmask."""
    full = (1 << n) - 1
    best = [n]

    # Greedy upper bound: repeatedly take a maximum-degree vertex.
    alive = full
    greedy = 0
    while True:
        bv, bd = -1, 0
        m = alive
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & alive).bit_count()
            if d > bd:
                bv, bd = v, d
            m ^= lsb
        if bd == 0:
            break
        greedy += 1
        alive &= ~(1 << bv)
    best[0] = greedy

    def search(alive, taken):
        # Kernelize: drop isolated vertices; a degree-1 vertex forces
        # its only neighbour into the cover.
        while True:
            forced = 0
            m = alive
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                nb = adj[v] & alive
                if nb == 0:
                    alive ^= lsb
                elif nb & (nb - 1) == 0:
                    # Force one leaf's neighbour at a time: forcing
                    # both ends of a single edge would double-count.
                    forced = nb
                    break
                m ^= lsb
            if not forced:
                break
            taken += forced.bit_count()
            if taken >= best[0]:
                return
            alive &= ~forced
        if not alive:
            if taken < best[0]:
                best[0] = taken
            return
        # Lower bound: size of a greedy maximal matching.
        matched = 0
        bound = 0
        m = alive
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            if matched & lsb:
                continue
            nb = adj[v] & alive & ~matched
            if nb:
                bound += 1
                matched |= lsb | (nb & -nb)
        if taken + bound >= best[0]:
            return
        # Branch on a maximum-degree vertex.
        bv, bd = -1, -1
        m = alive
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & alive).bit_count()
            if d > bd:
                bv, bd = v, d
            m ^= lsb
        # Branch 1: bv in the cover.
        search(alive & ~(1 << bv), taken + 1)
        # Branch 2: bv out, so every neighbour is in.
        nb = adj[bv] & alive
        search(alive & ~nb & ~(1 << bv), taken + nb.bit_count())

    search(full, 0)
    return best[0]


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    it = iter(nums)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(cover_size(n, adj)))
    return "\n".join(out) + "\n"


def main():
    names = []
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", name[:-3] + ".out")
        with open(out_path, "w") as fh:
            fh.write(result)
        os.chmod(out_path, 0o644)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
