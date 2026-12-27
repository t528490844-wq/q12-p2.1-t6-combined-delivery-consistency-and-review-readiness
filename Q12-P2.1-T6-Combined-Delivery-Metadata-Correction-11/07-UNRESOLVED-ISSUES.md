# 07 · 未解决问题表（任务 11 勘误后现行状态）

- 任务：`Q12-P2.1-T6-COMBINED-DELIVERY-METADATA-CORRECTION-11`；生成时间（UTC）：2026-12-27T04:51:51Z
- 原则：保留任务 10 全部 11 条原始记录与历史状态；ISS-10 仅作状态更新，不删除、不把 UNVERIFIED 改为 PASS。

| " + " | ".join(["问题ID", "来源任务", "文件及位置", "问题描述", "当前证据", "是否影响统计", "是否影响数学证明", "是否影响门禁", "历史状态（任务10）", "现行状态（任务11）", "类别", "是否需要Owner裁定"]) + " |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ISS-01 | 08（历史证据） | 08/inputs-readonly/t6-original/*、08/inputs-readonly/glm-audit/*、08/12-ORIGINAL-TO-CORRECTED-DIFF.md | 旧 14/2/2 计数在原始/审计只读副本（78 处）与差异/变异说明（33 处）中保留 | logs/self-check-results.json:legacy_14_2_2_hits；活动结论冲突 0 | 否 | 否 | 否 | PRESERVED_HISTORICAL | PRESERVED_HISTORICAL | UNCHANGED_VERIFIED | 否 |
| ISS-02 | 08（历史证据） | 08/inputs-readonly/t6-original/README.md:43、build_t6_package.py:665 | 原始“35 次运行”笔误按历史证据保护要求保留 | 08/03-RUN-COUNT-AND-EXECUTION-RECONCILIATION.md；09/04-RUN-INDEX-CORRECTED.csv 实测 34 | 否 | 否 | 否 | PRESERVED_HISTORICAL | PRESERVED_HISTORICAL | UNCHANGED_VERIFIED | 否 |
| ISS-03 | 09 | 09/01-RUN-05-FORENSIC-INVESTIGATION.md A.8、09/03-RUN-05-CLASSIFICATION-DECISION.md | RUN-05 是否存在独立书面高层验收失败单 | 固定输入中不存在；已按执行成功+v3 取代+v2 公式缺陷裁定，不补造 | 否 | 否 | 否 | UNVERIFIED | UNVERIFIED | UNCHANGED_VERIFIED | 否（若需额外书面记录由 Owner 指定） |
| ISS-04 | 09 | 09/evidence-readonly/run05-v2-script/t6_clav_exact.py:259 | RUN-05 的 all_ok=True 为硬编码自报，执行成功不等于数学正确 | 04-RUN05-EVIDENCE-MAP.csv；v2/v3 20/64 候选差异 | 否 | 是（v2 数学缺陷已定位） | 否（v3 为最终采纳） | DOCUMENTED_LIMITATION | DOCUMENTED_LIMITATION | UNCHANGED_VERIFIED | 否 |
| ISS-05 | 08 | 08/05-TORSO-EVIDENCE-STRENGTH-CORRECTION.md、corrected-output/torso_global_corrected/result.json | TORSO 最近点分层覆盖 NOT-VERIFIED、严格 Bézout NOT-PROVEN；11,174,400 为启发式乘积上界 | 08 corrected-output 与更正脚本；A/E 自检 E01–E03 | 否 | 是（全域未证） | 是（维持 NOT PASS） | NOT-PROVEN | NOT-PROVEN | UNCHANGED_VERIFIED | 是（数学证明授权） |
| ISS-06 | 08 | 08/06-HEAD-STATUS-AND-PROOF-BOUNDARY-CORRECTION.md | UG-HEAD-01-REMAIN 符号 Sturm QF 条件 NOT-PROVEN；486 节点仅证 LC 参数恒等 | HEAD 更正脚本与 18 部件 13/3/2 计数 | 否 | 是（HEAD 维持 PARTIAL） | 是（维持 NOT PASS） | NOT-PROVEN | NOT-PROVEN | UNCHANGED_VERIFIED | 是（数学证明授权） |
| ISS-07 | 08 | 08/09-216-OBLIGATION-EVIDENCE-TRACEABILITY.csv、PROOF-OBLIGATION-MATRIX-216.json | 216 项内容验证 NOT-INDEPENDENTLY-VERIFIED，L4/L5 = 0（NOT-RUN） | 05-216-OBLIGATION-CROSS-CHECK.csv 216/216 底层证据 SHA 匹配 | 否 | 否 | 是（不得升级 L4/L5） | NOT-INDEPENDENTLY-VERIFIED | NOT-INDEPENDENTLY-VERIFIED | UNCHANGED_VERIFIED | 是（生产/形式化授权） |
| ISS-08 | 08/T5 | T5-FROZEN-01（冻结基线） | T5-FROZEN-01 历史缺陷按权限红线保留未修 | 08/correction-logs/00_prepare_inputs.json:known_defects_present | 否 | 否 | 否 | PRESERVED_BY_AUTHORITY_BOUNDARY | PRESERVED_BY_AUTHORITY_BOUNDARY | UNCHANGED_VERIFIED | 是（仅 Owner 可授权） |
| ISS-09 | 08/09 | 08/10-14-GATE-STATUS-CONSISTENCY.md、09/12-FINAL-CORRECTION-REPORT.md | G-P2F-PROOF = NOT PASS、G2_authorized = false；14 门禁未放行 | 两包门禁报告与 MANIFEST gate_conclusion | 否 | 是 | 是 | ACTIVE_GATE | ACTIVE_GATE | UNCHANGED_VERIFIED | 是（后续门禁决定） |
| ISS-10 | 10 | 本 10 包（本地目录） | 按绝对隐私铁律，WorkBuddy 不代为公开发布本自检包；公开直链核验仅覆盖 08/09 | logs/public-link-check.json（08/09 入口与 27 项核心直链 200 + 字节一致） | 否 | 否 | 否 | LOCAL_ONLY_AWAITING_TRAE_PUBLISH | PUBLISHED_GITHUB_PAGES_VERIFIED | STATUS_UPDATE_ONLY | 是（是否由 Trae 发布） |
| ISS-11 | 08（历史基线） | T4/20-SHA256SUMS.txt 已知历史缺陷 | T4 校验清单存在已知历史缺陷（14-automated-consistency-audit.json 未入清单），按历史保护保留 | 08/correction-logs/00_prepare_inputs.json:originals_checksum_verification.T4.known_defects_present | 否 | 否 | 否 | PRESERVED_HISTORICAL | PRESERVED_HISTORICAL | UNCHANGED_VERIFIED | 否 |

ISS-10 变更依据：`logs/public-task10-verification.json`；其余 10 项状态未变。UNVERIFIED / NOT-PROVEN 项均不自动升级。
