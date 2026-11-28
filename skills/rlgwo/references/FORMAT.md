# The complete work-order form

Use this form by default for serious work under the triggers in [STANDARD §3](STANDARD.md#3-full-form-by-default-for-serious-work). Its purpose is to expose the decisions another executor or reviewer needs. Completing headings without supplying those decisions does not make an order ready.

The governing definition and requirements are in [STANDARD.md](STANDARD.md). [DRAFTING.md](DRAFTING.md) explains how to derive each section. [REVIEW.md](REVIEW.md) provides the review method, and [CASES.md](CASES.md) leads to complete examples. These are local references shipped with the method; no historical issue is needed to understand the rules.

## How to use the form

Copy the full form below and replace each question with a concrete answer, a precise governed reference, or an explicit unresolved decision. Remove instructional prompts from the filed order. Combine sections and state repeated answers once when that makes the result easier to use, while preserving their decision-bearing content. For a first draft, no-amendment history may be one sentence; unresolved inputs belong with their deciding actor and blocked work, not invented detail. Expand a work unit or acceptance case when a table cell cannot adequately express its conditions.

Use the single semantic-core table in [STANDARD §3](STANDARD.md#3-full-form-by-default-for-serious-work). For concise work its material decisions may collapse into a few clauses, including proportionate recovery or a reason no operational recovery is needed. The full form is the default for serious work because leaving those relationships implicit is likely to make somebody guess. A direct correction need not become an order at all.

Conditional detail belongs where the work creates the need. For example, migration needs state compatibility and recovery, a contested effectiveness claim needs a defensible comparison, and public delivery needs a receiving/readback condition. State why a material-looking branch is not triggered. Do not populate irrelevant machinery, invent a new owner, demand an experiment already settled by evidence, or repeat a permission request that an existing valid instruction already answers.

An order may be fully specified and still blocked. Identify the missing decision or input, who can supply it, what remains safely authorized, and what would release the blocked work. Do not call a blocked order runnable, and do not hide a required unanswered question behind a placeholder.

## Copyable full form

````markdown
# [Stable identity or draft key] — [Concrete outcome or question]

## 1. Current record and next action

- **Destination and existing owner:** [Where does this obligation belong? Which existing order, feature or responsible actor already owns it? If a new order is needed, what distinct scope cannot be preserved by amending the existing owner?]
- **Current specification:** [Version/date or other adequate identity; what body and amendments currently govern? Where is the preserved earlier record?]
- **State:** [Finding/outline / handoff-ready order, including its blocked work / runnable slice / qualified deliverable / another clearly defined native state. State what this means here; report delivery and acceptance separately.]
- **Next lawful action:** [A specific ready action with actor and inputs, or STOP/WAIT with the exact missing condition.]
- **Authority basis:** [Existing instruction or decision, its scope and relevant conditions. Distinguish granted actions from proposed or reserved effects.]
- **Acceptance responsibility:** [Who can accept the commissioned result, and under which existing responsibility or decision? A role name is a locator, not proof of authority.]

## 2. Problem, evidence and intended result

**Problem or research question.** [What is wrong, uncertain or newly needed? Who experiences the consequence? What decision does this order need to enable?]

**Current evidence.** [Describe the decisive observation, request or source judgment. Identify the exact witness and its limits. Separate reproduced behavior, reported behavior, hypothesis and proposed test.]

| Evidence or claim | Subject, source and date/version | What it establishes | What it does not establish / contrary evidence |
|---|---|---|---|
| [Observation, requirement or hypothesis] | [Recoverable locator and applicable subject] | [Bounded conclusion] | [Uncertainty, adverse result or population limit] |

**Intended result.** [Describe the useful state, deliverable or resolved question. State whose use or decision it supports. For research, name legitimate outcomes such as no change or insufficient evidence rather than preselecting a favorable result.]

**Why current arrangements are insufficient.** [Which existing protection, process or source permits the problem or leaves the question unanswered? If this is unknown, say what would discriminate the explanations.]

## 3. Subject, scope and constraints

- **Exact relevant subject:** [Source/version, document, data, instance, environment, physical item or other identity sufficient for the claim. Include mutable/external surfaces that affect the result.]
- **In scope:** [The behaviors, obligations, artifacts, populations and effects this order covers.]
- **Out of scope:** [Nearby changes or stronger claims that could be mistakenly inferred. Give a reason where the boundary affects a decision.]
- **Affected actors and consumers:** [Who supplies inputs, receives outputs, bears a material effect or has a distinct accepting right? Note actual disagreement or representation limits without inventing parties.]
- **Constraints:** [Applicable compatibility, resources, timing, access, privacy, platform or operational limits. Identify their governing source. Do not guess a numerical ceiling.]
- **Triggers and non-triggers:** [When does this work or a conditional branch become necessary? What ordinary case keeps the adequate simpler path?]

## 4. Chosen approach and substantive rationale

**Proposed approach.** [What will change, be investigated, be retained or be declined? Connect the intervention to the demonstrated problem or unresolved question.]

| Viable approach | Expected benefit / evidence | Cost, uncertainty or adverse consequence | Disposition and reason |
|---|---|---|---|
| [Chosen approach] | [Why it could meet the objective] | [Material cost and limit] | [Chosen, conditional or awaiting decision] |
| [Adequate rival, direct path or no change] | [Its strongest supported case] | [Its relevant limit] | [Retained, rejected or still unresolved, with reason] |

**Why this is sufficient.** [Explain why the selected scope addresses the problem without importing unrelated work. If the choice is obvious from existing evidence, state that reasoning without staging a new comparison.]

**What would change the decision.** [Name a disconfirming result, changed assumption, failed prerequisite or cost that would select another path.]

## 5. Governed information and source access

Identify the information needed to execute and judge the work. Several roles may live in one file; a row need not create a new document.

| Information role | Applicable content and version | Governed locator / responsible source | How this receiver obtains it | Consequence if missing or changed |
|---|---|---|---|---|
| Coordinating order | [Scope, sequence, decisions, rights and acceptance] | [This order and applicable amendments] | [Durable entry] | [Which work is affected?] |
| Technical requirements | [What the result must mean or satisfy] | [Exact governing specification or inline rule] | [Readable content, not just a title/hash] | [Which interpretation or action must wait?] |
| Execution instructions | [How to carry out the selected work safely and consistently] | [Procedure/tool contract, if needed] | [Required access/environment] | [Fallback or stop condition] |
| Acceptance / measurement standard | [What observations decide the claim] | [Case/oracle/method and applicable version] | [Evaluator and inputs] | [Which verdict cannot be issued?] |
| Instrument / host qualification, if required | [Why the observer, tool, setup or environment is adequate for that measurement] | [Applicable qualification and limitations] | [Evidence and actual consumer] | [Narrower supported claim or blocker] |

**Source precedence and conflicts.** [Which requirement/owner decision controls if records disagree? Name an unresolved material conflict rather than silently selecting the convenient source.]

**Recoverability.** [Can the intended receiver recover the actual applicable content without the originating chat? For restricted material, state the entitled access route and who can supply it. A digest binds content but does not supply access, meaning or permission.]

## 6. Authority, decisions and admission conditions

**Already authorized work.** [List the actions and targets covered by the existing commission, including relevant limits. Use valid existing authority without asking for it again.]

**Reserved or conditional effects.** [Identify only effects that actually require another decision: for example a scope change, live migration, publication, deployment, retirement or closure. Specify the condition and entitled actor. An implementation proposal alone grants none of them.]

| Open decision | Actual options and their consequences | Deciding actor / authority source | Evidence needed | Work affected and release condition |
|---|---|---|---|---|
| [Concrete unresolved choice] | [What changes under each option?] | [Existing entitled actor, or explicit missing authority] | [Smallest useful discriminator] | [Blocked slice; independent work that can proceed; what releases it] |

**Entry checks.** [Before the first action, what relevant source identity, access, safety, permission or dependency must be true? Keep routine reversible actions within their existing authorization.]

## 7. Work breakdown, dependencies and integration

Break the chosen work into units that each produce a meaningful inspectable output or decision. Local unit labels are for navigation; no particular numbering scheme is required.

| Unit and purpose | Inputs / governing requirements | Responsible actor and action boundary | Dependency and its type | Ready / entry condition | Output and destination | Done / exit condition |
|---|---|---|---|---|---|---|
| [U1: verb + bounded result] | [Exact inputs and source obligations] | [Who performs it; permitted write/effect surface] | [Hard predecessor, shared writer, receiving input, preferred order or none; explain why] | [Observable condition for starting] | [Artifact, evidence or decision another unit can use] | [What is checked, by whom, before this output is relied upon] |
| [U2: next meaningful result] | [Including the precise U1 output if needed] | [Existing owner / bounded contributor] | [Conditional or actual edge] | [Relevant gate] | [Concrete result] | [Acceptance or explicit unresolved disposition] |

**Sequence and permitted parallel work.** [Explain the critical order. Identify independent units, shared writers/resources, final integration responsibility and any serialization. Source adjacency or issue number alone is not a hard dependency.]

**Combined result.** [If several outputs must work together, identify the actual compatibility, capacity, timing, interface or meaning conditions. A passing component does not prove the whole combination.]

**Resources and stopping budget, when material.** [Applicable limits, how they are observed, and what happens at the limit. Do not invent agent counts, study sizes or fixed repetition quotas.]

## 8. Acceptance and evidence plan

Map every material obligation to a decisive check or an explicitly governed disposition. A planned test and an observed result are different records.

| Obligation / intended claim | Acceptance case or governed discriminator | Required result or permitted branch | Actual status and evidence | Accepting actor |
|---|---|---|---|---|
| [Requirement or commissioned question] | [Case ID / precise method] | [What would satisfy this obligation?] | [Initially not run; later exact result, subject and receipt] | [Who can accept this scope] |

### Acceptance case [A1: name the decision]

- **Claim and exact subject:** [Which claim is being judged, on which source/data/instance/environment?]
- **Setup and inputs:** [Relevant starting state, population, fixtures or observations; how they are selected and made available.]
- **Stimulus or action:** [What is performed or examined, through which actual route?]
- **Evaluator and governing rule:** [Who/what evaluates, by which rule or oracle, and why it is suitable for this claim? Identify required independence or instrument/host qualification only where the claim needs it.]
- **Pass observation:** [Concrete sufficient observation, including relevant quantitative tolerances or qualitative distinctions justified by the requirement.]
- **Fail observation:** [Concrete disqualifying observation. Include a plausible false acceptance the check must reject where material.]
- **Incomplete / inconclusive / unavailable branch:** [What missing or ambiguous evidence prevents a verdict? What next discriminator or narrower permitted conclusion follows?]
- **Controls and comparison, when needed:** [Positive/negative/contrary cases, baseline or viable rival, and what each distinguishes. Explain equivalent or irrelevant controls rather than counting them as independent failures.]
- **Evidence and custody:** [Where actual inputs, observations, evaluator result, subject identity, date/context and limits will be retained in a usable form.]
- **Accepting actor and decision:** [Who may accept the result and under what existing authority? A tool verdict or receiver report is evidence unless that actor actually holds the accepting right.]
- **Actual result, added after execution:** [PASS/FAIL/INCOMPLETE, exact subject, actual attempts and denominator where material, observation/evidence locator, failed setup or substituted instrument, untested surfaces and remaining limits, and the actual acceptance decision or outstanding gate. Never fill this with a planned result.]

[Repeat or reference an equally explicit governed case for the remaining material obligations. No fixed number of cases is required.]

**Evidence scope.** [Explain what source checks, model trials, simulations, copies, installed/native runs, public readbacks and human receiving do and do not establish in this order. Include only applicable layers.]

**Reuse and changed premises.** [Which prior evidence remains applicable, to what unchanged subject/meaning/conditions? What change would require reassessing dependent uses? Preserve historical results; do not invalidate unrelated evidence.]

## 9. Risks, stop conditions and recovery

| Credible failure or uncertainty | Why it matters here | Detecting observation / stop point | Safe next action / recovery | Responsible actor and limits |
|---|---|---|---|---|
| [Specific plausible failure] | [Affected result or party] | [Observable boundary, not “if something goes wrong”] | [Restore, retain old state, correct, compensate, investigate or wait] | [Who can act and what remains unapproved] |

**Rollback or functional recovery.** [What state can actually be restored? Identify preserved preimages or backups only where needed, compatibility of restored state, and the recovery check. Where behavior, instructions/disclosures and subject-bound receipts change together, name the coherent restored set and check their agreement before delivery; retain superseded evidence historically and name restored known defects. For received external effects, distinguish correction/compensation from pretending the effect never happened. For no-effect observation, say why no rollback procedure is needed.]

**Long-running work, if applicable.** [Identify owned resources, observable terminal state, retained partial outputs and the condition for safe continuation.]

**Unknown external outcome, if applicable.** [How will actual effect state be reconciled? A timeout or missing response is not proof of failure. Repeat only when the current authority and operation contract safely preserve the same intent and all consequential effects through the applicable retry window. Otherwise withhold the repeat.]

## 10. Current specification and amendment history

**Current governing view.** [Where does a fresh executor find the coherent active scope, requirements, work and acceptance criteria? Do not require them to guess which contradictory comment wins.]

| Amendment / effective point and verified baseline | Reason and evidence | What changes / what remains | Entitled decision or pending gate | Effect on work, evidence and current status |
|---|---|---|---|---|
| [Version/decision/date and actual prior subject] | [New finding or request] | [Exact affected clauses/subjects; preserved earlier scope] | [Actual authority for substantive change] | [Affected uses to requalify, independent work retained, next action] |

**History preservation.** [Where are the original order, prior decisions and adverse results retained? A new current specification supersedes their applicability only as stated; it does not rewrite their historical meaning.]

**Change handling.** [Who updates the current view and informs affected consumers? What discovery needs an informational correction, a bounded amendment, renewed work or a separate owner? Do not create a new order merely because the old delivery is closed.]

## 11. Delivery, handoff, residuals and closure

**Delivered result and receiving route.** [What exact artifact, decision or service is handed to whom, through which accessible route? What actual readback or receiving event matters? Distinguish prepared, sent, accessible and accepted.]

| Obligation / residual | Result class and terminal or continuing disposition | Evidence and remaining limit | Actual responsible actor / accepting receiver | Next action, trigger and horizon |
|---|---|---|---|---|
| [Accepted scope or unfinished item] | [PASS / FAIL / INCOMPLETE for the criterion; separately record a governed disposition such as declined, deferred, research-only or transferred with receipt. Not run and inconclusive remain INCOMPLETE.] | [Exact result; no unearned broader claim] | [Existing owner or actual accepted transfer; identify a missing receiver honestly] | [What happens next and when/by what event, only if a live duty remains] |

**Closure test.** [Which commissioned obligations are satisfied or have a disposition permitted by their governing authority? Which required gaps still prevent closure? A limitation statement alone does not amend an unmet criterion.]

**Accepting decision and effect.** [Record the actual entitled acceptance at its exact scope, and any separately required publication/closure authority. Successful tests, a merge or a closed tracker are not substitutes.]

**Continuing ownership and retirement.** [If a live duty or retained knowledge remains, identify its real owner, usable content, trigger and boundary. Do not impose perpetual service on otherwise completed work. Retire a predecessor only when the relevant scope has actually transferred or been validly ended; a link or promise is not receipt.]

**Final next action.** [The action another reader can take now, or the exact condition under which no further action is due.]
````

## Justified concise route

Use a concise order when the work is bounded enough that the full form would repeat answers already clear in one short record: for example, an obvious reversible correction with one accountable actor, a stable requirement and a decisive check. Record the reason. Brevity does not remove the semantic core, turn missing authority into permission, or justify omitting a material dependency or acceptance ambiguity.

Copy this smaller carrier when an order is useful and it is sufficient. A direct correction may instead use the ordinary edit record and a short result note; this carrier is not mandatory ceremony:

```markdown
# [Identity] — [Specific bounded result]

**Why the concise route is sufficient:** [Why the subject, decision, effect and check are straightforward; identify any relevant limit.]

**Problem and result:** [Observed witness or requested question, exact relevant subject/source, intended outcome and bounded scope.]

**Action and rationale:** [Who does what, using which applicable requirement; why this is the adequate direct/no-change path. Name a dependency only if real.]

**Authority and limits:** [Existing authorization and actual target/effects; any reserved decision or stop condition. Do not ask again for an already valid grant.]

**Check and acceptance:** [Setup/subject/action, evaluator, pass and fail observation, what would be incomplete, evidence location and accepting actor. Combine these in one sentence if unambiguous.]

**Recovery and continuation:** [Proportionate undo/correction or why no effect needs recovery; residuals if any; current next action.]

**Result, when performed:** [Actual observation and evidence, acceptance or unresolved gate, and any amendment. Until then say not run.]
```

Return to the full form when the short carrier hides a decision: disputed requirements, uncertain causality, competing viable approaches, meaningful interfaces or phases, several effect owners, changed evaluation, unknown external state, or continuing custody. Expansion is driven by the work, not by a word count or a need to display every possible control.
