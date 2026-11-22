import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from app.host_telemetry import fat32_file_guard

MOUNT="/dev/block/vold/public:179,1 /mnt/media_rw/B076-CB73 sdfat rw,fs=vfat:32,errors=remount-ro 0 0"
DB="/storage/B076-CB73/Android/data/com.termux/files/s7-server/L_Monitor/data/observatory.db"

class Fat32GuardTests(unittest.TestCase):
    def test_exfat_has_no_fat32_alert(self):
        self.assertIsNone(fat32_file_guard("observatory.db","host-telemetry.db",mounts=MOUNT.replace("fs=vfat:32","fs=exfat"),resolved_path=DB))

    def test_near_4gib_limit_is_visible_but_no_files_modified(self):
        with patch("app.host_telemetry.Path.stat",autospec=True) as stat:
            stat.side_effect=lambda path: SimpleNamespace(st_size=(3300*1024**2 if str(path).endswith("observatory.db") else 2000*1024**2))
            state=fat32_file_guard(Path("observatory.db"),Path("host-telemetry.db"),mounts=MOUNT,resolved_path=DB)
        self.assertEqual(state["status"],"warning")
        self.assertEqual(state["files"][0]["status"],"warning")
        self.assertEqual(state["files"][1]["status"],"ok")
        self.assertIn("warn-only",state["policy"])

    def test_critical_file_limit(self):
        with patch("app.host_telemetry.Path.stat",return_value=SimpleNamespace(st_size=(1<<32)-1000)):
            state=fat32_file_guard("observatory.db","host-telemetry.db",mounts=MOUNT,resolved_path=DB)
        self.assertEqual(state["status"],"critical")
        self.assertEqual(state["files"][0]["remainingBytes"],999)
