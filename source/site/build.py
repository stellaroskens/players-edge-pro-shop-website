# Builds the full design directions as static, multi-page sites:
#   precision/  Direction 1: Precision (dark, volt)        pairs with Logo 1, Edge Ball
#   coach/      Direction 2: Coach's Corner (light, amber) pairs with Logo 2, Pocket Deck
#   classic/    Direction 3: Classic (cream, black, red)   pairs with Logo 6, Script Ball (from the client's chosen brand board)
#   badge/      Direction 4: Classic Badge                 Classic's pages, layout, copy and colours with Logo 7, Frame Badge
#               (base='classic': it reuses Classic's home page and classic/theme.css, plus a few logo rules in BADGE_CSS)
#               opening_only=True: just the opening screen (header + hero) is built, to compare logos before building more.
#               Set it to False to build all eight pages (they were built in full at commit 2e3f465).
# Only the directions in PUBLISH are built. The client is shown Classic and Classic Badge; the other two stay defined here
# and come back by adding them to PUBLISH (their last built pages are in git at commit 0578a52).
# usage (from the repo root): python3 -I source/site/make_images.py && python3 -I source/site/build.py
# Plain HTML + CSS + one small JS file. Works on Netlify (form included), GitHub Pages, or from disk.
import os, json, html, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SIZES = json.load(open(os.path.join(ROOT, 'assets', 'img', 'sizes.json')))
SITE_URL = ''   # set to e.g. 'https://players-edge-concepts.netlify.app' to make social-preview images absolute

# ------------------------------------------------------------------ shop facts (confirm with Aaron before launch)
PHONE, TEL = '541-451-3900', 'tel:+15414513900'
GMAPS = 'https://www.google.com/maps/search/?api=1&query=Linn+Lanes+Bowling+Center%2C+2250+S+Main+Rd%2C+Lebanon%2C+OR+97355'
AMAPS = 'https://maps.apple.com/?q=Linn+Lanes+Bowling+Center&address=2250+S+Main+Rd,+Lebanon,+OR+97355'
HOURS = [(1, 'Monday', ['1:00 – 3:30 pm', '4:30 – 7:00 pm']), (2, 'Tuesday', 'appt'),
         (3, 'Wednesday', ['1:00 – 3:30 pm', '4:30 – 6:00 pm']), (4, 'Thursday', ['2:00 – 4:00 pm', '5:00 – 6:00 pm']),
         (5, 'Friday', ['12:00 – 3:30 pm', '4:30 – 7:00 pm']), (6, 'Saturday', 'appt'), (0, 'Sunday', None)]
HOURS_LD = [('Monday', '13:00', '15:30'), ('Monday', '16:30', '19:00'), ('Wednesday', '13:00', '15:30'), ('Wednesday', '16:30', '18:00'),
            ('Thursday', '14:00', '16:00'), ('Thursday', '17:00', '18:00'), ('Friday', '12:00', '15:30'), ('Friday', '16:30', '19:00')]
PAYMENTS = 'Visa, Mastercard, Discover, American Express, Diners Club and JCB'

THEMES = {
    'precision': dict(
        dir='precision', name='Precision', num=1, accent='#C6F432', theme_color='#0C0D0F', scheme='dark',
        fonts='https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap',
        cta='Book a fitting', form='booking-precision', icon='../logos/logo-1-edge-ball-mark.svg'),
    'coach': dict(
        dir='coach', name='Coach’s Corner', num=2, accent='#FF8A1F', theme_color='#F4F4F5', scheme='light',
        fonts='https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Inter:wght@400;500;600;700&display=swap',
        cta='Book my first hour', form='booking-coach', icon='../logos/logo-2-pocket-deck-mark.svg'),
    'classic': dict(
        dir='classic', name='Classic', num=3, accent='#C8102E', theme_color='#F4EDE1', scheme='light',
        fonts='https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,400;0,500;0,600;0,700;0,800;1,700;1,800&display=swap',
        cta='Book a fitting', form='booking-classic', icon='../logos/logo-6-ball-mark.svg'),
    'badge': dict(
        dir='badge', base='classic', name='Classic Badge', num=4, accent='#C8102E', theme_color='#F4EDE1', scheme='light',
        fonts='https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,400;0,500;0,600;0,700;0,800;1,700;1,800&display=swap',
        cta='Book a fitting', form='booking-badge', icon='../logos/logo-7-badge-mark.svg', opening_only=True),
}
PUBLISH = ['classic', 'badge']   # directions to build, in concept-bar order; e.g. ['classic', 'badge', 'precision', 'coach'] for all
BADGE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'badge-logo.json')))   # Logo 7 outlines, from source/brand/badge_logo.py
BADGE_CSS = '''
/* ---- Direction 4: Classic Badge. Everything above is classic/theme.css, copied by build.py; only the logo differs. ---- */
.lockup-badge { display: block; width: 236px; height: auto; overflow: visible; }
.header-inner { min-height: 96px; }
.footer-brand .lockup-badge { width: 300px; }
a:not([href]) { cursor: default; }   /* opening-page preview: the links to pages not built yet do nothing */
@media (max-width: 680px) {
  .lockup-badge { width: 178px; }
  .header-inner { min-height: 80px; }
}
'''
SCRIPT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script-logo.json')))   # Logo 6 outlines, from source/brand/script_logo.py
NAV = [('starter-set.html', 'Starter Set'), ('lessons.html', 'Lessons'), ('services.html', 'Services'),
       ('gear-guide.html', 'Gear guide'), ('about.html', 'Meet Aaron'), ('visit.html', 'Visit & book')]

# ------------------------------------------------------------------ marks and icons
def edge_mark(size, ball='#4A5058', holes='#0C0D0F', acc='#C6F432', cls=''):
    return (f'<svg class="{cls}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'<path d="M46.2 6.2A44 44 0 1 0 93.8 53.8Z" fill="{ball}"/><line x1="56.8" y1="6.9" x2="93.1" y2="43.2" stroke="{acc}" stroke-width="6"/>'
            f'<circle cx="33" cy="50" r="5" fill="{holes}"/><circle cx="46" cy="56" r="5" fill="{holes}"/><circle cx="40" cy="75" r="5.8" fill="{holes}"/></svg>')

def deck_mark(size, pin='#2E3238', acc='#FF8A1F', cls=''):
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{pin}"/>' for x, y in
                   ((20, 22), (40, 22), (60, 22), (80, 22), (30, 40), (50, 40), (70, 40), (40, 58), (60, 58), (50, 76)))
    return (f'<svg class="{cls}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">{dots}'
            f'<path class="deck-hook" d="M94 99 C 97 84, 80 72, 58 68" fill="none" stroke="{acc}" stroke-width="7" stroke-linecap="round"/></svg>')

def script_lockup(light=False, uid='hd', cls='lockup-script'):
    """Logo 6: red ball, "Players Edge" script, red swoosh and PRO SHOP, as inline outlines (no font download)."""
    ink = '#F3EBDD' if light else '#141414'
    rules = ''.join(f'<rect x="{x}" y="{y - t / 2}" width="{w}" height="{t}" rx="{t / 2}" fill="#C8102E"/>' for x, y, w, t in SCRIPT['rules'])
    ball = SCRIPT['ball_svg'].replace('pe-', uid + '-').replace('stroke="#141414"', f'stroke="{"#0B0B0C" if light else "#141414"}"')
    return (f'<svg class="{cls}" viewBox="{SCRIPT["viewBox"]}" aria-hidden="true" focusable="false">'
            f'<path class="lk-swoosh" d="{SCRIPT["swoosh"]}" fill="#C8102E"/>{ball}'
            f'<path d="{SCRIPT["script"]}" fill="{ink}" stroke="{ink}" stroke-width="{SCRIPT["heft"]}" stroke-linejoin="round"/>'
            f'<path d="{SCRIPT["proshop"]}" transform="translate({SCRIPT["proshop_dx"]} {SCRIPT["proshop_base"]})" fill="{ink}"/>{rules}</svg>')

def badge_lockup(light=False):
    """Logo 7: the frame badge. The header gets the compact version; the footer (light, on dark) gets the full badge."""
    v = BADGE['full'] if light else BADGE['compact']
    return (f'<svg class="lockup-badge" viewBox="{v["viewBox"]}" aria-hidden="true" focusable="false">{v["light" if light else "dark"]}</svg>')

def lockup(t, light=False):
    if t['dir'] == 'badge':
        return f'<span class="lockup">{badge_lockup(light)}<span class="sr-only">Players Edge Pro Shop</span></span>'
    if t['dir'] == 'classic':
        return f'<span class="lockup">{script_lockup(light, "ft" if light else "hd")}<span class="sr-only">Players Edge Pro Shop</span></span>'
    if t['dir'] == 'precision':
        return (f'<span class="lockup">{edge_mark(34)}<span class="lockup-text"><span class="lockup-name">PLAYERS EDGE</span>'
                f'<span class="lockup-sub">PRO SHOP</span></span></span>')
    pin = '#E9EAEC' if light else '#2E3238'
    return (f'<span class="lockup">{deck_mark(38, pin)}<span class="lockup-text"><span class="lockup-name">Players Edge</span>'
            f'<span class="lockup-sub">PRO SHOP · LINN LANES</span></span></span>')

