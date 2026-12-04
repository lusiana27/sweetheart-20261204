import json as j,os,re
S='ayvent hyyay sdhug tdnap ascalm edhype lyalone bdgame'
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()]
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if'.in'in f:n,m,h,g=j.load(open(I+'/'+f)).values();w={*map(str.lower,W(g))};j.dump({'reply':' '.join([n+',',S[S.find(m[0]+m[-1])+2:].split()[0],*[y for l in h if l[0]>'c'if w&{x.lower()for x in W(l[5:])if x[2:]}for y in N(l[5:])],'a']),'remember':N(g)},open(O+'/'+f[:~1]+'out','w'))
