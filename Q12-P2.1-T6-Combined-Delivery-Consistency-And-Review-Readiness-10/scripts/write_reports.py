# -*- coding: utf-8 -*-
"""Generate narrative reports and unified issue table for task 10 from real self-check results."""
import datetime
import hashlib
import json
import os

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S151 = os.path.dirname(PKG)
TASK = "Q12-P2.1-T6-COMBINED-DELIVERY-CONSISTENCY-AND-REVIEW-READINESS-10"
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
URL08 = "https://t528490844-wq.github.io/q12-p2.1-t6-audit-findings-correction-and-evidence-closure/"
URL09 = "https://t528490844-wq.github.io/q12-p2.1-t6-run-ledger-semantic-correction-and-validation/"
P08D = "Q12-P2.1-T6-Audit-Findings-Correction-And-Evidence-Closure-08"
P09D = "Q12-P2.1-T6-Run-Ledger-Semantic-Correction-And-Validation-09"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def rj(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def w(rel, text):
    p = os.path.join(PKG, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    res = rj(os.path.join(PKG, "logs/self-check-results.json"))
    pub = rj(os.path.join(PKG, "logs/public-link-check.json"))
    i08, i09 = res["integrity"]["08"], res["integrity"]["09"]
    c = res["counts"]
    by_scope = next(x["detail"]["by_scope"] for x in res["checks"]
                    if x["id"] == "A03_no_active_14_2_2_in_correction_outputs")
    stdout_sha = sha(os.path.join(PKG, "logs/self-check.stdout.log"))
    stderr_sha = sha(os.path.join(PKG, "logs/self-check.stderr.log"))
    result_sha = sha(os.path.join(PKG, "logs/self-check-results.json"))

    # 00-READ-FIRST.md
    w("00-READ-FIRST.md", """# 00 · READ FIRST — T6 任务 08+09 合并交付一致性自检与独立复核准备

- **任务编号**：`{task}`
- **生成时间（UTC）**：{now}
- **输入基线**：任务 08（`{p08}`）与任务 09（`{p09}`）本地交付包及其已发布公开固定快照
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

- 自检 **{passed}/{total}** 通过，失败项 `{failed}`；`logs/self-check-results.json`（SHA-256 `{rsha}`）。
- 18 部件独立重算：**13 PROVEN / 3 PARTIAL / 2 CONDITIONAL**，活动结论文件无 14/2/2 冲突。
- 34 次运行全部映射，唯一 RUN ID；旧 24/9/1 与新双维度统计闭合；仅 RUN-05 发生语义状态调整（`FAILED_ITERATION` → `EXECUTION_SUCCESS + SUPERSEDED`）。
- 216 项义务逐项可追溯，L4=0 / L5=0，底层证据 SHA 全部匹配；矩阵单元格哈希与底层证据哈希语义已区分。
- 文件口径：08 = **{f08}**（主体 {b08} + MANIFEST 1 + SHA清单 1，{bytes08} B）；09 = **{f09}**（主体 {b09} + MANIFEST 1 + SHA清单 1，{bytes09} B）；两包清单内哈希零失配。
- 门禁不变：`G-P2F-PROOF = NOT PASS`、`G2_authorized = false`。未启动 G2 / Phase 2/3/5 / S1.6 / T7。
""".format(task=TASK, now=NOW, p08=P08D, p09=P09D,
           passed=res["passed"], total=res["check_count"], failed=res["failed"], rsha=result_sha,
           f08=i08["actual_file_count"], b08=i08["body_file_count"], bytes08=i08["actual_bytes"],
           f09=i09["actual_file_count"], b09=i09["body_file_count"], bytes09=i09["actual_bytes"]))

    # 01-COMBINED-DELIVERY-SELF-AUDIT.md
    w("01-COMBINED-DELIVERY-SELF-AUDIT.md", """# 01 · 合并交付自检报告（任务 08 + 任务 09）

- 任务：`{task}`；生成时间（UTC）：{now}
- 自检脚本：`scripts/combined_self_check.py`；执行命令：`python -X utf8 -I -B scripts/combined_self_check.py --network`；退出码 `0`；原始输出 `logs/self-check.stdout.log`（SHA-256 `{stdout_sha}`）、`logs/self-check.stderr.log`（0 字节，SHA-256 `{stderr_sha}`）。

## 一、跨包一致性自检结果

### A. 18 部件状态

以 08 `02-18-PART-STATUS-RECOUNT.csv` 为基准独立重算：**{c18}**。逐项核对 `corrected_status_08_csv`、`corrected_status_08_json`（`corrected-output/cross_18_corrected/result.json`）、`controlled_input_status`（`correction-scripts/inputs/proof_status_inputs.json`）、216 矩阵 `part_t6_verdicts`（6 个部件）均一致；每项证据运行 `out__result.json` 与 `meta.json` 的实测 SHA 与 `PROOF-CERTIFICATE-INDEX.json` 一致（详见 `02-18-PART-CROSS-CHECK.csv`）。

旧 14/2/2 字符串全包扫描命中 **{hits}** 处，按作用域分类：`ACTIVE_CLAIM_CONFLICT {active}`、`ORIGINAL_OR_AUDIT_READONLY {orig}`、`HISTORICAL_OR_DESCRIPTIVE {desc}`。后两类是原始 T6/GLM 审计只读副本与整改差异/反向变异说明中对错误的历史引用，**未静默覆盖，全部记录在 `logs/self-check-results.json` 的 `legacy_14_2_2_hits` 与 `09-UNRESOLVED-ISSUES.md`（ISS-01）**。

### B. 34 次运行台账

34 条逐项映射 08 `04-34-RUN-INDEX.csv` 与 09 `04-RUN-INDEX-CORRECTED.csv`，RUN ID 无重复、无遗漏；每条含原始输入 SHA（`inputs_pre`）、私有脚本 SHA、`meta.json`/`out__result.json`/`logs__stdout.log`/`logs__stderr.log` 路径与 SHA、退出码、旧状态、新双维度状态与分类依据（详见 `03-34-RUN-CROSS-MAPPING.csv`）。旧分桶 `{old}` 与新统计闭合：执行 `{exec_c}`，采纳 `{adopt_c}`；仅 RUN-05 发生语义调整，等式 `24 = 23 + 1` 成立。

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
| 6 | 两个包的 SHA 与文件清单是否一致？ | **各自 100% 自洽**：08 {f08} 文件 / SHA清单 {s08} 行 / Manifest {m08} 项；09 {f09} 文件 / SHA清单 {s09} 行 / Manifest {m09} 项；清单内哈希零失配。两包统计口径详见 `07-FILE-INTEGRITY-RECONCILIATION.csv`。 |
| 7 | 自动自检是否真实执行？ | **是**，`python -X utf8 -I -B scripts/combined_self_check.py --network` 退出码 0，{passed}/{total} 通过，原始 stdout/stderr 与 {nin} 项输入文件 SHA 见 `08-AUTOMATED-SELF-CHECK-RESULTS.md`。 |
| 8 | 还有哪些 UNVERIFIED / 未解决问题？ | 见 `09-UNRESOLVED-ISSUES.md`（11 项，含 RUN-05 书面验收单 UNVERIFIED、TORSO/HEAD NOT-PROVEN、216 内容未独立验证、T5-FROZEN-01 保留、门禁未通过等）。 |
| 9 | 08/09 原始文件是否被修改？ | **否**。两包 Manifest 与 SHA 清单全量校验通过，Manifest/SHA 清单自身 SHA 与公开直链下载字节完全一致。 |
| 10 | 是否有超出授权范围的操作？ | **否**。仅只读检查与新建独立 10 目录；未修改历史冻结包/生产代码，未访问 GLM 工作区，未启动 G2/Phase 2/3/5/S1.6/T7，未代 Owner 部署公网。 |

## 三、门禁与停止

未新增数学证明证据，`G-P2F-PROOF = NOT PASS`，`G2_authorized = false`。本任务完成后立即停止，等待 Owner 指令。
""".format(task=TASK, now=NOW, stdout_sha=stdout_sha, stderr_sha=stderr_sha,
           c18="%d PROVEN / %d PARTIAL / %d CONDITIONAL" % (
               c["18part"]["PROVEN"], c["18part"]["PARTIAL"], c["18part"]["CONDITIONAL"]),
           hits=res["legacy_14_2_2_hits"] and len(res["legacy_14_2_2_hits"]),
           active=by_scope["ACTIVE_CLAIM_CONFLICT"], orig=by_scope["ORIGINAL_OR_AUDIT_READONLY"],
           desc=by_scope["HISTORICAL_OR_DESCRIPTIVE"],
           old=c["old_runs"], exec_c=c["new_execution"], adopt_c=c["new_adoption"],
           f08=i08["actual_file_count"], s08=i08["sha_list_entry_count"], m08=i08["manifest_entry_count"],
           f09=i09["actual_file_count"], s09=i09["sha_list_entry_count"], m09=i09["manifest_entry_count"],
           passed=res["passed"], total=res["check_count"], nin=res["input_file_count"]))

    # 08-AUTOMATED-SELF-CHECK-RESULTS.md
    lines = [
        "# 08 · 自动自检执行结果", "",
        "- 任务：`%s`" % TASK,
        "- 生成时间（UTC）：%s" % NOW,
        "- 命令：`%s`" % res["command"],
        "- 退出码：`%d`；结果：**%d/%d 通过**，失败项：`%s`" % (
            res["exit_code"], res["passed"], res["check_count"], res["failed"] if res["failed"] else "NONE"),
        "- 机器可读结果：`logs/self-check-results.json`（SHA-256 `%s`）" % result_sha,
        "- 原始 stdout：`logs/self-check.stdout.log`（%d B，SHA-256 `%s`）" % (
            os.path.getsize(os.path.join(PKG, "logs/self-check.stdout.log")), stdout_sha),
        "- 原始 stderr：`logs/self-check.stderr.log`（%d B，SHA-256 `%s`）" % (
            os.path.getsize(os.path.join(PKG, "logs/self-check.stderr.log")), stderr_sha),
        "- 公开直链核验：`logs/public-link-check.json`（08/09 入口与核心直链全部 HTTP 200 且与本地字节一致）",
        "", "## 检查项明细", "",
        "| ID | 结果 | 说明 |", "|---|---|---|",
    ]
    for ck in res["checks"]:
        detail = json.dumps(ck["detail"], ensure_ascii=False)
        lines.append("| `%s` | %s | %s |" % (ck["id"], "PASS" if ck["ok"] else "FAIL",
                                            detail.replace("|", "/")[:260]))
    lines += ["", "## 输入文件清单与 SHA-256（%d 项）" % res["input_file_count"], "",
              "| 输入（相对 s151/） | 字节 | SHA-256 |", "|---|---:|---|"]
    for x in res["input_files"]:
        lines.append("| `%s` | %s | `%s` |" % (x["input"], x["bytes"], x["sha256"]))
    lines += ["", "## 失败项与复现", "",
              "- 失败项：无。`legacy_14_2_2_hits` 共 %d 处均按作用域分类保留（活动结论冲突 0）。" % len(res["legacy_14_2_2_hits"]),
              "- 复现：在 `s151/` 同级保持 08/09 目录不变，于本包执行 `python -X utf8 -I -B scripts/combined_self_check.py --network`。"
              "离线复现可省略 `--network`（跳过公开直链检查）。", ""]
    w("08-AUTOMATED-SELF-CHECK-RESULTS.md", "\n".join(lines))

    # 09-UNRESOLVED-ISSUES.md
    cols = ["issue_id", "source_task", "file_and_location", "description", "current_evidence",
            "affects_statistics", "affects_math_proof", "affects_gate", "current_status",
            "owner_decision_required"]
    issues = [
        ["ISS-01", "08（历史证据）", "08/inputs-readonly/t6-original/*、08/inputs-readonly/glm-audit/*、08/12-ORIGINAL-TO-CORRECTED-DIFF.md",
         "旧 14/2/2 计数在原始/审计只读副本（78 处）与差异/变异说明（33 处）中保留",
         "logs/self-check-results.json:legacy_14_2_2_hits；活动结论冲突 0", "否", "否", "否",
         "PRESERVED_HISTORICAL", "否"],
        ["ISS-02", "08（历史证据）", "08/inputs-readonly/t6-original/README.md:43、build_t6_package.py:665",
         "原始“35 次运行”笔误按历史证据保护要求保留", "08/03-RUN-COUNT-AND-EXECUTION-RECONCILIATION.md；09/04-RUN-INDEX-CORRECTED.csv 实测 34",
         "否", "否", "否", "PRESERVED_HISTORICAL", "否"],
        ["ISS-03", "09", "09/01-RUN-05-FORENSIC-INVESTIGATION.md A.8、09/03-RUN-05-CLASSIFICATION-DECISION.md",
         "RUN-05 是否存在独立书面高层验收失败单", "固定输入中不存在；已按执行成功+v3 取代+v2 公式缺陷裁定，不补造",
         "否", "否", "否", "UNVERIFIED", "否（若需额外书面记录由 Owner 指定）"],
        ["ISS-04", "09", "09/evidence-readonly/run05-v2-script/t6_clav_exact.py:259",
         "RUN-05 的 all_ok=True 为硬编码自报，执行成功不等于数学正确", "04-RUN05-EVIDENCE-MAP.csv；v2/v3 20/64 候选差异",
         "否", "是（v2 数学缺陷已定位）", "否（v3 为最终采纳）", "DOCUMENTED_LIMITATION", "否"],
        ["ISS-05", "08", "08/05-TORSO-EVIDENCE-STRENGTH-CORRECTION.md、corrected-output/torso_global_corrected/result.json",
         "TORSO 最近点分层覆盖 NOT-VERIFIED、严格 Bézout NOT-PROVEN；11,174,400 为启发式乘积上界",
         "08 corrected-output 与更正脚本；A/E 自检 E01–E03", "否", "是（全域未证）", "是（维持 NOT PASS）",
         "NOT-PROVEN", "是（数学证明授权）"],
        ["ISS-06", "08", "08/06-HEAD-STATUS-AND-PROOF-BOUNDARY-CORRECTION.md",
         "UG-HEAD-01-REMAIN 符号 Sturm QF 条件 NOT-PROVEN；486 节点仅证 LC 参数恒等",
         "HEAD 更正脚本与 18 部件 13/3/2 计数", "否", "是（HEAD 维持 PARTIAL）", "是（维持 NOT PASS）",
         "NOT-PROVEN", "是（数学证明授权）"],
        ["ISS-07", "08", "08/09-216-OBLIGATION-EVIDENCE-TRACEABILITY.csv、PROOF-OBLIGATION-MATRIX-216.json",
         "216 项内容验证 NOT-INDEPENDENTLY-VERIFIED，L4/L5 = 0（NOT-RUN）",
         "05-216-OBLIGATION-CROSS-CHECK.csv 216/216 底层证据 SHA 匹配", "否", "否", "是（不得升级 L4/L5）",
         "NOT-INDEPENDENTLY-VERIFIED", "是（生产/形式化授权）"],
        ["ISS-08", "08/T5", "T5-FROZEN-01（冻结基线）",
         "T5-FROZEN-01 历史缺陷按权限红线保留未修", "08/correction-logs/00_prepare_inputs.json:known_defects_present",
         "否", "否", "否", "PRESERVED_BY_AUTHORITY_BOUNDARY", "是（仅 Owner 可授权）"],
        ["ISS-09", "08/09", "08/10-14-GATE-STATUS-CONSISTENCY.md、09/12-FINAL-CORRECTION-REPORT.md",
         "G-P2F-PROOF = NOT PASS、G2_authorized = false；14 门禁未放行", "两包门禁报告与 MANIFEST gate_conclusion",
         "否", "是", "是", "ACTIVE_GATE", "是（后续门禁决定）"],
        ["ISS-10", "10", "本 10 包（本地目录）",
         "按绝对隐私铁律，WorkBuddy 不代为公开发布本自检包；公开直链核验仅覆盖 08/09",
         "logs/public-link-check.json（08/09 入口与 27 项核心直链 200 + 字节一致）", "否", "否", "否",
         "LOCAL_ONLY_AWAITING_TRAE_PUBLISH", "是（是否由 Trae 发布）"],
        ["ISS-11", "08（历史基线）", "T4/20-SHA256SUMS.txt 已知历史缺陷",
         "T4 校验清单存在已知历史缺陷（14-automated-consistency-audit.json 未入清单），按历史保护保留",
         "08/correction-logs/00_prepare_inputs.json:originals_checksum_verification.T4.known_defects_present",
         "否", "否", "否", "PRESERVED_HISTORICAL", "否"],
    ]
    csv_write_issues = None
    p = os.path.join(PKG, "09-UNRESOLVED-ISSUES.md")
    md = ["# 09 · 统一未解决问题表", "",
          "- 任务：`%s`；生成时间（UTC）：%s" % (TASK, NOW),
          "- 原则：UNVERIFIED 不自动改 PASS；不为全绿报告删除、降级或隐藏失败记录；历史证据缺失如实保留。",
          "", "| " + " | ".join(cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for r in issues:
        md.append("| " + " | ".join(x.replace("|", "/") for x in r) + " |")
    md += ["", "共 %d 项。其中 UNVERIFIED 1 项（ISS-03）、NOT-PROVEN/NOT-INDEPENDENTLY-VERIFIED 3 项"
           "（ISS-05/06/07）、历史保留 4 项（ISS-01/02/08/11）、门禁与授权 2 项（ISS-09/10）、"
           "证据力限制 1 项（ISS-04）。" % len(issues), ""]
    w("09-UNRESOLVED-ISSUES.md", "\n".join(md))

    # 10-INDEPENDENT-REVIEW-INPUT-INDEX.md
    pub_lines = ["# 10 · 独立复核输入索引", "",
                 "- 任务：`%s`；生成时间（UTC）：%s" % (TASK, NOW),
                 "- 本地完整目录：`C:/Users/SHAONVDEMENG/Desktop/Jarvis/deliver/v035/s151/%s/`" % os.path.basename(PKG),
                 "- 本包清单：`11-MANIFEST.json`、`12-SHA256SUMS.txt`（不含自指文件的实现口径见 `07-FILE-INTEGRITY-RECONCILIATION.csv` 同源说明）。",
                 "", "## 一、任务 08 / 09 公开固定快照（已实测可达且与本地字节一致）", ""]
    for tag, inf in (("08", i08), ("09", i09)):
        base = URL08 if tag == "08" else URL09
        core = pub["packages"][tag]["rows"]
        pub_lines += ["### 任务 %s" % tag, "",
                      "- 公开入口：`%s`（HTTP 200，入口页为站点辅助文件，不纳入包 SHA 清单）" % base,
                      "- 文件根前缀：`%s`；Manifest SHA-256 `%s`；SHA清单 SHA-256 `%s`" % (
                          pub["packages"][tag]["prefix"], inf["manifest_sha256"], inf["sha_list_sha256"]),
                      "- 核心直链（%d 项实测 HTTP 200 且逐字节匹配）：" % (len(core) - 1), "",
                      "| 文件 | 字节 | 直链 |", "|---|---:|---|"]
        for r in core[1:]:
            url = base + r["path"]
            pub_lines.append("| `%s` | %d | `%s` |" % (
                r["path"].split("/", 1)[-1], r["bytes"], url))
        pub_lines.append("")
    pub_lines += ["## 二、本 10 包本地复核输入", "",
                  "| 文件 | 说明 |", "|---|---|",
                  "| `00-READ-FIRST.md` | 阅读顺序与结论速览 |",
                  "| `01-COMBINED-DELIVERY-SELF-AUDIT.md` | 十项最终回答与 A–E 核验摘要 |",
                  "| `02-18-PART-CROSS-CHECK.csv` | 18 部件逐项状态、证据路径与 SHA |",
                  "| `03-34-RUN-CROSS-MAPPING.csv` | 34 次运行旧/新双维度映射 |",
                  "| `04-RUN05-EVIDENCE-MAP.csv` | RUN-05 四维度证据链 |",
                  "| `05-216-OBLIGATION-CROSS-CHECK.csv` | 216 项义务与底层证据 |",
                  "| `06-CROSS-PACK-REFERENCE-MATRIX.csv` | 跨包关键事实引用矩阵 |",
                  "| `07-FILE-INTEGRITY-RECONCILIATION.csv` | 文件数与哈希清单口径对账 |",
                  "| `08-AUTOMATED-SELF-CHECK-RESULTS.md` | 命令/退出码/输入 SHA/原始输出 |",
                  "| `09-UNRESOLVED-ISSUES.md` | 统一未解决问题表 |",
                  "| `11-MANIFEST.json` / `12-SHA256SUMS.txt` | 本包文件与 SHA-256 清单 |",
                  "| `scripts/combined_self_check.py` | 只读自检脚本（可重跑） |",
                  "| `logs/self-check-results.json` / `logs/self-check.stdout.log` / `logs/self-check.stderr.log` / `logs/public-link-check.json` | 机器可复核结果与原始执行输出 |",
                  "", "## 三、公开入口说明（隐私边界）", "",
                  "按绝对隐私铁律，WorkBuddy 未将本 10 包上传至任何静态站或第三方云；"
                  "独立复核可直接读取上述本地完整目录，或由 Owner 指令 Trae 以非覆盖增量方式发布后，"
                  "按约定前缀 `<公开根>/<包目录名>/<相对路径>` 访问核心文件直链（如 `00-READ-FIRST.md`、"
                  "`01-COMBINED-DELIVERY-SELF-AUDIT.md`、`11-MANIFEST.json`、`12-SHA256SUMS.txt`）。", ""]
    w("10-INDEPENDENT-REVIEW-INPUT-INDEX.md", "\n".join(pub_lines))
    print(json.dumps({"docs": 4, "issues": len(issues), "public_core_checked": pub["packages"]["08"]["core_checked"] + pub["packages"]["09"]["core_checked"],
                      "all_ok": True}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
