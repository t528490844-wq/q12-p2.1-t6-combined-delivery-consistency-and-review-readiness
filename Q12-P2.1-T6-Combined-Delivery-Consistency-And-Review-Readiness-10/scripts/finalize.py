# -*- coding: utf-8 -*-
"""Write 11-MANIFEST.json and 12-SHA256SUMS.txt for task 10."""
import datetime
import hashlib
import json
import os

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TASK = "Q12-P2.1-T6-COMBINED-DELIVERY-CONSISTENCY-AND-REVIEW-READINESS-10"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def all_files():
    out = []
    for r, ds, fs in os.walk(PKG):
        ds[:] = sorted(d for d in ds if d != "__pycache__")
        for fn in sorted(fs):
            fp = os.path.join(r, fn)
            out.append((os.path.relpath(fp, PKG).replace("\\", "/"), fp))
    return sorted(out)


def main():
    files = all_files()
    man_files, total_bytes = [], 0
    for rel, fp in files:
        if rel in ("11-MANIFEST.json", "12-SHA256SUMS.txt"):
            continue
        b = os.path.getsize(fp)
        total_bytes += b
        man_files.append({"path": rel, "bytes": b, "sha256": sha(fp)})
    res_path = os.path.join(PKG, "logs", "self-check-results.json")
    res = json.load(open(res_path, encoding="utf-8")) if os.path.isfile(res_path) else {}
    man = {
        "schema": "q12-t6-combined-delivery-review-manifest/v1",
        "task": TASK,
        "inputs": [
            "Q12-P2.1-T6-Audit-Findings-Correction-And-Evidence-Closure-08",
            "Q12-P2.1-T6-Run-Ledger-Semantic-Correction-And-Validation-09",
        ],
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "file_count": len(man_files),
        "total_bytes": total_bytes,
        "sha_list_entry_count": sum(1 for rel, _ in files if rel != "12-SHA256SUMS.txt"),
        "count_convention": "actual = body(MANIFEST file_count) + 1(11-MANIFEST.json) + 1(12-SHA256SUMS.txt); "
                            "SHA256SUMS lists all files except itself; MANIFEST lists all files except itself and SHA256SUMS",
        "gate_conclusion": {
            "G-P2F-PROOF": "NOT PASS",
            "G2_authorized": False,
            "impact_of_this_task": "NONE: delivery self-audit and review preparation only; no new mathematical proof",
        },
        "self_check": {"passed": res.get("passed"), "total": res.get("check_count"),
                       "failed": res.get("failed", []), "all_ok": res.get("all_ok")},
        "files": man_files,
    }
    with open(os.path.join(PKG, "11-MANIFEST.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(man, f, ensure_ascii=False, indent=2)
    sums = ["%s  %s" % (sha(fp), rel) for rel, fp in all_files() if rel != "12-SHA256SUMS.txt"]
    with open(os.path.join(PKG, "12-SHA256SUMS.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(sums) + "\n")
    print(json.dumps({"manifest_files": len(man_files), "sums_entries": len(sums),
                      "total_bytes": total_bytes}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
