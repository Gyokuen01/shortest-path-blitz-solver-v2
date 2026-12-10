import os
import sys
from heapq import heappop, heappush


def main():
    in_path = None
    out_path = None
    try:
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                in_path = "/input/" + name
                out_path = "/output/" + name[:-3] + ".out"
                break
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    if not data:
        return
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    for i in range(3, 3 + 3 * m, 3):
        adj[nums[i]].append((nums[i + 2] << 32) | nums[i + 1])
    INF = 1 << 62
    MASK = (1 << 32) - 1
    ans = [0] * q
    by_src = {}
    idx = 3 + 3 * m
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            continue
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)
    single = [s for s, tm in by_src.items() if len(tm) == 1]
    consider_bidir = len(single) >= 20 and n >= 2000 and q <= 2 * len(by_src)
    radj = None
    distf = None
    distb = None
    bidir_on = False
    probes_left = 3
    dist = [INF] * n
    for s, tmap in by_src.items():
        if consider_bidir and not bidir_on and len(tmap) == 1 and probes_left > 0:
            probes_left -= 1
            t = next(iter(tmap))
            qlist = tmap[t]
            touched = [s]
            dist[s] = 0
            heap = [s]
            found = False
            while heap:
                x = heappop(heap)
                d = x >> 32
                u = x & MASK
                if d != dist[u]:
                    continue
                if u == t:
                    found = True
                    break
                for e in adj[u]:
                    nd = d + (e >> 32)
                    v = e & MASK
                    old = dist[v]
                    if nd < old:
                        if old == INF:
                            touched.append(v)
                        dist[v] = nd
                        heappush(heap, (nd << 32) | v)
            a = dist[t] if found else -1
            for qi in qlist:
                ans[qi] = a
            for v in touched:
                dist[v] = INF
            if found and len(touched) >= 1000:
                radj = [[] for _ in range(n)]
                for i in range(3, 3 + 3 * m, 3):
                    radj[nums[i + 1]].append((nums[i + 2] << 32) | nums[i])
                distf = [INF] * n
                distb = [INF] * n
                bidir_on = True
            continue
        if bidir_on and len(tmap) == 1:
            t = next(iter(tmap))
            qlist = tmap[t]
            tf = [s]
            tb = [t]
            distf[s] = 0
            distb[t] = 0
            hf = [s]
            hb = [t]
            mu = INF
            while hf and hb:
                if hf[0] <= hb[0]:
                    x = heappop(hf)
                    d = x >> 32
                    u = x & MASK
                    if d != distf[u]:
                        continue
                    db = distb[u]
                    if db != INF and d + db < mu:
                        mu = d + db
                    if d + (hb[0] >> 32) >= mu:
                        break
                    for e in adj[u]:
                        nd = d + (e >> 32)
                        v = e & MASK
                        old = distf[v]
                        if nd < old:
                            if old == INF:
                                tf.append(v)
                            distf[v] = nd
                            heappush(hf, (nd << 32) | v)
                            db2 = distb[v]
                            if db2 != INF and nd + db2 < mu:
                                mu = nd + db2
                else:
                    x = heappop(hb)
                    d = x >> 32
                    u = x & MASK
                    if d != distb[u]:
                        continue
                    df = distf[u]
                    if df != INF and d + df < mu:
                        mu = d + df
                    if d + (hf[0] >> 32) >= mu:
                        break
                    for e in radj[u]:
                        nd = d + (e >> 32)
                        v = e & MASK
                        old = distb[v]
                        if nd < old:
                            if old == INF:
                                tb.append(v)
                            distb[v] = nd
                            heappush(hb, (nd << 32) | v)
                            df2 = distf[v]
                            if df2 != INF and nd + df2 < mu:
                                mu = nd + df2
            a = -1 if mu == INF else mu
            for qi in qlist:
                ans[qi] = a
            for v in tf:
                distf[v] = INF
            for v in tb:
                distb[v] = INF
            continue
        dist = [INF] * n
        dist[s] = 0
        heap = [s]
        remaining = len(tmap)
        while heap:
            x = heappop(heap)
            d = x >> 32
            u = x & MASK
            if d != dist[u]:
                continue
            if u in tmap:
                remaining -= 1
                if remaining == 0:
                    break
            for e in adj[u]:
                nd = d + (e >> 32)
                v = e & MASK
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd << 32) | v)
        for t, qlist in tmap.items():
            dv = dist[t]
            a = -1 if dv == INF else dv
            for qi in qlist:
                ans[qi] = a
    text = "\n".join(map(str, ans)) + "\n"
    if out_path is not None:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(text.encode())
    else:
        sys.stdout.write(text)


main()
