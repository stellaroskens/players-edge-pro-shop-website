# Web-ready photo set for Players Edge Pro Shop: crop, remove shelf-price readouts,
# soften background clutter (depth blur outside a focus ellipse), consistent cool-neutral grade.
import cv2, numpy as np, sys, os
SRC = sys.argv[1]; OUT = sys.argv[2]

def load(n): return cv2.imread(os.path.join(SRC, f'{n}.jpg'))

def scrub_prices(img, rois):
    """Remove white digits inside dark price boxes (keeps the boxes, blanks the numbers)."""
    for (x0,y0,x1,y1) in rois:
        roi = img[y0:y1, x0:x1]
        g = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        dark = (g < 95).astype(np.uint8)*255
        dark = cv2.morphologyEx(dark, cv2.MORPH_CLOSE, np.ones((9,9),np.uint8))
        cnts,_ = cv2.findContours(dark, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        filled = np.zeros_like(dark)
        for c in cnts:
            if cv2.contourArea(c) > 0.04*dark.size:
                cv2.drawContours(filled, [cv2.convexHull(c)], -1, 255, -1)
        filled = cv2.erode(filled, np.ones((5,5),np.uint8))
        bright = (g > 105).astype(np.uint8)*255
        mask = cv2.bitwise_and(filled, bright)
        mask = cv2.dilate(mask, np.ones((5,5),np.uint8))
        roi[:] = cv2.inpaint(roi, mask, 7, cv2.INPAINT_TELEA)
        # second pass to kill halos
        g2 = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        m2 = cv2.bitwise_and(filled, ((g2 > 85).astype(np.uint8)*255))
        m2 = cv2.dilate(m2, np.ones((3,3),np.uint8))
        roi[:] = cv2.inpaint(roi, m2, 9, cv2.INPAINT_TELEA)
    return img

def fill_quads(img, quads):
    """Blank a price readout by painting its dark box over the digits."""
    for q in quads:
        pts = np.array(q, np.int32)
        m = np.zeros(img.shape[:2], np.uint8); cv2.fillPoly(m, [pts], 255)
        px = img[m>0].astype(np.float32)
        lum = px.mean(axis=1); dark = px[lum <= np.percentile(lum, 35)]
        col = np.median(dark, axis=0)
        layer = np.empty_like(img, dtype=np.float32); layer[:] = col
        layer += np.random.default_rng(1).normal(0, 2.0, img.shape).astype(np.float32)
        mf = cv2.GaussianBlur(cv2.dilate(m, np.ones((3,3),np.uint8)).astype(np.float32)/255, (0,0), 1.2)[...,None]
        img[:] = np.clip(img*(1-mf) + layer*mf, 0, 255).astype(np.uint8)
    return img

def focus(img, cx, cy, rx, ry, sigma, darken=0.28):
    h,w = img.shape[:2]
    yy,xx = np.mgrid[0:h,0:w].astype(np.float32)
    d = np.sqrt(((xx-cx)/rx)**2 + ((yy-cy)/ry)**2)
    m = np.clip((d-0.75)/0.55, 0, 1)            # 0 inside focus, 1 outside
    m = cv2.GaussianBlur(m, (0,0), 25)[...,None]
    blur = cv2.GaussianBlur(img, (0,0), sigma).astype(np.float32)
    out = img.astype(np.float32)*(1-m) + blur*m
    out *= (1 - darken*m)
    return np.clip(out,0,255).astype(np.uint8)

def grade(img, sat=1.06, contrast=1.08, vignette=0.22):
    f = img.astype(np.float32)/255.0
    # gentle S-curve contrast around mid grey
    f = np.clip((f-0.5)*contrast+0.5, 0, 1)
    f = f*f*(3-2*f)*0.35 + f*0.65
    # cool the shadows a touch, keep highlights neutral (fits a grey/black brand)
    lum = (0.299*f[...,2]+0.587*f[...,1]+0.114*f[...,0])[...,None]
    shadow = np.clip(1-lum*2.2, 0, 1)
    f[...,0] += 0.025*shadow[...,0]; f[...,2] -= 0.012*shadow[...,0]
    hsv = cv2.cvtColor(np.clip(f,0,1).astype(np.float32), cv2.COLOR_BGR2HSV)
    hsv[...,1] = np.clip(hsv[...,1]*sat, 0, 1)
    f = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    h,w = f.shape[:2]
    yy,xx = np.mgrid[0:h,0:w].astype(np.float32)
    d = np.sqrt(((xx-w/2)/(w/2))**2 + ((yy-h/2)/(h/2))**2)
    f *= (1 - vignette*np.clip(d-0.55,0,1)**1.5)[...,None]
    return np.clip(f*255,0,255).astype(np.uint8)

def save(name, img, maxw=2000):
    h,w = img.shape[:2]
    if w > maxw:
        img = cv2.resize(img, (maxw, int(h*maxw/w)), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(OUT, name), img, [cv2.IMWRITE_JPEG_QUALITY, 84, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])
    print(name, img.shape[1], img.shape[0])

# 1 Hero: angled ball wall (Hustle Glow, Ion Pro, Origin EX, Viking Conquest)
im = load(14)
im = scrub_prices(im, [(925,940,1008,1065)])
im = fill_quads(im, [
    [(1546,46),(1660,22),(1660,70),(1546,98)],     # Portal, drilled price
    [(1543,108),(1658,80),(1658,123),(1543,153)],  # Portal, undrilled price
    [(896,254),(963,233),(963,276),(896,298)],     # Bionic, upper
    [(896,302),(963,284),(963,320),(896,338)],     # Bionic, lower
])
c = im[0:1070, 200:2000].copy()
c = focus(c, 1050, 560, 1000, 720, 7, darken=0.18)
save('wall-hero.jpg', grade(c))

# 2 Corner ball wall: same layout, cropped above the counter clutter
im = load(18)
c = im[110:1000, 150:1995].copy()
save('wall-corner.jpg', grade(c, vignette=0.18))

# 3 Drill press + Tri-Oval jig + digital readout (precision drilling)
im = load(15)
c = im[100:1900, 250:1500].copy()
c = focus(c, 660, 900, 560, 900, 11, darken=0.30)
save('drill-press.jpg', grade(c), maxw=1250)

# 4 Drill bits (fractional sizes) with the jig behind
im = load(4)
c = im[380:1500, 60:2000].copy()
save('drill-bits.jpg', grade(c, vignette=0.25))

# 5 Fitting tools: span gauge, pitch gauge, bowtie gauge
im = load(3)
c = im[0:1400, 560:2000].copy()
c = focus(c, 620, 820, 720, 640, 8, darken=0.25)
save('fit-tools.jpg', grade(c), maxw=1440)

# 6 Layout: Pro Sect on a Storm ball (crop above the customer label)
im = load(10)
c = im[330:1010, 420:1850].copy()
save('layout.jpg', grade(c, vignette=0.2))

# 7 Workshop: inserts, slugs and tools, soft background
im = load(17)
c = im[350:1500, 0:2000].copy()
c = focus(c, 1150, 380, 980, 640, 7, darken=0.28)
save('workshop.jpg', grade(c))

# 8 Bench: balls mid-fit
im = load(8)
c = im[560:1320, 230:2000].copy()
c = focus(c, 900, 420, 950, 520, 7, darken=0.22)
save('bench.jpg', grade(c))

# 9 Straight ball wall (second wall)
im = load(11)
c = im[120:1180, 260:1960].copy()
save('wall-straight.jpg', grade(c, vignette=0.2))
