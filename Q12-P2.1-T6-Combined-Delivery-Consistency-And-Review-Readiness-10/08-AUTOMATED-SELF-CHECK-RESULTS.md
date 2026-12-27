# 08 · 自动自检执行结果

- 任务：`Q12-P2.1-T6-COMBINED-DELIVERY-CONSISTENCY-AND-REVIEW-READINESS-10`
- 生成时间（UTC）：2026-12-27T04:20:35Z
- 命令：`python -X utf8 -I -B scripts/combined_self_check.py --network`
- 退出码：`0`；结果：**24/24 通过**，失败项：`NONE`
- 机器可读结果：`logs/self-check-results.json`（SHA-256 `73c3da089b90a6f7ab1c920bad4478d2d445d09b75b83d45ed3887c27c070841`）
- 原始 stdout：`logs/self-check.stdout.log`（516 B，SHA-256 `61c40be6589e01d644fbd792bd507be989179f3f553d0fd484671ee2010d2fb1`）
- 原始 stderr：`logs/self-check.stderr.log`（0 B，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`）
- 公开直链核验：`logs/public-link-check.json`（08/09 入口与核心直链全部 HTTP 200 且与本地字节一致）

## 检查项明细

| ID | 结果 | 说明 |
|---|---|---|
| `I01_08_integrity` | PASS | {"package": "08", "root": "C:/Users/SHAONVDEMENG/Desktop/Jarvis/deliver/v035/s151/Q12-P2.1-T6-Audit-Findings-Correction-And-Evidence-Closure-08", "actual_file_count": 692, "actual_bytes": 15865589, "body_file_count": 690, "manifest_file": "MANIFEST.json", "sha |
| `I02_09_integrity` | PASS | {"package": "09", "root": "C:/Users/SHAONVDEMENG/Desktop/Jarvis/deliver/v035/s151/Q12-P2.1-T6-Run-Ledger-Semantic-Correction-And-Validation-09", "actual_file_count": 170, "actual_bytes": 1135112, "body_file_count": 168, "manifest_file": "13-MANIFEST.json", "sh |
| `I03_input_inventory` | PASS | {"count": 52, "missing": []} |
| `A01_18part_counts` | PASS | {"PROVEN": 13, "PARTIAL": 3, "CONDITIONAL": 2} |
| `A02_18part_rows_consistent` | PASS | {"bad": []} |
| `A03_no_active_14_2_2_in_correction_outputs` | PASS | {"total_hits": 111, "by_scope": {"ACTIVE_CLAIM_CONFLICT": 0, "ORIGINAL_OR_AUDIT_READONLY": 78, "HISTORICAL_OR_DESCRIPTIVE": 33}, "active_conflicts": []} |
| `B01_34_unique_runs` | PASS | {"08": 34, "09": 34} |
| `B02_34_mapping_consistent` | PASS | {"bad": []} |
| `B03_old_24_9_1_to_new` | PASS | {"old": {"FINAL_OK": 9, "FAILED_ITERATION": 24, "RETRACTED_SUPERSEDED_BY_v6": 1}, "execution": {"EXECUTION_SUCCESS": 11, "EXECUTION_FAILED": 23, "EXECUTION_INCOMPLETE": 0, "EXECUTION_UNKNOWN": 0}, "adoption": {"FINAL_ACCEPTED": 9, "INTERMEDIATE_ACCEPTED": 0, " |
| `B04_only_run05_status_changed` | PASS | {"changed": ["RUN-05"]} |
| `C01_run05_evidence_complete` | PASS | {"rows": 12, "dimensions": ["1_运行是否执行成功", "2_运行器是否报告成功", "3_数学结论是否正确", "4_该版本是否最终采纳"]} |
| `D01_216_rows_and_hashes` | PASS | {"rows": 216, "bad": [], "bad_count": 0} |
| `D02_216_L1_L5_counts` | PASS | {"matrix_counts": {"L1": 216, "L2": 60, "L3": 216, "L4": 0, "L5": 0}, "csv_L2_true": 60} |
| `D03_09_no_216_conflict` | PASS | {"note": "09 does not alter 216 statuses; 09/11 states 18-part and 216 states unchanged"} |
| `E01_torso_no_hardcoded_coverage` | PASS | {"evidence": "08/09 read-only execution records"} |
| `E02_torso_115200_57600_explained` | PASS | {"evidence": "08/09 read-only execution records"} |
| `E03_torso_11174400_heuristic_not_strict` | PASS | {"evidence": "08/09 read-only execution records"} |
| `E04_head_486_boundary_and_partial` | PASS | {"evidence": "08/09 read-only execution records"} |
| `E05_head_not_hardcoded_proven` | PASS | {"evidence": "08/09 read-only execution records"} |
| `E06_9_of_9_repro_and_deps` | PASS | {"evidence": "08/09 read-only execution records"} |
| `E07_14_forward_and_mutation_records` | PASS | {"evidence": "08/09 read-only execution records"} |
| `E08_09_checker_and_negative_records` | PASS | {"evidence": "08/09 read-only execution records"} |
| `F01_cross_pack_baseline_anchor` | PASS | {"note": "09 baseline-08 copies byte-identical to 08 current files"} |
| `F02_public_core_links` | PASS | {"08": true, "09": true} |

## 输入文件清单与 SHA-256（52 项）

| 输入（相对 s151/） | 字节 | SHA-256 |
|---|---:|---|
| `08/README.md` | 6007 | `c588e59ab16d85e7e48454f2eea2419a1eb15a89ba33a7a3f3c25074ff368081` |
| `08/FINAL-AUDIT-FINDINGS-CORRECTION-REPORT.md` | 16929 | `df3da4c0449b7cba628c63dc5b19e9beee44951f9bbf3ca2cf02e16d3ccd447a` |
| `08/01-18-PART-STATUS-CORRECTION.md` | 6533 | `d50f783c13cb9c3e18d435fa3cd0d9cfabc7bfc918443ac2424025638c92fb6d` |
| `08/02-18-PART-STATUS-RECOUNT.csv` | 4055 | `aaa865485c0c80ad0d3946b87f6794012b35a7686c3e27b7fcaab4e7614aa919` |
| `08/03-RUN-COUNT-AND-EXECUTION-RECONCILIATION.md` | 2579 | `d735adb3b1bd0673cf8db81b558ef63f7c0c8ba62db545f8779ec748ce89aa4e` |
| `08/04-34-RUN-INDEX.csv` | 19936 | `14ac3f62cd3da8249c85a2122a23788c813f2a01690151b15688f5ec8794bff2` |
| `08/05-TORSO-EVIDENCE-STRENGTH-CORRECTION.md` | 4720 | `84bb7f89846d5d8ca72aabbc0b27ba2929f535af77732d7275634f0ed9e99fab` |
| `08/06-HEAD-STATUS-AND-PROOF-BOUNDARY-CORRECTION.md` | 2667 | `1cb3475eed07663247aa2f9c8963660b935974b31067726357f51135c708f80e` |
| `08/07-RESEARCH-DEPENDENCY-CLOSURE.md` | 8582 | `c99ef08f474e47fd306cc270d50d25526a78c3ec518b375fcf7f7fadb767381a` |
| `08/08-RESEARCH-SCRIPT-REPRODUCTION-RESULTS.csv` | 3025 | `f930cef02b462253a0e23242430cbe48a3913a33d9d9d0e887a88572c2ea54d6` |
| `08/09-216-OBLIGATION-EVIDENCE-TRACEABILITY.csv` | 182807 | `542b7bd025f607896cd10b7e202356adbb08247943fab70f988765957ae7b3b9` |
| `08/10-14-GATE-STATUS-CONSISTENCY.md` | 2709 | `a911e196e144b80a0bb1228c69f5d245990897304a930caadabd41d4c76114c7` |
| `08/11-AUTOMATED-CONSISTENCY-TEST-REPORT.md` | 6293 | `e346a1ea9d6355d2a1ce03eedf7e751c42acfd0c516fea980979c3543d44b0fc` |
| `08/12-ORIGINAL-TO-CORRECTED-DIFF.md` | 7486 | `36424f3555be548f1c992161228b42bd1786f8478414c7014e8622c1e174a263` |
| `08/13-UNRESOLVED-ISSUES.md` | 2962 | `1cb240c800f23ac46c45bd93a0f9875d8cba885914b997e1830843ed2f2c470b` |
| `08/MANIFEST.json` | 218938 | `bfdfca62a9ff4ab2eb204106e13cf7b17dcc5bc4a6da106eaac5c49e8ee98ae7` |
| `08/SHA256SUMS.txt` | 104814 | `5f1dab7e9ae3b16ce0156ae31009de685951874df94bf693b0767cda06a3e74d` |
| `08/corrected-output/cross_18_corrected/result.json` | 12913 | `0974585a000883013fecf270cd5e32e68c3af5fbffd357619e189e5dfa03e05f` |
| `08/corrected-output/torso_global_corrected/result.json` | 24923 | `ff78fd6f3fba00a30ce0597ff2eb49d6e6e553ff8e985526faac490cf8a9d147` |
| `08/correction-scripts/inputs/proof_status_inputs.json` | 10937 | `0b87fb8449cfaec207493504705d9335b30a4a457e81f26ed6f6093b7e6e7947` |
| `08/correction-logs/00_prepare_inputs.json` | 4621 | `be2c5082f89384b169ce24abdb68d7c9d9fb622d0f14a364bfe70bf0ba63fdbe` |
| `08/correction-logs/correction_02_result.json` | 44078 | `0b49f3b73f4afa638bcd0d93039988583e04b109c32fda69bbb46ca420ed396b` |
| `08/correction-logs/216-evidence-dependency-graph.json` | 181891 | `838229975630d46ce27290ebab0f01056cb6cfa58b385788910bfd642b5c7f35` |
| `08/correction-logs/consistency-check-positive.json` | 4490 | `b542d35ff443dbeb765526bf81d4afecf32f2fe335d869c076d9cc88f8cb2313` |
| `08/tests/mutation-test-results.json` | 7015 | `27cf3e966a347a9d8f5d84267620ac6a68b1e6c38f455f55493c37be99577807` |
| `08/reproduction/reproduction-results.json` | 31120 | `87f654fe7fcd37b197f826cf52e996b1bdb7806dcee73aca30e7a4294292f755` |
| `08/deps-readonly/DEPENDENCY-PROVENANCE.json` | 7817 | `614b08f14a7d8031ca7326e3ed352fe0c795fb44a46739126336263c0cadca14` |
| `08/inputs-readonly/t6-original/PROOF-OBLIGATION-MATRIX-216.json` | 1990624 | `77eddbf54df03b8931b887f7262f154b9f370c3e95dfcc4958ddcac35b14f764` |
| `08/inputs-readonly/t6-original/PROOF-CERTIFICATE-INDEX.json` | 12218 | `bd67499bb494d51f34c7b79dc968a48f132c38690a18b52c4d5632995ef7425a` |
| `08/inputs-readonly/glm-audit/09-18-PART-STATUS-COUNT-DISCREPANCY.md` | 4249 | `a0a92bb7b5a9cc8d42bae0a3d63b291a0e88dcd5cd93ae56419525c6bb7068e4` |
| `09/00-READ-FIRST.md` | 2900 | `3753d4be96db9ae207b8d8b38ef493d28b6f048512107ecb651ca3fc79b542b5` |
| `09/01-RUN-05-FORENSIC-INVESTIGATION.md` | 7910 | `6c4d9ec70ccce0b98d6d503875332274ce38828b3b96caafcd1a88783393394d` |
| `09/02-RUN-STATUS-SEMANTICS.md` | 3215 | `c916561da5daec51cec15bd963e310a0fc61f0404216bfc6ac795bc2dee2749c` |
| `09/03-RUN-05-CLASSIFICATION-DECISION.md` | 3141 | `adf4320f142fb0c7b4d32611ed19460c622a1fd4a55ddf9eb1f9d0481fd046fb` |
| `09/04-RUN-INDEX-CORRECTED.csv` | 26669 | `c21099a6817a29ac5507c50186e9738b8e43ce7dc5093691c0abc8a81eb08d53` |
| `09/05-RUN-CLASSIFICATION-RECONCILIATION.md` | 2827 | `93833099ec305dee8b9b415b90bda2c536bf4ebe49cb153021084423bd03eb4f` |
| `09/06-RUN-COUNT-RECALCULATION.json` | 3823 | `ff2450ec299928e543885e6bb5fced82770e54356ed34944fe5f82a4e5c847e8` |
| `09/07-CONSISTENCY-CHECK-CHANGES.md` | 2633 | `1d91b41dcda0030704f0ccd5a0d6a50d73e9d3df8dd157ee733d1f9539fddfee` |
| `09/08-NEGATIVE-TEST-CASES.csv` | 2922 | `d943d677528a3da6aea14a180748dcdd8dd09feac8a29f4fe04d41f8ec0191c1` |
| `09/09-NEGATIVE-TEST-RESULTS.md` | 3994 | `95c83a04a1828846a4e58953357681589611172825170223dd1ac994127933d7` |
| `09/10-ORIGINAL-EVIDENCE-MAP.csv` | 75364 | `a24cc462494de32652f1177d230f24855a0ca4b6daa4abba1ae7914f0c2ac1f6` |
| `09/11-UNRESOLVED-ISSUES.md` | 1558 | `4caab4a2edf44dfa36c5371b5d3117c810ed79f41aadb6908bac6791b7128780` |
| `09/12-FINAL-CORRECTION-REPORT.md` | 2981 | `101edda70d4c9be687f3cb64ff7758caf9152d62b7b21db10663ef00204c6ac1` |
| `09/13-MANIFEST.json` | 36242 | `1f642af9bb6c696394bc89dfcf41fcb1cf5fdeae55c0539dbb4925f4320e474d` |
| `09/14-SHA256SUMS.txt` | 23823 | `086ec7ae44f722cefe5266ff2f484781d2043db5965375e29e85f5b470d307cc` |
| `09/15-REPRODUCE.md` | 2130 | `ac66b8b4bed451d1a1b80a1cafd8273f984cea7221e58840037c1299398cdf00` |
| `09/logs/consistency-check-positive.json` | 2197 | `722bd19f1bcfcedde1a7589e7e5a45a55d709ee6c54ff56cb263323f7fcb92c5` |
| `09/tests/negative-test-results.json` | 6235 | `e8c6294586abda2d904d7e83693a028741ab54096330f7e12b73d15bedb49f80` |
| `09/evidence-readonly/EVIDENCE-PROVENANCE.json` | 108248 | `f0bcc5c8a5a2a1cebe0a28ce07b7451d0fe82691ff2700da81bccc40f4d7ed64` |
| `09/evidence-readonly/baseline-08/04-34-RUN-INDEX.csv` | 19936 | `14ac3f62cd3da8249c85a2122a23788c813f2a01690151b15688f5ec8794bff2` |
| `09/evidence-readonly/baseline-08/consistency_check.py` | 23513 | `a8d97222705628005afcee269d833fddf9102b9f6044f0c118007e37a4792c1f` |
| `09/evidence-readonly/run05-v2-script/t6_clav_exact.py` | 9813 | `2e84072514ce37b4b235038cbf76afa039fcb404ad62df1a0c8472a2d1056c9d` |

## 失败项与复现

- 失败项：无。`legacy_14_2_2_hits` 共 111 处均按作用域分类保留（活动结论冲突 0）。
- 复现：在 `s151/` 同级保持 08/09 目录不变，于本包执行 `python -X utf8 -I -B scripts/combined_self_check.py --network`。离线复现可省略 `--network`（跳过公开直链检查）。
