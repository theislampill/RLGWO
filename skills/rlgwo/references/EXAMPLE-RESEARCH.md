# Complete research example: can a label overlay help without hiding the map?

**Synthetic teaching example.** This order, apparatus, participants, observations, data, decisions and receipts are fictional. The numbers are constructed to show how a research decision can be specified and honestly completed. No human study was conducted, no display was qualified, and no product change or RLGWO behavioral qualification is evidenced by this file.

All essential experimental facts, stimuli, scoring rules and illustrative outcomes are local to this document. This bounded study has no amendment or continuing-duty transfer; when those arise in research work, the local [engineering lifecycle](EXAMPLE-ENGINEERING.md#bounded-amendment-a1) shows how to write them. Labels such as H1 and R1 identify the complete model described below; they are not disguised pointers to unavailable private evidence. A real study would bind its actual implementation, observations and retained inputs instead of using these fictional labels.

## 1. Current record and commission

**Illustrative status: bounded research report accepted; no candidate selected; production unchanged.** The governing specification is sections 1–10. The [illustrative result](#11-illustrative-result) applies that specification without changing its criteria. The [receiving decision](#12-acceptance-and-handoff) states exactly what was accepted and what remains unknown.

Research owner **Lina** commissions a two-day, local comparison of three static label treatments in a defined map prototype. Researcher **Mara** constructs and runs the prototype. Evaluator **Owen** verifies the stimulus identity, scoring and declared decision rule; Owen does not grant product adoption. Lina accepts the bounded research report.

The question is whether either proposed overlay yields a practically useful improvement in reading a three-digit label **while preserving the ability to locate a nearby map landmark** under the specified H1 conditions. The result may be a candidate worth further investigation, qualified no change under this decision rule, or insufficient evidence. None of those outcomes authorizes merging, enabling or deploying a product treatment.

The commission permits local prototype changes, instrument checks and the defined fictional sessions. It permits no production code/configuration change, publication of participant data, new participant recruitment beyond the declared group, or automatic follow-on study. Existing product behavior remains the baseline throughout.

## 2. Problem, evidence and competing explanations

In baseline B0, white vector labels are drawn directly over a map. On the light-background fixture defined below, some label strokes have little separation from the background. The source/fixture inspection establishes this image property. It does not establish the frequency of user errors in a real product, the size of a perceptual benefit, or whether an overlay's benefit exceeds its cost.

The mechanism being investigated has competing consequences:

- Darkening the region behind a white label may improve code reading.
- The same darkening may obscure the landmark beneath that region.
- An adaptive overlay may avoid unnecessary darkening, but its simple background rule may miss difficult patterned scenes.
- Apparent improvement may come from stimulus difficulty, exposure order, an incorrect rendering or scoring path, or repeated exposure rather than the intended treatment.

This is a bounded decision about a prototype and stated participants/fixtures. It is not a prevalence estimate, a general accessibility claim, proof of visual comfort, or a conclusion about production fonts, moving backgrounds, every display or all users.

## 3. Exact baseline and candidate definitions

### 3.1 Local stimulus specification S1

The viewport is 960 × 540 physical pixels. Pixel coordinates are integer, with origin at the top left. The canvas outside the study panel is RGB `(128,128,128)`. The panel covers `320 ≤ x < 640`, `180 ≤ y < 300`. No animation, texture, browser font, external asset or network source is used.

There are four background classes within that panel:

| Background index | Complete rule |
|---|---|
| 0 — dark | Every panel pixel is `(30,50,60)`. |
| 1 — light | Every panel pixel is `(210,220,200)`. |
| 2 — striped | Vertical 20-pixel bands alternate `(40,60,50)` and `(215,225,205)`, beginning with the darker band at x=320. |
| 3 — divided | Rows y=180–239 are `(40,60,50)`; rows y=240–299 are `(215,225,205)`. |

For trial index `t = 0…11`, use background `t mod 4` and landmark location `floor(t/4)`: location 0 at `(548,212)`, location 1 at `(592,244)`, location 2 at `(548,276)`. Draw an integer-pixel ring where squared distance from its center is at least 100 and less than 144. For each ring pixel, add 20 to each background channel if that pixel's mean channel value is below 128; otherwise subtract 20. Clamp channels to 0…255. Thus the landmark exists underneath the overlay and does not depend on the treatment's code path.

Three content sets avoid showing a participant exactly the same code in every condition. For content set `s = 0,1,2`, the three-digit code is:

```text
code(s,t) = 100 + ((37 × (12 × s + t)) mod 900)
```

Examples fixed independently for the checker are `code(0,0)=100`, `code(0,1)=137`, `code(0,11)=507`, `code(1,0)=544` and `code(2,11)=495`.

Draw the three digits in white using seven rectangular segments, at x origins 352, 394 and 436 and common y origin 210. This avoids an unspecified local font. Segment rectangles relative to each origin are `(x,y,width,height)`:

| Segment | Rectangle | Segment | Rectangle |
|---|---|---|---|
| a, top | `(6,0,18,6)` | b, upper right | `(24,6,6,16)` |
| c, lower right | `(24,28,6,16)` | d, bottom | `(6,44,18,6)` |
| e, lower left | `(0,28,6,16)` | f, upper left | `(0,6,6,16)` |
| g, middle | `(6,22,18,6)` | | |

The digit maps are `0:abcdef`, `1:bc`, `2:abdeg`, `3:abcdg`, `4:bcfg`, `5:acdfg`, `6:acdefg`, `7:abc`, `8:abcdefg`, `9:abcdfg`. All fills are integer rectangles without antialiasing. The draw order is background, landmark, overlay, white code. No element moves between conditions except the explicitly assigned code content and treatment.

### 3.2 Treatments

| Treatment | Complete behavior |
|---|---|
| B0 — baseline | No overlay. |
| B1 — fixed | Cover the entire panel with black at opacity 0.35 before drawing the code. |
| B2 — adaptive | Compute the mean of all R/G/B channel values over the background-only panel, before landmark and code. If it is at least 150, use black opacity 0.20; otherwise use no overlay. |

For this prototype, compositing is defined per channel as `floor(background_channel × (1 − opacity) + 0.5)`. This is an explicit image operation, not a photometric luminance model or a guarantee of perceived contrast. B2 applies its overlay to the light class only in S1; this fact is part of the bounded candidate, not a favorable result to be discovered after the study.

Rendering a representative unmarked light-background pixel gives B0 `(210,220,200)`, B1 `(137,143,130)`, and B2 `(168,176,160)`. A white code pixel remains `(255,255,255)` in every condition. These fixed witnesses help detect wrong layer order, opacity or source selection without using the renderer itself to invent the expected answer.

### 3.3 Scope and alternatives

The selected comparison includes retaining B0, B1 and B2. A new font, outlining the glyphs, relocating the label and changing map contrast are credible different interventions, but are outside this two-day question. Failure of B1/B2 does not prove those alternatives fail. A wholesale visual redesign is not justified by the current evidence.

No change is a real outcome: if neither candidate meets the declared joint rule, retain B0 and report the specific deficit. Do not invent a new experiment when the commissioned decision is already settled at its stated scope. Conversely, if missing or invalid evidence prevents application of the rule, report insufficient evidence rather than calling the candidate ineffective.

## 4. Measurement design and decision rule

### 4.1 Participants, assignment and observations

The fictional group is P01–P12. Each has agreed to this local task, can read the practice vector digits, and uses their usual corrective lenses if applicable. No broader population is represented by this convenience group. Participants may stop; a missing observation is not scored as a wrong answer or silently replaced.

Each participant receives 12 trials for each treatment: every background/location combination once. That is 36 presentations and two responses per presentation. A presentation stays visible until the participant confirms the three-digit code and landmark location 0, 1 or 2; a neutral mask then separates trials. Either response can explicitly say “cannot identify,” which counts as an incorrect answer rather than missing data. There is no feedback during scored trials. A fixed practice screen uses code `808` on the dark background and is excluded from all scores. This is a self-paced accuracy comparison; it makes no reading-speed or physical exposure-timing claim.

The treatment orders are the six permutations, each used twice:

| Participants | Treatment order |
|---|---|
| P01, P07 | B0, B1, B2 |
| P02, P08 | B0, B2, B1 |
| P03, P09 | B1, B0, B2 |
| P04, P10 | B1, B2, B0 |
| P05, P11 | B2, B0, B1 |
| P06, P12 | B2, B1, B0 |

Let participant number `p` be 1…12 and treatment index `v` be 0, 1 or 2. Assign content set `s = (v + p − 1) mod 3`. Present trial indices in order `t = (5k + p + 3v) mod 12` for `k = 0…11`. This visits every trial exactly once. Each treatment receives each content set equally often across the group. Store responses indexed by actual `(p,v,t)`, not just by presentation position.

Participants see neutral condition codes, not a claim that one is the improved treatment. Visible overlays prevent a claim of complete participant blinding. Scoring is deterministic against the printed truth. Owen can derive the treatment from the assignment and checks its rendering, so scorer blinding is not claimed or relied on; independent truth calculation and retained response-to-score records provide the declared check. Counterbalancing reduces simple order/content confounding; it does not prove all learning, observer or selection effects absent.

### 4.2 Scoring and predeclared practical rule

Code reading is correct only when all three digits match `code(s,t)`. Landmark reading is correct only when the selected location equals `floor(t/4)`. Both answers are retained separately. A favorable code score cannot hide a landmark loss.

For each candidate, compare its 144 code responses and 144 landmark responses with B0 on the same 12 participants. A candidate is **eligible for a further-research recommendation** only if all of these hold:

1. The required instrument and complete-data checks pass for that candidate and B0.
2. Code accuracy improves by at least **15 percentage points**, and at least **9 of 12** participants improve their code count.
3. Landmark accuracy falls by no more than **5 percentage points** overall, and no participant loses more than **one of their 12** landmark answers.
4. No severe discomfort or other session-stopping event occurs in its admitted observations.

These are the fictional owner's practical thresholds for this bounded choice, fixed before outcomes. Lina requires a 15-point code gain to make further investigation worth the prototype and review effort; nine improving participants prevents a gain concentrated in only a few people from meeting that practical rule. She allows at most five points of aggregate landmark loss because locating map context remains a coequal task, and the one-answer individual cap prevents that aggregate allowance from hiding a much larger loss for one participant. These are stipulated tradeoffs in this invented commission, not empirically validated limits. They are not universal perception standards, an inferential confidence interval, or a significance test. Counts use the same number of assigned trials per participant; do not pool unequal or missing trial populations to preserve a favorable denominator. Self-selected viewing durations are neither equalized nor scored, and remain a limit on what the results mean.

If more than one candidate qualifies, recommend the one with higher code improvement; ties are decided by smaller landmark loss, then simpler fixed treatment. This tie rule does not authorize implementation. If none qualifies and the required evidence is valid, recommend no change under this rule. If required evidence is unavailable or invalid at the agreed stop, report insufficient evidence, preserving any narrower supported findings. A non-significant statistical result is not used to assert equivalence.

## 5. Instrument and host qualification

H1 is the specified observation setting: a 1920 × 1080 display at native resolution, scaling and browser zoom 100%, device-pixel ratio 1, the 960 × 540 viewport unscaled, automatic brightness/contrast and color-shifting features disabled, a fixed room-light setting, and an approximately 60 cm viewing distance maintained within 5 cm. The study claim is bounded to this H1 setting; screenshots alone do not establish what participants saw on an arbitrary device.

The presentation controller binds the selected stimulus identity, captured image, input events and condition assignment to one trial. The displayed stimulus remains unchanged until both responses are confirmed. Hidden-window intervals, changed zoom, dropped stimulus captures, a changed or mismatched code/location, or an output not bound to its actual input make the affected observation inadmissible rather than favorable or unfavorable treatment evidence. Optional software timestamps are descriptive; they do not measure physical light arrival or qualify a reading-speed claim.

Before scored sessions, Owen checks the actual presentation route, not merely a rendering helper:

- The five fixed code examples, digit maps, landmark locations and representative pixels agree with the local specification.
- A deliberately omitted middle segment is detected; the unchanged valid glyph is accepted.
- Wrong B1 opacity, a label drawn below the overlay, and a B2 threshold that incorrectly darkens the striped class are rejected.
- A deliberately changed stimulus during a trial, a hidden-window event and an absent capture are rejected; an unchanged valid trial is admitted.
- Swapping the saved image identity while keeping the response label unchanged is rejected. Results are tied to the actual presentation, not a plausible condition name.
- The scorer rejects a one-digit error and a wrong landmark location, and accepts the fixed exact answers. Its expected answers are computed from the printed formula/table, not from the renderer's reported “correct answer.”

These controls qualify the bounded instrument path, not the efficacy of either treatment. If they fail, repair the bounded cause before scored sessions and repeat affected instrument checks. Do not modify a candidate, scoring rule or practical threshold after looking at participant results and call it the same experiment.

## 6. Work breakdown, dependencies and evidence products

| Work unit | Entry and work | Exit / evidence | Owner and dependency |
|---|---|---|---|
| R1 — Freeze question and source | Bind S1, B0/B1/B2, H1, participants/assignment, rule and scope; enumerate unknowns. | One frozen local specification and an exact condition/source manifest. | Mara; first. Lina confirms the stated decision and permissions. |
| R2 — Build and qualify the instrument | Implement local stimuli, presentation, capture and scoring; run the contrary and valid controls through the actual route. | Instrument evidence with accepted source/configuration and unresolved defects. | Mara builds, Owen checks; after R1. No scored session before admission. |
| R3 — Acquire the bounded observations | Run the predefined assignments; preserve actual inputs, responses, condition records and interruptions. | Complete immutable trial records or explicit missing/inadmissible cells. | Mara; after R2. No changed candidate while acquisition is in progress. |
| R4 — Score independently and reconcile | Compute code/landmark truth from S1; compare retained responses; check all `(p,v,t)` cells, missingness and condition mapping. | Raw-to-score mapping, per-participant counts and denominator; disagreement resolved before conclusions. | Owen; after R3, or incrementally without selecting a winner or changing the rule. |
| R5 — Apply the joint rule | Calculate the declared comparisons, preserve adverse findings, distinguish no-change from insufficient evidence. | Research report with the actual conclusion, limits and next decision. | Mara and Owen; requires R4. |
| R6 — Receive and accept the report | Lina reconstructs the outcome from the specification and retained evidence; accepts its exact bounded conclusion or identifies the missing discriminator. | Acceptance or a scoped research residual with its owner; no production change. | Lina; after R5. |

The research report coordinates these products. It does not require a separate file or issue for every row: the complete specification, experiment record, scoring and receipt may share one local bundle if their identities and roles remain recoverable. In this teaching example, they are all represented here.

## 7. Concrete acceptance rows

For an actual execution, the local record must contain the specified source/configuration, images, trial-condition records and raw responses so that another entitled reader can inspect them. The fictional results below do not substitute for those future observations.

| Row / setup and subject | Pass | Fail or incomplete | Evidence and accepting role |
|---|---|---|---|
| A1 — S1/treatment construction | All stimuli follow the complete formulas, draw order and candidate rules. Valid controls pass; wrong glyph/opacity/threshold controls fail. | Any wrong intended stimulus fails construction. Missing actual-route check is incomplete. | Frozen source/configuration, representative pixel and full image identities; Owen admits instrument, Lina accepts research use. |
| A2 — H1 and presentation path | Exact host setting is retained; each admitted trial has the correct stable image/input identity and bound responses. | Changed scaling, hidden window or changed/mismatched image fails admission. Missing display/input evidence is incomplete. | Host record, actual-route observation and per-trial input/capture record; Owen. A successful screenshot alone is not a perceptual result. |
| A3 — Population and scoring | All 432 intended presentations and 864 response fields are accounted for; no missing field is imputed; independent scoring agrees with raw answers. | Duplicated IDs, swapped mapping or false score fails. Missing cells make the planned full comparison incomplete. | Complete `(p,v,t)` census and response-to-score map; Owen. |
| A4 — Candidate reading benefit | Candidate gains at least 15 points and at least nine participants improve. | A smaller observed gain fails this practical threshold. Invalid/missing required data is incomplete, not evidence of no benefit. | Paired counts, exact denominator and arithmetic; Lina. |
| A5 — Context preservation | Landmark loss is at most five points and no participant loses over one answer. | Either bound exceeded fails even when A4 passes. Missing landmark observations are incomplete. | Both aggregate and individual differences; Lina. |
| A6 — Decision and permission boundary | Apply A1–A5 and session-stop rule jointly; report the qualifying candidate, justified no change or insufficient evidence at its actual scope. | Selecting from one favorable metric, redefining a threshold after results, or claiming product authority fails the report. | Full decision trace, counterevidence and limitations; Lina. |
| A7 — Receiving and closure | The receiver can recover specification, actual subjects, outcomes, limits and remaining decision; acceptance names the exact research scope. | Sending a report is not receipt. Unrecoverable essential evidence leaves acceptance incomplete. | Explicit receiving record; Lina. No automatic recurring research obligation follows. |

## 8. Authority, risks, stops and recovery

The permitted changes are confined to the local prototype and its evidence. Production remains untouched, so stopping the study and returning the prototype to B0 restores the prior local demonstration. That source/configuration restoration is adequate for the declared local effects; it does not undo a participant's experience or justify deleting an adverse observation.

Stop a session on a participant request or significant discomfort. Preserve the interruption as such and honor any agreed withdrawal of that person's data. The planned complete comparison then remains incomplete unless a separately authorized, honestly identified continuation supplies the missing design—not an invented score or silent substitution.

Stop acquisition on a failed instrument check, changed source/configuration, lost capture, or unexplained scoring discrepancy. Retain the original record, diagnose the bounded cause, and bind any repair as a new subject. Only unaffected observations with a justified applicability argument can be reused. A bug fix does not retroactively correct the stimulus that was shown.

The resource boundary is two days and the declared 12-person group. Within it, local instrument repair before scored acquisition is authorized. If a necessary condition cannot be satisfied within that boundary, deliver the insufficient-evidence report with the actual obstacle and useful surviving results. Do not extend recruitment, change the question or start another campaign automatically.

## 9. Open decisions and information that is not needed now

| Topic | Current disposition |
|---|---|
| Practical threshold and tie rule | Settled by Lina before acquisition. They are decision preferences for this example, not empirical facts. |
| Production adoption | Unapproved and outside this commission, even if a candidate qualifies. Any future adoption needs its real product requirements, host/consumer evidence and current owner decision. |
| Other fonts, backgrounds, animation, devices and user groups | Not tested. Record as generalization limits, not as completed research or an automatic backlog requiring perpetual ownership. |
| Inference to a population | Unsupported by this convenience sample and descriptive decision rule. No confidence level, causal effect size or universal equivalence is claimed. |
| A third intervention such as an outline or relocated label | Plausible alternative for a future decision. It neither blocks this comparison nor receives experimental authority now. |
| Missing data or failed instrument at the stop | Report insufficient evidence and the exact affected comparison. Lina may accept the bounded research report without accepting an efficacy claim. |

## 10. Planned report and handoff

The report must identify the effective specification and exact candidates; instrument and host status; complete and missing cells; raw-to-score derivation; both outcome dimensions; rule application; adverse evidence; limits; and the actual next permitted action. A receiver should not need Mara's recollection to know whether a failed candidate, failed instrument or unperformed comparison caused the result.

If the bounded question is answered and accepted, the research order can close without implementation. If the agreed stop leaves evidence insufficient, it can close as an accepted report of that insufficiency only under the branch already commissioned here; it must not claim the missing comparison passed or the candidate had no effect. A new experimental or product duty requires an explicit owner and grant. This order does not create one simply by listing uncertainty.

## 11. Illustrative result

The following invented record demonstrates the completed-data branch. In this narrative, A1/A2 controls passed on the defined route; all 432 self-paced presentations used H1 and the assigned stable source, with no missing/inadmissible cell or session-stop event. No reading-time outcome or exact physical exposure duration was qualified. These are fictional observations, not measurements performed to publish this example.

Each 12-character string below is in increasing trial index `t`, not presentation order. `1` denotes an exact answer and `0` an error. To make the small fictional dataset recoverable without an omitted raw-response file: a code `1` means the entered code equals `code(s,t)`; a code `0` means the entered number is that code plus one, formatted to three digits modulo 1,000. A landmark `1` means its actual location; a landmark `0` means the next location modulo three. This compact encoding fully defines these constructed responses; it is not a claim that real participants make algorithmically uniform errors.

| Participant | Code B0 | Code B1 | Code B2 | Landmark B0 | Landmark B1 | Landmark B2 |
|---|---|---|---|---|---|---|
| P01 | 111111111000 | 111111110111 | 111100111111 | 110111111111 | 111111111000 | 111111110111 |
| P02 | 111111100001 | 111111101111 | 110001111111 | 111111111111 | 111111111001 | 111111111111 |
| P03 | 111111100011 | 111111111111 | 110011111111 | 011111111111 | 111111100011 | 111111011111 |
| P04 | 111111100111 | 111110111111 | 100111111111 | 111111111110 | 111111100111 | 111110111111 |
| P05 | 111110001111 | 111111111111 | 001111111111 | 111111111111 | 111111001111 | 111111111111 |
| P06 | 111000011111 | 111011111111 | 011111111100 | 111111111011 | 111100011111 | 110011111111 |
| P07 | 111000111111 | 110111111111 | 111111111100 | 111111110111 | 111100111111 | 110111111111 |
| P08 | 110001111111 | 111111111111 | 111111110001 | 111111111111 | 111001111111 | 111111111111 |
| P09 | 000011111111 | 011111111111 | 111111100011 | 111111011111 | 100011111111 | 011111111111 |
| P10 | 000111111111 | 111111111110 | 111111100111 | 111110111111 | 100111111111 | 111111111110 |
| P11 | 001111111111 | 111111111111 | 111111001111 | 111111111111 | 001111111111 | 111111111111 |
| P12 | 011111111000 | 111111111011 | 111100011111 | 111011111111 | 011111111100 | 111111110011 |

Owen's reconstructed scoring and the fixed decision rule give:

| Measure | B0 | B1 | B2 |
|---|---|---|---|
| Correct codes | 106/144 = 73.61% | 136/144 = 94.44% | 115/144 = 79.86% |
| Code improvement versus B0 | — | 30/144 = 20.83 points | 9/144 = 6.25 points |
| Participants with improved code count | — | 12/12 | 9/12 |
| Correct landmarks | 136/144 = 94.44% | 115/144 = 79.86% | 134/144 = 93.06% |
| Landmark loss versus B0 | — | 21/144 = 14.58 points | 2/144 = 1.39 points |
| Largest individual landmark loss | — | 2 of 12 | 1 of 12 |
| Joint decision | Retained | Fails context preservation despite reading gain | Fails the practical reading-gain threshold despite preserved context |

**Conclusion at the commissioned scope:** neither candidate meets the joint rule. Retain B0 for this prototype decision and do not recommend either candidate for adoption. B1's improvement is useful evidence about reading under this setup, but cannot cancel the landmark harm. B2's smaller positive difference is retained; it is not zero effect or proof of equivalence, and it does not meet the predeclared practical threshold. The study establishes neither a general population effect nor production suitability.

### What the insufficient-evidence branch would mean

Change one evidentiary fact: suppose B2's actual saved image is found to use opacity 0.35 although the specified candidate requires 0.20. Its scores then concern the wrong stimulus. A1 fails for B2; the intended B2 comparison is incomplete. Do not select B2, call it ineffective, relabel those observations as the repaired candidate, or change its specification after seeing the scores.

B1's independently valid evidence and context-preservation failure can survive. At the two-day stop, the report would say that B1 failed the bounded joint rule and intended B2 remained unqualified because of the identified instrument/source error. Lina could accept that **insufficient-evidence research report** under the original branch, while any new run on repaired B2 would require an identified continuation within applicable authority. This counterfactual is a teaching contrast, not an additional observed study or an actual repair receipt.

## 12. Acceptance and handoff

**Fictional receiving receipt from Lina:** “I received the effective specification, exact illustrative stimulus and host definitions, complete encoded outcomes, scoring, instrument limits and joint decision. I can reconstruct why B1 fails preservation and why B2 does not meet the practical gain threshold. I accept the completed bounded research report and its qualified no-change recommendation. I do not accept production efficacy, broader equivalence, installed behavior, or permission to change the product.”

For the completed-data branch, the research order closes at that accepted scope. The existing record remains the home of this result, including the unfavorable B1 evidence and modest B2 gain. The next lawful action is to retain and communicate the accepted research conclusion within the permitted setting; there is no automatically authorized implementation or additional experiment.

If a product owner later wants an intervention, that future commission must bind its actual product requirements, source, eligible users and hosts, technical procedure and accepting evidence. It may reuse applicable findings from this study with their limits. It cannot treat this report, a compelling screenshot or a closed research issue as a deployment grant.
