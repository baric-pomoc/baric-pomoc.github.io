"""Dialogue + cue timing for both episodes (seconds)."""
FPS=30;DUR=25.0
# (start, speaker, text, max_len)
LINES={1:[(1.15,'mira',"Pogo, did you hear that?",1.7),(4.75,'theo',"Something's inside!",1.2),
 (6.15,'mira',"Who could it be?",1.15),(7.65,'theo',"A duck,",.8),(8.75,'theo',"a cow,",.8),(9.85,'theo',"or a lion?",1.0),
 (12.1,'mira',"What's your guess?",1.05),(17.2,'theo',"It's a COW!",1.15),(18.55,'mira',"Cows say MOO!",1.35),
 (22.15,'mira',"Can you say MOO?",1.35)],
 2:[(.35,'pogo',"Hmm? Where are the stars?",1.45),(1.85,'theo',"Three stars are hiding!",1.15),
 (3.75,'mira',"Can you find the first star?",1.6),(6.85,'mira',"There it is! Behind the flower!",1.95),
 (9.4,'theo',"Can you spot number two?",1.4),(12.3,'theo',"Behind the tree! We found it!",2.0),
 (15.6,'pogo',"Look! The last one!",1.5),(17.5,'mira',"On the watering can!",1.3),
 (20.2,'theo',"One, two, three!",1.6),(22.0,'mira',"We found them all!",1.15)]}
MOOS={1:[(3.35,'cow',1.25),(16.55,'cow',.85),(20.15,'cow',.85),(21.0,'pogo',.60),(23.7,'mira',.75),(23.72,'theo',.72),(23.7,'pogo',.75),(23.75,'cow',.8)],2:[]}
YAY={1:[],2:[(23.25,.8)]}
LAUGH={1:[(21.45,'theo',.65),(21.5,'mira',.6)],2:[]}

# ---- episodes 3-6: the four-format test --------------------------------------------------
DURS={1:25.,2:25.,3:23.,4:25.,5:22.,6:25.}
TITLES={3:'Can You Guess Who Says Moo',4:'Which Fruit Disappeared',5:'Can You Count to Five',6:'Sharing Is Fun'}
LINES[3]=[(1.62,'theo',"Whoa! What was that?",1.3),(3.35,'mira',"Is it a duck,",.82),(4.72,'mira',"a cow,",.55),(5.85,'mira',"or a cat?",.70),(7.35,'mira',"Can you guess?",1.1),
 (13.90,'theo',"It's a cow!",1.0),(15.0,'mira',"Yes! Cows say MOO!",1.85),(20.75,'mira',"Great guessing!",1.15)]
LINES[4]=[(.55,'theo',"Look at all these fruits!",1.75),(6.72,'mira',"Wait! Pogo!",1.15),(8.55,'theo',"Oh no! One fruit is missing!",2.3),(13.45,'mira',"Can you remember?",1.3),(19.25,'theo',"The banana!",1.0),(20.6,'pogo',"Oops!",.65),(22.95,'mira',"Great memory!",1.15)]
LINES[5]=[(1.2,'pogo',"Oh! A little duck!",1.6),(4.45,'theo',"One...",.6),(5.75,'theo',"two!",.6),(8.6,'mira',"Three...",.7),(10.45,'mira',"four!",.7),(13.45,'pogo',"Five!",.75),
 (16.6,'theo',"One,",.55),(17.25,'theo',"two,",.55),(17.9,'theo',"three,",.55),(18.55,'theo',"four,",.55),(19.2,'theo',"five!",.7),(20.4,'mira',"You did it!",1.05)]
LINES[6]=[(1.25,'mira',"Can I play too, Pogo?",1.4),(3.05,'pogo',"Mine!",.65),(5.25,'theo',"You have two blocks!",1.5),(11.95,'pogo',"Oops!",.65),(13.85,'mira',"Let's build it together!",1.65),(16.75,'pogo',"Okay!",.65),(20.35,'theo',"We did it together!",1.4),(22.95,'pogo',"Sharing is fun!",1.4)]
CUTX={3:[1.5,3,7,11,14.6,17],4:[4,8,13,18,22],5:[3,7,12,16,20],6:[2.75,4,8,13,15.5,18,22]}

# ---- episodes 7-8: puzzle and rainy day ---------------------------------------------------
DURS.update({7:25.,8:25.});TITLES.update({7:"Can You Solve Pogo's Puzzle",8:'What Do We Need on a Rainy Day'})
LINES[7]=[(2.0,'pogo',"Oh! What's missing?",1.55),(4.75,'theo',"Circle,",.62),(5.45,'theo',"star,",.55),(6.10,'theo',"circle,",.62),(6.80,'theo',"star...",.60),(7.70,'mira',"What comes next?",1.1),
 (9.35,'pogo',"Can you help me?",1.2),(15.0,'mira',"Look! The circle comes next!",2.0),(19.45,'theo',"Great thinking!",1.1),(20.95,'pogo',"We did it!",1.0)]
LINES[8]=[(2.35,'mira',"Oh no! It's raining!",1.55),(5.75,'theo',"What do we need for the rain?",1.7),(9.15,'pogo',"Which one?",.85),(10.15,'mira',"Can you help us?",1.1),
 (14.25,'mira',"An umbrella and rain boots!",2.0),(20.45,'pogo',"Splish, splash!",1.35),(22.35,'theo',"Ready for the rain!",1.35)]
CUTX.update({7:[1.45,4,9,13,17.05,19],8:[4,7.5,9,13,16.4,19]})
