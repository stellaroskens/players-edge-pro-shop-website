# Builds Logo 6, "Script Ball": the red bowling ball, the "Players Edge" script, the red swoosh and PRO SHOP,
# as outlined SVG (no fonts needed to open the files) plus the path data the site builder inlines.
# The look follows the brand board the client picked (red ball, connected script, cream / black / red).
#
# usage (from the repo root):
#   python3 -I source/brand/script_logo.py <Damion-Regular.ttf> <Barlow-Bold.ttf>
# Needs fontTools and uharfbuzz (pip install fonttools uharfbuzz). Both fonts are free Google Fonts (OFL):
#   Damion  https://fonts.google.com/specimen/Damion   (the script; thickened here with a matching stroke)
#   Barlow  https://fonts.google.com/specimen/Barlow   (PRO SHOP)
# Writes logos/logo-6-script-ball.svg (for light backgrounds), logos/logo-6-script-ball-light.svg (for dark),
# logos/logo-6-script-ball-1c.svg (one colour, for embroidery and vinyl), logos/logo-6-ball-mark.svg (the ball alone,
# for icons) and source/site/script-logo.json.
import json, os, sys
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPT_TTF, SANS_TTF = sys.argv[1], sys.argv[2]

RED, RED_DARK, INK, CREAM = '#C8102E', '#7A0A16', '#141414', '#F3EBDD'
S = 1000            # script size in logo units
HEFT = 13           # extra stroke around the script outline, so the thin Damion strokes read as bold sign lettering

def shape(path, text, size, tracking=0.0):
    """Shape text with HarfBuzz (kerning, ligatures, mark positioning) and return (svg path d, bounds)."""
    blob = hb.Blob.from_file_path(path)
    face = hb.Face(blob); font = hb.Font(face)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {'kern': True, 'liga': True})
    tt = TTFont(path); gs = tt.getGlyphSet(); order = tt.getGlyphOrder()
    k = size / tt['head'].unitsPerEm
    pen = SVGPathPen(gs); bpen = BoundsPen(gs)
    x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        t = (k, 0, 0, -k, (x + pos.x_offset) * k, -pos.y_offset * k)     # flip y: SVG y grows downward
        gs[name].draw(TransformPen(pen, t)); gs[name].draw(TransformPen(bpen, t))
        x += pos.x_advance + tracking * tt['head'].unitsPerEm
    return pen.getCommands(), bpen.bounds   # bounds: xMin, yMin, xMax, yMax in SVG coordinates

script_d, (sx0, sy0, sx1, sy1) = shape(SCRIPT_TTF, 'Players Edge', S)
sx0 -= HEFT / 2; sy0 -= HEFT / 2; sx1 += HEFT / 2; sy1 += HEFT / 2
top = sy0                                   # top of the P (negative: above the baseline)

# the ball sits left of the P, a little low, and the P's stem overlaps its right edge
R = (0 - top) * 0.74
bx, by = sx0 - R * 0.78, -R * 0.56
script_shift = 0                            # script stays at x = 0; the ball overlaps it by design

# swoosh: a tapered red stroke from under the ball, under "Players", rising to the end of "Edge"
x0, y0 = bx + R * 0.55, by + R * 0.98
x1, y1 = sx1 + 30, -0.20 * S
W = x1 - x0
swoosh = (f'M{x0:.1f} {y0:.1f} C{x0 + .28 * W:.1f} {y0 + .03 * S:.1f} {x1 - .42 * W:.1f} {y1 + .24 * S:.1f} {x1:.1f} {y1:.1f} '
          f'C{x1 - .34 * W:.1f} {y1 + .44 * S:.1f} {x0 + .30 * W:.1f} {y0 + .21 * S:.1f} {x0:.1f} {y0:.1f}Z')

# PRO SHOP, centred under the script, with a red rule on each side
PS = 0.21 * S
ps_d, (px0, py0, px1, py1) = shape(SANS_TTF, 'PRO SHOP', PS, tracking=0.30)
cx = (sx0 + sx1) / 2 + 0.06 * S
ps_base = 0.56 * S
dx = cx - (px0 + px1) / 2
ps_box = (px0 + dx, py0 + ps_base, px1 + dx, py1 + ps_base)
rule_y = ps_base + (py0 + py1) / 2 - 0.016 * S
rule_len, rule_gap, rule_t = 0.52 * S, 0.10 * S, 0.034 * S
rules = [(ps_box[0] - rule_gap - rule_len, rule_y, rule_len, rule_t), (ps_box[2] + rule_gap, rule_y, rule_len, rule_t)]

# view box around everything
pad = 0.06 * S
vx0 = min(bx - R, rules[0][0]) - pad
vy0 = min(top, by - R) - pad
vx1 = max(sx1, x1, rules[1][0] + rule_len) + pad
vy1 = max(ps_box[3], by + R, y0 + .2 * S) + pad
VB = f'{vx0:.0f} {vy0:.0f} {vx1 - vx0:.0f} {vy1 - vy0:.0f}'

