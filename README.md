# RSI-KIT-4: clean-room reproduction kit for the strongest bounded-RSI records

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**
NO AUTHORIZATION → NO EXECUTION.

This kit lets anyone outside FIRME AI CORPORATION check, challenge and reproduce the three records
that carry CAIN-42's strongest *first-order* bounded-RSI evidence. It also carries the negatives
that bound them. It makes no new claim.

```
python3 verify_rsi_kit4.py <this directory>      # needs Python 3.10+ and `cryptography`
```

For each bundle, the kit checks that the OMEGA seal is ALLOWED and that the bound root matches.
It then runs the bundle's own standalone verifier with `python3 -I -B` from a fresh temporary copy.

## The four levels. They are never merged.

| level | meaning | status today |
|---|---|---|
| 1. Internal verification | Same team re-runs its own verifiers on its own records. | **Done** (this kit). |
| 2. Independent reanalysis | Someone else recomputes the statistics from the published raw rows with their own code. | **0** |
| 3. Independent reimplementation | Someone else rebuilds the mechanism from the paper description, without our code, and runs it. | **0** |
| 4. External reproduction | Level 3 run on fresh seeds and fresh tasks by an outside party, with results signed and submitted. | **0** |

A signature does not raise a submission's level unless its independence can be checked. Only
levels 2 to 4 count as independent work, and only when the submitter is not an author of CAIN-42
or an employee or contractor of FIRME AI CORPORATION. A paid review stays a paid review and is
labelled as one.

## What the records support, and what they do not

| record | seal | supported (first-order) | not supported |
|---|---|---|---|
| KSR-20 | OMEGA-000001636 | Diagnosis-guided improver vs frozen improver at the same 60-evaluation budget: train **0.6063 vs 0.4071**, transfer **0.3294 vs 0.2114**. Reaches a twice-compute control (0.5872) using 179 vs 696 evaluations. | Meta-selection chose the worse genome (0.5193). Re-applying it each generation gives no compounding (0.5117). Causal memory equals shuffled memory (0.6042 vs 0.6039). |
| KSR-92 | OMEGA-000002065 | Reusable class-level structure vs no sharing: held-out cost **0.153 vs 1.0** (CONFIRMED). Invariance learning CONFIRMED. | vs strong task-specific search: INFORMATIVE_NULL. vs a human-designed shared model: INFORMATIVE_NULL. Second-order and compounding vs compute-matched: INFORMATIVE_NULL. Cross-domain: UNDERPOWERED. |
| KSR-113..116K | OMEGA-000002107 | Regime learner +0.47 vs its predecessor and +0.12 vs BOCPD. Planner +0.04 vs frozen and +0.07 vs a human schedule. Knowledge-correction rule +0.078 vs the original and +0.040 vs textbook Bayes. | Every "improve the improver" contrast is NEGATIVE (116P E1 −0.008, 115 X1 −0.034, 116 D2 −0.08 to −0.09). The correction rule loses to informed Bayes (−0.008). |

**Bottom line:** first-order improvement is supported. No replicated second-order gain and no
recursive compounding has been shown in these records, or in PRS-1, META-1, IOP-2, ORG-1, CLW
or KSR-34.

**Deliberately excluded as a positive:** KSR-81R's "beats compute-matched / larger budget" and
"compounding" contrasts (P7, P8, P13). Its non-recursive controls reset their library every
generation, so they are no-inheritance controls, not compute-matched ones. See the KSR-143
phase-1 audit (`docs/evolution-ksr143/PHASE1_FORENSIC_AUDIT.md`).

**KSR-20 re-run (KSR-143R, same team, level 1).** The frozen engine was re-run on two fresh salts × 48 worlds:
`KSR20_REPRODUCED`. Diagnosis improver vs frozen improver: **0.598 vs 0.387** (+0.211, at least 0.05 on each salt);
transfer +0.136. Non-inferior to the twice-compute control. The meta-step is still worse (−0.099), and causal memory
still equals shuffled memory. This is an internal re-run, not an independent reproduction.

**KSR-81R missing control (KSR-143R phase 2b).** This control keeps its library across generations. At equal compute
(3x budget, 1.001x the full arm's operations, 40 fresh seeds), the recursive meta arm beats the frozen improver by only
**+0.043** (p = 4e-4). That is below the 0.05 SESOI: `NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE`. At 4x budget the frozen
improver ties.

KSR-143R is **not sealed or published yet**. Cite it as commit `a44b2e7ee` and `artifacts/ksr143r/KSR143R_REPORT.json`
in the CAIN repository. It has no OMEGA number or public URL.

## How to reach level 2, 3 or 4

1. Read `CHALLENGES.md`. It lists the alternative explanations we most want tested.
2. Level 2: recompute every statistic from the raw rows in `bundles/*/`, using your own code.
3. Level 3/4: rebuild the mechanism from the report text alone, then run it on your own seeds and tasks.
4. Fill in `SUBMISSION_TEMPLATE.json` and sign it with your own Ed25519 key. Publish your public key
   somewhere you control, then send the submission.

Submissions are published unedited beside the records, including FAIL results. No payment is offered.
The engine source of KSR-113..116K is withheld under the CAIN IP policy, so levels 3 and 4 are
reimplementations by design. Every withdrawn file's SHA-256 is listed in `bundles/ksr113-116k-recursive-improvement-2026-12-08/SOURCE_WITHDRAWN.json`
and matches the hash committed in its preregistration.

## Known packaging defect (disclosed)

The sealed KSR-113..116K bundle lists a Python bytecode file, `ksr115/__pycache__/verify_stats.cpython-314.pyc`,
in its manifest, but its own `.gitignore` excludes `__pycache__/`. A plain `git clone` therefore drops that file,
and the bundle verifier reports 384/385. This repository force-adds the file so the sealed bundle verifies
unchanged (385/385). The file is a by-product of running the verifier; it carries no evidence.
The first RSI-KIT-4 seal (OMEGA-000002116) is superseded because its verifier also walked `.git/` in a clone.
