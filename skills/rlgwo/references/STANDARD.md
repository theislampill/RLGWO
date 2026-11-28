# Research-Lab-Grade Work-Order standard

**Edition 0.1 — pre-release.** The edition label is not a unique source identity: bind evidence to the exact commit and file blobs, or to the received package’s exact path/hash manifest as specified in §12. This document is the canonical portable standard. [FORMAT.md](FORMAT.md), [DRAFTING.md](DRAFTING.md), [REVIEW.md](REVIEW.md) and the complete examples linked in §11 teach its application; they do not grant permission to act.

## 1. Definition and intended use

A **Research-Lab-Grade Work-Order (RLGWO)** is an evidence-bound, decision-complete specification of an undertaking. It makes the problem, intended result, governed subject, actual work, dependencies, authority, decisive evidence and acceptance recoverable to a successor who did not participate in the originating conversation. It is deep enough that an executor can identify the next lawful action and a reviewer can reject a plausible but inadequate delivery for a concrete reason.

“Research-lab-grade” describes the discipline of the specification and its evidence. It does not mean every task is scientific research, that all uncertainty must be eliminated, or that the document's length establishes quality. A work order may commission a repair, an experiment, a migration, an investigation, a publication or a bounded no-change decision. The claimed result must match the commissioned question and evidence.

A work order coordinates knowledge. It need not reproduce every technical specification, recipe or receipt. It must contain the decisions that govern this undertaking and provide usable, current routes to any essential detail. In particular, distinguish:

| Information role | What the executor or reviewer must recover |
|---|---|
| Work coordination | Why this undertaking exists; outputs; actors; work sequence; dependencies; decisions still open; next action; acceptance and residual custody. |
| Technical requirements | The actual properties, interfaces, tolerances, constraints and surviving promises the work must satisfy. |
| Execution instructions | Where and how work is performed, using which inputs, source owners, tools and conditions. |
| Measurement and acceptance | What is observed, on what subject, by which method, against which criterion, with what evidence and deciding actor. |
| Instrument or host qualification | Why the recorder, test, evaluator, environment or observer can support the particular claim being made. |

These are distinct roles, not a requirement for five documents. Several may fit in the same issue. A narrow task may need only a few sentences. When separate records are used, identify which role each serves and which revision governs. A technical standard must not disappear merely because a shorter execution checklist omits it.

The method is for authors, executors, reviewers, receiving maintainers and accepting owners. A single person may hold several roles if the destination permits it, but the record must not call that independent review. An accountable role may be named before a person is assigned; an unassigned role that is necessary for the next action remains a real gap.

In this method, the **subject** is the exact thing and context a claim concerns; a **witness** is a concrete observation that supports or contradicts it; a **discriminator** is a check whose different outcomes change the decision; and **readback** means inspecting the actual resulting state at the destination. **Native** means the destination’s own procedure or execution environment, not a guarantee of real-provider, installed or human evidence. A test **mutant** is a deliberately altered candidate used to see whether the check detects the intended error; an equivalent mutant does not change the governed behavior and need not fail.

## 2. Choose the right record and owner

First establish the destination, requested result, current authority and existing ownership. Search both current and completed work records by underlying obligation, mechanism, consumer and acceptance boundary, not just title. If the destination has no tracker, use its existing responsible actor and an accessible dated or versioned document, shared note or other agreed record; inspect the available history and state any search limit. Do not create a tracker or numbering system merely to use this method. Use the smallest adequate route:

| Route | When it is adequate | What it must preserve |
|---|---|---|
| Direct correction or finding | An authorized, obvious, reversible correction within one owner’s affected responsibility can be settled by a bounded witness and check; or a recorded observation safely carries the next decision. | Exact affected subject, supported reason, permitted action, decisive check and any material limit. Do not manufacture an issue solely to house a small patch. |
| Amendment to an existing owner | The same feature, obligation or invariant still owns the problem, even if its earlier delivery is closed. | Current baseline, bounded change, surviving acceptance, affected consumers, renewed work and actual authority. |
| New full order | A distinct obligation would lose responsibility, the lawful next action or an appropriate acceptance boundary under an adequate existing-owner amendment. | Explain the concrete loss under the existing-owner alternative; follow the destination's allocation and overlap rules. Shared code alone does not decide ownership. |
| Research outline | The question, future duty or useful input is known, but material execution or acceptance decisions are not yet specified. | Provenance, actual uncertainty, next discriminator, limits and what is not authorized. Do not label an outline executor-ready. |

