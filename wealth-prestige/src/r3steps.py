"""Output frames between rendered 3D keyframes (smaller = faster motion in the shot)."""
WALK={'h_doors':3,'s3_ware':3,'c_walk':3,'f_street':3,'s5_jar':2,'s2_review':3,'h_notebook':3,'s4_write':4}
def step(n): return WALK.get(n,5)
