import os, sys
sys.setrecursionlimit(10000)


def cover_size(adj, n):
    # adj[v]: bitmask of neighbours. Exact minimum vertex cover via
    # kernel reductions (isolated / leaf) + component split +
    # branch on max-degree vertex, pruned by a maximal-matching bound.
    full = (1 << n) - 1

    def deg(alive, v):
        return bin(adj[v] & alive).count("1")

    def matching_lb(alive):
        used = 0
        cnt = 0
        m = alive
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            nb = adj[v] & m & ~used
            if nb and not (used & lsb):
                u = nb & -nb
                used |= lsb | u
                cnt += 1
        return cnt

    def greedy_ub(alive):
        cnt = 0
        while True:
            best_v, best_d = -1, 0
            m = alive
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                d = deg(alive, v)
                if d > best_d:
                    best_v, best_d = v, d
            if best_d == 0:
                return cnt
            alive &= ~(1 << best_v)
            cnt += 1

    def solve(alive):
        # reductions: drop isolated, leaf -> take its parent
        added = 0
        while True:
            changed = False
            m = alive
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                if not alive & lsb:
                    continue
                nb = adj[v] & alive
                if nb == 0:
                    alive &= ~lsb
                    changed = True
                elif nb & (nb - 1) == 0:
                    alive &= ~nb  # parent in cover; leaf then isolated
                    added += 1
                    changed = True
            if not changed:
                break
        if alive == 0:
            return added
        # component split
        lsb = alive & -alive
        comp = 0
        stack = lsb
        seen = lsb
        while stack:
            b = stack & -stack
            stack ^= b
            comp |= b
            v = b.bit_length() - 1
            new = adj[v] & alive & ~seen
            seen |= new
            stack |= new
        if comp != alive:
            return added + solve(comp) + solve(alive & ~comp)
        # branch and bound on this component
        best = [greedy_ub(alive)]

        def branch(alive, taken):
            if taken + matching_lb(alive) >= best[0]:
                return
            # leaf / isolated reductions inline
            while True:
                progressed = False
                m = alive
                while m:
                    b = m & -m
                    v = b.bit_length() - 1
                    m ^= b
                    if not alive & b:
                        continue
                    nb = adj[v] & alive
                    if nb == 0:
                        alive &= ~b
                        progressed = True
                    elif nb & (nb - 1) == 0:
                        alive &= ~nb
                        taken += 1
                        progressed = True
                if not progressed:
                    break
            if alive == 0:
                if taken < best[0]:
                    best[0] = taken
                return
            if taken + matching_lb(alive) >= best[0]:
                return
            # max-degree vertex
            bv, bd = -1, -1
            m = alive
            while m:
                b = m & -m
                v = b.bit_length() - 1
                m ^= b
                d = deg(alive, v)
                if d > bd:
                    bv, bd = v, d
            bit = 1 << bv
            branch(alive & ~bit, taken + 1)               # v in cover
            branch(alive & ~bit & ~adj[bv], taken + bd)   # v out: neighbours in

        branch(alive, 0)
        return added + best[0]

    return solve(full)


def main():
    inp = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    out = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    data = list(map(int, open(os.path.join(inp, name)).read().split()))
    pos = 0
    t = data[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n, m = data[pos], data[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u, v = data[pos], data[pos + 1]
            pos += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        answers.append(str(cover_size(adj, n)))
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
