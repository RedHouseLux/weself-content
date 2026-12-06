import cv2, numpy as np, json, sys
im = cv2.imread(sys.argv[1], cv2.IMREAD_UNCHANGED).astype(np.float32)
S = 4
im = cv2.resize(im, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
b,g,r,a = [im[...,i] for i in range(4)]
mx = np.maximum(np.maximum(r,g),b); mn = np.minimum(np.minimum(r,g),b)
sat = (mx-mn)/(mx+1e-3)
opaque = a > 128
white = opaque & (sat < 0.12) & (mx > 225)
colored = opaque & ~white
hsv = cv2.cvtColor(np.clip(im[...,:3],0,255).astype(np.uint8), cv2.COLOR_BGR2HSV)
hue = hsv[...,0].astype(np.float32)*2
teal = colored & (hue < 205)
peri = colored & (hue >= 205)
def largest(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    i = 1+np.argmax(st[1:,cv2.CC_STAT_AREA]); return lab==i
def clean(m, k=5):
    m = m.astype(np.uint8)*255
    m = cv2.GaussianBlur(m, (0,0), 3)
    return (m > 127).astype(np.uint8)
T = clean(largest(clean(teal))); Pm = clean(largest(clean(peri)))
op = (T|Pm).astype(np.uint8)
closed = cv2.morphologyEx(op, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))
lines = clean((closed>0) & (op==0))
dT = cv2.distanceTransform(1-T, cv2.DIST_L2, 5); dP = cv2.distanceTransform(1-Pm, cv2.DIST_L2, 5)
Tf = clean((closed>0) & (dT <= dP)); Pf = clean((closed>0) & (dP < dT))
out = {}
H, W = im.shape[:2]
for name, m in [('teal', Tf), ('peri', Pf), ('white', lines)]:
    mode = cv2.RETR_CCOMP if name=='white' else cv2.RETR_EXTERNAL
    cs, hier = cv2.findContours(m, mode, cv2.CHAIN_APPROX_NONE)
    polys = []
    for c, h in zip(cs, hier[0]):
        if cv2.contourArea(c) < 150: continue
        pts = c[:,0,:].astype(np.float32)
        # smooth along contour
        k = 9
        pad = np.concatenate([pts[-k:], pts, pts[:k]])
        ker = np.ones(2*k+1)/(2*k+1)
        sm = np.stack([np.convolve(pad[:,i], ker, 'valid') for i in range(2)], 1)
        sm = sm[::3]
        polys.append({'hole': bool(h[3] >= 0), 'pts': [[(x-W/2)/H, (H/2-y)/H] for x,y in sm]})
    out[name] = polys
    cv2.imwrite(f'brand/logo-3d/source/mask_{name}.png', m*255)
    print(name, len(polys), [len(p['pts']) for p in polys], [p['hole'] for p in polys])
json.dump(out, open('brand/logo-3d/source/shapes.json','w'))
U = ((Tf|Pf|lines)>0).astype(np.uint8)
ff = U.copy(); mask = np.zeros((H+2,W+2),np.uint8); cv2.floodFill(ff, mask, (0,0), 1)
holes = (ff==0).astype(np.uint8)
cs,_ = cv2.findContours(holes, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
nodes=[]
for c in cs:
    A = cv2.contourArea(c); per = cv2.arcLength(c, True)
    if A < 200: continue
    circ = 4*np.pi*A/per**2
    (x,y),r = cv2.minEnclosingCircle(c)
    print('hole', round(x/S), round(y/S), round(r/S,1), round(circ,2))
    if circ > 0.7: nodes.append([(x-W/2)/H, (H/2-y)/H, r/H])
out['nodes'] = nodes
json.dump(out, open('brand/logo-3d/source/shapes.json','w'))
