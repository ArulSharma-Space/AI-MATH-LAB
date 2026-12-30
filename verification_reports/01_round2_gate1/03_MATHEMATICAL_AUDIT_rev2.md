# 03 — Mathematical audit, revision 2 (supplement)

Prepared 2026-12-29, 22:00 UTC (3:30 AM IST, 30 Dec). This is a supplement to `03_MATHEMATICAL_AUDIT.md`. That first draft is preserved unchanged. Where this file revises a section, the revision here replaces it for audit purposes. The first draft stays as the record.

Requested edits and what happened:

| # | Requested edit | Done? |
|---|---|---|
| 1 | Unblock Part I: audit Results A and B | **No. The uploaded files did not arrive** (see §1). Part I stays blocked. |
| 2 | Tighten II.3: monotone Lean circuit vs B2 with output negation | Yes (§2) |
| 3 | Tighten II.5: output-gate edge case and negation propagation | Yes (§3) |
| 4 | Clean Part III: locality fan-in note; unverified leads | Yes (§4). The fan-in note is recorded only as your description, because `ed_local.py` did not arrive. |
| 5 | Gate boundary: completion decision and research state | Yes (§6) |

---

## 1. Part I (Results A and B): still blocked, because the files did not arrive

Your message of 21:55 UTC says the bundle is being uploaded. At 22:00 UTC I checked:
- the message itself, which has **no attachments**;
- the project's shared folder, all subfolders, including the upload area (`uploads/`), which does not exist, so nothing has ever been uploaded to this project.

**Not received (all of them):**

| File | Status |
|---|---|
| `P vs NP — attempt log, round 1.pdf` | MISSING (not received) |
| `P versus NP literature review and barriers.pdf` | MISSING (not received) |
| `P versus NP literature review and barriers (1).pdf` | MISSING (not received) |
| `round1_results.txt` | MISSING (not received) |
| `e1_pigeonhole.py` | MISSING (not received) |
| `e2_xorsat.py` | MISSING (not received) |
| `e2b_extend.py` | MISSING (not received) |
| `e2b_regular_xorsat.py` | MISSING (not received) |
| `ed_local.py` | MISSING (not received) |
| `PvsNP_Round1.lean` | MISSING (you said it was not attached). All source-level claims stay UNVERIFIED. |

Rule 13 of your directive forbids inferring file contents from names, summaries or earlier AI responses. So I have **not** written a 10-step audit of Result A or Result B. Writing one now would mean auditing my own guess of what the attempt log says, presented as if it were your proof.

**Likely cause:** files attached in a different workspace or chat do not carry over to this project. Attach them directly to a message in this thread (the paperclip in this thread), and I will start Part I straight away.

---

## 2. Revised II.3 — P2-10 / P2-11: which circuit model each check uses

### 2.1 Three models, kept separate

| Model | Where used | Gates allowed | Output negation | Size counts |
|---|---|---|---|---|
| **M-mon** (monotone) | `PvNP.lean` (`Op` = `and` / `or` only); the Python re-check | AND, OR (fan-in 2) | not available | gates |
| **M-B2** (full binary basis, as defined in D3) | the Doc's definition of C(f); the theorems P2-12, P2-14 | any of the 16 functions {0,1}² → {0,1} | not needed (see 2.3) | gates |
| **M-circ** (normalised B2) | `circ.py` | the 5 normal, non-degenerate gates: AND (0,0,1), OR (1,1,1), XOR (1,1,0), a∧¬b (0,1,0), ¬a∧b (1,0,0), with each triple listing the outputs on (0,1), (1,0), (1,1) and output 0 on (0,0) | **yes**: one free negation of the output (`neg` flag) | gates |

(Each triple is read off the clauses in `circ.py`: the constant-0 gate and the two projections are excluded, which leaves 8 − 3 = 5 operations.)

### 2.2 What each check actually establishes