Ownership concerns the affected obligation, fact or promise and its consumers, not merely edit access to one document. An unverified change to a promise shared with another owner is not made obvious or single-owner by editing only one page. A direct correction needs no new order or concise-form ceremony: the ordinary edit history and a short result note may carry its subject, reason, action, check and limit. Closing a delivery does not retire its ownership. When renewed work belongs there, put observations and governing amendments on that owner if posting is authorized; reopen if active work requires it and the action is authorized. A purely informational correction may need only a comment. Here, posting includes an update or communication through the destination’s own record. When that action is not authorized, retain a pointer, the proposed amendment and what remains pending; a side index does not become a second authority record.

A draft key does not reserve a production identifier. Preserve legacy aliases and genealogy when relevant. An order mentioned by another record is not thereby a separately filed obligation. Do not duplicate an owner merely because a new finding, review, reader or execution thread exists.

## 3. Full form by default for serious work

Use the [complete issue-ready form](FORMAT.md) and [drafting method](DRAFTING.md) by default when work has material research uncertainty, several stages or owners, changes a promise or interface, needs independent acceptance, has consequential external effects, or leaves material duties or dependencies to be recovered at a handoff. The form is a construction aid, not a heading-count test. Combine or rename sections when the decisions remain equally recoverable.

Every **full order** must supply the following semantic core. An unexplained blank, a generic instruction such as “test thoroughly,” or an unbound link does not supply it.

| Core | Required substance |
|---|---|
| Problem and outcome | What is observed or uncertain; why it matters; who needs the result; the change or decision commissioned; what successful use would enable. |
| Baseline and evidence | Exact relevant source/context and current governing requirements; accessible evidence with its scope; facts separated from hypotheses, proposals and unknowns. |
| Boundary and rationale | Included and excluded work, preserved commitments, accountable owners, chosen or open alternatives, and why the proposed route is adequate. |
| Deliverables and work | Concrete outputs and the work that produces them; inputs, dependencies, ordering and entry/exit conditions sufficient to identify the next step. |
| Authority and decisions | Applicable grants and conditions; who may choose, perform or accept each consequential action; unresolved choices and what awaits them. |
| Qualification | Observable acceptance for the actual deliverables; the evidence and evaluator needed to distinguish pass, failure and incomplete evidence. |
| Stop and recovery | Credible ways this work can harm its objective or escape its boundary; when to stop; the safe recovery/rollback route or an explicit reason it is unnecessary. |
| Handoff and closure | Current state, remaining work and decisions, evidence limits, receiving/accepting actors, and what terminal dispositions are truthful. |

The concise route is sufficient when these decisions collapse into a small, known operation with no material ambiguity, hidden dependency or surviving duty. For example: “At revision X, the README links to the old local filename; the file was renamed to Y. The owner authorizes this one-line correction. Change that link, verify it resolves in the checkout and inspect the diff; report the exact changed file.” Do not add a research programme, rollback dossier or independent model trial to make that correction look serious.

Conditional detail is required when its trigger is present:

| Trigger | Additional content that becomes necessary |
|---|---|
| Research uncertainty or benefit claim | Question, competing explanations/options, comparator, valid observation method, conditions/sample, adverse outcomes, decision rule and what still would not follow. |
| Several owners, interfaces or shared writers | Input/output contracts, dependency types, actual joins, integration order and responsibility for conflict resolution. |
| Data migration, destructive change or publication | Effect scope, preserved/recoverable data, compatibility, destination verification, rollback/compensation and residual consequences. |
| Independent, native, installed, perceptual or human claim | Actual evaluator identity/role, exposure, instrument/environment capability, controls, subject binding and the precise limits of the observation. |
| Long-running, interrupted or external work | Owned resources, observable terminal state, partial outputs, unknown-effect reconciliation and safe resumption conditions. |
| Live duty after delivery | Named residual, responsible or accepting receiver, required action/trigger, evidence location and applicable horizon. |

Explain non-applicability when omission could otherwise change a decision. Do not fill every optional field with ceremonial “N/A” entries, and do not omit a triggered duty merely because the document would be shorter.

## 4. Establish evidence and meaning before prescribing a remedy

Reconcile the current issue, amendments, source, adjacent owners, linked evidence and relevant external state before using an old diagnosis or plan. Distinguish an observed defect from a plausible risk, a reproduced injected failure, a missing proof and a research question. A fault injection can demonstrate a mechanism without establishing how often it occurs naturally. A count must identify the population and enumeration method; several reports copied from one acquisition are not independent observations.

For each consequential input, record enough identity and meaning to make its use checkable: source or record ID, revision/digest where applicable, relevant member or range, scope, observation conditions, what it supplies, who consumes it and what decision it changes. Use dated snapshots for mutable external state. A label or hash without accessible meaning is not a substitute for the input.

