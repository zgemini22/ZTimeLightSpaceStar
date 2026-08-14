#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Record a released APK in data/app.json so the download page can publish it.

    python3 tools/update_apk.py downloads/three-column-notebook-1.0.apk

Computes the file's exact size and SHA-256, reads the version out of the APK's
manifest where it can, and flips `available` to true. Then run `build.py`.
"""

import argparse
import hashlib
import json
import re
import zipfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP_JSON = ROOT / "data" / "app.json"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def version_from_apk(path: Path):
    """Best-effort read of versionName/versionCode from the binary manifest.

    AndroidManifest.xml inside an APK is binary XML, not text. Rather than
    implement an AXML parser, pull the UTF-16 string pool — versionName lands
    there as a literal — and let the caller override with --version if the
    guess is wrong.
    """
    try:
        with zipfile.ZipFile(path) as z:
            blob = z.read("AndroidManifest.xml")
    except (KeyError, zipfile.BadZipFile):
        return None
    text = blob.decode("utf-16-le", errors="ignore")
    versions = re.findall(r"(?<![\w.])\d+\.\d+(?:\.\d+)?(?![\w.])", text)
    return versions[0] if versions else None


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("apk", help="path to the signed release APK")
    ap.add_argument("--version", help="override the version name (e.g. 1.1)")
    ap.add_argument("--version-code", type=int, help="override the version code")
    ap.add_argument("--released", help="release date (default: today)")
    args = ap.parse_args()

    apk = Path(args.apk).resolve()
    if not apk.exists():
        raise SystemExit(f"{apk}: not found")
    if apk.suffix.lower() != ".apk":
        raise SystemExit(f"{apk.name}: not an .apk")

    downloads = ROOT / "downloads"
    if apk.parent != downloads:
        downloads.mkdir(parents=True, exist_ok=True)
        target = downloads / apk.name
        target.write_bytes(apk.read_bytes())
        print(f"copied into {target.relative_to(ROOT)}")
        apk = target

    app = json.loads(APP_JSON.read_text(encoding="utf-8"))
    digest = sha256(apk)
    size = apk.stat().st_size

    app["filename"] = apk.name
    app["url"] = f"/downloads/{apk.name}"
    app["sizeBytes"] = size
    app["sha256"] = digest
    app["released"] = args.released or date.today().isoformat()
    app["available"] = True
    if args.version:
        app["version"] = args.version
    else:
        guessed = version_from_apk(apk)
        if guessed and guessed != app.get("version"):
            print(f"note: manifest suggests version {guessed}, "
                  f"app.json says {app.get('version')} "
                  f"— pass --version to change it")
    if args.version_code:
        app["versionCode"] = args.version_code

    APP_JSON.write_text(json.dumps(app, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")

    print(f"file    {apk.name}")
    print(f"size    {size:,} bytes ({size / (1024 * 1024):.1f} MB)")
    print(f"sha256  {digest}")
    print(f"version {app['version']} (versionCode {app['versionCode']})")
    print("\nnow run: python3 build.py")


if __name__ == "__main__":
    main()
