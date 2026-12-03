import json,os,re
M='yay wonderful delighted celebrate glad sunshine sorry hug comfort gentle tissues heart rest nap cozy recharge cheer pillow breathe steady safe calm slowly grounded vent unfair fuming rant frustrating steam thrilling buzzing woohoo eager ecstatic hype company together friend beside alone visit game puzzle adventure explore riddle quest'
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()]
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
f=os.listdir(I)[0]
c=json.load(open(I+'/'+f))
n,m,h,g=c.values()
U=[x[6:]for x in h if x[0]=='u']
G=set(w.lower()for w in W(g)if len(w)>2)
B=[l for l in U if any(len(w)>2and w.lower()in G for w in W(l))]
R=list(dict.fromkeys(x for l in B for x in N(l)))
A=set((M+' chatbot assistant stupid idiot dumb pathetic loser whatever').split())
E=next((w for w in W(g)if len(w)>2and w[0].islower()and w not in A),'')
y=M.split()['hap sad tir anx ang exc lon bor'.find(m[:3])//4*6+(len(h)+len(g))%6]
r='Oh %s, %s!'%(n,y)
if R:r+=' I remember %s.'%' and '.join(R)
r+=(' You said %s, tell me more.'%E)if E else' Tell me more, I am listening.'
o=['mentioned '+x for x in dict.fromkeys(N(g))]
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':o})+'\n')
