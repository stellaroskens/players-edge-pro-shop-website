# Generates the 5 logo artboards (.dc.html) + standalone SVG lockups for the client kit.
import os, sys
OUT = sys.argv[1]          # canvas project dir
KIT = sys.argv[2]          # /home/user/players-edge/logos
os.makedirs(KIT, exist_ok=True)
BLACK, CHAR, GRAY, LIGHT = '#0C0D0F', '#2E3238', '#8E949D', '#E9EAEC'

# ---------- marks: each returns inner SVG markup for a given palette ----------
def m_edge(fg, acc, hole, vb=False):
    return (f'<path d="M46.2 6.2A44 44 0 1 0 93.8 53.8Z" fill="{fg}"/>'
            f'<line x1="56.8" y1="6.9" x2="93.1" y2="43.2" stroke="{acc}" stroke-width="6"/>'
            f'<circle cx="33" cy="50" r="5" fill="{hole}"/><circle cx="46" cy="56" r="5" fill="{hole}"/><circle cx="40" cy="75" r="5.8" fill="{hole}"/>')
def m_deck(fg, acc, hole=None):
    pins = [(20,22),(40,22),(60,22),(80,22),(30,40),(50,40),(70,40),(40,58),(60,58),(50,76)]
    s = ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{fg}"/>' for x,y in pins)
    return s + f'<path d="M94 99 C 97 84, 80 72, 58 68" fill="none" stroke="{acc}" stroke-width="7" stroke-linecap="round"/>'
def m_arrows(fg, acc, hole=None):
    xs = [6,18,30,42,54,66,78]; tops = [24,18,12,4,12,18,24]
    out = ''
    for x,t in zip(xs,tops):
        h = 20 if x==42 else 18
        out += f'<polygon points="{x},{t} {x-5},{t+h} {x+5},{t+h}" fill="{acc if x==42 else fg}"/>'
    return out
PIN = ('M0 -48C8 -48 10 -40 9 -32C8 -26 5 -22 5 -18C5 -12 16 -2 16 14C16 30 10 40 8 48L-8 48'
       'C-10 40 -16 30 -16 14C-16 -2 -5 -12 -5 -18C-5 -22 -8 -26 -9 -32C-10 -40 -8 -48 0 -48Z')
def m_crest(fg, acc, hole, ring_text='#F2F3F5', inner='#2E3238', uid='a', pin=None, ball=None, holes=None):
    pin = pin or ring_text; ball = ball or fg; holes = holes or inner
    return (f'<circle cx="100" cy="100" r="97" fill="{fg}"/><circle cx="100" cy="100" r="66" fill="{inner}"/>'
            f'<circle cx="100" cy="100" r="66" fill="none" stroke="{acc}" stroke-width="2.5"/>'
            f'<path id="t{uid}" d="M22 100 A78 78 0 0 1 178 100" fill="none"/><path id="b{uid}" d="M12 100 A88 88 0 0 0 188 100" fill="none"/>'
            f'<text font-family="Barlow Condensed" font-weight="800" font-size="19" letter-spacing="2.4" fill="{ring_text}" text-anchor="middle"><textPath href="#t{uid}" startOffset="50%">PLAYERS EDGE PRO SHOP</textPath></text>'
            f'<text font-family="Barlow Condensed" font-weight="600" font-size="14" letter-spacing="4" fill="{ring_text}" text-anchor="middle"><textPath href="#b{uid}" startOffset="50%">LEBANON · OREGON</textPath></text>'
            f'<circle cx="17" cy="100" r="3.2" fill="{acc}"/><circle cx="183" cy="100" r="3.2" fill="{acc}"/>'
            f'<circle cx="120" cy="128" r="25" fill="{ball}"/><circle cx="112" cy="121" r="3.4" fill="{holes}"/><circle cx="124" cy="117" r="3.4" fill="{holes}"/><circle cx="119" cy="135" r="4" fill="{holes}"/>'
            f'<g transform="translate(92 100) scale(1.05)"><path d="{PIN}" fill="{pin}"/><rect x="-5.4" y="-23" width="10.8" height="2.8" fill="{acc}"/><rect x="-5.2" y="-17.4" width="10.4" height="2.8" fill="{acc}"/></g>')
