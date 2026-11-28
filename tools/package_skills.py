"""Validate and build the versioned RLGWO and Encore skill packages."""

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile, ZipInfo


PACKAGE_NAMES = ("encore", "rlgwo")
SOURCE_ROOT = Path(__file__).resolve().parents[1]
ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
RELEASE_VERSION = re.compile(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}")
PATH_COMPONENT = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*")
WINDOWS_DEVICE = re.compile(r"(?:CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9])(?:\.|$)", re.I)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require_path_type(path: Path, check) -> None:
    mode = path.lstat().st_mode
    if stat.S_ISLNK(mode):
        raise ValueError(f"symlink is forbidden: {path}")
    if not check(mode):
        raise ValueError(f"unexpected file type: {path}")


def unique_json_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate manifest key: {key}")
        result[key] = value
    return result


def load_manifest() -> dict:
    path = SOURCE_ROOT / "PACKAGE-MANIFESTS.json"
    require_path_type(path, stat.S_ISREG)
    manifest = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_json_object)
    if (
        not isinstance(manifest, dict)
        or set(manifest) != {"schema", "version", "packages"}
        or type(manifest["schema"]) is not int
        or manifest["schema"] != 1
        or not isinstance(manifest["version"], str)
        or not RELEASE_VERSION.fullmatch(manifest["version"])
        or not isinstance(manifest["packages"], dict)
        or set(manifest["packages"]) != set(PACKAGE_NAMES)
    ):
        raise ValueError("invalid source manifest schema, version, or package names")
    return manifest


def validate_member_path(path) -> list[str]:
    if not isinstance(path, str):
        raise ValueError(f"unsafe archive path: {path!r}")
    parts = path.split("/")
    for part in parts:
        if not PATH_COMPONENT.fullmatch(part) or part.endswith(".") or WINDOWS_DEVICE.match(part):
            raise ValueError(f"unsafe archive path: {path!r}")
    return parts


def read_package(root: Path, name: str, manifest: dict) -> dict[str, bytes]:
    if (
        not isinstance(manifest, dict)
        or set(manifest) != {"files", "bytes", "fingerprint"}
        or type(manifest["bytes"]) is not int
        or not isinstance(manifest["files"], list)
    ):
        raise ValueError(f"invalid manifest for {name}")

    listed = {}
    directories = set()
    path_spellings = {}
    for entry in manifest["files"]:
        if (
            not isinstance(entry, dict)
            or set(entry) != {"path", "bytes", "sha256"}
            or type(entry["bytes"]) is not int
        ):
            raise ValueError(f"invalid manifest file entry for {name}: {entry!r}")
        relative = entry["path"]
        parts = validate_member_path(relative)
        if relative in listed:
            raise ValueError(f"duplicate archive path: {name}/{relative}")
        for end in range(1, len(parts) + 1):
            prefix = "/".join(parts[:end])
            if path_spellings.setdefault(prefix.lower(), prefix) != prefix:
                raise ValueError(f"case-colliding archive path: {name}/{prefix}")
            if end < len(parts):
                directories.add(prefix)
        listed[relative] = entry
    if "SKILL.md" not in listed or directories.intersection(listed):
        raise ValueError(f"invalid SKILL.md or file/directory paths in manifest for {name}")

    require_path_type(root, stat.S_ISDIR)
    paths = {}
    pending = [root]
    while pending:
        for path in sorted(pending.pop().iterdir()):
            relative = path.relative_to(root).as_posix()
            mode = path.lstat().st_mode
            if stat.S_ISLNK(mode):
                raise ValueError(f"symlink is forbidden: {path}")
            if relative in directories and stat.S_ISDIR(mode):
                pending.append(path)
            elif relative in listed and stat.S_ISREG(mode):
                paths[relative] = path
            else:
                raise ValueError(f"unlisted path or unexpected file type: {name}/{relative}")

    missing = sorted(listed.keys() - paths.keys())
    if missing:
        raise ValueError(f"missing members of {name}: {', '.join(missing)}")

    data = {}
    fingerprint = hashlib.sha256()
    for relative, path in sorted(paths.items()):
        content = path.read_bytes()
        checksum = sha256(content)
        entry = listed[relative]
        if entry["bytes"] != len(content) or entry["sha256"] != checksum:
            raise ValueError(f"bytes or sha256 mismatch for {name}/{relative}")
        data[relative] = content
        fingerprint.update(f"{checksum}  {relative}\n".encode("utf-8"))
    if manifest["bytes"] != sum(map(len, data.values())):
        raise ValueError(f"package byte count mismatch for {name}")
    if manifest["fingerprint"] != f"{name}-sha256:{fingerprint.hexdigest()}":
        raise ValueError(f"package fingerprint mismatch for {name}")
    return data


def make_zip(name: str, files: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with ZipFile(buffer, "w", compression=ZIP_STORED) as archive:
        for relative, content in files.items():
            info = ZipInfo(f"{name}/{relative}", date_time=ZIP_TIMESTAMP)
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(info, content)
    return buffer.getvalue()


def output_needed(path: Path, content: bytes) -> bool:
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return True
    if not stat.S_ISREG(mode) or path.read_bytes() != content:
        raise ValueError(f"output conflict: {path}")
    return False


def write_outputs(output: Path, files: dict[str, bytes]) -> None:
    output.mkdir(parents=True, exist_ok=True)
    pending = {name: content for name, content in files.items() if output_needed(output / name, content)}
    if not pending:
        return

    # Publish complete files without replacing an existing destination, even on a concurrent build.
    with TemporaryDirectory(prefix=".package-build-", dir=output) as staging:
        for name, content in pending.items():
            (Path(staging) / name).write_bytes(content)
        for name, content in pending.items():
            try:
                os.link(Path(staging) / name, output / name)
            except FileExistsError:
                if output_needed(output / name, content):
                    raise


def build(output: Path) -> None:
    if output.is_symlink():
        raise ValueError(f"output directory is a symlink: {output}")
    output = output.resolve()
    skills = SOURCE_ROOT / "skills"
    for name in PACKAGE_NAMES:
        if output.is_relative_to((skills / name).resolve()):
            raise ValueError(f"output directory is inside a source package: {output}")

    manifest = load_manifest()
    require_path_type(skills, stat.S_ISDIR)
    packages = {name: read_package(skills / name, name, manifest["packages"][name])
                for name in PACKAGE_NAMES}
    version = manifest["version"]
    files = {f"{name}-{version}.skill": make_zip(name, data) for name, data in packages.items()}
    archives = {name: {"bytes": len(data), "sha256": sha256(data)} for name, data in files.items()}
    release_manifest = {**manifest, "archives": archives}
    files["release-manifest.json"] = (
        json.dumps(release_manifest, indent=2, ensure_ascii=True, sort_keys=True) + "\n"
    ).encode("utf-8")
    files["SHA256SUMS"] = "".join(
        f"{sha256(data)}  {name}\n" for name, data in sorted(files.items())
    ).encode("ascii")
    write_outputs(output, files)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, help="directory for the built assets")
    args = parser.parse_args()
    try:
        build(args.output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"package_skills: {error}\n")


if __name__ == "__main__":
    main()
