"""Narration. SCENES: (start, end, [(id, spoken text, caption text or None, extra pause after)])"""
SCENES = [
 (0, 25, [
  ('h1', "If you earned ten thousand dollars a day, every single day,", "If you earned $10,000 a day, every single day,", .1),
  ('h2', "it would take you about two hundred and seventy-four years to make one billion dollars.", "it would take you about 274 years to make $1 billion.", .5),
  ('h3', "So how does anyone become a billionaire in a single lifetime?", None, .5),
  ('h4', "The answer starts with the difference between earning money, and building wealth.", None, .4)]),
 (25, 60, [
  ('s1', "The secret is ownership.", None, .3),
  ('s2', "A salary pays you for your time. When the work stops, so does the pay.", None, .3),
  ('s3', "A share is different. It's a small piece of a company.", None, .3),
  ('s4', "Imagine a business with one hundred shares, worth ten dollars each. You own twenty.", "Imagine a business with 100 shares, worth $10 each. You own 20.", .15),
  ('s5', "Your stake is worth two hundred dollars.", "Your stake is worth $200.", .3),
  ('s6', "Now the company grows, and each share is worth one thousand dollars.", "Now the company grows, and each share is worth $1,000.", .15),
  ('s7', "Your twenty shares are now worth twenty thousand.", "Your 20 shares are now worth $20,000.", .4),
  ('s8', "You didn't work a hundred times harder. You owned something that became a hundred times more valuable.", "You didn't work 100 times harder. You owned something that became 100 times more valuable.", .3)]),
 (60, 92, [
  ('m1', "Take Elon Musk.", None, .2),
  ('m2', "After the sale of PayPal, he says he put one hundred million dollars into SpaceX, and seventy million into Tesla.", "After the sale of PayPal, he says he put $100 million into SpaceX, and $70 million into Tesla.", .3),
  ('m3', "Both were enormous risks.", None, .3),
  ('m4', "In twenty twenty-five, Tesla paid him no cash salary.", "In 2025, Tesla paid him no cash salary.", .2),
  ('m5', "His fortune comes from what he owns: by Forbes' estimate, nearly half of SpaceX, and more than a tenth of Tesla.", None, .3),
  ('m6', "When those shares move, his net worth can swing by billions in a single day.", None, .3)]),
 (92, 123.5, [
  ('b1', "Jeff Bezos started Amazon in nineteen ninety-four, in a rented garage, selling books.", "Jeff Bezos started Amazon in 1994, in a rented garage, selling books.", .25),
  ('b2', "His parents invested nearly two hundred and fifty thousand dollars, knowing they could lose it.", "His parents invested nearly $250,000, knowing they could lose it.", .25),
  ('b3', "In nineteen ninety-seven, Amazon went public at eighteen dollars a share.", "In 1997, Amazon went public at $18 a share.", .25),
  ('b4', "Then it kept reinvesting. From books, to nearly everything, to cloud computing.", None, .25),
  ('b5', "Bezos's salary stayed near eighty thousand dollars a year.", "Bezos's salary stayed near $80,000 a year.", .15),
  ('b6', "But he still owns almost nine percent of the company.", "But he still owns almost 9% of the company.", .3)]),
 (123.5, 155, [
  ('w1', "Warren Buffett's advantage was patience. He bought his first stock at age eleven.", "Warren Buffett's advantage was patience. He bought his first stock at age 11.", .25),
  ('w2', "Then he spent a lifetime buying good businesses, and holding on.", None, .25),
  ('w3', "For six decades, Berkshire Hathaway shares compounded at nearly twenty percent a year.", "For six decades, Berkshire Hathaway shares compounded at nearly 20% a year.", .2),
  ('w4', "One hundred dollars became about six million.", "$100 became about $6 million.", .35),
  ('w5', "When Buffett died in December twenty twenty-six, at ninety-six,", "When Buffett died in December 2026, at 96,", .05),
  ('w6', "more than ninety-nine percent of his fortune had come after his fiftieth birthday.", "more than 99% of his fortune had come after his 50th birthday.", .3)]),
 (155, 195, [
  ('g1', "So wealth tends to grow in three ways.", None, .25),
  ('g2', "Ownership. Holding a piece of something that can become more valuable.", None, .25),
  ('g3', "Investment. Putting money into assets that may produce more money.", None, .25),
  ('g4', "And reinvestment. Letting your gains earn gains of their own.", None, .35),
  ('g5', "Ten thousand dollars, growing at eight percent a year, becomes about one hundred thousand in thirty years.", "$10,000, growing at 8% a year, becomes about $100,000 in 30 years.", .4),
  ('g6', "But nothing is guaranteed. Companies fail. Markets fall. Investors lose money.", None, .25),
  ('g7', "Ownership creates opportunity. It also carries risk.", None, .3)]),
 (195, 225, [
  ('c1', "And remember: net worth isn't cash in the bank.", None, .2),
  ('c2', "It's everything you own, minus everything you owe. And much of it can change by the minute.", None, .4),
  ('c3', "Because sometimes, the greatest financial advantage isn't how much money you make.", None, .35),
  ('c4', "It's what you own.", None, .7),
  ('c5', "Welcome to Wealth and Prestige.", "Welcome to Wealth & Prestige.", .3),
  ('c6', "Subscribe for more stories behind business, wealth, and success.", None, 0)]),
]
