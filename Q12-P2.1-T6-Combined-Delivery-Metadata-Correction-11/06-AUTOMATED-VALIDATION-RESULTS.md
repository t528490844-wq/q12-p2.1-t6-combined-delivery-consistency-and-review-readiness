# 06 · 自动校验结果（任务 11）

- 任务：`Q12-P2.1-T6-COMBINED-DELIVERY-METADATA-CORRECTION-11`
- 校验核心：`scripts/validate_11.py`（纯只读复算；反向测试在临时目录执行，不接触原包）
- 结果：**12/12 通过**，`all_ok = True`

## 正向校验与反向变异测试

| 编号 | 结果 | 说明 |
|---|---|---|
| V01_manifest_body_count | PASS | `"file_count/body_file_count/manifest_file_count/sha_list_file_count/total_file_count all recomputed from actual files; see 08-MANIFEST.json"` |
| V02_sha_list_entry_count | PASS | `"sha_list_entry_count == actual entries in 09-SHA256SUMS.txt (body + manifest, excluding SHA list itself)"` |
| V03_all_sha256_recomputed | PASS | `{"mismatches": [], "missing": [], "extra": []}` |
| V04_all_byte_counts_recomputed | PASS | `"body_bytes/manifest_bytes/sha_list_bytes/total_bytes all recomputed from actual files; see 08-MANIFEST.json"` |
| V05_directory_manifest_bidirectional | PASS | `{"missing": [], "extra": [], "duplicates": []}` |
| V06_path_case_and_normalization | PASS | `{"case_duplicates": [], "non_normalized": []}` |
| V07_readme_manifest_consistency | PASS | `{"tokens": ["18", "19", "20", "328,222", "3,861", "1,793", "333,876", "LOCAL_ONLY_AWAITING_TRAE_PUBLISH", "PUBLISHED_GITHUB_PAGES_VERIFIED"], "task10_original": {"body_file_count": 18, "manifest_file_count": 1, "sha_list_file_count": 1, "total_file_count": 20, "sha_list_entry_count_original": 18, "sha_list_entry_count_corrected": 19, "body_bytes": 328222, "manifest_bytes": 3861, "sha_list_bytes": 1793, "total_bytes": 333876, "manifest_sha256": "650a5dd1da76f8add354ff53f46be297a6bcad18501b466ab8ed2cb26612416c", "sha_list_sha256": "ed9a819315faad8fd01617c30ed1c65df856ceb0a0b25e0a1122840df07211aa"}}` |
| V08_issue_status_consistency | PASS | `{"issue_count": 11, "changed": ["ISS-10"]}` |
| V09_original_packages_immutable | PASS | `{"08": {"entries": 691, "mismatches": [], "manifest_sha256": "bfdfca62a9ff4ab2eb204106e13cf7b17dcc5bc4a6da106eaac5c49e8ee98ae7", "sha_list_sha256": "5f1dab7e9ae3b16ce0156ae31009de685951874df94bf693b0767cda06a3e74d"}, "09": {"entries": 169, "mismatches": [], "manifest_sha256": "1f642af9bb6c696394bc89dfcf41fcb1cf5fdeae55c0539dbb4925f4320e474d", "sha_list_sha256": "086ec7ae44f722cefe5266ff2f484781d2043db5965375e29e85f5b470d307cc"}, "10": {"entries": 19, "mismatches": [], "manifest_sha256": "650a5dd1da76f8add354ff53f46be297a6bcad18501b466ab8ed2cb26612416c", "sha_list_sha256": "ed9a819315faad8fd01617c30ed1c65df856ceb0a0b25e0a1122840df07211aa"}, "10_matches_task10_original": true}` |
| V10_reconciliation_csv_consistency | PASS | `{"02_rows": 4, "03_task10_files": 20, "04_rows": 20, "05_rows": 11}` |
| V11_public_task10_verification_log | PASS | `{"entry": "https://t528490844-wq.github.io/q12-p2.1-t6-combined-delivery-consistency-and-review-readiness/", "rows": 9}` |
| V12_negative_mutation_tests | PASS | `[{"id": "M01_sha_list_entry_count_minus_1", "caught": true}, {"id": "M02_total_bytes_plus_1", "caught": true}, {"id": "M03_body_file_targeted_sha_drift", "caught": true}, {"id": "M04_body_file_removed", "caught": true}, {"id": "M05_manifest_phantom_entry", "caught": true}, {"id": "M06_case_variant_duplicate", "caught": true}]` |

## 复核命令

```bash
python -X utf8 -I -B scripts/finalize_11.py
python -X utf8 -I -B scripts/validate_11.py
python -X utf8 -I -B scripts/validate_11.py --check-only
sha256sum -c 09-SHA256SUMS.txt
```

原始结构化输出见 `logs/validation-results.json`；任务 10 公开发布验证见 `logs/public-task10-verification.json`。
