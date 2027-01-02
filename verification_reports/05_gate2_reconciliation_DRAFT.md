# 05 — Reconciling the two Gate 2 audits (02 = this project, 02b = external) — DRAFT, partial

Started 2027-01-02 by Claude (roadmap week 11, begun early while a long computation runs). **Audit document, new.**
Only the verdict tables were compared so far (02: 06 §4 and GATE2_STATUS §3–4; 02b: 06 "Research state record" and 04 §2.4 table).
A line-by-line comparison of the two 04 Python audits is still to do.

| Claim | 02 (this project) | 02b (external) | Reconciled status | Why / what is still needed |
|---|---|---|---|---|
| P2-02, P2-03, P2-05, P2-06 | PROVED, computer-assisted (drat-trim) | PROVED, certified at every smaller size (self-written checker + cross-solver agreement) | **PROVED** | Agree. 02's use of drat-trim answers 02b's open request for independent proof checking; this lab re-checked P2-03 again (check.sh). |
| A-01 (Result A) | KNOWN: special case of Chen–Hu–Ren Thm 1.5 (arXiv:2511.14038) | KNOWN: Aaronson–Wigderson Thm 5.6 (padding) and Chen–Hu–Ren Thm 5 (ITCS 2026) | **KNOWN RESULT** | Agree on the verdict; the theorem numbers differ (arXiv vs ITCS version). Record both; confirm numbering when the full text is read. |
| A-13 ("likely folklore") | corrected: understates a documented 2025 result | rejected | **INCORRECT** (as worded) | Agree in substance. |
| B-01 (Prop. B) | PROVED, conditional on Leighton | PROVED **unconditionally for m ≤ 256** (exhaustive check + 0-1 principle); conditional above | **PROVED conditional; m ≤ 256 claimed unconditional by 02b, NOT YET REPRODUCED here** | Reproduce the m ≤ 256 check with independent code before adopting it (roadmap week 10). |
| B-07 (columnsort correct) | KNOWN, citation UNVERIFIED | PROVED for m ≤ 256; KNOWN above (CLRS 8-7 statement opened) | same as B-01 | same |
| B-11, B-15, A-14 (cite the "earlier review") | UNVERIFIED (source missing) | source found (00_EARLIER_REVIEW_EXTRACT.md); B-15 rejected; Prop. 2 proof step rejected | **open** | Read 02b/00_EARLIER_REVIEW_EXTRACT.md against 02b/06 and decide each claim. |
| LR-73 (Williams and natural proofs) | INCORRECT (Gate 1 verdict kept) | INCORRECT flag **withdrawn**: general point consistent with Williams' abstract; ACC0-specific gloss unsupported | **provisionally 02b's split** | 02b gives a specific reading of the abstract; re-open the abstract (S14) to confirm. |
| LEAN-06 | INCORRECT | INCORRECT | **INCORRECT** | Agree. |
| LEAN-07 ("propext only") | version-dependent | version-dependent | **corrected (version-dependent)** | Agree. |
| EXP-B6 (fan-in table) | 9 rows exceed target: INCORRECT as labelled | same (E-5) | **INCORRECT as labelled** | Agree. |
| round1_results.txt gaps | 2 gaps (e2b n = 240; glucose n = 11) | same, plus errata E-3…E-9 | **errata adopted from 02b** | 02b's list is a superset; none contradicts 02. |
| LR-50, LR-52, P2-11 framing, P2-16, citation [47], Q1 σ boundary | not assessed | rejected / corrected | **open** | Check each against 02b/06 before adopting. |

**Net effect so far:** no disagreement on any PROVED, KNOWN or INCORRECT verdict. The open items are places where 02b went further (the earlier review; m ≤ 256 check; LR-73).
