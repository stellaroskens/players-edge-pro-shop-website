# Writes the Classic door & window signs as HTML (cream, black and ball red, Barlow, Logo 6), one file per piece:
#   Sign-Window.html   window cling, 20 x 42 in      Sign-Door.html   door poster, 22 x 28 in
#   Sign-Services.html front-desk poster, 11 x 17 in Sign-Hours.html  hours card, 8.5 x 11 in (office-printer friendly)
#   door-vinyl.html    cut-vinyl door lettering, two colours (cream and red), the ball's holes cut out
# Shop facts (phone, hours, payment cards) and the line icons are read from source/site/build.py, so the signs always
# match the website. Then render them: node source/render_signs.js  (PNG previews + true-size PDFs into signage/).
# usage (from the repo root): python3 -I source/signs_classic.py
import ast, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'source', 'signs-classic')
os.makedirs(OUT, exist_ok=True)

# ---- facts from the site builder (read, not imported: importing it would rebuild the site)
tree = ast.parse(open(os.path.join(ROOT, 'source', 'site', 'build.py'), encoding='utf-8').read())
F = {}
for node in tree.body:
    if isinstance(node, ast.Assign):
        for tgt in node.targets:
            names = [tgt.id] if isinstance(tgt, ast.Name) else [e.id for e in getattr(tgt, 'elts', []) if isinstance(e, ast.Name)]
            if set(names) & {'PHONE', 'HOURS', 'PAYMENTS', 'I48'}:
                val = ast.literal_eval(node.value)
                F.update(zip(names, val) if len(names) > 1 else [(names[0], val)])
PHONE, HOURS, PAYMENTS, I48 = F['PHONE'], F['HOURS'], F['PAYMENTS'], F['I48']
LOGO = json.load(open(os.path.join(ROOT, 'source', 'site', 'script-logo.json'), encoding='utf-8'))
RED, CREAM, INK = '#C8102E', '#F3EBDD', '#141414'

def lockup(light=False, width=400, uid='lg', cls='logo'):
    """Logo 6 as inline outlines: no font needed in the PDFs."""
    ink = CREAM if light else INK
    rules = ''.join(f'<rect x="{x}" y="{y - t / 2}" width="{w}" height="{t}" rx="{t / 2}" fill="{RED}"/>' for x, y, w, t in LOGO['rules'])
    ball = LOGO['ball_svg'].replace('pe-', uid + '-').replace('stroke="#141414"', f'stroke="{"#0B0B0C" if light else INK}"')
    vb = LOGO['viewBox'].split()
    h = round(width * float(vb[3]) / float(vb[2]), 1)
    return (f'<svg class="{cls}" viewBox="{LOGO["viewBox"]}" width="{width}" height="{h}" role="img" aria-label="Players Edge Pro Shop">'
            f'<path d="{LOGO["swoosh"]}" fill="{RED}"/>{ball}'
            f'<path d="{LOGO["script"]}" fill="{ink}" stroke="{ink}" stroke-width="{LOGO["heft"]}" stroke-linejoin="round"/>'
            f'<path d="{LOGO["proshop"]}" transform="translate({LOGO["proshop_dx"]} {LOGO["proshop_base"]})" fill="{ink}"/>{rules}</svg>')

def icon(k, size=34):
    return (f'<svg class="ico" viewBox="0 0 48 48" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I48[k]}</svg>')

SWOOSH = ('<svg class="swoosh" viewBox="0 0 300 44" preserveAspectRatio="none" aria-hidden="true">'
          '<path d="M2 30 C 76 38, 196 24, 298 2 C 226 34, 104 54, 2 30Z"/></svg>')
BALL = '<img class="ball" src="../../assets/img/classic-ball-1400.webp" alt="" width="1400" height="1400">'

