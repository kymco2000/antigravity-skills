# 專案收工健檢｜使用說明

這個技能適合整理多個工作、研究或個人專案。不必先把專案上傳到 GitHub；請在 Codex 能讀取專案的電腦或工作區執行。

## 第一次使用

把這句貼進 Codex：

```text
請使用 $skill-installer 從 https://github.com/kymco2000/antigravity-skills/tree/main/skills/project-health-audit 安裝 project-health-audit。
```

安裝後，開新的 Codex 對話。如果環境沒有安裝器，可從儲存庫首頁選 **Code → Download ZIP**，取出 `skills/project-health-audit` 整個資料夾，放在 `$CODEX_HOME/skills`（未自訂時為 `~/.codex/skills`）。不安裝也行：在 Codex 指定解壓後的 `SKILL.md`，請它讀取後照做。附帶的本機路徑檢查程式需 Python 3.9 以上；不使用程式仍可做人工核對。

## 第一次先唯讀

```text
使用 $project-health-audit。盤點我指定的專案資料夾或專案索引：[貼路徑或連結]。
先唯讀，不改檔。逐案列出是否已收工、未收工、執行中或暫停，
並另列缺件、疑似失效路徑及無法存取的來源。最後指出最該先處理的項目。
```

確認報告後，如要修正，可再說：「只修這兩個索引連結。先確認舊址確實失效、新址指向同一份資料；保留舊值，修完逐筆重開驗證。」本技能不會刪檔、移動原件或重啟專案，也不會自動建立排程。

[技能資料夾](https://github.com/kymco2000/antigravity-skills/tree/main/skills/project-health-audit) · [技能本體](../SKILL.md)
