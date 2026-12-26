"""The edit: (kind, shot, scene, sentence index or phrase where it starts). Next entry's start is this one's end."""
import json,os
PLAN=[('3','h_office','hook',0),('m','macro','hook','realizing'),('m','notluck','hook',1),('3','h_meeting','hook',3),('3','h_doors','hook',4),('3','h_apartment','hook',5),('3','h_notebook','hook','more independent'),('m','title','hook','potentially increase'),
('3','v_scroll','value',None),('m','valuemoney','value',1),('m','solve5','value',2),('m','harder','value',3),('3','v_build','value',4),('m','pick','value',5),('m','pick2','value',7),
('m','card1','s1',None),('m','gems','s1',1),('m','unseen','s1',2),('3','s1_negotiate','s1',3),('m','bridge','s1',4),('m','jobs','s1',5),('3','s1_freelance','s1',6),('3','s1_shop','s1',7),('3','s1_employee','s1',8),('m','email','s1',9),('3','s1_present','s1','ability to communicate value'),('3','s1_shake','s1','most useful skills'),
('m','card2','s2',None),('3','s2_ai','s2',1),('m','opentool','s2',2),('m','solveit','s2',3),('3','s2_late','s2',4),('m','automate','s2',5),('m','freelance','s2',6),('3','s2_solve','s2',7),('3','s2_review','s2',8),('m','human','s2','and how to build'),('m','build3','s2',9),
('m','card3','s3',None),('m','stream','s3',1),('m','d2i','s3',2),('3','s3_ware','s3',3),('m','products','s3',4),('3','s3_charts','s3',5),('m','pattern','s3','explain what is happening'),('m','ladder','s3',6),('m','sheetdemo','s3',7),('m','tools','s3',9),('3','s3_team','s3',10),
('m','card4','s4',None),('m','attention','s4',1),('3','s4_lens','s4',3),('m','randomv','s4',4),('3','s4_write','s4',5),('m','process','s4','creating attractive'),('3','s4_pod','s4',6),('3','s4_film','s4','create educational'),('3','s4_edit','s4',7),('m','retention','s4',"keep people's"),('m','trust','s4',9),
('m','card5','s5',None),('3','s5_budget','s5',1),('m','leak','s5',3),('3','s5_book','s5',4),('m','ledger','s5',5),('m','assets','s5',7),('3','s5_jar','s5',8),('m','four','s5',9),('3','s5_home','s5',10),('m','choices','s5',11),('m','earnsave','s5',12),
('m','fuse','combine',None),('3','c_interview','combine',2),('m','ainotes','combine',3),('3','c_analyse','combine',4),('3','c_record','combine',5),('m','smallbudget','combine',6),('3','c_client','combine',7),('m','paths','combine','small business'),('m','onething','combine',8),('m','thirty','combine',9),('3','c_project','combine',11),('m','lpbi','combine',12),('3','c_walk','combine','valuable when'),
('3','f_sunrise','final',None),('3','f_street','final',1),('3','f_desk','final',2),('3','h_window','final',3),('3','f_sky','final',5),('m','logo','final',6)]
TM={s['name']:s for s in json.load(open(os.environ['WP_OUT']+'/timing.json'))};TOTAL=max(s['t1'] for s in TM.values())
def find(sc,k):
    s=TM[sc]
    if k is None: return s['t0']
    if isinstance(k,int): return s['sent'][k]['t0']-(.12 if k else 0) if not(sc=='hook' and k==0) else 0.
    for x in s['sent']:
        i=x['text'].find(k)
        if i>=0: return x['t0']+(x['t1']-x['t0'])*i/len(x['text'])
    raise KeyError((sc,k))
def cuts():
    st=[round(find(sc,k)*30)/30 for _,_,sc,k in PLAN]+[TOTAL];return [dict(kind=a,name=b,scene=c,t0=st[i],t1=st[i+1]) for i,(a,b,c,_) in enumerate(PLAN)]
def when(cut): 
    def w(ph):
        try: return find(cut['scene'],ph)-cut['t0']
        except KeyError: return .3
    return w
if __name__=='__main__':
    for x in cuts(): print(f"{x['t0']:7.2f} {x['t1']-x['t0']:5.2f} {x['kind']} {x['name']}")
