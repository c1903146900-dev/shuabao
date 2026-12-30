#!/usr/bin/env python3
"""Rebuild the original Longday Chronicles game source from its backup chain.
Run in a fresh destination; only source/art/audio/test assets are restored.
Requires Python 3.9+ and git; optionally Node.js for --build.
"""
from pathlib import Path
import argparse, gzip, hashlib, io, json, re, shutil, subprocess, tarfile

BACKUP = Path(__file__).resolve().parent
STAGES = [
    *range(384, 429), 442, 444, *range(445, 451), 452, 454,
    *range(457, 473), 474, 476, 478, 479, 480, 481, 483, 484, 485, 486,
    487, *range(489, 499), 504, 506, 507, 508, *range(509, 529),
    *range(530, 544), 545, 546, 547, 549, 551, 558, 561, *range(562, 623),
]
TARGETS = [381, *STAGES]
def sha256(data):
    return hashlib.sha256(data).hexdigest()
def read_verified(path, manifest):
    rel = path.relative_to(BACKUP).as_posix()
    data = path.read_bytes()
    if rel not in manifest or sha256(data) != manifest[rel]:
        raise RuntimeError(f"Missing or mismatched SHA256 for {rel}")
    return data
def archive(data, destination):
    """Reject links, absolute paths and traversal before extracting."""
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for member in tf.getmembers():
            target = (destination / member.name).resolve()
            if destination.resolve() not in [target, *target.parents]:
                raise RuntimeError("Unsafe archive member " + member.name)
            if not (member.isfile() or member.isdir()):
                raise RuntimeError("Unexpected archive member " + member.name)
        tf.extractall(destination)
def apply_patch(root, data):
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    for cmd in (["git", "apply", "--check", "-"], ["git", "apply", "-"]):
        subprocess.run(cmd, cwd=root, input=data, check=True)
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=int, choices=TARGETS, default=622)
    parser.add_argument("--output", type=Path, required=True,
                        help="New directory that will contain changzhouji/")
    parser.add_argument("--build", action="store_true",
                        help="After restoration, run node build.mjs")
    args = parser.parse_args()
    destination = args.output.resolve()
    if destination.exists():
        if not destination.is_dir() or any(destination.iterdir()):
            parser.error("--output must be a new or empty directory; will not overwrite")
    else:
        destination.mkdir(parents=True)
    manifest = json.loads((BACKUP / "restore-manifest.json").read_text(encoding="utf-8"))
    read = lambda p: read_verified(p, manifest)
    base = BACKUP / "C381"
    archive(read(base / "source-recovery.tgz"), destination)
    archive(b"".join(read(p) for p in sorted(base.glob("audio.tgz.part-*"))), destination)
    root = destination / "changzhouji"
    for n in (n for n in STAGES if n <= args.target):
        stages = [p for p in BACKUP.iterdir() if p.is_dir() and re.match(rf"^C{n}(?:-|$)", p.name)]
        if len(stages) != 1:
            raise RuntimeError(f"Expected one checkpoint for C{n}: {stages}")
        stage = stages[0]
        print("Applying", stage.name, flush=True)
        members = sorted(stage.glob("from-*patch*"))
        if not members:
            raise RuntimeError("Missing patch " + stage.name)
        apply_patch(root, b"".join(read(p) for p in members))
        for supplement in sorted(stage.glob("*patch.gz")):
            if not supplement.name.startswith("from-"):
                apply_patch(root, read(supplement))
        if n == 504:
            archive(read(stage / "assets.tar.gz"), root / "src")
        elif n in (506, 508):
            archive(b"".join(read(p) for p in sorted(stage.glob("asset-*"))), root / "src")
        elif n == 534:
            path = root / "src" / "ui-assets" / "wayfarer" / "inn-board-v2.webp"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(read(stage / path.name))
        elif n >= 535:
            for data in sorted(stage.glob("*.tar.gz")):
                archive(read(data), root)
            # Larger generated-art archives are stored in ordered verified
            # pieces to keep repository transfer operations bounded.
            groups = {}
            for p in stage.glob("*.tar.gz.part-*"):
                name, part = p.name.rsplit(".part-", 1)
                groups.setdefault(name, []).append((int(part), p))
            for name, parts in sorted(groups.items()):
                parts.sort()
                if [i for i, _ in parts] != list(range(len(parts))):
                    raise RuntimeError("Incomplete archive split " + name)
                archive(b"".join(read(p) for _, p in parts), root)
    if args.build:
        subprocess.run(["node", "build.mjs"], cwd=root, check=True)
        if args.target >= 563 and (root / "lab" / "bake-region-scene.mjs").is_file():
            subprocess.run(["node", "lab/bake-region-scene.mjs"], cwd=root, check=True)
    print(f"Recovered C{args.target} at {root}")
if __name__ == "__main__":
    main()
