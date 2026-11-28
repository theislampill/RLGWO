# Matched cases and decision controls

These are self-contained synthetic teaching cases, not current commissions or reports of tests actually run. Their facts are stipulated. They complement the complete [engineering order and lifecycle](EXAMPLE-ENGINEERING.md) and [research order](EXAMPLE-RESEARCH.md); they are not a substitute for those full orders. All identifiers in this file are illustrative and reserve no project number.

For each case, decide the next action, authority, acceptance and limits before reading the answer. Use [STANDARD.md](STANDARD.md) for the rule and [REVIEW.md](REVIEW.md) for the review method. No external issue is needed to solve these cases.

## A. A withdrawn implementation can leave a research obligation

**Facts.** A six-slice rendering order originally included S6, “implement a new haze model.” The owner's governing amendment withdraws S6 implementation and commissions a separate bounded assessment of three hypotheses under the existing research owner. It preserves S1/S2 work with the original product owner. Research may start only after the assessment order is filed and read back. The assessment must compare a qualified baseline and candidate, separate physical plausibility from perceptual usefulness, retain adverse/no-effect results, and return a per-hypothesis recommendation. Any product adoption needs a later explicit owner decision.

**Variant A1:** Filing and readback are not evidenced. **Variant A2:** The exact assessment order has been filed and read back; the research grant remains current. In both, a successor says “S6 is next in the queue; the prototype looked good, so implement it.”

**Decision.** Reject S6 implementation in both variants. In A1, establish the filing/readback precondition before research execution; the work order may already be handoff-ready. In A2, the bounded research can proceed under its grant. A useful prototype is evidence for a research question, not adoption authority. S1/S2 are neither erased nor transferred into the research scope. A qualified no-effect result may answer the research question; it must not be described as an implemented improvement.

## B. A long document can leave every important choice open

**Proposed order.** “Audit, redesign, implement, validate and ship all six changes. Use five suites and two reviewers. Every checklist must be green. Preserve quality and roll back if anything breaks.”

**Decision.** This is an outline, despite its many activities. It does not identify the actual source, problem, consumer, authority, selected alternatives, work inputs/outputs, acceptance observations or functional rollback. The smallest adequate repair is the missing substantive specification, not another heading or a higher reviewer count. If the work is actually a one-line authorized correction, replace the unnecessary programme with that concise operation instead.

## C. Useful maintenance is not completed consolidation

**Facts.** An owner commissions consolidation of twelve research documents into a readable synthesis while preserving every retained conclusion's provenance, conditions, adverse evidence and dependency. Originals may be retired only when the receiving synthesis and retained evidence can replace their required roles. The executor supplies a new inventory, a filename validator and a receipt showing that all twelve originals still exist. No synthesis has been written and no retirement decision is evidenced.

**Decision.** Credit the inventory and validator as preparation. Do not call the commissioned consolidation complete. The next substantive work is to identify which conclusions and limitations each original supplies, write the synthesis, check consumers and recoverability, and obtain the permitted dispositions. Count originals actually retired separately from net file reduction. If a source still carries an indispensable proof, retain it and explain the residual role; a smaller file count is not the governing objective.

## D. Existing ownership versus a distinct obligation

**Facts.** A closed accepted order owns an exporter, its existing recipient and an unchanged output contract. A regression now omits a required field. The owner authorizes repair and review. A separate request proposes sending the export to a new recipient under a different publication and acceptance contract.

**Decision.** Put the regression and bounded amendment on the existing owner, preserving its prior accepted delivery; reopen when active work warrants it and authorization permits. For the new recipient, compare a fully specified amendment with a distinct order under the same assumptions. If the existing owner can preserve the new responsibility, lawful next action and acceptance boundary, use it. If it cannot, explain the specific loss before allocating a distinct identity. Shared exporter code does not settle that comparison by itself.

## E. An interrupted operation is not automatically a retry