CSS = '''<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,400;0,500;0,600;0,700;0,800;1,700;1,800&display=swap">
<style>
:root{--cream:#F4EDE1;--cream-2:#EADFCC;--paper:#FBF7F0;--ink:#151413;--ink-2:#574E45;--red:#C8102E;--red-text:#A30E24;--red-lt:#FF6B73;--dark:#121110;--dark-2:#1C1A18;--cream-ink:#F3EBDD;--cream-ink-2:#CBC2B4}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:Barlow,system-ui,sans-serif;color:var(--ink);background:#fff}
p,h1,h2,h3,ul,ol{margin:0;padding:0}ul,ol{list-style:none}
.sheet{position:relative;overflow:hidden;display:flex;flex-direction:column}
.dark{background:var(--dark);color:var(--cream-ink)}
.cream{background:var(--cream)}
.disp{font-weight:800;font-style:italic;letter-spacing:-.015em;line-height:.9}
.kick{font-weight:700;letter-spacing:.22em;text-transform:uppercase;display:flex;align-items:center;gap:12px}
.kick i{display:block;width:30px;height:4px;border-radius:2px;background:var(--red);flex:none}
.hl{position:relative;display:inline-block}
.swoosh{position:absolute;left:-6%;bottom:-.2em;width:118%;height:.34em;overflow:visible;fill:var(--red)}
.phone{font-weight:800;font-style:italic;letter-spacing:-.01em;line-height:1}
.ico{color:var(--red);flex:none}
/* the sign frame: black border with a red ring inside, as on the shop sign and the website's Starter Set card */
.framed{background:var(--paper);color:var(--ink);border:6px solid var(--ink);border-radius:14px;box-shadow:inset 0 0 0 3px var(--paper),inset 0 0 0 5px var(--red)}
</style>'''

def doc(title, size, body, extra_css=''):
    w, h = size
    return (f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>{title} — Players Edge Pro Shop</title>\n{CSS}\n'
            f'<style>.sheet{{width:{w}px;height:{h}px}}{extra_css}</style></head>\n<body>{body}</body></html>\n')

STARTER = [('ball', 'Custom ball', 'Drilled for your hand'), ('fit', 'Custom fitting', 'Span, pitch &amp; grip'),
           ('hour', 'One-hour lesson', 'One-on-one with Aaron'), ('shoes', 'Bowling shoes', 'Sized for you'),
           ('bag', 'Bowling bag', 'Carries it all'), ('kit', 'Cleaning kit', 'Keeps it rolling true')]

# ------------------------------------------------------------------ window cling: 720 x 1512 px = 20 x 42 in (36 px per inch)
window = doc('Window cling', (720, 1512), f'''
<div class="sheet dark win" data-print="20x42">
  <header class="top">{lockup(True, 540, 'w')}<p class="where kick"><i></i>Inside Linn Lanes &#183; Lebanon<i></i></p></header>
  <section class="hero">
    <p class="kick eyebrow"><i></i>Never owned a ball? Perfect.</p>
    <h1 class="disp">Find your<br><span class="hl">fit.{SWOOSH}</span></h1>
    {BALL}
    <p class="lede">Book a one-hour, one-on-one session with <b>Aaron Heintzman</b>, a lifelong bowler and IBPSIA-certified pro shop technician.</p>
  </section>
  <section class="framed starter">
    <p class="kick sk"><i></i>The New Bowler Starter Set</p>
    <h2 class="disp">Everything you need, fitted to you.</h2>
    <ul class="items">{''.join(f'<li>{icon(k)}<span><b>{t}</b><small>{d}</small></span></li>' for k, t, d in STARTER)}</ul>
    <p class="addon"><span>+ Add personal one-hour sessions anytime</span><b>ADD-ON</b></p>
  </section>
  <p class="already"><b>Already bowling?</b> Drilling &#183; plugs &amp; redrills &#183; thumb slugs &amp; inserts &#183; surface work &#183; shoe soles &amp; heels</p>
  <footer class="book"><p class="kick"><i></i>Book your hour</p><p class="phone">{PHONE}</p><p class="or">or schedule at the Linn Lanes front desk</p></footer>
</div>''', '''
.win{padding:50px 52px 46px}
.win .top{display:flex;flex-direction:column;align-items:center;gap:20px}
.win .where{font-size:15px;color:var(--cream-ink-2);letter-spacing:.3em}
.win .hero{position:relative;margin-top:46px}
.win .eyebrow{font-size:17px;color:var(--red-lt)}
.win h1{font-size:126px;margin-top:20px;color:#fff;position:relative;z-index:1}
.win .ball{position:absolute;right:-74px;top:150px;width:300px;height:300px;filter:drop-shadow(0 24px 30px rgba(0,0,0,.6))}
.win .lede{font-size:24px;line-height:1.38;color:var(--cream-ink-2);margin-top:44px;max-width:372px}
.win .lede b{color:#fff;font-weight:700}
.win .starter{margin-top:38px;padding:30px 32px 26px}
.win .sk{font-size:15px;color:var(--red-text)}
.win .starter h2{font-size:44px;margin-top:12px;line-height:.98}
.win .items{display:grid;grid-template-columns:1fr 1fr;gap:18px 20px;margin-top:24px}
.win .items li{display:flex;align-items:center;gap:12px}
.win .items b{display:block;font-size:20px;font-weight:700}
.win .items small{display:block;font-size:16px;color:var(--ink-2);margin-top:1px}
.win .addon{display:flex;justify-content:space-between;align-items:center;margin-top:22px;padding:13px 16px;border-radius:9px;background:var(--red);color:#fff;font-size:19px;font-weight:700}
.win .addon b{font-size:13px;letter-spacing:.2em;border:1.5px solid rgba(255,255,255,.7);border-radius:5px;padding:4px 7px}
.win .already{font-size:19px;line-height:1.45;color:var(--cream-ink-2);margin-top:30px}
.win .already b{color:#fff}
.win .book{margin-top:auto;border-top:2px solid rgba(243,235,221,.16);padding-top:24px}
.win .book .kick{font-size:15px;color:var(--red-lt)}
.win .book .phone{font-size:84px;margin-top:10px;color:#fff}
.win .book .or{font-size:20px;color:var(--cream-ink-2);margin-top:8px}''')

