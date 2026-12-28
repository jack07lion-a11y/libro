import base64, sys
u, b = (base64.b64encode(open(p, 'rb').read()).decode() for p in sys.argv[1:3])
open(sys.argv[3], 'w').write(open(__file__.replace('build.py', 'viewer.html')).read().replace('__UY__', u).replace('__BOT__', b))
