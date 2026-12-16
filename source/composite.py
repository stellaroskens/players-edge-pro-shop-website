# Places the new window cling, door poster and door vinyl into the door photo (image 6).
# usage: python3 -I composite.py PHOTO RENDER_DIR OUT_DIR      (Classic signs: RENDER_DIR = signage/, after node source/render_signs.js)
import sys, os
import numpy as np, cv2

photo_p, rd, od = sys.argv[1:4]
os.makedirs(od, exist_ok=True)
src = cv2.imread(photo_p)                       # BGR 2000x1500
H_, W_ = src.shape[:2]
# tidy the door: clone clean wood over the old tape scraps and the torn paper corner
def clone(img, box, dx, dy, feather=4):
    """Poisson (gradient-domain) clone: takes wood texture from (dx, dy) away, matches the light at the patch."""
    x0, y0, x1, y1 = box
    patch = img[y0 + dy:y1 + dy, x0 + dx:x1 + dx].copy()
    mask = np.full(patch.shape[:2], 255, np.uint8)
    center = ((x0 + x1) // 2, (y0 + y1) // 2)
    return cv2.seamlessClone(patch, img, mask, center, cv2.NORMAL_CLONE)
clean = clone(src, (1143, 300, 1200, 352), 0, 62)
clean = clone(clean, (1936, 300, 1998, 366), 0, 72)
clean = clone(clean, (1090, 244, 1126, 276), 44, 0, 3)
out = clean.astype(np.float32)
rng = np.random.default_rng(7)

def quad_mask(q, feather=1.2):
    m = np.zeros((H_, W_), np.float32)
    cv2.fillConvexPoly(m, np.round(np.array(q)).astype(np.int32), 1.0, lineType=cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), feather) if feather else m