# ------------------------------------------------------------------ door poster: 770 x 980 px = 22 x 28 in (35 px per inch)
WORDS = [('01', 'Fit.', 'Span, pitch &amp; grip measured to your hand'), ('02', 'Drill.', 'Drilled right here in the shop, on our own press'),
         ('03', 'Coach.', 'One-hour, one-on-one sessions. New bowlers welcome')]
door = doc('Door poster', (770, 980), f'''
<div class="sheet cream door" data-print="22x28">
  <header class="top">{lockup(False, 330, 'd')}<p class="meta">By appointment<br>Inside Linn Lanes</p></header>
  <ol class="fdc">{''.join(f'<li><span class="n">{n}</span><b class="disp">{("<span class=hl>" + w + SWOOSH + "</span>") if n == "03" else w}</b><span class="d">{d}</span></li>' for n, w, d in WORDS)}</ol>
  <p class="who"><b>Aaron Heintzman</b> &#183; lifelong bowler &#183; IBPSIA-certified pro shop technician</p>
  <footer class="band"><div><p class="kick"><i></i>New to bowling?</p><p class="big disp">Ask about the New Bowler Starter Set</p>
    <p class="small">Ball &#183; custom fitting &#183; one-hour lesson &#183; shoes &#183; bag &#183; cleaning kit</p></div>
    <div class="call"><p class="lbl">Book your hour</p><p class="phone">{PHONE}</p><p class="small">or schedule at the front desk</p></div></footer>
</div>''', '''
.door{padding:46px 50px 0;box-shadow:inset 0 0 0 14px var(--cream),inset 0 0 0 17px var(--red)}
.door .top{display:flex;justify-content:space-between;align-items:center;margin-top:6px}
.door .meta{text-align:right;font-weight:700;font-size:15px;letter-spacing:.2em;text-transform:uppercase;line-height:1.6;color:var(--ink-2)}
.door .fdc{margin-top:34px;border-top:3px solid var(--ink)}
.door .fdc li{display:grid;grid-template-columns:52px 1fr 220px;align-items:center;gap:14px;padding:16px 0 14px;border-bottom:2px solid rgba(21,20,19,.22)}
.door .n{font-weight:800;font-size:19px;color:var(--red-text);letter-spacing:.06em}
.door .fdc b{font-size:118px;line-height:.95;padding-bottom:6px}
.door .fdc .d{font-size:20px;line-height:1.3;color:var(--ink-2)}
.door .who{font-size:19px;margin-top:18px;color:var(--ink-2)}
.door .who b{color:var(--ink)}
.door .band{margin:auto -50px 0;background:var(--dark);color:var(--cream-ink);padding:26px 50px 30px;display:flex;justify-content:space-between;gap:26px;align-items:flex-end}
.door .band .kick{font-size:14px;color:var(--red-lt)}
.door .band .big{font-size:36px;margin-top:10px;max-width:400px;line-height:1}
.door .band .small{font-size:15px;color:var(--cream-ink-2);margin-top:10px;text-wrap:balance}
.door .call{text-align:right;flex:none}
.door .call .lbl{font-weight:700;font-size:16px}
.door .call .phone{font-size:44px;color:#fff;margin-top:4px}''')

