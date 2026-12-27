import json
W={int(k):v for k,v in json.load(open('ovoz/words.json')).items()}
# har sahnaning birinchi so'zi (bo'lak, so'z, nechanchisi), oldidan/keyin jimlik
S=[(1,'Assalomu',.45,.15),(1,'Bu',.1,.1),(1,'Hatto',.1,.35),(2,'Xullas,',.25,.15),(2,'Agar',.1,.1),(2,'Fernandes',.1,.25),(2,'Yoki',.05,.4),(3,'Assalomu',.45,.15),(4,'Ha,',.15,.35),
(5,'Xo‘sh,',.45,.2),(5,'O‘yinning',.1,.1),(5,'Bilolbek',.35,.5),(5,'Lekin',.05,.4),(6,'O‘yin',.1,.1),(6,'Ammo',.15,.7),(7,'Voooy!',.1,.1),(7,'Zarba',.1,.15),(7,'Shu',.1,.5),
(8,'Ikkinchi',.35,.15),(8,'Lekin',.1,.3),(8,'Janluiji',.1,.8),(9,'Bilolbek',.1,.3),(10,'Jekson',.15,.3),(10,'Ammo',.05,.9),(10,'Va',.05,.8),(11,'Shu',.3,.2),(11,'Bilolbek',.1,.5),(12,'Aziz',.2,1.6)]
o=[]
for i,(k,w,a,b) in enumerate(S):
    j=[n for n,q in enumerate(W[k]) if q[0]==w][0]
    if k==1 and i==0 or k in(2,3,4,5,12) and (i==0 or S[i-1][0]!=k): j=0
    if i and S[i-1][0]==k: o[-1][2]=j
    else: j=0
    o.append([k,j,len(W[k]),a,b])
json.dump(o,open('film/cut.json','w'))
