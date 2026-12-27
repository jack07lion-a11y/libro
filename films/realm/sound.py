import sys,os;sys.path.insert(0,os.environ.get('STICK') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'engine'))
from sfx import *
N=1020;m=Mix(N);A=lambda n:f'audio/{n}.mp3'
def bigbell(d=2.6,f0=110):x=t(d);return sum(g*np.sin(2*np.pi*f0*k*x+i)*np.exp(-x*e) for i,(k,g,e) in enumerate(((1,.8,1.6),(2.0,.9,2.),(2.4,.6,2.6),(3.0,.4,3.2),(4.5,.3,4.6),(5.9,.2,7))))
def pad(fr,d):x=t(d);e=np.minimum(1,x/.5)*np.minimum(1,(d-x)/.5);return sum(np.sin(2*np.pi*f*x*(1+dt)+i) for i,f in enumerate(fr) for dt in(-.003,.003))*e/len(fr)/2
def boom():x=t(1.4);return np.sin(2*np.pi*np.cumsum(38+70*np.exp(-x*9))/SR)*np.exp(-x*3.2)+bp(rg.normal(0,1,len(x)),60,500)*np.exp(-x*7)*.6
def suck(d):x=t(d);k=x/d;return bp(rg.normal(0,1,len(x)),300,3500)*k**2*np.minimum(1,(1-k)*18)
def tick():x=t(.05);return (np.sin(2*np.pi*2600*x)+.6*np.sin(2*np.pi*4100*x))*np.exp(-x*130)
AM=[110,130.8,164.8,220];FM=[87.3,130.8,174.6,220];CM=[130.8,164.8,196,261.6];GM=[98,146.8,196,246.9]
m.amb('wind',.8);m.amb('birds',.6)
for i,c in enumerate((AM,FM)):m.put(pad(c,2.7),i*75,.16)
m.riff(6,148,[0,4,7,4,5,4,2,4],6,.38)
for f in range(18,150,37):m.put(whoosh(.55,120,320),f,.35)
m.put(bigbell(),156,.42);m.put(bigbell(.8,104),174,.13);m.put(suck(.75),183,.30)
m.put(pad([73.4,87.3,110,155.6],3.2),203,.24)
for i in range(6):m.put(clink(.5),212+i*13,.05,(-1)**i*.6)
m.put(whoosh(.3,900,300),295,.4)
for f,p in((303,0),(307,-.5),(309,.5)):m.put(boom(),f,.42,p);m.put(thump(),f,.4,p)
for f in range(303,424,10):m.put(thump(),f,.16);m.put(shaker(),f+5,.10)
m.riff(303,424,[0,0,4,3,0,0,5,4],5,.42)
m.put(whoosh(.35,400,2600),434,.6);m.put(ding(),443,.12);m.put(crash(),450,.5,.2);m.put(boom(),450,.3)
for f in range(470,492,5):m.put(tick(),f,.34)
m.put(clink(1),492,.32);m.put(boom(),492,.2);m.put(suck(.5),513,.34)
for i in range(4):m.put(slide(True,.2),530+i*6,.035,.3)
# to'liq jimlik: 560-600 da deyarli hech narsa yo'q
k=np.interp(np.arange(m.M)/F,[0,528,556,598,664,665],[1,1,.0,.0,.0,1]);m.b*=k[:,None];m.mus*=k
m.put(ding(),588,.035);m.put(pop(),588,.05)
m.put(whoosh(.35,2000,500),650,.35);m.put(boom(),651,.5)
for i in range(6):m.put(crash(),664+i*4,.34-.02*i,(-1)**i*.6)
m.put(boom(),664,.55);m.put(bigbell(3.2),666,.34);m.put(pad(CM,1.7),664,.3)
m.riff(666,700,[4,5,6,7,9,7],2.5,.55)
for i in range(16):m.put(pluck(261.6*2**([0,4,7,12,16,19][i%6]/12)),667+i*2,.10,(-1)**i*.7)
m.put(boing(.6),742,.12);m.put(step(),777,.2);m.put(pop(),812,.15);m.riff(812,848,[4,2,0,2],6,.3)
m.put(boom(),856,.3);m.put(scrape(),867,.3);m.put(boom(),868,.55);m.put(pad([55,82.4,110,164.8],3.4),852,.30)
m.put(boom(),964,.7);m.put(bigbell(2.),964,.3);m.put(pad(AM,1.9),962,.26);m.put(ding(),982,.10)
m.voice(A('mirzo'),0,4.64,8,.72);m.voice(A('malika'),.1,2.62,215,.72);m.voice(A('nigora'),0,1.68,318,.8);m.voice(A('bek'),.1,1.66,380,.78,1.13)
m.voice(A('bek'),4.05,5.42,600,.6,1.13);m.voice(A('bek'),6.42,7.34,649,.95,1.13);m.voice(A('malika'),3.55,5.84,705,.74);m.voice(A('bek'),8.65,10.8,778,.74,1.13);m.voice(A('tosh'),.25,2.96,876,.9)
m.finish('audio/mix.wav')
