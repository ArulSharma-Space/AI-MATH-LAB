import sys, time, json, itertools
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import circ_fixed as C
def run(label, n, f, symmetric=False):
    t=time.time(); s,c=C.size(n,f,symmetric=symmetric); return s, round(time.time()-t,1)
mode=sys.argv[1]
C.SB1 = (mode=='sb1')
out={}
for n in (2,3,4):
    out[f'XOR_{n}']=run('',n,lambda t:bin(t).count('1')%2)
out['MAJ_3']=run('',3,lambda t:int(bin(t).count('1')>=2),True)
for n in (2,3,4):
    out[f'T2_{n}']=run('',n,lambda t,n=n:int(bin(t).count('1')>=2),True)
# all 3-input functions
d={}
for tt in range(256):
    s,_=C.size(3,lambda t:(tt>>t)&1); d[tt]=s
out['all3_hist']={k:list(d.values()).count(k) for k in sorted(set(d.values()))}
# 4-input symmetric
sy={}
for v in itertools.product((0,1),repeat=5):
    s,_=C.size(4,C.sym(4,v),symmetric=True); sy[''.join(map(str,v))]=s
out['sym4']=sy
print(json.dumps(out))
