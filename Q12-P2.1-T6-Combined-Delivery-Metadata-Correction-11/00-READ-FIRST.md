# 00 · READ FIRST — 任务 10 合并交付元数据勘误与发布闭环（任务 11）

- **任务编号**：`Q12-P2.1-T6-COMBINED-DELIVERY-METADATA-CORRECTION-11`
- **生成时间（UTC）**：2026-12-27T04:51:51Z
- **输入基线**：任务 10 原始交付包（本地只读 + 公开固定快照 `https://t528490844-wq.github.io/q12-p2.1-t6-combined-delivery-consistency-and-review-readiness/`）
- **性质**：独立勘误包；**不覆盖、不修改任务 08/09/10 原始包、GLM 审计包、历史冻结基线或任何数学证明结论**。

## 阅读顺序

1. `01-METADATA-CORRECTION-REPORT.md` — A/B/C 勘误结论与最终口径
2. `02-FILE-COUNT-RECONCILIATION.csv` — 文件数量口径对账（08/09/10）
3. `03-BYTE-COUNT-RECONCILIATION.csv` — 任务 10 逐文件字节数 + 08/09/10 汇总
4. `04-SHA256-VERIFICATION.csv` — 逐文件 SHA-256 与公开直链比对
5. `05-ISSUE-STATUS-RECONCILIATION.csv` — ISS-10 及全部 11 项问题状态对账
6. `06-AUTOMATED-VALIDATION-RESULTS.md` — 自动校验命令、输入 SHA、退出码、原始输出
7. `07-UNRESOLVED-ISSUES.md` — 现行未解决问题表（保留历史状态）
8. `08-MANIFEST.json` / `09-SHA256SUMS.txt` — 本勘误包清单与哈希
9. `10-REPRODUCE.md` — 复现说明；`corrected-task10-reference/` — 任务 10 建议修正元数据（不覆盖原包）

## 核心勘误

- **A 计数**：任务 10 实际 20 文件 = 主体 18 + Manifest 1 + SHA清单 1；SHA清单 19 条（18 主体 + Manifest 自身，不含 SHA清单自身）。原 Manifest `sha_list_entry_count=18` 少计 1，修正为 **19**。
- **B 字节**：主体 328,222 B + Manifest 3,861 B + SHA清单 1,793 B = **333,876 B**（20 文件总计）。原 `total_bytes=328222` 仅为主体字节，未包含 Manifest 与 SHA清单；333,876 无计算错误，只是统计口径必须与字段名一致。
- **C ISS-10**：`LOCAL_ONLY_AWAITING_TRAE_PUBLISH` → `PUBLISHED_GITHUB_PAGES_VERIFIED`（公开入口 HTTP 200 + 8 项核心直链逐字节一致）；原状态与依据完整保留，归类为**仅状态更新**，非数学/门禁解决。
- **门禁不变**：`G-P2F-PROOF = NOT PASS`、`G2_authorized = false`。