def warp(img, dst_quad, rect=None):
    h, w = img.shape[:2]
    rect = rect or [(0, 0), (w, 0), (w, h), (0, h)]
    M = cv2.getPerspectiveTransform(np.float32(rect), np.float32(dst_quad))
    return cv2.warpPerspective(img, M, (W_, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0), M

def to_scene(rgb, black=(20, 19, 21), white=(226, 224, 216)):
    """Print is not a screen: lift blacks, cap whites, warm it to the photo's white balance."""
    b = np.array(black, np.float32)[::-1]; wv = np.array(white, np.float32)[::-1]   # BGR
    return b + rgb.astype(np.float32) / 255.0 * (wv - b)

def prep(path, target_w, target_h):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    im = cv2.resize(im, (int(target_w * 1.5), int(target_h * 1.5)), interpolation=cv2.INTER_AREA)
    return im

def grain(a, sigma=2.2):
    return a + rng.normal(0, sigma, a.shape[:2])[..., None].astype(np.float32)

# ------------------------------------------------------------------ window cling
WQ = [(202, 197), (732, 197), (732, 1350), (212, 1339)]
win = prep(os.path.join(rd, 'Sign-Window@2x.png'), 525, 1135)[..., :3]
win = to_scene(win, black=(17, 17, 19), white=(222, 222, 214))
wwarp, _ = warp(win, WQ)
wm = quad_mask(WQ, 0.9)[..., None]
# light falls from the ceiling: a gentle top-to-bottom falloff and a soft diagonal sheen on the glass
yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
fall = 1.0 - 0.10 * np.clip((yy - 210) / 1140, 0, 1)
sheen = np.exp(-((xx - 0.42 * (yy - 210) - 330) ** 2) / (2 * 70 ** 2)) * 26 + np.exp(-((xx - 0.42 * (yy - 210) - 560) ** 2) / (2 * 22 ** 2)) * 12
# inner shadow under the top and left frame lips
shadow = np.ones((H_, W_), np.float32)
shadow -= 0.38 * np.exp(-np.clip(yy - 199, 0, None) / 12) * (xx > 200) * (xx < 732)
shadow -= 0.30 * np.exp(-np.clip(xx - 203 - (yy - 210) * (10 / 1130), 0, None) / 9) * (yy > 208) * (yy < 1352)
shadow = np.clip(shadow, 0.5, 1)
wl = wwarp * fall[..., None] * shadow[..., None] + sheen[..., None]
wl = cv2.GaussianBlur(grain(wl), (0, 0), 0.55)
out = out * (1 - wm) + wl * wm

# ------------------------------------------------------------------ door poster behind the mat (with the frame's acrylic glare kept)
OPEN = [(1253, 481), (1829, 471), (1815, 1192), (1249, 1180)]       # mat opening, grown 3 px to hide the old red edge
# the 22x28 poster is a little taller than the opening: extend under the mat top and bottom
def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
ext = 0.012
PQ = [lerp(OPEN[3], OPEN[0], 1 + ext), lerp(OPEN[2], OPEN[1], 1 + ext), lerp(OPEN[1], OPEN[2], 1 + ext), lerp(OPEN[0], OPEN[3], 1 + ext)]
door = prep(os.path.join(rd, 'Sign-Door@2x.png'), 565, 719)[..., :3]
door = to_scene(door, black=(22, 21, 23), white=(232, 230, 222))
dwarp, _ = warp(door, PQ)
dm = quad_mask(OPEN, 0.8)[..., None]
# glare: the bright, colourless streaks on the acrylic over the old red insert (skip the two white paper sheets)
o = src.astype(np.float32)
g = np.clip((np.minimum(o[..., 0], o[..., 1]) - 95) / 130, 0, 1)
paper = np.zeros((H_, W_), np.float32)
cv2.rectangle(paper, (1352, 590), (1668, 830), 1, -1); cv2.rectangle(paper, (1415, 872), (1728, 1112), 1, -1)
g *= (1 - cv2.GaussianBlur(paper, (0, 0), 6)) * quad_mask(OPEN, 0)
g = cv2.GaussianBlur(g, (0, 0), 2.0)
# the reflection band also crosses where the paper sheets were: continue the strongest streak across
band = np.exp(-((yy - (548 - (xx - 1256) * 0.075)) ** 2) / (2 * 6 ** 2)) * quad_mask(OPEN, 0) * 0.55
glare = np.clip(g + band, 0, 1)[..., None] * 0.75
dl = dwarp * (1 - 0.06 * np.clip((yy - 480) / 700, 0, 1))[..., None]
dl = cv2.GaussianBlur(grain(dl), (0, 0), 0.5)
dl = 255 - (255 - dl) * (1 - glare)            # screen the glare back on
# mat shadow on the poster's top edge
dl *= (1 - 0.35 * np.exp(-np.clip(yy - (484 - (xx - 1256) * 0.0176), 0, None) / 7))[..., None]
out = out * (1 - dm) + dl * dm

# ------------------------------------------------------------------ cut vinyl lettering on the door, above the frame
MAT = [(1206, 432), (1879, 422), (1861, 1238), (1202, 1222)]
mat_rect = [(0, 0), (672, 0), (672, 806), (0, 806)]
Md = cv2.getPerspectiveTransform(np.float32(mat_rect), np.float32(MAT))
vp = os.path.join(rd, 'door-vinyl@2x.png')
vin = cv2.imread(vp if os.path.exists(vp) else os.path.join(rd, 'door-vinyl-lettering@2x.png'), cv2.IMREAD_UNCHANGED)   # render_print.js / render_signs.js names
vw = 560; vh = vw * vin.shape[0] / vin.shape[1]
cx, top = 336, -40 - vh                           # centred on the frame, ~1.5 in above it
plane_q = np.float32([(cx - vw / 2, top), (cx + vw / 2, top), (cx + vw / 2, top + vh), (cx - vw / 2, top + vh)])
img_q = cv2.perspectiveTransform(plane_q[None], Md)[0]
vin_s = cv2.resize(vin, (int(vw * 1.6), int(vh * 1.6)), interpolation=cv2.INTER_AREA)
vwarp, _ = warp(vin_s, img_q)
va = (vwarp[..., 3:4].astype(np.float32) / 255.0) * 0.96
vc = to_scene(vwarp[..., :3], black=(30, 28, 28), white=(214, 212, 204))
# the door is darker toward the top: match it, and let the wood grain show through faintly
lum = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY).astype(np.float32)
tex = (lum - cv2.GaussianBlur(lum, (0, 0), 6))[..., None] * 0.35
vc = vc * 0.9 + tex
vc = cv2.GaussianBlur(vc, (0, 0), 0.6)
# soft drop shadow
sh = cv2.GaussianBlur(va[..., 0], (0, 0), 2.5)
sh = np.roll(np.roll(sh, 2, 0), 1, 1)[..., None] * 0.25
out = out * (1 - sh)
out = out * (1 - va) + vc * va

res = np.clip(out, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(od, 'door-after.jpg'), res, [cv2.IMWRITE_JPEG_QUALITY, 90])
cv2.imwrite(os.path.join(od, 'door-before.jpg'), src, [cv2.IMWRITE_JPEG_QUALITY, 88])
print('ok', res.shape)
