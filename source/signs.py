# Generates the four print signs (door, window, front desk, hours) as .dc.html artboards.
# usage: python3 -I signs.py OUTDIR
import sys, os, json

OUT = sys.argv[1]
BLACK, CHAR, GRAPH, STEEL, LIGHT, WHITE = '#0C0D0F', '#16181B', '#2E3238', '#8E949D', '#E9EAEC', '#F2F3F5'
ACC = '{{accent}}'
FONTS = ('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700'
         '&amp;family=Inter:wght@400;500;600;700&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap')

def mark(size, ball='#4A5058', holes=BLACK, acc=ACC):
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true">'
            f'<path d="M46.2 6.2A44 44 0 1 0 93.8 53.8Z" fill="{ball}"></path>'
            f'<line x1="56.8" y1="6.9" x2="93.1" y2="43.2" stroke="{acc}" stroke-width="6"></line>'
            f'<circle cx="33" cy="50" r="5" fill="{holes}"></circle><circle cx="46" cy="56" r="5" fill="{holes}"></circle>'
            f'<circle cx="40" cy="75" r="5.8" fill="{holes}"></circle></svg>')

def lockup(s=1.0, text=WHITE, sub=STEEL, ball='#4A5058', holes=BLACK):
    return (f'<div style="display: flex; align-items: center; gap: {int(18*s)}px">{mark(int(84*s), ball, holes)}'
            f'<div style="display: flex; flex-direction: column; line-height: 1">'
            f'<span style="font-family: \'Space Grotesk\', sans-serif; font-weight: 700; font-size: {int(38*s)}px; letter-spacing: 0.01em; color: {text}">PLAYERS EDGE</span>'
            f'<span style="font-family: \'JetBrains Mono\', monospace; font-weight: 500; font-size: {max(11,int(13*s))}px; letter-spacing: 0.5em; margin-top: {int(9*s)}px; color: {sub}">PRO SHOP</span>'
            f'</div></div>')

ICONS = {
 'ball': '<circle cx="24" cy="24" r="20"></circle><circle cx="18" cy="18" r="2.6"></circle><circle cx="27" cy="16" r="2.6"></circle><circle cx="22" cy="29" r="3"></circle>',
 'fit': '<path d="M8 40 L40 8"></path><path d="M14 34 l4 4 M20 28 l4 4 M26 22 l4 4 M32 16 l4 4"></path><circle cx="10" cy="10" r="5"></circle>',
 'hour': '<circle cx="24" cy="26" r="17"></circle><path d="M24 15 V26 L31 31 M19 4 h10"></path>',
 'shoe': '<path d="M5 32 C5 24 10 22 16 22 L22 14 C26 18 30 22 38 24 C43 25 44 28 44 32 Z M5 32 V37 H44 V32"></path>',
 'bag': '<rect x="6" y="16" width="36" height="26" rx="6"></rect><path d="M16 16 V10 H32 V16 M6 27 H42"></path>',
 'kit': '<path d="M18 14 H30 V42 H18 Z M20 14 V8 H28 M28 8 L36 6"></path><path d="M10 22 q6 4 0 8 q6 4 0 8"></path>',
}
def icon(k, size=40, stroke=ACC, sw=2.6):
    return f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" aria-hidden="true" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

SET = [('ball', 'Custom ball', 'Drilled for your hand'),
       ('fit', 'Custom fitting', 'Span, pitch &amp; grip'),
       ('hour', 'One-hour lesson', 'One-on-one with Aaron'),
       ('shoe', 'Bowling shoes', 'Sized for you'),
       ('bag', 'Bowling bag', 'Carries it all'),
       ('kit', 'Cleaning kit', 'Keeps it rolling true')]

MONO = "font-family: 'JetBrains Mono', monospace; font-weight: 500"
GROT = "font-family: 'Space Grotesk', sans-serif; font-weight: 700"

