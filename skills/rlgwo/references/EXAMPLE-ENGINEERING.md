# Complete engineering example: publish an archive index without losing its evidence

**Synthetic teaching example.** The archive, people, source labels, observations, grants and receipts below are invented. They demonstrate how a complete work order can be specified and maintained; they are not records of an experiment, a real publication, or RLGWO qualification. The inputs and essential contracts are included here. No private repository, historical issue or external document is needed to understand the decisions.

The example uses human-readable source labels because its complete small model is printed below. In real work, bind those labels to the actual accessible source and candidate bytes. Do not manufacture a hash for a fictional source or treat an illustrative receipt as observed evidence.

## Current governing view

**Illustrative time: Day 2, 11:00 UTC. Status: first publication accepted; the whole order remains open.**

The governing specification is [original order O1](#original-work-order-o1), modified only by [amendment A1](#bounded-amendment-a1). [Receipt R2](#scoped-acceptance-r2) accepts the demonstrated release scope. [Handoff H1](#handoff-h1) transfers the remaining scheduled-consumer observation to its accepting receiver. Receipt R1 is retained as a corrected historical observation; its withdrawn C6 verdict is not current evidence.

| Question | Current answer |
|---|---|
| What is delivered? | Candidate E2 and public generation `g41`, derived from fixture F1, with the five public records and the stated compatibility behavior. |
| What evidence survives? | C1–C5 on unchanged builder/output subjects, corrected C6 on E2, C7 publication/readback, and C9 bounded recovery. |
| What remains? | C8: observe the first actual scheduled NightlyInventory run at Day 3, 02:00 UTC. The staging consumer run does not satisfy it. |
| Who owns that duty now? | Operations receiver Noor, who explicitly accepted H1. Mae remains the accepting product owner. |
| What may happen next? | Read the scheduled run's actual input identity, output and exit record; compare them with C8. Do not publish another generation or rerun the job merely because a receipt is late. |
| What would stop progress? | A changed source population, current generation other than the accepted one, a failed or missing run record, or an intervening legitimate publication. Record the actual condition and use the bounded recovery/decision route below. |

## Original work order O1

### 1. Commission, result and ownership

At Day 1, 09:00 UTC, archive owner **Mae** commissions correction of the public catalog index. Developer **Ravi** owns the builder and the NightlyInventory compatibility adapter. Reviewer **Ivo** checks source, controls and evidence; that review is not publication authority. Operations publisher **Noor** owns the single external alias change and any permitted reversal.

The intended result is that the public catalog represents every record classified public in the fixed input F1 exactly once, even when titles collide, without exposing other records, changing archive content, or breaking the two named consumers. Delivery has two accepting parts: the first public publication and the first subsequent scheduled NightlyInventory observation. Completion of the first part does not close the second.

This is the existing catalog feature's work order. A builder correction, its adapter correction, publication and its first scheduled-consumer observation share one outcome and accountable owner. They are work packages, not four independently owned features requiring four issues.

### 2. Baseline, evidence and limits

The archive stores records under immutable IDs. Baseline E0 produces generation `g40`, a JSON object keyed by a title slug. The complete baseline builder rule is:

```text
index = {}
for record in input order:
    if record.visibility == "public":
        key = lowercase(record.title), with spaces replaced by "-"
        index[key] = {id: record.id, title: record.title,
                      url: "/record/" + record.id}
emit {schema: 1, generation: "g40", records: index}
```

Fixture **F1** is the entire input population for this order; table order is input order. Each `content` value is the exact opaque source content in this small model. An index build must not modify any of those values or the visibility classification.

| ID | Title | Visibility | Content |
|---|---|---|---|
| A-101 | Harbor maps | public | `map-101-v1` |
| A-102 | Orchard diary | public | `diary-102-v1` |
| A-103 | Harbor maps | public | `map-103-v1` |
| A-104 | Volunteer contacts | restricted | `contacts-104-v1` |
| A-105 | Old rail survey | withdrawn | `survey-105-v1` |
| A-106 | Bridge photographs | public | `photos-106-v1` |
| A-107 | Unreviewed ledger | unknown | `ledger-107-v1` |
| A-108 | River log | public | `log-108-v1` |

The baseline produces four public entries: A-102, A-103, A-106 and A-108. A-103 silently overwrites A-101 because both titles produce `harbor-maps`. A count-only check passes its old minimum of four. The stronger identity-set check fails because the expected public set is **{A-101, A-102, A-103, A-106, A-108}**. No evidence shows altered source content or exposure of A-104, A-105 or A-107 in E0.

This is a demonstrated omission in the model, not a claim that every duplicate title causes a production incident. F1 exercises the identified mechanism and the visibility boundary. It is not a census of an unspecified real archive.

### 3. Requirements, boundaries and technical decisions

**T1 — Completeness and identity.** Output records are keyed by immutable ID, not title. The exact five-member public set must appear once each, in ascending ID order. Titles are preserved verbatim. Duplicate titles are legal; a duplicate immutable ID is an input error that stops the build before publication.

**T2 — Visibility.** Include only the literal value `public`. Restricted, withdrawn and unknown records are excluded. Unknown classification is reported in the nonpublic build report, never guessed public. Publication of this index does not authorize reclassifying a record.

**T3 — Output.** Candidate generation `g41` is UTF-8 JSON with this shape:

```json
{
  "schema": 2,
  "generation": "g41",
  "source": "F1",
  "records": [
    {"id":"A-101","title":"Harbor maps","url":"/record/A-101"},
    {"id":"A-102","title":"Orchard diary","url":"/record/A-102"},
    {"id":"A-103","title":"Harbor maps","url":"/record/A-103"},
    {"id":"A-106","title":"Bridge photographs","url":"/record/A-106"},
    {"id":"A-108","title":"River log","url":"/record/A-108"}
  ]
}
```

For exact byte comparisons, serialize without insignificant whitespace, preserve the displayed object-key order, and append one newline. A second build from the same input must reproduce those bytes. The report separately records five included, one restricted, one withdrawn and one unknown record; these counts support the identity check rather than replacing it.

**T4 — Content and link compatibility.** The record service returns the unchanged F1 content for a public ID and a public 404 for every other ID. Existing unambiguous public slug links keep their destinations. The old ambiguous `harbor-maps` link continues to reach A-103, its actual E0 destination; A-101 gains its own ID link. The complete legacy map is:

| Legacy slug | Preserved public destination |
|---|---|
| `harbor-maps` | `/record/A-103` |
| `orchard-diary` | `/record/A-102` |
| `bridge-photographs` | `/record/A-106` |
| `river-log` | `/record/A-108` |

No requirement makes an absent legacy A-101 slug exist retroactively. There is no permitted public alias for A-104, A-105 or A-107.

**T5 — Named consumers.** BrowseCatalog displays every index record and follows its ID URL. NightlyInventory writes one row per record in ascending ID order and records the consumed generation. Both consumers must accept schema 2 and retain their existing schema-1 route so an authorized rollback to `g40` remains functional. Compatibility is claimed only for these named consumers and the listed legacy links.

**T6 — Publication and recovery.** Generations are immutable. A public pointer `/current` selects one generation. The only allowed publication operation is an atomic compare-and-set from expected `g40` to `g41`; a mismatch changes nothing. The publisher has a read-only operation returning the current pointer and a separate GET of its selected full index body. An update response is not itself proof that the actual consumers received the correct body.

Source content, visibility policy, record-service authorization, search ranking, unrelated archive clients and later imports are outside the write set. The allowed source writes are the index builder, its tests, the schema-2 consumer adapters, the legacy-map configuration, and the release/readback record. Index generation and `/current` are the only public write surfaces.

### 4. Alternatives and chosen approach

| Option | Assessment |
|---|---|
| Keep E0 and raise or lower its count threshold | Rejected. A count does not recover the lost identity and can accept a substituted record. |
| Add numeric suffixes to colliding title slugs | Rejected for this order. The suffix depends on input ordering and would make identity and legacy-link preservation harder to reason about. |
| Use immutable IDs, retain actual legacy destinations, and adapt the two consumers | Selected. It directly removes title collision while preserving content and known external routes. It requires explicit consumer and rollback qualification. |
| Replace the archive/search system | Unnecessary. The source records and record service already provide stable IDs and correct visibility; the failure is in index construction. |

The choice would be reconsidered if the real input lacked stable unique IDs or a named consumer could not safely support the new schema. That would be a new decision, not permission to invent identifiers or waive compatibility during implementation.

### 5. Work breakdown and entry/exit conditions

| Work package | Entry and substantive work | Output / exit | Dependency and owner |
|---|---|---|---|
| W1 — Reproduce and bind | Read all F1 rows and E0; run the title-collision witness; record the exact expected identity set and content values. Check `/current` is `g40` before any public work. | Baseline failure and preserved-source record; discrepancy means stop before assuming this order's subject. | First; Ravi. Public state read is by Noor. |
| W2 — Build candidate | Validate unique IDs; filter exactly `public`; sort by ID; emit T3; produce the separate exclusion report. Preserve content and legacy destinations. | Candidate E1, deterministic output and source diff; C1–C4 evidence. | After W1; Ravi. |
| W3 — Construct independent checks | Encode the five expected IDs and legacy map directly from the printed tables; do not call the builder's filtering/keying helper to produce the expected result. Add the mutants in the acceptance table. | Oracle and control report that rejects the original defect and wrong visibility while accepting legal duplicate titles. | After W1; Ivo; may proceed alongside W2. |
| W4 — Integrate consumers and recovery | Exercise each real adapter against the candidate body, all returned links, and restored `g40`; retain raw inputs and outputs. | C5, C6 and C9 evidence, identifying each actual consumed body and consumer version. | Requires W2 and W3; Ravi implements, Ivo reviews. One owner serializes shared adapter edits. |
| W5 — Decide release readiness | Reconcile candidate source, complete C1–C6/C9 evidence, current permissions and open decisions. Confirm the pointer is still `g40`. | Exact candidate and test set admitted to the conditional publication grant; incomplete evidence leaves publication blocked. | After W4; Mae accepts readiness, Noor checks the target. |
| W6 — Publish and read back | Perform the one conditional pointer update; obtain sufficient actual-effect evidence; fetch the full public body and exercise BrowseCatalog normally. | C7 effect/readback record or an explicit failed/unknown disposition. | After W5; Noor alone writes the pointer. |
| W7 — Observe the scheduled consumer and close or hand off | At the next scheduled NightlyInventory slot, compare the actual consumed generation, output set and exit record with C8. | C8 receipt; accepted complete scope, or live residual with owner and next action. | Depends on actual publication and the scheduled slot, not on more source edits. Ravi holds C8 until Noor accepts the handoff; Mae accepts closure. |

Preparation of W2 and W3 can overlap; publication cannot overlap another pointer writer. W7 cannot be replaced with a second staging run. No new scheduler or permanent committee is needed.

### 6. Authority, stops and unresolved decisions

Within the fictional commission, Ravi may edit and test the declared source surfaces, and Ivo may inspect and review them. Mae grants Noor **one publication of the accepted candidate** if W5 is complete, the pointer still equals `g40`, and no intervening archive decision changes F1 or its rights. This conditional grant is already sufficient when its conditions hold; ordinary in-scope steps do not require repeated permission requests.

Noor may make one protective reversal from `g41` to `g40` if the newly published index fails T1–T5 and the pointer still equals `g41`. A pointer mismatch withholds the reversal: another legitimate publisher may have advanced the archive. The grant does not authorize deleting immutable generations, changing record classifications, sending a second publish after an unknown outcome, or publishing a later import.

| Decision / risk | Disposition or stopping condition |
|---|---|
| Colliding titles | Settled by T1. Do not deduplicate them. |
| Unknown A-107 classification | Outside the commission; exclude it and report its existing unknown status. No classification request is required to publish the other five records. |
| New or changed input rows | Stop the current release, preserve work and bind the new source before reassessing affected checks. F1 evidence cannot silently expand. |
| A consumer fails or its evidence is unavailable | C5/C6 incomplete or failed; W5 stays blocked. Do not remove that consumer from scope without Mae's explicit amendment. |
| Another writer changes `/current` | Stop publication/reversal; report the observed generation and ask the owner to reconcile the competing work. Never overwrite it merely to restore the expected example state. |
| Publish response is lost | Report outcome unknown; read actual pointer and body before considering any further write. This provider contract has no same-intent replay guarantee: a later permitted reversal can restore `g40`, letting the same compare-and-set publish `g41` a second time despite the one-publication grant. |
| Next scheduled job's evidence is absent | C8 remains incomplete. Retain its owner and deadline; a manual replay cannot retroactively become the scheduled observation. |

### 7. Acceptance and evidence

The evidence record for each row identifies its candidate, input, consumer/evaluator and raw observation. A planned row is not a passed row. These checks belong to this archive claim; their number is not a universal RLGWO requirement.

| Row / subject and setup | Pass observation | Fail / incomplete discriminator |
|---|---|---|
| C1 — E0 and candidate, full F1 | E0 exposes the collision; candidate has exactly A-101/A-102/A-103/A-106/A-108 once each. | Missing, substituted or duplicate ID fails. An output count alone is incomplete. |
| C2 — Builder/visibility | Restricted, withdrawn and unknown records are absent; direct-ID negative requests are 404. Injecting `public` as a fallback for unknown must be rejected by the check. | Any forbidden ID or content fails. Merely checking five output rows is incomplete. |
| C3 — Input and deterministic output | Duplicate titles remain distinct; duplicate immutable ID causes a pre-publication error; reordered input yields identical canonical bytes. | A title-collapsing mutant or silent duplicate-ID overwrite must fail. Missing repeat/input-order observation is incomplete. |
| C4 — Content and legacy routes | All eight source content values and classifications are unchanged; the four legacy destinations match T4. | A changed source value or redirected old public link fails. Comparing only builder source is incomplete. |
| C5 — BrowseCatalog | Actual adapter displays five IDs, preserves both Harbor maps entries and opens each correct public content. It denies excluded IDs and works on restored `g40`. | A schema-only parser check without display/link observations is incomplete. |
| C6 — NightlyInventory before publication | Actual adapter consumes the selected candidate body, reports its generation, and writes the exact sorted five-ID inventory. Restored `g40` yields its exact four-ID inventory. | An adapter stub or unrelated response identity cannot qualify this row. Wrong actual body/generation fails; absent actual input capture is incomplete. |
| C7 — Public effect | After the permitted update, `/current` selects the accepted generation, its full body equals the accepted bytes, and normal BrowseCatalog use satisfies C5 on that body. | A successful update response, a HEAD response, or the correct pointer without its full body is incomplete. A conflicting current generation triggers stop, not overwrite. |
| C8 — First scheduled consumer | The first actual scheduled run after publication records `g41`, the exact five-ID inventory and successful completion, with its consumed input retained. | A test invocation is not this run. Wrong set/generation fails. Missing run or input evidence is incomplete. |
| C9 — Functional recovery rehearsal | In staging, permitted reversal restores `g40`; both adapters read its four entries and all old public links still work. Source content stays unchanged. The rehearsal also marks the simulated `g41` publication and acceptance historical, binds a recovery receipt to restored `g40`, and updates the simulated governing view and delivered-record statement to agree. | Restoring an alias value without working consumers fails recovery. Restoring `g40` while a statement or acceptance still presents `g41` as current also fails. Missing agreement evidence is incomplete. Reappearance of the known A-101 omission is recorded as return to the baseline defect, not restoration of the new feature. |

Ivo reviews the raw records and meaningful controls. Mae accepts first publication only after C1–C7/C9; C8 remains a separately visible obligation until its scheduled observation. Mae can close the whole order only after accepting C8 or explicitly changing its scope with a recorded reason. Review, a green test set, and publication do not themselves perform that owner decision.

### 8. Recovery and continuation

Before publication, rollback is a bounded source/configuration revert and disposal of an unpublished candidate; F1 content remains untouched. After publication, functional recovery uses the conditional alias reversal and proves both consumers work on `g40`. The immutable `g41` and its evidence remain available for investigation. Mark its publication receipt and scoped acceptance (C7 and, if issued, R2) as historical for `g41`, not current delivery; do not erase the valid earlier observation. Bind a new recovery receipt to restored `g40`, correct the current governing view and any five-record delivery statement, and withhold a recovery-complete or delivered-result claim until pointer, consumers, applicable statements and receipts agree on the restored subject. C9 rehearses this complete exit. A public reader may already have seen `g41`; reversal does not erase that history.

If `g40` itself is no longer a lawful or functional recovery target, stop and obtain a new recovery decision. Do not call a source revert successful compensation by definition. After a valid reversal, the current missing-A-101 defect remains owned here, with the failed candidate and new discriminator recorded.

## Historical receipt R1

**Day 1, 12:00 UTC; synthetic observation.** E1's builder output matches T3. C1–C5 passed on the exact named subjects, and C9 passed in staging. An initial report marked C6 passed because a test harness parsed a body and then made a separate HEAD request for the selected generation.

Before W5, Ivo injects this interleaving: GET returns old `g40` body, another selection changes to `g41`, and the subsequent HEAD reports `g41`. The harness labels the old body as new. Its C6 PASS is withdrawn; **C6 is incomplete for the actual candidate-consumer claim**. The observed four-entry old-body inventory is retained. C1–C5/C9 are not discarded merely because their different subjects remain valid.

No public update occurred, and E1 has no delivered-release acceptance.

## Bounded amendment A1

**Day 1, 14:00 UTC; fictional owner decision by Mae.** Keep the same order, outcome, five-ID set, rights boundary and publication grant. Amend W4/C6's execution and evidence binding: NightlyInventory and its checker must parse and qualify the **same captured full response body**. The generation field inside that body is part of the accepted input; a later HEAD or pointer read cannot relabel it.

Candidate **E2** changes the NightlyInventory adapter and its test harness only. The builder, F1, generated `g41` bytes, legacy map and BrowseCatalog code are unchanged. Reuse C1–C5 evidence only after verifying those actual subject equalities. Recheck C9 because the changed adapter is part of recovery. No semantic waiver changes what C6 must prove.

The complete revised adapter rule is:

```text
capture one successful full GET body
retain those exact bytes as the input evidence
parse that retained buffer
check its schema, generation and complete record set
write the inventory from that same parsed buffer
record the same input identity with the output and exit status
```

Required contrary cases are now explicit:

| Supplied response / surrounding fact | Expected C6 decision |
|---|---|
| `g40` body; a later HEAD says `g41` | Reject as qualification of `g41`; preserve the actual `g40` observation. |
| Exact `g41` body; unrelated later HEAD says `g40` | The body-bound parsing check can pass for `g41`; the separate publication/currentness decision still needs its own current observation. Do not corrupt a valid parser result to make it a currentness check. |
| `g41` label with one record removed or substituted | Fail identity-set acceptance. The label is not the content. |
| Exact accepted `g41` body through the real adapter | Pass C6 at that subject. |
| Body capture absent, truncated or not linked to output | Incomplete; do not infer the consumed input from the output's label. |

This amendment records a wrong earlier verdict and its repair. It does not claim that the old C6 check had actually passed, enlarge the consumer population, or grant another public write.

## Scoped acceptance R2

**Day 2, 10:30 UTC; synthetic results and fictional acceptance.**

| Item | Observed result and disposition |
|---|---|
| Unchanged builder subjects | Exact F1, builder, `g41` bytes, legacy map and BrowseCatalog subjects match R1. C1–C5 are reused at that scope. |
| E2 C6 | The old-body/new-HEAD control is rejected; the full valid body is accepted; removed/substituted IDs fail; missing capture is incomplete. The real adapter produces A-101/A-102/A-103/A-106/A-108 from its retained `g41` input. |
| E2 C9 | Both consumers work on staged `g40`, with its four original entries and unchanged source content. Leaving the simulated `g41` acceptance current fails the recovery check; marking it historical, binding the `g40` recovery receipt and reconciling the simulated governing view passes. The known A-101 omission is recorded. This rehearsal does not withdraw the later actual illustrative `g41` acceptance. |
| W5 | Mae accepts E2 for the conditional first-publication grant. Noor observes `/current = g40`; F1 and its rights are unchanged. |
| W6 interrupted response | The compare-and-set response is lost. Noor makes no second write. Read-only reconciliation finds `/current = g41`, retrieves the complete accepted body and observes normal BrowseCatalog behavior. The original effect is thereby established. |
| C7 | Passed for E2/`g41` on that observed publication. The lost response is retained as an interruption, not rewritten as a clean first acknowledgment. |
| C8 | **Not run.** The actual scheduled slot is Day 3, 02:00 UTC. Earlier staging success does not satisfy it. |

Mae accepts **first publication of the five-record F1 index and its demonstrated compatibility/recovery scope**. This acceptance is not an assertion about later input populations, unnamed clients or the not-yet-observed scheduled run. The work order stays open for C8. No additional build or broad repeat campaign is ordered merely because the public response was lost; sufficient readback already established this effect.

## Handoff H1

**Day 2, 11:00 UTC; fictional receipt from Noor:** “I accept responsibility for C8 at the next scheduled slot. I have O1+A1, E2's exact input/output definitions, R1's correction, R2's scoped acceptance, and access to the actual scheduled-run record. I will preserve an absent or failed observation rather than label a manual replay as that run.”

This is accepted transfer of the remaining observation duty from Ravi to Noor, not completion of C8. Before this acknowledgment Ravi remained its responsible holder; sending a link alone would not have transferred it. No duplicate order is created.

Noor's next action is to retrieve the scheduled job's actual retained input, output and exit record. If it satisfies C8, present that exact evidence to Mae for whole-order acceptance. If it fails, stop any proposed further publication and report the failing subject. If the record is unavailable, report C8 incomplete and request a bounded next decision; preserve the already accepted first publication. The existing conditional reversal applies only to its stated target and conditions, and cannot overwrite a later legitimate generation.

The [current governing view](#current-governing-view) is the entry point for the next executor. O1, A1, R1, R2 and H1 remain separately identifiable so that “current” does not erase the original specification, the withdrawn verdict, or the scope of acceptance.
