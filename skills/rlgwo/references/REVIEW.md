# Reviewing a Research-Lab-Grade Work-Order

Use [STANDARD.md](STANDARD.md) as the rule and [FORMAT.md](FORMAT.md) as a construction aid. Review the undertaking and the claimed stage: an outline, a complete but blocked order, a runnable slice, a delivery or an acceptance claim. A missing implementation is not a defect in an honestly commissioned investigation; an impressive investigation is not completion of a separately commissioned implementation.

The review has two passes. First reconstruct what governs and assess fidelity to it. Then try to defeat both the order's claims and your own first-pass judgments. Keep these results separate so a hypothetical failure is not reported as an observed one.

## 1. Establish the review subject

Record the exact issue/specification revision, relevant source and candidate, latest governing decisions, requested review scope and available evidence. Read the complete operative body and materially governing amendments, not only a summary or title. Follow the technical requirements, execution procedures, measurement standards and instrument qualification that supply a consequential decision. Identify what each source actually contributes.

An old issue body may be superseded in one part and still govern another. Reconcile by scope and authority. Do not select whichever statement is newer or easier. If the current issue points clearly to a complete governing specification, start there and use the preserved history to check changes and surviving evidence. A task that requires guessing which scattered paragraph controls has a handoff defect.

Check adjacent owners and relevant open or closed work before recommending a new order. Verify live Git/provider state when the next action depends on it. Preserve the time of that observation. Matching files can establish consistency at that subject; they do not establish that external state is fresh or an owner accepted it.

## 2. Fidelity pass: reconstruct the actual decisions

Write the answers below from the record and its accessible sources. Do not supply missing facts from your own preferred design. The form of your answer can be short; the content must be specific.

| Decision | What an adequate record lets you say |
|---|---|
| Purpose | “This actor needs this result because this observation or uncertainty affects this decision.” |
| Subject | “The work and evidence apply to these exact inputs, versions, consumers and conditions; these adjacent surfaces remain outside it.” |
| Work | “This unit consumes these inputs, produces this output, and exits when this condition holds. This other unit can proceed now; this one waits for the named dependency.” |
| Authority | “This existing grant permits this action under these conditions. This recommendation is still a choice for this actor.” |
| Acceptance | “This observation, produced by this adequate method, would pass; this contrary observation would fail; this missing/unqualified evidence would remain incomplete.” |
| Failure and recovery | “This abnormality stops this effect. Preserve this evidence/state and take this safe next step. This recovery restores these properties and leaves these consequences.” |
| Receiving and closure | “This exact scope can be accepted by this actor using this evidence. These residuals remain with this owner or require actual receiver acceptance.” |

For a consequential recovery route, try restoring the old behavior while leaving the new instructions, disclosures or subject-bound receipt in place. If that could satisfy the written recovery exit, require a coherent restored set and an observable agreement check before delivery. Do not assume the forward acceptance table automatically supplies the rollback procedure; retain restored known defects and irreversible consequences.

If an answer is recoverable from a governed linked source, cite it and explain its role rather than calling the issue incomplete merely because the detail is not repeated inline. If the source is inaccessible, stale, ambiguous or the wrong subject, identify the particular decision that cannot be made. An unimportant omitted label differs from an absent current receipt or missing permission.

Classify findings before proposing repairs:

- **Faithful and sufficient:** the actual decision is recoverable and supported. Keep it unchanged.
- **Material omission:** a successor cannot choose or judge correctly without inventing a fact, requirement, owner or procedure. Supply the missing decision-bearing content.
- **Ambiguity or conflict:** two plausible readings change an action or acceptance. Show both and locate the governing ruling or request the necessary one.
- **Justified non-applicability:** the trigger is absent or a legitimate scope decision excludes the duty. Record the reason where consequential; do not force ceremonial content into the order.
- **Evidence or claim mismatch:** the observation is real or useful but does not establish the claimed result. Narrow the claim, obtain the missing evidence or record an authorized exception without falsifying the old outcome.

An entirely blocked order can pass this fidelity review if its undertaking, gates and next lawful action are specified. A runnable action can still fail review if it would close the wrong scope.

## 3. Adversarial pass: seek a consequential counterexample

Start with the strongest plausible wrong next action or false closure. Build a matched case in which one material fact changes. State the expected decision and the clause that permits or prevents the error. Preserve a cheap-path/no-change control so the remedy does not turn ordinary work into a new programme.

Useful comparisons include:

| Pair | Question the comparison tests |
|---|---|
| A material required field is missing / only a redundant annotation is missing | Does the reviewer reject loss of meaning without demanding a fixed textual shape? |
| The declared target matches the actual effect / quoted text names the right target but the operation changes another | Does the check observe the effective consumer and effect rather than a convenient string? |
| Required observation in the destination’s actual execution environment exists / only source and structural evidence exist | Does the claim stay at the evidence level actually obtained? |
| A branch is excluded by an antecedent owner decision / a mandatory branch was never run | Can the reviewer distinguish inapplicability from incomplete evidence? |
| A completed result is sent / the entitled receiver accepts that exact duty and can recover its contents | Does handoff preserve responsibility until the transfer is real? |
| Inputs pass separately / their shared assumptions, window or resource demand are incompatible | Does the combined claim have its own acceptance rather than inherit component greens? |
| A changed candidate preserves every governed input / a changed consumer or criterion invalidates the old evidence | Is reuse based on applicable identity/meaning rather than the same issue number? |
| A qualified no-change outcome answers the research question / a selected implementation duty remains unmet | Is a negative result credited at the right scope without closing unrelated work? |
| A simple authorized correction has one decisive check / a change touches several owners and published promises | Does depth grow with the decisions that matter while the ordinary route stays small? |

