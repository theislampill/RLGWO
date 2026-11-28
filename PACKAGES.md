# Skill packages

The distribution version remains **0.1.0**, as directed by the owner. Both the original `.zip` downloads and the corrected `.skill` downloads use that version; their exact download revision is identified by filenames, hashes and the release receipt. A package fingerprint identifies the exact paths and bytes of its skill files. The version is recorded outside the skill folders and does not change the method's own edition status. Actual availability is shown on the Releases page. The [distribution correction](#distribution-correction) distinguishes the corrected main source from the unchanged original v0.1.0 tag.

| Skill | Release archive | Contents |
| --- | --- | --- |
| RLGWO | `rlgwo-0.1.0.skill` | `rlgwo/` with `SKILL.md` and seven references, eight files total |
| Encore | `encore-0.1.0.skill` | `encore/` with `SKILL.md`, five references, and `agents/openai.yaml`, seven files total |

Each `.skill` file is a ZIP-format archive containing the complete named skill folder. This is the project's distribution naming convention; it does not establish native archive import on every host. Use a ZIP-capable extractor. If your extractor requires a `.zip` extension, renaming a local copy leaves its bytes and SHA-256 unchanged.

The Encore references match the standalone [Encore documents](encore/) byte for byte. The package manifests omit an icon.

## Download and verify

