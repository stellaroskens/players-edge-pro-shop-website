# Players Edge Pro Shop: pitch kit

Live canvas, with 4 pages (homepages, logos, door & window ads, shop cleanup):
https://claude.ai/artifact/2Vtm8CE4XDszQC3Mpm9PJx

**Review site:** `index.html` plus `concepts/` is a plain static site showing all four homepages as real, animated web pages, with the logos, signage and shop cleanup. It's ready for Netlify (settings in `netlify.toml`) and also opens straight from disk. Search engines are told not to index it.

Short links on Netlify, set in `_redirects`: `/a`, `/b`, `/c` and `/d` open the four homepages. `/logo`, `/signs` and `/shop` open the other pages. For example, `your-site.netlify.app/a`. The short links only work on Netlify, not when the files are opened from disk.

| Folder | What's in it |
|---|---|
| `concepts/` | The review site's pages: homepages A–D, logos, signage, shop cleanup, and homepage thumbnails |
| `photos/` | 9 web-ready shop photos: cropped, prices blanked, graded to the gray/black palette |
| `logos/` | 5 logo boards (PNG @2x) and the 5 marks as SVG |
| `signage/` | 4 print PDFs at true size (vector, fonts embedded), PNG previews, door vinyl artwork |
| `mockups/` | Door & window before/after photo, shop-cleanup board |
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
- Fonts are all free Google Fonts (OFL): Space Grotesk, Inter, JetBrains Mono. The logos also use Bricolage Grotesque, Barlow Condensed and Unbounded.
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
- `build_site.py` then `site_thumbs.js`, both run from the repo root: rebuild the review site from the canvas boards. Run them again after changing any board.

The client's original, unedited photos are **not** in this public repo. Some show price tags, and one shows a customer's name label. `photos.py` and `composite.py` need them as input, so keep them somewhere private.

The `*.dc.html` boards load photos from the canvas's uploaded `/_blob/...` URLs. Those only resolve inside the canvas, so swap in `photos/` paths to use the boards elsewhere.

## About the shop-cleanup "after"

The ball-wall "after" is an illustration of the same fixtures in the same positions, not an edited photo. A real photo edit means removing the box stack and rebuilding the slatwall and counter behind it. That needs a generative tool such as Photoshop Generative Fill, which can use the illustration and checklist as its brief. The door mockup *is* photo-composited: real perspective, light and frame glare, with the tape scraps cloned out.
