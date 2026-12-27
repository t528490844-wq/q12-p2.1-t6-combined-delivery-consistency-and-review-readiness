# 01 · 合并交付自检报告（任务 08 + 任务 09）

- 任务：`Q12-P2.1-T6-COMBINED-DELIVERY-CONSISTENCY-AND-REVIEW-READINESS-10`；生成时间（UTC）：2026-12-27T04:20:35Z
- 自检脚本：`scripts/combined_self_check.py`；执行命令：`python -X utf8 -I -B scripts/combined_self_check.py --network`；退出码 `0`；原始输出 `logs/self-check.stdout.log`（SHA-256 `61c40be6589e01d644fbd792bd507be989179f3f553d0fd484671ee2010d2fb1`）、`logs/self-check.stderr.log`（0 字节，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`）。

## 一、跨包一致性自检结果

### A. 18 部件状态

以 08 `02-18-PART-STATUS-RECOUNT.csv` 为基准独立重算：**13 PROVEN / 3 PARTIAL / 2 CONDITIONAL**。逐项核对 `corrected_status_08_csv`、`corrected_status_08_json`（`corrected-output/cross_18_corrected/result.json`）、`controlled_input_status`（`correction-scripts/inputs/proof_status_inputs.json`）、216 矩阵 `part_t6_verdicts`（6 个部件）均一致；每项证据运行 `out__result.json` 与 `meta.json` 的实测 SHA 与 `PROOF-CERTIFICATE-INDEX.json` 一致（详见 `02-18-PART-CROSS-CHECK.csv`）。

旧 14/2/2 字符串全包扫描命中 **111** 处，按作用域分类：`ACTIVE_CLAIM_CONFLICT 0`、`ORIGINAL_OR_AUDIT_READONLY 78`、`HISTORICAL_OR_DESCRIPTIVE 33`。后两类是原始 T6/GLM 审计只读副本与整改差异/反向变异说明中对错误的历史引用，**未静默覆盖，全部记录在 `logs/self-check-results.json` 的 `legacy_14_2_2_hits` 与 `09-UNRESOLVED-ISSUES.md`（ISS-01）**。

### B. 34 次运行台账

34 条逐项映射 08 `04-34-RUN-INDEX.csv` 与 09 `04-RUN-INDEX-CORRECTED.csv`，RUN ID 无重复、无遗漏；每条含原始输入 SHA（`inputs_pre`）、私有脚本 SHA、`meta.json`/`out__result.json`/`logs__stdout.log`/`logs__stderr.log` 路径与 SHA、退出码、旧状态、新双维度状态与分类依据（详见 `03-34-RUN-CROSS-MAPPING.csv`）。旧分桶 `{'FINAL_OK': 9, 'FAILED_ITERATION': 24, 'RETRACTED_SUPERSEDED_BY_v6': 1}` 与新统计闭合：执行 `{'EXECUTION_SUCCESS': 11, 'EXECUTION_FAILED': 23, 'EXECUTION_INCOMPLETE': 0, 'EXECUTION_UNKNOWN': 0}`，采纳 `{'FINAL_ACCEPTED': 9, 'INTERMEDIATE_ACCEPTED': 0, 'SUPERSEDED': 1, 'RETRACTED': 1, 'NOT_ADOPTED': 23, 'ADOPTION_UNKNOWN': 0}`；仅 RUN-05 发生语义调整，等式 `24 = 23 + 1` 成立。

### C. RUN-05 专项

`04-RUN05-EVIDENCE-MAP.csv` 逐项列出 12 件证据及 SHA，明确区分四个维度：

1. **运行是否执行成功**：是（`meta.exit_code=0`、`timed_out=false`、stdout 正常、stderr 0 B）。
2. **运行器是否报告成功**：是（`runner_ok=true`、`result_json_all_ok=true`、`input_sha_all_verified=true`；`isolation_runner.py` 第 159–163/202 行定义非 0 语义）。
3. **数学结论是否正确**：**不能由 `all_ok=true` 证明**；v2 脚本第 259 行 `all_ok=True` 硬编码，第 175 行 lateral `t0` 有理项多乘 `DR2=1/500`；v3 修正后 20/64 候选变化，`occluded_candidates` 22→16。
4. **该版本是否最终采纳**：否；`build_t6_package.py` 第 80–85 行默认分支造成旧 `FAILED_ITERATION` 标签，`T6_clav_exact_v3`（RUN-26）为 `FINAL_RUNS`；09 裁定为 `EXECUTION_SUCCESS + SUPERSEDED`。独立书面高层验收失败单仍 **UNVERIFIED**（ISS-03），未补造。

### D. 216 项义务追溯

216 行唯一 ID，L1=216 / L2=60 / L3=216 / L4=0 / L5=0；每行 `evidence_refs` 指向的底层 T3 证据文件均存在且 SHA 与 `216-evidence-dependency-graph.json` 及实际文件一致；`content_verification_status=NOT-INDEPENDENTLY-VERIFIED` 保持。`evidence_refs` 中的 SHA 是**底层 T3 证据文件 SHA-256**，不是 216 矩阵单元格哈希，两者语义已在 `05-216-OBLIGATION-CROSS-CHECK.csv` 明确区分；09 未改动 216 状态，无跨包引用冲突。

### E. 任务 08 其他整改项复核

- TORSO：`covered_by_stratum_census: True` 硬编码已删除，15 案例 `coverage_verdict=PARTIAL/NOT-VERIFIED`、最近点分层 `NOT-VERIFIED`；注释 `57,600` 与 `115,200` 笔误解释保留；`11,174,400 = 57,600 × 194` 标为启发式乘积上界、非严格 Bézout，维持 PARTIAL。
- HEAD：486 = 9×9×6 插值节点仅用于证明参数无关非零 LC，边界与局限在 `06-HEAD-STATUS-AND-PROOF-BOUNDARY-CORRECTION.md` 明确保留；`UG-HEAD-01-REMAIN` NOT-PROVEN；统一 PARTIAL；09 的更正脚本不再硬编码 `statuses[1]`。
- 研究脚本依赖与复现：9/9 脚本 exit 0 且与发布结果逐字段一致，`deps-readonly/DEPENDENCY-PROVENANCE.json` 全部哈希匹配。
- 自动检查执行记录：08 正向 14/14 + 变异测试 `all_ok=true`；09 正向 12/12 + 反向 10/10 + 3/3 防误报夹具；均有机器可读结果文件与哈希。

## 二、十项最终回答

| # | 问题 | 回答 |
|---|---|---|
| 1 | 08 与 09 是否完全一致？ | **是，无未解释统计冲突**。09 对 08 仅作运行分类语义补充（RUN-05），旧字段与映射完整保留；见 `06-CROSS-PACK-REFERENCE-MATRIX.csv`。 |
| 2 | 18 部件 13/3/2 是否在所有文件中保持一致？ | **是**。活动结论文件 0 处 14/2/2；历史只读副本与差异说明中的 111 处旧计数已按作用域分类保留（ISS-01）。 |
| 3 | 34 次运行是否全部映射？ | **是，34/34**，唯一 RUN ID，无遗漏、无重复、无无法解释的状态变化。 |
| 4 | RUN-05 分类是否有完整证据支持？ | **有**（执行成功 + 版本被取代，12 件证据见 `04-RUN05-EVIDENCE-MAP.csv`）；独立书面高层验收单仍 UNVERIFIED。 |
| 5 | 216 项义务是否可追溯？ | **是，216/216** 底层证据存在且 SHA 匹配；内容验证保持 NOT-INDEPENDENTLY-VERIFIED，L4/L5=0。 |
| 6 | 两个包的 SHA 与文件清单是否一致？ | **各自 100% 自洽**：08 692 文件 / SHA清单 691 行 / Manifest 690 项；09 170 文件 / SHA清单 169 行 / Manifest 168 项；清单内哈希零失配。两包统计口径详见 `07-FILE-INTEGRITY-RECONCILIATION.csv`。 |
| 7 | 自动自检是否真实执行？ | **是**，`python -X utf8 -I -B scripts/combined_self_check.py --network` 退出码 0，24/24 通过，原始 stdout/stderr 与 52 项输入文件 SHA 见 `08-AUTOMATED-SELF-CHECK-RESULTS.md`。 |
| 8 | 还有哪些 UNVERIFIED / 未解决问题？ | 见 `09-UNRESOLVED-ISSUES.md`（11 项，含 RUN-05 书面验收单 UNVERIFIED、TORSO/HEAD NOT-PROVEN、216 内容未独立验证、T5-FROZEN-01 保留、门禁未通过等）。 |
| 9 | 08/09 原始文件是否被修改？ | **否**。两包 Manifest 与 SHA 清单全量校验通过，Manifest/SHA 清单自身 SHA 与公开直链下载字节完全一致。 |
| 10 | 是否有超出授权范围的操作？ | **否**。仅只读检查与新建独立 10 目录；未修改历史冻结包/生产代码，未访问 GLM 工作区，未启动 G2/Phase 2/3/5/S1.6/T7，未代 Owner 部署公网。 |

## 三、门禁与停止

未新增数学证明证据，`G-P2F-PROOF = NOT PASS`，`G2_authorized = false`。本任务完成后立即停止，等待 Owner 指令。
