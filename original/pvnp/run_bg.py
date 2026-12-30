import sys, time, json
from circ import find_circuit, eval_circuit
n, s = int(sys.argv[1]), int(sys.argv[2])
tt = [int(bin(t).count('1') >= 2) for t in range(1 << n)]
t0 = time.time()
c = find_circuit(n, tt, s, symmetric=True)
if c: assert all(eval_circuit(n, c, t) == tt[t] for t in range(1 << n))
print(json.dumps({'n': n, 's': s, 'result': 'SAT' if c else 'UNSAT', 'secs': round(time.time()-t0, 1), 'circuit': c}), flush=True)
