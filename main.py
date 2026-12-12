from os import listdir, _exit

f = '/input/' + listdir('/input')[0]
a = list(map(int, open(f, 'rb').read().split()))
n, m = a[0], a[1]
ans = -1
if n == 1:
    ans = 0
elif m >= n - 1:
    ws = a[4:2 + 3 * m:3]
    us = a[2:2 + 3 * m:3]
    vs = a[3:2 + 3 * m:3]
    maxw = max(ws)
    if maxw <= 8:
        # Counting sort by weight: one C-speed scan per bucket.
        edges = [(w << 32) | (u << 16) | v
                 for w in range(maxw + 1)
                 for ww, u, v in zip(ws, us, vs) if ww == w]
    else:
        edges = sorted((w << 32) | (u << 16) | v for w, u, v in zip(ws, us, vs))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        w = e >> 32
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                ans = total
                break

g = open(f.replace('input', 'output').replace('.in', '.out'), 'w')
g.write(str(ans))
g.close()
_exit(0)
