# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Refresh this mirror of Scott Alexander's Autograntor files.

The mirror has two sources:

- The four files linked in "Towards the Autograntor" (1 November 2026). They
  are downloaded again into upstream/.
- The bundle Scott sent for this repository. It is not hosted anywhere, so
  upstream/ holds the zip as received. It is unpacked, unchanged, into bundle/.

Run it from anywhere:

    uv run scripts/update-upstream.py

Then review `git status` and `git diff`: any change is a change Scott made.

When Scott sends a newer bundle, put its zip in upstream/, delete the old one,
set BUNDLE below to the new name and run this script again.
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = ROOT / "upstream"
BUNDLE_DIR = ROOT / "bundle"

POST_URL = "https://www.lesswrong.com/posts/Sfkv6JF2ozmAkggKu/towards-the-autograntor"
# The files linked in the post (the release of 1 November 2026).
SOURCES = [
    "https://slatestarcodex.com/Stuff/autograntor_skill.zip",
    "https://slatestarcodex.com/Stuff/autograntor_milestones.xlsx",
    "https://slatestarcodex.com/Stuff/autograntor_percy.docx",
    "https://slatestarcodex.com/Stuff/autograntor_commonlaw.docx",
]
# The current bundle, kept in upstream/ exactly as Scott sent it.
BUNDLE = "autograntor_bundle_2026-12-11.zip"


def download() -> None:
    UPSTREAM.mkdir(exist_ok=True)
    for url in SOURCES:
        target = UPSTREAM / url.rsplit("/", 1)[1]
        request = urllib.request.Request(url, headers={"User-Agent": "autograntor-mirror"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read()
        target.write_bytes(data)
        print(f"fetched {target.relative_to(ROOT)} ({len(data):,} bytes)")


def write_sums() -> None:
    names = [url.rsplit("/", 1)[1] for url in SOURCES] + [BUNDLE]
    lines = []
    for name in names:
        digest = hashlib.sha256((UPSTREAM / name).read_bytes()).hexdigest()
        lines.append(f"{digest}  {name}\n")
    (UPSTREAM / "SHA256SUMS").write_text("".join(lines))


def unpack_bundle() -> None:
    """Make the tracked contents of bundle/ equal to the contents of the zip.

    The zip holds a single top-level folder, which is dropped. Files that git
    tracks under bundle/ but that the zip no longer holds are deleted, so that
    a file Scott removes does not linger here. Untracked files (the records a
    run of the skill leaves behind) are left alone.
    """
    unpacked: set[str] = set()
    with zipfile.ZipFile(UPSTREAM / BUNDLE) as archive:
        members = [info for info in archive.infolist() if not info.is_dir()]
        for info in members:
            parts = PurePosixPath(info.filename).parts
            if len(parts) < 2 or parts[0] in ("/", "..") or ".." in parts:
                sys.exit(f"{BUNDLE}: unexpected path {info.filename!r}")
        tops = {PurePosixPath(info.filename).parts[0] for info in members}
        if len(tops) != 1:
            sys.exit(f"{BUNDLE}: expected one top-level folder, found {sorted(tops)}")
        for info in members:
            relative = PurePosixPath(*PurePosixPath(info.filename).parts[1:])
            target = BUNDLE_DIR / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(info))
            unpacked.add(f"bundle/{relative}")
    if not list(BUNDLE_DIR.glob("skills/*/SKILL.md")):
        sys.exit(f"{BUNDLE}: no skills/<name>/SKILL.md, so the plugin would have no skill")
    print(f"unpacked {len(unpacked)} files into bundle/")

    tracked = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "-z", "--", "bundle"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.split("\0")
    for name in sorted(set(filter(None, tracked)) - unpacked):
        (ROOT / name).unlink(missing_ok=True)
        print(f"removed {name} (no longer in the bundle)")


def main() -> None:
    download()
    write_sums()
    unpack_bundle()
    print(f"\nSource post: {POST_URL}\nReview the result with `git status` and `git diff`.")


if __name__ == "__main__":
    main()
