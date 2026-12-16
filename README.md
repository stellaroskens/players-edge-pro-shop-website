# Players Edge Pro Shop: pitch kit

The first-round canvas (early homepages, logos, volt-green signs, shop cleanup), kept for reference:
https://claude.ai/artifact/2Vtm8CE4XDszQC3Mpm9PJx

**Review site:** `index.html` is the hub. It shows **the Classic site, #3** (`classic/`), and **the opening page of #4 Classic Badge** (`badge/`), a second logo to compare, then the brand mockups, the logos, the door and window signs and the shop refresh plan. Everything is plain static HTML, ready for Netlify (settings in `netlify.toml`), and it also opens straight from disk. Search engines are told not to index it.

**Classic** is built from the red-ball brand board the client picked: red glossy ball, bold script "Players Edge", red swoosh, cream sign in a black frame, black cap, "Find your fit." homepage.

- **Look:** cream, black and ball red (#C8102E); bold italic Barlow headlines, a cream header with a red rule, dark hero and bands.
- **Logo:** Logo 6, Script Ball.
- **Opening animation:** the blurred lane and pins settle in, "Find your fit." rises, a red swoosh draws under "fit.", and a glossy red ball rolls in from the right and stops on its reflection.

**#4 Classic Badge** (`badge/`) is the same design with a different logo, **Logo 7, Frame Badge**, shown as **the opening page only** (header and first screen) until the design is settled. Its links to other pages do nothing, and it has no footer. `opening_only=True` on its entry in `THEMES` does this; set it to `False` and rebuild to get all eight pages (built in full once, at commit `2e3f465`). No #4 signs or brand mockups are made yet, on purpose. PLAYERS EDGE in wide-spaced Barlow sits in a thin black frame with a red inset line. Three fanned pins with red neck stripes break the top edge between PRO and SHOP, and the red ball breaks the bottom edge. The header uses a compact version without the place line; the share image and the board show the full badge. It is an original drawing that takes its layout from a stock "bowling club" badge the client liked. That stock artwork is watermarked and licensed, so none of it is copied. There is no "EST." year, because the founding year isn't known yet; if Aaron gives one, it can go on the top edge in place of PRO and SHOP. In the code, `badge` has `base='classic'`: it reuses Classic's home page, and its `theme.css` is `classic/theme.css` plus the few logo rules in `BADGE_CSS` (both in `source/site/build.py`), so a change to Classic shows up in both.

**The earlier options are saved, not lost.** Directions 1 (Precision, volt green) and 2 (Coach's Corner, amber), the four early homepages and the first five logos were taken off the review site so Aaron sees one clear design. They are all in commit `0578a52`. To bring them back:

- `git checkout 0578a52 -- precision coach assets/og/precision.jpg assets/og/coach.jpg assets/icons/precision-180.png assets/icons/coach-180.png` restores the two sites.
- In `source/site/build.py`, set `PUBLISH = ['classic', 'precision', 'coach']`. The "Design concept" bar then links between them again.
- In `source/build_site.py`, set `SHOW_ALTERNATIVES = True`. The hub goes back to the three-direction layout, with the early homepages and all six logos.

The site has 7 pages plus a thank-you page: Home, Starter Set, Lessons, Services, Gear guide, Meet Aaron, Visit & book. Shared features:

- **Starter Set builder:** mark shoes or a bag as "already have", add extra one-on-one hours, then "Request this set" opens the booking form already filled in.
- **Booking form** (Netlify Forms, with a spam honeypot): what they need, name, phone, optional email, experience, days that work, notes. Service links pre-select the right option.
- **Live "open now" status** from the posted hours, in shop time (Pacific), with today's row highlighted.
- **Click-to-load map:** nothing loads from Google until the visitor clicks.
- Mobile menu, sticky header, scroll reveals, and every animation switched off for visitors who ask for reduced motion.
- SEO and sharing basics: unique titles and descriptions, LocalBusiness structured data with hours, social-share images, home-screen icons.
- Checked on every page at desktop and phone sizes: no console errors, no broken images, no sideways scrolling, and no automated accessibility (axe) violations, including colour contrast.
- A "Design concept" bar at the top of every page says it is for review, links to the other logo's opening page (#3 ↔ #4) to compare, and back to the hub.

Short links on Netlify, set in `_redirects`: `/site` (and the older `/3`) open #3 Classic; `/4` (or `/badge`) opens the #4 opening page. `/brand` opens the sign, cap and laptop mockups. `/logo`, `/signs` and `/shop` open the other pages. For example, `your-site.netlify.app/site`. The short links only work on Netlify, not when the files are opened from disk. A branded `404.html` catches mistyped links.

| Folder | What's in it |
|---|---|
| `classic/` | The site (#3): 8 pages plus its `theme.css` |
| `badge/` | The #4 opening page and its `theme.css` (generated from Classic's) |
| `assets/` | Shared `css/base.css` and `js/site.js`, WebP photos (`img/`, plus Direction 3's rendered ball and lane art, `classic-ball-*.webp` and `classic-lane-*.webp`), social-share images (`og/`), home-screen icons (`icons/`) |
| `concepts/` | The review site's pages: the brand mockups, the logo, door and window signs, the shop refresh plan, and thumbnails |
| `photos/` | 9 web-ready shop photos: cropped, prices blanked, graded to the gray/black palette |
| `logos/` | Logo 6 (Script Ball, #3) and Logo 7 (Frame Badge, #4; `logo-7-*.svg`: full badge, on-dark, one colour, the compact header version and the pins-and-ball icon), plus the five earlier marks: 7 logo boards (PNG @2x) and the marks as SVG. Logo 6 (Script Ball) has four: full colour for light backgrounds, a cream version for dark ones, one colour, and the ball mark on its own. All Logo 6 lettering is outlines, so the files need no fonts |
| `signage/` | The four Classic signs as print PDFs at true size (vector, fonts embedded) and PNG previews, plus the door lettering artwork (`door-vinyl-lettering@2x.png`, transparent) |
| `mockups/` | Door & window before/after photo (the "after" shows the Classic signs), the shop refresh board, the Classic brand board (`classic-brand-board.jpg`) and its three parts (sign, cap, laptop), and the earlier Coach's Corner set (`coach-brand-*.jpg`) |
| `source/` | The scripts that build everything, the Classic sign pages (`signs-classic/`), and the earlier canvas board files (`*.dc.html`, `canvas.json`) |

## Print specs

| Piece | Size | Stock / note |
|---|---|---|
| Window cling | approx. 20 × 42 in | **Measure the glass first.** Perforated window film (one-way vision) on the inside, so the shop can still see out. Artwork scales proportionally. Dark background, cream logo, red ball and Starter Set card. |
| Door poster | 22 × 28 in | Fits the black frame already on the door. The opening is about 21 × 26 in, so the edges tuck under the mat; nothing important sits in the outer inch. Matte stock, to cut glare under the acrylic. Cream with a red inset frame: "Fit. Drill. Coach." |
| Front-desk poster | 11 × 17 in | Acrylic sign holder at the Linn Lanes front desk. The services list. |
| Hours card | 8.5 × 11 in | Prints on an office printer: white paper, red only on the "By appointment" chips and the swoosh. |
| Door lettering | about 21 × 5.3 in | Two-colour cut vinyl, cream and red: the script and PRO SHOP in cream, the ball, swoosh and rules in red. The ball's finger holes are cut out, so the door shows through. Send the vendor `logos/logo-6-script-ball-light.svg` (outlines, no fonts needed) and the PNG as the colour guide. |

- **Ball red (#C8102E)** prints well in CMYK and is close to PMS 186 C. For vinyl, ask for a cherry or cardinal red and a cream or ivory film; for embroidery, ask for a deep red thread, since bright reds look pink on black twill.
- The PDFs have no bleed. Backgrounds are flat colours, so a printer can add 0.125 in by extending them.
- Every sign uses Barlow (a free Google Font, OFL) and Logo 6 as vector outlines, so the PDFs open the same anywhere.
- The phone number, hours and payments on the signs come from `source/site/build.py`, the same place as the website, so they always match.
- Earlier logos: the Logo 4 crest and Logo 5 monogram SVGs use live text. Convert the text to outlines before sending them to a sign or embroidery vendor.

## Confirm with Aaron before launch

- **Address:** 2250 S Main Rd, Lebanon, OR 97355, taken from web listings for Linn Lanes.
- **Phone:** 541-451-3900, the number printed on his door sign.
- **Hours:** taken from his posted hours sign.
- **Credentials:** "IBPSIA-certified" is from the certificate on the door. Storm VIP Shop Member 2025 is from the window decal. "Lifelong bowler" is from the brief.
- **Services list:** inferred from what's in the photos: drill press, VISE inserts and slugs, Bob Smith adhesives, sanding pads, Dexter heels and slide pads, cleaners. Check that he offers each one.
- **No prices anywhere, on purpose.** The copy says pricing is walked through at the fitting.
- **Photos of Aaron:** the home page and Meet Aaron page each have an empty photo slot for him ("Portrait of Aaron").
- **Copy is a draft.** Starter Set contents: custom ball, custom fitting, one-hour lesson, shoes, bag, cleaning kit, plus add-on one-hour sessions.

## Rebuilding

The scripts in `source/` need Python 3 with `opencv-python-headless`, `numpy` and `Pillow`, and Node with `playwright` (Chromium). Each script takes its input and output folders as arguments.

- `photos.py <raw-photos-dir> <out-dir>`: crops, blanks prices and color-grades the shop photos.
- `logos.py <boards-dir> <kit-dir>`: writes the 5 logo boards and the SVG marks.
- `signs_classic.py`: writes the four Classic signs and the door lettering as HTML pages in `source/signs-classic/`. It reads the phone, hours and payments from `site/build.py` and Logo 6 from `site/script-logo.json`.
- `render_signs.js [out-dir]`: renders those pages to `signage/` (default): a 2x PNG and a true-size PDF of each sign, and the transparent door-lettering PNG. It checks each sign for overflowing text. Run from the repo root.
- `composite.py <door-photo> signage <out-dir>`: places the Classic signs and door lettering into the door photo (`mockups/door-window-after.jpg`).
- `signs.py <boards-dir>`: writes the earlier volt-green sign boards (the canvas versions).
- `boards2.py <boards-dir>`: writes the door mockup board and the shop refresh board (`Shop-Refresh.dc.html`).
- `print_pdf.js` and `render_print.js`: PDF and 2x renders of the earlier canvas signs.
- `render_local.js <out-dir> <map.json> <boards...>`: renders canvas boards with their `/_blob/` photo ids mapped to local files (`map.json`: id → path, or a list of paths to try). `THEME=classic` (the default) recolours them to Classic red and Barlow; that is how `mockups/shop-cleanup-board.png` is made. `THEME=precision` keeps the original volt green.
- `render_boards.js`: preview renders.
- `build_site.py` then `site_thumbs.js`, both run from the repo root: rebuild the hub, galleries, `_redirects` and `404.html` (and the early homepages when `SHOW_ALTERNATIVES` is on), then the thumbnails. Run them again after changing any board.
- `site/make_images.py`: writes the 800 and 1600 px WebP photos in `assets/img/` from `photos/`.
- `site/build.py`: writes every page of each site listed in `PUBLISH` (now all of `classic/`, and only the opening page of `badge/`, which has `opening_only=True`). All copy, hours, services and FAQs live at the top of this one file, so a fact changes in one place, and the signs read them from here too.
- `site/og.js`: renders the social-share images and home-screen icons from `site/og.html` (default `DIRS=classic,badge`).
- `brand/badge_logo.py <Barlow-SemiBold.ttf> <Barlow-Bold.ttf>`: builds Logo 7, the Frame Badge (the five `logo-7-*.svg` files) and `site/badge-logo.json`, which the #4 header (and footer, once it has all its pages) draws from. Same requirements as `script_logo.py`. Then `THREE_DIR=... node source/brand/render.js mockups logo7` renders its board (`brand/logo7-board.html`).
- `brand/script_logo.py <Damion.ttf> <Barlow-Bold.ttf>`: builds Logo 6 (the four SVGs in `logos/`) and `site/script-logo.json`, which the Direction 3 header, footer, share image and cap embroidery all draw from. It needs `fonttools` and `uharfbuzz` (`pip install fonttools uharfbuzz`) and the two font files from Google Fonts (not kept in this repo).
- `brand/render.js <out-dir> [step ...]`: renders the brand mockups for Direction 3 (`classic`) and Direction 2 (`coach`), and the Logo 6 and Logo 7 boards (steps `logo6`, `logo7`): the sign (`brand/classic-sign.html` or `brand/sign.html`, HTML/CSS), the cap and the laptop (`brand/cap.html` and `brand/laptop.html`, three.js 3D scenes; `?brand=classic` and `?site=classic` switch them), then joins them into the board. Steps: `classic`, `coach`, or one part such as `classic-cap`; `hero` renders Direction 3's ball and lane art (`brand/hero.html`) into `assets/img/`; `logo6` renders the Logo 6 board. With no steps it does everything. Each laptop screen is a fresh capture of that site's `index.html`, so re-run it after changing the site. It needs three.js 0.170.0 installed somewhere (`npm install three@0.170.0` in any scratch folder, not in this repo) and its folder in `THREE_DIR`: `THREE_DIR=/path/to/node_modules/three node source/brand/render.js mockups`. Headless Chromium renders the 3D through its software GPU, so no graphics card is needed.

Full rebuild, from the repo root: `python3 -I source/site/make_images.py && python3 -I source/site/build.py && python3 -I source/build_site.py && node source/site/og.js && node source/site_thumbs.js`. To refresh the 3D art too, run `THREE_DIR=/path/to/node_modules/three node source/brand/render.js mockups` after `build_site.py` and before `og.js`: it renders Direction 3's hero art first (the share image and the laptop screen both use it), then the Logo 6 and Logo 7 boards and the brand mockups. Logos 6 and 7 only need `script_logo.py` or `badge_logo.py` again if a logo itself changes.

The client's original, unedited photos are **not** in this public repo. Some show price tags, and one shows a customer's name label. `photos.py` and `composite.py` need them as input, so keep them somewhere private.

The `*.dc.html` boards load photos from the canvas's uploaded `/_blob/...` URLs. Those only resolve inside the canvas, so swap in `photos/` paths to use the boards elsewhere.

## Turning the chosen direction into the live site

1. In `source/site/build.py`, keep only the chosen version in `PUBLISH` (if Aaron picks #4, set its `opening_only` to `False` so all eight pages are built, and keep `classic` in `THEMES` too, since #4 reuses its home page and stylesheet; it just isn't published). In the same file, remove the `concept-bar` block and the robots `noindex` line (also the `X-Robots-Tag` header in `netlify.toml`).
2. Set `SITE_URL` in `source/site/build.py` to the real address, so social-share images use absolute links.
3. **Forms:** in Netlify, turn on form detection (Site configuration → Forms), redeploy, then add an email notification to Aaron. Send a test request first.
4. Replace the "Portrait of Aaron" placeholder with a real photo from the launch shoot.
5. Confirm everything in the list above, plus the Starter Set wording, the services, and the booking-form note ("Aaron will get back to you to set a time").
6. Add real Google reviews only with permission; none are invented here on purpose.
7. Point the domain, then submit the site to Google Search Console and update the Google Business Profile link.

## About the shop refresh "after"

The ball-wall "after" is an illustration of the same fixtures in the same positions, not an edited photo. A real photo edit means removing the box stack and rebuilding the slatwall and counter behind it. That needs a generative tool such as Photoshop Generative Fill, which can use the illustration and checklist as its brief. The door mockup *is* photo-composited: real perspective, light and frame glare, with the tape scraps cloned out.
