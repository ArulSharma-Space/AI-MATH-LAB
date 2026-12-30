import sys, time, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import circ_fixed as C
n,s=int(sys.argv[1]),int(sys.argv[2])
tt=[int(bin(t).count('1')>=2) for t in range(1<<n)]
t0=time.time(); c=C.find_circuit(n,tt,s,symmetric=True)
if c: assert all(C.eval_circuit(n,c,t)==tt[t] for t in range(1<<n))
print(json.dumps({'n':n,'s':s,'result':'SAT' if c else 'UNSAT','secs':round(time.time()-t0,1),'circuit':c}),flush=True)
