"""Printed matter seen in the film: notebook page, book cover, screens, card. usage: textures.py <font dir> <out dir>"""
import sys, math, random; from PIL import Image, ImageDraw, ImageFont, ImageFilter
F, O = sys.argv[1]+'/', sys.argv[2]+'/'; ft = lambda n, s: ImageFont.truetype(F+n+'.ttf', s); r = random.Random(4)
# notebook page (portrait)
im = Image.new('RGB', (1400, 2000), (244, 240, 229)); d = ImageDraw.Draw(im)
for y in range(260, 1960, 92): d.line((0, y, 1400, y), (201, 205, 208), 3)
d.line((170, 0, 170, 2000), (222, 170, 160), 3); ink = (22, 32, 72); y = 176
for s in ('My plan', '1.  Spend less than I earn', '2.  Save first, every month', '3.  Emergency fund: 6 months', '4.  Read one book a month', '5.  Invest with a plan', '6.  Review every quarter'):
    d.text((200, y), s, ink, ft('caveat', 118 if s == 'My plan' else 100)); y += 184
d.line((200, 296, 520, 290), ink, 6); d.text((200, y), '7.  Be ', ink, ft('caveat', 100)); im.save(O+'note.png')
im = Image.new('RGB', (1400, 2000), (244, 240, 229)); d = ImageDraw.Draw(im)
for y in range(260, 1960, 92): d.line((0, y, 1400, y), (201, 205, 208), 3)
for i, (s, w) in enumerate((('Needs', .5), ('Savings', .2), ('Learning', .1), ('Investing', .2))): y = 360+i*276; d.text((150, y), s, ink, ft('caveat', 104)); d.rounded_rectangle((560, y+30, 1220, y+100), 12, None, ink, 5); [d.line((x, y+98, x+34, y+32), ink, 4) for x in range(566, int(560+660*w)-30, 22)]
im.save(O+'note2.png')
# book cover, 2:3
im = Image.new('RGB', (1200, 1800), (14, 26, 30)); d = ImageDraw.Draw(im); g = (212, 172, 104); d.rectangle((70, 70, 1130, 1730), None, g, 6); d.rectangle((92, 92, 1108, 1708), None, g, 2)
for i, s in enumerate(('THE', 'LONG', 'GAME')): d.text((600, 380+i*250), s, g, ft('dm', 150 if i == 0 else 250), anchor='mm')
d.line((420, 1060, 780, 1060), g, 4); [d.text((600, 1150+i*76), s, (228, 222, 206), ft('garamond', 60), anchor='mm') for i, s in enumerate(('A patient guide to', 'saving, learning', 'and investing'))]
pts = [(300+i*60, 1560-90*(i/10)**1.6-(6 if i % 2 else 0)) for i in range(11)]; d.line(pts, g, 7); im.save(O+'cover.png')
im = Image.new('RGB', (1200, 1800), (14, 26, 30)); d = ImageDraw.Draw(im); d.rectangle((70, 70, 1130, 1730), None, g, 6); [d.text((600, 640+i*100), s, (228, 222, 206), ft('garamond', 66), anchor='mm') for i, s in enumerate(('Wealth is not', 'what you show.', 'It is what you build,', 'one steady year', 'at a time.'))]; im.save(O+'back.png')
# desktop screen
W, H = 2400, 1350; im = Image.new('RGB', (W, H), (15, 19, 28)); d = ImageDraw.Draw(im); c1, c2, gr = (222, 184, 118), (104, 150, 214), (128, 138, 156); d.rectangle((0, 0, W, 96), (22, 27, 39)); d.text((60, 48), 'Business Review', (240, 238, 232), ft('interb', 44), anchor='lm'); d.text((W-60, 48), 'Illustrative data', gr, ft('inter', 32), anchor='rm')
def panel(x0, y0, x1, y1, t): d.rounded_rectangle((x0, y0, x1, y1), 20, (22, 27, 39)); d.text((x0+40, y0+54), t, (232, 230, 224), ft('interb', 40), anchor='lm')
panel(50, 140, 1560, 860, 'Revenue compared with plan'); [d.line((110, y, 1500, y), (44, 52, 68), 2) for y in range(290, 800, 125)]
a = [.30, .36, .33, .41, .39, .47, .44, .52, .50, .58, .55, .63]; b = [.32+.026*i for i in range(12)]; P = lambda v: [(130+i*122, 800-q*640) for i, q in enumerate(v)]; q = P(a); d.polygon(q+[(q[-1][0], 800), (q[0][0], 800)], (48, 44, 42)); pb = P(b); [d.line((pb[i], ((pb[i][0]+pb[i+1][0])/2, (pb[i][1]+pb[i+1][1])/2)), c2, 7) for i in range(11)]; d.line(q, c1, 10, 'curve'); [d.ellipse((x-11, y-11, x+11, y+11), c1) for x, y in q]
d.text((1130, 194), 'Actual', c1, ft('interb', 34), anchor='lm'); d.text((1330, 194), 'Plan', c2, ft('interb', 34), anchor='lm'); [d.text((130+i*122, 828), 'JFMAMJJASOND'[i], gr, ft('inter', 28), anchor='mm') for i in range(12)]
panel(1610, 140, 2350, 860, 'Where money goes'); cx, cy = 1980, 540; an = -90
for w, col in ((.42, c1), (.26, c2), (.2, (120, 176, 150)), (.12, (150, 120, 170))): d.pieslice((cx-220, cy-220, cx+220, cy+220), an+1.5, an+360*w-1.5, col); an += 360*w
d.ellipse((cx-130, cy-130, cx+130, cy+130), (22, 27, 39)); panel(50, 900, 1180, 1300, 'Costs by quarter'); panel(1230, 900, 2350, 1300, 'Next steps')
for i, h in enumerate((.62, .58, .6, .52, .5, .47, .49, .44)): d.rounded_rectangle((130+i*128, 1260-h*330, 205+i*128, 1260), 8, c2 if i % 2 else c1)
for i, s in enumerate(('Reduce debt', 'Improve the product', 'Reinvest with a plan')): d.rounded_rectangle((1280, 1030+i*82, 1320, 1070+i*82), 8, None, c1, 4); d.text((1350, 1050+i*82), s, (216, 218, 224), ft('inter', 38), anchor='lm')
im.save(O+'screen.png')
# payment terminal
for n, s, col in (('tap', 'TAP CARD', (225, 228, 235)), ('ok', 'APPROVED', (120, 226, 160))):
    im = Image.new('RGB', (600, 700), (10, 14, 22)); d = ImageDraw.Draw(im); d.text((300, 520), s, col, ft('interb', 84), anchor='mm')
    if n == 'tap': [d.arc((300-q, 250-q, 300+q, 250+q), -50, 50, col, 18) for q in (50, 100, 150)]
    else: d.ellipse((190, 130, 410, 350), None, col, 16); d.line((245, 245, 288, 290, 360, 200), col, 20, 'curve')
    im.save(O+n+'.png')
