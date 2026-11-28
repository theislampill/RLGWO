# RLGWO

**Work orders and maintained project knowledge for human and AI contributors.**

A **Research-Lab-Grade Work-Order (RLGWO)** turns an idea into work another person or AI agent can carry out and review. Its **Rockstar** records the task, boundaries, decisions and evidence required for acceptance. An optional **Encore** explains what accepted work established, its limits, and where to build next.

Use stronger reasoning where ambiguity is expensive, then let another person or model carry out the bounded work. This is a coordination strategy; the project does not claim a general performance advantage for a particular model pairing.

| Record | What it gives the next contributor |
|---|---|
| **Rockstar — `R-xxxx`** | The governing work order: what to do, why, under whose authority, and what would establish completion. |
| **Encore — `H-xxxx`** | An independently judged, officially inducted account of what stands, why it stands, where the evidence stops, and where new work can begin. An Encore is optional; a good ordinary record may already be enough. |

**The Encore shows where to build from; the RLGWO defines, commissions, and helps certify what gets built next.**

## Start with a real example

1. Read [H-0001 — Maintain the decision-complete work-order method](https://github.com/theislampill/RLGWO/issues/8). Start with **“What stands and where changes belong”**, then its concrete maintenance decision. It shows what the method established and what the evidence does not establish.
2. Follow its owning [R-0001 — Standalone standard, documentation and worked examples](https://github.com/theislampill/RLGWO/issues/1). Its specification, results and reopening rules show how the work was commissioned and judged. The historical supplements remain in that same issue thread.
3. Choose a skill below, then use the contribution routes to decide your next action. The public teaching is self-contained; the [publication boundary](PUBLICATION.md) explains why some historical observations cannot be independently replayed from this edition.

GitHub Issues is the canonical home for both records. Browse **[all Rockstars](https://github.com/theislampill/RLGWO/issues?q=is%3Aissue%20label%3Awork-order)** or **[all inducted Encores](https://github.com/theislampill/RLGWO/issues?q=is%3Aissue%20label%3Acore)** across open **and closed** states. Closed Encores are normal maintained references. A record's current or stale scope is stated in its body.

## Choose and install a skill

| Your task | Complete package | Ask the agent to do this |
|---|---|---|
| Draft, review, file, amend, receive or continue a work order | [RLGWO](skills/rlgwo/SKILL.md): eight files, including all seven references | “Use the RLGWO skill to receive this work, recover its current owner and authority, and identify the next action.” |
| Assess whether accepted work warrants an Encore; draft, review or maintain one | [Encore](skills/encore/SKILL.md): seven files, including five references and the host configuration | “Use the Encore skill to assess this accepted work and its ordinary record before proposing an induction.” |

Download `rlgwo-0.1.0.skill`, `encore-0.1.0.skill`, `release-manifest.json` and `SHA256SUMS` from the [v0.1.0 release](https://github.com/theislampill/RLGWO/releases/tag/v0.1.0), verify their checksums, and install the **whole** `rlgwo/` or `encore/` folder using your host's supported skill procedure. Each `.skill` file is a ZIP-format archive; local Codex use requires extracting the complete folder. The original release used `.zip` names; its separately retained `.original` metadata records those historical names and must not be mixed with the four current files. See the [distribution correction](PACKAGES.md#distribution-correction) for the corrected main source and the unchanged original v0.1.0 tag. If the corrected file set is not yet listed, use the complete source folders from an exact corrected checkout; a version in a manifest is not evidence that the assets were published.

**[Package versions, requirements, installation and verification → PACKAGES.md](PACKAGES.md)**

The packages contain instructions and local teaching references. Your host must be able to read those references and support the actions you request. Installation does not grant GitHub access or permission to write. Explicit invocation, automatic invocation and actual live writing are different claims; use the qualification limits reported for the exact release you install.

## Choose the right contribution route

Start by finding the existing obligation, including closed records. Read a current applicable Encore when one exists, then its Rockstar and relevant sources.

| What you found | Appropriate next step |
|---|---|
| An obvious, authorized spelling or equivalent-link correction | Make the bounded correction and verify it. A new work order is unnecessary. |
| New evidence or a changed requirement within an existing obligation | Propose an amendment on its Rockstar. Preserve what was previously accepted; reopen that Rockstar when renewed substantive work requires it. |
| A distinct obligation that an adequate amendment would lose | Propose a new Rockstar, explaining the separate responsibility or acceptance boundary. Search both states first; the maintainer reconciles its project ID. |
| An Encore that no longer represents accepted work | Check its Rockstar and sources, and make the affected reliance limit visible. Correct a mistaken account of intact accepted work through the standing review process. A substantive change to the governing decision belongs to its Rockstar; after acceptance, reassess the affected Encore scope and update the same closed issue when warranted. |

Rockstars use **`work-order`**. Official Encores use **`core`** and share their Rockstar's four-digit hexadecimal suffix; their GitHub issue numbers are separate. A draft is not an official H record and does not receive `core`. A closed issue, successful test or available tool cannot substitute for the actual accepting decision.

See **[CONTRIBUTING.md](CONTRIBUTING.md)** for issue proposals, focused pull requests, evidence and package changes. Current first-release work is governed by **[R-0008](https://github.com/theislampill/RLGWO/issues/15)**. **[R-0006](https://github.com/theislampill/RLGWO/issues/6)** owns standing Encore induction and re-induction.

## Read the method without installing anything

| Need | Reference |
|---|---|
| Definition, ownership, authority and acceptance | [RLGWO standard](skills/rlgwo/references/STANDARD.md) |
| Build a complete executable order | [Full form](skills/rlgwo/references/FORMAT.md) and [drafting guidance](skills/rlgwo/references/DRAFTING.md) |
| Continue or amend existing work | [Current specification and scoped amendments](skills/rlgwo/references/DRAFTING.md#10-maintain-one-current-specification-and-scoped-amendments) |
| Review what the order actually supports | [Review method](skills/rlgwo/references/REVIEW.md) |
| Follow complete fictional cases | [Engineering and its lifecycle](skills/rlgwo/references/EXAMPLE-ENGINEERING.md), [research](skills/rlgwo/references/EXAMPLE-RESEARCH.md), and [matched cases](skills/rlgwo/references/CASES.md) |
| Understand optional Encore practice | [Overview](encore/README.md), [standard](encore/STANDARD.md), [form](encore/FORMAT.md), [induction](encore/INDUCTION.md), and [complete fictional example](encore/EXAMPLE.md) |

The full form is the default for serious work. A justified concise order can suit a small undertaking; an ordinary correction may need no order at all. Depth means supplying the decisions needed to do and judge the work, not reaching a word count. In another project, use that project's real tracker, ownership and authority rather than importing this repository's issue conventions.

## Evidence and reuse rights

The seven migrated Rockstar/Encore pairs retain full safe specifications, material decisions, adverse results and historical limits. The private originals and raw evaluation material were not imported. Earlier observations apply to their named historical subjects; the release's fresh package and reader checks are reported separately. See [PUBLICATION.md](PUBLICATION.md) and [R-0007's historical readiness account](https://github.com/theislampill/RLGWO/issues/7).

Identified owner-controlled material is **publicly available under Waqf-DPL Level 1 Isnad**, subject to the authoritative **Arabic draft dated 2026-08-31**, including all general conditions in §3. Read [LICENSE.md](LICENSE.md), [LICENSE-SCOPE.md](LICENSE-SCOPE.md) and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). No OSI approval, unrestricted-use or automatic future-version claim is made. A license notice does not itself authorize publication.