def ball_svg(cx, cy, r, ink=INK, uid='b'):
    """Glossy red ball with three holes and a dark outline, like the brand board's sign."""
    holes = [(0.30, -0.50, 0.135), (0.58, -0.26, 0.135), (0.10, -0.06, 0.16)]
    h = ''.join(f'<ellipse cx="{cx + r * a:.1f}" cy="{cy + r * b:.1f}" rx="{r * s:.1f}" ry="{r * s * .9:.1f}" fill="#1A0306"/>'
                f'<path d="M{cx + r * (a - s * .8):.1f} {cy + r * (b + s * .35):.1f} A{r * s:.1f} {r * s * .9:.1f} 0 0 0 {cx + r * (a + s * .8):.1f} {cy + r * (b + s * .35):.1f}" '
                f'fill="none" stroke="#FF6B6B" stroke-opacity=".55" stroke-width="{r * .03:.1f}" stroke-linecap="round"/>' for a, b, s in holes)
    return (f'<defs><radialGradient id="{uid}-red" cx="36%" cy="30%" r="78%"><stop offset="0" stop-color="#FF5A55"/><stop offset=".32" stop-color="#E0161F"/>'
            f'<stop offset=".72" stop-color="#A40C17"/><stop offset="1" stop-color="#4E050A"/></radialGradient>'
            f'<radialGradient id="{uid}-shine" cx="30%" cy="24%" r="30%"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{uid}-red)" stroke="{ink}" stroke-width="{r * .07:.1f}"/>'
            f'<path d="M{cx - r * .75:.1f} {cy + r * .2:.1f} C{cx - r * .4:.1f} {cy + r * .05:.1f} {cx - r * .2:.1f} {cy + r * .55:.1f} {cx + r * .35:.1f} {cy + r * .5:.1f} '
            f'C{cx + r * .1:.1f} {cy + r * .75:.1f} {cx - r * .45:.1f} {cy + r * .72:.1f} {cx - r * .75:.1f} {cy + r * .2:.1f}Z" fill="#3A0408" fill-opacity=".35"/>'
            f'{h}<ellipse cx="{cx - r * .32:.1f}" cy="{cy - r * .42:.1f}" rx="{r * .42:.1f}" ry="{r * .3:.1f}" fill="url(#{uid}-shine)" transform="rotate(-28 {cx - r * .32:.1f} {cy - r * .42:.1f})"/>')

def lockup_svg(script_fill, ink, title):
    rl = ''.join(f'<rect x="{x:.1f}" y="{y - t / 2:.1f}" width="{w:.1f}" height="{t:.1f}" rx="{t / 2:.1f}" fill="{RED}"/>' for x, y, w, t in rules)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" role="img" aria-labelledby="t"><title id="t">{title}</title>'
            f'<path d="{swoosh}" fill="{RED}"/>'
            f'{ball_svg(bx, by, R, ink)}'
            f'<path d="{script_d}" fill="{script_fill}" stroke="{script_fill}" stroke-width="{HEFT}" stroke-linejoin="round"/>'
            f'<path d="{ps_d}" transform="translate({dx:.1f} {ps_base:.1f})" fill="{script_fill}"/>{rl}</svg>\n')

os.makedirs(os.path.join(ROOT, 'logos'), exist_ok=True)
open(os.path.join(ROOT, 'logos', 'logo-6-script-ball.svg'), 'w').write(lockup_svg(INK, INK, 'Players Edge Pro Shop'))
open(os.path.join(ROOT, 'logos', 'logo-6-script-ball-light.svg'), 'w').write(lockup_svg(CREAM, '#0B0B0C', 'Players Edge Pro Shop'))
# one-colour version (embroidery, vinyl, stamps): the ball is a solid disc with its holes knocked out
holes_1c = ''.join(f' M{bx + R * a + R * s:.1f} {by + R * b:.1f} a{R * s:.1f} {R * s * .9:.1f} 0 1 0 {-2 * R * s:.1f} 0 a{R * s:.1f} {R * s * .9:.1f} 0 1 0 {2 * R * s:.1f} 0Z'
                   for a, b, s in [(0.30, -0.50, 0.135), (0.58, -0.26, 0.135), (0.10, -0.06, 0.16)])
disc = f'M{bx + R:.1f} {by:.1f} a{R:.1f} {R:.1f} 0 1 0 {-2 * R:.1f} 0 a{R:.1f} {R:.1f} 0 1 0 {2 * R:.1f} 0Z'
rl1 = ''.join(f'<rect x="{x:.1f}" y="{y - t / 2:.1f}" width="{w:.1f}" height="{t:.1f}" rx="{t / 2:.1f}"/>' for x, y, w, t in rules)
open(os.path.join(ROOT, 'logos', 'logo-6-script-ball-1c.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" role="img" aria-labelledby="t"><title id="t">Players Edge Pro Shop</title><g fill="#141414">'
    f'<path d="{swoosh}"/><path d="{disc}{holes_1c}" fill-rule="evenodd"/>'
    f'<path d="{script_d}" stroke="#141414" stroke-width="{HEFT}" stroke-linejoin="round"/>'
    f'<path d="{ps_d}" transform="translate({dx:.1f} {ps_base:.1f})"/>{rl1}</g></svg>\n')
m = R * 1.08
open(os.path.join(ROOT, 'logos', 'logo-6-ball-mark.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{bx - m:.1f} {by - m:.1f} {2 * m:.1f} {2 * m:.1f}" role="img" aria-labelledby="t"><title id="t">Players Edge Pro Shop</title>{ball_svg(bx, by, R)}</svg>\n')
json.dump({'viewBox': VB, 'script': script_d, 'heft': HEFT, 'swoosh': swoosh, 'proshop': ps_d, 'proshop_dx': round(dx, 1), 'proshop_base': round(ps_base, 1),
           'rules': [[round(v, 1) for v in r] for r in rules], 'ball': [round(bx, 1), round(by, 1), round(R, 1)],
           'ball_svg': ball_svg(bx, by, R, INK, 'pe'), 'mark_viewBox': f'{bx - m:.1f} {by - m:.1f} {2 * m:.1f} {2 * m:.1f}'},
          open(os.path.join(ROOT, 'source', 'site', 'script-logo.json'), 'w'))
print('logo 6 written; viewBox', VB)
