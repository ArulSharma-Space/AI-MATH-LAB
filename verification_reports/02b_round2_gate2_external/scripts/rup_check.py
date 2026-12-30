#!/usr/bin/env python3
"""
Self-written forward DRUP/DRAT checker (Gate 2). Written because fetching and compiling the
standard checker drat-trim was blocked in this environment. It is much less battle-tested than
drat-trim and is used only for small proofs; treat its verdicts accordingly.

check(cnf, proof) -> (ok, info)
  cnf:   list of clauses (lists of non-zero ints)
  proof: list of lines as produced by pysat get_proof(): "l1 l2 ... 0" (add) or "d l1 ... 0" (delete)
Each added lemma must be RUP w.r.t. the current database, or RAT on its first literal.
The proof is accepted only if the empty clause is RUP at some point (or is added).
"""
from collections import defaultdict


class DB:
    def __init__(self):
        self.cl = []                     # clause literal lists
        self.alive = []
        self.watch = defaultdict(list)   # literal -> clause ids watching it
        self.units = []                  # ids of unit clauses
        self.key = defaultdict(list)     # sorted tuple -> ids (for deletion)

    def add(self, c):
        c = list(dict.fromkeys(c))       # drop duplicate literals, keep order
        if any(-l in c for l in c):      # tautology: never useful, store but do not watch
            cid = len(self.cl); self.cl.append(c); self.alive.append(True)
            self.key[tuple(sorted(c))].append(cid); return
        cid = len(self.cl); self.cl.append(c); self.alive.append(True)
        self.key[tuple(sorted(c))].append(cid)
        if len(c) == 1:
            self.units.append(cid)
        elif len(c) >= 2:
            self.watch[c[0]].append(cid); self.watch[c[1]].append(cid)

    def delete(self, c):
        k = tuple(sorted(set(c)))
        ids = self.key.get(k)
        while ids:
            cid = ids.pop()
            if self.alive[cid]:
                self.alive[cid] = False
                return True
        return False

    def propagate_conflict(self, assumptions):
        """Assign `assumptions` (literals set true) plus unit clauses; return True on conflict."""
        val = {}
        trail = []

        def assign(l):
            v = val.get(abs(l))
            if v is None:
                val[abs(l)] = l > 0; trail.append(l); return True
            return v == (l > 0)

        for l in assumptions:
            if not assign(l):
                return True
        for cid in self.units:
            if self.alive[cid] and not assign(self.cl[cid][0]):
                return True
        if any(len(self.cl[i]) == 0 and self.alive[i] for i in range(len(self.cl)) if False):
            return True
        i = 0
        while i < len(trail):
            fl = -trail[i]               # this literal just became false
            i += 1
            wl = self.watch[fl]
            j = 0
            while j < len(wl):
                cid = wl[j]
                if not self.alive[cid]:
                    wl[j] = wl[-1]; wl.pop(); continue
                c = self.cl[cid]
                if c[0] == fl:
                    c[0], c[1] = c[1], c[0]
                other = c[0]
                vo = val.get(abs(other))
                if vo is not None and vo == (other > 0):
                    j += 1; continue     # clause satisfied by other watch
                moved = False
                for k in range(2, len(c)):
                    lk = c[k]; vk = val.get(abs(lk))
                    if vk is None or vk == (lk > 0):
                        c[1], c[k] = c[k], c[1]
                        self.watch[c[1]].append(cid)
                        wl[j] = wl[-1]; wl.pop()
                        moved = True; break
                if moved:
                    continue
                if vo is None:           # unit: other watch must be true
                    assign(other); j += 1; continue
                return True              # all literals false: conflict
        return False

    def rup(self, lemma):
        return self.propagate_conflict([-l for l in lemma])


def check(cnf, proof):
    db = DB()
    for c in cnf:
        if len(c) == 0:
            return True, "empty clause in input"
        db.add(c)
    if db.propagate_conflict([]):
        return True, "input refuted by unit propagation"
    added = rat = deleted = 0
    for line in proof:
        toks = line.split()
        if not toks:
            continue
        if toks[0] == "d":
            lits = [int(t) for t in toks[1:] if t != "0"]
            if db.delete(lits): deleted += 1
            continue
        lits = [int(t) for t in toks if t != "0"]
        if len(lits) == 0:
            ok = db.propagate_conflict([])
            return (ok, f"empty clause {'derived' if ok else 'NOT RUP'}; lemmas={added} (rat={rat}) deletions={deleted}")
        if not db.rup(lits):
            p = lits[0]                  # RAT check on the first literal
            for cid, c in enumerate(db.cl):
                if db.alive[cid] and -p in c:
                    res = lits + [l for l in c if l != -p]
                    if any(-l in res for l in res):
                        continue
                    if not db.rup(res):
                        return False, f"lemma {added + 1} is neither RUP nor RAT: {lits[:8]}..."
            rat += 1
        db.add(lits); added += 1
        if db.propagate_conflict([]):
            return True, f"empty clause reached by propagation after lemma {added}; rat={rat} deletions={deleted}"
    return False, f"proof ended without the empty clause; lemmas={added}"
