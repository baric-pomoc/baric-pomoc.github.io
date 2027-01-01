"""Thumbnail (1280x720). usage: thumbnail.py <picture> <fonts dir> <out.jpg>"""
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, fd, out = sys.argv[1:]; W, H = 1280, 720
im = cv2.imread(src); h, w = im.shape[:2]; cw = int(w*.60); ch = cw*9//16; y = int(h*.17); im = cv2.resize(im[y:y+ch, 0:cw], (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
X, Y = np.meshgrid(np.arange(W), np.arange(H))
# evening grade: darker and cooler surroundings, warm light on the person
k = np.exp(-(((X-960)/270)**2+((Y-330)/330)**2)); dark = (im**1.5)*np.array([.34, .24, .17]); lit = im**1.08*np.array([.95, .99, 1.06]); x = dark*(1-k[..., None])+lit*k[..., None]
x *= (1-.72*np.clip((720-X)/420, 0, 1))[..., None]
P = Image.fromarray((np.clip(x, 0, 1)[..., ::-1]*255).astype(np.uint8))
def words(t, x, y, size, col, font='interb'):
    f = ImageFont.truetype(f'{fd}/{font}.ttf', size); m = Image.new('L', (W, H)); ImageDraw.Draw(m).text((x, y), t, 255, f, 'ls')
    sh = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(7)); P.paste((0, 0, 0), (0, 0), sh.point(lambda v: min(255, int(v*1.5))))
    b = m.getbbox(); g = np.zeros((H, W, 3), np.float32); a, c = np.array(col[0], np.float32), np.array(col[1], np.float32); q = np.clip((Y-b[1])/(b[3]-b[1]), 0, 1)[..., None]; g[:] = a*(1-q)+c*q
    P.paste(Image.fromarray(g.astype(np.uint8)), (0, 0), m); return b
WH = ((255, 255, 255), (232, 228, 220)); GO = ((255, 226, 150), (214, 160, 62)); RE = ((255, 92, 74), (214, 34, 28))
print(words("YOU’RE THINKING", 56, 178, 76, WH), words('ABOUT', 56, 282, 76, WH), words('MONEY', 50, 442, 168, GO), words('WRONG', 50, 612, 168, RE))
d = ImageDraw.Draw(P); d.rectangle((0, 0, W-1, H-1), outline=(214, 172, 92), width=7); P.save(out, quality=93); print(P.size)
