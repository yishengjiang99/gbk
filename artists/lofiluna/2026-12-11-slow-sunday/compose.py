# Lofi Luna 2026-12-11. usage: python3 compose.py <d1|d2|d3> [rev]
import json,random,mido,sys,os
DR=sys.argv[1];REV=int(sys.argv[2]) if len(sys.argv)>2 else 0
Q=480;X=120;BAR=1920
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'defs.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'engine.py')).read())
