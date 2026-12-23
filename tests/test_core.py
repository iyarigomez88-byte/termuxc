import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from commander.core import InventoryPolicy, PolicyError, doctor, inventory, plan


class CommanderTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "root"
        self.root.mkdir()
        (self.root / "sample.txt").write_text("fixture")
        (self.root / "sub").mkdir()
        (self.root / "sub" / "another.txt").write_text("fixture")
        outside = Path(self.tmp.name) / "outside"
        outside.mkdir()
        (outside / "outside.txt").write_text("fixture")
        (self.root / "link").symlink_to(outside, target_is_directory=True)

    def test_inventory_counts_and_skips_symlink(self):
        result = inventory(str(self.root), InventoryPolicy())
        self.assertEqual(result["files"], 2)
        self.assertEqual(result["directories"], 1)
        self.assertEqual(result["symlinks_skipped"], 1)
        self.assertTrue(result["complete"])

    def test_no_names_or_contents(self):
        result = json.dumps(inventory(str(self.root), InventoryPolicy()))
        for value in ("sample.txt", "another.txt", "fixture", "outside.txt", str(self.root)):
            self.assertNotIn(value, result)

    def test_limit_is_partial(self):
        result = inventory(str(self.root), InventoryPolicy(max_entries=1))
        self.assertEqual(result["entries"], 1)
        self.assertTrue(result["limit_reached"])
        self.assertFalse(result["complete"])

    def test_depth_is_partial(self):
        result = inventory(str(self.root), InventoryPolicy(max_depth=0))
        self.assertEqual(result["files"], 1)
        self.assertEqual(result["depth_limited"], 1)
        self.assertFalse(result["complete"])

    def test_reject_symlink_root(self):
        with self.assertRaises(OSError):
            inventory(str(self.root / "link"), InventoryPolicy())

    def test_invalid_budget(self):
        for value in (0, 100001, True):
            with self.assertRaises(PolicyError):
                InventoryPolicy(max_entries=value)

    def test_planned_adapter_is_not_executed(self):
        result = plan("usb.inventory")
        self.assertEqual(result["status"], "planned")
        self.assertFalse(result["executed"])

    def test_unknown_capability_denied(self):
        with self.assertRaises(PolicyError):
            plan("shell.exec")

    def test_no_network_or_shell(self):
        self.assertFalse(doctor()["network_listener"])
        self.assertFalse(doctor()["arbitrary_shell"])

    def test_cli_error_does_not_leak_path(self):
        missing = str(self.root / "private-name")
        completed = subprocess.run([sys.executable, "-m", "commander", "inventory",
                                    "--root", missing], capture_output=True, text=True)
        self.assertEqual(completed.returncode, 2)
        self.assertNotIn(missing, completed.stdout + completed.stderr)
        self.assertFalse(json.loads(completed.stdout)["ok"])

    def test_cli_success(self):
        completed = subprocess.run([sys.executable, "-m", "commander", "inventory",
                                    "--root", str(self.root)], capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(json.loads(completed.stdout)["result"]["files"], 2)

if __name__ == "__main__":
    unittest.main()
