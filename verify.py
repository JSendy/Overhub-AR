"""Offline verification of an approved, source-only snapshot. No third-party imports."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
EXPECTED = {"AfxHookSource2/" + name for name in (
    "CMakeLists.txt", "CampathDrawer.cpp", "MirvAr.cpp", "MirvAr.h", "RenderSystemDX11Hooks.cpp"
)}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def verify():
    manifest = json.loads((ROOT / "source-evidence.json").read_bytes())
    hashes = json.loads((ROOT / "checksums.json").read_bytes())
    require(manifest["repository"] == "EASEND/advancedfx", "Wrong source")
    require(manifest["commit"] == "cf8dbafe237dd6806c160a940a6d90646567d5cb", "Wrong revision")
    require(set(manifest["source_candidate_git_blobs"]) == EXPECTED, "Unexpected source list")
    sources = {"upstream/" + p: sha for p, sha in manifest["source_candidate_git_blobs"].items()}
    sources["LICENSE"] = manifest["preserve_notice"]
    require(set(hashes) == set(sources) | {"source-evidence.json"}, "Wrong manifest")
    allowed = set(hashes) | {".gitattributes", ".gitignore", "verify.py", "README.md", "checksums.json",
                             ".github/workflows/source-review.yml", "provenance-UA.md"}
    for entry in ROOT.rglob("*"):
        rel = entry.relative_to(ROOT)
        if rel.parts[0] == ".git":
            continue
        require(not entry.is_symlink(), "Symlinks are excluded")
        if not entry.is_dir():
            require(rel.as_posix() in allowed, "Unexpected file " + rel.as_posix())
    for name, digest in hashes.items():
        data = (ROOT / name).read_bytes()
        require(hashlib.sha256(data).hexdigest() == digest, "Changed file " + name)
        if name in sources:
            blob_id = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            require(blob_id == sources[name], "Git ID mismatch " + name)
    print("OK - five original source files, MIT notice and pinned source evidence verified")


if __name__ == "__main__":
    verify()
