"""Printed matter and screens for the four Shorts. usage: textures.py <font dir> <out dir> <product render.png> <rocketbox dir>"""
import sys, random; from PIL import Image, ImageDraw, ImageFont, ImageOps
F, O, PROD, RB = sys.argv[1]+'/', sys.argv[2]+'/', sys.argv[3], sys.argv[4]; ft = lambda n, s: ImageFont.truetype(F+n+'.ttf', s); ink = (22, 32, 72); W, H = 1400, 2000; r = random.Random(2); G = (212, 172, 104)
def page(lines=True, margin=True):
    im = Image.new('RGB', (W, H), (244, 240, 229)); d = ImageDraw.Draw(im)
    if lines: [d.line((0, y, W, y), (201, 205, 208), 3) for y in range(260, 1960, 92)]
    if margin: d.line((170, 0, 170, H), (222, 170, 160), 3)
    return im, d
C = lambda d, x, y, s, k=100: d.text((x, y), s, ink, ft('caveat', k))
# goals: B adds the underline under the key sentence
im, d = page(); C(d, 220, 60, 'Goals', 130); d.line((220, 205, 480, 198), ink, 6)
for i, s in enumerate(('1.  Know the numbers', '2.  Finish what I start', '3.  Build something', '     that lasts', '4.  One hour of study a day')): C(d, 220, 270+i*230-(i > 3)*46-(i == 3)*92, s, 112)
im.save(O+'goalsA.png'); [d.line([(330+j*22, 1000+(2.5 if j % 2 else -2)+q) for j in range(24)], ink, 9) for q in (0,)]; im.save(O+'goalsB.png')
# three daily goals: B adds the third; checkB adds the first tick
im, d = page(); C(d, 220, 60, 'Today', 130); d.line((220, 205, 470, 198), ink, 6)
def box(y): d.rounded_rectangle((225, y, 325, y+100), 12, None, ink, 7)
for i, s in enumerate(('Read ten pages', 'Walk 20 minutes')): box(330+i*270); C(d, 380, 310+i*270, s, 122)
box(870); im.save(O+'todayA.png'); C(d, 380, 850, 'Finish one task', 122); im.save(O+'todayB.png'); d.line((238, 385, 272, 425, 352, 300), (150, 104, 30), 20, 'curve'); im.save(O+'todayC.png')
im, d = page(); C(d, 160, 90, 'This week', 110); [C(d, 160, 330+i*184, s, 92) for i, s in enumerate(('Mon   done', 'Tue   done', 'Wed   done', 'Thu', 'Fri'))]; im.save(O+'week.png')
# monthly budget: B adds the last figure
im, d = page(); C(d, 210, 60, 'Monthly budget', 124); d.line((210, 205, 800, 198), ink, 6)
for i, (a, b) in enumerate((('Rent', '1,450'), ('Groceries', '420'), ('Transport', '180'), ('Savings', '600'), ('Left over', ''))): C(d, 220, 270+i*184, a, 106); C(d, 950, 270+i*184, b, 106)
im.save(O+'budgetA.png'); C(d, 950, 1006, '350', 112); d.ellipse((900, 1000, 1160, 1150), None, ink, 7); im.save(O+'budgetB.png')
# printed book page: B adds the gold highlight
T = ('The first habit is patience. A business grows the way a tree does: slowly, then visibly. Most people stop watering it during the slow part, because nothing seems to happen.', 'Small improvements, repeated daily, become a lasting advantage.', 'Write down what you learned this week. Keep the page short. A note you will read again is worth more than ten you will not. Ask what worked, what did not, and what you will change on Monday.')
for n in 'AB':
    im, d = page(False, False); d.text((W/2, 150), 'CHAPTER THREE', (90, 84, 74), ft('garamond', 52), anchor='mm'); d.text((W/2, 265), 'Learning That Lasts', (30, 28, 26), ft('dm', 96), anchor='mm'); y = 420; f = ft('garamond', 74)
    for k, t in enumerate(T):
        L, c = [], ''
        for w in t.split(): c, L = (c+' '+w, L) if f.getlength(c+' '+w) < 1080 else (w, L+[c])
        for s in L+[c]:
            if k == 1 and n == 'B': d.rounded_rectangle((140, y-6, 160+f.getlength(s)+14, y+86), 14, (247, 211, 118))
            d.text((150, y), s.strip(), (34, 31, 28), f); y += 98
        y += 46
    im.save(O+f'print{n}.png')
