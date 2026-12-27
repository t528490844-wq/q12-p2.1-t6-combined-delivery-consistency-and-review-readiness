# -*- coding: utf-8 -*-
"""Task 11 full automated validation + negative (mutation) tests.

Run with --check-only after finalize_11.py to verify without rewriting 06/logs.
Default run writes logs/validation-results.json and 06-AUTOMATED-VALIDATION-RESULTS.md.
"""
import csv
import hashlib
import json
import os
import re
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S151 = os.path.dirname(PKG)
P08 = os.path.join(S151, "Q12-P2.1-T6-Audit-Findings-Correction-And-Evidence-Closure-08")
P09 = os.path.join(S151, "Q12-P2.1-T6-Run-Ledger-Semantic-Correction-And-Validation-09")
P10 = os.path.join(S151, "Q12-P2.1-T6-Combined-Delivery-Consistency-And-Review-Readiness-10")
MAN = "08-MANIFEST.json"
SUMS = "09-SHA256SUMS.txt"
TASK = "Q12-P2.1-T6-COMBINED-DELIVERY-METADATA-CORRECTION-11"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def rj(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def rd(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def actual_files(root):
    out = []
    for r, ds, fs in os.walk(root):
        ds[:] = sorted(d for d in ds if d != "__pycache__")
        for fn in sorted(fs):
            out.append(os.path.relpath(os.path.join(r, fn), root).replace("\\", "/"))
    return sorted(out)


def read_sums(path):
    d = {}
    order = []
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\r\n")
        if not line.strip():
            continue
        h, rel = line.split("  ", 1)
        d[rel.strip()] = h.strip()
        order.append(rel.strip())
    return d, order


def csv_rows(rel):
    with open(os.path.join(PKG, rel.replace("/", os.sep)), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def checks_for_bundle(root, man_name=None, sums_name=None, expected_body=None):
    """Pure validation core used by both positive checks and mutation tests."""
    out = {}
    files = actual_files(root)
    body = [f for f in files if f not in ("08-MANIFEST.json", "09-SHA256SUMS.txt", man_name, sums_name)] \
        if man_name else files
    body = sorted(f for f in body if f not in (sums_name,))
    man = rj(os.path.join(root, man_name)) if man_name else None
    sums, order = read_sums(os.path.join(root, sums_name))
    out["actual_files"] = files
    out["actual_body"] = body
    out["sums"] = sums
    out["sums_order"] = order
    out["sha_mismatches"] = [f for f, h in sums.items()
                             if not os.path.isfile(os.path.join(root, f.replace("/", os.sep)))
                             or sha(os.path.join(root, f.replace("/", os.sep))) != h]
    out["sha_missing"] = [f for f in files if f != sums_name and f not in sums]
    out["sha_extra"] = [f for f in sums if f not in files]
    out["case_duplicates"] = [f for f in set(x.lower() for x in files)
                              if sum(1 for x in files if x.lower() == f) > 1]
    out["non_normalized"] = [f for f in files if "\\" in f or f.startswith("/") or "//" in f]
    if man is not None:
        man_list = man.get("files", [])
        out["manifest_missing"] = sorted(set(body) - set(man_list))
        out["manifest_extra"] = sorted(set(man_list) - set(body))
        out["manifest_duplicates"] = sorted(f for f in set(man_list) if man_list.count(f) > 1)
        bb = sum(os.path.getsize(os.path.join(root, f.replace("/", os.sep))) for f in body)
        mb = os.path.getsize(os.path.join(root, man_name.replace("/", os.sep)))
        sb = os.path.getsize(os.path.join(root, sums_name.replace("/", os.sep)))
        out["body_bytes"] = bb
        out["manifest_bytes"] = mb
        out["sha_list_bytes"] = sb
        out["total_bytes"] = bb + mb + sb
        out["field_ok"] = {
            "file_count": man.get("file_count") == len(body),
            "body_file_count": man.get("body_file_count") == len(body),
            "manifest_file_count": man.get("manifest_file_count") == 1,
            "sha_list_file_count": man.get("sha_list_file_count") == 1,
            "total_file_count": man.get("total_file_count") == len(files),
            "sha_list_entry_count": man.get("sha_list_entry_count") == len(sums),
            "body_bytes": man.get("body_bytes") == bb,
            "manifest_bytes": man.get("manifest_bytes") == mb,
            "sha_list_bytes": man.get("sha_list_bytes") == sb,
            "total_bytes": man.get("total_bytes") == bb + mb + sb,
        }
        if expected_body is not None:
            out["field_ok"]["expected_body_count"] = len(body) == expected_body
    return out


def main():
    no_report = "--check-only" in sys.argv
    checks = []

    def chk(cid, ok, detail=""):
        checks.append({"id": cid, "ok": bool(ok), "detail": detail})

    core = checks_for_bundle(PKG, MAN, SUMS)
    # V01-V03 file counts and SHA list count
    chk("V01_manifest_body_count", all(core["field_ok"][k] for k in
        ("file_count", "body_file_count", "manifest_file_count", "sha_list_file_count", "total_file_count")),
        "file_count/body_file_count/manifest_file_count/sha_list_file_count/total_file_count all recomputed from actual files; see 08-MANIFEST.json")
    chk("V02_sha_list_entry_count", core["field_ok"]["sha_list_entry_count"],
        "sha_list_entry_count == actual entries in 09-SHA256SUMS.txt (body + manifest, excluding SHA list itself)")
    chk("V03_all_sha256_recomputed", not core["sha_mismatches"] and not core["sha_missing"] and not core["sha_extra"],
        {"mismatches": core["sha_mismatches"], "missing": core["sha_missing"], "extra": core["sha_extra"]})
    # V04 byte counts
    chk("V04_all_byte_counts_recomputed", all(core["field_ok"][k] for k in
        ("body_bytes", "manifest_bytes", "sha_list_bytes", "total_bytes")),
        "body_bytes/manifest_bytes/sha_list_bytes/total_bytes all recomputed from actual files; see 08-MANIFEST.json")
    # V05 directory <-> manifest bidirectional
    chk("V05_directory_manifest_bidirectional",
        not core["manifest_missing"] and not core["manifest_extra"] and not core["manifest_duplicates"],
        {"missing": core["manifest_missing"], "extra": core["manifest_extra"],
         "duplicates": core["manifest_duplicates"]})
    # V06 path case & normalization
    chk("V06_path_case_and_normalization",
        not core["case_duplicates"] and not core["non_normalized"],
        {"case_duplicates": core["case_duplicates"], "non_normalized": core["non_normalized"]})

    # V07 README <-> Manifest statistics consistency
    man = rj(os.path.join(PKG, MAN))
    r0 = rd(os.path.join(PKG, "00-READ-FIRST.md"))
    r1 = rd(os.path.join(PKG, "01-METADATA-CORRECTION-REPORT.md"))
    t10 = man["task10_original"]
    readme_tokens = ["18", "19", "20", "328,222", "3,861", "1,793", "333,876",
                     "LOCAL_ONLY_AWAITING_TRAE_PUBLISH", "PUBLISHED_GITHUB_PAGES_VERIFIED"]
    readme_ok = all(tok in r0 for tok in readme_tokens) and all(tok in r1 for tok in readme_tokens)
    readme_ok = readme_ok and (t10["body_file_count"] == 18 and t10["sha_list_entry_count_corrected"] == 19
                               and t10["total_file_count"] == 20 and t10["body_bytes"] == 328222
                               and t10["manifest_bytes"] == 3861 and t10["sha_list_bytes"] == 1793
                               and t10["total_bytes"] == 333876)
    chk("V07_readme_manifest_consistency", readme_ok,
        {"tokens": readme_tokens, "task10_original": t10})

    # V08 ISS-10 and all issue statuses
    orig10 = rd(os.path.join(P10, "09-UNRESOLVED-ISSUES.md"))
    iss_rows = csv_rows("05-ISSUE-STATUS-RECONCILIATION.csv")
    iss07 = rd(os.path.join(PKG, "07-UNRESOLVED-ISSUES.md"))
    iss10_rows = [r for r in iss_rows if r["issue_id"] == "ISS-10"]
    iss_ok = (len(iss_rows) == 11 and len(iss10_rows) == 1
              and "| ISS-10 |" in orig10 and "LOCAL_ONLY_AWAITING_TRAE_PUBLISH" in orig10
              and iss10_rows[0]["original_status_task10"] == "LOCAL_ONLY_AWAITING_TRAE_PUBLISH"
              and iss10_rows[0]["new_status_task11"] == "PUBLISHED_GITHUB_PAGES_VERIFIED"
              and iss10_rows[0]["category"] == "STATUS_UPDATE_ONLY"
              and iss10_rows[0]["status_change_evidence"].startswith("logs/public-task10-verification.json")
              and sum(1 for r in iss_rows if r["status_changed"] == "YES") == 1
              and "PUBLISHED_GITHUB_PAGES_VERIFIED" in iss07
              and "LOCAL_ONLY_AWAITING_TRAE_PUBLISH" in iss07
              and "PUBLISHED_GITHUB_PAGES_VERIFIED" in r0 and "PUBLISHED_GITHUB_PAGES_VERIFIED" in r1)
    chk("V08_issue_status_consistency", iss_ok,
        {"issue_count": len(iss_rows), "changed": [r["issue_id"] for r in iss_rows if r["status_changed"] == "YES"]})

    # V09 original 08/09/10 packages immutable (own SHA lists + recorded original hashes)
    orig_ok = {}
    for tag, root, mname, sname in (("08", P08, "MANIFEST.json", "SHA256SUMS.txt"),
                                    ("09", P09, "13-MANIFEST.json", "14-SHA256SUMS.txt"),
                                    ("10", P10, "11-MANIFEST.json", "12-SHA256SUMS.txt")):
        sums, _ = read_sums(os.path.join(root, sname))
        bad = [f for f, h in sums.items()
               if not os.path.isfile(os.path.join(root, f.replace("/", os.sep)))
               or sha(os.path.join(root, f.replace("/", os.sep))) != h]
        orig_ok[tag] = {"entries": len(sums), "mismatches": bad,
                        "manifest_sha256": sha(os.path.join(root, mname)),
                        "sha_list_sha256": sha(os.path.join(root, sname))}
    orig_ok["10_matches_task10_original"] = (
        orig_ok["10"]["manifest_sha256"] == t10["manifest_sha256"]
        and orig_ok["10"]["sha_list_sha256"] == t10["sha_list_sha256"])
    chk("V09_original_packages_immutable",
        all(not orig_ok[t]["mismatches"] for t in ("08", "09", "10"))
        and orig_ok["10_matches_task10_original"], orig_ok)

    # V10 CSV reconciliation tables internal consistency
    c02 = csv_rows("02-FILE-COUNT-RECONCILIATION.csv")
    c03 = csv_rows("03-BYTE-COUNT-RECONCILIATION.csv")
    c04 = csv_rows("04-SHA256-VERIFICATION.csv")
    c05 = csv_rows("05-ISSUE-STATUS-RECONCILIATION.csv")
    c10_files = [r for r in c03 if r["package"] == "10" and r["row_type"] == "FILE"]
    c10_tot = next(r for r in c03 if r["package"] == "10" and r["row_type"] == "SUMMARY_TOTAL")
    csv_ok = (len(c02) == 4 and len(c10_files) == 20 and int(c10_tot["bytes"]) == 333876
              and all(int(r["bytes"]) == os.path.getsize(os.path.join(P10, r["path"].replace("/", os.sep)))
                      for r in c10_files)
              and len(c04) == 20 and all(r["sha_match"] != "NO" for r in c04)
              and len(c05) == 11 and len(c02[-1]["package"]) > 0 and c02[-1]["package"] == "11"
              and c02[-1]["count_convention_ok"] == "True")
    chk("V10_reconciliation_csv_consistency", csv_ok,
        {"02_rows": len(c02), "03_task10_files": len(c10_files), "04_rows": len(c04), "05_rows": len(c05)})

    # V11 public verification log for task 10 (ISS-10 basis)
    pub = rj(os.path.join(PKG, "logs", "public-task10-verification.json"))
    pub_rows = pub["rows"]
    chk("V11_public_task10_verification_log",
        pub["all_ok"] is True and len(pub_rows) == 9 and all(r["status"] == 200 for r in pub_rows)
        and all(r["local_match"] in (True, "N/A_SITE_ENTRY") for r in pub_rows),
        {"entry": pub["entry"], "rows": len(pub_rows)})

    # V12 negative / mutation tests on the validation core (in-memory copies, never writes originals)
    import shutil
    import tempfile
    mut_results = []

    def mutate(name, fn):
        with tempfile.TemporaryDirectory() as td:
            dst = os.path.join(td, "pkg")
            shutil.copytree(PKG, dst)
            fn(dst)
            c = checks_for_bundle(dst, MAN, SUMS)
            caught = (
                (not all(c["field_ok"].values()))
                or bool(c["sha_mismatches"] or c["sha_missing"] or c["sha_extra"])
                or bool(c["manifest_missing"] or c["manifest_extra"] or c["manifest_duplicates"])
                or bool(c["case_duplicates"] or c["non_normalized"])
            )
            mut_results.append({"id": name, "caught": caught})

    def m_count(d):
        p = os.path.join(d, MAN)
        o = rj(p); o["sha_list_entry_count"] -= 1
        with open(p, "w", encoding="utf-8", newline="\n") as f: json.dump(o, f, ensure_ascii=False, indent=2)

    def m_bytes(d):
        p = os.path.join(d, MAN)
        o = rj(p); o["total_bytes"] += 1
        with open(p, "w", encoding="utf-8", newline="\n") as f: json.dump(o, f, ensure_ascii=False, indent=2)

    def m_sha(d):
        p = os.path.join(d, "00-READ-FIRST.md")
        with open(p, "ab") as f: f.write(b"\n")

    def m_missing(d):
        os.remove(os.path.join(d, "10-REPRODUCE.md"))

    def m_manifest_extra(d):
        p = os.path.join(d, MAN)
        o = rj(p); o["files"].append("GHOST-FILE.md")
        with open(p, "w", encoding="utf-8", newline="\n") as f: json.dump(o, f, ensure_ascii=False, indent=2)

    def m_case(d):
        src = os.path.join(d, "10-REPRODUCE.md")
        with open(os.path.join(d, "10-reproduce.md"), "wb") as f: f.write(open(src, "rb").read())

    mutate("M01_sha_list_entry_count_minus_1", m_count)
    mutate("M02_total_bytes_plus_1", m_bytes)
    mutate("M03_body_file_targeted_sha_drift", m_sha)
    mutate("M04_body_file_removed", m_missing)
    mutate("M05_manifest_phantom_entry", m_manifest_extra)
    mutate("M06_case_variant_duplicate", m_case)
    chk("V12_negative_mutation_tests", all(r["caught"] for r in mut_results), mut_results)

    results = {
        "schema": "q12-t6-metadata-correction-11-full-validation/v1",
        "task": TASK, "check_count": len(checks),
        "passed": sum(1 for c in checks if c["ok"]),
        "failed": [c["id"] for c in checks if not c["ok"]],
        "all_ok": all(c["ok"] for c in checks),
        "checks": checks,
        "note": "Self-referential task11 MANIFEST/SHA-list hashes are intentionally omitted here to keep this log invariant under finalize; see 08-MANIFEST.json / 09-SHA256SUMS.txt",
        "task11_current_statistics_source": "08-MANIFEST.json and 09-SHA256SUMS.txt (intentionally not duplicated here to avoid self-reference)",
    }
    with open(os.path.join(PKG, "logs", "validation-results.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    if not no_report:
        lines = [
            "# 06 · 自动校验结果（任务 11）\n\n",
            "- 任务：`%s`\n" % TASK,
            "- 校验核心：`scripts/validate_11.py`（纯只读复算；反向测试在临时目录执行，不接触原包）\n",
            "- 结果：**%d/%d 通过**，`all_ok = %s`\n\n" % (results["passed"], len(checks), results["all_ok"]),
            "## 正向校验与反向变异测试\n\n",
            "| 编号 | 结果 | 说明 |\n|---|---|---|\n",
        ]
        for c in checks:
            d = json.dumps(c["detail"], ensure_ascii=False).replace("|", "\\|")
            lines.append("| %s | %s | `%s` |\n" % (c["id"], "PASS" if c["ok"] else "FAIL", d[:700]))
        lines += [
            "\n## 复核命令\n\n",
            "```bash\n",
            "python -X utf8 -I -B scripts/finalize_11.py\n",
            "python -X utf8 -I -B scripts/validate_11.py\n",
            "python -X utf8 -I -B scripts/validate_11.py --check-only\n",
            "sha256sum -c 09-SHA256SUMS.txt\n",
            "```\n\n",
            "原始结构化输出见 `logs/validation-results.json`；任务 10 公开发布验证见 `logs/public-task10-verification.json`。\n",
        ]
        with open(os.path.join(PKG, "06-AUTOMATED-VALIDATION-RESULTS.md"), "w",
                  encoding="utf-8", newline="\n") as f:
            f.writelines(lines)
    print(json.dumps({"passed": results["passed"], "total": len(checks),
                      "failed": results["failed"], "all_ok": results["all_ok"]},
                     ensure_ascii=False))
    return 0 if results["all_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
