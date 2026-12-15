# Sign-Mockup (door & window before/after) and Shop-Refresh (same layout, less clutter) artboards.
# usage: python3 -I boards2.py OUTDIR
import sys, os, json, math

OUT = sys.argv[1]
BLACK, CHAR, GRAPH, STEEL, LIGHT, WHITE = '#0C0D0F', '#16181B', '#2E3238', '#8E949D', '#E9EAEC', '#F2F3F5'
ACC = '{{accent}}'
MONO = "font-family: 'JetBrains Mono', monospace; font-weight: 500"
GROT = "font-family: 'Space Grotesk', sans-serif; font-weight: 700"
FONTS = ('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700'
         '&amp;family=Inter:wght@400;500;600;700&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap')
B = {k: '/_blob/' + v for k, v in dict(
    door_after='542ce6a8d2833c3baf4c96c58abbeaa5', door_before='47bc0cd3d9c4de7cb5df3f685ec1b5bb',
    wall='dd1194d9934cdec3f8fd6db280b6c686', counter='9d296ec3dce2f33b6e8af703d120b556',
    bench='f578184fd0854ef5ecae542a54038b6a', shelves='b283125f43174871dbe11a8d2614e81f',
    wall_hero='70b74d4040447ed726d3f8cd59b19bd6', workshop='8e7eaa872388ffa62b27fc58eea4024a',
    drill='7f4017bf36ce45c708e885cc5815ce3d', fit='cea95c98227cad04b9616ca10297c7ae').items()}

def page(title, w, h, body, bg=CHAR):
    props = json.dumps({"accent": {"editor": "color", "default": "#C6F432",
                                    "options": ["#C6F432", "#FF4438", "#FF8A1F", "#22D3EE"]},
                        "$preview": {"width": w, "height": h}})
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{FONTS}">
<style>
body{{margin:0;background:{bg}}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; box-sizing: border-box; overflow: hidden; background: {bg}; color: {WHITE}; font-family: Inter, system-ui, sans-serif; padding: 48px">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
renderVals() {{
return {{ accent: this.props.accent ?? '#C6F432' }};
}}
}}
</script>
</body>
</html>
'''

def tag(t, solid=False):
    return (f'<span style="{MONO}; font-size: 12px; letter-spacing: 0.14em; padding: 5px 9px; border-radius: 4px; '
            + (f'background: {ACC}; color: {BLACK}' if solid else f'background: rgba(12,13,15,.78); border: 1px solid #3A3F46; color: #E9EAEC') + f'">{t}</span>')

def photo(src, alt, w, h, label=None, solid=False):
    lab = f'<span style="position: absolute; left: 12px; top: 12px">{tag(label, solid)}</span>' if label else ''
    return (f'<figure style="margin: 0; position: relative; width: {w}px; height: {h}px; border-radius: 10px; overflow: hidden; background: {BLACK}">'
            f'<img src="{src}" alt="{alt}" style="width: 100%; height: 100%; object-fit: cover; display: block">{lab}</figure>')

def num(n, size=26):
    return (f'<span style="flex-shrink: 0; width: {size}px; height: {size}px; border-radius: 50%; background: {ACC}; color: {BLACK}; '
            f'{MONO}; font-weight: 700; font-size: {int(size*0.5)}px; display: inline-flex; align-items: center; justify-content: center">{n}</span>')

def steps(items, gap=14, fs=16, start=1):
    return '<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: %dpx">' % gap + ''.join(
        f'<li style="display: flex; gap: 12px; align-items: flex-start">{num(i+start)}<div><p style="margin: 2px 0 3px; font-weight: 700; font-size: {fs+1}px; color: {WHITE}">{t}</p>'
        f'<p style="margin: 0; font-size: {fs-1}px; line-height: 1.45; color: #B5B9C0">{d}</p></div></li>' for i, (t, d) in enumerate(items)) + '</ol>'

# ================================================================== Sign-Mockup  1600 x 1000
def mockup():
    w, h = 1600, 1000
    changes = [
        ('Window: one message, not eight', 'Vendor posters out; one cling for new bowlers in. Print it on perforated window film, approx. 20 &#215; 42 in, so the shop can still see out. Measure the glass first.'),
        ('Door frame: reuse it', 'The red sheet and the letter-size sign become one 22 &#215; 28 in poster that drops into the black frame already on the door.'),
        ('Name on the door', 'Cut silver/white vinyl, about 21 in wide, above the frame. Anyone walking the concourse knows whose shop it is.'),
        ('Kept on purpose', 'The pin plaque and the card decals stay. The old tape scraps come off the door.'),
        ('Move inside', 'The IBPSIA certificate goes in a small frame by the counter. The poster says &#8220;IBPSIA-certified&#8221; for it. The Storm VIP decal can sit in a lower corner of the glass.'),
    ]
    body = f'''<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; margin-bottom: 26px">