# ------------------------------------------------------------------ front-desk services poster: 660 x 1020 px = 11 x 17 in (60 px per inch)
SERVICES = [('Ball fitting &amp; drilling', 'Span, pitch and grip measured to your hand, then drilled on site.'),
            ('Plugs &amp; redrills', 'Grip changed, or it just feels off? We plug and redrill the ball you already have.'),
            ('Thumb slugs &amp; finger inserts', 'For a cleaner, more consistent release, with less squeezing.'),
            ('Surface adjustments', 'Sanding and polishing to match your ball to the lanes you bowl on.'),
            ('Ball cleaning &amp; care', 'The cleaner, towel and routine that keep your ball reacting the same way.'),
            ('Shoe soles &amp; heels', 'Swap slide pads and heels on interchangeable shoes.'),
            ('One-on-one coaching', 'A scheduled hour with Aaron. Brand-new bowlers welcome.')]
services = doc('Front-desk services poster', (660, 1020), f'''
<div class="sheet cream svc" data-print="11x17">
  <header class="head dark">{lockup(True, 300, 's')}<p class="meta">Linn Lanes<br>Lebanon, OR</p></header>
  <div class="bodyx">
    <h1 class="disp">Pro shop <span class="hl">services{SWOOSH}</span></h1>
    <p class="sub">Ask Aaron, or ask here at the front desk and we&#8217;ll set up a time.</p>
    <ol class="list">{''.join(f'<li><span class="n">{i:02d}</span><span><b>{t}</b><small>{d}</small></span></li>' for i, (t, d) in enumerate(SERVICES, 1))}</ol>
    <p class="quote">&#8220;The right ball for your game, not the priciest one on the wall.&#8221;</p>
  </div>
  <footer class="band"><div><p class="kick">New to bowling?</p><p class="big">Ask about the New Bowler Starter Set</p></div>
    <div class="call"><p class="lbl">Book your hour</p><p class="phone">{PHONE}</p></div></footer>
</div>''', '''
.svc .head{display:flex;justify-content:space-between;align-items:center;padding:30px 40px 28px;box-shadow:inset 0 -4px 0 var(--red)}
.svc .meta{text-align:right;font-weight:700;font-size:13px;letter-spacing:.22em;text-transform:uppercase;line-height:1.6;color:var(--cream-ink-2)}
.svc .bodyx{padding:34px 40px 0}
.svc h1{font-size:64px}
.svc .sub{font-size:18px;color:var(--ink-2);margin-top:18px}
.svc .list{margin-top:22px;border-top:2px solid var(--ink)}
.svc .list li{display:grid;grid-template-columns:44px 1fr;gap:10px;padding:12px 0 11px;border-bottom:1.5px solid rgba(21,20,19,.18)}
.svc .n{font-weight:800;font-style:italic;font-size:20px;color:var(--red-text);padding-top:1px}
.svc .list b{display:block;font-size:21px;font-weight:700}
.svc .list small{display:block;font-size:15.5px;line-height:1.35;color:var(--ink-2);margin-top:2px}
.svc .quote{font-style:italic;font-weight:600;font-size:18px;margin-top:18px;color:var(--ink)}
.svc .band{margin-top:auto;background:var(--red);color:#fff;padding:22px 40px 24px;display:flex;justify-content:space-between;align-items:flex-end;gap:20px}
.svc .band .kick{font-size:13px;letter-spacing:.22em}
.svc .band .big{font-weight:800;font-style:italic;font-size:26px;line-height:1.05;margin-top:6px;max-width:300px}
.svc .call{text-align:right}
.svc .call .lbl{font-weight:700;font-size:15px}
.svc .call .phone{font-size:38px;margin-top:2px}''')

# ------------------------------------------------------------------ hours card: 680 x 880 px = 8.5 x 11 in (80 px per inch); white paper, little ink
def hours_rows():
    out = []
    for _, day, v in HOURS:
        if v == 'appt':
            cells = '<td colspan="2"><span class="chip">By appointment</span></td>'
        elif v is None:
            cells = '<td colspan="2" class="closed">Closed</td>'
        else:
            cells = ''.join(f'<td>{x}</td>' for x in v)
        out.append(f'<tr><th>{day}</th>{cells}</tr>')
    return ''.join(out)
