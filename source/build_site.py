# Builds the static review site (index.html + concepts/) from the canvas boards in source/.
# usage (from the repo root): python3 -I source/build_site.py
# Output is plain HTML/CSS/JS with relative links: works on Netlify, GitHub Pages, or opened from disk.
import os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'source')
OUT = os.path.join(ROOT, 'concepts')
os.makedirs(OUT, exist_ok=True)

# canvas upload id -> photo in photos/
BLOBS = {
    '70b74d4040447ed726d3f8cd59b19bd6': 'wall-hero.jpg', 'bbfa19ba26de042b672a973b43b2ef36': 'wall-corner.jpg',
    '7f4017bf36ce45c708e885cc5815ce3d': 'drill-press.jpg', 'dbe0d84f3f306260062e8fd7aee29442': 'drill-bits.jpg',
    'cea95c98227cad04b9616ca10297c7ae': 'fit-tools.jpg', '0885bb147d9131491a66721d309c1664': 'layout.jpg',
    '8e7eaa872388ffa62b27fc58eea4024a': 'workshop.jpg', '0106638f44a598094c8b3286beaa887c': 'bench.jpg',
    'b454f28f78e65bc7436ce1501fdadb56': 'wall-straight.jpg',
}

HOMES = [  # slug, source board, letter, name, accent, logo svg, blurb
    ('home-a', 'Main.dc.html', 'A', 'Precision', '#C6F432', 'logo-1-edge-ball-mark.svg',
     'Black and volt green. Headline rises in, the shop photo wipes open, a hook line draws and a ball rolls in.'),
    ('home-b', 'Home-B.dc.html', 'B', 'Lane Lines', '#FF4438', 'logo-3-lane-arrows-mark.svg',
     'Black and red. An animated lane: arrows light up, the ball hooks into the pins, strike. Starter Set as a scoresheet.'),
    ('home-c', 'Home-C.dc.html', 'C', "Coach's Corner", '#FF8A1F', 'logo-2-pocket-deck-mark.svg',
     "Light gray and amber. “Never owned a ball? Perfect.” The warmest for brand-new bowlers, with a beginner FAQ."),
    ('home-d', 'Home-D.dc.html', 'D', 'Pro Lab', '#22D3EE', 'logo-5-pe-monogram-mark.svg',
     'Black and cyan tiles. Includes a working Starter Set builder: add extra hours with Aaron using + and −.'),
]

NOINDEX = '<meta name="robots" content="noindex, nofollow">'
DRAFT = 'Design concepts for review — not the live site'

def pill(i):
    """Small fixed bar for moving between concepts during the pitch."""
    slug, _, letter, name, acc, _, _ = HOMES[i]
    prev_ = HOMES[i - 1][0]; next_ = HOMES[(i + 1) % len(HOMES)][0]
    a = 'color:#F2F3F5;text-decoration:none;padding:8px 12px;border-radius:999px;display:inline-block'
    return (f'<nav aria-label="Concept navigation" style="position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:9999;'
            f'display:flex;align-items:center;gap:2px;padding:4px;border-radius:999px;background:rgba(12,13,15,.86);'
            f'border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(8px);font:500 13px/1 Inter,system-ui,sans-serif;'
            f'box-shadow:0 8px 30px rgba(0,0,0,.35);white-space:nowrap">'
            f'<a href="{prev_}.html" style="{a}" aria-label="Previous concept">&#8592;</a>'
            f'<a href="../index.html" style="{a}">All concepts</a>'
            f'<span style="padding:8px 12px;border-radius:999px;background:{acc};color:#0C0D0F;font-weight:700">{letter} &#183; {html.escape(name)}</span>'
            f'<a href="{next_}.html" style="{a}" aria-label="Next concept">&#8594;</a></nav>')

