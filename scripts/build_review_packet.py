#!/usr/bin/env python3
"""Build a reviewer bundle from a pinned Git snapshot; no scientific experiments."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import stat
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "research/R16W-S5-review-packet.json"


def safe_name(name):
    p = PurePosixPath(name)
    if not name or p.is_absolute() or ".." in p.parts or "\\" in name or "\n" in name:
        raise ValueError(f"unsafe archive path: {name!r}")
    return p


def extract_source(archive, target):
    with zipfile.ZipFile(archive) as z:
        seen = set()
        for info in z.infolist():
            p = safe_name(info.filename)
            if p in seen or stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError("duplicate or symbolic link in source archive")
            seen.add(p)
        z.extractall(target)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify_packet(path):
    with zipfile.ZipFile(path) as z:
        files = [i.filename for i in z.infolist() if not i.is_dir()]
        for info in z.infolist():
            safe_name(info.filename)
            if stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError("symbolic link in packet")
        if len(set(files)) != len(files):
            raise ValueError("duplicate packet member")
        expected = {}
        for line in z.read("SHA256SUMS").decode("utf-8").splitlines():
            sha, name = line.split("  ", 1)
            safe_name(name)
            if name in expected:
                raise ValueError("duplicate checksum")
            expected[name] = sha
        if set(expected) != set(files) - {"SHA256SUMS"}:
            raise ValueError("checksum coverage mismatch")
        for name, sha in expected.items():
            if digest(z.read(name)) != sha:
                raise ValueError(f"checksum mismatch: {name}")
        required = {"REVIEW-GUIDE.md", "REVIEW-RESPONSE.md", "PACKET-METADATA.json",
                    "BUILD-INFO.json", "source/book/index.md",
                    "reading/Foundations-of-Possibility-Dynamics.html",
                    "reading/Foundations-of-Possibility-Dynamics.epub"}
        if not required <= set(files):
            raise ValueError("missing mandatory packet files")
        if any(z.getinfo(n).file_size == 0 for n in required):
            raise ValueError("empty mandatory packet file")
        return len(expected)


def build(output):
    meta = json.loads(META.read_text(encoding="utf-8"))
    commit = meta["reviewed_commit"]
    resolved = subprocess.check_output(
        ["git", "rev-parse", "--verify", commit + "^{commit}"],
        cwd=ROOT, text=True).strip()
    if resolved != commit:
        raise ValueError("source pin mismatch")
    version = subprocess.check_output(["pandoc", "--version"], text=True).splitlines()[0]
    if version != "pandoc " + meta["pandoc_version"]:
        raise ValueError("Pandoc version mismatch: " + version)
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="s5-review-") as work:
        work = Path(work)
        bundle = work / "bundle"
        source = bundle / "source"
        source.mkdir(parents=True)
        archive = work / "source.zip"
        subprocess.run(["git", "archive", "--format=zip", "-o", str(archive), commit],
                       cwd=ROOT, check=True)
        extract_source(archive, source)
        s4 = json.loads((source / "research/R16V-S4-book-revision.json").read_text())
        if s4["H1"] != meta["H1"] or s4["version"] != meta["reviewed_version"]:
            raise ValueError("snapshot scientific status mismatch")
        if (source / "dist").exists():
            raise ValueError("unexpected tracked dist directory")
        subprocess.run(["bash", "scripts/build_book.sh"], cwd=source, check=True)
        reading = bundle / "reading"
        reading.mkdir()
        for suffix in ("html", "epub"):
            name = "Foundations-of-Possibility-Dynamics." + suffix
            shutil.move(source / "dist" / name, reading / name)
        (source / "dist").rmdir()
        shutil.copyfile(ROOT / "research/R16W-S5-review-guide.md", bundle / "REVIEW-GUIDE.md")
        shutil.copyfile(source / "research/R16U-S3-review-response-template.md",
                        bundle / "REVIEW-RESPONSE.md")
        shutil.copyfile(META, bundle / "PACKET-METADATA.json")
        info = {"reviewed_commit": commit, "pandoc": version,
                "scientific_experiments_executed": 0,
                "source_files": sum(p.is_file() for p in source.rglob("*")),
                "classification": "UNREVIEWED_EDITORIAL_DRAFT"}
        (bundle / "BUILD-INFO.json").write_text(json.dumps(info, indent=2) + "\n")
        paths = sorted(p for p in bundle.rglob("*") if p.is_file())
        sums = "".join(f"{digest(p.read_bytes())}  {p.relative_to(bundle).as_posix()}\n"
                       for p in paths)
        (bundle / "SHA256SUMS").write_text(sums, encoding="utf-8")
        tmp_zip = work / "review.zip"
        with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED) as z:
            for p in sorted(bundle.rglob("*")):
                if p.is_file():
                    z.write(p, p.relative_to(bundle).as_posix())
        count = verify_packet(tmp_zip)
        shutil.copyfile(tmp_zip, output)
    print(json.dumps({"packet": str(output), "files_verified": count,
                      "sha256": digest(output.read_bytes()), **info}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/review-packet-v0.3.zip")
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        print(f"Verified {verify_packet(args.verify)} checksummed files")
    else:
        build(args.output)