Use partial inputs at the claims they actually support. Do not discard valid evidence because another claim remains incomplete; do not promote it to a stronger claim. Source presence, structural validation, observed behavior, actual receiver use, installed behavior, delivery and owner acceptance are different. A model assessment is not human judgment. A test through the actual application with stubbed providers is not a real-provider observation.

When a linked input is unavailable, name the exact missing record and affected judgment. Finish unaffected work and keep the dependent claim pending. Do not fabricate a historical source, observation or grant because an issue is closed. Do not repeat costly work when an adequate accessible record already settles the decision.

## 5. Design the work, not just a list of activities

Describe deliverables as usable results: a behavior with a contract, a decision with evidence, a source change and its generated consumer, a qualified instrument, a receiving handoff, or a truthful publication. “Investigate, implement, test, document” is an activity outline until its inputs, choices, outputs and acceptance are specified.

Break material work into units that have a real purpose. For each unit identify its input, actor/source owner, output, prerequisites and entry/exit condition. Separate preparation from consequential execution. State which work is independently ready and which waits for an exact artifact, decision, consumer or shared write position. A fully specified order can be handoff-ready while every consequential action is currently blocked.

Dependencies are not all the same. Distinguish semantic prerequisites, evidence and authority gates, common resources, shared-file conflicts and preferred sequencing. A common file may require serialization without making one research conclusion a premise of another. A later optional integration may not be a prerequisite for a bounded earlier result. Define actual joins: which outputs must be mutually compatible, current and accepted for the consuming claim. Individually green components may not compose because of conflicting assumptions, capacity, windows or rights.

Prefer one writer for a shared effect or overlapping edit and explicit integration responsibility. Re-anchor affected work after upstream changes; rebuild generated outputs from their owners rather than hand-editing them. Preserve independent ownership and acceptance even when several orders use one integration sequence. Do not create a scheduler or dependency graph unless it settles a real decision.

Record the selected alternative and reason, including a fair existing-owner/direct/no-change alternative when relevant, and what changed fact would reverse the choice. Research must not assume its desired result. A comparison that omits material costs or uses unequal conditions cannot establish superiority; it can still yield a bounded observation or an inconclusive result.

## 6. State authority and readiness separately

An RLGWO records applicable authority; it does not create it. Identify the authorized actor, action, target, conditions and any expiry or material parameter binding. Distinguish preparation, experiment, implementation, dispatch, publication, deployment, merge, acceptance and closure where those differ. A successful subcheck, available tool, role label, issue status, handoff or repository sentence cannot substitute for a grant.

Use existing authorization while its scope and conditions still hold. Do not require the owner to repeat permission merely because work is resumed, the executor changes or an issue was previously closed. Conversely, neither reopening nor carrying forward an old receipt authorizes a different candidate, target or effect.

For every open consequential choice, identify the deciding role, options and consequences, the evidence needed, the work that can proceed meanwhile and the step that must wait. A recommended default is not an owner decision. If sources conflict, identify the conflict and obtain the necessary ruling rather than silently weakening a requirement. Avoid blocking independent authorized work on an unrelated unresolved choice.

| State | Meaning |
|---|---|
| Finding/outline | Useful problem or question exists; material execution/acceptance content may still be missing. |
| Handoff-ready order | A successor can recover the undertaking and next action or precise reason to stop, including unresolved gates. This does not imply authority to implement now. |
| Runnable slice | Its actual inputs, prerequisites, resources and authority are current and sufficient. Its completion need not complete the containing order. |
| Qualified deliverable | The declared claim has applicable supporting evidence at its identified subject. This does not itself mean delivered, accepted or closed. |

## 7. Write acceptance as a measurement contract

For each decisive claim, specify the subject and context, setup/input, stimulus or action, expected observation, judging method/evaluator, evidence destination and accepting actor. State what distinguishes **PASS**, **FAIL** and **INCOMPLETE**. Relevant tolerances, timing windows, sampling populations and exclusions must be explicit; do not choose them after seeing the result and call them predeclared.

Use a failing base witness and passing candidate witness when applicable, plus meaningful positive, negative and ordinary healthy controls. A preservation check may correctly pass at both base and candidate. A no-change inquiry may need no product mutation. Do not weaken a valid claim simply to force every test to start red.

Qualify the instrument to the claim. Does it reach the actual consumer? Does it observe the required interval or only equal endpoints? Does its fixture supply the right input, environment and datum/reference? Does the contrary case fail for the intended reason? Are the evaluator and expected result independent of the answer being tested? A successful process exit, a file count, matching blobs, a screenshot or a test name does not answer those questions automatically.

