# Builds Logo 7, "Frame Badge", for the fourth build (#4): an original framed badge in the Classic colours.
# Layout idea from the client's reference (a thin frame, pins breaking the top edge, a ball breaking the bottom edge,
# wide-spaced caps in the middle), drawn from scratch here: fanned pins with red neck stripes, PRO and SHOP on the top
# edge, PLAYERS EDGE in Barlow, a red inset line like the Classic sign's frame, and the Classic red ball.
# No founding year: the reference's "EST." line is left out on purpose until Aaron gives a real date.
#
# usage (from the repo root):
#   python3 -I source/brand/badge_logo.py <Barlow-SemiBold.ttf> <Barlow-Bold.ttf>
# Needs fontTools and uharfbuzz (pip install fonttools uharfbuzz). Barlow is a free Google Font (OFL).
# Writes, all as outlines (no fonts needed to open them):
#   logos/logo-7-badge.svg            full badge, for light backgrounds
#   logos/logo-7-badge-light.svg      full badge, for dark backgrounds
#   logos/logo-7-badge-1c.svg         one colour, for vinyl, embroidery and stamps
#   logos/logo-7-badge-compact.svg    no place line, sized for a website header (and -compact-light.svg)
#   logos/logo-7-badge-mark.svg       pins and ball in a square frame, for icons
#   source/site/badge-logo.json       the same artwork as templates the site builder inlines
import json, os, sys, math
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEMI, BOLD = sys.argv[1], sys.argv[2]
RED, INK, CREAM, PAPER = '#C8102E', '#141414', '#F3EBDD', '#FBF7F0'

def shape(path, text, size, tracking=0.0, ox=0.0, oy=0.0):
    """Shape text with HarfBuzz and return (svg path d placed at ox/oy baseline, bounds, advance width)."""
    face = hb.Face(hb.Blob.from_file_path(path)); font = hb.Font(face)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {'kern': True, 'liga': True})
    tt = TTFont(path); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); upm = tt['head'].unitsPerEm
    k = size / upm; pen = SVGPathPen(gs); bpen = BoundsPen(gs); x = 0
    for n, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        t = (k, 0, 0, -k, ox + (x + pos.x_offset) * k, oy - pos.y_offset * k)
        gs[order[info.codepoint]].draw(TransformPen(pen, t)); gs[order[info.codepoint]].draw(TransformPen(bpen, t))
        x += pos.x_advance + (tracking * upm if n < len(buf.glyph_infos) - 1 else 0)
    return pen.getCommands(), bpen.bounds

def centred(path, text, size, tracking, cx, base):
    """Shape once to measure, then again centred on cx (ink bounds, so tracking does not pull it off centre)."""
    _, (x0, _, x1, _) = shape(path, text, size, tracking)
    return shape(path, text, size, tracking, cx - (x0 + x1) / 2, base)

# ---------------------------------------------------------------- the pin
# Profile of a regulation pin (15 in tall): (height fraction, half-width fraction of height).
PROFILE = [(0, .068), (.05, .105), (.14, .148), (.25, .159), (.37, .143), (.50, .100), (.60, .066), (.66, .058),
           (.74, .066), (.84, .084), (.91, .078), (.965, .052), (1.0, 0)]

