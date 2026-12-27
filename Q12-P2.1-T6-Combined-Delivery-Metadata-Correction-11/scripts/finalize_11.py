# -*- coding: utf-8 -*-
"""Task 11 finalization: refresh 02 CSV with task-11 row, then write 08-MANIFEST.json
and 09-SHA256SUMS.txt with explicit, non-overlapping counting conventions.

Order matters: MANIFEST is written first, then SHA256SUMS (which includes MANIFEST's hash,
but excludes its own hash).
"""
import csv
import datetime
import hashlib
import json
import os

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = "08-MANIFEST.json"
SUMS = "09-SHA256SUMS.txt"
TASK = "Q12-P2.1-T6-COMBINED-DELIVERY-METADATA-CORRECTION-11"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def actual_files():
    out = []
    for r, ds, fs in os.walk(PKG):
        ds[:] = sorted(d for d in ds if d != "__pycache__")
        for fn in sorted(fs):
            rel = os.path.relpath(os.path.join(r, fn), PKG).replace("\\", "/")
            out.append(rel)
    return sorted(out)


def main():
    files = actual_files()
    body = [f for f in files if f not in (MAN, SUMS)]

    # Refresh 02-FILE-COUNT-RECONCILIATION.csv with the task-11 row (idempotent)
    c02 = os.path.join(PKG, "02-FILE-COUNT-RECONCILIATION.csv")
    with open(c02, encoding="utf-8-sig", newline="") as f:
        rd = csv.DictReader(f)
        cols = list(rd.fieldnames)
        rows = [r for r in rd if r.get("package") != "11"]
    rows.append({
        "package": "11",
        "manifest_file": MAN,
        "file_count_field_original": len(body),
        "body_file_count": len(body),
        "manifest_file_count": 1,
        "sha_list_file_count": 1,
        "total_file_count": len(body) + 2,
        "sha_list_entry_count_field_name": "sha_list_entry_count",
        "sha_list_entry_count_field_original": len(body) + 1,
        "sha_list_entry_count_actual": len(body) + 1,
        "sha_list_entry_count_corrected": len(body) + 1,
        "count_convention_ok": "True",
        "note": "OK: task11 errata package counts consistent (body + manifest + sha list)",
    })
    with open(c02, "w", encoding="utf-8-sig", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=cols, lineterminator="\r\n")
        wr.writeheader()
        for r in rows:
            wr.writerow({c: r.get(c, "") for c in cols})

    # Recompute after 02 refresh
    files = actual_files()
    body = [f for f in files if f not in (MAN, SUMS)]
    body_bytes = sum(os.path.getsize(os.path.join(PKG, f.replace("/", os.sep))) for f in body)
    man_bytes_est = None

    manifest = {
        "schema": "q12-t6-combined-delivery-metadata-correction-manifest/v1",
        "task": TASK,
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "input_baseline": "Q12-P2.1-T6-Combined-Delivery-Consistency-And-Review-Readiness-10",
        "count_convention": (
            "total_file_count = body_file_count + manifest_file_count(1) + sha_list_file_count(1); "
            "files array lists body files only (excludes 08-MANIFEST.json and 09-SHA256SUMS.txt); "
            "sha_list_entry_count = body_file_count + 1 (all files except 09-SHA256SUMS.txt itself)"
        ),
        "byte_count_convention": (
            "total_bytes = body_bytes + manifest_bytes + sha_list_bytes; "
            "body_bytes covers files array only; manifest_bytes covers 08-MANIFEST.json; "
            "sha_list_bytes covers 09-SHA256SUMS.txt"
        ),
        "file_count": len(body),
        "body_file_count": len(body),
        "manifest_file_count": 1,
        "sha_list_file_count": 1,
        "total_file_count": len(body) + 2,
        "sha_list_entry_count": len(body) + 1,
        "body_bytes": body_bytes,
        "gate_conclusion": {
            "G-P2F-PROOF": "NOT PASS",
            "G2_authorized": False,
            "impact_of_this_task": "NONE: metadata correction and publication closure only; no new mathematical proof evidence",
        },
        "task10_original": {
            "body_file_count": 18,
            "manifest_file_count": 1,
            "sha_list_file_count": 1,
            "total_file_count": 20,
            "sha_list_entry_count_original": 18,
            "sha_list_entry_count_corrected": 19,
            "body_bytes": 328222,
            "manifest_bytes": 3861,
            "sha_list_bytes": 1793,
            "total_bytes": 333876,
            "manifest_sha256": sha(os.path.join(os.path.dirname(PKG),
                                                "Q12-P2.1-T6-Combined-Delivery-Consistency-And-Review-Readiness-10",
                                                "11-MANIFEST.json")),
            "sha_list_sha256": sha(os.path.join(os.path.dirname(PKG),
                                                "Q12-P2.1-T6-Combined-Delivery-Consistency-And-Review-Readiness-10",
                                                "12-SHA256SUMS.txt")),
        },
        "files": body,
    }
    pman = os.path.join(PKG, MAN)
    with open(pman, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    man_bytes = os.path.getsize(pman)
    manifest["manifest_bytes"] = man_bytes
    sha_list_bytes_est = sum(len("%s  %s\n" % (sha(os.path.join(PKG, f.replace("/", os.sep))), f))
                             for f in body + [MAN])
    manifest["sha_list_bytes"] = sha_list_bytes_est
    manifest["total_bytes"] = body_bytes + man_bytes + sha_list_bytes_est
    with open(pman, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    man_bytes = os.path.getsize(pman)
    manifest["manifest_bytes"] = man_bytes
    manifest["total_bytes"] = body_bytes + man_bytes + sha_list_bytes_est
    with open(pman, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")

    lines = []
    for f in body + [MAN]:
        p = os.path.join(PKG, f.replace("/", os.sep))
        lines.append("%s  %s\n" % (sha(p), f))
    psum = os.path.join(PKG, SUMS)
    with open(psum, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(lines)
    sha_list_bytes = os.path.getsize(psum)
    total_bytes = body_bytes + man_bytes + sha_list_bytes
    if manifest["sha_list_bytes"] != sha_list_bytes or manifest["total_bytes"] != total_bytes:
        manifest["sha_list_bytes"] = sha_list_bytes
        manifest["total_bytes"] = total_bytes
        with open(pman, "w", encoding="utf-8", newline="\n") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)
            f.write("\n")
        # MANIFEST changed -> refresh its hash in SHA256SUMS (still excluding SUM itself)
        lines[-1] = "%s  %s\n" % (sha(pman), MAN)
        with open(psum, "w", encoding="utf-8", newline="\n") as f:
            f.writelines(lines)
        sha_list_bytes = os.path.getsize(psum)
        manifest["sha_list_bytes"] = sha_list_bytes
        manifest["total_bytes"] = body_bytes + os.path.getsize(pman) + sha_list_bytes
    print(json.dumps({
        "body_file_count": len(body), "total_file_count": len(body) + 2,
        "sha_list_entry_count": len(lines),
        "body_bytes": body_bytes, "manifest_bytes": os.path.getsize(pman),
        "sha_list_bytes": os.path.getsize(psum),
        "total_bytes": body_bytes + os.path.getsize(pman) + os.path.getsize(psum),
        "manifest_sha256": sha(pman), "sha_list_sha256": sha(psum),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