def page(title, w, h, body, bg):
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
a{{color:inherit}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; box-sizing: border-box; overflow: hidden; position: relative; background: {bg}; font-family: Inter, system-ui, sans-serif">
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

# ---------------------------------------------------------------- window cling 20 x 42 in
def window():
    w, h = 720, 1512
    items = ''.join(
        f'<div style="display: flex; gap: 14px; align-items: center">{icon(k, 42)}'
        f'<div style="display: flex; flex-direction: column; gap: 3px"><span style="font-weight: 700; font-size: 21px; color: {WHITE}">{t}</span>'
        f'<span style="font-size: 16px; color: {STEEL}">{d}</span></div></div>' for k, t, d in SET)
    body = f'''<div style="position: absolute; inset: 0; padding: 52px 48px 48px; display: flex; flex-direction: column; justify-content: space-between; box-sizing: border-box; color: {WHITE}">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(0.86)}<span style="{MONO}; font-size: 13px; letter-spacing: 0.18em; color: {ACC}; text-align: right; line-height: 1.6">INSIDE<br>LINN LANES</span></div>
<div>
<p style="margin: 0 0 18px; {MONO}; font-size: 20px; letter-spacing: 0.16em; color: {STEEL}">NEVER OWNED A BALL?</p>
<h1 style="margin: 0; {GROT}; line-height: 0.92; letter-spacing: -0.02em"><span style="display: block; font-size: 128px; color: {ACC}">Perfect.</span><span style="display: block; font-size: 92px; color: {WHITE}">Let&#8217;s start</span><span style="display: block; font-size: 92px; color: {WHITE}">there.</span></h1>
<p style="margin: 26px 0 0; font-size: 24px; line-height: 1.4; color: #C9CCD1; max-width: 600px">Book a one-hour, one-on-one session with <strong style="color: {WHITE}">Aaron Heintzman</strong> &#8212; lifelong bowler and IBPSIA-certified pro shop technician.</p>
</div>
<div style="border: 2px solid {ACC}; border-radius: 18px; background: {CHAR}; padding: 30px 30px 0; overflow: hidden">
<p style="margin: 0; {MONO}; font-size: 15px; letter-spacing: 0.18em; color: {ACC}">THE NEW BOWLER STARTER SET</p>
<h2 style="margin: 10px 0 24px; {GROT}; font-size: 40px; line-height: 1.05; letter-spacing: -0.01em; color: {WHITE}">Everything you need, fitted to you.</h2>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 22px 18px">{items}</div>
<div style="margin: 28px -30px 0; background: {ACC}; color: {BLACK}; padding: 18px 30px; display: flex; justify-content: space-between; align-items: center; gap: 12px"><span style="font-weight: 700; font-size: 21px">+ Add personal one-hour sessions anytime</span><span style="{MONO}; font-size: 14px; letter-spacing: 0.1em">ADD-ON</span></div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px">
<p style="margin: 0; {GROT}; font-size: 30px; color: {WHITE}">Already bowling?</p>
<p style="margin: 0; font-size: 19px; line-height: 1.5; color: #C9CCD1">Drilling &#183; plugs &amp; redrills &#183; thumb fits &amp; inserts &#183; surface work &#183; shoe soles &amp; heels</p>
</div>
<div style="border-top: 2px solid {GRAPH}; padding-top: 24px; display: flex; justify-content: space-between; align-items: flex-end; gap: 16px">
<div><p style="margin: 0 0 6px; {MONO}; font-size: 14px; letter-spacing: 0.16em; color: {STEEL}">BOOK YOUR HOUR</p><p style="margin: 0; {GROT}; font-size: 50px; letter-spacing: -0.01em; color: {WHITE}">541-451-3900</p></div>
<p style="margin: 0; font-size: 18px; line-height: 1.4; color: #C9CCD1; text-align: right">or schedule at the<br>Linn Lanes front desk</p>
</div>
</div>'''
    return page('Window cling — Players Edge Pro Shop', w, h, body, BLACK)

# ---------------------------------------------------------------- door poster 22 x 28 in
def door():
    w, h = 770, 980
    rows = [('01', 'Fit.', 'Span, pitch &amp; grip measured to your hand'),
            ('02', 'Drill.', 'Drilled right here in the shop, on our own press'),
            ('03', 'Coach.', 'One-hour, one-on-one sessions &#8212; new bowlers welcome')]
    r = ''
    for i, (n, word, d) in enumerate(rows):
        hl = i == 2
        r += (f'<div style="display: grid; grid-template-columns: 50px 1fr 236px; align-items: center; gap: 12px; border-top: 3px solid {BLACK}; height: 142px">'
              f'<span style="{MONO}; font-size: 18px; color: #4A4F57">{n}</span>'
              f'<span style="{GROT}; font-size: 104px; line-height: 1; letter-spacing: -0.03em; color: {BLACK}">'
              + (f'<span style="background: linear-gradient(transparent 58%, {ACC} 58%, {ACC} 92%, transparent 92%); padding: 0 6px; margin-left: -6px">{word}</span>' if hl else word) +
              f'</span><span style="font-size: 19px; line-height: 1.35; color: #2E3238; font-weight: 500">{d}</span></div>')
    body = f'''<div style="position: absolute; inset: 0; padding: 50px 54px 0; display: flex; flex-direction: column; box-sizing: border-box">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(0.92, BLACK, '#4A4F57', '#2E3238', LIGHT)}<span style="{MONO}; font-size: 13px; letter-spacing: 0.16em; color: #4A4F57; text-align: right; line-height: 1.7">BY APPOINTMENT<br>INSIDE LINN LANES</span></div>
<div style="margin-top: 40px; border-bottom: 3px solid {BLACK}">{r}</div>
<p style="margin: 22px 0 0; font-size: 20px; line-height: 1.45; color: {BLACK}"><strong>Aaron Heintzman</strong> &#183; lifelong bowler &#183; IBPSIA-certified pro shop technician</p>
</div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 196px; background: {BLACK}; color: {WHITE}; padding: 28px 54px; box-sizing: border-box; display: grid; grid-template-columns: 1fr 230px; gap: 24px; align-items: center">
<div><p style="margin: 0; {MONO}; font-size: 14px; letter-spacing: 0.16em; color: {ACC}">NEW TO BOWLING?</p>
<p style="margin: 8px 0 8px; {GROT}; font-size: 34px; line-height: 1.05">Ask about the New Bowler Starter Set</p>
<p style="margin: 0; font-size: 16px; line-height: 1.45; color: #C9CCD1">Ball &#183; custom fitting &#183; one-hour lesson &#183; shoes &#183; bag &#183; cleaning kit</p></div>
<div style="border-left: 2px solid {GRAPH}; padding-left: 22px"><p style="margin: 0 0 4px; font-size: 15px; color: #C9CCD1">Book your hour</p><p style="margin: 0; {GROT}; font-size: 30px; color: {ACC}">541-451-3900</p><p style="margin: 6px 0 0; font-size: 15px; line-height: 1.35; color: #C9CCD1">or schedule at the front desk</p></div>
</div>'''
    return page('Door poster — Players Edge Pro Shop', w, h, body, LIGHT)

# ---------------------------------------------------------------- front-desk services poster 11 x 17 in
def services():
    w, h = 660, 1020
    svc = [('Ball fitting &amp; drilling', 'Span, pitch and grip measured to your hand, then drilled on site.'),
           ('Plugs &amp; redrills', 'Grip changed, or it just feels off? We plug and redrill the ball you already have.'),
           ('Thumb slugs &amp; finger inserts', 'For a cleaner, more consistent release, with less squeezing.'),
           ('Surface adjustments', 'Sanding and polishing to match your ball to the lanes you bowl on.'),
           ('Ball cleaning &amp; care', 'The cleaner, towel and routine that keep your ball reacting the same way.'),
           ('Shoe soles &amp; heels', 'Swap slide pads and heels on interchangeable shoes.'),
           ('One-on-one coaching', 'A scheduled hour with Aaron. Brand-new bowlers welcome.')]
    li = ''.join(f'<li style="display: grid; grid-template-columns: 44px 1fr; gap: 10px; padding: 13px 0; border-top: 1px solid {GRAPH}">'
                 f'<span style="{MONO}; font-size: 14px; color: {ACC}; padding-top: 4px">0{i+1}</span>'
                 f'<div><p style="margin: 0; font-weight: 700; font-size: 20px; color: {WHITE}">{t}</p><p style="margin: 4px 0 0; font-size: 15px; line-height: 1.4; color: #B5B9C0">{d}</p></div></li>'
                 for i, (t, d) in enumerate(svc))
    body = f'''<div style="position: absolute; inset: 0; padding: 44px 46px 40px; display: flex; flex-direction: column; box-sizing: border-box; color: {WHITE}">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(0.78)}<span style="{MONO}; font-size: 12px; letter-spacing: 0.16em; color: {STEEL}; text-align: right; line-height: 1.7">LINN LANES<br>LEBANON, OR</span></div>
<h1 style="margin: 34px 0 8px; {GROT}; font-size: 54px; line-height: 1; letter-spacing: -0.02em">Pro shop services</h1>
<p style="margin: 0 0 18px; font-size: 17px; line-height: 1.45; color: #C9CCD1">Ask Aaron, or ask here at the front desk and we&#8217;ll set up a time.</p>
<ul style="list-style: none; margin: 0; padding: 0; border-bottom: 1px solid {GRAPH}">{li}</ul>
<p style="margin: 18px 0 0; font-size: 16px; font-style: italic; color: {STEEL}">&#8220;The right ball for your game &#8212; not the priciest one on the wall.&#8221;</p>
<div style="margin-top: auto; background: {ACC}; color: {BLACK}; border-radius: 14px; padding: 20px 22px; display: flex; justify-content: space-between; align-items: center; gap: 16px">
<div><p style="margin: 0; {MONO}; font-size: 12px; letter-spacing: 0.14em">NEW TO BOWLING?</p><p style="margin: 4px 0 0; {GROT}; font-size: 23px; line-height: 1.1">Ask about the New Bowler Starter Set</p></div>
<div style="text-align: right; flex-shrink: 0"><p style="margin: 0; font-size: 13px; font-weight: 600">Book your hour</p><p style="margin: 2px 0 0; {GROT}; font-size: 24px">541-451-3900</p></div>
</div>
</div>'''
    return page('Front-desk services poster — Players Edge Pro Shop', w, h, body, BLACK)

# ---------------------------------------------------------------- hours card 8.5 x 11 in (office-printer friendly)
def hours():
    w, h = 680, 880
    days = [('Monday', '1:00 &#8211; 3:30 pm', '4:30 &#8211; 7:00 pm'),
            ('Tuesday', None, None),
            ('Wednesday', '1:00 &#8211; 3:30 pm', '4:30 &#8211; 6:00 pm'),
            ('Thursday', '2:00 &#8211; 4:00 pm', '5:00 &#8211; 6:00 pm'),
            ('Friday', '12:00 &#8211; 3:30 pm', '4:30 &#8211; 7:00 pm'),
            ('Saturday', None, None),
            ('Sunday', 'closed', None)]
    rows = ''
    for d, a, b in days:
        if a is None:
            val = f'<span style="grid-column: 2 / 4; justify-self: start; background: {ACC}; color: {BLACK}; font-weight: 700; font-size: 17px; padding: 5px 12px; border-radius: 999px">By appointment</span>'
        elif a == 'closed':
            val = f'<span style="grid-column: 2 / 4; color: #6B7078; font-weight: 600; font-size: 20px">Closed</span>'
        else:
            val = (f'<span style="font-size: 20px; font-weight: 600; color: {BLACK}; font-variant-numeric: tabular-nums">{a}</span>'
                   f'<span style="font-size: 20px; font-weight: 600; color: {BLACK}; font-variant-numeric: tabular-nums">{b}</span>')
        rows += (f'<div style="display: grid; grid-template-columns: 170px 1fr 1fr; align-items: center; gap: 10px; height: 58px; border-top: 1px solid #D5D7DB">'
                 f'<span style="font-size: 20px; font-weight: 700; color: {BLACK}">{d}</span>{val}</div>')
    body = f'''<div style="position: absolute; left: 0; top: 0; bottom: 0; width: 14px; background: {ACC}"></div>
<div style="position: absolute; inset: 0; padding: 48px 52px 44px 66px; display: flex; flex-direction: column; box-sizing: border-box">
<div style="display: flex; justify-content: space-between; align-items: center">{lockup(0.7, BLACK, '#4A4F57', '#2E3238', '#FFFFFF')}<span style="{MONO}; font-size: 12px; letter-spacing: 0.16em; color: #4A4F57; text-align: right; line-height: 1.7">INSIDE<br>LINN LANES</span></div>
<h1 style="margin: 38px 0 18px; {GROT}; font-size: 60px; line-height: 1; letter-spacing: -0.02em; color: {BLACK}">Shop hours</h1>
<div style="border-bottom: 1px solid #D5D7DB">{rows}</div>
<p style="margin: 14px 0 0; font-size: 15px; color: #4A4F57">The shop closes briefly mid-afternoon on open days.</p>
<div style="margin-top: auto; background: {BLACK}; color: {WHITE}; border-radius: 14px; padding: 20px 24px; display: flex; justify-content: space-between; align-items: center; gap: 18px">
<div><p style="margin: 0; font-size: 15px; color: #C9CCD1">Need a time that works for you?</p><p style="margin: 4px 0 0; {GROT}; font-size: 30px">541-451-3900</p><p style="margin: 4px 0 0; font-size: 14px; color: #C9CCD1">or schedule at the front desk</p></div>
<p style="margin: 0; font-size: 14px; line-height: 1.45; color: #C9CCD1; text-align: right; max-width: 210px">For all your bowling supplies and needs.</p>
</div>
<p style="margin: 14px 0 0; font-size: 12.5px; color: #6B7078">We accept Visa, Mastercard, Discover, American Express, Diners Club and JCB.</p>
</div>'''
    return page('Hours card — Players Edge Pro Shop', w, h, body, '#FFFFFF')

for name, fn in (('Sign-Window', window), ('Sign-Door', door), ('Sign-Services', services), ('Sign-Hours', hours)):
    open(os.path.join(OUT, f'{name}.dc.html'), 'w').write(fn())
print('written')
