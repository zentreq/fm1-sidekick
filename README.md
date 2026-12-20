# OTA package checks

Check the layout and digest of a two-file OTA ZIP locally with Python 3.10 or later.

```sh
python3 check_ota.py path/to/package.zip
python3 -m unittest -v
```

CI uses synthetic bytes only. No source credentials, uploads, device access or releases are needed. A matching checksum establishes internal consistency. It cannot establish authenticity, device compatibility or installation safety.