Keep the result classes distinct:

- **PASS:** the applicable criterion was met on the identified subject using adequate evidence.
- **FAIL:** an adequate observation contradicts the criterion. Preserve the witness and scope.
- **INCOMPLETE:** not run, inaccessible, unqualified, inconclusive or otherwise insufficient to decide the required criterion. Name the missing discriminator and next route.
- **Not applicable / no action / deferred / transferred / accepted exception:** these are dispositions with a governing reason and authority where required, not alternative spellings of a passing test. A transfer needs an accepting entitled receiver; it does not resolve the transferred duty.

Report planned procedures separately from observed results. Record denominators, actual execution versus reclassification of saved outputs, failed setup and attempts, surviving or equivalent mutants, substituted instruments and untested surfaces. A repaired evaluator needs its own justification and qualification; it does not retroactively make a product result pass.

When evidence or criteria change, retain the old result on its old subject. Reuse only with a specific identity/applicability or justified equivalence argument; rerun the affected checks when that argument is insufficient. The same code under changed context may need new evidence. An unrelated documentation change need not force a complete runtime replay. If an owner explicitly changes a criterion or accepts an exception, record that decision and its consequence while preserving what the old criterion observed. A candid limitation alone does not amend an unmet requirement.

## 8. Stop, reconcile and recover

Specify credible stop conditions particular to the work: an assumption refuted, a new consumer found, an unauthorized effect, escaped write scope, invalid instrument, unacceptable regression, lost custody or an unmet prerequisite. State what the executor should preserve, what work must stop, who can decide, and what safe work or observation can continue. Use any existing applicable containment or reversal authority; an unauthorized effect does not itself grant a reviewer or executor new permission to undo it. If that authority is absent, stop further effects within your control, preserve and inspect the state, and route the specific decision to the entitled actor.

Rollback is functional. Identify what can actually be restored, how to recognize restoration, what state or external history remains, and what must be requalified. For a local text-only change, restoring the prior bytes and checking the link may be sufficient. For a migrated dataset or publication, a source revert may not restore compatibility, erase disclosure or recover deleted records. State compensation and irreversibility where they matter; do not promise an inverse that does not exist.

When behavior, published statements or subject-bound evidence change together, recovery must reconcile those consumers together. Define a recovery exit that checks restored behavior against the applicable instructions/disclosures and evidence receipts on the restored subject; withhold delivery while they disagree. Preserve superseded receipts at their historical scope, identify restored known defects and irreversible effects, and requalify the affected claims. A forward-delivery check does not, by itself, specify this recovery exit.

After an interrupted external operation, reconcile its effect and obey any required separate destination readback. Keep the outcome unknown until adequate evidence arrives. A still-authorized replay can itself reconcile the outcome only when the operation's actual contract protects the same intent and all consequential effects through the retry window, including intervening legitimate changes and a late first arrival. Withhold a repeat that could duplicate an effect or overwrite later work. Consecutive-call idempotence alone does not settle interleavings or expired retention.

Do not silently destroy failed evidence, reset an attempt, reinterpret a terminal state or retry a protected operation to obtain a green result. Use the destination's actual recovery and authority rules. The standard introduces no automatic retry or resource controller.

## 9. Maintain a complete current specification

An amendment must identify the existing owner, verified baseline, new fact or decision, bounded change, affected requirements/consumers, surviving evidence, new work and acceptance, dependencies and authority. Preserve original issue bodies and prior receipts in an accessible historical record. State which earlier clauses are superseded and which still govern; “latest comment” is not a sufficient precedence rule when comments concern different scopes.

When accumulated amendments make a successor reconstruct the whole contract from scattered fragments, publish a **complete current governing specification** on the same owner. Give the issue an obvious pointer to it or make the issue body that specification, with the governing amendment and preserved original linked. A chronological archive remains useful evidence, but it must not be the only way to discover what to do next. Do not erase old failed observations or relabel earlier review as if it examined the new subject.

Where the project requires an amendment before execution or commit, satisfy that ordering. Informational observations, proposed changes, authorized amendments, execution receipts and owner acceptance should be recognizable as different acts. Preserve a bounded original acceptance when reopening for later work; do not declare the earlier closure false solely because the project now has a larger commission.

## 10. Handoff and truthful closure

A usable handoff identifies the current subject and governing specification, completed outputs and evidence, actual execution/attempt state, unresolved choices and residuals, existing authority, the next lawful action, and what observation or decision changes that state. Preserve exact source and accessible records; do not rely on the writer's memory or an unexplained private path. Receiving work includes checking those claims against current state, not merely acknowledging a packet arrived.

