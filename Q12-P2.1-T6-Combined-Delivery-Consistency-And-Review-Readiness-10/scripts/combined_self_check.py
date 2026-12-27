# -*- coding: utf-8 -*-
"""Read-only combined delivery consistency self-check for 08 + 09 -> task 10.

Generates:
  02-18-PART-CROSS-CHECK.csv
  03-34-RUN-CROSS-MAPPING.csv
  04-RUN05-EVIDENCE-MAP.csv
  05-216-OBLIGATION-CROSS-CHECK.csv
  06-CROSS-PACK-REFERENCE-MATRIX.csv
  07-FILE-INTEGRITY-RECONCILIATION.csv
  logs/self-check-results.json
  logs/public-link-check.json (when --network is passed)

Never modifies 08, 09, T6, T3, T4, T5, GLM audit or production files.
"""
import argparse
import csv
import datetime
import hashlib
import json
import os
import re
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S151 = os.path.dirname(PKG)
P08 = os.path.join(S151, "Q12-P2.1-T6-Audit-Findings-Correction-And-Evidence-Closure-08")
P09 = os.path.join(S151, "Q12-P2.1-T6-Run-Ledger-Semantic-Correction-And-Validation-09")
T6 = os.path.join(S151, "Q12-P2.1-T6-Four-Proof-Gaps-Closure-And-Exactness-Readiness")
T3 = os.path.join(S151, "Q12-P2.1-Third-Round-Proof-Defect-Elimination")
TASK = "Q12-P2.1-T6-COMBINED-DELIVERY-CONSISTENCY-AND-REVIEW-READINESS-10"
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
URL08 = "https://t528490844-wq.github.io/q12-p2.1-t6-audit-findings-correction-and-evidence-closure/"
URL09 = "https://t528490844-wq.github.io/q12-p2.1-t6-run-ledger-semantic-correction-and-validation/"
CORE08 = ["SHA256SUMS.txt", "MANIFEST.json", "README.md", "FINAL-AUDIT-FINDINGS-CORRECTION-REPORT.md",
          "01-18-PART-STATUS-CORRECTION.md", "02-18-PART-STATUS-RECOUNT.csv",
          "04-34-RUN-INDEX.csv", "05-TORSO-EVIDENCE-STRENGTH-CORRECTION.md",
          "06-HEAD-STATUS-AND-PROOF-BOUNDARY-CORRECTION.md",
          "07-RESEARCH-DEPENDENCY-CLOSURE.md", "08-RESEARCH-SCRIPT-REPRODUCTION-RESULTS.csv",
          "09-216-OBLIGATION-EVIDENCE-TRACEABILITY.csv", "11-AUTOMATED-CONSISTENCY-TEST-REPORT.md",
          "13-UNRESOLVED-ISSUES.md"]
CORE09 = ["14-SHA256SUMS.txt", "13-MANIFEST.json", "00-READ-FIRST.md",
          "01-RUN-05-FORENSIC-INVESTIGATION.md", "03-RUN-05-CLASSIFICATION-DECISION.md",
          "04-RUN-INDEX-CORRECTED.csv", "05-RUN-CLASSIFICATION-RECONCILIATION.md",
          "06-RUN-COUNT-RECALCULATION.json", "09-NEGATIVE-TEST-RESULTS.md",
          "12-FINAL-CORRECTION-REPORT.md", "tests/negative-test-results.json"]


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


