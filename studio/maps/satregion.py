"""Satellite map regions for the 'sat' shot (both channels; owner's reference video, 7 Dec 2026).
Source: NASA Blue Marble Next Generation, December 2004, 21600 x 10800 (public domain, NASA Earth Observatory),
split once into 4 x 2 tiles (python3 satregion.py split). A region is cut from the tiles, reprojected from plate carree to
Web Mercator (so d3.geoMercator overlays line up) and graded: a touch more contrast and saturation, sharpened.
  python3 satregion.py split
  python3 satregion.py region lon0 lon1 lat0 lat1 width out.jpg [night]
Used by make_doc.py: every sat shot gets photos/<story>/sat-<hash>.jpg covering its camera path."""
import os, sys, math
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, 'bluemarble-dec-21600.jpg'); TD = os.path.join(HERE, 'bmjun')   # June 2004 (summer greens), from NASA Blue Marble NG via github.com/j1Lib/v8thread (LFS)
W, H, TW, TH = 21600, 10800, 5400, 5400

def split():
    os.makedirs(TD, exist_ok=True); im = Image.open(SRC); im.load()
    for ty in range(2):
        for tx in range(4):
            im.crop((tx * TW, ty * TH, (tx + 1) * TW, (ty + 1) * TH)).save(os.path.join(TD, f'{tx}{ty}.jpg'), quality=93)
    print('tiles in', TD)

def crop_eq(x0, x1, y0, y1):
    """Pixel box of the plate carree world (x may wrap past 0/W)."""
    out = Image.new('RGB', (x1 - x0, y1 - y0))
    for ty in range(2):
        for tx in range(4):
            for wrap in (-W, 0, W):
                bx0, by0 = tx * TW + wrap, ty * TH
                ix0, iy0, ix1, iy1 = max(x0, bx0), max(y0, by0), min(x1, bx0 + TW), min(y1, by0 + TH)
                if ix0 >= ix1 or iy0 >= iy1: continue
                t = Image.open(os.path.join(TD, f'{tx}{ty}.jpg')).crop((ix0 - bx0, iy0 - by0, ix1 - bx0, iy1 - by0)); out.paste(t, (ix0 - x0, iy0 - y0))
    return out

def merc(lat): return math.log(math.tan(math.pi / 4 + math.radians(max(-85, min(85, lat))) / 2))

def region(lon0, lon1, lat0, lat1, width, out, night=False):
    lat0, lat1 = min(lat0, lat1), max(lat0, lat1)
    x0 = int(math.floor((lon0 + 180) / 360 * W)); x1 = int(math.ceil((lon1 + 180) / 360 * W))
    y0 = max(0, int(math.floor((90 - lat1) / 180 * H))); y1 = min(H, int(math.ceil((90 - lat0) / 180 * H)))
    eq = crop_eq(x0, x1, y0, y1)
    m0, m1 = merc(lat0), merc(lat1); height = max(2, int(round(width * (m1 - m0) / math.radians(lon1 - lon0))))
    eq = eq.resize((width, eq.height), Image.LANCZOS) if width != eq.width else eq
    a = np.asarray(eq); rows = np.arange(height)
    lat = np.degrees(2 * np.arctan(np.exp(m1 - (rows + .5) / height * (m1 - m0))) - np.pi / 2)   # top row = north
    src = np.clip(((90 - lat) / 180 * H - y0), 0, a.shape[0] - 1)
    r0 = np.floor(src).astype(int); r1 = np.minimum(r0 + 1, a.shape[0] - 1); f = (src - r0)[:, None, None]
    mer = (a[r0] * (1 - f) + a[r1] * f).astype(np.uint8)
    im = Image.fromarray(mer)
    # grade: a little punch so it reads like the reference (crisp, rich, not washed out)
    im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.22); im = ImageEnhance.Brightness(im).enhance(1.06)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
    if night: im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(.45)).enhance(.42)
    im.save(out, quality=90); return im.size

if __name__ == '__main__':
    if sys.argv[1] == 'split': split()
    else:
        a = sys.argv[2:]; print(region(float(a[0]), float(a[1]), float(a[2]), float(a[3]), int(a[4]), a[5], len(a) > 6 and a[6] == 'night'))