hours = doc('Hours card', (680, 880), f'''
<div class="sheet hrs" data-print="8.5x11">
  <header class="top">{lockup(False, 300, 'h')}<p class="meta">Inside<br>Linn Lanes</p></header>
  <h1 class="disp">Shop <span class="hl">hours{SWOOSH}</span></h1>
  <table>{hours_rows()}</table>
  <p class="note">The shop closes briefly mid-afternoon on open days.</p>
  <div class="box"><div><p class="q">Need a time that works for you?</p><p class="phone">{PHONE}</p><p class="small">or schedule at the front desk</p></div>
    <p class="supplies">For all your bowling supplies and needs.</p></div>
  <p class="pay">We accept {PAYMENTS}.</p>
</div>''', '''
.hrs{background:#fff;padding:46px 52px 40px}
.hrs .top{display:flex;justify-content:space-between;align-items:center}
.hrs .meta{text-align:right;font-weight:700;font-size:13px;letter-spacing:.22em;text-transform:uppercase;line-height:1.6;color:var(--ink-2)}
.hrs h1{font-size:76px;margin-top:40px}
.hrs table{width:100%;border-collapse:collapse;margin-top:34px;font-size:21px}
.hrs th{text-align:left;font-weight:700;padding:11px 0;width:34%}
.hrs td{padding:11px 0;font-variant-numeric:tabular-nums}
.hrs tr{border-bottom:1.5px solid rgba(21,20,19,.14)}
.hrs .chip{display:inline-block;font-weight:700;font-size:16px;color:var(--red-text);border:2px solid var(--red);border-radius:999px;padding:3px 12px}
.hrs .closed{color:var(--ink-2)}
.hrs .note{font-size:16px;color:var(--ink-2);margin-top:16px}
.hrs .box{margin-top:auto;background:var(--ink);color:#fff;border-radius:12px;padding:22px 26px;display:flex;justify-content:space-between;align-items:center;gap:20px}
.hrs .box .q{font-size:17px;font-weight:600}
.hrs .box .phone{font-size:40px;margin-top:6px}
.hrs .box .small{font-size:14px;color:#CBC2B4;margin-top:6px}
.hrs .supplies{font-size:16px;text-align:right;max-width:170px;color:#E6DED2}
.hrs .pay{font-size:13px;color:var(--ink-2);margin-top:16px}''')

# ------------------------------------------------------------------ door lettering: two-colour cut vinyl. Flat colours only:
# the ball is a red disc with its finger holes cut out, so the door shows through them.
vb = LOGO['viewBox']
disc = None
for line in open(os.path.join(ROOT, 'logos', 'logo-6-script-ball-1c.svg'), encoding='utf-8').read().split('<path '):
    if 'fill-rule="evenodd"' in line:
        disc = line.split('d="', 1)[1].split('"', 1)[0]
assert disc, 'run source/brand/script_logo.py first'
rules = ''.join(f'<rect x="{x}" y="{y - t / 2}" width="{w}" height="{t}" rx="{t / 2}"/>' for x, y, w, t in LOGO['rules'])
vinyl = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Door lettering (cut vinyl) — Players Edge Pro Shop</title>
<style>html,body{{margin:0;background:transparent}}#v{{display:inline-block;padding:8px}}#v svg{{display:block}}</style></head>
<body><div id="v" data-print="21x5.3"><svg viewBox="{vb}" width="880" height="{round(880 * 1503 / 5973, 1)}" role="img" aria-label="Players Edge Pro Shop">
<g fill="#C8102E"><path d="{LOGO['swoosh']}"/><path d="{disc}" fill-rule="evenodd"/>{rules}</g>
<g fill="#F3EBDD"><path d="{LOGO['script']}" stroke="#F3EBDD" stroke-width="{LOGO['heft']}" stroke-linejoin="round"/>
<path d="{LOGO['proshop']}" transform="translate({LOGO['proshop_dx']} {LOGO['proshop_base']})"/></g></svg></div></body></html>
'''

for name, html_ in [('Sign-Window', window), ('Sign-Door', door), ('Sign-Services', services), ('Sign-Hours', hours), ('door-vinyl', vinyl)]:
    open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8').write(html_)
print('wrote', sorted(os.listdir(OUT)))
