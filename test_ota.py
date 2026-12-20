import hashlib
from io import BytesIO
import unittest
from zipfile import ZipFile

from check_ota import check


def fixture(data=b"synthetic", extra=False):
    result = BytesIO()
    with ZipFile(result, "w") as archive:
        archive.writestr("firmware.bin", data)
        digest = hashlib.sha256(b"synthetic").hexdigest()
        archive.writestr("firmware.bin.sha256", digest + "  firmware.bin\n")
        if extra:
            archive.writestr("extra", b"unwanted")
    return result


class ArchiveTests(unittest.TestCase):
    def test_valid(self):
        check(fixture())

    def test_wrong_bytes(self):
        with self.assertRaises(ValueError):
            check(fixture(b"changed"))

    def test_extra_entry(self):
        with self.assertRaises(ValueError):
            check(fixture(extra=True))

    def test_empty_image(self):
        with self.assertRaises(ValueError):
            check(fixture(b""))