def profile_pts(n=46):
    """Smooth the profile with Catmull-Rom and return (t, w) samples from base to crown."""
    P = PROFILE; out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for s in range(n // (len(P) - 1) + 1):
            u = s / (n // (len(P) - 1) + 1)
            f = lambda a, b, c, d: .5 * (2 * b + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3)
            out.append((f(p0[0], p1[0], p2[0], p3[0]), max(0, f(p0[1], p1[1], p2[1], p3[1]))))
    out.append(P[-1]); return out
PTS = profile_pts()

def pin(cx, base, h, angle=0.0):
    """Return (outline d, stripes d) for a pin standing at (cx, base), h tall, rotated about its base."""
    a = math.radians(angle); ca, sa = math.cos(a), math.sin(a)
    def P(x, y):   # x across, y up, in pin units
        return f'{cx + x * ca - (-y) * sa:.1f} {base + x * sa + (-y) * ca:.1f}'
    right = [P(w * h, t * h) for t, w in PTS]; left = [P(-w * h, t * h) for t, w in reversed(PTS)]
    outline = 'M' + ' L'.join(right + left) + 'Z'
    def band(t0, t1):
        seg = [(t, w) for t, w in PTS if t0 <= t <= t1]
        w0 = next(w for t, w in PTS if t >= t0); w1 = next(w for t, w in PTS if t >= t1)
        side = [(t0, w0)] + seg + [(t1, w1)]
        return 'M' + ' L'.join([P(w * h * 1.004, t * h) for t, w in side] + [P(-w * h * 1.004, t * h) for t, w in reversed(side)]) + 'Z'
    return outline, band(.585, .625) + band(.675, .715)

def pins(cx, base, h):
    """Three fanned pins: the two back pins lean out, the front pin stands tall in the middle."""
    back = [pin(cx - .21 * h, base - .035 * h, .9 * h, -15), pin(cx + .21 * h, base - .035 * h, .9 * h, 15)]
    return back + [pin(cx, base, h, 0)]

def pins_svg(ps, fill, ink, stripe, sw):
    return ''.join(f'<path d="{o}" fill="{fill}" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/><path d="{s}" fill="{stripe}"/>' for o, s in ps)

def ball(cx, cy, r, fill, ink, shine, sw):
    holes = [(-.30, -.34, .13), (.04, -.47, .13), (-.05, -.10, .15)]
    h = ''.join(f'<ellipse cx="{cx + r * a:.1f}" cy="{cy + r * b:.1f}" rx="{r * s:.1f}" ry="{r * s * .92:.1f}" fill="{ink}"/>' for a, b, s in holes)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{ink}" stroke-width="{sw}"/>{h}'
            f'<path d="M{cx + r * .42:.1f} {cy - r * .52:.1f} A{r * .66:.1f} {r * .66:.1f} 0 0 1 {cx + r * .64:.1f} {cy + r * .05:.1f}" fill="none" '
            f'stroke="{shine}" stroke-width="{r * .1:.1f}" stroke-linecap="round" opacity=".9"/>')

def ball_1c(cx, cy, r):
    holes = [(-.30, -.34, .13), (.04, -.47, .13), (-.05, -.10, .15)]
    d = f'M{cx + r:.1f} {cy:.1f} a{r:.1f} {r:.1f} 0 1 0 {-2 * r:.1f} 0 a{r:.1f} {r:.1f} 0 1 0 {2 * r:.1f} 0Z'
    d += ''.join(f' M{cx + r * a + r * s:.1f} {cy + r * b:.1f} a{r * s:.1f} {r * s * .92:.1f} 0 1 0 {-2 * r * s:.1f} 0 a{r * s:.1f} {r * s * .92:.1f} 0 1 0 {2 * r * s:.1f} 0Z' for a, b, s in holes)
    return d

def frame_d(x0, y0, x1, y1, top_gap, bottom_gap):
    """A rectangle with a gap in the middle of the top edge and of the bottom edge (two open strokes)."""
    tg, bg = top_gap, bottom_gap
    return (f'M{-tg:.1f} {y0:.1f} H{x0:.1f} V{y1:.1f} H{-bg:.1f} '
            f'M{tg:.1f} {y0:.1f} H{x1:.1f} V{y1:.1f} H{bg:.1f}')

# ---------------------------------------------------------------- layout (units: PLAYERS EDGE is 120 tall)
def build(place_line=True):
    WS, WT = 120, 0.17                      # word size and tracking
    word_d, (wx0, wy0, wx1, wy1) = centred(SEMI, 'PLAYERS EDGE', WS, WT, 0, 0)
    cap_top = wy0                           # about -84
    pad_x = 78 if place_line else 44        # the compact (header) badge hugs the words, so they read larger
    fx0, fx1 = wx0 - pad_x, wx1 + pad_x
    H = 214 if place_line else 156          # front pin height
    pin_base = cap_top - 30
    fy0 = pin_base - .36 * H                # the top edge crosses the pins' bellies
    parts, red = [], []
    # PRO and SHOP sit on the top edge, either side of the pins
    TS, TT = (40, 0.26) if place_line else (46, 0.22)
    _, (a0, ay0, a1, ay1) = shape(BOLD, 'PRO', TS, TT)
    tbase = fy0 + (-ay0) / 2 - 1            # optical centre of the caps on the line
    span = .21 * H + .19 * H + 30           # half-width of the pin cluster plus air
    pro_d, (p0, _, p1, _) = shape(BOLD, 'PRO', TS, TT, -span - (a1 - a0) - a0, tbase)
    _, (b0, _, b1, _) = shape(BOLD, 'SHOP', TS, TT)
    shop_d, (q0, _, q1, _) = shape(BOLD, 'SHOP', TS, TT, span - b0, tbase)
    top_gap = q1 + 24                       # p0 mirrors q1, since both sit span from the centre
    if place_line:
        PS, PT = 30, 0.30
        place_d, (l0, ly0, l1, ly1) = centred(SEMI, 'LINN LANES · LEBANON, OREGON', PS, PT, 0, 64)
        rule_y = 64 + (ly0 - 64) / 2 + 1
        rules = [(l0 - 22 - 58, rule_y, 58), (l1 + 22, rule_y, 58)]
        fy1 = 64 + 70
    else:
        place_d, rules = '', []
        fy1 = 58
    R = 60 if place_line else 44            # ball radius, centred on the bottom edge
    bottom_gap = R + 20
    stroke, inset, red_w = (8, 15, 3.2) if place_line else (9, 14, 4)
    frame = frame_d(fx0, fy0, fx1, fy1, top_gap, bottom_gap)
    inner = frame_d(fx0 + inset, fy0 + inset, fx1 - inset, fy1 - inset, top_gap, bottom_gap)
    P = pins(0, pin_base, H)
    m = 20 if place_line else 8
    vb = (fx0 - m, pin_base - H - m, (fx1 - fx0) + 2 * m, (fy1 + R + m) - (pin_base - H - m))
    return dict(word=word_d, pro=pro_d, shop=shop_d, place=place_d, rules=rules, frame=frame, inner=inner, stroke=stroke, red_w=red_w,
                pins=P, ball=(0, fy1, R), vb=vb)

def art(L, ink, pin_fill, pin_ink, ball_ink, shine, red=RED):
    rl = ''.join(f'<rect x="{x:.1f}" y="{y - 1.7:.1f}" width="{w:.1f}" height="3.4" rx="1.7" fill="{red}"/>' for x, y, w in L['rules'])
    cx, cy, R = L['ball']
    return (f'<path d="{L["frame"]}" fill="none" stroke="{ink}" stroke-width="{L["stroke"]}" stroke-linecap="square"/>'
            f'<path d="{L["inner"]}" fill="none" stroke="{red}" stroke-width="{L["red_w"]}" stroke-linecap="square"/>'
            f'{pins_svg(L["pins"], pin_fill, pin_ink, red, 6)}'
            f'<path d="{L["pro"]}" fill="{ink}"/><path d="{L["shop"]}" fill="{ink}"/><path d="{L["word"]}" fill="{ink}"/>'
            + (f'<path d="{L["place"]}" fill="{ink}"/>{rl}' if L['place'] else '')
            + ball(cx, cy, R, red, ball_ink, shine, 6))

def art_1c(L, c):
    cx, cy, R = L['ball']
    rl = ''.join(f'<rect x="{x:.1f}" y="{y - 1.7:.1f}" width="{w:.1f}" height="3.4" rx="1.7"/>' for x, y, w in L['rules'])
    pin_paths = ''.join(f'<path d="{o}" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round"/><path d="{s}"/>' for o, s in L['pins'])
    return (f'<g fill="{c}"><path d="{L["frame"]}" fill="none" stroke="{c}" stroke-width="{L["stroke"]}" stroke-linecap="square"/>'
            f'<path d="{L["inner"]}" fill="none" stroke="{c}" stroke-width="{L["red_w"]}" stroke-linecap="square"/>{pin_paths}'
            f'<path d="{L["pro"]}"/><path d="{L["shop"]}"/><path d="{L["word"]}"/>'
            + (f'<path d="{L["place"]}"/>{rl}' if L['place'] else '') + f'<path d="{ball_1c(cx, cy, R)}" fill-rule="evenodd"/></g>')

def vbs(v): return ' '.join(f'{n:.0f}' for n in v)
def svg(vb, body): return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vbs(vb)}" role="img" aria-labelledby="t">'
                           f'<title id="t">Players Edge Pro Shop</title>{body}</svg>\n')

