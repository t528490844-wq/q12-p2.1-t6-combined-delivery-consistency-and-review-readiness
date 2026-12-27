# 01 · 元数据勘误报告（任务 10 → 任务 11）

- 任务：`Q12-P2.1-T6-COMBINED-DELIVERY-METADATA-CORRECTION-11`；生成时间（UTC）：2026-12-27T04:51:51Z
- 任务 10 原包 Manifest SHA-256 `650a5dd1da76f8add354ff53f46be297a6bcad18501b466ab8ed2cb26612416c`；SHA清单 SHA-256 `ed9a819315faad8fd01617c30ed1c65df856ceb0a0b25e0a1122840df07211aa`（原包保持未修改）。

## A. Manifest 与 SHA256 清单计数

| 项目 | 任务 10 原 Manifest | 实际复算 | 修正口径 |
|---|---:|---:|---|
| 主体文件数 | 18（`file_count`） | 18 | `body_file_count = 18` |
| Manifest 文件数 | 未单列 | 1 | `manifest_file_count = 1` |
| SHA清单文件数 | 未单列 | 1 | `sha_list_file_count = 1` |
| 交付总文件数 | 未单列 | 20 | `total_file_count = 20 = 18 + 1 + 1` |
| SHA清单记录数 | **18**（`sha_list_entry_count`，错误） | **19** | `sha_list_entry_count = 19 = 18 主体 + 1 Manifest`，不含 SHA清单自身 |
| Manifest 覆盖条目 | 18 | 18（主体） | 保持一致（不含 Manifest 与 SHA清单自身） |

约定：**SHA256 清单包含除自身以外的全部文件；Manifest 的 `files` 数组包含全部主体文件（不含 Manifest 与 SHA清单）**。`02-FILE-COUNT-RECONCILIATION.csv` 同时核对 08（总 692 / SHA清单 691 / 主体 690，Manifest 未声明 SHA清单计数字段）、09（总 170 / SHA清单 169 / 主体 168，字段名 `sha256sums_entry_count=169` 正确）、10（总 20 / SHA清单 19 / 主体 18）三包，08 与 09 无同类计数错误；仅任务 10 的 `sha_list_entry_count=18` 少计 1，已修正于 `corrected-task10-reference/11-MANIFEST.corrected.json` 与本包 `08-MANIFEST.json`。未为匹配数字删除或排除任何实际文件。

## B. 字节数统计

| 统计字段 | 包含范围 | 任务 10 实际值 |
|---|---|---:|
| `body_bytes` | 18 个主体文件 | 328,222 B |
| `manifest_bytes` | `11-MANIFEST.json` | 3,861 B |
| `sha_list_bytes` | `12-SHA256SUMS.txt` | 1,793 B |
| `total_bytes` | 全部 20 个交付文件 | **333,876 B** |

等式：`328,222 + 3,861 + 1,793 = 333,876`。原 Manifest 的 `total_bytes=328222` 实为主体字节（不含 Manifest 与 SHA清单）；此前报告中的 333,876 B 是**20 文件总计**，两者均为真实复算值，差异来自统计范围而非计算错误。现已在 Manifest 与 `00-READ-FIRST.md` 中以显式字段名分别列示，逐文件字节见 `03-BYTE-COUNT-RECONCILIATION.csv`。

## C. ISS-10 状态更新与历史保留

- 原状态（任务 10 `09-UNRESOLVED-ISSUES.md`）：`LOCAL_ONLY_AWAITING_TRAE_PUBLISH`。
- 新状态：`PUBLISHED_GITHUB_PAGES_VERIFIED`；依据：`logs/public-task10-verification.json`（公开入口 `https://t528490844-wq.github.io/q12-p2.1-t6-combined-delivery-consistency-and-review-readiness/` HTTP 200；8 项核心文件直链 HTTP 200 且与本地逐字节一致，含 Manifest `650a5dd1da76f8add354ff53f46be297a6bcad18501b466ab8ed2cb26612416c` 与 SHA清单 `ed9a819315faad8fd01617c30ed1c65df856ceb0a0b25e0a1122840df07211aa`）。
- 类别：**仅状态更新（STATUS_UPDATE_ONLY）**；不等同于数学证明、工程门禁或 Owner 授权进展。
- 原始问题行、原状态、SHA 与变化依据完整保留于 `05-ISSUE-STATUS-RECONCILIATION.csv` 与 `07-UNRESOLVED-ISSUES.md`。其余 10 项逐项复核未发现过期状态。

## 最终门禁

本勘误不改变任何数学证明状态：18 部件 13/3/2、34 次运行双维度台账、216 项义务、TORSO/HEAD/CLAV/HAND 证明内容均保持原状。`G-P2F-PROOF = NOT PASS`，`G2_authorized = false`。
