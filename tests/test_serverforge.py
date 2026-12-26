import tempfile
import time
import unittest
from pathlib import Path

from serverforge import enforce_retention, validate_config_data


class TestServerForge(unittest.TestCase):
    def test_valid_config(self):
        cfg = {
            "server_name": "survival-realm",
            "port": 25565,
            "memory_mb": 4096,
            "backup_retention": 5,
        }
        self.assertEqual(validate_config_data(cfg), [])

    def test_invalid_port_and_memory(self):
        cfg = {
            "server_name": "",
            "port": 80,
            "memory_mb": 256,
            "backup_retention": 0,
        }
        errors = validate_config_data(cfg)
        self.assertEqual(len(errors), 4)

    def test_backup_retention_cleanup(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            for i in range(4):
                f = dest / f"backup_world_2026010{i}_120000.tar.gz"
                f.write_text("dummy", encoding="utf-8")
                time.sleep(0.02)

            removed = enforce_retention(dest, "backup_world_", keep=2)
            self.assertEqual(len(removed), 2)
            self.assertEqual(len(list(dest.glob("backup_world_*.tar.gz"))), 2)


if __name__ == "__main__":
    unittest.main()