1. **Lean (`t2Circuit9_correct`, `t2Circuit9_size`)** proves: *this particular M-mon circuit with 21 gates computes T2_9 under `evalGates`.* So C_mon(T2_9) ≤ 21, where C_mon is the minimum monotone size. Lean says nothing about B2 or circ.py.
2. **From M-mon to M-B2 (not in Lean, a one-line argument):** AND and OR are 2 of the 16 B2 functions, so every M-mon circuit is an M-B2 circuit with the same number of gates. Hence C(T2_9) ≤ C_mon(T2_9) ≤ 21. **The inference goes one way only.** B2 lower bounds do not give monotone lower bounds, and monotone lower bounds (for example Sergeev's 2n + Θ(√n)) do not give B2 lower bounds. B2 circuits can use XOR and negations, so they can only be smaller or equal.
3. **From M-mon to M-circ:** AND and OR are normal gates (output 0 on (0,0)) and non-degenerate. T2_9 has T2_9(0…0) = 0, so `circ.py` would set `neg = False`. So the same 21-gate circuit is also a valid circ.py circuit. **But circ.py was never run at n = 9.** The 21-gate circuit came from `grid.py` and was checked by Lean and Python. No SAT result exists for n = 9.
4. **circ.py's output negation (M-circ vs M-B2):** a circuit with a free output negation can be turned into one without it, with the same gate count, by replacing the last gate's function g with ¬g. The negated gate is still a B2 gate. So for any f that is not a literal (true of T2_n, n ≥ 2), min size in M-circ = min size in M-B2. This is why the values circ.py reports (P2-01 … P2-06) are B2 values. It assumes the normalisation is complete (CODE-01) and the encoding is sound (CODE-05 is not, as coded).

### 2.3 Revised verdicts

- **P2-10:** PROVED (by explicit construction) and FORMALLY VERIFIED for the M-mon statement C_mon(T2_9) ≤ 21. The B2 statement C(T2_9) ≤ 21 is PROVED by the inclusion M-mon ⊆ M-B2, which is **outside** Lean.
- **P2-11:** "C(T2_n) = 3n − 5 for all n" is a B2 statement. It is refuted by P2-10 together with that inclusion. PROVED. KNOWN RESULT in substance (Dunne). The extra fact that the monotone value is also ≤ 21 < 22 is a stronger, separate statement. Round 1 never stated it, and I register it as a new claim, P2-10m.

---

## 3. Revised II.5 — P2-14: the output-gate edge case, in full

Setting: a minimum M-B2 circuit for T2_n, n ≥ 3. Variable x_i feeds two different gates H1 and H2 (from step (d) of II.5). We set x_i = 0 and must remove **both** H1 and H2 while keeping a correct circuit for T2_{n−1}.

**Two tools.** Both rest on the fact that B2 is closed under negating an input or the output of a gate. If g is a B2 function, then so are g(¬a, b), g(a, ¬b) and ¬g(a, b).
- **(T1) Bypass a unary gate.** Suppose gate H, after the restriction, computes u or ¬u for one wire u. Delete H. For every gate R that read H, rewire that input to u. If H computed ¬u, replace R's function by the one that negates that input. Each R stays a single B2 gate. Cost: −1 gate, +0 elsewhere.
- **(T2) Negate a gate's value without adding a gate.** To make gate u output ¬(its old value): replace its function g by ¬g. Then, for every *other* gate R that reads u, negate R's corresponding input, as in (T1), so that R's behaviour is unchanged. Cost: 0 gates. **This compensation is the step that is easy to forget.** Negating u's function alone would corrupt every other reader of u.

**The unary-gate fact.** After x_i = 0, a gate that reads x_i and wire w computes one of: constant 0, constant 1, w, ¬w.

Only one gate is the output (the last one). Write H2 for the output if one of the two is the output. Then H1 is not the output.

**Case A: neither H1 nor H2 is the output.** Each becomes constant or unary. A constant gate is deleted and its readers are simplified (they become unary or constant, which removes further gates or leaves them; never adds any). A unary gate is removed by (T1). Net −2 or better. ✓ (This is the case Round 1 covered.)

**Case B: H2 is the output.** Let w be H2's other input. After x_i = 0, H2 computes 0, 1, w or ¬w.
- **B0. H2 becomes constant.** Then the restricted circuit computes a constant. But it must compute T2_{n−1}, which is not constant for n − 1 ≥ 2. So this case cannot happen in a correct circuit. ✓
- **B1. w is not H1.** The output is now w or ¬w. Since T2_{n−1} (n − 1 ≥ 2) is not a literal, w is a gate, not a variable.
  - Delete H2. The new output wire is w.
  - If H2 computed ¬w, apply (T2) to w. Its function is negated and its other readers are compensated. Zero extra gates.
  - Remove H1 by Case A reasoning: constant or (T1). H1 is not the output.
  - **Interaction check:** if H1 reads w, or w reads H1, the order of operations does not matter. (T1) and (T2) only re-label inputs and functions; they never add gates. And H1 is never the new output, because w ≠ H1.
  - Net −2. ✓
- **B2. w is H1** (the output reads x_i and H1, and H1 also reads x_i). After x_i = 0, H1 computes 0, 1, u or ¬u for its other input u, and H2 computes H1 or ¬H1. So the output is a function of u alone: 0, 1, u or ¬u.
  - Constant is impossible (as in B0).
  - So the output is u or ¬u, where u is a gate (it cannot be a variable, as in B1).
  - Delete H2 and H1, and make u the output. If the composed result is ¬u, apply (T2) to u, compensating u's other readers. The other readers of H1 (if any, besides H2) are rewired to u or ¬u by (T1).
  - Net −2. ✓
- **B3. What if u or w is itself one of the gates being deleted?** u is H1's other input, so u ≠ H1. u ≠ H2 because H2 comes after H1 (H2 reads H1). In B1, w ≠ H2 trivially. So no deleted gate becomes the output. ✓

**Model remark.** If instead we use M-circ (free output negation), Case B is even simpler. The negation goes into the free output flag and (T2) is not needed. Since min sizes in M-circ and M-B2 coincide for T2_n (§2.2 item 4), the lower bound 2n − 3 holds in both.

**Conclusion.** Step (f) of II.5, C(T2_{n−1}) ≤ C(T2_n) − 2, holds in every case, including the case where one of the two gates is the output. P2-14 remains PROVED, with this as the explicit argument. It was INCOMPLETE as written in the Doc, which said only "absorbing negations into their successors". That is insufficient when the negation sits on the output, and when the absorbing gate has other readers.

---

## 4. Revised Part III (cleaned)

### 4.1 Locality row (replaces the Locality problems cell in the first draft)

Everything in the first draft's Locality row stands, and the following is added.
- **`ed_local.py` fan-in model.** Your message states that `ed_local.py` uses oracle fan-in **2^τ · l**. I have **not** seen the file, so this is recorded only as *your description*: UNVERIFIED. When the file arrives, the audit must establish:
  - what τ and l are, as functions of n;
  - whether 2^τ · l is polylog(n), n^{o(1)}, or larger;
  - how it compares with the oracle fan-ins in Chen et al. (2020), which are N^ε with N = 2^n for the MCSP/Formula-XOR case and poly(n) for MKtP/AC0-XOR (arXiv:1911.08297, opened).
  
  The locality barrier concerns the *specific* fan-in regime of each magnification theorem. So "Result B fits the locality picture" can only be decided after this comparison.

### 4.2 Source-status ledger for Part III

| Item | Status |
|---|---|
| Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam, ITCS 2020, arXiv:1911.08297 | Opened (abstract and body summary) |
| Williams, *Natural Proofs Versus Derandomization*, arXiv:1212.1891 | Opened (abstract only) |
| Kulikov et al., MFCS 2022, arXiv:2102.12579 | Opened |
| Kojevnikov–Kulikov, CiE 2010 (PDF) | Opened |
| Sergeev 2020, Diskretnaya Matematika 32(1) | Opened (abstract) |
| Aaronson–Wigderson, TOCT 1(1) 2009, DOI 10.1145/1490270.1490272 | Located only (bibliographic record) |
| Razborov–Rudich, JCSS 55(1) 1997, 24–35 | Located only |
| Baker–Gill–Solovay, SIAM J. Comput. 4 (1975) 431–442; Bennett–Gill, SIAM J. Comput. 10 (1981) 96–113 | Located only |
| Haken, TCS 39 (1985) 297–308, DOI 10.1016/0304-3975(85)90144-6 | Located only |
| Schnorr, Computing 13 (1974) 155–171 | Located only (via Kojevnikov–Kulikov) |

### 4.3 Unverified leads (not sources)

These appeared in searches or in the directive. **None has been opened. None supports any claim in this audit.** They are listed only so they are not lost.

| Lead | Why listed | Status |
|---|---|---|
| arXiv:2611.30887, title shown in search results as "A (17/7 − o(1))n Circuit Lower Bound for Binary-Encoded 3-SAT" | Possibly relevant to LR-33 (explicit NP lower bounds) | **UNVERIFIED LEAD.** Not opened. Title, authors, content and correctness all unchecked. Not cited as evidence anywhere. |
| Wilson (1985), named in your directive for Result A | Comparison target for Result A | **UNVERIFIED LEAD.** Not located. |
| Oliveira–Santhanam (2018), hardness magnification | LR-51 | **UNVERIFIED LEAD.** Not located. |
| Gäher–Kunze, Cook–Levin in Coq (ITP 2021) | Missing from the Doc's formalisation survey | **UNVERIFIED LEAD.** Seen in search results only. |
| Li–Yang (STOC 2022), 3.1n − o(n) | LR-31 | **UNVERIFIED LEAD** in this audit. |
| Impagliazzo–Kabanets–Kolokolova (2009) | LR-75 | **UNVERIFIED LEAD.** |
| Leighton's columnsort preconditions (as I recalled them in the audit plan) | Result B | **UNVERIFIED.** Must be checked against Leighton's paper before use. |

The first draft's row 8 described arXiv:2611.30887 as "listed only as a lead", and also said "17/7 ≈ 2.43 is still linear, so LR-33 would still hold". That second sentence relied on the unopened title. It is withdrawn. LR-33's status (UNVERIFIED) does not depend on this lead.

---

## 5. Updates needed in 01 and 02

These are **noted here, not applied**, because you asked that prior drafts not be overwritten. I will apply them as a new revision of each file when you say so, or fold them into the next revision.

**`01_COMPLETE_FILE_MANIFEST.md`**
- §1: no change. All 10 files are still MISSING. Add the note: "21:55 UTC upload announced; not received as of 22:00 UTC."
- No new hashes to add.

**`02_CLAIM_REGISTER.md` §2 (Results A and B)**
- No change in status. A-01 … B-03, X-01 and X-02 remain UNVERIFIED (source not received).
- Add to B-03's problems: "User states `ed_local.py` uses oracle fan-in 2^τ·l; not seen; UNVERIFIED."

**`02_CLAIM_REGISTER.md` §3 and §8**
- **P2-10:** change the status text to "PROVED (M-B2, via M-mon ⊆ M-B2, outside Lean) · FORMALLY VERIFIED (M-mon statement only)".
- **New claim P2-10m:** "C_mon(T2_9) ≤ 21 (monotone circuits)". Source: implicit in P1. Status: PROVED · FORMALLY VERIFIED. Not stated in Round 1.
- **P2-14:** problems cell to add: "Output-gate case and negation propagation to other readers not covered by 'absorbing negations into successors'. Closed in 03_rev2 §3."
- **§8 counts:** PROVED +1 (P2-10m), FORMALLY VERIFIED +1 (P2-10m). Other counts unchanged.
- **New §9 entry:** "2026-12-29 22:00 UTC: 03_rev2 written; P2-10m added; P2-10 and P2-14 notes revised; arXiv:2611.30887 reclassified as an unverified lead; no uploads received."

---

## 6. Gate boundary

**Completed work (Gate 1, all drafts)**
- 01 manifest, 02 claim register (137 claims), 03 audit Parts II–III, this revision, and the audit plan and gate report.
- Revision 2 tightened II.3 (model separation) and II.5 (output-gate case, negation propagation with compensation of other readers), and cleaned Part III (locality fan-in note, strict unverified-lead labelling, one withdrawn inference).

**Unresolved claims:** A-01 … A-05, B-01 … B-03, X-01, X-02 (all source-missing); most LR claims (sources not opened).

**Missing evidence:** all 10 files listed in §1; Round 1 SAT logs; the producer of `sym4.json`.

**Errors discovered in this revision:**
- The Doc's P2-14 proof is INCOMPLETE on the output-gate case (now closed).
- My own first draft drew an inference from an unopened source (arXiv:2611.30887). It is withdrawn (§4.3).

**Corrections made:** this supplemental file only. No original file and no prior draft was modified.

**Remaining tasks:** 03 Part I (Results A and B), then apply the §5 updates to 01 and 02 as new revisions.

**Gate-completion decision: Gate 1 is NOT complete.** The audit of Results A and B cannot be done until the files reach this thread. Gate 2 and Gate 3 have not been started.

### Research state record

- **Current gate:** 1, blocked on files.
- **Files inspected:** `PvNP.lean`, `circ.py`, `grid.py`, `run_bg.py`, `sym4.json`, Claude Doc rev 16.
- **Files expected but not received:** the 10 in §1.
- **Claims audited:** all Phase 2 claims (P2-*), the barrier claims, the code-level and Lean-level claims (statement level).
- **Claims rejected (INCORRECT):** CODE-05, CODE-08, CODE-12, LEAN-06, LR-73.
- **Exact next task:** when the files arrive, hash them, add them to 01 as a new revision, extract Results A and B verbatim into 02 as new IDs, and write 03 Part I (Result A first).

### Continuation instruction (paste into the next session)

```
Continue the P vs NP Round 2 audit, Gate 1. Read, in /round2_gate1/: 01_COMPLETE_FILE_MANIFEST.md,
02_CLAIM_REGISTER.md, 03_MATHEMATICAL_AUDIT.md, 03_MATHEMATICAL_AUDIT_rev2.md (supersedes II.3,
II.5 and Part III of the first draft), GATE1_AUDIT_PLAN_AND_STATUS.md. Gate 1 is NOT complete:
Results A (SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)]) and B (Element Distinctness via columnsort) are
unaudited because the attempt log PDF, ed_local.py and the other Round 1 files never reached the
project (PvsNP_Round1.lean was never sent; keep its claims UNVERIFIED). If the files are attached
now: hash them, write new revisions of 01 and 02 (apply 03_rev2 §5), then write 03 Part I in the
10-step format. Never modify originals or prior drafts. Do not start Gate 2 or 3.
```
