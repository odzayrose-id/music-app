#!/usr/bin/env python3
"""Restore binary assets stored as base64 text under assets-base64/.

The GitHub integration used to publish this repository can only push
UTF-8 text files, so binary assets (icons, fonts, images) are stored
as .b64 files mirroring their real paths. Run this once after cloning:

    python3 scripts/restore_assets.py
"""
import base64
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets-base64")

count = 0
for dirpath, _dirs, names in os.walk(SRC):
    for name in names:
        if not name.endswith(".b64"):
            continue
        src = os.path.join(dirpath, name)
        rel = os.path.relpath(src, SRC)[: -len(".b64")]
        dst = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(src, "rb") as fh:
            data = base64.decodebytes(fh.read())
        with open(dst, "wb") as fh:
            fh.write(data)
        count += 1
print(f"restored {count} binary assets")