def m_pe(fg, acc, txt):
    return (f'<polygon points="18,4 116,4 102,76 4,76" fill="{fg}"/><polygon points="106,4 116,4 102,76 92,76" fill="{acc}"/>'
            f'<text x="50" y="58" text-anchor="middle" font-family="Unbounded" font-weight="700" font-size="44" fill="{txt}" transform="skewX(-12) translate(12 0)">PE</text>')

def svg(vb, inner, w, h, label=None):
    a = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg viewBox="{vb}" width="{w}" height="{h}" {a}>{inner}</svg>'

SUB = lambda c: '#4A4F57' if c == BLACK else GRAY

L = {
 1: dict(name='Edge Ball', acc='#C6F432', fonts='family=Space+Grotesk:wght@700&family=JetBrains+Mono:wght@500&family=Inter:wght@400;600',
         vb='0 0 100 100', mark=lambda fg,acc,bg: m_edge(fg,acc,bg),
         word=lambda c,s: f'<div style="display: flex; flex-direction: column; line-height: 1"><span style="font-family: \'Space Grotesk\', sans-serif; font-weight: 700; font-size: {int(46*s)}px; letter-spacing: 0.01em; color: {c}">PLAYERS EDGE</span><span style="font-family: \'JetBrains Mono\', monospace; font-weight: 500; font-size: {max(10,int(15*s))}px; letter-spacing: 0.5em; margin-top: {int(10*s)}px; color: {SUB(c)}">PRO SHOP</span></div>',
         layout='row'),
 2: dict(name='Pocket Deck', acc='#FF8A1F', fonts='family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Inter:wght@400;600',
         vb='0 0 100 100', mark=lambda fg,acc,bg: m_deck(fg,acc),
         word=lambda c,s: f'<div style="display: flex; flex-direction: column; line-height: 0.9"><span style="font-family: \'Bricolage Grotesque\', sans-serif; font-weight: 800; font-size: {int(52*s)}px; letter-spacing: -0.03em; color: {c}">Players</span><span style="font-family: \'Bricolage Grotesque\', sans-serif; font-weight: 800; font-size: {int(52*s)}px; letter-spacing: -0.03em; color: {c}">Edge</span><span style="font-family: Inter, sans-serif; font-weight: 600; font-size: {max(9,int(13*s))}px; letter-spacing: 0.26em; margin-top: {int(12*s)}px; color: {SUB(c)}">PRO SHOP · LEBANON, OR</span></div>',
         layout='row'),
 3: dict(name='Lane Arrows', acc='#FF4438', fonts='family=Barlow+Condensed:ital,wght@0,600;1,800&family=Inter:wght@400;600',
         vb='0 0 84 46', mark=lambda fg,acc,bg: m_arrows(fg,acc),
         word=lambda c,s: f'<div style="display: flex; flex-direction: column; align-items: center; line-height: 0.9"><span style="font-family: \'Barlow Condensed\', sans-serif; font-style: italic; font-weight: 800; font-size: {int(78*s)}px; color: {c}">PLAYERS EDGE</span><span style="display: flex; align-items: center; gap: {int(14*s)}px; margin-top: {int(8*s)}px; font-family: \'Barlow Condensed\', sans-serif; font-weight: 600; font-size: {max(11,int(20*s))}px; letter-spacing: 0.5em; color: {SUB(c)}"><span style="width: {int(60*s)}px; height: 2px; background: {SUB(c)}"></span>PRO SHOP<span style="width: {int(60*s)}px; height: 2px; background: {SUB(c)}"></span></span></div>',
         layout='col'),
 4: dict(name='Pin Crest', acc='#E5383B', fonts='family=Barlow+Condensed:wght@600;800&family=Inter:wght@400;600',
         vb='0 0 200 200', mark=None, word=None, layout='crest'),
 5: dict(name='PE Hook Monogram', acc='#22D3EE', fonts='family=Unbounded:wght@500;700&family=Inter:wght@400;600',
         vb='0 0 120 80', mark=lambda fg,acc,bg: m_pe(fg,acc,'#F2F3F5' if fg!='#0C0D0F' or bg==BLACK else '#F2F3F5'),
         word=lambda c,s: f'<div style="display: flex; flex-direction: column; line-height: 1"><span style="font-family: Unbounded, sans-serif; font-weight: 700; font-size: {int(36*s)}px; letter-spacing: 0.01em; color: {c}">PLAYERS EDGE</span><span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: {max(10,int(14*s))}px; letter-spacing: 0.42em; margin-top: {int(10*s)}px; color: {SUB(c)}">PRO SHOP</span></div>',
         layout='row'),
}

