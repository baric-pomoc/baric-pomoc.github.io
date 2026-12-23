"""Episode script: every spoken line with its absolute start time (seconds)."""
NAR, THEO, MIRA, POGO, NIB, MALLOW, BOX, ALL = 'narrator theo mira pogo nib mallow box all'.split()
# voice: (kokoro voice, pitch factor, speaking speed)
VOICES = {
    NAR: ('af_heart', 1.0, .8), THEO: ('am_puck', 1.38, .78), MIRA: ('af_bella', 1.15, .74),
    POGO: ('am_fenrir', 1.46, .82), NIB: ('af_sky', 1.42, .84), MALLOW: ('am_michael', .95, .76),
    BOX: ('af_nova', 1.08, .74),
}
L = [
 (2.6, NAR, "Welcome to the Whispering Wood, where golden sparkles dance between the trees."),
 (9.6, NAR, "It's time for... Tiny Dreamers!"),
 (15.7, THEO, "Hi! I'm Theo! I love to explore!"),
 (19.6, MIRA, "I'm Mira! Come and play with us!"),
 (23.6, POGO, "Boing, boing! I'm Pogo!"),
 (27.2, NIB, "Hee hee! I'm Nib!"),
 (30.4, MALLOW, "And I'm Mallow. I give the best hugs."),
 (35.9, THEO, "Look! What's that?"),
 (38.2, MIRA, "It's a magical white box!"),
 (41.0, NIB, "It has five empty shapes!"),
 (44.2, BOX, "Find my five colors, and I will shine again!"),
 (49.0, POGO, "Let's find the colors!"),
 (51.5, MIRA, "Will you help us, little dreamers?"),
]
def color(S, intro, ask, who, word, ex):
    L.extend((S+t, c, s) for t, c, s in intro)
    L.append((S+10.4, MIRA, ask))
    L.append((S+20.1, who, f"It's {word}!"))
    L.append((S+22.0, ALL, f"{word.capitalize()}!"))
    L.append((S+23.8, MIRA, f"Yes! {word.capitalize()}!"))
    L.extend((S+t, c, s) for t, c, s in ex)
color(55, [(.8,THEO,"Something is glowing in that bush!"),(4.2,POGO,"Ooh! Let's peek inside!"),(7.2,NIB,"Wow! It's a star!")],
  "Little dreamers, what color is this star?", THEO, 'red',
  [(26.1,THEO,"Red, like an apple!"),(28.6,POGO,"And a red fire truck!")])
color(87, [(.8,MALLOW,"Look up! A balloon!"),(3.4,POGO,"I'll catch it! Boing!"),(6.2,POGO,"Whoa! Almost!"),(8.2,NIB,"Hee hee hee!")],
  "What color is this balloon?", POGO, 'blue',
  [(26.1,THEO,"Blue, like the sky!"),(28.6,MIRA,"And the big blue ocean!")])
color(119, [(.8,MIRA,"What a sunny meadow!"),(3.3,THEO,"This flower is still asleep."),(6.3,MALLOW,"Here comes the sunlight!")],
  "Look, it opened! What color is this flower?", MALLOW, 'yellow',
  [(26.1,NIB,"Yellow, like the sun!"),(28.6,POGO,"And a yummy banana!")])
color(151, [(.8,NIB,"Psst! I found something by the tree!"),(4.4,THEO,"What is it, Nib?"),(6.8,NIB,"A big, shiny leaf!")],
  "What color is this leaf?", NIB, 'green',
  [(26.0,MALLOW,"Leaves are often green."),(28.7,MALLOW,"And so is the grass!")])
color(183, [(.8,MIRA,"Look! A butterfly!"),(3.2,THEO,"Let's follow it!"),(6.0,MALLOW,"Shh. It's landing on a flower.")],
  "What color is this butterfly?", MIRA, 'purple',
  [(26.1,MALLOW,"Purple, like sweet grapes!"),(28.8,NIB,"And purple flowers!")])
L += [(215.6,THEO,"The Wonder Box is glowing!"),(218.0,MIRA,"Say the colors with us!")]
L += [(220.4+i*1.5, ALL, w) for i,w in enumerate(["Red!","Blue!","Yellow!","Green!","Purple!"])]
L += [(228.1,ALL,"Hooray!"),(230.7,MIRA,"Great job, little dreamers! See you on our next adventure!"),(236.2,ALL,"Bye bye!")]
L.sort(key=lambda x:x[0])
