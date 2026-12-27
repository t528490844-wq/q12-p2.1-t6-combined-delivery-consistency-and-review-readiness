# 00 · READ FIRST — T6 任务 08+09 合并交付一致性自检与独立复核准备

- **任务编号**：`Q12-P2.1-T6-COMBINED-DELIVERY-CONSISTENCY-AND-REVIEW-READINESS-10`
- **生成时间（UTC）**：2026-12-27T04:20:35Z
- **输入基线**：任务 08（`Q12-P2.1-T6-Audit-Findings-Correction-And-Evidence-Closure-08`）与任务 09（`Q12-P2.1-T6-Run-Ledger-Semantic-Correction-And-Validation-09`）本地交付包及其已发布公开固定快照
- **性质**：只读自检与复核准备；**不修改 08/09、T6 原始、GLM 审计、T4/T5 冻结基线或生产代码**；不产生新的实施授权。

## 阅读顺序

1. `01-COMBINED-DELIVERY-SELF-AUDIT.md` — 十项最终结论与跨包核验摘要
2. `02-18-PART-CROSS-CHECK.csv` — 18 部件 ID/名称/状态/证据路径与 SHA 逐项核对
3. `03-34-RUN-CROSS-MAPPING.csv` — 34 次运行 08↔09 双维度映射
4. `04-RUN05-EVIDENCE-MAP.csv` — RUN-05 四个维度的原始证据链
5. `05-216-OBLIGATION-CROSS-CHECK.csv` — 216 项义务与底层证据 SHA 核对
6. `06-CROSS-PACK-REFERENCE-MATRIX.csv` — 关键事实跨包引用矩阵
7. `07-FILE-INTEGRITY-RECONCILIATION.csv` — 文件数/字节数/哈希清单口径对账
8. `08-AUTOMATED-SELF-CHECK-RESULTS.md` — 自检命令、输入 SHA、退出码、原始输出与结果
9. `09-UNRESOLVED-ISSUES.md` — 统一未解决问题表
10. `10-INDEPENDENT-REVIEW-INPUT-INDEX.md` — 独立复核输入索引与公开直链
11. `11-MANIFEST.json` / `12-SHA256SUMS.txt` — 本包完整清单与哈希

## 核心结论

- 自检 **24/24** 通过，失败项 `[]`；`logs/self-check-results.json`（SHA-256 `73c3da089b90a6f7ab1c920bad4478d2d445d09b75b83d45ed3887c27c070841`）。
- 18 部件独立重算：**13 PROVEN / 3 PARTIAL / 2 CONDITIONAL**，活动结论文件无 14/2/2 冲突。
- 34 次运行全部映射，唯一 RUN ID；旧 24/9/1 与新双维度统计闭合；仅 RUN-05 发生语义状态调整（`FAILED_ITERATION` → `EXECUTION_SUCCESS + SUPERSEDED`）。
- 216 项义务逐项可追溯，L4=0 / L5=0，底层证据 SHA 全部匹配；矩阵单元格哈希与底层证据哈希语义已区分。
- 文件口径：08 = **692**（主体 690 + MANIFEST 1 + SHA清单 1，15865589 B）；09 = **170**（主体 168 + MANIFEST 1 + SHA清单 1，1135112 B）；两包清单内哈希零失配。
- 门禁不变：`G-P2F-PROOF = NOT PASS`、`G2_authorized = false`。未启动 G2 / Phase 2/3/5 / S1.6 / T7。

## 元数据勘误（任务 11 新增说明；本文件为任务 10 原始只读副本）

- 主体文件 18、Manifest 1、SHA清单 1、交付总数 20；`sha_list_entry_count` 应为 19（原 Manifest 误写 18）。
- 主体字节 328,222 + Manifest 3,861 + SHA清单 1,793 = 20 文件总计 333,876 B。
- ISS-10 已更新为 `PUBLISHED_GITHUB_PAGES_VERIFIED`；详见任务 11 勘误包。