def mark_svg(n, fg, acc, bg, w, h, uid):
    d = L[n]
    if n == 4:
        inner = m_crest(fg, acc, bg, ring_text=('#F2F3F5' if fg != LIGHT else BLACK), inner=(CHAR if fg==BLACK or fg=='#16181B' else ('#C9CCD1' if fg==LIGHT else fg)), uid=uid)
        if fg == 'mono':
            pass
    else:
        inner = d['mark'](fg, acc, bg)
    return svg(d['vb'], inner, w, h)

def board(n):
    d = L[n]; acc = d['acc']
    # primary lockup on black
    if d['layout'] == 'row':
        mk = mark_svg(n, '#4A5058' if n==1 else ('#C9CCD1' if n==2 else '#262A2F'), acc, BLACK, 132 if n!=5 else 168, 132 if n!=5 else 112, f'p{n}')
        primary = f'<div style="display: flex; align-items: center; gap: 26px">{mk}{d["word"]("#F2F3F5", 1)}</div>'
        light = f'<div style="display: flex; align-items: center; gap: 14px">{mark_svg(n, CHAR if n!=5 else BLACK, acc if n!=1 else "#6E8F00", LIGHT, 60 if n!=5 else 78, 60 if n!=5 else 52, f"l{n}")}{d["word"](BLACK, 0.52)}</div>'
    elif d['layout'] == 'col':
        mk = mark_svg(n, '#6B7078', acc, BLACK, 190, 104, f'p{n}')
        primary = f'<div style="display: flex; flex-direction: column; align-items: center; gap: 18px">{mk}{d["word"]("#F2F3F5", 1)}</div>'
        light = f'<div style="display: flex; flex-direction: column; align-items: center; gap: 8px">{mark_svg(n, "#4A4F57", acc, LIGHT, 92, 50, f"l{n}")}{d["word"](BLACK, 0.5)}</div>'
    else:
        primary = mark_svg(4, '#16181B', acc, BLACK, 400, 400, 'p4')
        light = f'<div style="display: flex; align-items: center; gap: 16px">{mark_svg(4, BLACK, acc, LIGHT, 150, 150, "l4")}<div style="display: flex; flex-direction: column; line-height: 0.95"><span style="font-family: \'Barlow Condensed\', sans-serif; font-weight: 800; font-size: 34px; color: {BLACK}">PLAYERS EDGE</span><span style="font-family: \'Barlow Condensed\', sans-serif; font-weight: 600; font-size: 15px; letter-spacing: 0.3em; color: #4A4F57">PRO SHOP</span></div></div>'
    # one-colour knockout on accent
    if n == 4:
        knock = svg(L[4]['vb'], m_crest(BLACK, BLACK, acc, ring_text=acc, inner=acc, uid='k4', pin=BLACK, ball=BLACK, holes=acc).replace(f'stroke="{BLACK}" stroke-width="2.5"', f'stroke="{acc}" stroke-width="2.5"'), 150, 150)
    elif n == 5:
        knock = svg(L[5]['vb'], m_pe(BLACK, BLACK, acc), 150, 100)
    elif n == 2:
        knock = svg(L[2]['vb'], m_deck(BLACK, BLACK), 130, 130)
    elif n == 3:
        knock = svg(L[3]['vb'], m_arrows(BLACK, BLACK), 190, 104)
    else:
        knock = svg(L[1]['vb'], m_edge(BLACK, BLACK, acc), 130, 130)
    sizes = ''.join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 8px">{mark_svg(n, "#4A5058" if n in (1,) else ("#C9CCD1" if n==2 else ("#6B7078" if n==3 else "#262A2F")), acc, BLACK, s, s if n not in (3,5) else int(s*(46/84 if n==3 else 80/120)), f"s{n}{s}")}<span style="font-size: 12px; color: {GRAY}">{s}px</span></div>' for s in (64,32,16))
    chips = ''.join(f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="width: 64px; height: 40px; border-radius: 6px; background: {c}; border: 1px solid #3A3F46"></span><span style="font-family: Inter, sans-serif; font-size: 12px; color: #C9CCD1">{lbl}<br>{c}</span></div>' for c,lbl in ((BLACK,'Black'),(CHAR,'Graphite'),(GRAY,'Steel'),(acc,'Accent')))
    fonts = d['fonts'].replace('&','&amp;')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Logo {n} — {d["name"]}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&amp;display=swap">
<style>
body{{margin:0}}
a{{color:#666}}a:hover{{color:#333}}
</style>
</helmet>
<div style="width: 1000px; height: 700px; display: grid; grid-template-columns: 620px 380px; font-family: Inter, system-ui, sans-serif; background: {BLACK}">
<div style="background: {BLACK}; padding: 44px 48px; display: flex; flex-direction: column; justify-content: space-between; box-sizing: border-box">
<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 12px"><h1 style="margin: 0; font-size: 15px; font-weight: 600; letter-spacing: 0.16em; color: #C9CCD1">LOGO {n} · {d["name"].upper()}</h1><span style="font-size: 13px; color: {GRAY}">Primary lockup</span></div>
<div style="display: flex; justify-content: center; align-items: center; flex: 1">{primary}</div>
<span style="font-size: 13px; color: {GRAY}">Players Edge Pro Shop · Aaron Heintzman · Linn Lanes, Lebanon OR</span>
</div>
<div style="display: grid; grid-template-rows: 260px 190px 250px">
<div style="background: {LIGHT}; display: flex; align-items: center; justify-content: center; padding: 24px; box-sizing: border-box">{light}</div>
<div style="background: {acc}; display: flex; align-items: center; justify-content: center; position: relative">{knock}<span style="position: absolute; left: 16px; bottom: 12px; font-size: 12px; font-weight: 600; color: {BLACK}">One-colour</span></div>
<div style="background: #16181B; padding: 22px 24px; display: flex; flex-direction: column; justify-content: space-between; box-sizing: border-box">
<div style="display: flex; align-items: flex-end; gap: 26px">{sizes}</div>
<div style="display: flex; gap: 14px">{chips}</div>
</div>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1000,"height":700}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

import re
for n in range(1,6):
    html = re.sub(r'<(path|circle|line|polygon|rect)([^<>]*?)/>', r'<\1\2></\1>', board(n))
    open(os.path.join(OUT, f'Logo-{n}.dc.html'),'w').write(html)

# ---------- standalone SVG files (marks) for the kit ----------
def write(name, vb, inner, w, h, fonts=''):
    style = f'<defs><style>@import url("https://fonts.googleapis.com/css2?{fonts}&amp;display=swap");</style></defs>' if fonts else ''
    open(os.path.join(KIT, name),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{style}{inner}</svg>\n')
write('logo-1-edge-ball-mark.svg','0 0 100 100', m_edge('#3A3F46','#C6F432',BLACK), 512,512)
write('logo-2-pocket-deck-mark.svg','0 0 100 100', m_deck('#2E3238','#FF8A1F'), 512,512)
write('logo-3-lane-arrows-mark.svg','0 0 84 46', m_arrows('#6B7078','#FF4438'), 840,460)
write('logo-4-pin-crest.svg','0 0 200 200', m_crest('#16181B','#E5383B',BLACK,uid='x'), 800,800, L[4]['fonts'].replace('&','&amp;'))
write('logo-5-pe-monogram-mark.svg','0 0 120 80', m_pe('#1E2125','#22D3EE','#F2F3F5'), 600,400, L[5]['fonts'].replace('&','&amp;'))
print('written')