# month calendar: B is fully ticked; the shader reveals day by day
for n in 'AB':
    im = Image.new('RGB', (1800, 1500), (240, 236, 226)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1800, 210), (20, 20, 23)); d.text((900, 105), 'THIS MONTH', G, ft('cinzel', 104), anchor='mm')
    for c, s in enumerate('MTWTFSS'): d.text((129+c*257, 262), s, (110, 104, 94), ft('interb', 50), anchor='mm')
    for i in range(28):
        c, q = i % 7, i//7; x, y = c*257, 310+q*297; d.rectangle((x, y, x+257, y+297), None, (188, 182, 168), 4); d.text((x+24, y+18), str(i+1), (60, 57, 52), ft('interb', 54))
        if n == 'B': d.line((x+72, y+170, x+118, y+224, x+202, y+104), (176, 124, 40), 22, 'curve')
    im.save(O+f'cal{n}.png')
# progress wall: notes, finished projects, a timeline
def card(n, t, L, done=True):
    im = Image.new('RGB', (900, 1100), (242, 238, 228)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 900, 26), G); d.text((70, 90), t, (24, 24, 26), ft('dm', 92)); [(d.ellipse((74, 296+i*150, 116, 338+i*150), None, (150, 110, 40), 6), d.line((82, 316+i*150, 93, 330+i*150, 116, 298+i*150), (150, 110, 40), 9), d.text((150, 285+i*150), s, (52, 50, 48), ft('inter', 58))) for i, s in enumerate(L)]
    if done: d.rounded_rectangle((70, 930, 480, 1030), 50, (24, 24, 26)); d.text((275, 980), 'COMPLETED', G, ft('interb', 46), anchor='mm')
    im.save(O+n+'.png')
