# 10 · 复现说明

在 `C:/Users/SHAONVDEMENG/Desktop/Jarvis/deliver/v035/s151/` 保持 08/09/10 原包不变：

```bash
python -X utf8 -I -B scripts/correction_11_build.py
python -X utf8 -I -B scripts/finalize_11.py
python -X utf8 -I -B scripts/validate_11.py
sha256sum -c 09-SHA256SUMS.txt
```

输入：任务 10 本地原包及其公开入口 `https://t528490844-wq.github.io/q12-p2.1-t6-combined-delivery-consistency-and-review-readiness/`；全部汇总数字由实际文件逐字节复算生成。
输出：`02`–`07` CSV、`corrected-task10-reference/`、`logs/validation-results.json`、`08-MANIFEST.json`、`09-SHA256SUMS.txt`。
历史包保护：脚本只读访问 08/09/10，不写入原包；`scripts/validate_11.py` 复核三包原 Manifest/SHA 清单哈希。
