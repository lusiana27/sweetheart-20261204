import json,os,re
T='hy yay sd hug td nap as calm ay vent ed hype ly alone bd game'.split()
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()]
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if'.in'in f:
  n,m,h,g=json.load(open(I+'/'+f)).values()
  w={x.lower()for x in W(g)}
  u=[x[5:]for x in h if x[0]>'c']
  r=[]
  for l in u:
   if any(x[2:]and x.lower()in w for x in W(l)):r+=N(l)
  json.dump({'reply':' '.join([n+',',T[T.index(m[0]+m[-1])+1]]+r+['again']),'remember':N(g)},open(O+'/'+f[:-3]+'.out','w'))
