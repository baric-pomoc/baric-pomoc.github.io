"""Screens and paper for Shorts 7-11. usage: textures4.py <font dir> <out dir>"""
import sys; from PIL import Image, ImageDraw, ImageFont, ImageFilter
F, O = sys.argv[1]+'/', sys.argv[2]+'/'; ft = lambda n, s: ImageFont.truetype(F+n+'.ttf', s); G = (222, 180, 108); INK = (22, 32, 72); RED = (214, 52, 34); OFF = (240, 238, 232); GY = (164, 162, 158); GR = (22, 140, 70)
def screen(a=(16, 15, 17), b=(44, 32, 22), glow=(120, 80, 36)):
    im = Image.new('RGB', (900, 1900)); d = ImageDraw.Draw(im); [d.line((0, y, 900, y), tuple(int(p+(q-p)*y/1900) for p, q in zip(a, b))) for y in range(1900)]; g = Image.new('RGB', im.size); ImageDraw.Draw(g).ellipse((150, 1250, 1300, 2300), glow); im = Image.blend(im, g.filter(ImageFilter.GaussianBlur(190)), .45); return im, ImageDraw.Draw(im)
# 7: the salary lands
im, d = screen(); d.rounded_rectangle((30, 90, 870, 730), 70, (18, 132, 66)); d.ellipse((350, 150, 550, 350), OFF); d.line((450, 300, 450, 202), GR, 26); d.line((406, 248, 450, 200, 494, 248), GR, 26, 'curve'); d.text((450, 412), 'SALARY RECEIVED', OFF, ft('interb', 86), anchor='mm'); d.text((450, 560), '+$8,000', OFF, ft('interb', 208), anchor='mm'); d.text((450, 1250), '9:00', OFF, ft('inter', 190), anchor='mm'); im.save(O+'salary.png')
def page(title):
    im = Image.new('RGB', (1400, 2000), (244, 240, 229)); d = ImageDraw.Draw(im); [d.line((0, y, 1400, y), (201, 205, 208), 3) for y in range(260, 1960, 92)]; d.line((170, 0, 170, 2000), (222, 170, 160), 3); C = lambda x, y, s, k=106: d.text((x, y), s, INK, ft('caveat', k)); C(210, 60, title, 124); d.line((210, 205, 960, 198), INK, 6); return im, d, C
im, d, C = page('My wealth plan')
for i, (a, b) in enumerate((('Save', '1,000 / mo'), ('Invest', '800 / mo'), ('Own a home', '5 yrs'), ('Grow it', '20 yrs'))): C(220, 270+i*184, a, 118); C(800, 270+i*184, b, 104); d.line((60, 330+i*184, 90, 362+i*184, 142, 290+i*184), (150, 104, 30), 10, 'curve')
im.save(O+'wplan.png')
# 8: small payments on the lock screen
im, d = screen(); d.text((450, 210), '8:42', OFF, ft('inter', 200), anchor='mm')
for i, (a, b, c) in enumerate((('Streaming', '−$14.99', (196, 52, 40)), ('App plan', '−$9.99', (86, 92, 150)), ('Delivery fee', '−$5.99', (190, 120, 40)), ('Service plan', '−$12.99', (50, 120, 90)), ('Storage', '−$2.99', (90, 90, 96)))):
    y = 400+i*236; d.rounded_rectangle((36, y, 864, y+206), 48, (222, 218, 210)); d.rounded_rectangle((70, y+48, 180, y+158), 28, c); d.text((212, y+103), a, (24, 24, 26), ft('interb', 66), anchor='lm'); d.text((834, y+103), b, (168, 20, 8), ft('interb', 68), anchor='rm')
im.save(O+'lock8.png')
# 9: shop screen, bill
im, d = screen((236, 232, 224), (222, 216, 206), (210, 180, 140)); d.text((450, 130), 'ATELIER', (30, 28, 26), ft('cinzel', 96), anchor='mm')
for i in range(3): y = 230+i*540; d.rounded_rectangle((50, y, 850, y+500), 40, (28, 26, 26)); d.ellipse((330, y+90, 570, y+330), None, G, 34); d.text((100, y+430), ('Gold Watch', 'Gold Ring', 'Bracelet')[i], OFF, ft('interb', 56), anchor='lm'); d.text((800, y+430), ('$2,400', '$1,150', '$890')[i], G, ft('interb', 56), anchor='rm')
im.save(O+'shop9.png')
im = Image.new('RGB', (1500, 1000), (240, 237, 229)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1500, 34), (190, 44, 28)); d.text((100, 190), 'PAYMENT DUE', (176, 34, 20), ft('interb', 150), anchor='lm'); d.text((100, 330), 'Gold watch', (90, 86, 80), ft('inter', 84), anchor='lm'); d.line((100, 430, 1400, 430), (200, 195, 184), 6); d.text((1400, 670), '$2,400', (30, 30, 32), ft('interb', 330), anchor='rm'); d.text((100, 900), 'Due now', (112, 106, 98), ft('inter', 76), anchor='lm'); im.save(O+'bill9.png')
# 10: code, project, practice page, job board
im = Image.new('RGB', (2400, 1354), (17, 18, 22)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 2400, 84), (28, 29, 34)); [d.ellipse((40+i*54, 28, 70+i*54, 58), c) for i, c in enumerate(((220, 88, 74), (226, 184, 110), (92, 190, 120)))]; d.text((1200, 44), 'project', GY, ft('inter', 44), anchor='mm'); r = __import__('random').Random(4); P = ((222, 180, 108), (120, 176, 220), (206, 120, 96), (150, 200, 140), (210, 208, 202)); ind = 0
for i in range(19):
    y = 140+i*62; d.text((90, y), str(i+1), (80, 80, 88), ft('inter', 36), anchor='rm'); ind = max(0, min(4, ind+r.choice((-1, 0, 0, 1, 1)))); x = 140+ind*70
    for _ in range(r.randint(2, 5)): w = r.randint(70, 300); (x+w < 1560) and d.rounded_rectangle((x, y-13, x+w, y+13), 13, r.choice(P)); x += w+26