The corrected [v0.1.0 release](https://github.com/theislampill/RLGWO/releases/tag/v0.1.0) uses four current files: `rlgwo-0.1.0.skill`, `encore-0.1.0.skill`, `release-manifest.json`, and `SHA256SUMS`. Use that complete set together. If those corrected files are not yet listed, use `skills/rlgwo/` or `skills/encore/` from an exact corrected source checkout as the complete package folder. A staged version or branch does not itself establish publication.

Two additional files, `release-manifest.original.json` and `SHA256SUMS.original`, preserve the original metadata. `SHA256SUMS.original` still names the original `.zip` files and `release-manifest.json`. These are historical records, not part of the four current files. Do not mix them with the current downloads or use them for current verification. Use only the current `SHA256SUMS` with the four current files. The release note records the actual distribution correction and its source; the original tag alone does not identify the corrected builder or tests.

To check the download, place all four assets in one directory and run the following from that directory on a system with `sha256sum`:

```sh
sha256sum -c SHA256SUMS
```

`release-manifest.json` records the distribution version, the expected SHA-256 and byte length of each `.skill` file, and the paths, SHA-256 hashes, byte lengths, and fingerprints of the skill files. [PACKAGE-MANIFESTS.json](PACKAGE-MANIFESTS.json) records the same version and skill file identities in the source checkout.

To calculate a package fingerprint, sort its package-relative paths lexically. For each path, concatenate the lowercase file SHA-256, two spaces, the path using `/` separators, and one LF. Hash the resulting UTF-8 bytes with SHA-256 and prefix the digest with `<package>-sha256:`. For example, the RLGWO fingerprint begins with `rlgwo-sha256:`.

## Extract and invoke

Extract the selected `.skill` file as a ZIP archive and keep the top-level `rlgwo/` or `encore/` folder intact. Follow your local skill host’s instructions to install the whole folder. Place `SKILL.md` directly inside the named package folder with its `references/` directory and, for Encore, its `agents/` directory beside it. After your host loads the skill, explicitly ask the agent to apply RLGWO or Encore to your task.

Checksums verify distribution bytes. Installation, host discovery, explicit or automatic invocation, and live-write behavior each require validation on the host where they will be used. Historical results and their scope are recorded in [Publication and evidence](PUBLICATION.md).

### Codex: project-local installation

Codex supports local skills under a project's `.agents/skills/` directory. Follow the current [official skill documentation](https://learn.chatgpt.com/docs/build-skills) for your installed host. You need a working Codex installation/session, local file access to the complete package and its references, and the permissions required for your actual task. These instruction packages have no Python or Node runtime dependency; Python is used only to build release assets.

From your project's root, extract the chosen archive into `.agents/skills/`. For example, on a system with `unzip`, using the actual path to your verified download:

```sh
mkdir -p .agents/skills
unzip /path/to/rlgwo-0.1.0.skill -d .agents/skills
```

For Encore, use `encore-0.1.0.skill` instead. The resulting entry points must be `.agents/skills/rlgwo/SKILL.md` and `.agents/skills/encore/SKILL.md`, with all their sibling package files intact. Use a fresh destination; if replacing an existing installation, preserve its version first and replace the complete package deliberately instead of combining files from different versions.

Start a fresh Codex session in that project and confirm the installed skill is available. Explicitly invoke `$rlgwo` or `$encore` with your task. If another installation has the same skill name, select/check the intended project path; matching names alone do not identify the bytes. The [Codex App Server](https://learn.chatgpt.com/docs/app-server) also supports an explicit skill input with its exact path for clients that use that interface.

Encore's supplied metadata sets `allow_implicit_invocation: false`; a host must accept that metadata for the setting to apply. Its declared products are `chatgpt`, `codex` and `atlas`. The RLGWO package does not supply an implicit-invocation override. The release qualification records the actual host and route observed; neither this layout nor a successful explicit invocation establishes automatic triggering, policy enforcement or support for every host. Other hosts need their own supported whole-folder installation procedure and appropriate qualification.

## Distribution correction

The original v0.1.0 tag remains fixed at commit `3b44c540f9eb9f2ff1d505a684edcd71e45ebe6a`. That source has a stale Encore test baseline: it expects 60,827 unpacked bytes and the fingerprint from before the eight-byte `  - api` line was removed. The repaired package and source manifest correctly contain 60,819 bytes. A fresh run on that published commit produced **nine passing tests and one failing test**. Its builder still generates the original `.zip` names. Earlier passing builder checks did not establish a passing suite on that final repaired source, and correcting main does not alter the tagged source.

The corrected main source updates the test's expected Encore size and fingerprint to the independently verified package identity, changes the builder's download names to `.skill`, and aligns the affected filename checks and installation guidance with distribution version 0.1.0. It retains independent fixed test expectations and the existing complete-member, deterministic-build and rejection controls. The corrected source's ten-test result applies to its recorded revision, not to the unchanged original tag. See [R8's correction amendment](https://github.com/theislampill/RLGWO/issues/15#issuecomment-7235656256) for the reproduced failure and the correction's acceptance boundary.

The executor briefly published v0.1.1 before the owner clarified that the distribution must remain v0.1.0; that mistaken-version release is withdrawn. The [owner's version decision](https://github.com/theislampill/RLGWO/issues/15#issuecomment-7235972958) preserves the original v0.1.0 tag and directs the correction of its existing release. Use the exact corrected source commit identified in R8's correction receipt for the current builder and tests; checking out the original tag reproduces the historical source instead.

All files inside both skill folders are unchanged. The deterministic `.skill` archives have the same bytes as the original v0.1.0 ZIP downloads: RLGWO SHA-256 `41687b2312babf3e64e5ad29c9d394b7addc10ba6c4af996b18ad1b43348ddff`; Encore SHA-256 `3937cb6cd8eab869e39091728f053eac4d28171e3b2911e731b154026e8306c1`. Their outer filenames change. The current release manifest and checksum file identify version 0.1.0 and the `.skill` names. Original metadata is retained under the `.original` names above; the original tag and delivery receipts preserve what was published and observed before this correction.

The corrected suite and archive checks concern source and distribution integrity. They do not establish native `.skill` import or a new installed invocation. The native observations below retain their original archive names and exact subjects; byte equality preserves the connection to those unchanged package contents without claiming a fresh host run.

## Preserved native qualification of the 0.1.0 package bytes

The native check ran on **Windows Codex CLI 0.171.0**, **GPT-6.2 Sol**, medium effort, using the MXC sandbox and project-local installations. Five worker turns covered RLGWO drafting and receiving, five Encore decisions, and a newcomer installation followed by explicit RLGWO use. RLGWO's two stages and Encore's decision case received independent PASS verdicts. A separate independent review of the newcomer's unchanged first answer and continuation found that the frozen A4 gate was met; it retains the earlier INCOMPLETE assessment and explains the adjudication. These are finite model observations on that recorded host, using offline public-edition snapshots and fictional task inputs. They are not human usability, anonymous access, automatic-invocation or live-write qualification.

The Encore archive exercised in that decision case had SHA-256 `81f0b16135bb3036ba558e22918f4a00a25f9856e633a9be674b80c90b2fef47`. Codex rejected its unsupported `api` product value and ignored the optional metadata file. [R-0005](https://github.com/theislampill/RLGWO/issues/5) owns the one-line repair removing that value. The entry and five references are unchanged; the corrected metadata and new archive identity are recorded in the manifests. The earlier decision result remains evidence for those unchanged instructions at its original subject; that earlier invocation did not establish that the rejected policy was loaded.

**Corrected-package native receiving passed.** A subsequent single fresh read-only turn on the same recorded host explicitly selected the intended installed Encore entry from ZIP SHA-256 `3937cb6cd8eab869e39091728f053eac4d28171e3b2911e731b154026e8306c1`. It consumed the complete entry, all five references and the corrected metadata, returned an adequate bounded maintenance decision, and completed with exit 0. All seven installed files matched before and after. Independent review accepted the preserved first output. Configuration acceptance is a supported inference joining the actual load/selection and file reads, absence of a target rejection, and the tested version's whole-document parser. Runtime policy enforcement and automatic-invocation behavior remain untested. Other preserved host warnings did not prevent the complete reads or turn; this is not a warning-free or universal-host claim.

Earlier Linux CLI 0.172.0-alpha.2 startup failures remain unavailable-host observations: they reached neither native discovery nor a model turn. The earlier manual reader pass remains a separate manual observation. Neither is relabeled as the later native run. Qualification, publication and owner acceptance are separate acts. See [R-0008](https://github.com/theislampill/RLGWO/issues/15) for the exact evidence, independent verdicts and release decision.

## Build the release assets

Use Python 3.10 or later from the repository root at the exact corrected source commit identified in R8's correction receipt. The unchanged original v0.1.0 tag has the historical builder and stale test baseline described above. Choose a new or existing output directory on a filesystem that supports hard links.

```sh
python tools/package_skills.py --output ../release-build
(cd ../release-build && sha256sum -c SHA256SUMS)
```

The builder validates the source manifest against the complete contents of both skill folders before writing any assets. If an output name already exists, the builder accepts an identical regular file and rejects conflicting contents or file types. Each `.skill` file is a ZIP-format archive containing only its package files, in lexical path order, with stored (uncompressed) entries, a fixed timestamp of 1980-01-01 00:00:00, and regular-file mode 0644. The manifests and checksum file are outside the package folders.

Run the repository's packaging suite from the root:

```sh
python -m unittest discover -s tests -v
```

When an accepted skill-content change alters a package identity, update both the source manifest and the independently checked test baseline. Keep the baseline independent of the manifest so the tests can catch disagreement.
