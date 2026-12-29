import json, math, sys
src, out, tol = sys.argv[1], sys.argv[2], float(sys.argv[3])
BB = [float(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 else [-180, 180, -90, 90]   # lon0,lon1,lat0,lat1
def P(lo, la):
    p = math.radians(la); l = .8707-.131979*p*p-.013791*p**4+.003971*p**10-.001529*p**12
    d = p*(1.007226+.015085*p*p-.044475*p**6+.028874*p**8-.005916*p**10)
    return 961.53+335.67*math.radians(lo)*l, 549.98-336.27*d
def dp(pts, eps):
    if len(pts) < 3: return pts
    keep = [False]*len(pts); keep[0] = keep[-1] = True; st = [(0, len(pts)-1)]
    while st:
        a, b = st.pop(); (x1, y1), (x2, y2) = pts[a], pts[b]; dx, dy = x2-x1, y2-y1; L = math.hypot(dx, dy) or 1e-9; best, bi = -1, -1
        for i in range(a+1, b):
            x, y = pts[i]; dd = abs(dy*x-dx*y+x2*y1-y2*x1)/L if L > 1e-9 else math.hypot(x-x1, y-y1)
            if dd > best: best, bi = dd, i
        if best > eps: keep[bi] = True; st += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]
# vùng quần đảo Hoàng Sa, Trường Sa: bỏ đảo nhỏ của mọi nước ở đây, trang vẽ tự đánh dấu (Việt Nam)
BOX = [(110.9, 113.2, 15.5, 17.4), (109.5, 117.0, 4.0, 11.7)]
NAMEFIX = {"Dem. Rep. Korea": "North Korea", "Korea": "South Korea", "Lao PDR": "Laos", "Brunei Darussalam": "Brunei"}
d = json.load(open(src, encoding='utf-8')); res = {}; npts = 0
for f in d['features']:
    n = f['properties'].get('NAME') or f['properties']['ADMIN']; n = NAMEFIX.get(n, n)
    if n in ('Spratly Is.', 'Scarborough Reef', 'Paracel Is.'): continue
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for poly in polys:
        ring = poly[0]; xs = [p[0] for p in ring]; ys = [p[1] for p in ring]
        if not (BB[0] <= max(xs) and min(xs) <= BB[1] and BB[2] <= max(ys) and min(ys) <= BB[3]): continue
        if n != 'Vietnam' and any(a <= min(xs) and max(xs) <= b and c <= min(ys) and max(ys) <= e for a, b, c, e in BOX): continue
        pts = dp([P(lo, la) for lo, la in ring], tol)
        area = abs(sum(pts[i][0]*pts[i-1][1]-pts[i-1][0]*pts[i][1] for i in range(len(pts))))/2
        if len(pts) < 4 or area < 0.12: continue
        res.setdefault(n, []).append([round(v, 2) for p in pts for v in p]); npts += len(pts)
open(out, 'w', encoding='utf-8').write('window.HD=' + json.dumps(res, separators=(',', ':')) + ';')
print(len(res), 'nước', npts, 'điểm', sorted(res)[:80])