d.rounded_rectangle((1660, 130, 2330, 1290), 40, (32, 33, 39)); d.text((1995, 220), 'Preview', OFF, ft('interb', 60), anchor='mm'); d.rounded_rectangle((1730, 300, 2260, 620), 30, G); [d.rounded_rectangle((1730, 670+i*150, 2260, 790+i*150), 26, (58, 60, 68)) for i in range(3)]; d.rounded_rectangle((1730, 1140, 2260, 1240), 50, (60, 170, 104)); im.save(O+'code10.png')
im = Image.new('RGB', (2400, 1415), (22, 22, 26)); d = ImageDraw.Draw(im); d.text((120, 170), 'Problem solved', OFF, ft('dm', 170), anchor='lm'); d.text((120, 320), 'Client project', G, ft('inter', 76), anchor='lm')
for i, h in enumerate((150, 230, 330, 470, 640)): x = 130+i*200; d.rounded_rectangle((x, 1240-h, x+140, 1240), 24, tuple(int(a+(b-a)*i/4) for a, b in zip((110, 96, 72), G)))
d.line((110, 1262, 1130, 1262), (90, 88, 86), 5)
for i, (a, b) in enumerate((('Time saved', '12 h / week'), ('Happy customers', '+38%'), ('Delivered', 'On time'))): y = 420+i*285; d.rounded_rectangle((1270, y, 2290, y+245), 40, (36, 36, 42)); d.ellipse((1330, y+70, 1430, y+170), (60, 170, 104)); d.line((1354, y+122, 1374, y+144, 1408, y+98), OFF, 14, 'curve'); d.text((1480, y+76), a, GY, ft('inter', 62), anchor='lm'); d.text((1480, y+165), b, OFF, ft('interb', 92), anchor='lm')
im.save(O+'proj10.png')
im, d, C = page('One skill')
for i, (a, b) in enumerate((('Learn', 'done'), ('Practice', 'daily'), ('Build it', 'small'), ('Fix it', 'again'), ('Day', ''))): C(220, 270+i*184, a, 112); b and C(860, 270+i*184, b)
im.save(O+'pracA.png'); C(950, 1002, '30', 124); d.ellipse((890, 992, 1200, 1156), None, INK, 8); im.save(O+'pracB.png')
im = Image.new('RGB', (2400, 1500), (20, 20, 23)); d = ImageDraw.Draw(im); d.text((130, 140), 'Opportunities', OFF, ft('dm', 130), anchor='lm'); [d.rounded_rectangle((130, 300+i*380, 2270, 630+i*380), 40, (36, 36, 42)) for i in range(3)]; im.save(O+'jobs10.png')
# 11: the feed, my goals
im, d = screen((14, 14, 16), (24, 20, 18)); d.text((60, 110), 'Feed', OFF, ft('dm', 110), anchor='lm')
for i, (c, t) in enumerate((((150, 92, 40), 'New car day'), ((60, 90, 120), 'Weekend in style'), ((120, 50, 50), 'Living my best life'))): y = 210+i*580; d.rounded_rectangle((36, y, 864, y+430), 36, c); d.pieslice((150, y+120, 750, y+720), 180, 360, tuple(int(q*.5) for q in c)); d.ellipse((620, y+50, 730, y+160), (250, 214, 150)); d.text((60, y+490), t, OFF, ft('interb', 56), anchor='lm'); d.text((840, y+490), ('12K', '8.4K', '21K')[i], (236, 90, 84), ft('interb', 56), anchor='rm')
im.save(O+'feed11.png')
im, d, C = page('My own goals')
for i, (a, b) in enumerate((('No debt', 'by June'), ('Safety fund', '6 months'), ('Family trip', 'summer'), ('Own home', '5 years'), ('Peace of mind', ''))): C(220, 270+i*184, a, 118); b and C(850, 270+i*184, b, 104); d.line((60, 330+i*184, 90, 362+i*184, 142, 290+i*184), (150, 104, 30), 10, 'curve')
from PIL import ImageFilter; im.filter(ImageFilter.MinFilter(7)).save(O+'goals11.png')
