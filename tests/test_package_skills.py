"""Exercise release packaging through its command-line entry point."""

import hashlib
import json
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZIP_STORED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
BASELINES = {
    "rlgwo": (
        8, 177904,
        "rlgwo-sha256:52093335be4e0dbb614cf01d6615da4d9dd98672f9bbe740a63b2978805498e2",
    ),
    "encore": (
        7, 60819,
        "encore-sha256:20776e587e3ecce0c91c12ae1a4ac8c29f70415522798b2c0cbf76fd31711b6f",
    ),
}
OUTPUTS = {"rlgwo-0.1.1.skill", "encore-0.1.1.skill", "release-manifest.json", "SHA256SUMS"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


class PackagingTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.scratch = Path(temporary.name)

    def run_build(self, output, root=ROOT):
        return subprocess.run(
            [sys.executable, str(root / "tools/package_skills.py"), "--output", str(output)],
            cwd=self.scratch,
            capture_output=True,
            text=True,
        )

    def copy_source(self):
        root = self.scratch / "source"
        shutil.copytree(ROOT / "skills", root / "skills")
        shutil.copytree(ROOT / "tools", root / "tools")
        shutil.copy2(ROOT / "PACKAGE-MANIFESTS.json", root)
        return root

    def assert_source_rejected(self, root, error):
        output = self.scratch / "build"
        result = self.run_build(output, root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(error, result.stderr)
        self.assertFalse(output.exists())

    def test_build_archives_match_source_and_repeat_byte_for_byte(self):
        fresh_builds = [self.scratch / "first", self.scratch / "second"]
        for output in fresh_builds:
            result = self.run_build(output)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual({path.name for path in output.iterdir()}, OUTPUTS)
        first, second = fresh_builds
        for name in OUTPUTS:
            self.assertEqual((first / name).read_bytes(), (second / name).read_bytes())

        manifest = json.loads((first / "release-manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], 1)
        self.assertEqual(manifest["version"], "0.1.1")
        source_manifest = json.loads((ROOT / "PACKAGE-MANIFESTS.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["packages"], source_manifest["packages"])
        self.assertEqual(set(manifest["packages"]), set(BASELINES))
        self.assertEqual(set(manifest["archives"]), OUTPUTS - {"release-manifest.json", "SHA256SUMS"})

        for package, (count, size, fingerprint) in BASELINES.items():
            with self.subTest(package=package):
                archive_name = f"{package}-0.1.1.skill"
                archive_path = first / archive_name
                archive = archive_path.read_bytes()
                self.assertEqual(manifest["archives"][archive_name], {
                    "bytes": len(archive), "sha256": digest(archive),
                })
                source = ROOT / "skills" / package
                source_paths = sorted(path.relative_to(source).as_posix()
                                      for path in source.rglob("*") if path.is_file())
                self.assertEqual(len(source_paths), count)
                with ZipFile(archive_path) as bundle:
                    self.assertEqual(bundle.namelist(), [f"{package}/{path}" for path in source_paths])
                    for info in bundle.infolist():
                        self.assertEqual(info.date_time, (1980, 1, 1, 0, 0, 0))
                        self.assertEqual(info.compress_type, ZIP_STORED)
                        self.assertEqual(info.create_system, 3)
                        self.assertEqual(info.external_attr >> 16, stat.S_IFREG | 0o644)
                    bundle.extractall(self.scratch / "extracted")

                rows = []
                for relative in source_paths:
                    extracted = (self.scratch / "extracted" / package / relative).read_bytes()
                    self.assertEqual(extracted, (source / relative).read_bytes())
                    if package == "encore" and relative.startswith("references/"):
                        self.assertEqual(extracted, (ROOT / "encore" / Path(relative).name).read_bytes())
                    rows.append({"path": relative, "bytes": len(extracted), "sha256": digest(extracted)})
                self.assertEqual(sum(row["bytes"] for row in rows), size)
                self.assertEqual(manifest["packages"][package], {
                    "files": rows, "bytes": size, "fingerprint": fingerprint,
                })

        expected_sums = "".join(f"{digest((first / name).read_bytes())}  {name}\n"
                                for name in sorted(OUTPUTS - {"SHA256SUMS"}))
        self.assertEqual((first / "SHA256SUMS").read_bytes(), expected_sums.encode("ascii"))

    def test_missing_reference_is_rejected(self):
        source = self.copy_source()
        (source / "skills/rlgwo/references/FORMAT.md").unlink()
        self.assert_source_rejected(source, "missing")

    def test_single_changed_byte_is_rejected(self):
        source = self.copy_source()
        reference = source / "skills/encore/references/FORMAT.md"
        original = reference.read_bytes()
        reference.write_bytes(bytes([original[0] ^ 1]) + original[1:])
        self.assert_source_rejected(source, "sha256")

    def test_unlisted_source_file_is_rejected(self):
        source = self.copy_source()
        (source / "skills/encore/references/unlisted.md").write_bytes(b"extra")
        self.assert_source_rejected(source, "unlisted")

    def test_symlink_replacing_listed_file_is_rejected(self):
        source = self.copy_source()
        reference = source / "skills/rlgwo/references/FORMAT.md"
        reference.unlink()
        try:
            reference.symlink_to(ROOT / "skills/rlgwo/references/FORMAT.md")
        except (NotImplementedError, OSError) as error:
            self.skipTest(f"symlinks unavailable: {error}")
        self.assert_source_rejected(source, "symlink")

    def test_unsafe_manifest_member_is_rejected(self):
        source = self.copy_source()
        path = source / "PACKAGE-MANIFESTS.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["packages"]["rlgwo"]["files"][0]["path"] = "../SKILL.md"
        path.write_text(json.dumps(manifest), encoding="utf-8")
        self.assert_source_rejected(source, "unsafe")

    def test_incorrect_manifest_fingerprint_is_rejected(self):
        source = self.copy_source()
        path = source / "PACKAGE-MANIFESTS.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["packages"]["rlgwo"]["fingerprint"] = "rlgwo-sha256:" + "0" * 64
        path.write_text(json.dumps(manifest), encoding="utf-8")
        self.assert_source_rejected(source, "fingerprint")

    def test_output_inside_either_source_package_is_rejected(self):
        source = self.copy_source()
        for package in BASELINES:
            with self.subTest(package=package):
                output = source / "skills" / package / "build"
                result = self.run_build(output, source)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("source package", result.stderr)
                self.assertFalse(output.exists())

    def test_preexisting_conflict_leaves_destination_untouched(self):
        output = self.scratch / "build"
        output.mkdir()
        (output / "unrelated.txt").write_bytes(b"keep me")
        (output / "rlgwo-0.1.1.skill").write_bytes(b"preexisting")
        result = self.run_build(output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("conflict", result.stderr)
        self.assertEqual({path.name: path.read_bytes() for path in output.iterdir()}, {
            "unrelated.txt": b"keep me",
            "rlgwo-0.1.1.skill": b"preexisting",
        })

    def test_retry_keeps_identical_outputs_and_unrelated_files(self):
        output = self.scratch / "build"
        output.mkdir()
        (output / "unrelated.txt").write_bytes(b"keep me")
        result = self.run_build(output)
        self.assertEqual(result.returncode, 0, result.stderr)
        before = {path.name: path.read_bytes() for path in output.iterdir()}
        result = self.run_build(output)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({path.name: path.read_bytes() for path in output.iterdir()}, before)
        self.assertEqual(before["unrelated.txt"], b"keep me")


if __name__ == "__main__":
    unittest.main()
