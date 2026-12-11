# extract chart/melody string assignments from a draft file without executing it (drafts run only with a version arg)
import ast,sys
from jazz import *
def load(path):
  src=open(path).read(); t=ast.parse(src); env={'chart':chart,'melody':melody}
  for n in t.body:
    if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name):
      try: env[n.targets[0].id]=eval(compile(ast.Expression(n.value),'x','eval'),env)
      except Exception: pass
  return env