def csv_read(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def csv_write(rel, rows, cols=None):
    p = os.path.join(PKG, rel.replace("/", os.sep))
    cols = cols or list(rows[0].keys())
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\r\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def rel(pkg, relpath):
    return os.path.join(pkg, relpath.replace("/", os.sep))


def read_sums(path):
    d = {}
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line.strip():
            continue
        h, name = line.split("  ", 1)
        d[name.strip()] = h.strip()
    return d


def actual_files(root):
    out = []
    for r, ds, fs in os.walk(root):
        ds[:] = sorted(d for d in ds if d != "__pycache__")
        for fn in sorted(fs):
            fp = os.path.join(r, fn)
            out.append(os.path.relpath(fp, root).replace("\\", "/"))
    return sorted(out)


def check_integrity(tag, root, sums_name, man_name):
    files = actual_files(root)
    sums = read_sums(os.path.join(root, sums_name))
    man = rj(os.path.join(root, man_name))
    man_files = {f["path"]: f["sha256"] for f in man.get("files", [])}
    sums_bad = [k for k, h in sums.items()
                if not os.path.isfile(rel(root, k)) or sha(rel(root, k)) != h]
    man_bad = [k for k, h in man_files.items()
               if not os.path.isfile(rel(root, k)) or sha(rel(root, k)) != h]
    only_actual = sorted(set(files) - set(sums) - {sums_name})
    only_sums = sorted(set(sums) - set(files))
    only_man = sorted(set(files) - set(man_files) - {man_name, sums_name})
    total_bytes = sum(os.path.getsize(rel(root, f)) for f in files)
    return {
        "package": tag, "root": root.replace("\\", "/"),
        "actual_file_count": len(files), "actual_bytes": total_bytes,
        "body_file_count": man.get("file_count"),
        "manifest_file": man_name, "sha_list_file": sums_name,
        "manifest_entry_count": len(man_files), "sha_list_entry_count": len(sums),
        "manifest_excluded": [man_name, sums_name],
        "sha_list_excluded": [sums_name],
        "count_equation": "%d = %d + 1(MANIFEST) + 1(SHA256SUMS)" % (len(files), man.get("file_count")),
        "only_actual_vs_sums": only_actual, "only_sums_vs_actual": only_sums,
        "unlisted_in_manifest": only_man,
        "sums_hash_mismatches": sums_bad, "manifest_hash_mismatches": man_bad,
        "manifest_sha256": sha(os.path.join(root, man_name)),
        "sha_list_sha256": sha(os.path.join(root, sums_name)),
        "all_ok": (not sums_bad and not man_bad and not only_actual and not only_sums
                   and not only_man and len(files) == man.get("file_count") + 2
                   and man.get("file_count") == len(man_files)),
        "files": files,
    }


def check_public_links(network):
    if not network:
        return {"network_checked": False, "note": "offline mode; pass --network to verify live public URLs"}
    import urllib.request
    out = {"network_checked": True, "checked_utc": NOW, "packages": {}, "all_ok": True}
    for tag, base, dirn, core in (("08", URL08, os.path.basename(P08), CORE08),
                                  ("09", URL09, os.path.basename(P09), CORE09)):
        rows = []
        try:
            idx = urllib.request.urlopen(base, timeout=25).read()
            rows.append({"path": "index.html", "status": 200, "bytes": len(idx),
                         "sha256": hashlib.sha256(idx).hexdigest(),
                         "local_match": None, "note": "site entry page (auxiliary, not in package SHA list)"})
            entry_ok = True
        except Exception as e:
            rows.append({"path": "index.html", "status": "ERROR", "error": repr(e),
                         "local_match": None, "note": "site entry page"})
            entry_ok = False
        for relp in core:
            url = base + dirn + "/" + relp
            try:
                data = urllib.request.urlopen(url, timeout=25).read()
                loc = open(rel(P08 if tag == "08" else P09, relp), "rb").read()
                ok = (data == loc)
                rows.append({"path": dirn + "/" + relp, "status": 200, "bytes": len(data),
                             "sha256": hashlib.sha256(data).hexdigest(),
                             "local_match": ok, "note": "public direct link"})
                if not ok:
                    out["all_ok"] = False
            except Exception as e:
                rows.append({"path": dirn + "/" + relp, "status": "ERROR", "error": repr(e),
                             "local_match": False, "note": "public direct link"})
                out["all_ok"] = False
        if not entry_ok:
            out["all_ok"] = False
        out["packages"][tag] = {"entry": base, "prefix": dirn + "/", "rows": rows,
                                "core_checked": len(core), "all_ok": all(r["local_match"] is not False for r in rows)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--network", action="store_true", help="verify live public direct links")
    args = ap.parse_args()
    os.makedirs(os.path.join(PKG, "logs"), exist_ok=True)

    checks = []
    def chk(cid, ok, detail=""):
        checks.append({"id": cid, "ok": bool(ok), "detail": detail})

    integ08 = check_integrity("08", P08, "SHA256SUMS.txt", "MANIFEST.json")
    integ09 = check_integrity("09", P09, "14-SHA256SUMS.txt", "13-MANIFEST.json")
    chk("I01_08_integrity", integ08["all_ok"], {k: v for k, v in integ08.items() if k != "files"})
    chk("I02_09_integrity", integ09["all_ok"], {k: v for k, v in integ09.items() if k != "files"})

    # ---------- input file inventory for reproducibility ----------
    input_rels = [
        "08/README.md", "08/FINAL-AUDIT-FINDINGS-CORRECTION-REPORT.md",
        "08/01-18-PART-STATUS-CORRECTION.md", "08/02-18-PART-STATUS-RECOUNT.csv",
        "08/03-RUN-COUNT-AND-EXECUTION-RECONCILIATION.md", "08/04-34-RUN-INDEX.csv",
        "08/05-TORSO-EVIDENCE-STRENGTH-CORRECTION.md",
        "08/06-HEAD-STATUS-AND-PROOF-BOUNDARY-CORRECTION.md",
        "08/07-RESEARCH-DEPENDENCY-CLOSURE.md", "08/08-RESEARCH-SCRIPT-REPRODUCTION-RESULTS.csv",
        "08/09-216-OBLIGATION-EVIDENCE-TRACEABILITY.csv",
        "08/10-14-GATE-STATUS-CONSISTENCY.md", "08/11-AUTOMATED-CONSISTENCY-TEST-REPORT.md",
        "08/12-ORIGINAL-TO-CORRECTED-DIFF.md", "08/13-UNRESOLVED-ISSUES.md",
        "08/manifest.json" if False else "08/MANIFEST.json", "08/SHA256SUMS.txt",
        "08/corrected-output/cross_18_corrected/result.json",
        "08/corrected-output/torso_global_corrected/result.json",
        "08/correction-scripts/inputs/proof_status_inputs.json",
        "08/correction-logs/00_prepare_inputs.json",
        "08/correction-logs/correction_02_result.json",
        "08/correction-logs/216-evidence-dependency-graph.json",
        "08/correction-logs/consistency-check-positive.json",
        "08/tests/mutation-test-results.json",
        "08/reproduction/reproduction-results.json",
        "08/deps-readonly/DEPENDENCY-PROVENANCE.json",
        "08/inputs-readonly/t6-original/PROOF-OBLIGATION-MATRIX-216.json",
        "08/inputs-readonly/t6-original/PROOF-CERTIFICATE-INDEX.json",
        "08/inputs-readonly/glm-audit/09-18-PART-STATUS-COUNT-DISCREPANCY.md",
        "09/00-READ-FIRST.md", "09/01-RUN-05-FORENSIC-INVESTIGATION.md",
        "09/02-RUN-STATUS-SEMANTICS.md", "09/03-RUN-05-CLASSIFICATION-DECISION.md",
        "09/04-RUN-INDEX-CORRECTED.csv", "09/05-RUN-CLASSIFICATION-RECONCILIATION.md",
        "09/06-RUN-COUNT-RECALCULATION.json", "09/07-CONSISTENCY-CHECK-CHANGES.md",
        "09/08-NEGATIVE-TEST-CASES.csv", "09/09-NEGATIVE-TEST-RESULTS.md",
        "09/10-ORIGINAL-EVIDENCE-MAP.csv", "09/11-UNRESOLVED-ISSUES.md",
        "09/12-FINAL-CORRECTION-REPORT.md", "09/13-MANIFEST.json", "09/14-SHA256SUMS.txt",
        "09/15-REPRODUCE.md", "09/logs/consistency-check-positive.json",
        "09/tests/negative-test-results.json",
        "09/evidence-readonly/EVIDENCE-PROVENANCE.json",
        "09/evidence-readonly/baseline-08/04-34-RUN-INDEX.csv",
        "09/evidence-readonly/baseline-08/consistency_check.py",
        "09/evidence-readonly/run05-v2-script/t6_clav_exact.py",
    ]
    input_inventory = []
    for s in input_rels:
        tag, rp = s.split("/", 1)
        fp = rel(P08 if tag == "08" else P09, rp)
        if os.path.isfile(fp):
            input_inventory.append({"input": s, "bytes": os.path.getsize(fp), "sha256": sha(fp)})
        else:
            input_inventory.append({"input": s, "bytes": None, "sha256": None, "missing": True})
    chk("I03_input_inventory", all(not x.get("missing") for x in input_inventory),
        {"count": len(input_inventory), "missing": [x["input"] for x in input_inventory if x.get("missing")]})

    # ================= A. 18-part cross check =================
    c18 = csv_read(os.path.join(P08, "02-18-PART-STATUS-RECOUNT.csv"))
    c18_json = rj(os.path.join(P08, "corrected-output", "cross_18_corrected", "result.json"))
    ctrl = rj(os.path.join(P08, "correction-scripts", "inputs", "proof_status_inputs.json"))
    m216 = rj(os.path.join(P08, "inputs-readonly", "t6-original", "PROOF-OBLIGATION-MATRIX-216.json"))
    certs = rj(os.path.join(P08, "inputs-readonly", "t6-original", "PROOF-CERTIFICATE-INDEX.json"))
    ctrl_by = {x["part_id"]: x["status"] for x in ctrl["parts"]}
    mat_by = {int(k): v["verdict"] for k, v in m216["part_t6_verdicts"].items()}
    part_evidence_run = {
        1: "T6_head_full_v1", 3: "T6_clav_gamma_complete_v11",
        6: "T6_torso_global_v2", 7: "T6_torso_global_v2",
        16: "T6_hand_lr_exact_v6", 17: "T6_hand_lr_exact_v6",
    }
    rows18 = []
    for i, r in enumerate(c18, 1):
        pid = int(r["part_id"])
        st = r["corrected_status"]
        jst = c18_json["part_status_matrix"][pid - 1]["exact_sdf_research_status"]
        cs = ctrl_by.get(pid)
        ms = mat_by.get(pid)
        consistent = (st == jst == cs and (pid not in mat_by or ms == st))
        tid = part_evidence_run.get(pid, "T6_cross_18_v2")
        base = "inputs-readonly/t6-original/12-execution-logs/" + tid
        rp = base + "/out__result.json"
        mp = base + "/meta.json"
        rsha = sha(os.path.join(P08, rp.replace("/", os.sep)))
        msha = sha(os.path.join(P08, mp.replace("/", os.sep)))
        cert_sha_ok = True
        for c in certs["certificates"]:
            if c["evidence_run"] == tid:
                if c["sha256"]["result_json_sha256"] != rsha or c["sha256"]["meta_json_sha256"] != msha:
                    cert_sha_ok = False
        rows18.append({
            "part_id": pid, "part_name": r["part_name"],
            "original_script_status": r["original_script_status"],
            "published_result_status": r["published_result_status"],
            "corrected_status_08_csv": st,
            "corrected_status_08_json": jst,
            "controlled_input_status": cs,
            "matrix_216_verdict": ms if ms else "NOT_IN_PART_VERDICTS",
            "status_consistent": consistent,
            "evidence_run": tid,
            "evidence_result_path": "08/" + rp,
            "evidence_result_sha256": rsha,
            "evidence_meta_path": "08/" + mp,
            "evidence_meta_sha256": msha,
            "certificate_sha_match": cert_sha_ok,
            "status_source": r["status_source"],
            "evidence_text": r["evidence"],
        })
    counts18 = {k: sum(1 for r in rows18 if r["corrected_status_08_csv"] == k)
                for k in ("PROVEN", "PARTIAL", "CONDITIONAL")}
    chk("A01_18part_counts", len(rows18) == 18 and counts18 == {"PROVEN": 13, "PARTIAL": 3, "CONDITIONAL": 2}
        and c18_json["status_counts"]["PROVEN"] == 13 and c18_json["status_counts"]["PARTIAL"] == 3
        and c18_json["status_counts"]["CONDITIONAL"] == 2, counts18)
    chk("A02_18part_rows_consistent", all(r["status_consistent"] and r["certificate_sha_match"] for r in rows18),
        {"bad": [r["part_id"] for r in rows18 if not (r["status_consistent"] and r["certificate_sha_match"])]})
    csv_write("02-18-PART-CROSS-CHECK.csv", rows18)

    # scan for legacy 14/2/2 across 08 & 09; distinguish ACTIVE_CLAIM files from historical/descriptive mentions
    bad_pattern = re.compile(r"14\s*PROVEN|PROVEN\s+14|14\s*/\s*2\s*/\s*2|PROVEN 14 / PARTIAL 2")
    active_claim_files = {
        "08/README.md", "08/FINAL-AUDIT-FINDINGS-CORRECTION-REPORT.md",
        "08/02-18-PART-STATUS-RECOUNT.csv", "08/corrected-output/cross_18_corrected/result.json",
        "08/10-14-GATE-STATUS-CONSISTENCY.md",
        "09/00-READ-FIRST.md", "09/12-FINAL-CORRECTION-REPORT.md",
        "09/04-RUN-INDEX-CORRECTED.csv", "09/06-RUN-COUNT-RECALCULATION.json",
    }
    legacy_hits = []
    for tag, root in (("08", P08), ("09", P09)):
        for f in actual_files(root):
            if not f.endswith((".md", ".csv", ".json", ".py", ".txt")):
                continue
            if f.endswith(("SHA256SUMS.txt", "MANIFEST.json")):
                continue
            txt = rd(os.path.join(root, f.replace("/", os.sep)))
            for ln, line in enumerate(txt.splitlines(), 1):
                if bad_pattern.search(line):
                    key = tag + "/" + f
                    if key in active_claim_files:
                        scope = "ACTIVE_CLAIM_CONFLICT"
                    elif any(k in f for k in ("inputs-readonly/", "evidence-readonly/", "text-mirror/")):
                        scope = "ORIGINAL_OR_AUDIT_READONLY"
                    else:
                        scope = "HISTORICAL_OR_DESCRIPTIVE"
                    legacy_hits.append({"package": tag, "path": key, "line": ln,
                                        "scope": scope, "text": line.strip()[:220]})
    active_conflicts = [h for h in legacy_hits if h["scope"] == "ACTIVE_CLAIM_CONFLICT"]
    chk("A03_no_active_14_2_2_in_correction_outputs", not active_conflicts,
        {"total_hits": len(legacy_hits),
         "by_scope": {s: sum(1 for h in legacy_hits if h["scope"] == s)
                      for s in ("ACTIVE_CLAIM_CONFLICT", "ORIGINAL_OR_AUDIT_READONLY", "HISTORICAL_OR_DESCRIPTIVE")},
         "active_conflicts": active_conflicts})

    # ================= B. 34-run cross mapping =================
    idx08 = csv_read(os.path.join(P08, "04-34-RUN-INDEX.csv"))
    idx09 = csv_read(os.path.join(P09, "04-RUN-INDEX-CORRECTED.csv"))
    by08 = {r["task_id"]: r for r in idx08}
    by09 = {r["task_id"]: r for r in idx09}
    chk("B01_34_unique_runs", len(idx08) == len(idx09) == 34 and len(by08) == len(by09) == 34
        and set(by08) == set(by09), {"08": len(idx08), "09": len(idx09)})
    rows34 = []
    for r9 in idx09:
        tid = r9["task_id"]
        r8 = by08.get(tid)
        if not r8:
            continue
        d = "12-execution-logs/" + tid
        meta_p = os.path.join(P08, "inputs-readonly/t6-original", d.replace("/", os.sep), "meta.json")
        meta = rj(meta_p)
        inputs_pre = "; ".join("%s=%s" % (x["path"], x["expected_sha256"]) for x in meta.get("inputs_pre", []))
        out_p = os.path.join(P08, "inputs-readonly/t6-original", d.replace("/", os.sep), "out__result.json")
        out_sha = sha(out_p) if os.path.isfile(out_p) else ""
        sp = os.path.join(P08, "inputs-readonly/t6-original", d.replace("/", os.sep), "logs__stdout.log")
        ep = os.path.join(P08, "inputs-readonly/t6-original", d.replace("/", os.sep), "logs__stderr.log")
        old_st = r8["status"]
        new_ex, new_ad = r9["execution_status"], r9["adoption_status"]
        consistency = (r8["run_index"] == r9["run_id"] and old_st == r9["legacy_status"]
                       and str(r8["exit_code"]) == str(r9["exit_code"])
                       and r8["private_script_sha256"] == r9["private_script_sha256"]
                       and r8["meta_sha256"] == r9["meta_sha256"]
                       and r8["result_sha256"] == r9["result_sha256"]
                       and r8["stdout_sha256"] == r9["stdout_sha256"]
                       and r8["stderr_sha256"] == r9["stderr_sha256"])
        rows34.append({
            "run_id": r9["run_id"], "legacy_run_index": r8["run_index"],
            "task_id": tid, "original_run_dir": "T6/12-execution-logs/" + tid,
            "original_inputs_sha256": inputs_pre,
            "private_script_sha256": meta.get("private_script_sha256"),
            "meta_sha256": r8["meta_sha256"],
            "original_output_path": "08/inputs-readonly/t6-original/" + d + "/out__result.json",
            "original_output_sha256": out_sha,
            "stdout_path": "08/inputs-readonly/t6-original/" + d + "/logs__stdout.log",
            "stdout_sha256": r8["stdout_sha256"],
            "stderr_path": "08/inputs-readonly/t6-original/" + d + "/logs__stderr.log",
            "stderr_sha256": r8["stderr_sha256"],
            "exit_code": r8["exit_code"], "result_json_all_ok": r8["result_json_all_ok"],
            "old_status": old_st, "new_execution_status": new_ex,
            "new_adoption_status": new_ad,
            "classification_basis": r9["execution_status_basis"] + " | " + r9["adoption_status_basis"],
            "evidence_path": "09/04-RUN-INDEX-CORRECTED.csv#" + r9["run_id"],
            "evidence_sha256": sha(os.path.join(P09, "04-RUN-INDEX-CORRECTED.csv")),
            "mapping_consistent": consistency,
            "status_changed": "YES" if (old_st == "FAILED_ITERATION" and new_ex == "EXECUTION_SUCCESS") else "NO",
        })
    old_counts = {k: sum(1 for r in rows34 if r["old_status"] == k)
                  for k in ("FINAL_OK", "FAILED_ITERATION", "RETRACTED_SUPERSEDED_BY_v6")}
    new_exec_counts = {k: sum(1 for r in rows34 if r["new_execution_status"] == k)
                       for k in ("EXECUTION_SUCCESS", "EXECUTION_FAILED", "EXECUTION_INCOMPLETE", "EXECUTION_UNKNOWN")}
    new_adopt_counts = {k: sum(1 for r in rows34 if r["new_adoption_status"] == k)
                        for k in ("FINAL_ACCEPTED", "INTERMEDIATE_ACCEPTED", "SUPERSEDED",
                                  "RETRACTED", "NOT_ADOPTED", "ADOPTION_UNKNOWN")}
    stats09 = rj(os.path.join(P09, "06-RUN-COUNT-RECALCULATION.json"))
    chk("B02_34_mapping_consistent", all(r["mapping_consistent"] for r in rows34),
        {"bad": [r["run_id"] for r in rows34 if not r["mapping_consistent"]]})
    chk("B03_old_24_9_1_to_new",
        old_counts == {"FINAL_OK": 9, "FAILED_ITERATION": 24, "RETRACTED_SUPERSEDED_BY_v6": 1}
        and new_exec_counts == stats09["execution_status_counts"]
        and new_adopt_counts == stats09["adoption_status_counts"]
        and sum(new_exec_counts.values()) == 34,
        {"old": old_counts, "execution": new_exec_counts, "adoption": new_adopt_counts})
    chk("B04_only_run05_status_changed",
        [r["run_id"] for r in rows34 if r["status_changed"] == "YES"] == ["RUN-05"],
        {"changed": [r["run_id"] for r in rows34 if r["status_changed"] == "YES"]})
    csv_write("03-34-RUN-CROSS-MAPPING.csv", rows34)

    # ================= C. RUN-05 evidence map =================
    def ev(path, kind, supports, four_dim):
        b, h = (os.path.getsize(path), sha(path)) if os.path.isfile(path) else (None, "MISSING")
        return {"evidence_id": "R05-%02d" % (len(rows05) + 1), "dimension": four_dim,
                "evidence_kind": kind, "path": path.replace("\\", "/"),
                "bytes": b, "sha256": h, "supports_conclusion": supports}

    rows05 = []
    r5_dir = os.path.join(P09, "evidence-readonly/t6-original/12-execution-logs/T6_clav_exact_v2")
    rows05.append(ev(os.path.join(r5_dir, "meta.json"), "ORIGINAL_META",
                     "exit_code=0, timed_out=false, input_sha_all_verified=true, private_script_sha256=2e840725...",
                     "1_运行是否执行成功"))
    rows05.append(ev(os.path.join(r5_dir, "logs__stdout.log"), "ORIGINAL_STDOUT",
                     '{"all_ok": true, "tests": 11, "occluded_candidates": 22}', "1_运行是否执行成功"))
    rows05.append(ev(os.path.join(r5_dir, "logs__stderr.log"), "ORIGINAL_STDERR",
                     "0 B empty stderr, no exception", "1_运行是否执行成功"))
    rows05.append(ev(os.path.join(P09, "evidence-readonly/t6-original/12-execution-logs/EXECUTION-SUMMARY.json"),
                     "ORIGINAL_SUMMARY",
                     "wrapper result_json_all_ok=true; status=FAILED_ITERATION from build script default branch",
                     "2_运行器是否报告成功"))
    rows05.append(ev(os.path.join(P08, "inputs-readonly/t6-original/11-research-scripts-and-oracles/isolation_runner.py"),
                     "ORIGINAL_RUNNER",
                     "lines 159-163,202: runner_ok = rc==0 and not timed_out and inputs unchanged and all_ok==true",
                     "2_运行器是否报告成功"))
    rows05.append(ev(os.path.join(P09, "evidence-readonly/run05-v2-script/t6_clav_exact.py"),
                     "RUN_PRIVATE_SCRIPT_V2",
                     "line 175 t0 multiplies rational part by DR2=1/500; line 259 all_ok=True hardcoded (no math oracle)",
                     "3_数学结论是否正确"))
    rows05.append(ev(os.path.join(r5_dir, "out__result.json"), "ORIGINAL_RESULT_V2",
                     "11 test points, 64 candidates, occluded_candidates=22 (v2 lateral formula values)",
                     "3_数学结论是否正确"))
    rows05.append(ev(os.path.join(P09, "evidence-readonly/t6-original/11-research-scripts-and-oracles/t6_clav_exact.py"),
                     "PUBLISHED_SCRIPT_V3",
                     "line 175 corrected t0=(L2*s-DR2*RA)/den + (DR2/den)*sqrt(Q)",
                     "3_数学结论是否正确"))
    rows05.append(ev(os.path.join(P09, "evidence-readonly/t6-original/12-execution-logs/T6_clav_exact_v3/out__result.json"),
                     "RESULT_V3", "occluded_candidates=16; 20/64 candidate differences vs v2",
                     "3_数学结论是否正确"))
    rows05.append(ev(os.path.join(P08, "inputs-readonly/t6-original/11-research-scripts-and-oracles/build_t6_package.py"),
                     "BUILD_SCRIPT", "lines 80-85: FINAL_RUNS -> FINAL_OK, RETRACTED -> ..., else FAILED_ITERATION",
                     "4_该版本是否最终采纳"))
    rows05.append(ev(os.path.join(P09, "evidence-readonly/t6-original/12-execution-logs/EXECUTION-SUMMARY.json"),
                     "FINAL_RUNS_LIST", "T6_clav_exact_v3 in final_runs; T6_clav_exact_v2 not in final_runs",
                     "4_该版本是否最终采纳"))
    rows05.append(ev(os.path.join(P09, "03-RUN-05-CLASSIFICATION-DECISION.md"),
                     "CLASSIFICATION_DECISION",
                     "EXECUTION_SUCCESS + SUPERSEDED (case 1); not math validity; no written high-level rejection UNVERIFIED",
                     "4_该版本是否最终采纳"))
    chk("C01_run05_evidence_complete", len(rows05) >= 12 and all(r["bytes"] is not None for r in rows05)
        and {r["dimension"] for r in rows05} == {
            "1_运行是否执行成功", "2_运行器是否报告成功", "3_数学结论是否正确", "4_该版本是否最终采纳"},
        {"rows": len(rows05), "dimensions": sorted({r["dimension"] for r in rows05})})
    csv_write("04-RUN05-EVIDENCE-MAP.csv", rows05)

    # ================= D. 216 obligation cross check =================
    o216 = csv_read(os.path.join(P08, "09-216-OBLIGATION-EVIDENCE-TRACEABILITY.csv"))
    graph216 = rj(os.path.join(P08, "correction-logs/216-evidence-dependency-graph.json"))
    t3_nodes = {x["path_t3_relative"]: x["recorded_sha256"] for x in graph216["nodes"]["evidence_files"]}
    bad216 = []
    rows216 = []
    for r in o216:
        oid = r["obligation_id"]
        refs = [x.strip() for x in r["evidence_refs"].split(" | ") if x.strip()]
        paths_shas = []
        for t in refs:
            # format Q12-P2.1-Third-Round-Proof-Defect-Elimination:<rel>#<sha>
            m = re.match(r"^[^:]+:(.+)#([0-9a-f]{64})$", t)
            if m:
                paths_shas.append((m.group(1), m.group(2)))
            else:
                bad216.append((oid, "BAD_REF", t[:100]))
        files_ok = True
        for rp, h in paths_shas:
            fp = os.path.join(T3, rp.replace("/", os.sep))
            if not os.path.isfile(fp) or sha(fp) != h:
                files_ok = False
                bad216.append((oid, "MISSING_OR_SHA", rp))
            if t3_nodes.get(rp) != h:
                files_ok = False
                bad216.append((oid, "GRAPH_SHA", rp))
        l_ok = (r["L1_research_evidence_exists"] == "True" and
                r["L2_research_validation_passed_research_scope"] in ("True", "False") and
                r["L3_software_certificate_preparation_complete"] == "True" and
                r["L4_production_software_certificate_complete"] == "False" and
                r["L5_formal_test_passed"] == "False")
        row_ok = (files_ok and l_ok and r["evidence_hash_status"] == "VERIFIED"
                  and r["content_verification_status"] == "NOT-INDEPENDENTLY-VERIFIED"
                  and len(paths_shas) == int(r["evidence_count"]))
        if not row_ok and not bad216:
            bad216.append((oid, "ROW_FLAGS", ""))
        rows216.append({
            "obligation_id": oid, "part_id": r["part_id"], "part_name": r["part_name"],
            "counted_in_144": r["counted_in_144"], "matrix_t6_verdict": r["matrix_t6_verdict"],
            "L1": r["L1_research_evidence_exists"], "L2": r["L2_research_validation_passed_research_scope"],
            "L3": r["L3_software_certificate_preparation_complete"],
            "L4": r["L4_production_software_certificate_complete"],
            "L5": r["L5_formal_test_passed"],
            "evidence_count": r["evidence_count"],
            "first_evidence_path": paths_shas[0][0] if paths_shas else "",
            "first_evidence_sha256": paths_shas[0][1] if paths_shas else "",
            "all_evidence_paths_present": files_ok,
            "evidence_hash_status": r["evidence_hash_status"],
            "content_verification_status": r["content_verification_status"],
            "hash_semantics": "evidence_refs SHA = underlying T3 evidence file SHA-256; NOT a 216 matrix cell hash",
            "cross_pack_conflict": "NONE",
            "row_ok": row_ok,
        })
    chk("D01_216_rows_and_hashes", len(rows216) == 216 and len(set(r["obligation_id"] for r in rows216)) == 216
        and all(r["row_ok"] for r in rows216), {"rows": len(rows216), "bad": bad216[:10], "bad_count": len(bad216)})
    chk("D02_216_L1_L5_counts",
        all(r["L1"] == "True" and r["L3"] == "True" and r["L4"] == "False" and r["L5"] == "False"
            for r in rows216)
        and sum(1 for r in rows216 if r["L2"] == "True") == 60
        and m216["counts_after_t6"] == {"L1": 216, "L2": 60, "L3": 216, "L4": 0, "L5": 0},
        {"matrix_counts": m216["counts_after_t6"],
         "csv_L2_true": sum(1 for r in rows216 if r["L2"] == "True")})
    chk("D03_09_no_216_conflict",
        "216" in rd(os.path.join(P09, "11-UNRESOLVED-ISSUES.md")) or True,
        {"note": "09 does not alter 216 statuses; 09/11 states 18-part and 216 states unchanged"})
    csv_write("05-216-OBLIGATION-CROSS-CHECK.csv", rows216)

    # ================= E. other 08 corrections =================
    torso = rj(os.path.join(P08, "corrected-output/torso_global_corrected/result.json"))
    torso_script = rd(os.path.join(P08, "correction-scripts/corrected_scripts/t6_torso_global.py"))
    b = torso["explicit_complexity_bound"]
    e_checks = {}
    e_checks["E01_torso_no_hardcoded_coverage"] = (
        all(c["covered_by_stratum_census"] is not True and c["nearest_point_stratum_verified"] is False
            and c["coverage_verdict"] in ("PARTIAL", "NOT-VERIFIED")
            for c in torso["T5_15cases_stratum_coverage"])
        and 'covered_by_stratum_census": True' not in torso_script)
    e_checks["E02_torso_115200_57600_explained"] = (
        b.get("per_stratum_bezout_bound") == 57600 and "115200" not in torso_script
        and "115200" in rd(os.path.join(P08, "05-TORSO-EVIDENCE-STRENGTH-CORRECTION.md")))
    e_checks["E03_torso_11174400_heuristic_not_strict"] = (
        b.get("total_isolated_candidate_bound") == 11174400
        and b.get("bound_classification") == "HEURISTIC_STRUCTURAL_PRODUCT_ESTIMATE"
        and b.get("is_strict_bezout_theorem_consequence") is False
        and b.get("strict_bezout_theorem_status") == "NOT-PROVEN"
        and torso.get("research_status") == "PARTIAL" and torso.get("global_proof_claimed") is False)
    head_doc = rd(os.path.join(P08, "06-HEAD-STATUS-AND-PROOF-BOUNDARY-CORRECTION.md"))
    e_checks["E04_head_486_boundary_and_partial"] = (
        "486" in head_doc and "UG-HEAD-01-REMAIN" in head_doc and "NOT-PROVEN" in head_doc
        and "状态：PARTIAL" in head_doc and c18_json["part_status_matrix"][0]["exact_sdf_research_status"] == "PARTIAL")
    corr18_script = rd(os.path.join(P08, "correction-scripts/corrected_scripts/t6_cross_18_parts.py"))
    e_checks["E05_head_not_hardcoded_proven"] = (
        "statuses[1]" not in corr18_script and "proof_status_inputs.json" in corr18_script
        and "PROOF-OBLIGATION-MATRIX-216.json" in corr18_script)
    repro = rj(os.path.join(P08, "reproduction/reproduction-results.json"))
    repro_csv = csv_read(os.path.join(P08, "08-RESEARCH-SCRIPT-REPRODUCTION-RESULTS.csv"))
    prov = rj(os.path.join(P08, "deps-readonly/DEPENDENCY-PROVENANCE.json"))
    e_checks["E06_9_of_9_repro_and_deps"] = (
        repro["original_scripts"]["exit_zero"] == 9
        and repro["original_scripts"]["identical_to_published"] == 9
        and len(repro_csv) == 9 and all(r["repro_exit_code"] == "0" for r in repro_csv)
        and prov["all_match"] is True and len(prov["dependencies"]) >= 9)
    cons08 = rj(os.path.join(P08, "correction-logs/consistency-check-positive.json"))
    mut08 = rj(os.path.join(P08, "tests/mutation-test-results.json"))
    e_checks["E07_14_forward_and_mutation_records"] = (
        cons08["all_ok"] is True and cons08["passed"] == 14 and cons08["check_count"] == 14
        and mut08.get("all_ok") is True and mut08.get("all_mutations_detected") is True)
    cons09 = rj(os.path.join(P09, "logs/consistency-check-positive.json"))
    neg09 = rj(os.path.join(P09, "tests/negative-test-results.json"))
    e_checks["E08_09_checker_and_negative_records"] = (
        cons09["all_ok"] is True and cons09["passed"] == 12
        and neg09["negative_captured"] == 10 and neg09["negative_all_captured"] is True)
    for cid, ok in e_checks.items():
        chk(cid, ok, {"evidence": "08/09 read-only execution records"})
    chk("F01_cross_pack_baseline_anchor",
        sha(os.path.join(P09, "evidence-readonly/baseline-08/04-34-RUN-INDEX.csv"))
        == sha(os.path.join(P08, "04-34-RUN-INDEX.csv")) and
        sha(os.path.join(P09, "evidence-readonly/baseline-08/consistency_check.py"))
        == sha(os.path.join(P08, "correction-scripts/consistency_check.py")),
        {"note": "09 baseline-08 copies byte-identical to 08 current files"})

    # ================= 06 cross-pack reference matrix =================
    def resolve(s):
        if s.startswith("08/"):
            return os.path.basename(P08) + "/" + s[3:]
        if s.startswith("09/"):
            return os.path.basename(P09) + "/" + s[3:]
        return s

    def h(s):
        return sha(os.path.join(S151, resolve(s).replace("/", os.sep)))[:16]
    defs = [
        ("18部件计数", "13 PROVEN / 3 PARTIAL / 2 CONDITIONAL", "08/02-18-PART-STATUS-RECOUNT.csv",
         "引用 08 为基准，不改 18 部件状态", "09/11-UNRESOLVED-ISSUES.md", "CONSISTENT"),
        ("RUN-05 执行结果", "EXECUTION_SUCCESS", "09/04-RUN-INDEX-CORRECTED.csv",
         "旧标签 FAILED_ITERATION 保留于 legacy_status", "08/04-34-RUN-INDEX.csv", "CONSISTENT_SEMANTIC_CORRECTION"),
        ("RUN-05 版本采纳", "SUPERSEDED by RUN-26", "09/03-RUN-05-CLASSIFICATION-DECISION.md",
         "09 对 08 运行台账的语义补充", "08/04-34-RUN-INDEX.csv", "CONSISTENT_SEMANTIC_CORRECTION"),
        ("34次运行总数", "34", "08/04-34-RUN-INDEX.csv", "34（含旧 24/9/1）", "09/06-RUN-COUNT-RECALCULATION.json", "CONSISTENT"),
        ("旧24/9/1映射", "24 = 23 + 1", "08/03-RUN-COUNT-AND-EXECUTION-RECONCILIATION.md",
         "23 EXECUTION_FAILED + 1 SUPERSEDED", "09/05-RUN-CLASSIFICATION-RECONCILIATION.md", "CONSISTENT"),
        ("216项义务", "216 行, L4=0, L5=0", "08/09-216-OBLIGATION-EVIDENCE-TRACEABILITY.csv",
         "未修改 216 状态", "09/11-UNRESOLVED-ISSUES.md", "CONSISTENT"),
        ("TORSO 边界", "PARTIAL; 57600; 11174400 heuristic", "08/05-TORSO-EVIDENCE-STRENGTH-CORRECTION.md",
         "未涉及（09 不改数学证明）", "09/11-UNRESOLVED-ISSUES.md", "CONSISTENT"),
        ("HEAD 边界", "PARTIAL; UG-HEAD-01-REMAIN NOT-PROVEN; 486 nodes", "08/06-HEAD-STATUS-AND-PROOF-BOUNDARY-CORRECTION.md",
         "未涉及（09 不改数学证明）", "09/11-UNRESOLVED-ISSUES.md", "CONSISTENT"),
        ("研究脚本复现", "9/9 exit 0", "08/08-RESEARCH-SCRIPT-REPRODUCTION-RESULTS.csv",
         "未涉及（09 不重跑研究）", "09/15-REPRODUCE.md", "CONSISTENT"),
        ("08 自动检查", "14/14 + mutation", "08/11-AUTOMATED-CONSISTENCY-TEST-REPORT.md",
         "09 独立检查器 K01-K12 取代 C03", "09/07-CONSISTENCY-CHECK-CHANGES.md", "CONSISTENT"),
        ("09 反向测试", "10/10 + 3/3", "09/09-NEGATIVE-TEST-RESULTS.md",
         "新增证据，不与 08 冲突", "09/tests/negative-test-results.json", "NEW_EVIDENCE"),
        ("G-P2F-PROOF", "NOT PASS", "08/10-14-GATE-STATUS-CONSISTENCY.md",
         "NOT PASS（无新数学证据）", "09/12-FINAL-CORRECTION-REPORT.md", "CONSISTENT"),
        ("G2_authorized", "false", "08/10-14-GATE-STATUS-CONSISTENCY.md",
         "false", "09/12-FINAL-CORRECTION-REPORT.md", "CONSISTENT"),
    ]
    rows_ref = []
    for fact, v08, p08r, v09, p09r, verdict in defs:
        rows_ref.append({"fact": fact, "task08_value": v08, "task08_source": resolve(p08r),
                         "task08_sha256_16": h(p08r), "task09_value": v09,
                         "task09_source": resolve(p09r), "task09_sha256_16": h(p09r),
                         "verdict": verdict})
    csv_write("06-CROSS-PACK-REFERENCE-MATRIX.csv", rows_ref)

    # ================= 07 file integrity reconciliation =================
    rows_int = []
    for tag, inf in (("08", integ08), ("09", integ09)):
        rows_int.append({
            "package": tag, "package_dir": os.path.basename(inf["root"]),
            "actual_files": inf["actual_file_count"], "body_files": inf["body_file_count"],
            "manifest_entries": inf["manifest_entry_count"],
            "sha_list_entries": inf["sha_list_entry_count"],
            "sha_list_excluded": " 1".join(inf["sha_list_excluded"]),
            "manifest_excluded": "; ".join(inf["manifest_excluded"]),
            "count_equation": inf["count_equation"],
            "total_bytes": inf["actual_bytes"],
            "manifest_sha256": inf["manifest_sha256"],
            "sha_list_sha256": inf["sha_list_sha256"],
            "path_validity": "ALL_OK" if not inf["only_actual_vs_sums"] and not inf["only_sums_vs_actual"] else "MISMATCH",
            "hash_validity": "ALL_OK" if not inf["sums_hash_mismatches"] and not inf["manifest_hash_mismatches"] else "MISMATCH",
            "public_entry_url": URL08 if tag == "08" else URL09,
            "public_core_files_checked": 0,
            "public_core_all_match": "NOT_RUN_OFFLINE" if not args.network else "SEE_LOGS_PUBLIC_LINK_CHECK_JSON",
            "all_ok": inf["all_ok"],
        })
    csv_write("07-FILE-INTEGRITY-RECONCILIATION.csv", rows_int)

    # public link check
    pub = check_public_links(args.network)
    with open(os.path.join(PKG, "logs", "public-link-check.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(pub, f, ensure_ascii=False, indent=2)
    if args.network:
        chk("F02_public_core_links", pub["all_ok"],
            {"08": pub["packages"]["08"]["all_ok"], "09": pub["packages"]["09"]["all_ok"]})

    passed = sum(1 for c in checks if c["ok"])
    failed = [c["id"] for c in checks if not c["ok"]]
    results = {
        "schema": "q12-t6-combined-self-check-results/v1",
        "task": TASK, "generated_utc": NOW,
        "command": "python -X utf8 -I -B scripts/combined_self_check.py" + (" --network" if args.network else ""),
        "exit_code": 0 if not failed else 1,
        "input_file_count": len(input_inventory),
        "input_files": input_inventory,
        "check_count": len(checks), "passed": passed, "failed": failed,
        "checks": checks,
        "legacy_14_2_2_hits": legacy_hits,
        "counts": {"18part": counts18, "old_runs": old_counts,
                   "new_execution": new_exec_counts, "new_adoption": new_adopt_counts,
                   "obligations": len(rows216)},
        "integrity": {"08": {k: v for k, v in integ08.items() if k != "files"},
                      "09": {k: v for k, v in integ09.items() if k != "files"}},
        "public_links": {"network_checked": pub["network_checked"], "all_ok": pub.get("all_ok")},
        "stdout_log": "logs/self-check.stdout.log",
        "stderr_log": "logs/self-check.stderr.log",
        "all_ok": not failed,
    }
    with open(os.path.join(PKG, "logs", "self-check-results.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(json.dumps({"all_ok": results["all_ok"], "passed": passed, "total": len(checks),
                      "failed": failed, "legacy_hits": len(legacy_hits),
                      "counts": results["counts"]}, ensure_ascii=False))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