FULL, COMPACT = build(True), build(False)
DARK = dict(ink=INK, pin_fill=PAPER, pin_ink=INK, ball_ink=INK, shine='#FF8A8F')
LIGHT = dict(ink=CREAM, pin_fill=CREAM, pin_ink='#0B0B0C', ball_ink='#0B0B0C', shine='#FF8A8F')

# the mark: square frame, pins on top, ball below, no words
def mark():
    H, R, s = 150, 46, 7
    x0, x1, y0, y1 = -118, 118, -46, 92
    base = y0 + .64 * H
    gap = .21 * H + .19 * H + 12
    P = pins(0, base, H)
    frame = frame_d(x0, y0, x1, y1, gap, R + 16)
    inner = frame_d(x0 + 13, y0 + 13, x1 - 13, y1 - 13, gap, R + 16)
    body = (f'<path d="{frame}" fill="none" stroke="{INK}" stroke-width="{s}" stroke-linecap="square"/>'
            f'<path d="{inner}" fill="none" stroke="{RED}" stroke-width="3.4" stroke-linecap="square"/>'
            f'{pins_svg(P, PAPER, INK, RED, 5.5)}{ball(0, y1, R, RED, INK, "#FF8A8F", 5.5)}')
    top, bottom = base - H - 12, y1 + R + 12
    side = max(x1 - x0 + 24, bottom - top)          # square view box, so it drops straight into icon slots
    cx, cy = 0, (top + bottom) / 2
    return (cx - side / 2, cy - side / 2, side, side), body

