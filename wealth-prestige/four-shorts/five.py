"""Data of Shorts 7-11 (18 s each): narration, score, titles and cuts, read by audio.py and edit.py.
7 Your Income Isn't Your Wealth | 8 The Silent Money Leak | 9 Your Brain Wants You to Spend | 10 One Skill | 11 Stop Comparing"""
VO = {7: [("A high income doesn't automatically make you wealthy.", 1.0, [(.06, [['A *high income*', "doesn't automatically"], ['make you *wealthy*.']])]),
          ('What matters is what you keep,', .88, [(3.32, [['What matters is'], ['*what you keep*,']])]),
          ('what you own,', .84, [(7.10, [['what you *own*,']])]), ('and what you build over time.', .84, [(8.75, [['and what you *build*', 'over time.']])]),
          ('Stop measuring success by your paycheck.', .90, [(12.02, [['Stop measuring success', 'by your *paycheck*.']])]), ('Start measuring what remains.', .84, [(14.78, [['Start measuring', '*what remains*.']])])],
      8: [('Your biggest money problem might not be one expensive purchase.', 1.04, [(.04, [['Your biggest', '*money problem*'], ['might not be one', '*expensive purchase*.']])]),
          ('It could be dozens of small payments you barely notice.', .97, [(4.02, [['It could be dozens of', '*small payments*'], ['you *barely notice*.']])]),
          ('Subscriptions,', .86, [(7.32, [['*Subscriptions*,']])]), ('fees,', .86, [(8.72, [['*fees*,']])]), ('daily habits.', .84, [(9.60, [['*daily habits*.']])]),
          ('Check where your money goes', .86, [(12.05, [['*Check* where', 'your money goes']])]), ('before wondering where it went.', .86, [(14.25, [['before wondering', '*where it went*.']])])],
      9: [("Ever bought something you didn't really need?", .90, [(.06, [['Ever bought something'], ["you *didn't really need*?"]])]),
          ("That's instant gratification.", .88, [(3.05, [["That's", '*instant gratification*.']])]), ('Your brain loves the excitement of a new purchase.', .98, [(5.18, [['*Your brain* loves', 'the excitement'], ['of a *new purchase*.']])]),
          ('But the excitement fades', .86, [(8.25, [['But the *excitement*', '*fades*']])]), ('faster than the bill.', .84, [(10.02, [['faster than *the bill*.']])]),
          ('Learn to pause', .82, [(12.15, [['Learn to *pause*']])]), ('before you spend.', .82, [(13.75, [['before you *spend*.']])])],
      10: [('Want to increase your earning potential?', .90, [(.06, [['Want to increase your'], ['*earning potential*?']])]),
           ('Stop chasing every shortcut.', .84, [(3.15, [['*Stop chasing*', 'every *shortcut*.']])]),
           ('Pick one valuable skill,', .86, [(7.05, [['Pick *one*', '*valuable skill*,']])]), ('practice it consistently,', .86, [(9.35, [['*practice it*', 'consistently,']])]),
           ('and learn to solve real problems.', .90, [(11.32, [['and learn to *solve*', '*real problems*.']])]), ('Opportunities often follow the value you can actually deliver.', 1.0, [(13.80, [['*Opportunities* often', 'follow the *value*'], ['you can actually', '*deliver*.']])])],
      11: [("Someone else's luxury lifestyle might be funded by debt, savings, or years of hard work.", 1.04, [(.04, [["Someone else's", '*luxury lifestyle*'], ['might be funded by'], ['*debt*, *savings*,'], ['or *years of hard work*.']])]),
           ('You see the car, not the full story.', .96, [(5.66, [['You see *the car*,'], ['not the *full story*.']])]),
           ('Stop comparing appearances.', .84, [(8.02, [['*Stop comparing*', 'appearances.']])]),
           ('Build a financial life', .84, [(12.10, [['Build a', '*financial life*']])]), ('that works for you.', .82, [(14.05, [['that works *for you*.']])])]}
