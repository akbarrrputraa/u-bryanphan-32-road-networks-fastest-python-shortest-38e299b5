import os
from heapq import heappop, heappush

INF = 1 << 62
_COMMA = bytes.maketrans(b" \n", b",,")


class _ScanCtx:
    # Attributes the C JSON scanner (_json.make_scanner) reads. Parsing the
    # input as a JSON array of integers is about twice as fast as
    # map(int, data.split()) because the digit scanning stays in C.
    object_hook = None
    object_pairs_hook = None
    parse_int = int
    parse_float = float
    strict = True
    memo = {}

    @staticmethod
    def parse_constant(_):
        return 0


def _parse(data):
    try:
        from _json import make_scanner

        t = data.translate(_COMMA)
        if t.endswith(b","):
            t = t[:-1]
        ctx = _ScanCtx()
        ctx.memo = {}
        return make_scanner(ctx)("[" + t.decode("ascii") + "]", 0)[0]
    except Exception:
        return list(map(int, data.split()))


def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = _parse(f.read())
    out = []
    p = 1
    for _ in range(nums[0]):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3
        hubs = nums[p:p + s]
        p += s
        if m == 0:
            out.append(f"{s} 0")
            continue
        # Roads packed as (v << 20) | w; valid since v < 5000 and
        # w <= 1,000,000 < 2**20.
        adj = [[] for _ in range(n)]
        seg = nums[p:p + 3 * m]
        p += 3 * m
        ws = seg[2::3]
        for u, v, w in zip(seg[::3], seg[1::3], ws):
            adj[u].append((v << 20) | w)
        dist = [INF] * n
        cnt = 0
        total = 0
        maxw = max(ws)
        if maxw <= 8:
            # Dial's algorithm: circular buckets, width a power of two
            # greater than the largest road length, so distances waiting
            # in the buckets never share a slot.
            width = 1
            while width <= maxw:
                width <<= 1
            mask = width - 1
            buckets = [[] for _ in range(width)]
            pending = 0
            for h in hubs:
                dist[h] = 0
                buckets[0].append(h)
                pending += 1
            dcur = 0
            while pending:
                bucket = buckets[dcur & mask]
                while bucket:
                    u = bucket.pop()
                    pending -= 1
                    if dist[u] != dcur:
                        continue
                    cnt += 1
                    total += dcur
                    for x in adj[u]:
                        v = x >> 20
                        nd = dcur + (x & 1048575)
                        if nd < dist[v]:
                            dist[v] = nd
                            buckets[nd & mask].append(v)
                            pending += 1
                dcur += 1
        else:
            # Heap entries pack (distance, node) as (distance << 13) | node,
            # valid because node < 5000 < 8192; hubs sit at distance 0.
            heap = []
            for h in hubs:
                dist[h] = 0
                heap.append(h)
            while heap:
                e = heappop(heap)
                u = e & 8191
                d = e >> 13
                if d != dist[u]:
                    continue
                cnt += 1
                total += d
                for x in adj[u]:
                    v = x >> 20
                    nd = d + (x & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        heappush(heap, (nd << 13) | v)
        out.append(f"{cnt} {total}")
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


solve()