<div><p style="margin: 0 0 8px; {MONO}; font-size: 13px; letter-spacing: 0.18em; color: {ACC}">DOOR &amp; WINDOW &#183; PHOTO MOCKUP</p>
<h1 style="margin: 0; {GROT}; font-size: 40px; line-height: 1.05; letter-spacing: -0.01em">The same door, saying one clear thing.</h1></div>
<p style="margin: 0; font-size: 14px; color: {STEEL}; text-align: right; max-width: 380px; line-height: 1.5">Signs placed into the real photo with matched perspective, light and frame glare. Scale taken from the 15 in pin on the wall.</p>
</div>
<div style="display: grid; grid-template-columns: 1040px 1fr; gap: 28px">
{photo(B['door_after'], 'Mockup: new window cling, door poster and door lettering at Players Edge Pro Shop', 1040, 780, 'AFTER', True)}
<div style="display: flex; flex-direction: column; gap: 22px">
{photo(B['door_before'], 'The door and window as they are today', 436, 327, 'BEFORE')}
{steps(changes, 13, 15)}
</div>
</div>'''
    return page('Before / after — door & window', w, h, body)

# ================================================================== planogram illustration (same layout as the corner ball wall)
def ball(cx, cy, r, c1, c2, uid):
    return (f'<defs><radialGradient id="g{uid}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="{c1}"></stop><stop offset="1" stop-color="{c2}"></stop></radialGradient></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#g{uid})"></circle>'
            f'<circle cx="{cx-r*0.28:.1f}" cy="{cy-r*0.22:.1f}" r="{r*0.09:.1f}" fill="#0C0D0F" opacity=".55"></circle>'
            f'<circle cx="{cx-r*0.02:.1f}" cy="{cy-r*0.32:.1f}" r="{r*0.09:.1f}" fill="#0C0D0F" opacity=".55"></circle>'
            f'<circle cx="{cx-r*0.16:.1f}" cy="{cy+r*0.12:.1f}" r="{r*0.11:.1f}" fill="#0C0D0F" opacity=".55"></circle>')

def shelf_unit(cx, cy, r, colors, uid, talker=True):
    s = ball(cx, cy, r, colors[0], colors[1], uid)
    s += f'<rect x="{cx-r-8}" y="{cy+r}" width="{2*r+16}" height="4" rx="2" fill="#BFD3E0" opacity=".9"></rect>'
    if talker:
        s += (f'<rect x="{cx-r+2}" y="{cy+r+9}" width="{2*r-4}" height="17" rx="2.5" fill="#2E3238"></rect>'
              f'<rect x="{cx-r+7}" y="{cy+r+13.5}" width="{r*0.9:.0f}" height="3" rx="1.5" fill="#E9EAEC"></rect>'
              f'<rect x="{cx-r+7}" y="{cy+r+19}" width="{r*0.6:.0f}" height="2.5" rx="1.2" fill="{ACC}"></rect>')
    return s

def slats(x, y, w, h, step=13):
    return ''.join(f'<line x1="{x}" y1="{y+i}" x2="{x+w}" y2="{y+i}" stroke="#C7CCD2" stroke-width="2"></line>' for i in range(step, h, step))

def callout(n, x, y):
    return (f'<circle cx="{x}" cy="{y}" r="13" fill="{ACC}" stroke="#0C0D0F" stroke-width="2"></circle>'
            f'<text x="{x}" y="{y+4.5}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="13" fill="#0C0D0F">{n}</text>')

def planogram():
    W, H = 760, 570
    s = f'<svg viewBox="0 0 {W} {H}" width="736" height="552" role="img" aria-label="Illustration: the corner ball wall after a tidy, same fixtures and layout">'
    s += f'<rect width="{W}" height="{H}" fill="#8F9BA6"></rect>'
    s += '<rect x="0" y="0" width="760" height="22" fill="#E9EAEC"></rect><rect x="0" y="22" width="760" height="5" fill="#2A2522"></rect>'
    # left slatwall panel (left plane of the corner) and right slatwall
    s += '<rect x="26" y="48" width="236" height="352" fill="#F5F5F3"></rect>' + slats(26, 48, 236, 352)
    s += '<rect x="26" y="48" width="236" height="352" fill="none" stroke="#3B302A" stroke-width="6"></rect>'
    s += '<rect x="268" y="40" width="492" height="402" fill="#F5F5F3"></rect>' + slats(268, 40, 492, 402)
    s += '<line x1="265" y1="27" x2="265" y2="470" stroke="#6F7A85" stroke-width="3"></line>'
    # zone rails
    for x0, x1, t in ((34, 254, 'SPARE &amp; FIRST BALLS'), (276, 520, 'BENCHMARK &amp; CONTROL'), (528, 752, 'STRONGER HOOK')):
        s += (f'<rect x="{x0}" y="{(56 if x0 < 260 else 48)}" width="{x1-x0}" height="20" rx="3" fill="#16181B"></rect>'
              f'<text x="{(x0+x1)/2}" y="{(70 if x0 < 260 else 62)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="500" font-size="10.5" letter-spacing="1.4" fill="{ACC}">{t}</text>')
    pal = [('#FF5FA8', '#5A1E44'), ('#9A3B4F', '#2D0F1A'), ('#5D6B8C', '#1B2133'), ('#7E94C4', '#2A3550'),
           ('#FFB347', '#7A2B5E'), ('#5C6E96', '#1F2638'), ('#E2553A', '#4A1410'), ('#3FB8B0', '#5B2A6E'),
           ('#3E9C8E', '#5A2F7A'), ('#C21F3A', '#5C0B17'), ('#7A6CE0', '#B4421F'), ('#2E7F86', '#14212B'),
           ('#4C6FD6', '#141B3A'), ('#8B8FA6', '#2B2E3B')]
    u = 0
    # left panel: 2 cols x 3 rows, same spots as today
    for r_, cy in enumerate((128, 228, 328)):
        for c_, cx in enumerate((92, 196)):
            s += shelf_unit(cx, cy, 34, pal[u % len(pal)], f'l{u}'); u += 1
    # right wall: bag anchor + ball on top row; 4 + 4 below
    s += ('<g><rect x="318" y="80" width="74" height="82" rx="14" fill="#1A1B1E"></rect><rect x="326" y="90" width="58" height="36" rx="8" fill="#A8202F"></rect>'
          '<rect x="340" y="72" width="30" height="12" rx="6" fill="none" stroke="#1A1B1E" stroke-width="5"></rect>'
          '<rect x="310" y="162" width="90" height="4" rx="2" fill="#BFD3E0"></rect></g>')
    s += shelf_unit(470, 112, 33, pal[6], 'r0')
    for row, cy in enumerate((212, 310)):
        for c_, cx in enumerate((326, 432, 546, 668)):
            s += shelf_unit(cx, cy, 32 if c_ == 3 else 31, pal[(7 + row * 4 + c_) % len(pal)], f'r{row}{c_}'); u += 1
    s += shelf_unit(668, 112, 34, pal[9], 'r9')
    # accessory hook rail: grouped, matching tags
    s += '<rect x="292" y="390" width="456" height="4" rx="2" fill="#5B636D"></rect>'
    groups = (('SHOE CARE', 300, ['#E9EAEC', '#8C1F2E', '#E9EAEC']), ('BALL CARE', 452, ['#3C78C8', '#5BBF6A', '#CFC4B0']), ('WEAR', 604, ['#1A1B1E', '#1A1B1E', '#2B5DB8']))
    for name, x0, cols in groups:
        for i, c in enumerate(cols):
            x = x0 + i * 46
            s += (f'<line x1="{x+17}" y1="392" x2="{x+17}" y2="400" stroke="#5B636D" stroke-width="2"></line>'
                  f'<rect x="{x}" y="400" width="34" height="40" rx="4" fill="{c}" stroke="#0C0D0F" stroke-opacity=".25"></rect>'
                  f'<rect x="{x+3}" y="403" width="28" height="9" rx="2" fill="#2E3238"></rect>')
        s += f'<text x="{x0+57}" y="458" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" letter-spacing="1.2" fill="#16181B">{name}</text>'
    # curved counter, cleared; starter-set display + booking card
    s += '<path d="M10 482 L750 478 L750 496 Q560 506 380 500 Q190 494 10 512 Z" fill="#D9BE8E"></path><path d="M10 512 Q190 494 380 500 Q560 506 750 496 L750 503 Q560 513 380 507 Q190 501 10 519 Z" fill="#B99863"></path>'
    s += ball(86, 456, 24, '#FF5FA8', '#5A1E44', 'ss')
    s += '<path d="M118 478 C118 468 124 466 132 466 L139 458 C144 462 149 466 158 468 C164 469 165 472 165 478 Z" fill="#E9EAEC" stroke="#0C0D0F" stroke-width="1.5"></path>'
    s += '<rect x="172" y="446" width="48" height="34" rx="7" fill="#1A1B1E"></rect><rect x="180" y="452" width="32" height="12" rx="3" fill="#A8202F"></rect>'
    s += '<rect x="228" y="452" width="12" height="28" rx="2" fill="#5BBF6A"></rect><rect x="231" y="446" width="6" height="7" fill="#2E3238"></rect>'
    s += f'<rect x="34" y="412" width="232" height="22" rx="3" fill="#0C0D0F"></rect><text x="150" y="427" text-anchor="middle" font-family="Inter, sans-serif" font-weight="700" font-size="10" fill="{ACC}">NEW BOWLER STARTER SET &#183; ASK AARON</text>'
    s += f'<path d="M252 480 L258 450 L304 450 L310 480 Z" fill="#0C0D0F" opacity=".9"></path><rect x="263" y="457" width="36" height="3" rx="1.5" fill="#E9EAEC"></rect><rect x="263" y="464" width="24" height="3" rx="1.5" fill="{ACC}"></rect>'
    # under-counter: boxed stock, labelled, one height
    s += '<rect x="0" y="519" width="760" height="51" fill="#5E6872"></rect>'
    for i in range(13):
        x = 22 + i * 56
        s += f'<rect x="{x}" y="528" width="50" height="38" fill="{["#1A1B1E", "#E9EAEC", "#1A1B1E", "#C21F3A"][i % 4]}" stroke="#0C0D0F" stroke-opacity=".35"></rect><rect x="{x+8}" y="540" width="34" height="10" rx="1" fill="#FFFFFF"></rect>'
    for n, (x, y) in enumerate(((150, 96), (226, 340), (281, 500), (744, 372), (612, 462), (410, 84)), 1):
        s += callout(n, x, y)
    return s + '</svg>'

# ================================================================== Shop-Refresh  1600 x ~2280
def refresh():
    w, h = 1600, 2150
    wall_moves = [
        ('Same shelves, sorted by how a ball plays', 'Three zones read left to right, so a new bowler can find the &#8220;start here&#8221; spot by themselves. Aaron decides which ball goes where.'),
        ('One shelf-talker style', 'Vendor spec cards can stay. The handwritten tags and empty price readouts go. Every ball gets the same small card: name, what it&#8217;s for, &#8220;ask Aaron.&#8221;'),
        ('Counter cleared for the Starter Set', 'Boxed balls move to the shelf under the counter. The counter shows one Starter Set: ball, shoes, bag and cleaning kit, with a &#8220;book your fitting&#8221; card.'),
        ('One hook rail, three groups', 'Accessories hang at one height, grouped as shoe care, ball care and wear, with matching printed tags.'),
        ('Tools back to the bench', 'The ball vise and spare cups go back to the workshop side.'),
        ('The bag stays as the anchor', 'The roller backpack stays top-center. It&#8217;s the first thing people see.'),
    ]
    zones = [
        (B['counter'], 'Counter, hooks &amp; back stock', 'Before: boxes on the floor and the counter, and tags in three styles.',
         ['Boxes off the floor, onto the under-counter shelf, labels facing out, by brand then weight.',
          'One hook rail at eye height, grouped the same way as the ball wall.',
          'Keep a 24 in clear spot on the counter for fittings.']),
        (B['shelves'], 'Shoe shelf', 'Before: mixed box brands and loose items on the shelf edge.',
         ['Shoes by size, sizes on stickers facing out, women&#8217;s and men&#8217;s on separate rows.',
          'Insert and slug bins stay where they are. Add printed labels to each bin.',
          'Nothing hanging off the shelf edge.']),
        (B['bench'], 'Drilling &amp; workbench', 'Before: tools, cups and finished balls share one surface.',
         ['One &#8220;in progress&#8221; shelf. Customer tags face inward, so names stay private.',
          'Bits and gauges back on the pegboard after each job, with a shadow outline under each tool.',
          'Clear bench between jobs. It&#8217;s the view people get during a fitting.']),
    ]
    zone_html = ''.join(
        f'<article style="background: {BLACK}; border: 1px solid #23262B; border-radius: 14px; overflow: hidden; display: flex; flex-direction: column">'
        f'<div style="height: 250px; position: relative"><img src="{src}" alt="{t} as it is today" style="width: 100%; height: 100%; object-fit: cover; display: block">'
        f'<span style="position: absolute; left: 12px; top: 12px">{tag("BEFORE")}</span></div>'
        f'<div style="padding: 22px 24px 26px"><h3 style="margin: 0 0 6px; {GROT}; font-size: 24px">{t}</h3><p style="margin: 0 0 16px; font-size: 14px; color: {STEEL}">{b}</p>'
        f'<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px">' +
        ''.join(f'<li style="display: flex; gap: 10px; font-size: 15px; line-height: 1.45; color: #D5D8DC"><span style="color: {ACC}; font-weight: 700">&#10003;</span><span>{x}</span></li>' for x in items) +
        '</ul></div></article>' for src, t, b, items in zones)
    web = [(B['wall_hero'], 'Ball wall, price tags blanked'), (B['fit'], 'Fitting tools, cropped tight'),
           (B['drill'], 'Drill press, background calmed'), (B['workshop'], 'Workshop, color-matched')]
    web_html = ''.join(f'<figure style="margin: 0"><div style="height: 210px; border-radius: 10px; overflow: hidden"><img src="{s}" alt="{c}" style="width: 100%; height: 100%; object-fit: cover; display: block"></div>'
                       f'<figcaption style="margin-top: 10px; font-size: 14px; color: #C9CCD1">{c}</figcaption></figure>' for s, c in web)
    body = f'''<p style="margin: 0 0 8px; {MONO}; font-size: 13px; letter-spacing: 0.18em; color: {ACC}">SHOP CLEANUP &#183; SAME LAYOUT</p>
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px">
<h1 style="margin: 0; {GROT}; font-size: 52px; line-height: 1.02; letter-spacing: -0.02em; max-width: 820px">Nothing bolted down moves. It just gets quieter.</h1>
<p style="margin: 0; font-size: 16px; line-height: 1.55; color: #B5B9C0; max-width: 520px">Same slatwall, same acrylic shelves, same curved counter, same bench. Fewer things competing for a new bowler&#8217;s attention, and one clear place to start.</p>
</div>

