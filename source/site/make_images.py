# Responsive WebP versions of the web photos (800w and 1600w) + a sizes.json the site build reads.
# usage (from the repo root): python3 -I source/site/make_images.py
import os, json
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'photos')
OUT = os.path.join(ROOT, 'assets', 'img')
os.makedirs(OUT, exist_ok=True)

sizes = {}
for f in sorted(os.listdir(SRC)):
    if not f.endswith('.jpg'):
        continue
    name = f[:-4]
    im = Image.open(os.path.join(SRC, f)).convert('RGB')
    sizes[name] = list(im.size)
    for w in (800, 1600):
        if im.width < w:
            w = im.width
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(os.path.join(OUT, f'{name}-{w if w in (800, 1600) else 1600}.webp'), 'WEBP', quality=78, method=6)
json.dump(sizes, open(os.path.join(OUT, 'sizes.json'), 'w'), indent=1)
print(json.dumps(sizes))