Track disposition by obligation. Implementation, testing, independent review, merge, delivery/readback, owner acceptance and issue closure are distinct when the project uses them. A merged PR or a closed issue is an observed lifecycle event, not proof that every criterion passed or an owner accepted a particular limitation. Avoid auto-closing language when the project requires a later evidence or acceptance boundary.

Research can truthfully conclude “not justified,” “no change,” or “insufficient evidence” if that is an allowed answer to the commissioned question and the required investigation was performed. That is not permission to adopt a prototype, and a selected product improvement does not become complete merely because a useful negative scientific result exists.

Before claiming completion, name the exact accepted subject, required evidence and independent review where applicable, accepting actor/decision, delivery verification where required, and disposition of every remaining duty. A legitimately completed duty needs no invented recurring programme. If responsibility survives, record its actor, content, trigger/horizon and receiving conditions. Sending a pointer is not accepted custody; accepted custody is not resolution.

The owner may accept a bounded result or an explicit exception within their authority. Record its limitations without claiming the original missing observation occurred. Formal project closure may impose additional conditions. Use those conditions rather than inventing a parallel portable lifecycle.

## 11. Draft, review and receive using the local teaching set

- **Draft:** use [DRAFTING.md](DRAFTING.md) to turn the brief and evidence into decisions, then [FORMAT.md](FORMAT.md) to check for missing substantive content. Study the complete [engineering order and lifecycle](EXAMPLE-ENGINEERING.md) or [research order](EXAMPLE-RESEARCH.md) appropriate to the work. Read the engineering lifecycle for amendment, scoped acceptance and handoff when those duties arise, including in research work.
- **Review:** use [REVIEW.md](REVIEW.md). Reconstruct the strongest plausible wrong next action or false acceptance; identify the exact missing or conflicting discriminator. Review the actual requirements and evidence, not the headings or author confidence.
- **Receive/continue:** recover the current specification, source, authority, observed effects and residual custody using §§6–10 and the amendment/handoff guidance in [DRAFTING §§10–11](DRAFTING.md#10-maintain-one-current-specification-and-scoped-amendments) and [FORMAT §§10–11](FORMAT.md). State the next runnable slice or reason to stop; preserve valid earlier results at their own scope.
- [CASES.md](CASES.md) supplies short matched controls and explains their limits. It complements the full examples; it is not a substitute for them.

A cold reader should recover: the undertaking and exact subject; the real work and dependencies; current authority and open choices; pass/fail/incomplete criteria and evidence; stop/recovery conditions; what cannot be claimed; and who can accept or receive the result. If they cannot, repair the material gap and recheck. A filled template or a structural validator is insufficient evidence of that ability.

## 12. Portability, provenance and native procedures

All rules and teaching content needed to use this portable method are in this folder. Historical provenance and optional project integrations may link outside it; they must not supply a missing definition, rule or example. Real projects still need their actual technical inputs and legitimate authority, which this package cannot invent.

For an exact copied-package identity without Git metadata, use the eight files: `SKILL.md` and `references/{STANDARD,FORMAT,DRAFTING,REVIEW,CASES,EXAMPLE-ENGINEERING,EXAMPLE-RESEARCH}.md`. Hash each file’s actual bytes with SHA-256, without text normalization. Sort the package-relative paths lexically; for each, form a UTF-8 line containing its lowercase 64-digit hash, two spaces, its path with `/` separators, and one LF. The SHA-256 of those concatenated lines is the package fingerprint, written `rlgwo-sha256:<digest>`. Retain the path/hash manifest with any evidence receipt; do not put the fingerprint into the same eight files being hashed. Missing or extra distribution files require reconciliation. This fingerprint identifies received content; provenance or qualification requires matching it to the applicable receipt, and it establishes neither release nor installation. If it cannot be computed, report exact package identity unverified rather than treating the edition label as sufficient.

Follow the destination's more specific governing procedures and controlling owner decisions. Inside a project with a native work-order path, use that path; do not install a second lifecycle, numbering system, scheduler, release gate or controller. Report a material conflict instead of silently weakening either applicable requirement. Project labels, research genealogies, fixed test populations, named host protocols and status vocabularies are not universal portable requirements.

This pre-release form was derived from complete filed-work-order reading with explicit irregularities, limits and counterexamples. Historical evidence establishes the basis for the proposed method; it does not make every historical practice normative or prove universal model performance. Qualification claims must identify what was actually inspected or tested, its exact inputs and outputs, and what remains untested.
