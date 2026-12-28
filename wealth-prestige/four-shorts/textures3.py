"""Screens and paper for video 6, 'A Bigger Paycheck Doesn't Make You Rich'. usage: textures3.py <font dir> <out dir>. Numbers throughout: income 5,000 to 6,500; spending 4,800 to 6,280 (+640 car, +260 shopping, +580 apartment); left 200 to 220. The plan: 1,500 = 600 savings + 400 investing + 300 goals + 200 fun."""
import sys; from PIL import Image, ImageDraw, ImageFont
F, O = sys.argv[1]+'/', sys.argv[2]+'/'; ft = lambda n, s: ImageFont.truetype(F+n+'.ttf', s); G = (222, 180, 108); INK = (22, 32, 72); OFF = (244, 242, 236); GR = (22, 128, 66)
im = Image.new('RGB', (1500, 900), (12, 92, 46)); d = ImageDraw.Draw(im); [d.line((0, y, 1500, y), (int(16-6*y/900), int(124-56*y/900), int(62-28*y/900))) for y in range(900)]
d.ellipse((90, 90, 270, 270), OFF); d.line((180, 226, 180, 136), GR, 22); d.line((140, 176, 180, 134, 220, 176), GR, 22, 'curve'); d.text((320, 180), 'SALARY', OFF, ft('interb', 128), anchor='lm'); d.text((90, 390), 'INCREASED!', OFF, ft('interb', 208), anchor='lm'); d.line((90, 560, 1410, 560), (90, 170, 116), 4); d.text((90, 700), '$5,000', (178, 220, 192), ft('inter', 128), anchor='lm'); d.text((1410, 700), '$6,500', OFF, ft('interb', 176), anchor='rm'); d.line((640, 704, 740, 704), (178, 220, 192), 12); d.line((708, 672, 742, 704, 708, 736), (178, 220, 192), 12, 'curve'); im.save(O+'raise.png')
for k, (a, b, c) in enumerate((('CAR', '$640', 'Monthly payment'), ('SHOPPING', '$260', 'This month'), ('APARTMENT', '$580', 'Extra rent'))):
    im = Image.new('RGB', (1200, 800), (240, 237, 229)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1200, 26), (190, 44, 28)); d.text((80, 150), a, (30, 30, 32), ft('interb', 118), anchor='lm'); d.text((80, 262), c, (112, 106, 98), ft('inter', 62), anchor='lm'); d.line((80, 350, 1120, 350), (200, 195, 184), 5); d.text((1120, 540), '+ '+b, (176, 34, 20), ft('interb', 250), anchor='rm'); d.text((80, 720), 'New expense', (112, 106, 98), ft('inter', 58), anchor='lm'); im.save(O+f'slip{k}.png')
def page():
    im = Image.new('RGB', (1400, 2000), (244, 240, 229)); d = ImageDraw.Draw(im); [d.line((0, y, 1400, y), (201, 205, 208), 3) for y in range(260, 1960, 92)]; d.line((170, 0, 170, 2000), (222, 170, 160), 3); return im, d
C = lambda d, x, y, s, k=106: d.text((x, y), s, INK, ft('caveat', k)); im, d = page(); C(d, 210, 60, 'The extra money', 124); d.line((210, 205, 900, 198), INK, 6)
for i, (a, b) in enumerate((('My raise', '1,500'), ('Fun', '200'), ('Goals', '300'), ('Investing', '400'), ('Savings', ''))): C(d, 220, 270+i*184, a, 112 if i == 4 else 106); b and C(d, 950, 270+i*184, b)
im.save(O+'extraA.png'); C(d, 985, 1002, '600', 118); d.ellipse((890, 992, 1200, 1156), None, INK, 8); im.save(O+'extraB.png')
# dashboard glass behind the bars
im = Image.new('RGB', (2400, 2000), (5, 5, 6)); d = ImageDraw.Draw(im); d.rounded_rectangle((8, 8, 2391, 1991), 60, (15, 14, 15), (120, 92, 52), 5)
for i in range(8): y = 1880-i*220; d.line((110, y, 2290, y), (44, 41, 38), 4)
im.save(O+'dashwall.png')
