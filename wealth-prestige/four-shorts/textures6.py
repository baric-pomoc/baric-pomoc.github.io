"""Screens and paper for the long film "Why Most People Will Never Become Wealthy". usage: textures6.py <font dir> <out dir>"""
import sys, math, random; from PIL import Image, ImageDraw, ImageFont, ImageFilter
F, O = sys.argv[1]+'/', sys.argv[2]+'/'; ft = lambda n, s: ImageFont.truetype(F+n+'.ttf', s); INK = (22, 32, 72); OFF = (240, 238, 232); G = (222, 180, 108); GR = (92, 208, 130)
im = Image.new('RGB', (2400, 1500), (15, 16, 19)); d = ImageDraw.Draw(im); d.text((110, 150), 'My investments', OFF, ft('dm', 130), anchor='lm'); d.text((110, 330), '$1,240,000', OFF, ft('interb', 200), anchor='lm'); d.text((2290, 330), '+ 7.4% this year', GR, ft('interb', 90), anchor='rm'); r = random.Random(4); P = []; y = 1180
for i in range(61): y += r.uniform(-38, 18)*(1.25 if i > 12 else .6); P.append((110+i*36.3, y))
m = Image.new('L', im.size); ImageDraw.Draw(m).polygon(P+[(P[-1][0], 1400), (110, 1400)], fill=255); g = Image.new('L', im.size); gd = ImageDraw.Draw(g); [gd.line((0, q, 2400, q), int(max(0, 120*(1-(q-450)/950)))) for q in range(450, 1400)]; im.paste(Image.new('RGB', im.size, G), (0, 0), Image.composite(g, Image.new('L', im.size), m)); d = ImageDraw.Draw(im); d.line(P, G, 12, 'curve'); d.ellipse((P[-1][0]-20, P[-1][1]-20, P[-1][0]+20, P[-1][1]+20), OFF); im.save(O+'folio.png')
def page(struck, lines, name, ul=False):
    im = Image.new('RGB', (1400, 2000), (244, 240, 229)); d = ImageDraw.Draw(im); [d.line((0, y, 1400, y), (205, 209, 212), 3) for y in range(260, 1960, 130)]; d.line((130, 0, 130, 2000), (222, 170, 160), 3); f = ft('caveat', 205)
    for s, y in lines: d.text((170, y), s, INK, f, anchor='ls')
    if struck: [d.line([(150+k*(1120-a*200)/24, y-52+10*math.sin(k*.7+y)) for k in range(25)], (186, 34, 24), 15, 'curve') for a, y in enumerate((510, 770))]
    if ul: d.line([(620+k*480/20, 1326+6*math.sin(k*.6)) for k in range(21)], (196, 140, 40), 16, 'curve')
    im.filter(ImageFilter.MinFilter(5)).save(O+name+'.png')
L = [('What can I', 510), ('afford to buy?', 770)]; page(0, L[:1], 'askA'); page(0, L, 'askB'); page(1, L+[('What can I', 1030)], 'bldA'); page(1, L+[('What can I', 1030), ('afford to build?', 1290)], 'bldB', True)
# small note and the last card in the wallet
im = Image.new('RGB', (1560, 660), (150, 164, 138)); d = ImageDraw.Draw(im); [d.rectangle((k, k, 1560-k, 660-k), None, (74, 96, 72), 5) for k in (18, 34, 60)]; d.ellipse((560, 110, 1000, 550), (176, 186, 160), (74, 96, 72), 8); d.text((780, 330), '1', (60, 84, 60), ft('dm', 360), anchor='mm'); [d.text((x, y), '1', (60, 84, 60), ft('interb', 120), anchor='mm') for x in (150, 1410) for y in (140, 520)]; im.save(O+'note1.png')
