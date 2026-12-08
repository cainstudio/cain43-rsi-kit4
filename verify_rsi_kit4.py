#!/usr/bin/env python3
"""RSI-KIT-4: clean-room re-verification of the strongest bounded-RSI records.

Covers KSR-20 (diagnosis-guided improver), KSR-92 (reusable class structure) and
KSR-113..116K (regime learner, planner, knowledge correction, and the negatives).
For each bundle: the seal must be ALLOWED, the bound root must match, and the
bundle's own verifier must exit 0 from a fresh temporary copy under `python3 -I`.

Standard library plus `cryptography` (only to check the kit manifest signature).
This is record-level verification by the same team: level 1 of the ladder in
README.md, not an independent reproduction.

  python3 verify_rsi_kit4.py <kit dir>
"""
from __future__ import annotations
import hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path

SKIP = ("MANIFEST.json", "MERKLE_ROOT.txt", "VERIFICATION_RESULTS.json", "TAMPER_RESULTS.json")

def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def merkle(fs):
    l = sorted(sha(p.read_bytes()) for p in fs)
    while len(l) > 1:
        if len(l) % 2: l.append(l[-1])
        l = [sha((l[i] + l[i + 1]).encode()) for i in range(0, len(l), 2)]
    return l[0] if l else sha(b"")

def bound_root(d: Path, seal_root: str):
    if seal_root.startswith("manifest-sha256:"):
        return "manifest-sha256:" + sha((d / "MANIFEST.json").read_bytes())
    p = d / "MERKLE_ROOT.txt"
    return p.read_text().strip() if p.exists() else None

def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    man = json.loads((root / "MANIFEST.json").read_text())
    seals = json.loads((root / "SEALS.json").read_text())["records"]
    checks, fail = [], []
    def check(n, ok, d=""):
        checks.append({"check": n, "ok": bool(ok), "detail": str(d)[:200]})
        if not ok: fail.append(n)
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        body = {k: v for k, v in man.items() if k != "signature"}
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(man["pubkey_ed25519"])).verify(bytes.fromhex(man["signature"]), canon(body))
        check("kit manifest signature", True)
    except Exception as e:
        check("kit manifest signature", False, e)
    files = sorted(p for p in root.rglob("*") if p.is_file() and not (p.parent == root and p.name in SKIP)
                   and p.relative_to(root).parts[0] not in (".git", ".github"))
    check("kit file set", set(man["files"]) == {str(p.relative_to(root)) for p in files})
    check("kit file hashes", all(man["files"].get(str(p.relative_to(root))) == sha(p.read_bytes()) for p in files))
    check("kit merkle", man["merkle_root"] == merkle(files))
    for rec in seals:
        d = root / "bundles" / rec["bundle"]
        check(f"{rec['id']} present", d.is_dir())
        check(f"{rec['id']} seal ALLOWED", rec["seal_verdict"] == "ALLOWED")
        got = bound_root(d, rec["seal_root"])
        check(f"{rec['id']} bound root matches seal", got == rec["seal_root"], [rec["seal_root"][:24], (got or "")[:24]])
        with tempfile.TemporaryDirectory() as td:
            dst = Path(td) / "b"; shutil.copytree(d, dst)
            p = subprocess.run([sys.executable, "-I", "-B", str(dst / rec["verifier"]), str(dst)], capture_output=True, text=True, cwd=td, timeout=3600)
            out = p.stdout + p.stderr
            bad = [l for l in out.splitlines() if l.startswith("FAIL")]
            check(f"{rec['id']} own verifier exit 0 from a clean copy", p.returncode == 0 and not bad, (out.strip().splitlines() or [""])[-1])
    res = {"schema": "cain42.rsi-kit4.verification.v1", "checks": len(checks), "passed": sum(c["ok"] for c in checks), "failed": fail, "detail": checks,
           "level": "1 internal verification (same team, record-level)"}
    print(json.dumps(res, indent=1))
    return 0 if not fail else 1

if __name__ == "__main__":
    raise SystemExit(main())
