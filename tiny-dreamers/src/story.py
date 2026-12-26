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
