# Distribution package identities

Copy each complete package folder. RLGWO has **eight files**: its entry point and seven references. Encore has **seven files**: its entry point, five references and `agents/openai.yaml`. No icon is distributed. The five Encore references match the standalone `encore/` documents byte for byte.

The exact path, byte length and SHA-256 of each file are in [PACKAGE-MANIFESTS.json](PACKAGE-MANIFESTS.json). For each package, sort package-relative paths lexically, concatenate one UTF-8 line per file containing the lowercase SHA-256, two spaces, the path with `/` separators and one LF; hash those lines with SHA-256. The fingerprint is `<package>-sha256:<digest>`. The manifest lives outside the hashed package. Missing or extra distribution files require reconciliation.

These fingerprints identify this distribution. They do not establish installation, automatic invocation, owner acceptance or a rerun of earlier qualification. Refer to the corresponding carried-forward Rockstar for historical results and their access limits.
