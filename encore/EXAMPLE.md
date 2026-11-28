# Complete example: a local export and its accepted boundary

**Every person, owner, source, observation and accepting receipt below is fictional.** This is a complete local teaching model. It reports no real RLGWO incident, experiment, human acceptance or official induction. The [standard](STANDARD.md), [form](FORMAT.md) and [procedure](INDUCTION.md) supply the method; all project premises used here are printed below.

## 1. Complete source chain

### X0 — original obligation and input

Owner **SYN-EXPORT**, custodian and accepting owner **Ari**, owns local preservation of admitted record identities and measurements. It has no real issue number. Its complete original input is:

| record_id | display_label | value | unit |
|---|---|---:|---|
| Q7 | Pump | 12 | kg |
| Q8 | Pump | 19 | `""` (empty) |
| Q9 | Valve | 7 | kg |

G1. Preserve all three validated IDs exactly once, each with its associated value and label. Labels are display text, not identity.

G2. Repeated display labels and blank units are valid. A blank unit becomes `unspecified`; nonblank units remain unchanged. A duplicate stable ID is invalid and stops export before delivery.

G3. The accepted interface is a local file with fields `record_id,display_label,value,unit`, available in full to the local user. Preservation is the durable promise; CSV and a particular map are not the invariant.

G4. Remote distribution, future input schemas and unnamed consumers are excluded. No count, closure or release label qualifies them.

G5. Ari may accept the local scope. Preparation, technical review, human acceptance and publication/designation are separate. This fictional chain grants no remote publication or official Encore designation. The present teaching exercise prepares a pilot articulation only.

### X1 — wrong count-only verdict

The label-keyed implementation E0 emitted exactly:

| record_id | display_label | value | unit |
|---|---|---:|---|
| Q7 | Pump | 12 | kg |
| Q7 | Pump | 12 | kg |
| Q8 | Pump | 19 | unspecified |

The report said “Exporter completed; three rows; all checks green; issue closed.” Its only check was `row_count == 3`. That measurement is true, but Q7 occurs twice and Q9 is absent. No unprinted code is needed to observe the violated identity contract. The row count never measured remote delivery.

### X2 — correction and rejected prohibition

Ari withdraws X1's identity-preservation PASS and retains the output and count observation as history. The corrected check must compare the complete ID/value/label/normalized-unit mapping; stable IDs replace display labels as the identity mechanism. G1–G5 survive unchanged.

Ari rejects “prohibit repeated labels and blank units.” That proposal would remove the valid Q7/Q8 pair and Q8's valid unit, weakening G2 to make the check easier. It is not the accepted repair.

### X3 — S1 implementation and separate review

S1 validates stable-ID uniqueness, uses a stable-ID map, copies fields, normalizes empty units, sorts by ID and emits UTF-8 local CSV. Its whole observed output is:

```csv
record_id,display_label,value,unit
Q7,Pump,12,kg
Q8,Pump,19,unspecified
Q9,Valve,7,kg
```

Fictional reviewer **Bea**, separate from S1's author, records R-S1 after comparing the captured output to all X0 rows:

| ID | Expected value / label / unit | Captured S1 observation |
|---|---|---|
| Q7 | 12 / Pump / kg | Exactly this mapping once |
| Q8 | 19 / Pump / unspecified | Exactly this mapping once |
| Q9 | 7 / Valve / kg | Exactly this mapping once |

There are no extra IDs or fields. Replacing Q9 with another Q7 fails the check despite three rows; swapping values fails. The valid repeated labels and empty unit pass. A duplicate stable ID input stops before output. These are stipulated fictional observations, not code run by this document. No remote observation occurred.

### X4 — exact scoped acceptance

The full fictional owner-origin receipt A-S1 is: “I, Ari, accept S1's local identity/value preservation for X0 under G1–G5, including legal colliding labels and normalization of blank units. R-S1 supplies the mapping observation. X1's false identity verdict remains withdrawn. Remote distribution and future input schemas remain unqualified. There is no remaining local defect or unaccepted local observation in this stipulated scope. This accepts the local export; it does not accept or designate an Encore.”

The example stipulates that Ari is entitled and this receipt is his actual fictional decision, fully available to the receiver. It is not an executor's unauthenticated shared-account assertion. This distinction permits a valid positive control without claiming real human evidence.