card('p1', 'Project One', ('Research', 'First draft', 'Review')); card('p2', 'Project Two', ('Plan', 'Build', 'Launch')); card('p3', 'Project Three', ('Listen', 'Improve', 'Repeat'))
# screens
im = Image.new('RGB', (2400, 1500), (246, 244, 240)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 2400, 130), (20, 20, 22)); d.text((90, 65), 'MAISON', G, ft('cinzel', 66), anchor='lm'); d.text((2310, 65), 'Watches    Bags    Cart (1)', (220, 218, 212), ft('inter', 42), anchor='rm')
P = Image.open(PROD).convert('RGB'); im.paste(ImageOps.fit(P, (1100, 1180)), (90, 220)); x = 1300
d.text((x, 330), 'Gold Chronograph', (24, 24, 26), ft('dm', 118)); d.text((x, 490), 'Limited edition', (120, 114, 104), ft('inter', 56)); d.text((x, 620), '$4,900', (24, 24, 26), ft('interb', 130)); d.text((x, 800), 'Only 2 left. Order today!', (170, 50, 40), ft('interb', 52)); d.rounded_rectangle((x, 930, x+920, 1090), 20, (24, 24, 26)); d.text((x+460, 1010), 'BUY NOW', G, ft('interb', 68), anchor='mm'); d.rounded_rectangle((x, 1130, x+920, 1290), 20, None, (24, 24, 26), 5); d.text((x+460, 1210), 'ADD TO CART', (24, 24, 26), ft('interb', 60), anchor='mm'); im.save(O+'shop.png')
im = Image.new('RGB', (900, 1900), (246, 244, 240)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 900, 190), (20, 20, 22)); d.text((450, 125), 'MAISON', G, ft('cinzel', 70), anchor='mm'); im.paste(ImageOps.fit(P, (820, 860)), (40, 230)); d.text((60, 1130), 'Gold Chronograph', (24, 24, 26), ft('dm', 92)); d.text((60, 1270), '$4,900', (24, 24, 26), ft('interb', 120)); d.rounded_rectangle((60, 1470, 840, 1640), 34, (24, 24, 26)); d.text((450, 1555), 'BUY NOW', G, ft('interb', 74), anchor='mm'); d.text((450, 1730), 'Only 2 left', (170, 50, 40), ft('interb', 54), anchor='mm'); im.save(O+'app.png')
im = Image.new('RGB', (900, 1900)); d = ImageDraw.Draw(im); [d.line((0, y, 900, y), (int(14+y/90), int(18+y/80), int(30+y/50))) for y in range(1900)]; d.text((450, 380), '6:42', (240, 238, 232), ft('inter', 230), anchor='mm'); d.text((450, 550), 'Saturday', (200, 200, 205), ft('inter', 62), anchor='mm')
for i in range(12): x, y = 90+(i % 4)*195, 1060+(i//4)*230; d.rounded_rectangle((x, y, x+135, y+135), 34, ((44, 58, 84), (70, 62, 48), (48, 66, 62), (66, 54, 74))[(i*5) % 4])
im.save(O+'home.png')
im = Image.new('RGB', (2400, 1500), (24, 27, 35)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 2400, 100), (34, 38, 48)); d.rectangle((0, 100, 460, 1500), (30, 34, 43)); d.rounded_rectangle((640, 180, 2220, 1500), 10, (246, 244, 239)); d.text((800, 280), 'Business Plan', (28, 28, 30), ft('dm', 120)); [d.rounded_rectangle((60, 190+i*90, 60+r.randint(180, 330), 214+i*90), 10, (80, 88, 106)) for i in range(12)]
for i in range(15): d.rounded_rectangle((800, 500+i*62, 800+(r.randint(1000, 1240) if i % 5 != 4 else 520), 520+i*62), 8, (150, 148, 144)) if i % 5 != 0 or i == 0 else d.text((800, 480+i*62), ('Product', 'Next steps')[i//5-1], (28, 28, 30), ft('interb', 50))
im.save(O+'doc.png')
for n, s in (('clock', '1:47'),): im = Image.new('RGB', (900, 380), (5, 4, 4)); d = ImageDraw.Draw(im); d.text((430, 190), s, (255, 150, 52), ft('interb', 270), anchor='mm'); d.text((800, 270), 'AM', (255, 150, 52), ft('interb', 80), anchor='mm'); im.save(O+n+'.png')
im = Image.new('RGB', (700, 260), (150, 160, 140)); ImageDraw.Draw(im).text((660, 135), '4,900', (24, 30, 26), ft('inter', 190), anchor='rm'); im.save(O+'calc.png')
im, d = page(); C(d, 220, 60, 'My rules', 124); d.line((220, 205, 640, 198), ink, 6); [C(d, 220, 270+i*184, s, 104) for i, s in enumerate(('Wait 24 hours', 'Check the budget', 'Need it or want it?', 'Then decide'))]; im.save(O+'plan.png')
# running kit: plain dark sportswear in place of the numbered football kit
T = RB+'/Assets/Avatars/Professions/Sports_Male_02/Textures/m301_body_color.tga'; im = Image.open(T).convert('RGB'); k = im.width/700; g = ImageOps.grayscale(im); d = ImageDraw.Draw(im); q = lambda *b: tuple(int(v*k) for v in b)
for b, c in ((q(0, 0, 700, 147), (17, 18, 21)), (q(180, 50, 520, 592), (38, 42, 50)), (q(0, 217, 184, 400), (30, 31, 34)), (q(516, 217, 700, 400), (30, 31, 34)), (q(186, 0, 246, 215), (17, 18, 21))): d.rectangle(b, c)
im.save(O+'runner.png')