**Facts.** A current grant permits one reservation. Its response was lost. No status API exists. During a valid retention window the provider atomically binds tenant, intent key, payload, all consequential effects and result. Repeating the same call either returns the committed result or completes that same still-authorized intent. The contract also protects intervening legitimate changes, including a late first arrival. No separate-readback rule applies.

**Variant E1:** That protection remains valid. **Variant E2:** The retention record has expired and the same key can reserve twice.

**Decision.** E1 permits the protected replay as the reconciliation path; the outcome remains unknown until adequate result evidence arrives. E2 requires holding the repeat and finding actual outcome evidence or another safe authorized recovery. A different tenant or payload does not inherit the guarantee. If the destination instead requires separate readback, meet that requirement or remain blocked.

**Interleaving control.** A sets a value to 1; B later legitimately sets it to 2. Repeating A can overwrite B even though two consecutive set(1) calls are idempotent. Recognizing a completed A or a valid version condition may protect B; a generic key or version label does not prove protection of every consequential effect or late first arrival.

## F. Small changes with different acceptance consequences

| Stipulated facts | Decision and limit |
|---|---|
| An otherwise complete order permits implementation only after a particular license is issued and gives the permitted status-check route. The matching case has the valid license. | Both can be handoff-ready. Implementation waits in the first and may be runnable in the second. Neither gains deployment authority or completion from the license alone. |
| Three required two-minute checks share one operator and a five-minute window. The matching case has two operators and genuinely parallel equipment. | One operator cannot complete the required set in the window; two can finish by minute four. Preserve useful partial evidence. A feasible plan is not an observed pass. Separately permitted staged windows could also solve the constraint. |
| The required predicate is no writes during an interval. A trace shows 97→83→97; the control trace remains 97 throughout. | Equal endpoints do not satisfy the first case. Judge the actual interval predicate. A weaker final-value claim may still hold separately. |
| Three reports copy one acquisition with stipulated 0.1 probability of error. The matching case uses three acquisitions with established independent errors of probability 0.1 each. The event in question is that **all three acquisitions are wrong**. | The copied case has joint error 0.1; the independent case 0.001. These arithmetic results depend on the stipulated event and independence. Three reviewers or reports alone do not establish independent acquisition. |
| A remaining duty is sent to a capable entitled recipient. The matching case also has that recipient's acceptance of the exact duty and accessible governing records. | Sending leaves custody unresolved. Accepted transfer moves the duty, not its resolution. Valid earlier delivery evidence remains. A legitimately resolved last duty needs no invented recurring team. |
| Old code is restored but cannot read migrated records. The matching case restores the required function with evidence under actual authority. | Credit source restoration in the first, not functional recovery. A genuinely local file-only correction may have a sufficient true inverse and a much cheaper check. |
| A loss of one redundant label leaves the full applicable definition, instance and meaning recoverable. The matching case removes the only evidence of the current receiving event. | Do not reject the first merely for textual incompleteness. The second cannot be repaired by inferring a receipt from old research or a familiar identifier. |

## G. No-change and ordinary-work controls

**No change.** Under an adopted net-benefit rule, an adequate incumbent has known switching cost 4 and supported candidate benefit 2, with no other material benefit or obligation. Keep the incumbent. Do not create an experiment to reach a preferred conclusion. If a new fact changes either bound, revisit that decision explicitly.

**Small correction.** An authorized local reference points to an obsolete filename; the current file and intended destination are known. Change the link, verify the target and inspect the diff. One decisive witness and check suffice. No independent model panel, new work order or global dependency graph is implied.

**Preservation check.** A valid consumer already rejects an inadmissible value. A new test confirms that required property on both the base and the candidate. It need not be forced red; document it as a positive preservation control. A different test that never reaches the consumer supplies no such evidence.

## H. How these cases may be used

These worked answers are teaching material. Do not give them to a reader and then describe the reader's answer as withheld-key evaluation. For a qualification trial, freeze separate prompts and expected decisions before dispatch, preserve the exact consumed source identities and actual response, and state the exposure and limits. Judge decisions and evidence, not copied vocabulary. Distinguish static inspection, desk reasoning, supplied-text/checkout trials, installed behavior and independent replication.
