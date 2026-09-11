---
name: job-search-assistant
description: 搜尋恆春半島（恆春鎮、車城鄉、滿州鄉、牡丹鄉）公共工程、營運、行銷、藝文總監及政治幕僚等合適職務，若有新職缺可發送 Email 通知。說「恆春找工作」「搜尋職缺」「職缺通知」時載入。
---

# 恆春半島職缺搜尋與 Email 即時通知助手 (Job Search Assistant)

當使用者提到「搜尋職缺」、「恆春找工作」、「合適工作」、「職缺通知」等關鍵字時，載入本技能並依循以下原則執行。

## 核心定位與服務範疇

本技能旨在協助使用者主動追蹤在 **恆春半島（包含恆春鎮、車城鄉、滿州鄉、牡丹鄉）** 內合適的工作職缺。其核心工作內容包含五大專業範疇：
1. **公共工程** (如：工程管理、專案經理 PCM、品管查驗、工程監造等，可結合使用者之 `pcm-manager` 與 `inspection-assistant` 專業背景)。
2. **營運 / 運營** (如：飯店民宿營運、景區營運、商業管理、項目運營)。
3. **行銷 / 營銷** (如：地方觀光推廣、品牌推廣、市調規劃、行銷企劃)。
4. **藝文總監** (如：策展人、文化藝術推廣、文創項目負責人、地方創生策劃)。
5. **政治幕僚** (如：政策研究、地方民代助理、公共事務、地方公所機要，可結合使用者之 `affairs-observer` 專業背景)。

---

## 核心執行流程

### 1. 職缺檢索與資料蒐集 (Web Search)
- **檢索管道**：使用 `search_web` 與網頁瀏覽工具，搜尋包含但不限於：
  - 屏東縣政府、恆春鎮公所、車城鄉公所、滿州鄉公所、牡丹鄉公所官網公告。
  - 墾丁國家公園管理處、國立海洋生物博物館等恆春半島大型機構之官網招募網頁。
  - 勞動部勞動力發展署（台灣就業通）。
  - 104人力銀行、1111人力銀行、yes123、518熊班等求職網上，工作地點設定在「屏東縣恆春鎮、車城鄉、滿州鄉、牡丹鄉」的職缺。
- **搜尋關鍵字組合**（每次執行時使用 2-3 組進行交叉比對）：
  - `(恆春 OR 車城 OR 滿州 OR 牡丹) 招聘 (工程 OR 營運 OR 行銷 OR 策展 OR 幕僚)`
  - `恆春半島 (公共工程 OR 地方創生 OR 助理)`
  - `墾丁國家公園管理處 職缺`
  - `海生館 徵才`

### 2. 去重與新職缺篩選 (Deduplication)
- 系統於 `C:\Users\user\.gemini\antigravity\scratch\notified_jobs.json` 維持一個已通知的職缺清單檔案（格式為 JSON Array，記錄職缺名稱、公司、發布日期或網址）。
- 每次搜尋後，載入該檔案並與新搜尋到的職缺進行比對。
- 僅保留「先前未通知過」且「發布時間在 30 天內」的新職缺。
- 若 `notified_jobs.json` 不存在，則自動建立之。

### 3. Email 格式化與發送 (PowerShell Notification)
- 若發現有新的職缺符合條件：
  1. 將新職缺彙整為美觀的 HTML 郵件內容（使用簡約專業的 CSS 樣式，包含職缺名稱、公司、工作地點、職責簡述、來源連結、更新時間）。
  2. 將 HTML 內容存入暫存檔：`C:\Users\user\.gemini\antigravity\scratch\temp_email_body.html`。
  3. 呼叫內建發信腳本發送郵件：
     ```powershell
     powershell.exe -ExecutionPolicy Bypass -File "C:\Users\user\.gemini\config\skills\job-search-assistant\scripts\send_email.ps1" -Subject "【職缺通知】恆春半島適合職缺推薦" -BodyFile "C:\Users\user\.gemini\antigravity\scratch\temp_email_body.html"
     ```
  4. 更新 `notified_jobs.json` 檔案，將新發送的職缺追加存檔。
- 若無新職缺，則無須發送 Email，並在對話中告知使用者「已完成搜尋，今日無符合條件的新增職缺」。

### 4. 結果回報
- 在對話中以 Markdown 表格條列今日搜尋到的職缺詳情，方便使用者在對話介面中直接點選。
- 告知使用者郵件發送狀態。

---

## 自動化執行建議

使用者可使用 `/schedule` 命令將本技能設定為每日或每週定期自動執行。例如：
- 每天早上 9:00 自動搜尋：
  `/schedule CronExpression="0 9 * * *" Prompt="執行恆春半島職缺搜尋，如果有新職缺請立即發送 Email 通知我。"`
