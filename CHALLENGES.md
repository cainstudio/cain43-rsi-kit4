# Alternative explanations a reviewer should test

**KSR-20 (diagnosis improver)**
- Does the compute-matched control keep its inherited library across generations? If it resets, it is a no-inheritance control (the KSR-81R defect).
- Is the gain specific to the constructed residual families? Test it on a task family the authors did not design.
- Does a simpler rule capture most of the gain, for example "rank by count of unsolved targets" without the diagnosis step?
- Is the twice-compute comparison budget-equal in wall-clock as well as evaluations?

**KSR-92 (class reuse)**
- The positive is against "no sharing", which is weak. Against task-specific search and a human shared model it is null. Is there any setting where reuse beats a strong baseline?
- Is the polynomial class too easy, so that reuse is trivially optimal?

**KSR-113..116K**
- Regime learner vs BOCPD: is BOCPD tuned fairly (hazard rate, priors)?
- Planner vs the human schedule: who wrote the schedule, and was it fixed before the run?
- Correction rule vs informed Bayes: the rule loses. Is its win over textbook Bayes only a prior-misspecification effect?
- Every second-order contrast is negative. Is that a property of the editor space, or of the evaluation budget?

**Across all three**
- The same team built the worlds, the baselines, the evaluators and the verifiers.
- All seeds are ours except the KSR-115/116P drand beacon round.
