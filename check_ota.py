"""Check an OTA envelope without extracting, loading or publishing any files."""
import hashlib
from pathlib import Path
import sys
import zipfile


def check(path):
    with zipfile.ZipFile(path) as archive:
        if archive.namelist() != ["firmware.bin", "firmware.bin.sha256"]:
            raise ValueError("Expected the image and its checksum, in order")
        image, checksum = archive.infolist()
        if image.file_size == 0 or checksum.file_size > 128:
            raise ValueError("Invalid image or checksum length")
        with archive.open(image) as stream:
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(65536), b""):
                digest.update(chunk)
        expected = digest.hexdigest().encode("ascii") + b"  firmware.bin\n"
        if archive.read(checksum) != expected:
            raise ValueError("Firmware checksum mismatch")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check_ota.py PACKAGE.zip")
    try:
        check(Path(sys.argv[1]))
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
    print("Archive layout and checksum match.")