L = os.path.join(ROOT, 'logos')
open(os.path.join(L, 'logo-7-badge.svg'), 'w').write(svg(FULL['vb'], art(FULL, **DARK)))
open(os.path.join(L, 'logo-7-badge-light.svg'), 'w').write(svg(FULL['vb'], art(FULL, **LIGHT)))
open(os.path.join(L, 'logo-7-badge-1c.svg'), 'w').write(svg(FULL['vb'], art_1c(FULL, INK)))
open(os.path.join(L, 'logo-7-badge-compact.svg'), 'w').write(svg(COMPACT['vb'], art(COMPACT, **DARK)))
open(os.path.join(L, 'logo-7-badge-compact-light.svg'), 'w').write(svg(COMPACT['vb'], art(COMPACT, **LIGHT)))
mvb, mbody = mark()
open(os.path.join(L, 'logo-7-badge-mark.svg'), 'w').write(svg(mvb, mbody))
json.dump({'full': {'viewBox': vbs(FULL['vb']), 'dark': art(FULL, **DARK), 'light': art(FULL, **LIGHT)},
           'compact': {'viewBox': vbs(COMPACT['vb']), 'dark': art(COMPACT, **DARK), 'light': art(COMPACT, **LIGHT)},
           'mark': {'viewBox': vbs(mvb), 'dark': mbody}},
          open(os.path.join(ROOT, 'source', 'site', 'badge-logo.json'), 'w'))
print('logo 7 written; full', vbs(FULL['vb']), '| compact', vbs(COMPACT['vb']), '| mark', vbs(mvb))
