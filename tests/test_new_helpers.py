import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/dependency-management-blueprint/scripts"))
sys.path.insert(0, str(ROOT / "skills/asset-pipeline-blueprint/scripts"))
from check_dependency_graph import check as check_dependency_graph
from check_asset_manifest import check as check_asset_manifest


class DependencyGraphTests(unittest.TestCase):
    def test_acyclic_graph_with_required_and_optional_edges(self):
        graph = {"components": [
            {"id": "app", "dependencies": [{"id": "core", "kind": "required"}]},
            {"id": "core", "dependencies": [{"id": "metrics", "kind": "optional"}]},
            {"id": "metrics", "dependencies": []},
        ]}
        self.assertEqual(check_dependency_graph(graph), [])

    def test_missing_edge_and_cycle_are_reported(self):
        graph = {"components": [
            {"id": "a", "dependencies": [{"id": "b", "kind": "required"}]},
            {"id": "b", "dependencies": [
                {"id": "a", "kind": "optional"},
                {"id": "missing", "kind": "required"},
            ]},
        ]}
        errors = check_dependency_graph(graph)
        self.assertTrue(any("dependency cycle" in error for error in errors))
        self.assertTrue(any("unknown component 'missing'" in error for error in errors))

    def test_malformed_nested_values_are_reported_without_raising(self):
        graph = {"components": [
            {"id": [], "dependencies": []},
            {"id": "valid", "dependencies": [{"id": "valid", "kind": []}]},
        ]}
        errors = check_dependency_graph(graph)
        self.assertTrue(any("id must be a non-empty string" in error for error in errors))
        self.assertTrue(any("kind must be required or optional" in error for error in errors))


class AssetManifestTests(unittest.TestCase):
    def test_exact_path_size_and_hash_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "ui").mkdir()
            content = b"test"
            (root / "ui/icon.bin").write_bytes(content)
            manifest = {"assets": [{
                "path": "ui/icon.bin",
                "size_bytes": len(content),
                "sha256": hashlib.sha256(content).hexdigest(),
            }]}
            self.assertEqual(check_asset_manifest(root, manifest), [])

    def test_case_mismatch_and_traversal_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "ui").mkdir()
            (root / "ui/Icon.bin").write_bytes(b"test")
            manifest = {"assets": [
                {"path": "ui/icon.bin", "size_bytes": 4, "sha256": hashlib.sha256(b"test").hexdigest()},
                {"path": "../outside", "size_bytes": 0, "sha256": "0" * 64},
            ]}
            errors = check_asset_manifest(root, manifest)
            self.assertTrue(any("exact path component is missing" in error for error in errors))
            self.assertTrue(any("escapes package root" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