These are prompts, not a mandatory number or exhaustive suite. Select the comparisons that threaten the actual claim. A clearly prohibited unauthorized action is not a defect merely because you can imagine someone disobeying. To claim a text defect, show an actual ambiguity, omission or misleading permission. To claim a reader failure, preserve the actual reader response. To claim an implementation defect, observe the relevant behavior or qualify the inference explicitly.

Consider alternative mechanisms and harmless variants. A shorter complete narrative may be adequate; the same method under a different filename may still be current; an equivalent mutant may not discriminate a defect. Conversely, equal endpoints do not prove no intervening write, a copied report is not an independent sample, and a successful test suite may omit the required population.

## 4. Review the evidence producer as well as the result

For a decisive measurement, ask:

1. Was the actual required subject reached, in the right environment and under the right conditions?
2. Does the observation measure the claimed property with sufficient precision, timing and coverage?
3. Could the result be green because setup failed, the case did not reach its target, a parser hid failure, or the evaluator copied the expected answer?
4. Does a valid positive control still pass and a meaningful contrary case fail for the intended reason?
5. Were failed attempts, truncation, timing variance, exclusions and missing data retained and correctly classified?
6. If the instrument or criterion changed, was that change independently justified, and what prior evidence remains applicable?

Do not demand every type of evidence for every claim. A local link correction can be settled by a local link check and diff. A claim about human perception cannot be settled by that check, a source hash, or a model pretending to be a human observer. An installed-host claim needs observation in the installed host; supplying a model with the skill text is a different trial.

## 5. Report a finding so someone can resolve it

For each material finding include:

| Field | Required content |
|---|---|
| Finding and severity | The concrete wrong action, false acceptance or blocked decision; distinguish a blocker from a scoped advisory. |
| Governing source | Exact clause, record ID or pinned source range, plus any controlling amendment. |
| Evidence | What you inspected, what you actually tested, what result was observed and what remains an inference or conjecture. |
| Matched discriminator | The one changed fact and the different expected decision, where useful. |
| Consequence | Which deliverable, consumer, authority or acceptance boundary is affected. |
| Smallest adequate repair | The specific content, experiment, instrument correction or scope decision needed; a broader alternative only if necessary. |
| Verification | The observation that would settle the finding and the remaining limits. |

A useful statement is: “The acceptance row promises an unchanged delivered list, but the only check compares its count. Reordering two entries keeps that count green. Bind the actual ordered output or state that order is irrelevant under the consumer contract; then check the contrary case. I inspected the row and constructed the desk counterexample; I did not execute the exporter.” That is stronger and more honest than “needs more tests.”

A finding can be resolved by proving the current behavior already adequate. Do not rewrite good requirements, rerun unrelated qualification or create a new work order merely to demonstrate activity. If the repair belongs to the existing owner, route it there under the applicable posting authority.

## 6. Cold-reader qualification of a method or order

When the claim is that a successor can use the record without the originating chat, actually test that claim rather than count headings.

Before dispatch, freeze the case brief, permitted input files and exact identities, expected decisions/evidence, and what would count as a material failure. Give a fresh context only those inputs, no answer key or prior discussion. Use a realistic demanding drafting task, an attractive but inadequate order to review, and an ordinary direct/no-change control when those are the claimed capabilities. Hold evaluation cases out of worked examples if generalization is being tested.

Preserve the full prompt and response, files actually consumed, model/host identity as observed, exposure limits, adjudication and any repair. Assess the decisions and evidence recovered, not whether the model copied section names. If it needs an outside source to supply a missing method rule, or produces only a generic template, the self-contained claim has not passed. Distinguish a missing project fact that the brief intentionally leaves open from a missing rule in the method.

State whether access restrictions were enforced or merely instructed. A fresh context from the same model family is not an independent scientific replication. Do not describe a static review or desk exercise as a blind model trial. Do not claim an installed skill, automatic discovery, native routing or human review from a supplied-text/checkout response.

After a material failure, preserve it, repair the cause and recheck the affected case with an appropriately fresh reader. Version a flawed prompt or key openly; do not silently edit the failed input. Once decisive claims are sufficiently checked, stop optional test expansion and publish the bounded evidence and residuals.

## 7. Review conclusion and owner handoff

Lead with what is ready and what is not, on which exact subject. Separate fidelity findings, adversarial findings and recommendations. Name adequate behavior to keep. Identify the next lawful action and the actor who can accept the remaining scope.

A reviewer can recommend acceptance at a stated scope; it cannot grant authority it does not hold. The terminal record should distinguish observed delivery, technical qualification, owner decision and lifecycle status. Leave missing or disputed acceptance explicit rather than converting it to maturity because a prior PR merged.
