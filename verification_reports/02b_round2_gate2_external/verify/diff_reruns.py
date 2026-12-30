import re, sys
R = open('round1_originals/round1_results.txt').read().splitlines()
def section(title_prefix):
    out, on = [], False
    for l in R:
        if l.startswith('=== '):
            on = l.startswith(title_prefix); continue
        if on: out.append(l)
    while out and not out[-1].strip(): out.pop()
    return out
def strip_time(lines, cols):
    """drop wall-clock columns (by index after split) for comparison"""
    res = []
    for l in lines:
        t = l.split()
        res.append(' '.join(x for i, x in enumerate(t) if i not in cols))
    return res
def cmp(name, a, b):
    same = a == b
    print(f'{name}: {"IDENTICAL" if same else "DIFFERENT"} ({len(a)} vs {len(b)} lines)')
    if not same:
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y: print('   R1 :', x); print('   G2 :', y)
        if len(a) != len(b):
            print('   extra R1:', a[len(b):]); print('   extra G2:', b[len(a):])
# ed_local: byte-identical expected
ed_r1 = section('=== ed_local'); ed_g2 = open('runs/ed_local.out').read().splitlines()
cmp('ed_local (all text)', ed_r1, ed_g2)
# e1: drop seconds column (last)
e1_r1 = [l for l in section('=== e1_') if 'not run' not in l]
e1_g2 = open('runs/e1_pigeonhole.out').read().splitlines()
cmp('e1 (all columns except seconds)', [' '.join(l.split()[:-1]) for l in e1_r1[1:]], [' '.join(l.split()[:-1]) for l in e1_g2[1:len(e1_r1)]])
print('   e1 G2 rows beyond R1:', e1_g2[len(e1_r1):])
# e2: compare all but timing columns: section A col 2 (seconds), C col 4 (median seconds)
e2_r1 = section('=== e2_xorsat'); e2_g2 = open('runs/e2_xorsat.out').read().splitlines()
def e2norm(lines):
    out=[]; part=None
    for l in lines:
        if l.startswith('A.'): part='A'
        elif l.startswith('B.'): part='B'
        elif l.startswith('C.'): part='C'
        t=l.split()
        if part=='A' and t and t[0].isdigit(): out.append(' '.join(t[:2]+t[3:]))
        elif part=='C' and t and t[0].isdigit(): out.append(' '.join(t[:3]))
        else: out.append(' '.join(t))
    return out
cmp('e2 (timings removed)', e2norm(e2_r1), e2norm(e2_g2))
# e2b: compare n, solved, conflicts, (drop median s and gauss s)
e2b_r1 = section('=== e2b_'); g = open('runs/e2b_regular_xorsat.out').read().splitlines() + open('runs/e2b_extend.out').read().splitlines()
def e2bnorm(lines): return [' '.join(l.split()[:3]) for l in lines if l.split() and l.split()[0].isdigit()]
a, b = e2bnorm(e2b_r1), e2bnorm(g)
cmp('e2b+extend (n, solved, median conflicts)', a, b[:len(a)])
print('   G2 rows beyond R1:', [l for l in g if l.split() and l.split()[0].isdigit()][len(a):])
