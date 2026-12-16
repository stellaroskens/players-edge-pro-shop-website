# Players Edge Pro Shop: pitch kit

Live canvas, with 4 pages (homepages, logos, door & window ads, shop cleanup):
https://claude.ai/artifact/2Vtm8CE4XDszQC3Mpm9PJx

**Review site:** `index.html` is the hub. It leads with the **three full website directions** (Direction 3, Classic, first), then the Classic brand board, the four early homepages, the logos, signage and shop cleanup. Everything is plain static HTML, ready for Netlify (settings in `netlify.toml`), and it also opens straight from disk. Search engines are told not to index it.

**The three full sites.** Directions 1 and 2 grew from homepages A and C. Direction 3 is built from the red-ball brand board the client picked (red glossy ball, bold script "Players Edge", red swoosh, cream sign in a black frame, black cap, "Find your fit." homepage):

| | Direction 3 · Classic (`classic/`) | Direction 1 · Precision (`precision/`) | Direction 2 · Coach's Corner (`coach/`) |
|---|---|---|---|
| Look | Cream, black and ball red (#C8102E); bold italic Barlow headlines, a cream header with a red rule, dark hero and bands | Black, graphite, volt green; sharp corners, mono labels | Light gray, charcoal, amber; rounded cards, pill buttons |
| Logo | Logo 6, Script Ball | Logo 1, Edge Ball | Logo 2, Pocket Deck |
| Opening animation | The blurred lane and pins settle in, "Find your fit." rises, a red swoosh draws under "fit.", a glossy red ball rolls in from the right and stops on its reflection | Headline rises word by word, photo wipes open, hook line draws, Span/Pitch/Grip callouts pop in, ball rolls in, service ticker | Headline rises word by word, amber underline draws under "Perfect.", three photos are dealt in, spinning "1:1" badge |

Each has 7 pages plus a thank-you page: Home, Starter Set, Lessons, Services, Gear guide, Meet Aaron, Visit & book. Shared features:

- **Starter Set builder:** mark shoes or a bag as "already have", add extra one-on-one hours, then "Request this set" opens the booking form already filled in.
- **Booking form** (Netlify Forms, with a spam honeypot): what they need, name, phone, optional email, experience, days that work, notes. Service links pre-select the right option.
- **Live "open now" status** from the posted hours, in shop time (Pacific), with today's row highlighted.
- **Click-to-load map:** nothing loads from Google until the visitor clicks.
- Mobile menu, sticky header, scroll reveals, and every animation switched off for visitors who ask for reduced motion.
- SEO and sharing basics: unique titles and descriptions, LocalBusiness structured data with hours, social-share images, home-screen icons.
- Checked on every page at desktop and phone sizes: no console errors, no broken images, no sideways scrolling, and no automated accessibility (axe) violations, including colour contrast.
- A "Design concept" bar at the top of every page switches to the same page in the other two directions.

Short links on Netlify, set in `_redirects`: `/3`, `/1` and `/2` open the three full sites. `/a`, `/b`, `/c` and `/d` open the four early homepages. `/brand` opens the Classic sign, cap and laptop mockups (the earlier Coach's Corner set is further down the same page). `/logo`, `/signs` and `/shop` open the other pages. For example, `your-site.netlify.app/1`. The short links only work on Netlify, not when the files are opened from disk. A branded `404.html` catches mistyped links.

| Folder | What's in it |
|---|---|
| `classic/`, `precision/`, `coach/` | The three full sites: 8 pages each plus that direction's `theme.css` |
| `assets/` | Shared `css/base.css` and `js/site.js`, WebP photos (`img/`, plus Direction 3's rendered ball and lane art, `classic-ball-*.webp` and `classic-lane-*.webp`), social-share images (`og/`), home-screen icons (`icons/`) |
| `concepts/` | The review site's pages: homepages A–D, logos, signage, shop cleanup, the brand boards, and thumbnails |
| `photos/` | 9 web-ready shop photos: cropped, prices blanked, graded to the gray/black palette |
| `logos/` | 6 logo boards (PNG @2x) and the marks as SVG. Logo 6 (Script Ball) has four: full colour for light backgrounds, a cream version for dark ones, one colour, and the ball mark on its own. All Logo 6 lettering is outlines, so the files need no fonts |
| `signage/` | 4 print PDFs at true size (vector, fonts embedded), PNG previews, door vinyl artwork |
| `mockups/` | Door & window before/after photo, shop-cleanup board, the Classic brand board (`classic-brand-board.jpg`) and its three parts (sign, cap, laptop), and the earlier Coach's Corner set (`coach-brand-*.jpg`) |
| `source/` | Canvas board files (`*.dc.html`, `canvas.json`) and the scripts that built the photos, logos, signs and mockup |

## Print specs

| Piece | Size | Stock / note |
|---|---|---|
| Window cling | approx. 20 × 42 in | **Measure the glass first.** Perforated window film (one-way vision) on the inside, so the shop can still see out. Artwork scales proportionally. |
| Door poster | 22 × 28 in | Fits the black frame already on the door. The opening is about 21 × 26 in, so the edges tuck under the mat. Matte stock, to cut glare under the acrylic. |
| Front-desk poster | 11 × 17 in | Acrylic sign holder at the Linn Lanes front desk |
| Hours card | 8.5 × 11 in | Office-printer friendly: white background, accent only on the bar and chips |
| Door lettering | about 21 in wide | Cut vinyl, light gray/silver with the accent stripe. The ball's finger holes are cut out, so the door shows through. |

- **Volt green (#C6F432) is brighter than CMYK can print.** Ask the printer for a proof or a fluorescent ink, or it will come out olive.
- The PDFs have no bleed. Backgrounds are flat colors, so a printer can add 0.125 in by extending them.
- Fonts are all free Google Fonts (OFL): Space Grotesk, Inter, JetBrains Mono, and Barlow for Direction 3. The logos also use Bricolage Grotesque, Barlow Condensed and Unbounded; Logo 6's script is Damion, thickened, with PRO SHOP in Barlow Bold.
- **Ball red (#C8102E)** prints well in CMYK and is close to PMS 186 C. For embroidery, ask for a deep red thread; bright reds look pink on black twill.
- The Logo 4 crest and Logo 5 monogram SVGs use live text. Convert the text to outlines before sending them to a sign or embroidery vendor.

## Confirm with Aaron before launch

- **Address:** 2250 S Main Rd, Lebanon, OR 97355, taken from web listings for Linn Lanes.
- **Phone:** 541-451-3900, the number printed on his door sign.
- **Hours:** taken from his posted hours sign.
- **Credentials:** "IBPSIA-certified" is from the certificate on the door. Storm VIP Shop Member 2025 is from the window decal. "Lifelong bowler" is from the brief.
- **Services list:** inferred from what's in the photos: drill press, VISE inserts and slugs, Bob Smith adhesives, sanding pads, Dexter heels and slide pads, cleaners. Check that he offers each one.
- **No prices anywhere, on purpose.** The copy says pricing is walked through at the fitting.
- **Photos of Aaron:** every homepage has an empty photo slot for him.
- **Copy is a draft.** Starter Set contents: custom ball, custom fitting, one-hour lesson, shoes, bag, cleaning kit, plus add-on one-hour sessions.

## Rebuilding

The scripts in `source/` need Python 3 with `opencv-python-headless`, `numpy` and `Pillow`, and Node with `playwright` (Chromium). Each script takes its input and output folders as arguments.

- `photos.py <raw-photos-dir> <out-dir>`: crops, blanks prices and color-grades the shop photos.
- `logos.py <boards-dir> <kit-dir>`: writes the 5 logo boards and the SVG marks.
- `signs.py <boards-dir>`: writes the 4 sign boards.
- `boards2.py <boards-dir>`: writes the door mockup board and the shop-cleanup board.
- `print_pdf.js <out-dir> "<board>:<width-in>:<height-in>" ...`: exports true-size vector PDFs.
- `render_print.js <out-dir> <boards...>`: renders the signs at 2x and the door vinyl (`door-vinyl.html`).
- `composite.py <door-photo> <render-dir> <out-dir>`: places the signs into the door photo.
- `render_boards.js` and `render_local.js`: preview renders.
- `build_site.py` then `site_thumbs.js`, both run from the repo root: rebuild the hub, early homepages, galleries, `_redirects` and `404.html`, then the thumbnails. Run them again after changing any board.
- `site/make_images.py`: writes the 800 and 1600 px WebP photos in `assets/img/` from `photos/`.
- `site/build.py`: writes every page of `classic/`, `precision/` and `coach/`. All copy, hours, services and FAQs live at the top of this one file, so a fact changes in one place.
- `site/og.js`: renders the social-share images and home-screen icons from `site/og.html`.
- `brand/script_logo.py <Damion.ttf> <Barlow-Bold.ttf>`: builds Logo 6 (the four SVGs in `logos/`) and `site/script-logo.json`, which the Direction 3 header, footer, share image and cap embroidery all draw from. It needs `fonttools` and `uharfbuzz` (`pip install fonttools uharfbuzz`) and the two font files from Google Fonts (not kept in this repo).
- `brand/render.js <out-dir> [step ...]`: renders the brand mockups for Direction 3 (`classic`) and Direction 2 (`coach`): the sign (`brand/classic-sign.html` or `brand/sign.html`, HTML/CSS), the cap and the laptop (`brand/cap.html` and `brand/laptop.html`, three.js 3D scenes; `?brand=classic` and `?site=classic` switch them), then joins them into the board. Steps: `classic`, `coach`, or one part such as `classic-cap`; `hero` renders Direction 3's ball and lane art (`brand/hero.html`) into `assets/img/`; `logo6` renders the Logo 6 board. With no steps it does everything. Each laptop screen is a fresh capture of that site's `index.html`, so re-run it after changing the site. It needs three.js 0.170.0 installed somewhere (`npm install three@0.170.0` in any scratch folder, not in this repo) and its folder in `THREE_DIR`: `THREE_DIR=/path/to/node_modules/three node source/brand/render.js mockups`. Headless Chromium renders the 3D through its software GPU, so no graphics card is needed.

Full rebuild, from the repo root: `python3 -I source/site/make_images.py && python3 -I source/site/build.py && python3 -I source/build_site.py && node source/site/og.js && node source/site_thumbs.js`. To refresh the 3D art too, run `THREE_DIR=/path/to/node_modules/three node source/brand/render.js mockups` after `build_site.py` and before `og.js`: it renders Direction 3's hero art first (the share image and the laptop screen both use it), then the Logo 6 board and the brand mockups. Logo 6 only needs `script_logo.py` again if the logo itself changes.

The client's original, unedited photos are **not** in this public repo. Some show price tags, and one shows a customer's name label. `photos.py` and `composite.py` need them as input, so keep them somewhere private.

The `*.dc.html` boards load photos from the canvas's uploaded `/_blob/...` URLs. Those only resolve inside the canvas, so swap in `photos/` paths to use the boards elsewhere.

## Turning the chosen direction into the live site

1. Delete the other directions' folders and remove them from `THEMES` in `source/site/build.py`. In the same file, remove the `concept-bar` block and the robots `noindex` line (also the `X-Robots-Tag` header in `netlify.toml`).
2. Set `SITE_URL` in `source/site/build.py` to the real address, so social-share images use absolute links.
3. **Forms:** in Netlify, turn on form detection (Site configuration → Forms), redeploy, then add an email notification to Aaron. Send a test request first.
4. Replace the "Portrait of Aaron" placeholder with a real photo from the launch shoot.
5. Confirm everything in the list above, plus the Starter Set wording, the services, and the booking-form note ("Aaron will get back to you to set a time").
6. Add real Google reviews only with permission; none are invented here on purpose.
7. Point the domain, then submit the site to Google Search Console and update the Google Business Profile link.

## About the shop-cleanup "after"

The ball-wall "after" is an illustration of the same fixtures in the same positions, not an edited photo. A real photo edit means removing the box stack and rebuilding the slatwall and counter behind it. That needs a generative tool such as Photoshop Generative Fill, which can use the illustration and checklist as its brief. The door mockup *is* photo-composited: real perspective, light and frame glare, with the tape scraps cloned out.
