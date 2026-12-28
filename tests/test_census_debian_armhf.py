"""Unit tests for the Debian Packages index parser."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "census-debian-armhf.py"
SPEC = importlib.util.spec_from_file_location("census_debian_armhf", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class ControlParserTests(unittest.TestCase):
    def test_folded_dependency_fields_are_joined(self):
        raw = (
            "Package: sample\nArchitecture: armhf\n"
            "Depends: libc6 (>= 2.0),\n libgcc-s1,\n zlib1g | zlib1g-udeb\n\n"
        )
        record = next(MODULE.parse_control(raw))
        self.assertEqual(
            record["Depends"],
            "libc6 (>= 2.0), libgcc-s1, zlib1g | zlib1g-udeb",
        )

    def test_split_respects_version_commas(self):
        self.assertEqual(
            MODULE.split_top_level("libc6 (>= 2.0), foo | bar", ","),
            ["libc6 (>= 2.0)", "foo | bar"],
        )

    def test_pre_depends_and_first_available_alternative(self):
        raw = """Package: base
Architecture: armhf
Pre-Depends: setup-helper
Depends: preferred | fallback

Package: setup-helper
Architecture: all

Package: preferred
Architecture: armhf

Package: fallback
Architecture: armhf
"""
        with tempfile.TemporaryDirectory() as directory:
            index = Path(directory) / "Packages"
            index.write_text(raw, encoding="utf-8")
            packages, providers = MODULE.load_index(index)
        order, missing = MODULE.resolve(["base"], packages, providers)
        self.assertEqual(set(order), {"base", "setup-helper", "preferred"})
        self.assertNotIn("fallback", order)
        self.assertEqual(missing, [])

    def test_architecture_filter_and_virtual_provider(self):
        raw = """Package: provider
Architecture: armhf
Provides: virtual-tool (= 1.0)
Size: 10
Installed-Size: 20

Package: wrong-arch
Architecture: amd64
Size: 100
Installed-Size: 200

Package: consumer
Architecture: armhf
Depends: virtual-tool
Size: 5
Installed-Size: 8
"""
        with tempfile.TemporaryDirectory() as directory:
            index = Path(directory) / "Packages"
            index.write_text(raw, encoding="utf-8")
            packages, providers = MODULE.load_index(index)
        self.assertIn("provider", packages)
        self.assertNotIn("wrong-arch", packages)
        self.assertEqual(providers["virtual-tool"], ["provider"])
        order, missing = MODULE.resolve(["consumer"], packages, providers)
        self.assertEqual(set(order), {"consumer", "provider"})
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