VO[12] = [('Where does all your money go?', .80, [(.10, [['*Where* does all', 'your *money go*?']])]),      # 12: Where Does All Your Money Go? (22 s, female narrator)
          ('It rarely disappears all at once.', .86, [(3.20, [['It *rarely disappears*', 'all at once.']])]),
          ("It's the forgotten subscription, the delivery fee, the extra coffee, and the things you buy without thinking.", .92, [(6.95, [["It's the *forgotten*", '*subscription*,']]), (8.85, [['the *delivery fee*,']]), (10.05, [['the *extra coffee*,']]), (11.25, [['and the things you buy', '*without thinking*.']])]),
          ('Each seems small.', .84, [(13.35, [['Each *seems small*.']])]), ('Together, they drain your budget.', .86, [(15.05, [['Together, they', '*drain your budget*.']])]),
          ('Check your last 30 days.', .86, [(18.05, [['*Check* your', '*last 30 days*.']])]), ('You might be surprised.', .84, [(20.0, [['You might be', '*surprised*.']])])]
E = lambda a, b, c, d: [(0, 3, *a, .6, 0, 0), (3, 7, *b, .66, .5, .3), (7, 12, *c, .85, .5, .6), (12, 15, *d, 1.0, .25, 1), (15, 18, *a, .95, 0, 0)]
Dm, Bb, Fa, Cm, Am, Gm, Em, Ga, Da = (38, [57, 62, 65]), (34, [58, 62, 65]), (41, [57, 60, 65]), (36, [55, 60, 64]), (33, [57, 60, 64]), (31, [55, 58, 62]), (40, [55, 59, 64]), (43, [55, 59, 62]), (38, [57, 62, 66])
SEC = {7: E(Dm, Bb, Fa, Cm), 8: E(Am, Fa, Dm, Cm), 9: E(Em, Cm, Am, Ga), 10: E(Cm, Am, Fa, Ga), 11: E(Dm, Gm, Bb, Fa)}
MEL = {7: [2, 0, 1, 2], 8: [0, 1, 0, 2], 9: [2, 1, 0, 2], 10: [0, 1, 2, 2], 11: [1, 0, 2, 1]}
CUTS = {7: [(0, 'i_phone'), (32, 'i_face'), (58, 'g_dash'), (96, 'g_bank', 4), (210, 'i_desk', 6), (255, 'i_three', 5), (360, 'i_look', 7), (448, 'i_pull', 7)],
        8: [(0, 'k_lux'), (44, 'g_notes'), (122, 'k_desk', 4), (218, 'g_total', 5), (320, 'k_shock', 4), (360, 'k_review', 6), (430, 'g_cancel', 5), (494, 'k_end', 7)],
        9: [(0, 'p_scroll'), (34, 'p_prod', 4), (90, 'p_brain', 5), (158, 'p_pulse', 5), (248, 'p_box', 6), (300, 'p_unused', 6), (360, 'p_down', 6), (432, 'p_calm', 7)],
        10: [(0, 's_look'), (50, 'g_jobs', 4), (94, 's_noise'), (150, 'g_close', 4), (210, 's_code', 6), (276, 's_note', 5), (320, 'g_build', 5), (362, 's_present', 6), (414, 's_client', 4), (450, 's_city', 8)],
        11: [(0, 'c_drive'), (48, 'c_pass', 3), (94, 'c_scroll', 6), (150, 'g_story', 5), (238, 'c_down', 6), (298, 'c_desk', 6), (360, 'c_home', 8), (452, 'c_free', 8)]}