I48 = {
    'ball': '<circle cx="24" cy="24" r="20"/><circle cx="18" cy="18" r="2.6"/><circle cx="27" cy="16" r="2.6"/><circle cx="22" cy="29" r="3"/>',
    'fit': '<path d="M8 40 L40 8"/><path d="M14 34 l4 4 M20 28 l4 4 M26 22 l4 4 M32 16 l4 4"/><circle cx="10" cy="10" r="5"/>',
    'hour': '<circle cx="24" cy="26" r="17"/><path d="M24 15 V26 L31 31 M19 4 h10"/>',
    'shoes': '<path d="M5 32 C5 24 10 22 16 22 L22 14 C26 18 30 22 38 24 C43 25 44 28 44 32 Z M5 32 V37 H44 V32"/>',
    'bag': '<rect x="6" y="16" width="36" height="26" rx="6"/><path d="M16 16 V10 H32 V16 M6 27 H42"/>',
    'kit': '<path d="M18 14 H30 V42 H18 Z M20 14 V8 H28 M28 8 L36 6"/><path d="M10 22 q6 4 0 8 q6 4 0 8"/>',
    'plus': '<circle cx="24" cy="24" r="19"/><path d="M24 15 V33 M15 24 H33"/>',
    'drill': '<path d="M16 6 H32 V18 H16 Z M20 18 V28 M28 18 V28 M24 28 V44"/><path d="M20 28 H28"/>',
    'plug': '<circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="7"/><path d="M24 6 V14 M24 34 V42"/>',
    'insert': '<rect x="16" y="6" width="16" height="36" rx="8"/><path d="M16 18 H32 M16 30 H32"/>',
    'surface': '<circle cx="24" cy="24" r="18"/><path d="M10 30 C18 22 30 22 38 30 M12 20 C20 14 28 14 36 20"/>',
    'clean': '<path d="M14 40 H34 V20 H14 Z M18 20 V12 H30 V20"/><path d="M38 10 l3 -3 M40 16 h4 M36 6 v-3"/>',
    'heel': '<path d="M8 30 H40 C42 30 43 32 43 34 V38 H8 Z"/><path d="M8 30 C8 22 14 18 22 18 H30"/><path d="M14 38 V42 M34 38 V42"/>',
    'coach': '<circle cx="18" cy="14" r="6"/><path d="M8 40 C8 30 12 24 18 24 C24 24 28 30 28 40"/><path d="M32 18 L42 8 M36 8 H42 V14"/>',
    'target': '<circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="10"/><circle cx="24" cy="24" r="3"/>',
    'repeat': '<path d="M10 20 C10 13 15 9 22 9 H36 M30 3 L36 9 L30 15"/><path d="M38 28 C38 35 33 39 26 39 H12 M18 45 L12 39 L18 33"/>',
    'star': '<path d="M24 6 L29 18 L42 19 L32 28 L35 41 L24 34 L13 41 L16 28 L6 19 L19 18 Z"/>',
}
def icon(k, size=40, cls='ico'):
    return (f'<svg class="{cls}" viewBox="0 0 48 48" width="{size}" height="{size}" aria-hidden="true" focusable="false" fill="none" '
            f'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{I48[k]}</svg>')