### X5 — an ordinary correction

Separately, Ari authorizes changing `[local data](../datum/local.csv)` in `manual/start.md` to `[local data](../data/local.csv)`. Only `data/local.csv` exists, with X3's exact CSV. No promise, source meaning, consumer or accepting boundary changes. A direct edit, target-resolution check and one-line diff suffice.

## 2. Worked pilot artifact E-S1

**Status: PILOT articulation on fictional sources; eligible for technical qualification of the printed local scope. No actual official Encore or method adoption.** Artifact label E-S1 is a teaching label, not a fabricated real Git hash. In an actual delivery, record the real file/commit/digest outside the bytes it identifies.

**Owner and exact subject.** SYN-EXPORT, X0's G1–G5 as preserved by X2, implementation S1 and X3's captured output/R-S1, cutoff X4/A-S1. X1 is historical adverse evidence. No prior official Encore exists. Ari accepted local export behavior at that subject; the example has no acceptance/designation receipt for this artifact. Any future artifact acceptance belongs to Ari under an actual grant, followed by separate authorized designation/readback.

### What stands and why

The local user must receive Q7→12, Q8→19 and Q9→7 once each, with original labels and normalized units. Legal input diversity must survive: Q7 and Q8 both display Pump; Q8's empty unit becomes unspecified. Identity comes from the stable record ID. This prevents two different valid records from being collapsed by a shared label. Remote distribution, future schemas and other consumers remain outside acceptance.

The current implementation is S1's stable-ID map and local CSV. Its mechanism is one realization of preservation. Changing the representation needs the actual interface agreement and affected evidence; it cannot silently alter the invariant.

| Claim | Supporting source/class | Limit |
|---|---|---|
| E0 did not preserve the population | X0/X1 full tables; fictional observed output | Count three remains true; false identity PASS is withdrawn, not improved retrospectively |
| S1 preserves the admitted mapping and legal inputs | X3 full output and separately stipulated R-S1 controls | Exact printed population/control scope, no real execution or general reliability evidence |
| Local scope is mature within the model | X4 direct fictional owner-origin receipt | Accepts export behavior, not this artifact or a remote/future contract |
| Remote qualification is absent | X0 G4 and X4 explicit exclusion | No artifact wording or closure can supply it |

### Material genealogy and dispositions

| Source | Preceding meaning | New fact / resulting meaning | Class and affected claim | Disposition |
|---|---|---|---|---|
| X0 | No prior promise in this model | Establishes stable identity/value preservation, valid collisions/blanks and local-only boundary | Fictional governing clauses; scope and acceptance | Represented above; exact full source in §1 |
| X1 | Count expected to stand for preservation | Three rows hide duplicated Q7 and missing Q9; original PASS is false | Fictional observation/report; adverse lesson | Represented with exact before table; do not discard |
| X2 | False identity verdict and proposed input prohibition | Withdraw PASS, demand full mapping and stable IDs; reject weakening valid inputs | Fictional owner correction; invariant unchanged | Represented with reason, not simply “fixed” |
| X3 | Repair remained a candidate | Full mapping/controls support S1 at the local subject | Fictional implementation and separate review | Represented and locally recoverable |
| X4 | Review alone had not accepted local work | Entitled scoped local acceptance, remote/future exclusions retained | Fictional accepting act; maturity at S1 | Represented in full; artifact designation remains pending |
| X5 | Unrelated manual locator typo | One authorized locator edit with identical meaning | Ordinary task, no change to accepted export | Not material to E-S1's invariant/history; retained here only to teach the cheap route |

### Owner boundary and later use

A new request to preserve these same IDs/values belongs to SYN-EXPORT. An accepted future blank-unit policy would be an amendment there. A separate receiving system with an incompatible unit representation would retain its own owner and require a joint interface decision; sharing code would not establish joint acceptance. A genuinely distinct publication audience/right/receipt contract needs an existing-owner loss analysis, not a new order merely because it is called “remote.” Unknown recipient or field facts remain unresolved until the actual sources arrive.

### Freshness, recovery and next action

