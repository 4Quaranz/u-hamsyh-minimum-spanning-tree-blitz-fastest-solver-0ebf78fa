import os


def solve():
    g = os.getenv
    I = g('MAKEFUN_INPUT_DIR', '/input')
    O = g('MAKEFUN_OUTPUT_DIR', '/output')
    names = [f for f in os.listdir(I) if f.endswith('.in')]
    name = names[0] if names else os.listdir(I)[0]
    a = list(map(int, open(I + '/' + name, 'rb').read().split()))
    n, m = a[0], a[1]
    nums = iter(a[2:])
    edges = [(w, u, v) for u, v, w in zip(nums, nums, nums) if u != v]
    if len(edges) < n - 1:
        ans = -1
    else:
        edges.sort()
        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                if sz[u] < sz[v]:
                    u, v = v, u
                par[v] = u
                sz[u] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    open(O + '/' + name[:-2] + 'out', 'w').write(str(ans) + '\n')


solve()