<section style="margin-top: 40px; display: grid; grid-template-columns: 736px 736px; gap: 32px">
<div><div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px"><h2 style="margin: 0; {GROT}; font-size: 22px">The ball wall, today</h2>{tag('BEFORE')}</div>
{photo(B['wall'], 'The corner ball wall as it is today', 736, 552)}</div>
<div><div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px"><h2 style="margin: 0; {GROT}; font-size: 22px">Same wall, tidied</h2>{tag('AFTER &#183; ILLUSTRATION', True)}</div>
<div style="border-radius: 10px; overflow: hidden; width: 736px; height: 552px">{planogram()}</div></div>
</section>
<section style="margin-top: 30px; display: grid; grid-template-columns: 1fr 1fr; gap: 20px 48px">
{steps(wall_moves[:3], 18, 16)}
{steps(wall_moves[3:], 18, 16, 4)}
</section>

<h2 style="margin: 56px 0 18px; {GROT}; font-size: 30px; letter-spacing: -0.01em">Zone by zone</h2>
<section style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px">{zone_html}</section>

<div style="margin-top: 56px; display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; margin-bottom: 18px">
<h2 style="margin: 0; {GROT}; font-size: 30px; letter-spacing: -0.01em">Already done for the website</h2>
<p style="margin: 0; font-size: 15px; color: {STEEL}; max-width: 620px; text-align: right; line-height: 1.5">Shot from the same photos: cropped to the clean parts, prices blanked out, background calmed, colors matched to the brand grays.</p></div>
<section style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px">{web_html}</section>'''
    return page('Shop cleanup — same layout, less clutter', w, h, body)

open(os.path.join(OUT, 'Sign-Mockup.dc.html'), 'w').write(mockup())
open(os.path.join(OUT, 'Shop-Refresh.dc.html'), 'w').write(refresh())
print('written')