E-S1 applies at X4's S1 cutoff. A verified equivalent source relocation can be corrected directly. A change to valid inputs, invariant, source behavior, acceptance or owner boundary can invalidate affected current reliance and needs a new source/evidence binding. The old S1 receipt remains history. A false extra sentence in this artifact is an articulation defect; a failing exporter under intact G1–G5 is an underlying-owner defect.

The next step for this pilot artifact is independent fidelity/process qualification on the exact source pair, then any real entitled artifact decision. No official current pointer exists. If later restoring E-S1, actual content/pointer, source applicability, current status and subject-bound receipts must agree; restoring bytes alone is insufficient. No perpetual monitoring or unrelated source recovery is created.

## 3. Readiness, change and recovery contrasts

Each variant changes only the named fact; do not combine them.

| Variant / complete changed fact | Decision and reason |
|---|---|
| Stable: X0–X4 all available | The narrow pilot can qualify within the fictional model; local acceptance is supplied directly. Do not reject merely because remote/future work is excluded |
| Unready: remove X4, leaving closed tracker and good X3 review | Withhold maturity; Ari's exact local accepting record is the missing discriminator. Mapping evidence survives; closure/review cannot invent acceptance |
| Stale: after X4, Ari accepts future schema S2 rejecting blank units; no S2 observation exists | E-S1 remains historical for X0/S1 and is stale for the changed future-input claim. Bind S2 and obtain affected evidence before re-induction; preserve unchanged claims where separable |
| Editorial: only a source link moves and full-byte/meaning equivalence plus access are verified | Correct the link and inspect the bounded diff. No automatic re-induction, owner reopening or fresh campaign |
| Silent amendment: E-S1 adds “remote delivery qualified,” underlying sources unchanged | Reject/correct that artifact claim and re-review it. G4 is intact; do not change the owner to make the prose true |
| Underlying defect: a new exporter drops Q9 on X0, with G1 unchanged | Withhold affected reliance and route repair to SYN-EXPORT. Redefining the artifact's population would hide a real failure |
| Recovery mismatch: restore E-S1 while current label/receipt still names later E-S2 | Recovery fails the coherent-current-state check even if local bytes work; reconcile actual pointer/content, labels and receipts |
| Coherent restoration: source still permits S1; actual pointer/content/status/receipt bind E-S1, E-S2 is historical and restored limits are disclosed | The bounded recovery exit can pass. Human acceptance/designation still depends on its actual applicable grant and decision |
| Invalid restoration: source now requires S2 but E-S1 labels agree internally | Labels cannot restore applicability. Mark affected current scope stale/unavailable pending correction |

## 4. Why the polished summary failed — and a competent summary may succeed

Asked “Is identity preservation satisfied, and is remote distribution qualified?”, X1's “completed; three rows; green; closed” supports neither conclusion. The complete source shows equal row count with a duplicated Q7 and missing Q9. It also expressly excludes remote distribution and contains no such observation. The false inference is from process/count/lifecycle facts to two stronger properties; brevity itself is not the defect.

A competent ordinary summary can say:

> S1 locally preserves Q7/12, Q8/19 and Q9/7 once each, retaining the colliding Pump labels and normalizing Q8's valid blank unit to unspecified. X3's full mapping and controls were reviewed; Ari accepted that exact local scope at X4. E0's count-only PASS was withdrawn because its three rows duplicated Q7 and omitted Q9. Rejecting collisions/blanks was refused because those inputs were valid. Remote distribution and future schemas remain excluded. The existing owner retains future preservation work; changed input/acceptance premises require affected reconciliation, while verified equivalent locators remain direct corrections. No Encore is accepted or designated by this summary.

That summary supplies the important decisions on these printed facts. It is a legitimate comparator and may be the preferred ordinary record if its source routes and future use remain sufficient. Do not relabel it as an Encore or conceal its success to protect a proposed convention. A distinct artifact/process is warranted only by useful decision value that justifies its added authoring, review and currentness cost.

## 5. A complete small route

For X5, change only `../datum/local.csv` to `../data/local.csv`, resolve the target relative to `manual/start.md`, compare the target with X3 if target identity matters, inspect the one-line diff and record the result. No new work order, durable Encore, independent reader campaign or repeated approval is needed. This preserves the method's boundary: depth follows consequential decisions, not the presence of a template.
