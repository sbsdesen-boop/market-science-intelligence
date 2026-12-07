import contextlib
import hashlib
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from scripts.kraken_archive_inventory import main, sniff_csv_bytes


class KrakenArchiveInventoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, source, out):
        stdout = io.StringIO()
        with patch("sys.argv", ["kraken_archive_inventory.py", str(source), "--out", str(out)]):
            with contextlib.redirect_stdout(stdout):
                code = main()
        return code, stdout.getvalue()

    def make_zip(self, path):
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_STORED) as zf:
            zf.writestr("PAIR/1.csv", "time,open,high,low,close,volume\n1,1,2,1,2,10\n")
            zf.writestr("README.txt", "synthetic archive\n")
        return path

    def test_zip_inventory_hashes_archive_and_members_without_modifying_source(self):
        source = self.make_zip(self.root / "sample.zip")
        before = hashlib.sha256(source.read_bytes()).hexdigest()
        out = self.root / "reports"
        code, output = self.run_cli(source, out)
        self.assertEqual(code, 0)
        result = json.loads(output)
        self.assertEqual(result["status"], "PASS")
        self.assertFalse(result["source_modified"])
        report = json.loads((out / "kraken_archive_inventory.json").read_text(encoding="utf-8"))
        self.assertEqual(report["source_sha256"], before)
        self.assertEqual(report["zip_crc_test"], "PASS")
        csv_member = next(m for m in report["members"] if m["member_path"] == "PAIR/1.csv")
        self.assertEqual(len(csv_member["sha256"]), 64)
        self.assertEqual(csv_member["csv_header_or_sample"]["delimiter"], ",")
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), before)

    def test_zip_crc_is_checked_during_hashing_without_separate_testzip_pass(self):
        source = self.make_zip(self.root / "sample.zip")
        out = self.root / "reports"
        with patch.object(zipfile.ZipFile, "testzip", side_effect=AssertionError("second archive pass")):
            code, output = self.run_cli(source, out)
        self.assertEqual(code, 0)
        report = json.loads((out / "kraken_archive_inventory.json").read_text(encoding="utf-8"))
        self.assertEqual(report["zip_crc_test"], "PASS")

    def test_directory_inventory_hashes_nested_files(self):
        source = self.root / "extracted"
        (source / "PAIR").mkdir(parents=True)
        payload = b"time;open;close\n1;1;2\n"
        (source / "PAIR" / "1.csv").write_bytes(payload)
        out = self.root / "reports"
        code, output = self.run_cli(source, out)
        self.assertEqual(code, 0)
        report = json.loads((out / "kraken_archive_inventory.json").read_text(encoding="utf-8"))
        self.assertEqual(report["source_type"], "extracted_directory")
        self.assertEqual(report["members"][0]["sha256"], hashlib.sha256(payload).hexdigest())
        self.assertEqual(report["members"][0]["csv_header_or_sample"]["delimiter"], ";")

    def test_tab_delimited_csv_is_detected(self):
        sample = b"time\topen\tclose\n1\t1\t2\n"
        self.assertEqual(sniff_csv_bytes(sample)["delimiter"], "\t")

    def test_nonempty_output_directory_is_refused(self):
        source = self.make_zip(self.root / "sample.zip")
        out = self.root / "reports"
        out.mkdir()
        marker = out / "keep.txt"
        marker.write_text("keep")
        with patch("sys.argv", ["tool", str(source), "--out", str(out)]):
            with self.assertRaises(SystemExit):
                main()
        self.assertEqual(marker.read_text(), "keep")

    def test_output_path_that_is_file_is_refused_cleanly(self):
        source = self.make_zip(self.root / "sample.zip")
        out = self.root / "not-a-directory"
        out.write_text("keep")
        with patch("sys.argv", ["tool", str(source), "--out", str(out)]):
            with self.assertRaises(SystemExit):
                main()
        self.assertEqual(out.read_text(), "keep")

    def test_output_inside_source_directory_is_refused(self):
        source = self.root / "extracted"
        source.mkdir()
        out = source / "reports"
        with patch("sys.argv", ["tool", str(source), "--out", str(out)]):
            with self.assertRaises(SystemExit):
                main()
        self.assertFalse(out.exists())

    def test_output_equal_to_source_is_refused(self):
        source = self.root / "extracted"
        source.mkdir()
        with patch("sys.argv", ["tool", str(source), "--out", str(source)]):
            with self.assertRaises(SystemExit):
                main()

    def test_corrupt_zip_crc_is_reported_as_failure(self):
        source = self.make_zip(self.root / "corrupt.zip")
        raw = bytearray(source.read_bytes())
        with zipfile.ZipFile(source) as zf:
            info = zf.getinfo("README.txt")
            data_offset = info.header_offset + 30 + len(info.filename.encode()) + len(info.extra)
        raw[data_offset] ^= 0x01
        source.write_bytes(raw)
        out = self.root / "reports"
        stderr = io.StringIO()
        with patch("sys.argv", ["tool", str(source), "--out", str(out)]):
            with self.assertRaisesRegex(RuntimeError, "ZIP CRC test failed"):
                main()
        self.assertFalse(out.exists())

    def test_invalid_source_does_not_create_output(self):
        source = self.root / "not-an-archive.txt"
        source.write_text("not zip")
        out = self.root / "reports"
        with patch("sys.argv", ["tool", str(source), "--out", str(out)]):
            with self.assertRaises(SystemExit):
                main()
        self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
