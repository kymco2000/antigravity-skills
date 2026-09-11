# 🛠️ 日立維修師 AI 技能助手 (Hitachi Repair Assistant Skill)

> **專為日立（HITACHI）冷氣與變頻電冰箱維修技師打造的 AI 現場照片診斷與維修輔助技能。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![AGENTS.md Compatible](https://img.shields.io/badge/AGENTS.md-Compatible-blue.svg)](AGENTS.md)

---

## 🌟 功能亮點

1. 📷 **照片即時診斷**：拍照傳送面板閃燈、錯誤代碼、銘牌貼紙或機板，AI 自動解讀故障原因。
2. 📊 **原廠對照數據**：完整收錄日立官方原廠 `(13) 23大故障代碼與顯示燈對照表` (R-S42HJ / R-S57HJ / R-SF48HJ / R-S49HJ 家族)。
3. ⚡ **3 步現場排查 SOP**：提供清晰的電錶量測、風量檢測、熱風槍快速化冰與阻值數據（NTC 10kΩ / 化霜保險絲 0Ω / 150W 加熱器）。
4. ⚠️ **安全防護警示**：針對 R600a 環保易燃冷媒（85g 微量充填）與 AC 110V/220V 電路防護提供明確提醒。

---

## 🚀 如何安裝與使用？

### 方式 A：在 Antigravity / Claude Code / AGY 中載入
將本 GitHub 儲存庫 clone 或複製至您的技能目錄即可：
```bash
git clone https://github.com/kymco2000/hitachi-repair-assistant.git ~/.gemini/config/skills/hitachi-repair-assistant
```

### 方式 B：直接使用對話指令
向 AI Agent 說：
> 「載入日立維修師技能」或直接傳送 **日立冷氣/冰箱的現場照片** 即可開始診斷！

---

## 📂 檔案目錄說明

- `SKILL.md`：AI 技能核心定義檔
- `AGENTS.md`：跨 Agent 通用專案藍圖
- `references/hitachi_fault_codes_table.md`：日立官方 23 大燈號故障碼對照表
- `references/repair_workflow_sop.md`：從接單到完工驗收的 5 階段維修 SOP
- `references/material_checklist.md`：事先備料與現場工具檢核表

---

## 📜 授權協議 (License)

本專案採用 [MIT License](LICENSE) 開源授權，歡迎分享給家電維修從業人員免費使用。