TITLES = {7: [(0, 3, [('HIGH INCOME', 0, -1), ('≠ WEALTH', 1, -1)]), (3, 7, [('WHAT YOU KEEP', 1, .10), ('MATTERS.', 0, .3)]), (7, 12, [('SAVE. BUILD.', 0, .10), ('GROW.', 1, .5)]), (12, 18, [('MEASURE', 0, .15), ('WHAT REMAINS.', 1, .5)])],
          8: [(0, 3.6, [('YOUR MONEY IS', 0, -1), ('DISAPPEARING?', 1, -1)]), (3.8, 7.2, [('SMALL PAYMENTS.', 0, .10), ('EVERY MONTH.', 1, .5)]), (7.27, 12, [('WHERE DOES', 0, .10), ('IT ALL GO?', 1, .4)]), (12, 18, [('TRACK YOUR', 0, .15), ('SPENDING.', 1, .45)])],
          9: [(0, 3, [('IMPULSE', 0, -1), ('BUYING?', 1, -1)]), (3, 8.15, [('INSTANT', 0, .10), ('GRATIFICATION', 1, .4)]), (8.25, 12, [('THE EXCITEMENT', 0, .10), ('FADES.', 1, .9)]), (12, 18, [('THINK BEFORE', 0, .15), ('YOU BUY.', 1, .9)])],
          10: [(0, 3, [('WANT TO', 0, -1), ('EARN MORE?', 1, -1)]), (3, 7, [('STOP CHASING', 0, .10), ('SHORTCUTS.', 1, .5)]), (7, 12, [('LEARN. PRACTICE.', 0, .10), ('IMPROVE.', 1, 2.2)]), (12, 18, [('CREATE', 0, .15), ('REAL VALUE.', 1, .5)])],
          11: [(0, 3, [("WHAT YOU SEE ISN'T", 0, -1), ('THE WHOLE STORY.', 1, -1)]), (3, 7.9, [("YOU DON'T KNOW", 0, .10), ('THE FULL STORY.', 1, .4)]), (7.95, 12, [('FOCUS ON YOUR', 0, .10), ('OWN JOURNEY.', 1, .5)]), (12, 18, [('BUILD YOUR', 0, .15), ('OWN WEALTH.', 1, .5)])]}
SEC[12] = [(0, 3, *Am, .6, 0, 0), (3, 7, *Fa, .66, .5, .3), (7, 10, *Dm, .78, .5, .5), (10, 13, *Cm, .86, .5, .7), (13, 15, *Gm, .80, .5, .3), (15, 18, *Bb, 1.0, .25, 1), (18, 20, *Fa, .92, .5, .6), (20, 22, *Am, .95, 0, 0)]; MEL[12] = [2, 0, 1, 2]
CUTS[12] = [(0, 'q_phone'), (44, 'q_face'), (90, 'q_desk', 4), (154, 'g_month', 5), (209, 'q_tv', 5), (265, 'q_food', 4), (301, 'q_coffee', 4), (337, 'q_buy', 4), (370, 'g_storm'), (397, 'g_sum', 4), (508, 'q_shock', 4), (540, 'q_review', 6), (588, 'q_mark', 5), (622, 'q_office', 6)]
TITLES[12] = [(0, 3, [('WHERE DOES ALL', 0, -1), ('YOUR MONEY GO?', 1, -1)]), (3, 6.95, [('SMALL, RECURRING', 0, .10), ('PAYMENTS.', 1, .45)]), (6.97, 8.82, [('SUBSCRIPTIONS.', 1, .30)]), (8.82, 10.03, [('DELIVERY.', 1, .06)]), (10.03, 11.23, [('COFFEE.', 1, .10)]), (11.23, 13.2, [('IMPULSE BUYS.', 1, .30)]), (13.25, 18, [('SMALL EXPENSES', 0, .10), ('ADD UP.', 1, .5)]), (18, 22, [('TRACK YOUR', 0, .10), ('MONEY.', 1, .4)])]
SY = {v: 1560 for v in range(7, 13)}; SUBY = {v: [(448, 540, 1425)] for v in (7, 10)}; SUBY[12] = [(598, 660, 1425)]; OVER = {8: lambda g, x, i: g.over8(g, x, i), 9: lambda g, x, i: g.over9(g, x, i), 10: lambda g, x, i: g.over10(g, x, i), 11: lambda g, x, i: g.over11(g, x, i), 12: lambda g, x, i: g.over12(g, x, i)}
SOFT = {'q_buy', 'q_review', 'q_mark', 'i_desk', 'i_look'}; WARM = {'q_phone', 'q_food', 'q_office', 'q_tv', 'i_face', 'i_phone', 'i_pull'}
try: from five_sfx import SFX
except ImportError: SFX = {}