ARROW = ('<svg class="arrow" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
CHECK = ('<svg class="check" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
         'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')

def pic(name, alt, sizes='(min-width: 1100px) 50vw, 100vw', cls='', eager=False):
    w, h = SIZES[name]
    lz = 'eager" fetchpriority="high' if eager else 'lazy'
    return (f'<picture class="{cls}"><source type="image/webp" srcset="../assets/img/{name}-800.webp 800w, ../assets/img/{name}-1600.webp 1600w" sizes="{sizes}">'
            f'<img src="../photos/{name}.jpg" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="{lz}" decoding="async"></picture>')

def words(text, start=0, cls=''):
    """Split a headline into masked words so it rises in word by word and still wraps naturally."""
    out = []
    for i, w in enumerate(text.split()):
        out.append(f'<span class="mask"><span class="{cls}" style="--w:{start + i}">{w}</span></span>')
    return ' '.join(out)

def btn(href, label, kind='primary', arrow=True, extra=''):
    return f'<a class="btn btn-{kind}" href="{href}"{extra}><span>{label}</span>{ARROW if arrow else ""}</a>'

def status_pill(cls=''):
    return f'<p class="status {cls}"><span class="dot" aria-hidden="true"></span><span data-open-status>See today’s hours</span></p>'

# ------------------------------------------------------------------ shared content
SET = [
    ('ball', 'Custom ball', 'Picked for your hand and your game, then drilled to fit. No more borrowing a house ball that pinches.'),
    ('fit', 'Custom fitting', 'Span, pitch and grip measured with the same gauges used for league and tournament bowlers.'),
    ('hour', 'One-hour lesson', 'One-on-one with Aaron: stance, approach, release, and how to pick up spares.'),
    ('shoes', 'Bowling shoes', 'Your own pair, sized for you, so your slide feels the same every time.'),
    ('bag', 'Bowling bag', 'Carries your ball, shoes and kit to the lanes and back.'),
    ('kit', 'Ball cleaning kit', 'Cleaner and a microfiber towel, plus how to use them so your ball keeps reacting the same way.'),
]
SET_LONG = {
    'ball': 'You’ll look at a few options together, starting with how you bowl today, not with the most expensive ball on the wall. Aaron explains the choice in plain English, then lays out and drills the ball to your measurements.',
    'fit': 'Your hand is measured for span (thumb to fingers), pitch (the angle of each hole) and grip. A ball that fits lets you hold it without squeezing, which is where consistency starts.',
    'hour': 'A full hour, just you and Aaron, on the lanes. You’ll work on a repeatable stance and approach, a relaxed release, aiming at the arrows instead of the pins, and a simple system for spares.',
    'shoes': 'Your own shoes slide the same way every week. Aaron helps with sizing and explains when interchangeable soles and heels are worth it.',
    'bag': 'A bag sized for one ball and your shoes, with room for the cleaning kit. Easy to carry in from the parking lot.',
    'kit': 'A cleaner and microfiber towel, plus a quick routine: wipe after every game, clean after every session. It keeps the ball reacting the way it did on day one.',
}
SERVICES = [
    ('drill', 'Ball fitting &amp; drilling', 'Span, pitch and grip measured to your hand, then laid out and drilled on the shop’s own press.', 'New balls, and anyone whose ball never felt quite right.', 'drilling'),
    ('plug', 'Plugs &amp; redrills', 'Grip changed, or it just feels off? The ball you already have gets plugged and redrilled to fit again.', 'Hand changes, new grip styles, hand-me-down balls.', 'repair'),
    ('insert', 'Thumb slugs &amp; finger inserts', 'Inserts and thumb slugs for a cleaner, more consistent release, with less squeezing.', 'Bowlers who fight a sticky thumb or sore fingers.', 'repair'),
    ('surface', 'Surface adjustments', 'Sanding and polishing to match your ball’s reaction to the lanes you bowl on.', 'League bowlers fine-tuning hook and length.', 'other'),
    ('clean', 'Ball cleaning &amp; care', 'The right cleaner, towel and routine, plus a check-up when the reaction starts to fade.', 'Every bowler, every season.', 'other'),
    ('heel', 'Shoe soles &amp; heels', 'Swap slide pads and heels on interchangeable shoes to get the slide you want.', 'Bowlers who stick or slide too far.', 'other'),
    ('coach', 'One-on-one coaching', 'A scheduled hour with Aaron, built around where your game is today.', 'Brand-new bowlers through league regulars.', 'hour'),
]
PATHS = [
    ('Never bowled, or only a couple of times', 'Start with the New Bowler Starter Set: a ball fitted to you, your first hour of coaching, and everything else you need.', 'starter-set.html', 'The Starter Set'),
    ('You bowl for fun now and then', 'Book a one-on-one hour. Small changes to your stance and release make the biggest difference early on.', 'lessons.html', 'One-on-one hours'),
    ('You bowl in a league', 'Drilling, plugs, inserts and surface work, done in-house by an IBPSIA-trained technician.', 'services.html', 'Pro shop services'),
]
FIRST_HOUR = [
    ('00:00', 'Welcome', 'Talk about how often you bowl and what you want out of it.'),
    ('00:10', 'Measure', 'Span, pitch and grip, measured with proper fitting gauges.'),
    ('00:20', 'Choose', 'Look at a few balls together. Aaron explains why one suits you.'),
    ('00:30', 'Lay out', 'Your measurements are marked on the ball, ready for drilling.'),
    ('00:40', 'Bowl', 'Stance, approach and release, one-on-one on the lanes.'),
    ('00:55', 'Plan', 'What to practice, and when another hour would help.'),
]
FAQ = [
    ('I’ve never bowled. Is this really for me?', 'Yes. The Starter Set and the one-on-one hours were designed with brand-new bowlers in mind. Nobody expects you to know the terms, and there are no silly questions.'),
    ('How much does it cost?', 'It depends on the ball and what you already have. Aaron walks you through the pricing at the fitting, before anything is drilled.'),
    ('I already have shoes. Do I have to buy the whole set?', 'Tell Aaron what you already own and the set can be adjusted. The builder on the Starter Set page lets you mark your shoes or bag as “already have.”'),
    ('What should I bring?', 'Comfortable clothes you can move in. If you already have a ball or shoes, bring them; they help with the fitting.'),
    ('Can I just get a ball drilled, without a lesson?', 'Of course. Fitting and drilling is available on its own, and so are plugs, redrills and inserts for a ball you already own.'),
    ('How do I book?', f'Call <a href="{TEL}">{PHONE}</a>, schedule at the Linn Lanes front desk, or send a request online and Aaron will get back to you to set a time.'),
]
BRANDS = ['Storm', 'Roto Grip', '900 Global', 'Columbia 300', 'Motiv', 'Brunswick', 'Dexter', '3G', 'VISE']

def faq_html(items):
    return '<div class="faq">' + ''.join(
        f'<details class="faq-item" data-reveal><summary><span>{q}</span><span class="faq-icon" aria-hidden="true"></span></summary><div class="faq-body"><p>{a}</p></div></details>'
        for q, a in items) + '</div>'

def hours_html(compact=False):
    rows = ''
    for n, day, t in HOURS:
        if t == 'appt':
            val = '<span class="appt">By appointment</span>'
        elif t is None:
            val = '<span class="closed">Closed</span>'
        else:
            val = '<span>' + '</span><span>'.join(t) + '</span>'
        rows += (f'<div class="hours-row" data-day="{n}" role="row"><span class="hours-day" role="rowheader">{day}<span class="today-tag" hidden>Today</span></span>'
                 f'<span class="hours-time" role="cell">{val}</span></div>')
    return f'<div class="hours{" hours-compact" if compact else ""}" role="table" aria-label="Shop hours">{rows}</div>'

def address_html():
    return ('<address class="addr">Players Edge Pro Shop<br>Inside Linn Lanes Bowling Center<br>2250 S Main Rd<br>Lebanon, OR 97355</address>')

def booking_form(t):
    need = [('starter', 'New Bowler Starter Set'), ('hour', 'A one-on-one hour'), ('drilling', 'Ball fitting or drilling'),
            ('repair', 'Plug, redrill or inserts'), ('other', 'Something else')]
    exp = [('never', 'Never, or just once or twice'), ('fun', 'For fun now and then'), ('league', 'I bowl in a league')]
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    chips = lambda name, opts, typ='radio': ''.join(
        f'<label class="chip"><input type="{typ}" name="{name}" value="{v}"><span>{l}</span></label>' for v, l in opts)
    return f'''<form class="form" name="{t['form']}" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="bot-field" data-booking>
<input type="hidden" name="form-name" value="{t['form']}">
<p class="hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<fieldset class="field"><legend>What can Aaron help with?</legend><div class="chips">{chips('need', need)}</div></fieldset>
<div class="field-row">
<div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
</div>
<div class="field"><label for="f-email">Email <span class="opt">(optional)</span></label><input id="f-email" name="email" type="email" autocomplete="email"></div>
<fieldset class="field"><legend>How much have you bowled?</legend><div class="chips">{chips('experience', exp)}</div></fieldset>
<fieldset class="field"><legend>Days that usually work <span class="opt">(pick any)</span></legend><div class="chips chips-days">{chips('days', [(d, d) for d in days], 'checkbox')}</div></fieldset>
<div class="field"><label for="f-msg">Anything else Aaron should know?</label><textarea id="f-msg" name="message" rows="4"></textarea></div>
<div class="form-foot"><button class="btn btn-primary" type="submit"><span>Send request</span>{ARROW}</button>
<p class="form-note">Aaron will get back to you to set a time. In a hurry? Call <a href="{TEL}">{PHONE}</a>.</p></div>
</form>'''

def builder(t):
    items = ''.join(
        f'<li class="b-item" data-item="{k}" data-name="{n}"><span class="b-ico">{icon(k, 30)}</span><span class="b-name">{n}</span><span class="b-own">Already have</span><span class="b-check">{CHECK}</span></li>'
        for k, n, _ in SET)
    return f'''<div class="builder" data-builder>
<div class="b-list"><p class="b-label">Your set</p><ul>{items}</ul></div>
<div class="b-controls">
<fieldset class="b-have"><legend class="b-label">Already have some of it?</legend>
<label class="toggle"><input type="checkbox" data-have="shoes"><span>I have my own shoes</span></label>
<label class="toggle"><input type="checkbox" data-have="bag"><span>I have a bowling bag</span></label></fieldset>
<div class="b-hours"><p class="b-label" id="b-hours-label">Extra one-on-one hours with Aaron</p>
<div class="stepper" role="group" aria-labelledby="b-hours-label">
<button type="button" data-act="dec" aria-label="Remove one hour">−</button><output data-hours aria-live="polite">None yet</output><button type="button" data-act="inc" aria-label="Add one hour">+</button></div></div>
<p class="b-summary" data-summary aria-live="polite">Starter Set, 6 items</p>
<a class="btn btn-primary" data-request data-base="visit.html" href="visit.html?need=starter#book"><span>Request this set</span>{ARROW}</a>
<p class="b-note">No payment online. Pricing is walked through at the fitting, before anything is drilled.</p>
</div></div>'''

def portrait(caption='Aaron Heintzman, Players Edge Pro Shop'):
    return (f'<figure class="portrait"><div class="portrait-frame">{pic("workshop", "", "(min-width: 1100px) 40vw, 100vw", "portrait-bg")}'
            f'<div class="portrait-ph"><span class="ph-badge">PHOTO SHOOT</span><strong>Portrait of Aaron</strong><span>Taken at the shop before launch</span></div></div>'
            f'<figcaption>{caption}</figcaption></figure>')

def ld_json():
    data = {
        '@context': 'https://schema.org', '@type': 'SportingGoodsStore', 'name': 'Players Edge Pro Shop',
        'description': 'Bowling pro shop inside Linn Lanes in Lebanon, Oregon: ball fitting and drilling, one-on-one coaching, and a New Bowler Starter Set.',
        'telephone': '+1-541-451-3900', 'paymentAccepted': PAYMENTS.replace(' and ', ', '),
        'address': {'@type': 'PostalAddress', 'streetAddress': '2250 S Main Rd', 'addressLocality': 'Lebanon', 'addressRegion': 'OR', 'postalCode': '97355', 'addressCountry': 'US'},
        'containedInPlace': {'@type': 'BowlingAlley', 'name': 'Linn Lanes Bowling Center'},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': d, 'opens': o, 'closes': c} for d, o, c in HOURS_LD],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'

# ------------------------------------------------------------------ page shell
def concept_bar(t, fname, others):
    """The black bar on top of every page: which design this is, and links to compare it with the others."""
    if t.get('opening_only'):
        label = f"#{t['num']} {t['name']} · opening page only, to compare the logo"
        links = ''.join(f'<a href="../{o["dir"]}/index.html">Compare with #{o["num"]} {o["name"]}</a>' for o in others if not o.get('opening_only'))
    elif others:
        label = f"#{t['num']} {t['name']}"
        links = '<span class="concept-see">Compare</span>' + ''.join(
            f'<a href="../{o["dir"]}/{"index.html" if o.get("opening_only") else fname}">#{o["num"]} {o["name"]}'
            f'{" (opening page)" if o.get("opening_only") and fname != "index.html" else ""}</a>' for o in others)
    else:
        label, links = 'For review, not the live site yet', ''
    return (f'<aside class="concept-bar" aria-label="Design concept notice"><div class="wrap concept-inner"><p><strong>Design concept</strong> · {label}</p>'
            f'<p class="concept-links">{links}<a href="../index.html">{"Review home" if others else "Logo, signs and more"}</a></p></div></aside>')

def opening_only(doc):
    """Trim a built home page to its opening screen: links to pages that are not built yet go inert, and the footer goes."""
    doc = re.sub(r' href="(?:starter-set|lessons|services|gear-guide|about|visit|thanks)\.html[^"]*"', '', doc)
    return re.sub(r'<footer class="site-footer">.*?</footer>\n', '', doc, flags=re.S)

def page(t, fname, title, desc, main, ld=False):
    others = [THEMES[k] for k in PUBLISH if k != t['dir']]
    full_title = title if fname == 'index.html' else f'{title} · Players Edge Pro Shop'
    og_img = (SITE_URL + f'/assets/og/{t["dir"]}.jpg') if SITE_URL else f'../assets/og/{t["dir"]}.jpg'
    nav = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{l.replace("&", "&amp;")}</a></li>' for h, l in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{t['theme_color']}">
<meta name="color-scheme" content="{t['scheme']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Players Edge Pro Shop">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{t['icon']}" type="image/svg+xml">
<link rel="apple-touch-icon" href="../assets/icons/{t['dir']}-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{t['fonts']}">
<link rel="stylesheet" href="../assets/css/base.css">
<link rel="stylesheet" href="theme.css">
<script>document.documentElement.classList.add('js')</script>
{ld_json() if ld else ''}
</head>
<body class="theme-{t['dir']} page-{fname[:-5]}">
<a class="skip" href="#main">Skip to content</a>
{concept_bar(t, fname, others)}
<header class="site-header">
<div class="wrap header-inner">
<a class="brand" href="index.html">{lockup(t)}<span class="sr-only">, home</span></a>
<nav class="nav" aria-label="Main"><ul>{nav}</ul></nav>
<div class="header-actions">
<a class="btn btn-primary btn-sm header-cta" href="visit.html#book"><span>{t['cta']}</span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-panel" aria-label="Open menu"><span></span><span></span></button>
</div>
</div>
<div class="nav-panel" id="nav-panel" hidden>
<nav class="wrap" aria-label="Menu"><ul><li><a href="index.html"{" aria-current=\"page\"" if fname == "index.html" else ""}>Home</a></li>{nav}</ul>
<div class="panel-foot"><a class="btn btn-primary" href="visit.html#book"><span>{t['cta']}</span>{ARROW}</a><a class="panel-call" href="{TEL}">Call {PHONE}</a>{status_pill()}</div></nav>
</div>
</header>
<main id="main">
{main}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="footer-top">
<div class="footer-brand"><a class="brand" href="index.html">{lockup(t, light=True)}<span class="sr-only">, home</span></a>
<p>A bowling pro shop inside Linn Lanes, run by lifelong bowler Aaron Heintzman. Fitting, drilling and one-on-one coaching for every level, starting with your very first game.</p></div>
<div class="footer-col"><h2>Visit</h2>{address_html()}<a href="{GMAPS}" rel="noopener">Get directions</a></div>
<div class="footer-col"><h2>Book</h2><a class="footer-phone" href="{TEL}">{PHONE}</a><p>or schedule at the Linn Lanes front desk</p><a href="visit.html#book">Request a time online</a></div>
<div class="footer-col"><h2>Explore</h2><ul>{''.join(f'<li><a href="{h}">{l.replace("&", "&amp;")}</a></li>' for h, l in NAV)}</ul></div>
</div>
<div class="footer-bottom"><p>© <span data-year>2026</span> Players Edge Pro Shop · IBPSIA Pro Shop Technical Training certified · Storm VIP Shop member, 2025</p>
<p>We accept {PAYMENTS}.</p></div>
</div>
</footer>
<script src="../assets/js/site.js" defer></script>
</body>
</html>
'''

def cta_band(t, title, text, primary=None, secondary=None):
    primary = primary or (t['cta'], 'visit.html#book')
    secondary = secondary or (f'Call {PHONE}', TEL)
    return f'''<section class="cta-band" data-reveal><div class="wrap cta-inner">
<div><h2 class="h2">{title}</h2><p class="lede">{text}</p></div>
<div class="actions">{btn(primary[1], primary[0])}{btn(secondary[1], secondary[0], 'ghost', False)}</div>
</div></section>'''

def page_hero(eyebrow, title, lede, media='', extra=''):
    return f'''<section class="page-hero"><div class="wrap page-hero-grid{" has-media" if media else ""}">
<div class="page-hero-copy"><p class="eyebrow rise">{eyebrow}</p><h1 class="display display-page rise" style="--d:.08s">{title}</h1>
<p class="lede rise" style="--d:.18s">{lede}</p>{extra}</div>
{f'<div class="page-hero-media wipe">{media}</div>' if media else ''}
</div></section>'''

def head(idx, eyebrow, title, text='', t=None):
    num = f'<span class="idx">{idx}</span>' if idx else ''
    return f'''<div class="section-head{'' if text else ' solo'}" data-reveal><div><p class="eyebrow">{num}{eyebrow}</p><h2 class="h2">{title}</h2></div>{f'<p class="section-text">{text}</p>' if text else ''}</div>'''

# ------------------------------------------------------------------ shared section builders (styled per theme in CSS)
def set_grid(long=False):
    cells = ''
    for i, (k, n, d) in enumerate(SET):
        body = SET_LONG[k] if long else d
        cells += (f'<li class="set-item" data-reveal style="--i:{i}"><span class="set-ico">{icon(k, 40)}</span>'
                  f'<span class="set-tag">{"ABCDEF"[i]}</span><h3 class="h3">{n}</h3><p>{body}</p></li>')
    cells += (f'<li class="set-item set-addon" data-reveal style="--i:6"><span class="set-ico">{icon("plus", 40)}</span><span class="set-tag">+</span>'
              f'<h3 class="h3">Add-on: personal one-hour sessions</h3><p>Add as many one-on-one hours with Aaron as you like, now or later.</p></li>')
    return f'<ul class="set-grid">{cells}</ul>'

def paths_html():
    return '<div class="paths">' + ''.join(
        f'<a class="path" href="{h}" data-reveal style="--i:{i}"><span class="path-num">0{i+1}</span><h3 class="h3">{t_}</h3><p>{d}</p>'
        f'<span class="path-link">{l}{ARROW}</span></a>' for i, (t_, d, h, l) in enumerate(PATHS)) + '</div>'

def services_list(detail=False):
    out = ''
    for i, (ic, n, d, good, need) in enumerate(SERVICES):
        extra = (f'<p class="svc-good"><strong>Good for:</strong> {good}</p>'
                 f'<a class="svc-book" href="visit.html?need={need}#book">Ask about this{ARROW}</a>') if detail else ''
        out += (f'<li class="svc" data-reveal style="--i:{i}"><span class="svc-num">0{i+1}</span><span class="svc-ico">{icon(ic, 34)}</span>'
                f'<div class="svc-body"><h3 class="h3">{n}</h3><p>{d}</p>{extra}</div></li>')
    return f'<ul class="svc-list{" svc-detail" if detail else ""}">{out}</ul>'

GEMBED = 'https://www.google.com/maps?q=Linn+Lanes+Bowling+Center,+2250+S+Main+Rd,+Lebanon,+OR+97355&output=embed'

def map_facade():
    """Click-to-load map: nothing is requested from Google until the visitor asks for it."""
    return (f'<div class="map" data-reveal><a class="map-facade" href="{GMAPS}" rel="noopener" data-map-embed="{GEMBED}">'
            f'<span class="map-grid" aria-hidden="true"></span><span class="map-pin" aria-hidden="true"></span>'
            f'<span class="map-label"><strong>Linn Lanes Bowling Center</strong><span>2250 S Main Rd, Lebanon</span></span>'
            f'<span class="btn btn-primary btn-sm map-btn"><span>Show the map</span></span></a>'
            f'<p class="small map-note">The map loads from Google only when you click.</p></div>')

def visit_block(t, show_map=False):
    return f'''<div class="visit-grid">
<div class="card visit-card" data-reveal><h3 class="h3">Shop hours</h3>{status_pill()}{hours_html()}
<p class="small">Tuesdays and Saturdays are by appointment. The shop closes briefly mid-afternoon on open days.</p></div>
<div class="card visit-card" data-reveal style="--i:1"><h3 class="h3">Where to find us</h3>{address_html()}
<p class="small">The pro shop is inside the bowling center. Ask at the front desk if you can’t spot it.</p>
<div class="links-row"><a class="text-link" href="{GMAPS}" rel="noopener">Google Maps{ARROW}</a><a class="text-link" href="{AMAPS}" rel="noopener">Apple Maps{ARROW}</a></div></div>
<div class="card visit-card visit-book" data-reveal style="--i:2"><h3 class="h3">Book a time</h3><p class="big-phone"><a href="{TEL}">{PHONE}</a></p>
<p class="small">Call, or schedule at the Linn Lanes front desk. You can also send a request online.</p>
<ul class="mini-list"><li>{CHECK}Walk-ins welcome during open hours</li><li>{CHECK}Call ahead for fittings and one-on-one hours</li><li>{CHECK}Nothing is charged online</li></ul>
{btn('visit.html#book', 'Request a time')}</div>
</div>{map_facade() if show_map else ''}'''

# ================================================================== HOME: Precision
def home_precision(t):
    ticker = ' · '.join(['Fitting', 'Drilling', 'Plugs &amp; redrills', 'Thumb slugs', 'Finger inserts', 'Surface work', 'Shoe soles &amp; heels', 'One-on-one coaching'])
    hour = ''.join(f'<li class="tl-step" data-reveal style="--i:{i}"><span class="tl-time">{tm}</span><h3 class="h3">{n}</h3><p>{d}</p></li>' for i, (tm, n, d) in enumerate(FIRST_HOUR))
    return f'''<section class="hero">
<div class="wrap hero-grid">
<div class="hero-copy">
<p class="eyebrow rise">INSIDE LINN LANES · LEBANON, OREGON</p>
<h1 class="display hero-title">{words('Your edge starts with a ball that')} {words('actually fits.', 7, 'accent')}</h1>
<p class="lede rise" style="--d:.6s">Custom fitting, drilling and one-on-one coaching from Aaron Heintzman, a lifelong bowler who would rather help you love this game than sell you something you don’t need.</p>
<div class="actions rise" style="--d:.72s">{btn('starter-set.html', 'See the New Bowler Starter Set')}{btn('lessons.html', 'Book a one-on-one hour', 'ghost', False)}</div>
<ul class="trust rise" style="--d:.84s"><li>IBPSIA certified</li><li>Storm VIP Shop · 2025</li><li>In-house drilling</li></ul>
<div class="rise" style="--d:.92s">{status_pill('status-inline')}</div>
</div>
<div class="hero-visual">
<div class="hero-photo wipe">{pic('wall-hero', 'Bowling balls on the slatwall at Players Edge Pro Shop', '(min-width: 1100px) 52vw, 100vw', eager=True)}</div>
<svg class="hero-path" viewBox="0 0 600 500" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path pathLength="1" d="M-20 470 C 170 470, 360 440, 520 300"/></svg>
<p class="spec spec-a"><span>01</span>Span</p><p class="spec spec-b"><span>02</span>Pitch</p><p class="spec spec-c"><span>03</span>Grip</p>
<div class="hero-ball">{edge_mark(92, '#4A5058', '#0C0D0F', '#C6F432')}</div>
<p class="hero-caption">THE BALL WALL · LINN LANES</p>
</div>
</div>
<div class="ticker" aria-hidden="true"><div class="ticker-track"><span>{ticker} ·&nbsp;</span><span>{ticker} ·&nbsp;</span></div></div>
</section>

<section class="section"><div class="wrap">
{head('01', 'Start here', 'Wherever you are with bowling, there’s a place to start.', 'Pick the line that sounds like you. Every path starts with the same thing: equipment that fits and someone who explains it plainly.')}
{paths_html()}
</div></section>

<section class="section section-alt" id="starter"><div class="wrap">
{head('02', 'Featured package', 'The New Bowler Starter Set', 'Everything you need to go from rental shoes and a house ball to bowling with your own gear, fitted and explained by Aaron.')}
{set_grid()}
<div class="set-foot" data-reveal><p>Pricing is walked through with you at the fitting, before anything is drilled.</p>{btn('starter-set.html#build', 'Build your set')}</div>
</div></section>

<section class="section"><div class="wrap split split-media-left">
<div class="split-media" data-reveal>{pic('fit-tools', 'Span, pitch and grip gauges on the pegboard', '(min-width: 1100px) 45vw, 100vw')}<p class="media-tag">FITTING GAUGES · ON THE PEGBOARD</p></div>
<div class="split-copy">{head('03', 'Your first hour', 'A typical first hour, minute by minute.')}
<ol class="timeline">{hour}</ol></div>
</div></section>

<section class="section section-alt"><div class="wrap split">
<div class="split-copy">{head('04', 'Meet Aaron', 'A lifelong bowler behind the counter.')}
<p class="body-lg" data-reveal>Aaron Heintzman runs Players Edge Pro Shop inside Linn Lanes. He’s trained through the IBPSIA’s Pro Shop Technical Training program, and the shop is a Storm VIP Shop member for 2025.</p>
<p class="body-lg" data-reveal>The idea is simple: a bowler whose equipment fits, and who understands why, keeps bowling. That goes for league regulars and for someone holding their first ball.</p>
<ul class="creds" data-reveal><li>{CHECK}IBPSIA Pro Shop Technical Training certified</li><li>{CHECK}Storm VIP Shop member, 2025</li><li>{CHECK}Drilling done in-house, on the shop’s own press</li></ul>
<div class="actions" data-reveal>{btn('about.html', 'More about Aaron', 'ghost')}</div></div>
<div class="split-media" data-reveal>{portrait()}</div>
</div></section>

<section class="section"><div class="wrap">
{head('05', 'Services', 'Done in-house, on the same bench every time.', 'Fitting, drilling and the small adjustments that make a ball feel like yours.')}
{services_list()}
<div class="set-foot" data-reveal><p>Not sure what your ball needs? Bring it in. Aaron will tell you honestly whether it needs work.</p>{btn('services.html', 'All services', 'ghost')}</div>
</div></section>

<section class="band" data-reveal><div class="band-media">{pic('wall-straight', 'A row of bowling balls on acrylic shelves', '100vw')}</div>
<div class="wrap band-copy"><p class="eyebrow">OUR PROMISE</p><p class="band-quote">The right ball for your game, not the priciest one on the wall.</p>{btn('gear-guide.html', 'Read the gear guide', 'ghost')}</div></section>

<section class="section" id="visit"><div class="wrap">
{head('06', 'Visit &amp; book', 'Find us inside Linn Lanes.', 'Walk-ins are welcome during open hours. For a fitting or a one-on-one hour, call ahead so Aaron can set the time aside.')}
{visit_block(t)}
</div></section>'''

# ================================================================== HOME: Coach's Corner
def home_coach(t):
    steps = [('Say hi', 'Tell Aaron how often you bowl, or that you never have. Either is a great place to start.'),
             ('Get measured', 'Span, pitch and grip, so your ball fits your hand instead of the other way around.'),
             ('Bowl together', 'On the lanes, one-on-one: stance, approach, release and aim.'),
             ('Leave with a plan', 'A couple of things to practice, and a sense of what comes next.')]
    steps_html = ''.join(f'<li class="step-card" data-reveal style="--i:{i}"><span class="step-num">{i+1}</span><h3 class="h3">{n}</h3><p>{d}</p></li>' for i, (n, d) in enumerate(steps))
    ball101 = [('Plastic', 'Goes where you aim it. A great first ball, and the ball most bowlers use for spares.'),
               ('Urethane', 'A smooth, controllable curve. A comfortable next step once you’re bowling regularly.'),
               ('Reactive', 'More hook and more pins, for bowlers with a repeatable release and a league night.')]
    b101 = ''.join(f'<li class="mini-card" data-reveal style="--i:{i}"><span class="mini-tag">{"0" + str(i+1)}</span><h3 class="h3">{n}</h3><p>{d}</p></li>' for i, (n, d) in enumerate(ball101))
    svc_cards = [('drill-press', 'The drill press in the shop', 'Fitting &amp; drilling', 'Measured to your hand, drilled in-house.'),
                 ('drill-bits', 'Drill bits sorted by size', 'Plugs, redrills &amp; inserts', 'Make the ball you already have fit again.'),
                 ('bench', 'Bowling balls on the work bench', 'Surface &amp; care', 'Sanding, polishing and a cleaning routine.')]
    svc_html = ''.join(f'<a class="photo-card" href="services.html" data-reveal style="--i:{i}"><div class="photo-card-media">{pic(p, a, "(min-width: 1100px) 30vw, 100vw")}</div>'
                       f'<div class="photo-card-body"><h3 class="h3">{n}</h3><p>{d}</p><span class="path-link">See services{ARROW}</span></div></a>' for i, (p, a, n, d) in enumerate(svc_cards))
    return f'''<section class="hero">
<div class="wrap hero-grid">
<div class="hero-copy">
<p class="pill-badge rise"><span class="dot" aria-hidden="true"></span>New bowlers welcome. No experience needed.</p>
<h1 class="display hero-title">{words('Never owned a ball?')} <span class="mask"><span class="hl" style="--w:4">Perfect.<svg class="scribble" viewBox="0 0 300 26" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path pathLength="1" d="M4 18 C 70 6, 150 24, 296 9"/></svg></span></span> {words('Let’s start there.', 5, 'soft')}</h1>
<p class="lede rise" style="--d:.7s">Book a scheduled hour with Aaron Heintzman, a lifelong bowler and certified pro shop tech at Linn Lanes. He’ll fit you, coach you and set you up with gear that makes sense for how you bowl.</p>
<div class="actions rise" style="--d:.82s">{btn('visit.html#book', 'Book my first hour')}{btn('starter-set.html', 'Explore the Starter Set', 'ghost', False)}</div>
<p class="hero-note rise" style="--d:.94s">{icon('hour', 22)} One hour · one-on-one · by appointment</p>
</div>
<div class="hero-visual" aria-hidden="false">
<figure class="deal deal-1">{pic('wall-hero', 'Colorful bowling balls on the wall', '(min-width: 1100px) 30vw, 70vw', eager=True)}</figure>
<figure class="deal deal-2">{pic('fit-tools', 'Fitting gauges and tools', '(min-width: 1100px) 24vw, 60vw')}</figure>
<figure class="deal deal-3">{pic('drill-press', 'The shop’s drill press', '(min-width: 1100px) 22vw, 55vw')}</figure>
<div class="spin-badge" aria-hidden="true"><svg viewBox="0 0 160 160" width="150" height="150" focusable="false"><defs><path id="circ" d="M80 80 m-58 0 a58 58 0 1 1 116 0 a58 58 0 1 1 -116 0"/></defs>
<g class="spin"><text><textPath href="#circ">ONE HOUR · ONE COACH · YOUR PACE · </textPath></text></g><text class="spin-core" x="80" y="92" text-anchor="middle">1:1</text></svg></div>
</div>
</div>
</section>

<section class="section"><div class="wrap">
{head('', 'Where are you starting?', 'Every bowler starts somewhere.', 'Pick the one that sounds like you. There’s no wrong answer.')}
{paths_html()}
</div></section>

<section class="section" id="starter"><div class="wrap"><div class="panel-dark">
{head('', 'The featured package', 'The New Bowler Starter Set', 'Everything you need for night one: fitted, explained and ready to bowl. Pricing is walked through at the fitting, before anything is drilled.')}
{set_grid()}
<div class="set-foot" data-reveal><p>Already have shoes or a bag? The set can be adjusted.</p>{btn('starter-set.html#build', 'Build your set')}</div>
</div></div></section>

<section class="section"><div class="wrap">
{head('', 'Your first hour', 'What happens in your first hour.', 'No pressure, no jargon. Here’s how it usually goes.')}
<ol class="steps-grid">{steps_html}</ol>
</div></section>

<section class="section section-alt"><div class="wrap split">
<div class="split-media" data-reveal>{portrait()}</div>
<div class="split-copy">{head('', 'Meet your coach', 'A lifelong bowler who remembers his first frame.')}
<p class="body-lg" data-reveal>Aaron Heintzman runs Players Edge Pro Shop inside Linn Lanes. He’s IBPSIA-trained in pro shop technical work, and the shop is a Storm VIP Shop member for 2025.</p>
<p class="body-lg" data-reveal>He’d rather help you love this game than sell you the fanciest ball on the wall. Ask him anything. Really.</p>
<ul class="creds" data-reveal><li>{CHECK}IBPSIA Pro Shop Technical Training certified</li><li>{CHECK}Storm VIP Shop member, 2025</li><li>{CHECK}One-on-one coaching for every level</li></ul>
<div class="actions" data-reveal>{btn('about.html', 'More about Aaron', 'ghost')}</div></div>
</div></section>

<section class="section"><div class="wrap">
{head('', 'Already bowling?', 'We’ve got you covered, too.', 'Fitting, drilling and the small adjustments that make a ball feel like yours, done right here in the shop.')}
<div class="photo-cards">{svc_html}</div>
</div></section>

<section class="section section-alt"><div class="wrap">
{head('', 'Ball 101', 'Three kinds of ball, in plain English.', 'The cover of a ball decides how much it curves. Here’s the short version; the gear guide has the rest.')}
<ul class="mini-cards">{b101}</ul>
<div class="set-foot" data-reveal><p>The right ball for your game, not the priciest one on the wall.</p>{btn('gear-guide.html', 'Read the gear guide', 'ghost')}</div>
</div></section>

<section class="section"><div class="wrap narrow">
{head('', 'Questions', 'New-bowler questions, answered.')}
{faq_html(FAQ[:4])}
</div></section>

<section class="section" id="visit"><div class="wrap"><div class="panel-dark">
{head('', 'Visit &amp; book', 'Come find us at Linn Lanes.', 'Walk-ins are welcome during open hours. For a fitting or a first hour, call ahead so Aaron can set the time aside.')}
{visit_block(t)}
</div></div></section>'''

def home_classic(t):
    """Direction 3: built from the client's chosen brand board. Dark lane hero, the red ball rolls in, 'Find your fit.'"""
    swoosh = ('<svg class="swoosh" viewBox="0 0 300 44" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
              '<path d="M2 30 C 76 38, 196 24, 298 2 C 226 34, 104 54, 2 30Z"/></svg>')
    ball = ('<picture><source type="image/webp" srcset="../assets/img/classic-ball-700.webp 700w, ../assets/img/classic-ball-1400.webp 1400w" '
            'sizes="(min-width: 900px) 44vw, 86vw"><img src="../assets/img/classic-ball-1400.webp" alt="" width="1400" height="1400" fetchpriority="high" decoding="async"></picture>')
    steps = [('Measure', 'Span, pitch and grip, taken with the same gauges used for league and tournament bowlers.'),
             ('Choose', 'A ball that suits how you bowl today, explained in plain English. Not the priciest one on the wall.'),
             ('Drill', 'Laid out and drilled to your measurements, right here in the shop.'),
             ('Bowl', 'Out on the lanes together, so the new ball feels like yours from the first frame.')]
    steps_html = ''.join(f'<li class="step-card" data-reveal style="--i:{i}"><span class="step-num">{i + 1}</span><h3 class="h3">{n}</h3><p>{d}</p></li>' for i, (n, d) in enumerate(steps))
    svc_cards = [('drill-press', 'The drill press in the shop', 'Fitting &amp; drilling', 'Measured to your hand, drilled in-house.'),
                 ('drill-bits', 'Drill bits sorted by size', 'Plugs, redrills &amp; inserts', 'Make the ball you already have fit again.'),
                 ('bench', 'Bowling balls on the work bench', 'Surface &amp; care', 'Sanding, polishing and a cleaning routine.')]
    svc_html = ''.join(f'<a class="photo-card" href="services.html" data-reveal style="--i:{i}"><div class="photo-card-media">{pic(p, a, "(min-width: 1100px) 30vw, 100vw")}</div>'
                       f'<div class="photo-card-body"><h3 class="h3">{n}</h3><p>{d}</p><span class="path-link">See services{ARROW}</span></div></a>' for i, (p, a, n, d) in enumerate(svc_cards))
    return f'''<section class="hero">
<div class="hero-bg" aria-hidden="true"><picture><source type="image/webp" srcset="../assets/img/classic-lane-1200.webp 1200w, ../assets/img/classic-lane-2400.webp 2400w" sizes="100vw">
<img src="../assets/img/classic-lane-2400.webp" alt="" width="2400" height="1350" fetchpriority="high" decoding="async"></picture></div>
<div class="wrap hero-grid">
<div class="hero-copy">
<p class="eyebrow rise">Pro shop · inside Linn Lanes, Lebanon</p>
<h1 class="display hero-title">{words('Find your')}<br class="br-wide"> <span class="mask mask-hl"><span class="hl" style="--w:2">fit.{swoosh}</span></span></h1>
<p class="lede rise" style="--d:.6s">Brand-new to bowling or ten seasons into league night, it starts with a ball that fits your hand. Aaron Heintzman, a lifelong bowler, measures, drills and coaches one-on-one, by appointment.</p>
<div class="actions rise" style="--d:.72s">{btn('visit.html#book', 'Book a fitting')}{btn('starter-set.html', 'New? See the Starter Set', 'ghost', False)}</div>
<ul class="trust rise" style="--d:.84s"><li>IBPSIA certified</li><li>Storm VIP Shop · 2025</li><li>In-house drilling</li></ul>
</div>
<div class="hero-ball" aria-hidden="true">
<span class="ball-shadow"></span>
<div class="ball-refl"><div class="ball-flip"><div class="ball-roll">{ball}</div></div></div>
<div class="ball-roll">{ball}</div>
</div>
</div>
<div class="hero-foot"><div class="wrap">{status_pill('status-hero')}<p class="hero-note">{icon('hour', 22)} One-hour sessions · one-on-one · new bowlers welcome</p></div></div>
</section>

<section class="section" id="starter"><div class="wrap">
<div class="starter-card">
{head('', 'The featured package', 'The New Bowler Starter Set', 'Everything you need for your first night: fitted, explained and ready to bowl. Pricing is walked through at the fitting, before anything is drilled.')}
{set_grid()}
<div class="set-foot" data-reveal><p>Already have shoes or a bag? The set can be adjusted.</p>{btn('starter-set.html#build', 'Build your set')}</div>
</div>
</div></section>

<section class="section section-alt"><div class="wrap">
{head('', 'Where are you starting?', 'Every bowler starts somewhere.', 'Pick the one that sounds like you. There’s no wrong answer.')}
{paths_html()}
</div></section>

<section class="section section-dark"><div class="wrap">
{head('', 'How a fitting works', 'Four steps to a ball that’s yours.', 'About an hour, start to finish, with Aaron the whole way.')}
<ol class="steps-grid">{steps_html}</ol>
<div class="set-foot" data-reveal><p>Every fitting is by appointment, so the time is yours.</p>{btn('visit.html?need=drilling#book', 'Book a fitting')}</div>
</div></section>

<section class="section"><div class="wrap split">
<div class="split-media" data-reveal>{portrait()}</div>
<div class="split-copy">{head('', 'Meet Aaron', 'A lifelong bowler, here to help you bowl better.')}
<p class="body-lg" data-reveal>Aaron Heintzman runs Players Edge Pro Shop inside Linn Lanes. He’s IBPSIA-trained in pro shop technical work, and the shop is a Storm VIP Shop member for 2025.</p>
<p class="body-lg" data-reveal>He’d rather help you love this game than sell you the fanciest ball on the wall. First-timers are some of his favorite people to fit.</p>
<ul class="creds" data-reveal><li>{CHECK}IBPSIA Pro Shop Technical Training certified</li><li>{CHECK}Storm VIP Shop member, 2025</li><li>{CHECK}One-on-one coaching for every level</li></ul>
<div class="actions" data-reveal>{btn('about.html', 'More about Aaron', 'ghost')}</div></div>
</div></section>

<section class="section section-alt"><div class="wrap">
{head('', 'Already bowling?', 'The shop has you covered.', 'Fitting, drilling and the small adjustments that make a ball feel like yours, done right here at Linn Lanes.')}
<div class="photo-cards">{svc_html}</div>
</div></section>

<section class="section"><div class="wrap narrow">
{head('', 'Questions', 'New-bowler questions, answered.')}
{faq_html(FAQ[:4])}
</div></section>

<section class="section section-dark" id="visit"><div class="wrap">
{head('', 'Visit &amp; book', 'Come find us at Linn Lanes.', 'Walk-ins are welcome during open hours. For a fitting or a first hour, call ahead so Aaron can set the time aside.')}
{visit_block(t)}
</div></section>'''

# ================================================================== inner pages (shared content, themed by CSS)
def starter_page(t):
    how = [('Book', 'Call, schedule at the front desk, or send a request online.'),
           ('Fit &amp; choose', 'Aaron measures your hand and you choose a ball together.'),
           ('Drill', 'Your ball is laid out and drilled to your measurements.'),
           ('Bowl', 'Your one-hour lesson, on the lanes, with your new gear.'),
           ('Keep going', 'Add one-on-one hours whenever you want help with the next step.')]
    how_html = ''.join(f'<li class="how-step" data-reveal style="--i:{i}"><span class="how-num">0{i+1}</span><h3 class="h3">{n}</h3><p>{d}</p></li>' for i, (n, d) in enumerate(how))
    main = page_hero('NEW BOWLER STARTER SET', 'Everything you need for night one, fitted to you.',
                     'A ball drilled for your hand, a custom fitting, your first one-on-one hour, plus shoes, a bag and a cleaning kit. Add more hours with Aaron anytime.',
                     pic('layout', 'A bowling ball being laid out for drilling', '(min-width: 1100px) 50vw, 100vw', eager=True),
                     f'<div class="actions rise" style="--d:.3s">{btn("#build", "Build your set")}{btn("visit.html?need=starter#book", "Ask a question", "ghost", False)}</div>')
    main += f'''<section class="section"><div class="wrap">
{head('01', 'What’s in the set', 'Six essentials, plus as much coaching as you want.')}
{set_grid(long=True)}
</div></section>
<section class="section section-alt" id="build"><div class="wrap">
{head('02', 'Build your set', 'Make it yours, then send it to Aaron.', 'Mark anything you already own and add extra one-on-one hours. Nothing is charged online: this just starts the conversation.')}
{builder(t)}
</div></section>
<section class="section"><div class="wrap">
{head('03', 'How it works', 'From first call to first strike.')}
<ol class="how">{how_html}</ol>
</div></section>
<section class="section section-alt"><div class="wrap narrow">
{head('04', 'Questions', 'Starter Set questions.')}
{faq_html([FAQ[0], FAQ[1], FAQ[2], FAQ[3]])}
</div></section>
{cta_band(t, 'Ready when you are.', 'Call to set up your fitting, or send a request and Aaron will get back to you.')}'''
    return main

def lessons_page(t):
    who = [('Brand new', 'Never bowled, or only at birthday parties. You’ll learn a simple, repeatable way to bowl from the very first frame.', 'star'),
           ('Coming back', 'Bowled years ago and want to get back into it? Shake off the rust and build habits that last.', 'repeat'),
           ('League bowler', 'Chasing consistency, spares or a higher average? Work on the one or two things that matter most right now.', 'target')]
    who_html = ''.join(f'<li class="card who-card" data-reveal style="--i:{i}">{icon(ic, 36)}<h3 class="h3">{n}</h3><p>{d}</p></li>' for i, (n, d, ic) in enumerate(who))
    topics = ['A grip and ball-fit check', 'A balanced stance', 'A smooth four- or five-step approach', 'Timing your swing with your steps',
              'A relaxed, repeatable release', 'Aiming at the arrows, not the pins', 'A simple system for picking up spares', 'Reading how the lane is playing']
    topics_html = ''.join(f'<li data-reveal style="--i:{i}">{CHECK}<span>{x}</span></li>' for i, x in enumerate(topics))
    main = page_hero('ONE-ON-ONE HOURS', 'One hour. One coach. Your pace.',
                     'A scheduled hour with Aaron, built around where your game is today. Book a single session, add hours to your Starter Set, or come back before league season.',
                     pic('fit-tools', 'Fitting gauges and tools on the pegboard', '(min-width: 1100px) 50vw, 100vw', eager=True),
                     f'<div class="actions rise" style="--d:.3s">{btn("visit.html?need=hour#book", "Book a one-on-one hour")}{btn(TEL, "Call " + PHONE, "ghost", False)}</div>')
    main += f'''<section class="section"><div class="wrap">
{head('01', 'Who it’s for', 'Every level is welcome.')}
<ul class="grid-3">{who_html}</ul>
</div></section>
<section class="section section-alt"><div class="wrap split">
<div class="split-copy">{head('02', 'What we can work on', 'You choose the focus. Aaron keeps it simple.')}
<ul class="topics">{topics_html}</ul></div>
<div class="split-media" data-reveal>{pic('wall-corner', 'The corner ball wall in the shop', '(min-width: 1100px) 45vw, 100vw')}</div>
</div></section>
<section class="section"><div class="wrap">
{head('03', 'Before you come', 'What to bring.')}
<div class="grid-3">
<div class="card" data-reveal><h3 class="h3">Comfortable clothes</h3><p>Anything you can bend and step in easily.</p></div>
<div class="card" data-reveal style="--i:1"><h3 class="h3">Your gear, if you have it</h3><p>Bring your ball and shoes. If you don’t have any yet, that’s what the Starter Set is for.</p></div>
<div class="card" data-reveal style="--i:2"><h3 class="h3">One question</h3><p>The thing that bugs you most about your game. That’s where the hour starts.</p></div>
</div></div></section>
{cta_band(t, 'Book your hour.', 'Call, schedule at the Linn Lanes front desk, or send a request online.', ('Request an hour', 'visit.html?need=hour#book'))}'''
    return main

def services_page(t):
    gallery = [('drill-press', 'Drill press', 'Drilling is done right here.'), ('drill-bits', 'Bits, sorted by size', 'For finger holes, thumb holes and inserts.'),
               ('fit-tools', 'Fitting gauges', 'Span, pitch and grip, measured properly.'), ('bench', 'The work bench', 'Where balls get finished and checked.')]
    gal = ''.join(f'<figure class="gal-item" data-reveal style="--i:{i}">{pic(p, n, "(min-width: 1100px) 25vw, 50vw")}<figcaption><strong>{n}</strong> {d}</figcaption></figure>' for i, (p, n, d) in enumerate(gallery))
    main = page_hero('PRO SHOP SERVICES', 'Done in-house, on the same bench every time.',
                     'Fitting, drilling and the small adjustments that make a ball feel like yours, by an IBPSIA-trained technician inside Linn Lanes.',
                     pic('drill-press', 'The drill press in the shop', '(min-width: 1100px) 45vw, 100vw', eager=True),
                     f'<div class="actions rise" style="--d:.3s">{btn("visit.html?need=drilling#book", "Ask about a service")}{btn(TEL, "Call " + PHONE, "ghost", False)}</div>')
    main += f'''<section class="section"><div class="wrap">
{head('01', 'What we do', 'Seven services, one standard.', 'Every service starts by looking at your ball and your hand. If something doesn’t need work, you’ll hear that too.')}
{services_list(detail=True)}
</div></section>
<section class="section section-alt"><div class="wrap">
{head('02', 'In the shop', 'The tools behind the work.')}
<div class="gallery">{gal}</div>
</div></section>
{cta_band(t, 'Not sure what your ball needs?', 'Bring it in. Aaron will look at it and at your hand, and tell you honestly what would help, if anything.', ('Ask Aaron', 'visit.html?need=other#book'))}'''
    return main

def gear_page(t):
    covers = [('Plastic (polyester)', 'Goes where you aim it and barely curves.', 'Your first ball, and the ball most bowlers keep for spares.'),
              ('Urethane', 'A smooth, controllable curve that’s easy to read.', 'Newer bowlers who are bowling regularly and want a little hook.'),
              ('Reactive resin', 'Grips the lane for a stronger hook and more pin action.', 'Bowlers with a repeatable release, often on league night.')]
    cov = ''.join(f'<li class="card gear-card" data-reveal style="--i:{i}"><span class="gear-tag">0{i+1}</span><h3 class="h3">{n}</h3><p class="gear-what">{w}</p><p><strong>Best for:</strong> {b}</p></li>' for i, (n, w, b) in enumerate(covers))
    topics = [
        ('Weight', 'A fitted ball feels lighter than a house ball of the same weight, because you’re not squeezing to hold it. A common starting point is around a tenth of your body weight, up to 16 lb, but comfort and control matter more than any number. Aaron will have you hold a few before you decide.'),
        ('Grip', 'Most new bowlers start with a conventional grip: fingers in to the second knuckle. A fingertip grip, fingers in to the first knuckle, adds revolutions once your release is consistent. Thumb slugs and finger inserts make either grip more comfortable.'),
        ('Shoes', 'Your own shoes slide the same way every week, which makes your approach repeatable. Some shoes have interchangeable soles and heels, so you can adjust how much you slide or stop.'),
        ('Care', 'Wipe your ball with a microfiber towel after every game and use an approved cleaner after each session. Over time, every ball’s surface wears; a resurfacing brings back the reaction it had when it was new.'),
    ]
    top = ''.join(f'<div class="guide-row" data-reveal><h3 class="h3">{n}</h3><p>{d}</p></div>' for n, d in topics)
    brands = ''.join(f'<li data-reveal style="--i:{i}">{b}</li>' for i, b in enumerate(BRANDS))
    main = page_hero('GEAR GUIDE', 'Ball 101: what actually matters.',
                     'Plain-English answers to the questions new bowlers ask most. The goal is the right ball for your game, not the priciest one on the wall.',
                     pic('wall-straight', 'A row of bowling balls on acrylic shelves', '(min-width: 1100px) 50vw, 100vw', eager=True))
    main += f'''<section class="section"><div class="wrap">
{head('01', 'The cover is the key', 'Three kinds of ball.', 'A ball’s cover decides how much it grips the lane, and so how much it curves.')}
<ul class="grid-3">{cov}</ul>
</div></section>
<section class="section section-alt"><div class="wrap">
{head('02', 'The rest of the basics', 'Weight, grip, shoes and care.')}
<div class="guide">{top}</div>
</div></section>
<section class="section"><div class="wrap split">
<div class="split-copy">{head('03', 'On our wall', 'Brands Aaron works with.', 'Stock changes through the season, and anything can be ordered. Ask about a specific ball.')}
<ul class="brands">{brands}</ul></div>
<div class="split-media" data-reveal>{pic('wall-hero', 'Bowling balls and spec cards on the wall', '(min-width: 1100px) 45vw, 100vw')}</div>
</div></section>
{cta_band(t, 'Rather talk it through?', 'Ten minutes with Aaron beats an hour of reading. Bring your questions, or your current ball.')}'''
    return main

def about_page(t):
    values = [('Fit comes first', 'Comfort and control start with a ball that fits your hand. Everything else builds on that.'),
              ('Honest advice', 'The right ball for your game, not the priciest one on the wall. If your ball doesn’t need work, you’ll hear that.'),
              ('Everyone starts somewhere', 'Brand-new bowlers get the same time and attention as league regulars.'),
              ('Part of Linn Lanes', 'The shop is right inside the bowling center, so fitting, coaching and bowling happen in one place.')]
    vals = ''.join(f'<li class="card value-card" data-reveal style="--i:{i}"><span class="value-num">0{i+1}</span><h3 class="h3">{n}</h3><p>{d}</p></li>' for i, (n, d) in enumerate(values))
    main = page_hero('MEET AARON', 'A lifelong bowler behind the counter.',
                     'Aaron Heintzman runs Players Edge Pro Shop inside Linn Lanes in Lebanon, Oregon, fitting, drilling and coaching for bowlers at every level.')
    main += f'''<section class="section"><div class="wrap split">
<div class="split-media" data-reveal>{portrait()}</div>
<div class="split-copy">
<p class="body-lg" data-reveal>Aaron is a lifelong bowler. He trained through the IBPSIA’s Pro Shop Technical Training program, and the shop is a Storm VIP Shop member for 2025.</p>
<p class="body-lg" data-reveal>Players Edge is built around a simple idea: a bowler whose equipment fits, and who understands why, keeps bowling. So the first question is never “which ball do you want to buy?” It’s “how do you bowl, and how do you want to bowl?”</p>
<p class="body-lg" data-reveal>That’s why the shop offers a New Bowler Starter Set and scheduled one-on-one hours: a clear, unhurried way in for anyone holding a ball for the first time.</p>
<ul class="creds" data-reveal><li>{CHECK}IBPSIA Pro Shop Technical Training certified</li><li>{CHECK}Storm VIP Shop member, 2025</li><li>{CHECK}Drilling and fitting done in-house</li><li>{CHECK}One-on-one coaching for every level</li></ul>
</div></div></section>
<section class="section section-alt"><div class="wrap">
{head('01', 'How the shop works', 'Four things you can count on.')}
<ul class="values">{vals}</ul>
</div></section>
{cta_band(t, 'Come say hi.', 'Stop by during open hours, or call ahead for a fitting or a one-on-one hour.')}'''
    return main

def visit_page(t):
    main = page_hero('VISIT &amp; BOOK', 'Find us inside Linn Lanes.',
                     'Walk-ins are welcome during open hours. For a fitting or a one-on-one hour, call ahead or send a request so Aaron can set the time aside.',
                     extra=f'<div class="rise" style="--d:.3s">{status_pill("status-lg")}</div>')
    main += f'''<section class="section section-tight" aria-labelledby="hours-h"><div class="wrap"><h2 class="sr-only" id="hours-h">Hours, directions and booking</h2>{visit_block(t, show_map=True)}</div></section>
<section class="section section-alt" id="book"><div class="wrap split split-form">
<div class="split-copy">{head('', 'Request a time', 'Tell Aaron what you’re after.', 'Send a request and Aaron will get back to you to set a time. Nothing is charged online.')}
<div class="form-aside" data-reveal><p><strong>Prefer to talk?</strong></p><p class="big-phone"><a href="{TEL}">{PHONE}</a></p><p class="small">or schedule at the Linn Lanes front desk.</p></div></div>
<div class="form-wrap" data-reveal>{booking_form(t)}</div>
</div></section>
<section class="section"><div class="wrap narrow">
{head('', 'Before you visit', 'Good to know.')}
{faq_html([FAQ[5], FAQ[3], FAQ[1], ('Which payment methods do you take?', f'We accept {PAYMENTS}.')])}
</div></section>'''
    return main

def thanks_page(t):
    return f'''<section class="page-hero page-hero-thanks"><div class="wrap narrow center">
<p class="eyebrow rise">REQUEST SENT</p><h1 class="display display-page rise" style="--d:.08s">Thanks, your request is in.</h1>
<p class="lede rise" style="--d:.18s">Aaron will get back to you to set a time. If it’s soon, give the shop a call at <a href="{TEL}">{PHONE}</a>.</p>
<div class="actions rise center" style="--d:.28s">{btn('index.html', 'Back to home')}{btn('gear-guide.html', 'Read the gear guide', 'ghost', False)}</div>
</div></section>'''

PAGES = [
    ('index.html', None, 'Bowling pro shop inside Linn Lanes, Lebanon OR: fitting, drilling and one-on-one coaching, including a New Bowler Starter Set.', True),
    ('starter-set.html', ('New Bowler Starter Set', starter_page), 'A custom-fitted ball, your first one-on-one hour, shoes, a bag and a cleaning kit. Add extra hours with Aaron anytime.', False),
    ('lessons.html', ('One-on-one lessons', lessons_page), 'Scheduled one-hour, one-on-one bowling sessions with Aaron Heintzman, for brand-new bowlers through league regulars.', False),
    ('services.html', ('Pro shop services', services_page), 'Ball fitting and drilling, plugs and redrills, inserts, surface work, ball care and shoe parts, done in-house at Linn Lanes.', False),
    ('gear-guide.html', ('Gear guide', gear_page), 'Plain-English guide to bowling balls, weight, grip, shoes and care, from Players Edge Pro Shop.', False),
    ('about.html', ('Meet Aaron', about_page), 'Aaron Heintzman is a lifelong bowler and IBPSIA-trained pro shop technician inside Linn Lanes in Lebanon, Oregon.', False),
    ('visit.html', ('Visit & book', visit_page), 'Hours, directions and booking for Players Edge Pro Shop, inside Linn Lanes Bowling Center, 2250 S Main Rd, Lebanon, OR.', True),
    ('thanks.html', ('Thanks', thanks_page), 'Your request was sent to Players Edge Pro Shop.', False),
]

for key in PUBLISH:
    t = THEMES[key]
    out = os.path.join(ROOT, t['dir'])
    os.makedirs(out, exist_ok=True)
    built = 0
    for fname, spec, desc, ld in PAGES:
        if t.get('opening_only') and spec is not None:   # only the opening page; clear any older full build
            if os.path.exists(os.path.join(out, fname)):
                os.remove(os.path.join(out, fname))
            continue
        if spec is None:
            title = 'Players Edge Pro Shop · Bowling pro shop inside Linn Lanes, Lebanon OR'
            main = {'precision': home_precision, 'coach': home_coach, 'classic': home_classic}[t.get('base', key)](t)
            if t.get('opening_only'):
                main = main[:main.index('</section>') + len('</section>')]   # the hero, the first screen
        else:
            title, fn = spec
            main = fn(t)
        doc = page(t, fname, title.replace('&', '&amp;'), desc, main, ld)
        open(os.path.join(out, fname), 'w', encoding='utf-8').write(opening_only(doc) if t.get('opening_only') else doc)
        built += 1
    if t.get('base'):   # a variant reuses its base direction's stylesheet, plus its own logo rules
        css = open(os.path.join(ROOT, t['base'], 'theme.css'), encoding='utf-8').read()
        open(os.path.join(out, 'theme.css'), 'w', encoding='utf-8').write(css.rstrip() + '\n' + BADGE_CSS)
    print('built', t['dir'], built, 'page' + ('s' if built > 1 else ''))
