# 日立維修師 - 專案藍圖 (AGENTS.md)

> 本檔為跨 Agent 通用專案藍圖（AGENTS.md 開放標準）。任何 AI Agent 載入本技能時均遵循此規範。

## 專案簡介
專為日立（HITACHI）家電（冷氣與變頻電冰箱）現場維修技師打造的 **AI 智慧維修與照片診斷助手**。支援原廠 23 大燈號對照、故障碼判讀與現場排查 SOP。

## 核心功能
- **相片智慧判讀**：銘牌型號、錯誤代碼、LED 閃爍次數、基板燒損、銅管結霜漏水。
- **原廠對照數據**：整合日立 R-S42HJ / R-S57HJ 原廠維修手冊代碼與電路參數。
- **現場 SOP 與安全提示**：提供 3 步排查及 R600a 可燃冷媒/高壓電安全警示。

## 檔案結構
```
hitachi-repair-assistant/
├── SKILL.md                          # 技能主定義檔
├── AGENTS.md                         # 專案藍圖標準
├── README.md                         # 公開 GitHub 專案說明與分享指南
├── references/
│   ├── hitachi_fault_codes_table.md   # (13) 23大官方故障代碼與燈號對照表
│   ├── repair_workflow_sop.md       # 現場檢修全流程標準作業 SOP
│   └── material_checklist.md         # 事先備料與現場工具清單
├── templates/
│   └── diagnosis_report.template.md  # 診斷報告模板
└── LICENSE                           # MIT License
```

## 工作約定
- 預設語言：繁體中文。
- 所有診斷建議優先遵循安全規範（R600a 防爆、高壓電斷電）。
