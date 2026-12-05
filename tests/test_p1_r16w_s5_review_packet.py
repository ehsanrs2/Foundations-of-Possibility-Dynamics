"""Package integrity checks, not scientific validation."""
from pathlib import Path
import tempfile
import unittest
import zipfile

from scripts.build_review_packet import digest, safe_name, verify_packet


class ReviewPacketTests(unittest.TestCase):
    def make_packet(self, path, *, tamper=False, extra=False, omit=False):
        files = {name: b"fixture" for name in (
            "REVIEW-GUIDE.md", "REVIEW-RESPONSE.md", "PACKET-METADATA.json",
            "BUILD-INFO.json", "source/book/index.md",
            "reading/Foundations-of-Possibility-Dynamics.html",
            "reading/Foundations-of-Possibility-Dynamics.epub")}
        if omit:
            del files["REVIEW-RESPONSE.md"]
        sums = "".join(f"{digest(data)}  {name}\n" for name, data in files.items())
        if tamper:
            files["REVIEW-GUIDE.md"] = b"changed"
        if extra:
            files["unlisted.txt"] = b"unexpected"
        with zipfile.ZipFile(path, "w") as z:
            for name, data in files.items():
                z.writestr(name, data)
            z.writestr("SHA256SUMS", sums)

    def test_valid_packet_checks_all_members(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "packet.zip"
            self.make_packet(path)
            self.assertEqual(verify_packet(path), 7)

    def test_modified_unlisted_or_missing_member_rejected(self):
        for flag in ("tamper", "extra", "omit"):
            with self.subTest(flag=flag), tempfile.TemporaryDirectory() as d:
                path = Path(d) / "packet.zip"
                self.make_packet(path, **{flag: True})
                with self.assertRaises(ValueError):
                    verify_packet(path)

    def test_archive_path_traversal_rejected(self):
        for name in ("../escape", "/absolute", "a/../../b", "a\\b", "a\nb"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                safe_name(name)


if __name__ == "__main__":
    unittest.main()
