import sys,os;sys.path.insert(0,os.environ.get('STICK') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'engine'))
from sfx import *
m=Mix(108);m.amb('birds');m.riff(0,44,[0,2,4,5,4,2],4.5);m.riff(80,104,[4,5,6,7],3)
m.put(whoosh(.18,500,1500),17,.3);m.put(whoosh(.18,500,1500),47,.3,-.3);m.put(whoosh(.2,500,2000),77,.35);m.put(thump(),78,.4);m.put(ding(),79,.2)
# m.voice('audio/x.mp3',0,1.2,48,.8)
m.finish('audio/mix.wav')