D_SCRIPT = '''<script>
(function () {
  var h = 0;
  var label = document.getElementById('pe-hours'), summary = document.getElementById('pe-summary');
  function render() {
    label.textContent = h === 0 ? 'None yet' : (h === 1 ? '1 hour' : h + ' hours');
    summary.textContent = h === 0 ? 'Starter Set \\u2014 6 essentials'
      : 'Starter Set + ' + h + (h === 1 ? ' extra hour' : ' extra hours') + ' with Aaron';
  }
  document.querySelectorAll('[data-act]').forEach(function (b) {
    b.addEventListener('click', function () {
      h = b.getAttribute('data-act') === 'inc' ? Math.min(10, h + 1) : Math.max(0, h - 1);
      render();
    });
  });
  render();
})();
</script>'''

def convert(i):
    slug, board, letter, name, acc, logo, _ = HOMES[i]
    s = open(os.path.join(SRC, board), encoding='utf-8').read()
    title = re.search(r'<title>(.*?)</title>', s, re.S).group(1)
    helmet = re.search(r'<helmet>(.*?)</helmet>', s, re.S).group(1).strip()
    body = re.search(r'</helmet>(.*?)</x-dc>', s, re.S).group(1).strip()
    body = body.replace('{{accent}}', acc)
    for k, v in BLOBS.items():
        body = body.replace('/_blob/' + k, '../photos/' + v)
    if slug == 'home-d':
        body = body.replace('onClick="{{dec}}"', 'data-act="dec"').replace('onClick="{{inc}}"', 'data-act="inc"')
        body = body.replace('aria-live="polite">{{hoursLabel}}', 'aria-live="polite" id="pe-hours">None yet')
        body = body.replace('line-height: 1.15">{{summary}}', 'line-height: 1.15" id="pe-summary">Starter Set — 6 essentials')
    left = re.findall(r'\{\{[^}]*\}\}|/_blob/', body)
    assert not left, (board, left[:5])
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{NOINDEX}
<title>{title} ({DRAFT})</title>
<link rel="icon" href="../logos/{logo}" type="image/svg+xml">
{helmet}
</head>
<body>
{body}
{pill(i)}
{D_SCRIPT if slug == 'home-d' else ''}
</body>
</html>
'''
    open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf-8').write(page)

# ---------------------------------------------------------------- shared shell for the hub and gallery pages
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap">')
CSS = '''<style>
:root{--bk:#0C0D0F;--ch:#16181B;--gr:#2E3238;--st:#8E949D;--lt:#E9EAEC;--wh:#F2F3F5;--acc:#C6F432}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bk);color:var(--wh);font:400 16px/1.55 Inter,system-ui,sans-serif}
a{color:inherit}a:focus-visible{outline:2px solid var(--acc);outline-offset:3px}
.wrap{max-width:1240px;margin:0 auto;padding:40px 24px 80px}
.eyebrow{font:500 12px/1 'JetBrains Mono',monospace;letter-spacing:.18em;color:var(--acc);margin:0 0 12px}
h1,h2,h3{font-family:'Space Grotesk',sans-serif;font-weight:700;letter-spacing:-.01em;margin:0}
h1{font-size:clamp(34px,5vw,56px);line-height:1.02}h2{font-size:clamp(24px,3vw,30px);margin:56px 0 18px}
.lede{color:#B5B9C0;max-width:680px;margin:14px 0 0}
.draft{display:inline-block;margin-top:18px;font:500 12px/1 'JetBrains Mono',monospace;letter-spacing:.12em;color:var(--st);border:1px solid #2A2E33;border-radius:999px;padding:8px 12px}
.grid{display:grid;gap:22px;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr))}
.grid3{display:grid;gap:22px;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))}
.card{display:flex;flex-direction:column;background:var(--ch);border:1px solid #23262B;border-radius:14px;overflow:hidden;text-decoration:none;transition:transform .2s,border-color .2s}
a.card:hover{transform:translateY(-3px);border-color:#3A3F46}
.card img{display:block;width:100%;height:auto;background:#000}
.card .body{padding:18px 20px 22px}.card p{margin:6px 0 0;color:#B5B9C0;font-size:15px}
.tag{font:500 11px/1 'JetBrains Mono',monospace;letter-spacing:.14em;padding:6px 9px;border-radius:4px;color:var(--bk)}
.row{display:flex;align-items:center;justify-content:space-between;gap:12px}
.links{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
.btn{font-weight:600;font-size:14px;text-decoration:none;padding:9px 14px;border-radius:999px;border:1px solid #3A3F46}
.btn:hover{border-color:var(--acc)}
.back{display:inline-block;margin-bottom:28px;color:var(--st);text-decoration:none;font-size:14px}
footer{margin-top:64px;color:var(--st);font-size:13px}
@media (prefers-reduced-motion:reduce){.card{transition:none}a.card:hover{transform:none}}
</style>'''

def shell(title, body, depth=0):
    up = '../' * depth
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{NOINDEX}
<title>{title}</title>
<link rel="icon" href="{up}logos/logo-1-edge-ball-mark.svg" type="image/svg+xml">
{FONTS}
{CSS}
</head>
<body><main class="wrap">
{body}
<footer>Players Edge Pro Shop &#183; inside Linn Lanes, Lebanon, Oregon &#183; {DRAFT}.</footer>
</main></body>
</html>
'''

def hub():
    homes = ''.join(
        f'<a class="card" href="concepts/{slug}.html"><img src="concepts/thumbs/{slug}.jpg" alt="Homepage {letter}, {html.escape(name)}: opening screen" width="1440" height="900" loading="lazy">'
        f'<div class="body"><div class="row"><h3>Homepage {letter} &#183; {html.escape(name)}</h3><span class="tag" style="background:{acc}">OPEN</span></div><p>{html.escape(blurb)}</p></div></a>'
        for slug, _, letter, name, acc, _, blurb in HOMES)
    more = [('concepts/logos.html', 'logos/logo-1-board@2x.png', 'Logos (5)', 'Five marks for Players Edge Pro Shop, each with light, one-colour and small-size versions.'),
            ('concepts/signage.html', 'mockups/door-window-after.jpg', 'Door &amp; window ads', 'Window cling, door poster, front-desk poster, hours card, door lettering, and the before/after photo.'),
            ('concepts/shop-cleanup.html', 'mockups/shop-cleanup-board.png', 'Shop cleanup', 'Same fixtures, same layout, less clutter: the ball wall plan and a zone-by-zone checklist.')]
    more_html = ''.join(f'<a class="card" href="{h}"><img src="{im}" alt="" loading="lazy"><div class="body"><h3>{t}</h3><p>{d}</p></div></a>' for h, im, t, d in more)
    body = f'''<p class="eyebrow">PLAYERS EDGE PRO SHOP &#183; DESIGN CONCEPTS</p>
<h1>A pro shop that welcomes brand-new bowlers.</h1>
<p class="lede">Four homepage directions built around the New Bowler Starter Set and a one-hour, one-on-one session with Aaron Heintzman. Each homepage plays a short opening animation; open one on a phone, too.</p>
<span class="draft">{DRAFT.upper()}</span>
<h2>Homepages</h2>
<section class="grid">{homes}</section>
<h2>Brand, signage &amp; shop</h2>
<section class="grid3">{more_html}</section>'''
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(shell('Players Edge Pro Shop — design concepts', body))

def gallery(slug, title, intro, items):
    cards = ''.join(
        f'<figure class="card" style="margin:0"><a href="../{im}"><img src="../{im}" alt="{html.escape(alt)}" loading="lazy"></a>'
        f'<figcaption class="body"><h3>{cap}</h3><p>{note}</p>'
        + (f'<div class="links">' + ''.join(f'<a class="btn" href="../{u}" download>{l}</a>' for l, u in links) + '</div>' if links else '')
        + '</figcaption></figure>' for im, alt, cap, note, links in items)
    body = f'''<a class="back" href="../index.html">&#8592; All concepts</a>
<p class="eyebrow">PLAYERS EDGE PRO SHOP</p><h1>{title}</h1><p class="lede">{intro}</p>
<section class="grid" style="margin-top:36px">{cards}</section>'''
    open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf-8').write(shell(f'{title} — Players Edge Pro Shop', body, 1))

for i in range(len(HOMES)):
    convert(i)
hub()
gallery('logos', 'Logos', 'Five directions. Each board shows the primary lockup on black, the light version, a one-colour knockout, small-size tests and the palette.', [
    ('logos/logo-1-board@2x.png', 'Logo 1, Edge Ball', 'Logo 1 &#183; Edge Ball', 'A ball with one edge cut off. Pairs with Homepage A and the signage.', [('Mark (SVG)', 'logos/logo-1-edge-ball-mark.svg')]),
    ('logos/logo-2-board@2x.png', 'Logo 2, Pocket Deck', 'Logo 2 &#183; Pocket Deck', 'A 10-pin triangle with a hook into the pocket. Pairs with Homepage C.', [('Mark (SVG)', 'logos/logo-2-pocket-deck-mark.svg')]),
    ('logos/logo-3-board@2x.png', 'Logo 3, Lane Arrows', 'Logo 3 &#183; Lane Arrows', "The lane's target arrows. Pairs with Homepage B.", [('Mark (SVG)', 'logos/logo-3-lane-arrows-mark.svg')]),
    ('logos/logo-4-board@2x.png', 'Logo 4, Pin Crest', 'Logo 4 &#183; Pin Crest', 'A round seal for patches, shirts and stickers. Too detailed for icon sizes.', [('Crest (SVG)', 'logos/logo-4-pin-crest.svg')]),
    ('logos/logo-5-board@2x.png', 'Logo 5, PE Monogram', 'Logo 5 &#183; PE Monogram', 'Works best as a small app or social icon. Pairs with Homepage D.', [('Mark (SVG)', 'logos/logo-5-pe-monogram-mark.svg')]),
])
gallery('signage', 'Door &amp; window ads', 'Placed into the real door photo with matched perspective, light and frame glare. The PDFs are print-ready at true size.', [
    ('mockups/door-window-after.jpg', 'The shop door and window with the new signs', 'After', 'New window cling, door poster and door lettering.', []),
    ('mockups/door-window-before.jpg', 'The shop door and window today', 'Before', 'The door and window today.', []),
    ('signage/Sign-Window@2x.png', 'Window cling design', 'Window cling &#183; approx. 20 &#215; 42 in', 'Measure the glass first. Perforated window film keeps the view out.', [('Print PDF', 'signage/Sign-Window.pdf')]),
    ('signage/Sign-Door@2x.png', 'Door poster design', 'Door poster &#183; 22 &#215; 28 in', 'Fits the black frame already on the door.', [('Print PDF', 'signage/Sign-Door.pdf')]),
    ('signage/Sign-Services@2x.png', 'Front-desk services poster design', 'Front-desk poster &#183; 11 &#215; 17 in', 'For the Linn Lanes front desk, where people book.', [('Print PDF', 'signage/Sign-Services.pdf')]),
    ('signage/Sign-Hours@2x.png', 'Hours card design', 'Hours card &#183; 8.5 &#215; 11 in', 'Prints on an office printer.', [('Print PDF', 'signage/Sign-Hours.pdf')]),
])
gallery('shop-cleanup', 'Shop cleanup', 'Nothing bolted down moves. The "after" is an illustration of the same fixtures in the same positions.', [
    ('mockups/shop-cleanup-board.png', 'Shop cleanup plan: ball wall before and after, zone checklist', 'Same layout, less clutter', 'Ball wall before/after, six moves, and a zone-by-zone checklist.', []),
])
print('built', sorted(os.listdir(OUT)))
