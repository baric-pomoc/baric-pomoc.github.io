"""Sound design of Shorts 7-11 on the picture cuts; run inside audio.py."""
SFX = {7: """
boom(.0, .85, 38); boom(.02, .35, 58); [blip(.05+k*.09, f, .05) for k, f in enumerate((988, 1318, 1760))]; sw(.35, .09); boom(1.95, .45, 44); [blip(2.15+i*.05, 620+22*i, .014) for i in range(12)]
boom(3.2, .4, 46); put('fx', chime(86), 3.35, .04); [blip(3.4+i*.045, 700+26*i, .015) for i in range(12)]; [(boom(t, .24, 60), blip(t+.05, 420-24*k, .035)) for k, t in enumerate((4.33, 4.77, 5.2, 5.63, 6.07))]; boom(6.5, .35, 36)
boom(7.02, .35, 46); pen(7.2, 8.0, .02); [boom(t, .34, 50) for t in (8.55, 9.1, 9.95)]; [put('fx', chime(n), t, .035) for n, t in ((79, 8.75), (83, 9.3), (88, 10.15))]
put('fx', riser(1.9), 10.1, .06); boom(12.02, .7, 40); boom(14.95, .4, 44); boom(16.76, .5, 38); put('fx', chime(89), 16.95, .05); put('fx', chime(82), 17.1, .035); [sw(t, .08, .3*(-1)**i) for i, t in enumerate((1.07, 1.93, 3.2, 7, 8.5, 12, 14.93))]
""",
       8: """
boom(.0, .7, 38); boom(.02, .3, 56); put('fx', chime(84), .1, .035); click(1.0, .30); boom(1.02, .5, 40); sw(1.45, .10); [blip(1.55+k*.5*(1-(1-k/13)**.75)/max(k/13, .01)*.34, 1180 if k % 2 else 1420, .026) for k in range(13)]
boom(4.05, .4, 46); [(blip(t+.02, 1240, .035), blip(t+.10, 1560, .03), boom(t, .22, 60)) for t in (4.2, 4.93, 5.67, 6.4)]
boom(7.27, .4, 44); [[blip(t0+i*.05, 560+24*i, .015) for i in range(14)] for t0 in (7.42, 8.8, 9.67)]; boom(10.45, .45, 38); boom(10.68, .5, 42); room(10.7, 12, .012, 300)
boom(12.02, .5, 46); keys(12.2, 14.1, .05); [(click(t, .16), blip(t+.05, 760, .03)) for t in (14.67, 15.07, 15.47)]; [put('fx', chime(n), t, .035) for n, t in ((81, 15.6), (86, 15.75), (90, 15.9))]; put('fx', riser(1.3), 15.1, .05); boom(16.5, .65, 40); put('fx', chime(88), 16.95, .05); put('fx', chime(81), 17.1, .035); [sw(t, .08, .3*(-1)**i) for i, t in enumerate((4.07, 7.27, 10.67, 12, 14.33, 16.47))]
""",
       9: """
boom(.0, .75, 38); boom(.02, .3, 58); [blip(.12+k*.28, 900+60*k, .018) for k in range(4)]; boom(1.13, .45, 44); put('fx', chime(86), 1.25, .04); click(2.18, .30); [blip(2.32+k*.10, f, .05) for k, f in enumerate((880, 1318, 1760))]
boom(3.02, .5, 40); [blip(3.6+k*.12, f, .045) for k, f in enumerate((1318, 1760))]; [(boom(t, .6, 48), put('fx', chime(n), t+.03, .045)) for t, n in ((3.75, 81), (5.63, 85), (6.77, 88))]; room(3, 8.2, .012, 260); [put('fx', sub(.4, 50), 3.75+i*.9, .16) for i in range(5)]
boom(8.27, .4, 46); [put('fx', chime(n), t, .035) for n, t in ((79, 8.4), (83, 8.52), (86, 8.64))]; boom(10.0, .4, 36); page(10.35, .07); boom(10.6, .55, 40)
boom(12.02, .45, 46); click(12.95, .14); blip(15.75, 760, .03); click(15.73, .14); put('fx', chime(86), 15.85, .035); put('fx', riser(1.3), 15.2, .05); boom(16.6, .6, 40); put('fx', chime(88), 16.95, .05); put('fx', chime(81), 17.1, .035); [sw(t, .08, .3*(-1)**i) for i, t in enumerate((1.1, 3, 5.27, 8.27, 10, 12, 14.4))]
""",
       10: """
boom(.0, .75, 38); boom(.02, .3, 57); keys(.1, 1.6, .05); boom(1.67, .4, 46); [blip(t, f, .04) for t, f in ((1.8, 988), (2.0, 1174), (2.2, 1480))]
boom(3.13, .5, 40); [(blip(3.2+j*.233, 1240 if j % 2 else 940, .032), boom(3.2+j*.233, .10, 70)) for j in range(7)]; [(click(t, .24), sw(t+.1, .035)) for t in (5.23, 5.5, 5.73, 5.93, 6.13)]; put('fx', chime(84), 6.2, .05); boom(6.2, .4, 42)
boom(7.02, .4, 46); keys(7.1, 9.1, .07); pen(9.25, 10.5, .035, .2); [boom(10.75+i*.167, .22, 62) for i in range(5)]; put('fx', chime(86), 11.6, .035)
boom(12.07, .5, 44); room(12, 15, .010, 400); [put('fx', chime(n), t, .03) for n, t in ((81, 13.95), (85, 14.1))]; put('fx', riser(1.8), 13.2, .06); boom(15.02, .7, 38); boom(16.76, .5, 38); put('fx', chime(88), 16.95, .05); put('fx', chime(81), 17.1, .035); [sw(t, .08, .3*(-1)**i) for i, t in enumerate((1.67, 3.13, 5, 7, 9.2, 10.67, 12.07, 13.8, 15))]
""",
       11: """
boom(.0, .85, 36); boom(.02, .35, 58); x = tt(3.6); f0 = 58+26*np.clip(x/2.4, 0, 1)**.7-10*np.clip((x-1.6)/.3, 0, 1); ph = 2*np.pi*np.cumsum(f0)/SR; put('fx', filt(sum(np.sin(ph*h+h*h)/h**.8 for h in range(1, 10))*(1+.25*np.sin(ph*.5)), 620)*np.minimum(1, x*8)*np.clip((3.6-x)/.8, 0, 1), 0, .040, -.05); put('fx', filt(noise(3.4), [300, 2600], 'band')*np.sin(np.pi*tt(3.4)/3.4)**.7, 0, .03); boom(1.6, .4, 46)
boom(3.13, .4, 44); [blip(3.5+k*.45, 860+50*k, .018) for k in range(4)]; boom(5.0, .4, 40); [(boom(t, .26, 56), blip(t+.03, f, .03)) for t, f in ((5.63, 520), (5.93, 588), (6.23, 660))]
boom(7.95, .45, 46); click(8.75, .16); pen(10.4, 11.2, .018); put('fx', chime(81), 10.3, .03)
put('fx', riser(1.8), 10.2, .05); boom(12.02, .7, 40); room(12, 17, .010, 420); boom(15.07, .4, 44); boom(16.76, .5, 38); put('fx', chime(89), 16.95, .05); put('fx', chime(82), 17.1, .035); [sw(t, .08, .3*(-1)**i) for i, t in enumerate((1.6, 3.13, 5, 7.93, 9.93, 12, 15.07))]
"""}
