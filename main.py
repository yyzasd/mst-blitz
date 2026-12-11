import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

# Fast integer parsing: the input is digits separated by single spaces and
# newlines, so turning both separators into commas yields a JSON array that
# CPython's C scanner parses faster than split()+int(). A trailing 0 absorbs
# the final comma; it lands past the last edge and is never used.
try:
    from _json import make_scanner

    class _Ctx:
        pass

    _c = _Ctx()
    _c.object_hook = None
    _c.object_pairs_hook = None
    _c.parse_int = int
    _c.parse_float = float
    _c.parse_constant = int
    _c.strict = True
    _c.memo = {}
    a = make_scanner(_c)(
        "[" + data.decode().translate({32: 44, 10: 44}) + "0]", 0
    )[0]
except Exception:
    a = list(map(int, data.split()))

n = a[0]
us = a[2::3]
vs = a[3::3]
ws = a[4::3]
order = sorted(range(len(ws)), key=ws.__getitem__)

parent = list(range(n))
size = [1] * n
total = 0
taken = 0
need = n - 1
for i in order:
    x = us[i]
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    ru = x
    x = vs[i]
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    if ru != x:
        if size[ru] < size[x]:
            ru, x = x, ru
        parent[x] = ru
        size[ru] += size[x]
        total += ws[i]
        taken += 1
        if taken == need:
            break

ans = total if taken == need else -1
with open("/output/" + name[:-3] + ".out", "w") as f:
    f.write(str(ans) + "\n")
